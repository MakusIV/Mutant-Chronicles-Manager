"""
Editor delle proprietà "di gestione mazzo" delle carte in source/data_base_cards/.

I nove Database_*.py contengono, per ogni carta, sia le proprietà ufficiali della carta
(nome, statistiche, testo di regolamento, restrizioni, …) sia quattro proprietà
introdotte da questo progetto per la costruzione di collezioni e mazzi:

    - `quantita`                      copie possedute nella collezione fisica
    - `valore_strategico`             usato da Creatore_Mazzo.py per pesare la carta
    - `quantita_minima_consigliata`   copie minime da includere in un mazzo
    - `fondamentale`                  se la carta è imprescindibile per un mazzo

Queste quattro sono le uniche che ha senso ritoccare a mano via via che la collezione
fisica cambia; le altre descrivono la carta stampata e non cambiano mai, quindi restano
in sola visualizzazione.

Il salvataggio non riscrive l'intero dizionario: individua nel sorgente, tramite `ast`,
lo span esatto del valore del singolo campo modificato e lo sostituisce, lasciando
invariati formattazione, commenti e tutte le altre carte del file.

Uso:

    .venv/bin/python source/gui/editor_carte_gui.py
"""

from __future__ import annotations

import ast
import html
import importlib
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from source.cards.Guerriero import ORDINE_ESPANSIONI

RADICE_PROGETTO = Path(__file__).resolve().parents[2]
CARTELLA_DATABASE = RADICE_PROGETTO / "source" / "data_base_cards"
CARTELLA_IMMAGINI = RADICE_PROGETTO / "image"

# Cartella sotto image/ per ciascuna tipologia. Il Guerriero non compare qui: le sue
# immagini sono divise per fazione (vedi trova_immagine_carta), non per tipologia.
CARTELLA_IMMAGINI_PER_TIPOLOGIA = {
    "Arte": "Arte",
    "Equipaggiamento": "Equipaggiamento",
    "Fortificazione": "Fortificazioni",
    "Missione": "Missioni",
    "Oscura Simmetria": "Oscura Simmetria",
    "Reliquia": "Reliquie",
    "Speciale": "Speciali",
    "Warzone": "Warzone",
}

ESTENSIONI_IMMAGINE = (".jpg", ".jpeg", ".png")

# Le proprietà modificabili da questo editor. Tutte le altre chiavi del dizionario di una
# carta sono mostrate ma non editabili. `requisiti_espansione` (lista delle espansioni che
# devono essere in uso perché la carta sia disponibile in un mazzo) esiste in tutte le tipologie
# ma nei database compare solo nelle carte che ne hanno bisogno.
CAMPO_REQUISITI = "requisiti_espansione"
CAMPI_MODIFICABILI = (
    "valore_strategico",
    "quantita",
    "quantita_minima_consigliata",
    "fondamentale",
    CAMPO_REQUISITI,
)

# Intervalli ammessi per i campi interi (gli stessi dei controlli numerici dell'interfaccia).
LIMITI_CAMPI = {
    "valore_strategico": (0, 10),
    "quantita": (0, 999),
    "quantita_minima_consigliata": (0, 999),
}

# Dove si scrive `requisiti_espansione` in una carta che non lo ha ancora: (posizione, chiave).
# Nei Guerrieri subito DOPO `restrizioni`, come in Golgotha; nelle altre tipologie subito PRIMA di
# `valore_strategico`, che esiste in tutte (Equipaggiamento non ha `restrizioni`).
ANCORAGGIO_REQUISITI_PER_TIPOLOGIA = {"Guerriero": ("dopo", "restrizioni")}
ANCORAGGIO_REQUISITI_PREDEFINITO = ("prima", "valore_strategico")


@dataclass(frozen=True)
class TipologiaCarte:
    """Un tipo di carta: dove vive il suo database e con quale nome."""

    nome: str
    modulo: str
    variabile: str
    file: str  # nome del file sorgente dentro CARTELLA_DATABASE


# Ordine di presentazione nell'albero, e riferimento a modulo/variabile/file per
# ciascuna delle nove tipologie.
TIPOLOGIE: List[TipologiaCarte] = [
    TipologiaCarte("Guerriero", "source.data_base_cards.Database_Guerriero",
                   "GUERRIERI_DATABASE", "Database_Guerriero.py"),
    TipologiaCarte("Arte", "source.data_base_cards.Database_Arte",
                   "CARTE_ARTE_DATABASE", "Database_Arte.py"),
    TipologiaCarte("Equipaggiamento", "source.data_base_cards.Database_Equipaggiamento",
                   "DATABASE_EQUIPAGGIAMENTO", "Database_Equipaggiamento.py"),
    TipologiaCarte("Fortificazione", "source.data_base_cards.Database_Fortificazione",
                   "DATABASE_FORTIFICAZIONI", "Database_Fortificazione.py"),
    TipologiaCarte("Missione", "source.data_base_cards.Database_Missione",
                   "DATABASE_MISSIONI", "Database_Missione.py"),
    TipologiaCarte("Oscura Simmetria", "source.data_base_cards.Database_Oscura_Simmetria",
                   "DATABASE_OSCURA_SIMMETRIA", "Database_Oscura_Simmetria.py"),
    TipologiaCarte("Reliquia", "source.data_base_cards.Database_Reliquia",
                   "DATABASE_RELIQUIE", "Database_Reliquia.py"),
    TipologiaCarte("Speciale", "source.data_base_cards.Database_Speciale",
                   "DATABASE_SPECIALI", "Database_Speciale.py"),
    TipologiaCarte("Warzone", "source.data_base_cards.Database_Warzone",
                   "DATABASE_WARZONE", "Database_Warzone.py"),
]


