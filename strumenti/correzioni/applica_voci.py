#!/usr/bin/env python3
"""
Applica ai database delle carte (source/data_base_cards/Database_*.py) un elenco di
correzioni puntuali, una voce per campo.

Ogni voce è `{id, modulo, chiave, campo, attuale, proposto, ...}` (vedi README.md).
Lo script modifica il sorgente in modo chirurgico: individua con `ast` lo span esatto del
valore del campo e lo sostituisce, lasciando invariato tutto il resto del file.

Operazioni (campo `operazione` della voce, `sostituisci` se assente):
  - `sostituisci`: il valore di un campo, anche annidato (`abilita[1].nome`, `stats.valore`),
    scalare oppure lista/dizionario di letterali; `attuale` e `proposto` sono i due valori;
  - `rimuovi_elemento`: toglie un elemento da una lista (`campo` finisce con `[indice]`,
    `attuale` è l'elemento atteso, `proposto` la lista attesa dopo la rimozione); se era l'ultimo
    la lista resta `[]`;
  - `inserisci_elemento`: aggiunge un elemento a una lista (`campo` finisce con `[i]`, la posizione
    d'inserimento, `[N]` per accodare; `attuale` è la lista attesa PRIMA, `proposto` l'elemento da
    inserire); una lista vuota o con un elemento per riga si scrive su più righe, con l'indentazione
    del file;
  - `rimuovi_carta`: toglie una carta dal database (`attuale` è il suo campo `nome`);
  - `rinomina_chiave`: cambia la chiave della carta (`chiave` -> `proposto`); il campo `nome`
    interno si cambia con una voce `sostituisci` a parte, che usa la chiave nuova.

Garanzie:
  - una voce si applica solo se `attuale` coincide con il valore che il campo ha in quel
    momento (dopo le voci precedenti dello stesso file); altrimenti è saltata e segnalata;
  - dopo ogni sostituzione il file viene riletto con `ast.parse` e il valore ottenuto deve
    essere esattamente `proposto`; se non lo è, la voce è saltata;
  - un file viene scritto su disco solo alla fine, dopo che tutte le sue voci sono state
    elaborate, e solo se qualcosa è cambiato; con `--a-secco` non si scrive nulla;
  - oltre alla modifica attesa, il resto del database deve restare identico (stesse carte,
    stesso ordine, stessi campi, confronto sull'albero `ast`), altrimenti la voce è saltata;
    le operazioni di rimozione non possono portare via un commento;
  - le voci malformate (chiavi mancanti, operazione o percorso non validi) fermano lo script PRIMA di leggere o scrivere
    qualunque file;
  - fine riga (LF o CRLF) e BOM dei file si conservano byte per byte;
  - le voci non vengono mai forzate: nessuna modifica «per far tornare i conti».

Tre esiti per voce: applicata; già applicata (il valore corrente è già `proposto`, oppure
è quello di una voce successiva sullo stesso campo, come nelle normalizzazioni); saltata
(discordanza vera: carta o campo assenti, `attuale` diverso, sintassi rotta). Solo le
saltate danno codice di uscita 1: rieseguire lo script sul repository già corretto, con
gli stessi file di voci nello stesso ordine, esce con 0.

Uso (dalla radice del repository):

    python3 strumenti/correzioni/applica_voci.py strumenti/correzioni/lotto_01.json --a-secco
    python3 strumenti/correzioni/applica_voci.py strumenti/correzioni/lotto_01.json

Codice di uscita: 0 se nessuna voce è stata saltata, 1 se almeno una lo è, 2 se un file
di voci è malformato.

Limiti noti (si estendono nei lotti che ne hanno bisogno): nessun inserimento di campi o carte; i valori da sostituire devono essere letterali, con l'eccezione dei nomi di `NOMI_NOTI` (`DOOMTROOPER`, letto come la lista delle sette fazioni).
"""

from __future__ import annotations

import argparse
import ast
import copy
import io
import json
import re
import sys
import tokenize
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

RADICE_PROGETTO = Path(__file__).resolve().parents[2]
if str(RADICE_PROGETTO) not in sys.path:
    sys.path.insert(0, str(RADICE_PROGETTO))

# Riuso dello strato dati dell'editor (si importa senza Qt).
from source.gui.editor_carte_gui import (  # noqa: E402
    CARTELLA_DATABASE,
    TIPOLOGIE,
    PosizioniAst,
    _trova_nodo_database,
    _trova_valore,
)

# `modulo` della voce (es. «Database_Speciale») -> (file, variabile del dizionario)
DATABASE_PER_MODULO: Dict[str, Tuple[str, str]] = {
    t.file[:-3]: (t.file, t.variabile) for t in TIPOLOGIE
}


def _legge(percorso: Path) -> Tuple[str, bool]:
    """Il testo del file senza traduzione dei fine riga, e se aveva il BOM (tolto)."""
    grezzo = percorso.read_bytes()
    bom = grezzo.startswith(b"\xef\xbb\xbf")
    return grezzo[3:].decode("utf-8") if bom else grezzo.decode("utf-8"), bom