# ================================================================================
# STRATO DATI — lettura e scrittura dei database, indipendente dall'interfaccia grafica
# ================================================================================

def carica_database(tipologia: TipologiaCarte) -> Dict[str, Dict[str, Any]]:
    """Importa il modulo della tipologia e restituisce il suo dizionario di carte."""
    modulo = importlib.import_module(tipologia.modulo)
    return getattr(modulo, tipologia.variabile)


def _trova_nodo_database(albero: ast.Module, variabile: str) -> ast.Dict:
    """Individua, nell'AST del file, il letterale dict assegnato a `variabile`."""
    for nodo in ast.walk(albero):
        bersagli = None
        if isinstance(nodo, ast.Assign):
            bersagli = nodo.targets
        elif isinstance(nodo, ast.AnnAssign) and nodo.target is not None:
            bersagli = [nodo.target]
        if not bersagli:
            continue
        for bersaglio in bersagli:
            if isinstance(bersaglio, ast.Name) and bersaglio.id == variabile:
                if not isinstance(nodo.value, ast.Dict):
                    raise ValueError(f"{variabile} non è un dizionario letterale")
                return nodo.value
    raise ValueError(f"Variabile {variabile} non trovata")


def _trova_valore(nodo_dict: ast.Dict, chiave: str) -> Optional[ast.expr]:
    """Il nodo AST del valore associato a `chiave` in un letterale dict, o None."""
    for nodo_chiave, nodo_valore in zip(nodo_dict.keys, nodo_dict.values):
        if isinstance(nodo_chiave, ast.Constant) and nodo_chiave.value == chiave:
            return nodo_valore
    return None


# Fine riga come li conta `ast`: \n, \r\n e il solo \r (NON \x0b, \x0c, \x1c-\x1e, \x85, U+2028/9, che
# `str.splitlines` spezza invece).
_FINE_RIGA = re.compile(r"\r\n|\r|\n")


class PosizioniAst:
    """
    Traduce le coordinate di `ast` in indici di carattere del testo.

    `ast` numera le righe da 1 contandole come l'interprete (vedi `_FINE_RIGA`) e dà le colonne
    (`col_offset`, `end_col_offset`) in BYTE UTF-8 dall'inizio della riga, non in caratteri: un
    carattere accentato prima del valore sulla stessa riga sposta le colonne di un byte in più.
    """

    def __init__(self, testo: str):
        self.testo = testo
        self.inizi = [0] + [m.end() for m in _FINE_RIGA.finditer(testo)]

    def indice(self, numero_riga: int, colonna_byte: int) -> int:
        """Indice di carattere di (riga 1-indicizzata, colonna in byte)."""
        inizio = self.inizi[numero_riga - 1]
        fine = self.inizi[numero_riga] if numero_riga < len(self.inizi) else len(self.testo)
        parte = self.testo[inizio:fine].encode("utf-8")[:colonna_byte]
        return inizio + len(parte.decode("utf-8"))      # solleva se la colonna cade dentro un carattere

    def inizio(self, nodo: ast.AST) -> int:
        return self.indice(nodo.lineno, nodo.col_offset)

    def fine(self, nodo: ast.AST) -> int:
        return self.indice(nodo.end_lineno, nodo.end_col_offset)

    def inizio_riga(self, indice: int) -> int:
        """Indice del primo carattere della riga che contiene `indice`."""
        return max(i for i in self.inizi if i <= indice)


def _sostituisci_span(testo: str, riga_inizio: int, col_inizio: int,
                       riga_fine: int, col_fine: int, frammento: str) -> str:
    """Sostituisce la porzione di testo delimitata dalle coordinate di `ast` (righe 1-indicizzate,
    colonne in BYTE UTF-8) con `frammento`, lasciando invariato tutto il resto."""
    posizioni = PosizioniAst(testo)
    a = posizioni.indice(riga_inizio, col_inizio)
    b = posizioni.indice(riga_fine, col_fine)
    return testo[:a] + frammento + testo[b:]


def _leggi_sorgente(percorso: Path) -> Tuple[str, bool]:
    """Il testo del file senza traduzione dei fine riga, e se aveva il BOM (tolto)."""
    grezzo = percorso.read_bytes()
    bom = grezzo.startswith(b"\xef\xbb\xbf")
    return (grezzo[3:] if bom else grezzo).decode("utf-8"), bom


def _scrivi_sorgente(percorso: Path, testo: str, bom: bool) -> None:
    percorso.write_bytes((b"\xef\xbb\xbf" if bom else b"") + testo.encode("utf-8"))


def normalizza_requisiti_espansione(valori: Any) -> List[str]:
    """
    Valida e normalizza una lista di requisiti d'espansione: stringhe tra `ORDINE_ESPANSIONI`
    (Base, Inquisition, Warzone, Mortificator, Golgotha), senza ripetizioni, nell'ordine di uscita.
    «Base» e i requisiti già implicati dalla cascata delle espansioni sono ammessi (innocui).

    «Apocalypse» è escluso: `espansioni_effettive` non lo restituisce mai, quindi una carta che lo
    richiedesse non sarebbe disponibile in nessuna scelta. Una stringa sola non è una lista.

    Raises:
        ValueError: se `valori` non è una lista o contiene un valore non ammesso o ripetuto
    """
    if not isinstance(valori, (list, tuple)):
        raise ValueError(f"{CAMPO_REQUISITI} deve essere una lista, non {valori!r}")
    ignoti = [v for v in valori if not (isinstance(v, str) and v in ORDINE_ESPANSIONI)]
    if ignoti:
        raise ValueError(f"{CAMPO_REQUISITI}: valori non ammessi {ignoti}. Ammessi: {ORDINE_ESPANSIONI}")
    if len(set(valori)) != len(valori):
        raise ValueError(f"{CAMPO_REQUISITI}: valori ripetuti in {list(valori)}")
    return [v for v in ORDINE_ESPANSIONI if v in valori]


def espansione_minima(set_espansione: Any, requisiti: List[str]) -> Optional[str]:
    """
    La prima espansione della scelta dell'utente con cui la carta diventa disponibile, cioè la più
    avanzata tra la sua e i suoi requisiti (criterio incrementale di `espansioni_effettive`).
    `set_espansione` può essere una stringa o un `Set_Espansione` (in Fortificazione e Reliquia lo
    è). None se il set non è tra le espansioni con carte (es. «Sconosciuto»): mai disponibile.
    """
    set_carta = str(getattr(set_espansione, "value", set_espansione))
    if set_carta not in ORDINE_ESPANSIONI:
        return None
    return ORDINE_ESPANSIONI[max(ORDINE_ESPANSIONI.index(v) for v in [set_carta, *requisiti])]


def valida_valore_campo(tipologia: TipologiaCarte, campo: str, valore: Any) -> Any:
    """
    Controlla il valore da scrivere in un campo modificabile e lo restituisce normalizzato.

    Raises:
        ValueError: campo non modificabile o valore non ammesso (un bool non è un intero)
    """
    if campo not in CAMPI_MODIFICABILI:
        raise ValueError(f"Campo non modificabile da questo editor: {campo}")
    if campo == CAMPO_REQUISITI:
        return normalizza_requisiti_espansione(valore)
    if campo == "fondamentale":
        if not isinstance(valore, bool):
            raise ValueError(f"{campo} deve essere vero o falso, non {valore!r}")
        return valore
    minimo, massimo = LIMITI_CAMPI[campo]
    if isinstance(valore, bool) or not isinstance(valore, int) or not minimo <= valore <= massimo:
        raise ValueError(f"{campo} deve essere un intero tra {minimo} e {massimo}, non {valore!r}")
    return valore


def _letterale_campo(valore: Any, rientro: str, a_capo: str) -> str:
    """Il valore come letterale Python. Le liste di stringhe vanno una per riga, tra doppi apici e
    col rientro della chiave, come nei database; la lista vuota è `[]`."""
    if isinstance(valore, list):
        if not valore:
            return "[]"
        elementi = [f"{rientro}    {json.dumps(v, ensure_ascii=False)}" for v in valore]
        return "[" + a_capo + ("," + a_capo).join(elementi) + a_capo + rientro + "]"
    return repr(valore)


def _senza_campo(albero: ast.Module, variabile: str, chiave_carta: str, campo: str) -> str:
    """Impronta dell'albero con il campo di quella carta tolto: serve a provare che il resto è invariato."""
    nodo_carta = _trova_valore(_trova_nodo_database(albero, variabile), chiave_carta)
    for i, chiave in enumerate(nodo_carta.keys):
        if isinstance(chiave, ast.Constant) and chiave.value == campo:
            del nodo_carta.keys[i], nodo_carta.values[i]
            break
    return ast.dump(albero)


def _inserisci_requisiti(testo: str, posizioni: PosizioniAst, nodo_carta: ast.Dict, tipologia: TipologiaCarte,
                         chiave_carta: str, valore: List[str], a_capo: str) -> str:
    """Il testo con la chiave `requisiti_espansione` inserita su righe sue, nel punto d'ancoraggio della
    tipologia. Non servono virgole: si inserisce prima della riga di una chiave già esistente.

    Raises:
        ValueError: se l'ancora manca o le chiavi non stanno ciascuna su una riga propria
    """
    posizione, ancora = ANCORAGGIO_REQUISITI_PER_TIPOLOGIA.get(tipologia.nome, ANCORAGGIO_REQUISITI_PREDEFINITO)
    chiavi = [k.value if isinstance(k, ast.Constant) else None for k in nodo_carta.keys]
    errore = f"Impossibile inserire {CAMPO_REQUISITI!r} in {chiave_carta!r}: "
    if ancora not in chiavi:
        raise ValueError(errore + f"manca la chiave {ancora!r}")
    indice = chiavi.index(ancora) + (1 if posizione == "dopo" else 0)
    if indice >= len(chiavi):
        raise ValueError(errore + f"manca una chiave dopo {ancora!r}")
    successiva = nodo_carta.keys[indice]
    inizio_chiave = posizioni.inizio(successiva)
    inizio_riga = posizioni.inizio_riga(inizio_chiave)
    rientro = testo[inizio_riga:inizio_chiave]
    precedente = nodo_carta.values[indice - 1] if indice > 0 else None
    if rientro.strip() or (precedente is not None and precedente.end_lineno >= successiva.lineno):
        raise ValueError(errore + "le chiavi non stanno ciascuna su una riga propria")
    riga_nuova = f'{rientro}"{CAMPO_REQUISITI}": {_letterale_campo(valore, rientro, a_capo)},{a_capo}'
    return testo[:inizio_riga] + riga_nuova + testo[inizio_riga:]