def _scrive(percorso: Path, testo: str, bom: bool) -> None:
    percorso.write_bytes((b"\xef\xbb\xbf" if bom else b"") + testo.encode("utf-8"))


def _uguali(a: Any, b: Any) -> bool:
    """Uguaglianza che tiene conto del tipo, anche dentro liste e dizionari: 1 e True sono diversi."""
    if type(a) is not type(b):
        return False
    if isinstance(a, list):
        return len(a) == len(b) and all(_uguali(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        return list(a) == list(b) and all(_uguali(a[k], b[k]) for k in a)
    return a == b


def _letterale(valore: Any) -> str:
    """Il valore come letterale Python. Le stringhe vanno tra doppi apici, come nei database."""
    if isinstance(valore, str):
        return json.dumps(valore, ensure_ascii=False)
    return repr(valore)


OPERAZIONI = ("sostituisci", "rimuovi_elemento", "inserisci_elemento", "rimuovi_carta", "rinomina_chiave")

# Chiavi obbligatorie per operazione (`modulo` e `chiave` servono sempre).
CHIAVI_OBBLIGATORIE = {
    "sostituisci": ("modulo", "chiave", "campo", "attuale", "proposto"),
    "rimuovi_elemento": ("modulo", "chiave", "campo", "attuale", "proposto"),
    "inserisci_elemento": ("modulo", "chiave", "campo", "attuale", "proposto"),
    "rimuovi_carta": ("modulo", "chiave", "attuale"),
    "rinomina_chiave": ("modulo", "chiave", "proposto"),
}

_SEGMENTO = re.compile(r"([A-Za-z_][A-Za-z0-9_]*)|\[(\d+)\]")


def _percorso(campo: str) -> List[Tuple[str, Any]]:
    """
    Scompone un percorso come `abilita[1].nome` in [("k", "abilita"), ("i", 1), ("k", "nome")].
    ValueError se la sintassi non è valida (la voce è considerata malformata).
    """
    if not isinstance(campo, str) or not campo:
        raise ValueError(f"percorso non valido: {campo!r}")
    segmenti: List[Tuple[str, Any]] = []
    for parte in campo.split("."):
        posizione = 0
        if not parte:
            raise ValueError(f"percorso non valido: {campo!r}")
        while posizione < len(parte):
            m = _SEGMENTO.match(parte, posizione)
            if m is None or (m.group(2) is not None and posizione == 0):
                raise ValueError(f"percorso non valido: {campo!r}")
            segmenti.append(("k", m.group(1)) if m.group(1) is not None else ("i", int(m.group(2))))
            posizione = m.end()
    return segmenti


def _controlla_voci(voci: List[Dict[str, Any]]) -> None:
    """Ferma tutto, prima di toccare qualunque file, se una voce è malformata."""
    for posizione, voce in enumerate(voci, start=1):
        if not isinstance(voce, dict):
            raise ValueError(f"voce n. {posizione}: non è un oggetto")
        etichetta = f"voce n. {posizione} ({voce.get('id', 'senza id')})"
        operazione = voce.get("operazione", "sostituisci")
        if operazione not in OPERAZIONI:
            raise ValueError(f"{etichetta}: operazione sconosciuta {operazione!r}")
        mancanti = [k for k in CHIAVI_OBBLIGATORIE[operazione] if k not in voce]
        if mancanti:
            raise ValueError(f"{etichetta}: mancano {', '.join(mancanti)}")
        if "campo" in CHIAVI_OBBLIGATORIE[operazione]:
            try:
                percorso = _percorso(voce["campo"])
            except ValueError as errore:
                raise ValueError(f"{etichetta}: {errore}") from None
            if operazione in ("rimuovi_elemento", "inserisci_elemento") and percorso[-1][0] != "i":
                raise ValueError(f"{etichetta}: `{operazione}` vuole un percorso che finisce con [indice]")
            if operazione == "sostituisci" and percorso[-1][0] != "k":
                raise ValueError(f"{etichetta}: `sostituisci` vuole un percorso che finisce con un campo "
                                 "(per togliere un elemento di lista c'è `rimuovi_elemento`)")
        if operazione == "rinomina_chiave" and not (isinstance(voce["proposto"], str) and voce["proposto"]):
            raise ValueError(f"{etichetta}: `proposto` deve essere la nuova chiave (testo non vuoto)")
        if operazione == "rimuovi_elemento" and not isinstance(voce["proposto"], list):
            raise ValueError(f"{etichetta}: per `rimuovi_elemento` `proposto` è la lista attesa dopo la rimozione")
        if operazione == "inserisci_elemento" and not isinstance(voce["attuale"], list):
            raise ValueError(f"{etichetta}: per `inserisci_elemento` `attuale` è la lista attesa prima dell'inserimento")
    rinomine = _mappa_rinomine(voci)
    for (modulo, vecchia), _ in rinomine.items():
        _, catena = _segui_rinomine(modulo, vecchia, rinomine, ())
        if catena[-1] in catena[:-1]:
            raise ValueError(f"catena di rinomine circolare: {' -> '.join(map(repr, catena))}")


def _mappa_rinomine(voci: List[Dict[str, Any]]) -> Dict[Tuple[str, str], str]:
    return {(v["modulo"], v["chiave"]): v["proposto"] for v in voci if v.get("operazione") == "rinomina_chiave"}


def _segui_rinomine(modulo: str, chiave: str, rinomine: Dict[Tuple[str, str], str], presenti
                    ) -> Tuple[Optional[str], List[str]]:
    """
    Segue le rinomine A -> B -> C a partire da `chiave`. Restituisce (prima chiave tra `presenti`
    incontrata dopo `chiave`, oppure None; l'elenco dei nomi toccati dalla catena). La catena si
    ferma se ritorna su un nome già visto (ciclo): l'ultimo nome dell'elenco è allora ripetuto.
    """
    catena = [chiave]
    while (modulo, catena[-1]) in rinomine:
        successivo = rinomine[(modulo, catena[-1])]
        catena.append(successivo)
        if successivo in catena[:-1]:
            return None, catena
        if successivo in presenti:
            return successivo, catena
    return None, catena


# --- lettura dell'albero -----------------------------------------------------------------

class _NonTrovato(Exception):
    """Carta, campo o indice assenti."""


def _carta(albero: ast.Module, variabile: str, chiave: str) -> Tuple[ast.Dict, ast.Dict]:
    nodo_database = _trova_nodo_database(albero, variabile)
    nodo_carta = _trova_valore(nodo_database, chiave)
    if nodo_carta is None or not isinstance(nodo_carta, ast.Dict):
        raise _NonTrovato("carta non trovata nel database")
    return nodo_database, nodo_carta


def _risolvi(nodo: ast.expr, percorso: List[Tuple[str, Any]]) -> ast.expr:
    """Il nodo raggiunto seguendo il percorso a partire dal dizionario della carta."""
    for tipo, parte in percorso:
        if tipo == "k":
            figlio = _trova_valore(nodo, parte) if isinstance(nodo, ast.Dict) else None
            if figlio is None:
                raise _NonTrovato("campo non trovato sulla carta")
        else:
            if not isinstance(nodo, ast.List) or parte >= len(nodo.elts):
                raise _NonTrovato(f"indice [{parte}] non trovato nella lista")
            figlio = nodo.elts[parte]
        nodo = figlio
    return nodo


# Nomi che i database usano al posto di un letterale e che una voce può leggere e scrivere come lista
# (un test li confronta con i valori veri di `source.cards.Guerriero`).
NOMI_NOTI = {"DOOMTROOPER": ["Bauhaus", "Mishima", "Cybertronic", "Imperiale", "Capitol", "Mercenario", "Fratellanza"]}


class _SostituisciNomiNoti(ast.NodeTransformer):
    """Sostituisce i nomi di NOMI_NOTI, ovunque stiano nel valore, con la lista di letterali che valgono."""

    def visit_Name(self, nodo: ast.Name) -> ast.AST:
        if nodo.id in NOMI_NOTI:
            return ast.List(elts=[ast.Constant(v) for v in NOMI_NOTI[nodo.id]], ctx=ast.Load())
        return nodo


def _letterale_di(nodo: ast.expr) -> Any:
    """Il valore del nodo; un nome di NOMI_NOTI, anche dentro una lista o un dizionario, vale la sua lista."""
    try:
        return ast.literal_eval(_SostituisciNomiNoti().visit(copy.deepcopy(nodo)))
    except (ValueError, SyntaxError):
        raise _NonTrovato(f"il valore non è un letterale semplice ({type(nodo).__name__})") from None


def _valore_corrente(testo: str, variabile: str, chiave: str, campo: str) -> Tuple[Any, Any]:
    """(nodo, valore) del campo (anche annidato); `nodo` è None se non lo si trova, e il secondo
    elemento è allora il motivo."""
    try:
        _, nodo_carta = _carta(ast.parse(testo), variabile, chiave)
        nodo = _risolvi(nodo_carta, _percorso(campo))
        return nodo, _letterale_di(nodo)
    except _NonTrovato as errore:
        return None, str(errore)


# --- scrittura -----------------------------------------------------------------------------

_Posizioni = PosizioniAst      # una sola traduzione (riga, colonna in byte) -> carattere, condivisa con l'editor


def _commenti(testo: str) -> List[str]:
    return [t.string for t in tokenize.generate_tokens(io.StringIO(testo).readline) if t.type == tokenize.COMMENT]


def _render(valore: Any) -> str:
    """Il valore come letterale Python su una riga (liste e dizionari compresi)."""
    if isinstance(valore, list):
        return "[" + ", ".join(_render(v) for v in valore) + "]"
    if isinstance(valore, dict):
        return "{" + ", ".join(f"{_render(k)}: {_render(v)}" for k, v in valore.items()) + "}"
    return _letterale(valore)


def _togli_elemento(testo: str, lista: ast.List, indice: int) -> str:
    """Toglie l'elemento `indice` dal letterale di lista, con la sua virgola."""
    pos = _Posizioni(testo)
    elementi = lista.elts
    if len(elementi) == 1:
        a, b, sostituto = pos.inizio(lista), pos.fine(lista), "[]"
    elif indice < len(elementi) - 1:
        a, b, sostituto = pos.inizio(elementi[indice]), pos.inizio(elementi[indice + 1]), ""
    else:
        a, b, sostituto = pos.fine(elementi[indice - 1]), pos.fine(elementi[indice]), ""
    return testo[:a] + sostituto + testo[b:]


def _elemento_su_piu_righe(valore: Any, rientro: str, unita: str, a_capo: str) -> str:
    """Un elemento di lista come lo scrivono i database: un dizionario ha una chiave per riga."""
    if not isinstance(valore, dict) or not valore:
        return _render(valore)
    righe = [f"{rientro}{unita}{_render(k)}: {_render(v)}" for k, v in valore.items()]
    return "{" + a_capo + ("," + a_capo).join(righe) + a_capo + rientro + "}"


def _inserisci_elemento(testo: str, lista: ast.List, indice: int, elemento: Any) -> str:
    """
    Inserisce `elemento` in posizione `indice` (`len` = in fondo). Una lista vuota, o con ogni elemento
    su una riga sua (col rientro del primo), si scrive su più righe con l'indentazione del file (4 spazi o una tabulazione per
    livello); una lista su una riga sola resta su una riga.
    Se la riga dell'ultimo elemento termina con un commento, accodando il nuovo elemento va sulla riga dopo
    e il commento resta all'ultimo.
    """
    pos = _Posizioni(testo)
    a_capo = "\r\n" if "\r\n" in testo else "\n"
    elementi = lista.elts
    riga_lista = testo[pos.inizio_riga(pos.inizio(lista)):pos.inizio(lista)]
    rientro_lista = riga_lista[:len(riga_lista) - len(riga_lista.lstrip())]
    unita = "\t" if rientro_lista.startswith("\t") else "    "
    if not elementi:
        rientro = rientro_lista + unita
        corpo = rientro + _elemento_su_piu_righe(elemento, rientro, unita, a_capo)
        return (testo[:pos.inizio(lista)] + "[" + a_capo + corpo + a_capo + rientro_lista + "]"
                + testo[pos.fine(lista):])
    inizi_riga = [testo[pos.inizio_riga(pos.inizio(e)):pos.inizio(e)] for e in elementi]
    if all(not prima.strip() for prima in inizi_riga):
        rientro = inizi_riga[0]
        scritto = _elemento_su_piu_righe(elemento, rientro, unita, a_capo)
        if indice < len(elementi):
            punto = pos.inizio(elementi[indice])
            return testo[:punto] + scritto + "," + a_capo + rientro + testo[punto:]
        punto = pos.fine(elementi[-1])
        fine_riga = testo.find("\n", punto)
        fine_riga = len(testo) if fine_riga < 0 else fine_riga
        if testo[fine_riga - 1:fine_riga] == "\r":
            fine_riga -= 1
        if re.match(r"[ \t]*,?[ \t]*#", testo[punto:fine_riga]):
            # Un commento chiude la riga dell'ultimo elemento: resta con quell'elemento. Il nuovo va
            # sulla riga dopo (con la virgola finale se l'ultimo ce l'aveva, altrimenti si aggiunge
            # all'ultimo).
            con_virgola = testo[punto:fine_riga].lstrip(" \t").startswith(",")
            return (testo[:punto] + ("" if con_virgola else ",") + testo[punto:fine_riga] + a_capo + rientro
                    + scritto + ("," if con_virgola else "") + testo[fine_riga:])
        return testo[:punto] + "," + a_capo + rientro + scritto + testo[punto:]
    scritto = _render(elemento)
    if indice < len(elementi):
        punto = pos.inizio(elementi[indice])
        return testo[:punto] + scritto + ", " + testo[punto:]
    punto = pos.fine(elementi[-1])
    return testo[:punto] + ", " + scritto + testo[punto:]


def _stati_con_voci_successive(lista_attesa: List[Any], percorso_lista: List[Tuple[str, Any]],
                               voce: Dict[str, Any], successive: List[Dict[str, Any]]) -> List[List[Any]]:
    """
    Le liste che si ottengono applicando a `lista_attesa`, una dopo l'altra, le voci successive sulla
    stessa carta che toccano quella lista o qualcosa al suo interno (`sostituisci`, `inserisci_elemento`,
    `rimuovi_elemento`). Una lista già così è «già applicata»: l'inserimento è stato fatto e una voce
    dopo ha cambiato la lista (come per `sostituisci`, che accetta il `proposto` di una voce successiva).
    Si ferma alla prima voce che non si riesce a simulare.
    """
    stati: List[List[Any]] = []
    stato = copy.deepcopy(lista_attesa)
    for v in successive:
        if v.get("modulo") != voce["modulo"] or v.get("chiave") != voce["chiave"]:
            continue
        operazione = v.get("operazione", "sostituisci")
        if operazione not in ("sostituisci", "inserisci_elemento", "rimuovi_elemento"):
            continue
        try:
            percorso = _percorso(v["campo"])
        except (ValueError, KeyError):
            continue
        if percorso[:len(percorso_lista)] != percorso_lista:
            continue
        resto = percorso[len(percorso_lista):]
        try:
            if not resto:                       # `sostituisci` dell'intero campo lista
                if not isinstance(v["proposto"], list):
                    break
                stato = copy.deepcopy(v["proposto"])
            else:
                contenitore = stato
                for _, parte in resto[:-1]:
                    contenitore = contenitore[parte]
                ultimo = resto[-1][1]
                if operazione == "sostituisci":
                    contenitore[ultimo] = copy.deepcopy(v["proposto"])
                elif operazione == "inserisci_elemento":
                    contenitore.insert(ultimo, copy.deepcopy(v["proposto"]))
                else:
                    del contenitore[ultimo]
        except (KeyError, IndexError, TypeError):
            break
        stati.append(copy.deepcopy(stato))
    return stati


def _togli_carta(testo: str, nodo_database: ast.Dict, indice: int) -> Optional[str]:
    """
    Toglie la voce `indice` del dizionario: dall'inizio della riga della chiave alla riga
    che chiude il valore (virgola compresa), più una riga vuota di separazione se segue.
    None se la carta non sta su righe sue (qualcos'altro condivide la riga).
    """
    pos = _Posizioni(testo)
    chiave, valore = nodo_database.keys[indice], nodo_database.values[indice]
    a = pos.inizio_riga(pos.inizio(chiave))
    if testo[a:pos.inizio(chiave)].strip():
        return None
    b = pos.fine(valore)
    m = re.match(r"[ \t]*,?[ \t]*\r?\n", testo[b:])
    if m is None:
        return None
    b += m.end()
    n = re.match(r"[ \t]*\r?\n", testo[b:])
    if n is not None:
        b += n.end()
    elif indice == len(nodo_database.keys) - 1:
        # ultima carta: la riga vuota che la separava dalla precedente non serve più
        m = re.search(r"\n[ \t]*\r?\n$", testo[:a])
        if m is not None:
            a = m.start() + 1
    return testo[:a] + testo[b:]


def _impronta(testo: str, variabile: str) -> Dict[Any, Dict[Any, str]]:
    """Per ogni carta, l'impronta (ast.dump) di ogni suo campo di primo livello."""
    nodo_database = _trova_nodo_database(ast.parse(testo), variabile)
    risultato: Dict[Any, Dict[Any, str]] = {}
    for k, v in zip(nodo_database.keys, nodo_database.values):
        if isinstance(v, ast.Dict):
            risultato[k.value] = {c.value: ast.dump(x) for c, x in zip(v.keys, v.values)}
        else:
            risultato[k.value] = {None: ast.dump(v)}
    return risultato


def _resto_invariato(prima: str, dopo: str, variabile: str, operazione: str, chiave: str,
                     campo_radice: Optional[str], chiave_nuova: Optional[str] = None) -> Optional[str]:
    """
    Verifica che, oltre alla modifica attesa, il database sia identico (stesse carte, stesso
    ordine, stessi campi). Restituisce il motivo della discordanza, o None se va bene.
    """
    p, d = _impronta(prima, variabile), _impronta(dopo, variabile)
    if operazione == "rimuovi_carta":
        atteso = [k for k in p if k != chiave]
    elif operazione == "rinomina_chiave":
        atteso = [chiave_nuova if k == chiave else k for k in p]
    else:
        atteso = list(p)
    if list(d) != atteso:
        return "dopo la modifica l'elenco delle carte non è quello atteso"
    for k, campi in d.items():
        k_prima = chiave if (operazione == "rinomina_chiave" and k == chiave_nuova) else k
        if k_prima == chiave and operazione in ("sostituisci", "rimuovi_elemento", "inserisci_elemento"):
            vecchi = {c: x for c, x in p[k_prima].items() if c != campo_radice}
            nuovi = {c: x for c, x in campi.items() if c != campo_radice}
            if list(p[k_prima]) != list(campi) or vecchi != nuovi:
                return "dopo la modifica altri campi della carta sono cambiati"
        elif p[k_prima] != campi:
            return "dopo la modifica altre carte o campi sono cambiati"
    return None


def _radice_come_atteso(prima: str, dopo: str, variabile: str, chiave: str, percorso: List[Tuple[str, Any]],
                        operazione: str, proposto: Any) -> Optional[str]:
    """
    `_resto_invariato` guarda i campi di primo livello e lascia fuori quello toccato. Qui si
    controlla anche quello: letto prima e dopo come valore, deve differire solo nel punto del
    percorso (sostituito con `proposto`, con l'elemento tolto o con quello inserito). Dà il motivo della discordanza.
    I nomi di `NOMI_NOTI` (DOOMTROOPER) si leggono come in `_letterale_di`. Se il campo contiene qualcosa
    che non è né un letterale né un nome noto il confronto non è possibile e la verifica resta quella
    di `_resto_invariato` (limite documentato nel README).
    """
    radice = percorso[0][1]
    try:
        vecchio = _letterale_di(_trova_valore(_carta(ast.parse(prima), variabile, chiave)[1], radice))
        nuovo = _letterale_di(_trova_valore(_carta(ast.parse(dopo), variabile, chiave)[1], radice))
    except (ValueError, SyntaxError, _NonTrovato, TypeError):
        return None
    atteso = copy.deepcopy(vecchio)
    try:
        if len(percorso) == 1:
            atteso = proposto
        else:
            contenitore = atteso
            for _, parte in percorso[1:-1]:
                contenitore = contenitore[parte]
            ultimo = percorso[-1][1]
            if operazione == "sostituisci":
                contenitore[ultimo] = proposto
            elif operazione == "inserisci_elemento":
                contenitore.insert(ultimo, proposto)
            else:
                del contenitore[ultimo]
    except (KeyError, IndexError, TypeError):
        return None
    if not _uguali(nuovo, atteso):
        return f"dopo la modifica il campo «{radice}» è cambiato anche fuori dal punto indicato"
    return None


# --- una voce ----------------------------------------------------------------------------------

def _nomi_delle_carte(albero: ast.Module, variabile: str) -> List[Any]:
    """Il campo `nome` di ogni carta del database (per le carte che lo hanno come letterale)."""
    nomi = []
    for valore in _trova_nodo_database(albero, variabile).values:
        nodo = _trova_valore(valore, "nome") if isinstance(valore, ast.Dict) else None
        if isinstance(nodo, ast.Constant):
            nomi.append(nodo.value)
    return nomi


def _elabora(testo: str, voce: Dict[str, Any], variabile: str, successive: List[Dict[str, Any]],
             rinomine: Optional[Dict[Tuple[str, str], str]] = None,
             rimozioni: Optional[set] = None) -> Tuple[str, Any]:
    """
    Applica una voce al testo di un database.
    `rinomine` è {(modulo, vecchia chiave): nuova} delle voci `rinomina_chiave` dell'elenco e
    `rimozioni` l'insieme {(modulo, chiave)} delle voci `rimuovi_carta` (di tutto l'elenco, anche
    le precedenti): spiegano l'assenza di una carta quando si riesegue sul repository già corretto.
    Returns: ("applicata", testo_nuovo) | ("gia", None) | ("saltata", motivo)
    """
    operazione = voce.get("operazione", "sostituisci")
    chiave = voce["chiave"]
    try:
        albero = ast.parse(testo)
        nodo_database, nodo_carta = None, None
        chiavi = [k.value for k in _trova_nodo_database(albero, variabile).keys]
    except (ValueError, SyntaxError) as errore:
        return "saltata", f"database non leggibile: {errore}"

    if operazione == "rinomina_chiave":
        nuova = voce["proposto"]
        if chiave not in chiavi:
            # già applicata se la carta c'è col nome nuovo, o se questo è a sua volta rinominato (A -> B -> C)
            if nuova in chiavi or _segui_rinomine(voce["modulo"], nuova, rinomine or {}, chiavi)[0] is not None:
                return "gia", None
            return "saltata", "carta non trovata nel database"
        if nuova in chiavi:
            return "saltata", "la nuova chiave esiste già nel database"
        nodo_database = _trova_nodo_database(albero, variabile)
        nodo = nodo_database.keys[chiavi.index(chiave)]
        pos = _Posizioni(testo)
        nuovo = testo[:pos.inizio(nodo)] + _letterale(nuova) + testo[pos.fine(nodo):]
        campo_radice = None
    else:
        try:
            nodo_database, nodo_carta = _carta(albero, variabile, chiave)
        except _NonTrovato as errore:
            if operazione == "rimuovi_carta":
                # Assente a lavoro fatto = «già applicata», ma solo se non c'è più nessuna carta con
                # quel `nome` sotto un'altra chiave (una chiave scritta male non deve passare per fatta).
                if voce["attuale"] in _nomi_delle_carte(albero, variabile):
                    return "saltata", ("la chiave non c'è, ma esiste una carta con `nome` "
                                       f"{voce['attuale']!r} sotto un'altra chiave: chiave sbagliata?")
                return "gia", None
            if (voce["modulo"], chiave) in (rimozioni or set()):
                return "gia", None          # la carta è stata tolta da una voce `rimuovi_carta` dell'elenco
            trovata, catena = _segui_rinomine(voce["modulo"], chiave, rinomine or {}, chiavi)
            if trovata is not None:
                # La carta è stata rinominata: la voce è già applicata solo se lo è sulla chiave nuova.
                con_chiave_nuova = [{**v, "chiave": trovata} if (v["modulo"], v["chiave"]) in
                                    {(voce["modulo"], nome) for nome in catena} else v for v in successive]
                esito, dato = _elabora(testo, {**voce, "chiave": trovata}, variabile, con_chiave_nuova)
                if esito == "gia":
                    return "gia", None
                return "saltata", (f"la carta è stata rinominata in {trovata!r} e lì la voce "
                                   f"non risulta già applicata ({dato if esito == 'saltata' else 'da applicare'})")
            return "saltata", str(errore)

        if operazione == "rimuovi_carta":
            nodo_nome = _trova_valore(nodo_carta, "nome")
            if not isinstance(nodo_nome, ast.Constant) or not _uguali(nodo_nome.value, voce["attuale"]):
                return "saltata", "`attuale` non coincide con il campo `nome` della carta"
            nuovo = _togli_carta(testo, nodo_database, chiavi.index(chiave))
            if nuovo is None:
                return "saltata", "la carta non sta su righe sue: non si toglie in automatico"
            campo_radice = None
        else:
            percorso = _percorso(voce["campo"])
            campo_radice = percorso[0][1]
            if operazione == "sostituisci":
                try:
                    nodo = _risolvi(nodo_carta, percorso)
                    valore = _letterale_di(nodo)
                except _NonTrovato as errore:
                    return "saltata", str(errore)
                if not _uguali(valore, voce["attuale"]):
                    # Già applicata: il valore è `proposto`, oppure è quello di una voce
                    # successiva sullo stesso campo (normalizzazione che parte dal testo della prima).
                    ulteriori = [v["proposto"] for v in successive
                                 if v.get("operazione", "sostituisci") == "sostituisci"
                                 and (v["modulo"], v["chiave"], v["campo"]) == (voce["modulo"], chiave, voce["campo"])]
                    if any(_uguali(valore, p) for p in [voce["proposto"], *ulteriori]):
                        return "gia", None
                    return "saltata", f"`attuale` non coincide: nel database c'è {valore!r:.100}"
                pos = _Posizioni(testo)
                nuovo = testo[:pos.inizio(nodo)] + _render(voce["proposto"]) + testo[pos.fine(nodo):]
            elif operazione == "inserisci_elemento":
                try:
                    lista = _risolvi(nodo_carta, percorso[:-1])
                except _NonTrovato as errore:
                    return "saltata", str(errore)
                if not isinstance(lista, ast.List):
                    return "saltata", "il percorso non porta a una lista"
                try:
                    elementi = [_letterale_di(e) for e in lista.elts]
                except _NonTrovato as errore:
                    return "saltata", str(errore)
                indice = percorso[-1][1]
                if indice > len(voce["attuale"]):
                    return "saltata", f"l'indice [{indice}] è oltre la fine della lista attesa (`attuale`)"
                atteso_dopo = voce["attuale"][:indice] + [voce["proposto"]] + voce["attuale"][indice:]
                if _uguali(elementi, atteso_dopo):
                    return "gia", None              # la lista è già quella attesa dopo l'inserimento
                if not _uguali(elementi, voce["attuale"]):
                    # già applicata anche se una voce successiva ha poi cambiato la lista (o un suo elemento)
                    if any(_uguali(elementi, stato) for stato in
                           _stati_con_voci_successive(atteso_dopo, percorso[:-1], voce, successive)):
                        return "gia", None
                    return "saltata", ("`attuale` non coincide con la lista e la lista non è "
                                       "quella attesa dopo l'inserimento (né dopo le voci successive)")
                nuovo = _inserisci_elemento(testo, lista, indice, voce["proposto"])
            else:  # rimuovi_elemento
                try:
                    lista = _risolvi(nodo_carta, percorso[:-1])
                except _NonTrovato as errore:
                    return "saltata", str(errore)
                if not isinstance(lista, ast.List):
                    return "saltata", "il percorso non porta a una lista"
                try:
                    elementi = [_letterale_di(e) for e in lista.elts]
                except _NonTrovato as errore:
                    return "saltata", str(errore)
                indice = percorso[-1][1]
                if _uguali(elementi, voce["proposto"]):
                    return "gia", None              # la lista è già quella attesa dopo la rimozione
                if indice >= len(elementi) or not _uguali(elementi[indice], voce["attuale"]):
                    return "saltata", (f"`attuale` non coincide con l'elemento [{indice}] e la lista non è "
                                       "quella attesa dopo la rimozione (`proposto`)")
                if not _uguali(elementi[:indice] + elementi[indice + 1:], voce["proposto"]):
                    return "saltata", "togliendo l'elemento la lista non diventerebbe quella attesa (`proposto`)"
                nuovo = _togli_elemento(testo, lista, indice)

    # --- controlli sul risultato -----------------------------------------------------------
    try:
        ast.parse(nuovo)
    except SyntaxError as errore:
        return "saltata", f"la sostituzione rompe la sintassi: {errore.msg} (riga {errore.lineno})"
    if operazione != "sostituisci" and _commenti(nuovo) != _commenti(testo):
        return "saltata", "la modifica porterebbe via un commento: non si fa in automatico"
    chiave_dopo = voce["proposto"] if operazione == "rinomina_chiave" else chiave
    try:
        if operazione == "sostituisci":
            nodo_nuovo, esito = _valore_corrente(nuovo, variabile, chiave, voce["campo"])
            if nodo_nuovo is None or not _uguali(esito, voce["proposto"]):
                return "saltata", "dopo la sostituzione il valore letto non è `proposto`"
        elif operazione == "rimuovi_elemento":
            lista_nuova = _risolvi(_carta(ast.parse(nuovo), variabile, chiave)[1], _percorso(voce["campo"])[:-1])
            atteso = elementi[:indice] + elementi[indice + 1:]
            if not _uguali(_letterale_di(lista_nuova), atteso):
                return "saltata", "dopo la rimozione la lista non è quella attesa"
        elif operazione == "inserisci_elemento":
            lista_nuova = _risolvi(_carta(ast.parse(nuovo), variabile, chiave)[1], _percorso(voce["campo"])[:-1])
            if not _uguali(_letterale_di(lista_nuova), atteso_dopo):
                return "saltata", "dopo l'inserimento la lista non è quella attesa"
        motivo = _resto_invariato(testo, nuovo, variabile, operazione, chiave, campo_radice, chiave_dopo)
        if not motivo and operazione in ("sostituisci", "rimuovi_elemento", "inserisci_elemento"):
            motivo = _radice_come_atteso(testo, nuovo, variabile, chiave, _percorso(voce["campo"]), operazione,
                                         voce.get("proposto") if operazione != "rimuovi_elemento" else None)
    except _NonTrovato as errore:
        return "saltata", f"dopo la modifica: {errore}"
    if motivo:
        return "saltata", motivo
    return "applicata", nuovo


def applica_voci(voci: List[Dict[str, Any]], cartella_database: Path = CARTELLA_DATABASE,
                 a_secco: bool = False
                 ) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]], List[Tuple[Dict[str, Any], str]]]:
    """
    Applica le voci, nell'ordine dato, ai file di `cartella_database`.

    Returns:
        (applicate, gia_applicate, saltate): per le saltate anche il motivo.
    Raises:
        ValueError: se una voce è malformata (nessun file è stato letto né scritto).
    """
    _controlla_voci(voci)

    testi: Dict[str, str] = {}
    originali: Dict[str, str] = {}
    con_bom: Dict[str, bool] = {}
    applicate: List[Dict[str, Any]] = []
    gia_applicate: List[Dict[str, Any]] = []
    saltate: List[Tuple[Dict[str, Any], str]] = []

    rinomine = _mappa_rinomine(voci)
    rimozioni = {(v["modulo"], v["chiave"]) for v in voci if v.get("operazione") == "rimuovi_carta"}

    for posizione, voce in enumerate(voci):
        modulo = voce["modulo"]
        if modulo not in DATABASE_PER_MODULO:
            saltate.append((voce, f"modulo sconosciuto: {modulo}"))
            continue
        nome_file, variabile = DATABASE_PER_MODULO[modulo]
        if nome_file not in testi:
            originali[nome_file], con_bom[nome_file] = _legge(cartella_database / nome_file)
            testi[nome_file] = originali[nome_file]

        esito, dato = _elabora(testi[nome_file], voce, variabile, voci[posizione + 1:], rinomine, rimozioni)
        if esito == "applicata":
            testi[nome_file] = dato
            applicate.append(voce)
        elif esito == "gia":
            gia_applicate.append(voce)
        else:
            saltate.append((voce, dato))

    if not a_secco:
        for nome_file, testo in testi.items():
            if testo != originali[nome_file]:
                ast.parse(testo)  # ultima verifica prima di scrivere
                _scrive(cartella_database / nome_file, testo, con_bom[nome_file])

    return applicate, gia_applicate, saltate