def scrivi_campo_carta(tipologia: TipologiaCarte, chiave_carta: str,
                        campo: str, nuovo_valore: Any) -> None:
    """
    Aggiorna nel sorgente il valore di un campo di gestione di una carta.

    Individua lo span esatto del valore attuale tramite `ast` e lo sostituisce con la
    rappresentazione letterale del nuovo valore: il resto del file (altre carte,
    commenti, formattazione, fine riga e BOM) resta identico byte per byte. `requisiti_espansione`, se
    la carta non lo ha, viene inserito su righe sue (vedi `_inserisci_requisiti`); una lista vuota con la
    chiave assente non scrive nulla.

    Args:
        tipologia: La tipologia della carta (individua file e variabile)
        chiave_carta: La chiave della carta nel dizionario
        campo: Il nome del campo da aggiornare (deve essere in CAMPI_MODIFICABILI)
        nuovo_valore: Il nuovo valore (int, bool o lista di stringhe, a seconda del campo)

    Raises:
        KeyError: se la carta o il campo non esistono nel sorgente
        ValueError: valore non ammesso, oppure file risultante non valido o diverso da
            quello atteso (il file su disco resta com'era)
    """
    nuovo_valore = valida_valore_campo(tipologia, campo, nuovo_valore)

    percorso = CARTELLA_DATABASE / tipologia.file
    testo_originale, bom = _leggi_sorgente(percorso)
    albero = ast.parse(testo_originale)

    nodo_database = _trova_nodo_database(albero, tipologia.variabile)

    nodo_carta = _trova_valore(nodo_database, chiave_carta)
    if nodo_carta is None or not isinstance(nodo_carta, ast.Dict):
        raise KeyError(f"Carta {chiave_carta!r} non trovata in {tipologia.variabile}")

    posizioni = PosizioniAst(testo_originale)
    a_capo = "\r\n" if "\r\n" in testo_originale else "\n"
    nodo_valore = _trova_valore(nodo_carta, campo)
    if nodo_valore is not None:
        riga = testo_originale[posizioni.inizio_riga(posizioni.inizio(nodo_valore)):posizioni.inizio(nodo_valore)]
        rientro = riga[:len(riga) - len(riga.lstrip())]
        testo_modificato = _sostituisci_span(
            testo_originale,
            nodo_valore.lineno, nodo_valore.col_offset,
            nodo_valore.end_lineno, nodo_valore.end_col_offset,
            _letterale_campo(nuovo_valore, rientro, a_capo),
        )
    elif campo == CAMPO_REQUISITI:
        if nuovo_valore == []:
            return          # chiave assente = nessun requisito: non c'è nulla da scrivere
        testo_modificato = _inserisci_requisiti(testo_originale, posizioni, nodo_carta, tipologia,
                                                chiave_carta, nuovo_valore, a_capo)
    else:
        raise KeyError(f"Campo {campo!r} non trovato su {chiave_carta!r}")

    # Verifiche prima di scrivere: il file è valido, il campo riletto è quello voluto e nient'altro è cambiato.
    albero_nuovo = ast.parse(testo_modificato)
    nodo_letto = _trova_valore(_trova_valore(_trova_nodo_database(albero_nuovo, tipologia.variabile),
                                              chiave_carta), campo)
    if nodo_letto is None or repr(ast.literal_eval(nodo_letto)) != repr(nuovo_valore):
        raise ValueError(f"Dopo la scrittura {campo!r} di {chiave_carta!r} non vale {nuovo_valore!r}: "
                         "nessuna modifica scritta")
    if (_senza_campo(albero_nuovo, tipologia.variabile, chiave_carta, campo)
            != _senza_campo(ast.parse(testo_originale), tipologia.variabile, chiave_carta, campo)):
        raise ValueError("La modifica avrebbe toccato altro oltre al campo: nessuna modifica scritta")
    _scrivi_sorgente(percorso, testo_modificato, bom)


# ================================================================================
# STRATO DATI — presentazione delle proprietà in sola lettura
# ================================================================================

def trova_immagine_carta(nome_tipologia: str, chiave_carta: str,
                          dati_carta: Dict[str, Any]) -> Optional[Path]:
    """
    Individua il file immagine sorgente di una carta sotto image/.

    Per i Guerrieri la cartella dipende dalla fazione dichiarata dalla carta (le
    immagini sono divise per Megacorporazione/affiliazione, non per tipologia); per le
    altre tipologie è fissa. La ricerca è tollerante rispetto a maiuscole/minuscole e
    all'estensione del file, perché le immagini provengono da fonti diverse.

    Args:
        nome_tipologia: Tipologia della carta (nome di TipologiaCarte)
        chiave_carta: Chiave della carta nel dizionario, usata se manca `nome`
        dati_carta: Il dizionario della carta

    Returns:
        Il percorso dell'immagine, oppure None se non trovata
    """
    if nome_tipologia == "Guerriero":
        nome_cartella = str(dati_carta.get("fazione") or "").strip()
    else:
        nome_cartella = CARTELLA_IMMAGINI_PER_TIPOLOGIA.get(nome_tipologia, "")

    if not nome_cartella:
        return None

    cartella = CARTELLA_IMMAGINI / nome_cartella
    if not cartella.is_dir():
        return None

    atteso = str(dati_carta.get("nome") or chiave_carta).replace(" ", "_").lower()
    for percorso in cartella.iterdir():
        if (percorso.is_file() and percorso.suffix.lower() in ESTENSIONI_IMMAGINE
                and percorso.stem.lower() == atteso):
            return percorso
    return None


def _formatta_proprieta(valore: Any) -> str:
    """
    Rende ricorsivamente in HTML il valore di una proprietà per il pannello di sola
    lettura: dizionari e liste annidate (abilità, effetti, modificatori, …) diventano
    elenchi puntati indentati; i valori semplici sono restituiti con l'escaping HTML.
    """
    if isinstance(valore, dict):
        if not valore:
            return "<i>—</i>"
        righe = [f"&nbsp;&nbsp;<b>{html.escape(str(k))}:</b> {_formatta_proprieta(v)}"
                 for k, v in valore.items()]
        return "<br>".join(righe)

    if isinstance(valore, (list, tuple)):
        if not valore:
            return "<i>—</i>"
        pezzi = []
        for elemento in valore:
            if isinstance(elemento, dict):
                pezzi.append(
                    "<div style='margin:2px 0 6px 12px; padding-left:6px; "
                    "border-left:2px solid palette(mid)'>" + _formatta_proprieta(elemento) + "</div>")
            else:
                pezzi.append(f"&nbsp;&nbsp;• {html.escape(str(elemento))}")
        return "<br>".join(pezzi)

    if isinstance(valore, bool):
        return "Sì" if valore else "No"

    if valore is None or valore == "":
        return "<i>—</i>"

    return html.escape(str(valore))


def descrizione_html(dati_carta: Dict[str, Any]) -> str:
    """
    Costruisce il pannello di sola lettura con tutte le proprietà della carta tranne
    `nome` (mostrato come titolo altrove) e le quattro proprietà modificabili (che
    hanno i propri controlli editabili).
    """
    righe = []
    for chiave, valore in dati_carta.items():
        if chiave in ("nome", *CAMPI_MODIFICABILI):
            continue
        righe.append(
            f"<div style='margin-bottom:6px'><b>{html.escape(chiave)}:</b><br>"
            f"{_formatta_proprieta(valore)}</div>")
    return "".join(righe) or "<i>Nessuna altra proprietà.</i>"


# ================================================================================
# INTERFACCIA GRAFICA
# ================================================================================