def carica_voci(percorsi: List[Path]) -> List[Dict[str, Any]]:
    voci: List[Dict[str, Any]] = []
    for percorso in percorsi:
        voci.extend(json.loads(percorso.read_text(encoding="utf-8"))["voci"])
    return voci


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("file_voci", nargs="+", type=Path, help="file JSON di voci (es. lotto_01.json)")
    parser.add_argument("--a-secco", action="store_true", help="non scrive nulla: dice cosa farebbe")
    parser.add_argument("--cartella-database", type=Path, default=CARTELLA_DATABASE,
                        help="cartella dei Database_*.py (default: quella del progetto)")
    argomenti = parser.parse_args(argv)

    voci = carica_voci(argomenti.file_voci)
    try:
        applicate, gia_applicate, saltate = applica_voci(voci, argomenti.cartella_database, argomenti.a_secco)
    except ValueError as errore:
        print(f"ERRORE: {errore}. Nessun file è stato scritto.")
        return 2

    verbo = "si applicherebbero" if argomenti.a_secco else "applicate"
    print(f"voci lette: {len(voci)}  {verbo}: {len(applicate)}  "
          f"già applicate: {len(gia_applicate)}  saltate: {len(saltate)}")
    for voce, motivo in saltate:
        dove = voce.get("campo") or voce.get("operazione", "")      # rimuovi_carta e rinomina_chiave non hanno `campo`
        print(f"  SALTATA {voce.get('id', '?')} {voce['modulo']}:{voce['chiave']}.{dove}: {motivo}")
    return 1 if saltate else 0


if __name__ == "__main__":
    sys.exit(main())