def avvia_interfaccia() -> int:
    """
    Apre la finestra dell'editor.

    Returns:
        Il codice di uscita dell'applicazione
    """
    try:
        from PySide6.QtCore import Qt
        from PySide6.QtGui import QImageReader, QPixmap
        from PySide6.QtWidgets import (
            QAbstractItemView, QApplication, QCheckBox, QFormLayout, QGridLayout, QHBoxLayout,
            QHeaderView, QLabel, QLineEdit, QMainWindow, QMessageBox, QPushButton,
            QSizePolicy, QSpinBox, QSplitter, QTextEdit, QTreeWidget,
            QTreeWidgetItem, QVBoxLayout, QWidget,
        )
    except ImportError:
        print("PySide6 non è installato. Installalo nell'ambiente del progetto con:\n"
              "    .venv/bin/pip install PySide6-Essentials", file=sys.stderr)
        return 1

    def leggi_pixmap(percorso: Path) -> QPixmap:
        """
        Carica l'immagine di una carta applicandone l'orientamento EXIF.

        Alcune scansioni hanno i pixel memorizzati in orizzontale e un tag EXIF
        `Orientation` che ne dichiara la rotazione; `QPixmap(percorso)` da solo non lo
        applicherebbe, e la carta apparirebbe coricata.
        """
        lettore = QImageReader(str(percorso))
        lettore.setAutoTransform(True)
        immagine = lettore.read()
        return QPixmap.fromImage(immagine) if not immagine.isNull() else QPixmap()

    class EtichettaImmagine(QLabel):
        """
        Etichetta che mostra l'immagine della carta adattandola allo spazio disponibile.

        Conserva il pixmap originale e lo riscala a ogni ridimensionamento, senza mai
        far dipendere il proprio `sizeHint` dall'immagine: diversamente, impostare un
        pixmap più grande propagherebbe una richiesta di ingrandimento fino alla
        finestra, che con la finestra massimizzata non può essere soddisfatta.
        """

        def __init__(self) -> None:
            super().__init__()
            self._originale = QPixmap()
            self.setMinimumSize(1, 1)
            self.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
            self.setAlignment(Qt.AlignmentFlag.AlignCenter)

        def imposta_immagine(self, pixmap: Optional[QPixmap]) -> None:
            """Imposta l'immagine da mostrare (None o pixmap nullo per svuotare)."""
            self._originale = pixmap if pixmap is not None else QPixmap()
            self.setText("")
            self._ridisegna()

        def resizeEvent(self, evento) -> None:      # noqa: N802 (nome imposto da Qt)
            super().resizeEvent(evento)
            self._ridisegna()

        def _ridisegna(self) -> None:
            if self._originale.isNull():
                super().setPixmap(QPixmap())
                return
            super().setPixmap(self._originale.scaled(
                self.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            ))

    # Un dizionario per tipologia, caricato una volta sola: le modifiche salvate
    # aggiornano sia il file sorgente sia questa copia in memoria, così la sessione
    # resta coerente con quanto già scritto su disco.
    database_per_tipologia: Dict[str, Dict[str, Dict[str, Any]]] = {
        tipologia.nome: carica_database(tipologia) for tipologia in TIPOLOGIE
    }
    tipologia_per_nome = {tipologia.nome: tipologia for tipologia in TIPOLOGIE}

    applicazione = QApplication.instance() or QApplication(sys.argv)

    finestra = QMainWindow()
    finestra.setWindowTitle("Editor Carte — Proprietà di Gestione Mazzo")
    finestra.resize(1150, 760)

    # ---- Barra di ricerca
    ricerca = QLineEdit()
    ricerca.setPlaceholderText("Cerca una carta per nome…")
    ricerca.setClearButtonEnabled(True)

    # ---- Albero delle carte, raggruppato per tipologia
    elenco = QTreeWidget()
    elenco.setColumnCount(1)
    elenco.setHeaderLabels(["Carta"])
    elenco.setAlternatingRowColors(True)
    elenco.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
    intestazione = elenco.header()
    intestazione.setStretchLastSection(True)
    intestazione.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)

    for tipologia in TIPOLOGIE:
        carte = database_per_tipologia[tipologia.nome]
        nodo_tipologia = QTreeWidgetItem(elenco, [f"{tipologia.nome.upper()}  ({len(carte)} carte)"])
        nodo_tipologia.setFirstColumnSpanned(True)
        for nome_carta in sorted(carte.keys(), key=str.lower):
            figlio = QTreeWidgetItem(nodo_tipologia, [nome_carta])
            figlio.setData(0, Qt.ItemDataRole.UserRole, (tipologia.nome, nome_carta))

    # ---- Immagine della carta selezionata, per una lettura agevole del testo di
    # regolamento stampato sulla carta stessa (il pannello a destra ne riporta solo
    # i campi strutturati del database).
    immagine = EtichettaImmagine()
    immagine.setStyleSheet("border: 1px solid palette(mid); background: palette(base);")
    immagine.setText("Seleziona una carta")

    colonna_immagine = QWidget()
    colonna_immagine.setMinimumWidth(220)
    disposizione_immagine = QVBoxLayout(colonna_immagine)
    disposizione_immagine.setContentsMargins(0, 0, 0, 0)
    disposizione_immagine.addWidget(immagine, stretch=1)

    # ---- Pannello di dettaglio: titolo, campi editabili, proprietà in sola lettura
    titolo = QLabel()
    titolo.setStyleSheet("font-size:14pt; font-weight:bold;")
    titolo.setWordWrap(True)

    campo_valore_strategico = QSpinBox()
    campo_valore_strategico.setRange(*LIMITI_CAMPI["valore_strategico"])
    campo_quantita = QSpinBox()
    campo_quantita.setRange(*LIMITI_CAMPI["quantita"])
    campo_quantita_minima = QSpinBox()
    campo_quantita_minima.setRange(*LIMITI_CAMPI["quantita_minima_consigliata"])
    campo_fondamentale = QCheckBox("Carta fondamentale per la creazione del mazzo")

    # Requisiti d'espansione: una casella per espansione con carte, nell'ordine di uscita. Una carta con
    # requisiti è disponibile solo se TUTTE le espansioni spuntate sono in uso
    # (`filtra_carte_per_espansioni`); scegliendo un'espansione si usano anche le precedenti.
    caselle_requisiti = {nome: QCheckBox(nome) for nome in ORDINE_ESPANSIONI}
    riga_requisiti = QWidget()
    disposizione_requisiti = QGridLayout(riga_requisiti)     # su due righe: non allarga il pannello
    disposizione_requisiti.setContentsMargins(0, 0, 0, 0)
    for posto, casella in enumerate(caselle_requisiti.values()):
        disposizione_requisiti.addWidget(casella, posto // 3, posto % 3)
    disposizione_requisiti.setColumnStretch(3, 1)
    etichetta_disponibilita = QLabel("")
    etichetta_disponibilita.setWordWrap(True)

    contenitore_requisiti = QWidget()
    disposizione_contenitore = QVBoxLayout(contenitore_requisiti)
    disposizione_contenitore.setContentsMargins(0, 0, 0, 0)
    disposizione_contenitore.addWidget(riga_requisiti)
    disposizione_contenitore.addWidget(etichetta_disponibilita)

    modulo_editabile = QFormLayout()
    modulo_editabile.addRow("Valore strategico:", campo_valore_strategico)
    modulo_editabile.addRow("Quantità posseduta:", campo_quantita)
    modulo_editabile.addRow("Quantità minima consigliata:", campo_quantita_minima)
    modulo_editabile.addRow("", campo_fondamentale)
    modulo_editabile.addRow("Richiede le espansioni:", contenitore_requisiti)

    pulsante_salva = QPushButton("Salva modifiche")
    pulsante_salva.setEnabled(False)
    stato_salvataggio = QLabel("")
    stato_salvataggio.setWordWrap(True)

    riga_salvataggio = QWidget()
    disposizione_salvataggio = QHBoxLayout(riga_salvataggio)
    disposizione_salvataggio.setContentsMargins(0, 0, 0, 0)
    disposizione_salvataggio.addWidget(pulsante_salva)
    disposizione_salvataggio.addWidget(stato_salvataggio, stretch=1)

    proprieta = QTextEdit()
    proprieta.setReadOnly(True)
    proprieta.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

    pannello = QWidget()
    disposizione_pannello = QVBoxLayout(pannello)
    disposizione_pannello.addWidget(titolo)
    disposizione_pannello.addLayout(modulo_editabile)
    disposizione_pannello.addWidget(riga_salvataggio)
    disposizione_pannello.addWidget(QLabel("<b>Altre proprietà (sola lettura):</b>"))
    disposizione_pannello.addWidget(proprieta, stretch=1)

    # ---- Stato della selezione corrente, per salvare e per rilevare modifiche pendenti
    carta_corrente: Dict[str, Optional[Any]] = {"tipologia": None, "chiave": None}
    modificato = {"valore": False}

    def requisiti_spuntati() -> List[str]:
        return [nome for nome, casella in caselle_requisiti.items() if casella.isChecked()]

    def valori_correnti() -> Dict[str, Any]:
        return {
            "valore_strategico": campo_valore_strategico.value(),
            "quantita": campo_quantita.value(),
            "quantita_minima_consigliata": campo_quantita_minima.value(),
            "fondamentale": campo_fondamentale.isChecked(),
            CAMPO_REQUISITI: requisiti_spuntati(),
        }

    def aggiorna_disponibilita(dati: Dict[str, Any]) -> None:
        """Dice da quale scelta di espansione la carta compare, dati il suo set e i requisiti spuntati."""
        minima = espansione_minima(dati.get("set_espansione", ""), requisiti_spuntati())
        etichetta_disponibilita.setText(
            f"Compare scegliendo almeno: {minima} (con le precedenti)" if minima
            else "Mai disponibile: il set della carta non è tra le espansioni con carte")

    def segna_modificato() -> None:
        modificato["valore"] = True
        pulsante_salva.setEnabled(True)
        stato_salvataggio.setText("Modifiche non salvate.")

    campo_valore_strategico.valueChanged.connect(lambda _: segna_modificato())
    campo_quantita.valueChanged.connect(lambda _: segna_modificato())
    campo_quantita_minima.valueChanged.connect(lambda _: segna_modificato())
    campo_fondamentale.toggled.connect(lambda _: segna_modificato())

    def al_cambio_requisiti() -> None:
        segna_modificato()
        if carta_corrente["tipologia"] is not None:
            aggiorna_disponibilita(database_per_tipologia[carta_corrente["tipologia"]][carta_corrente["chiave"]])

    for casella in caselle_requisiti.values():
        casella.toggled.connect(lambda _: al_cambio_requisiti())

    def carica_carta_nei_campi(nome_tipologia: str, chiave_carta: str) -> None:
        """Popola titolo, campi editabili e pannello di sola lettura per una carta."""
        dati = database_per_tipologia[nome_tipologia][chiave_carta]

        campi_bloccati = (campo_valore_strategico, campo_quantita, campo_quantita_minima,
                          campo_fondamentale, *caselle_requisiti.values())
        for campo in campi_bloccati:
            campo.blockSignals(True)
        campo_valore_strategico.setValue(int(dati.get("valore_strategico", 0) or 0))
        campo_quantita.setValue(int(dati.get("quantita", 0) or 0))
        campo_quantita_minima.setValue(int(dati.get("quantita_minima_consigliata", 0) or 0))
        campo_fondamentale.setChecked(bool(dati.get("fondamentale", False)))
        for nome, casella in caselle_requisiti.items():
            casella.setChecked(nome in (dati.get(CAMPO_REQUISITI) or []))
        for campo in campi_bloccati:
            campo.blockSignals(False)
        aggiorna_disponibilita(dati)

        titolo.setText(f"{dati.get('nome', chiave_carta)}  <span style='font-weight:normal; "
                        f"font-size:10pt'>({nome_tipologia})</span>")
        proprieta.setHtml(descrizione_html(dati))

        percorso_immagine = trova_immagine_carta(nome_tipologia, chiave_carta, dati)
        pixmap = leggi_pixmap(percorso_immagine) if percorso_immagine else QPixmap()
        if not pixmap.isNull():
            immagine.imposta_immagine(pixmap)
        else:
            immagine.imposta_immagine(None)
            immagine.setText("Immagine non disponibile")

        carta_corrente["tipologia"] = nome_tipologia
        carta_corrente["chiave"] = chiave_carta
        modificato["valore"] = False
        pulsante_salva.setEnabled(False)
        stato_salvataggio.setText("")

    def salva_modifiche() -> None:
        nome_tipologia = carta_corrente["tipologia"]
        chiave_carta = carta_corrente["chiave"]
        if nome_tipologia is None or chiave_carta is None:
            return

        tipologia = tipologia_per_nome[nome_tipologia]
        dati = database_per_tipologia[nome_tipologia][chiave_carta]
        nuovi_valori = valori_correnti()

        errori = []
        for campo, nuovo_valore in nuovi_valori.items():
            if dati.get(campo, [] if campo == CAMPO_REQUISITI else None) == nuovo_valore:
                continue  # invariato (per i requisiti, chiave assente = lista vuota): il file non si tocca
            try:
                scrivi_campo_carta(tipologia, chiave_carta, campo, nuovo_valore)
                dati[campo] = nuovo_valore
            except Exception as errore:  # noqa: BLE001 — va riportato in interfaccia
                errori.append(f"{campo}: {errore}")

        if errori:
            stato_salvataggio.setText("❌ " + "; ".join(errori))
            QMessageBox.warning(finestra, "Errore nel salvataggio",
                                 "Alcune modifiche non sono state salvate:\n" + "\n".join(errori))
            return

        modificato["valore"] = False
        pulsante_salva.setEnabled(False)
        stato_salvataggio.setText(f"✅ Modifiche salvate in {tipologia.file}")

    pulsante_salva.clicked.connect(salva_modifiche)

    def cambia_selezione(elemento: Optional[QTreeWidgetItem],
                          precedente: Optional[QTreeWidgetItem]) -> None:
        """
        Cambia la carta mostrata, chiedendo conferma se ci sono modifiche pendenti.

        Riportare la selezione sull'elemento precedente in caso di annullamento
        richiede di bloccare temporaneamente il segnale, altrimenti la chiamata a
        `setCurrentItem` qui dentro rientrerebbe in questo stesso gestore.
        """
        dati_utente = elemento.data(0, Qt.ItemDataRole.UserRole) if elemento is not None else None

        if dati_utente is None:  # nodo di raggruppamento: nessuna carta da mostrare
            titolo.setText("")
            proprieta.setHtml("")
            immagine.imposta_immagine(None)
            immagine.setText("Seleziona una carta")
            carta_corrente["tipologia"] = None
            carta_corrente["chiave"] = None
            modificato["valore"] = False
            pulsante_salva.setEnabled(False)
            return

        if modificato["valore"]:
            scelta = QMessageBox.question(
                finestra, "Modifiche non salvate",
                "Ci sono modifiche non salvate su questa carta. Vuoi salvarle prima di continuare?",
                QMessageBox.StandardButton.Save | QMessageBox.StandardButton.Discard
                | QMessageBox.StandardButton.Cancel,
                QMessageBox.StandardButton.Save)
            if scelta == QMessageBox.StandardButton.Cancel:
                elenco.blockSignals(True)
                elenco.setCurrentItem(precedente)
                elenco.blockSignals(False)
                return
            if scelta == QMessageBox.StandardButton.Save:
                salva_modifiche()

        nome_tipologia, chiave_carta = dati_utente
        carica_carta_nei_campi(nome_tipologia, chiave_carta)

    elenco.currentItemChanged.connect(cambia_selezione)

    def applica_ricerca(testo: str) -> None:
        """Nasconde le carte il cui nome non contiene il testo cercato."""
        cercato = testo.strip().lower()
        for indice in range(elenco.topLevelItemCount()):
            nodo_tipologia = elenco.topLevelItem(indice)
            visibili = 0
            for indice_figlio in range(nodo_tipologia.childCount()):
                figlio = nodo_tipologia.child(indice_figlio)
                corrisponde = not cercato or cercato in figlio.text(0).lower()
                figlio.setHidden(not corrisponde)
                visibili += int(corrisponde)
            nodo_tipologia.setHidden(visibili == 0)

    ricerca.textChanged.connect(applica_ricerca)

    # ---- Assembla la finestra
    colonna_sinistra = QWidget()
    disposizione_sinistra = QVBoxLayout(colonna_sinistra)
    disposizione_sinistra.setContentsMargins(0, 0, 0, 0)
    disposizione_sinistra.addWidget(ricerca)
    disposizione_sinistra.addWidget(elenco, stretch=1)

    divisore = QSplitter(Qt.Orientation.Horizontal)
    divisore.addWidget(colonna_sinistra)
    divisore.addWidget(pannello)
    divisore.addWidget(colonna_immagine)
    divisore.setStretchFactor(0, 2)
    divisore.setStretchFactor(1, 3)
    divisore.setStretchFactor(2, 3)
    # Senza dimensioni iniziali esplicite lo splitter, alla prima apertura, tende ad
    # assegnare pochissima larghezza alla colonna immagine: il suo QLabel ha
    # QSizePolicy.Ignored (necessario per poter restringere l'immagine oltre il suo
    # sizeHint) e nessun testo/contenuto largo che ne suggerisca una dimensione,
    # mentre albero e pannello proprietà arrivano già con una richiesta di spazio
    # concreta. Le proporzioni qui sono quelle desiderate a finestra appena aperta;
    # da lì in poi l'utente può ridimensionare liberamente le tre colonne.
    divisore.setSizes([320, 510, 320])

    finestra.setCentralWidget(divisore)
    finestra.show()

    elenco.expandAll()
    elenco.setFocus()

    return applicazione.exec()


# ================================================================================
# AVVIO DA RIGA DI COMANDO
# ================================================================================

def main() -> int:
    """Punto di ingresso da riga di comando."""
    return avvia_interfaccia()


if __name__ == "__main__":
    raise SystemExit(main())
