#!/usr/bin/env python3
"""
Applica ai database delle carte (source/data_base_cards/Database_*.py) un elenco di
correzioni puntuali, una voce per campo.

Ogni voce è `{id, modulo, chiave, campo, attuale, proposto, ...}` (vedi README.md).
Lo script modifica il sorgente in modo chirurgico: individua con `ast` lo span esatto del
valore del campo e lo sostituisce, lasciando invariato tutto il resto del file.

Garanzie:
  - una voce si applica solo se `attuale` coincide con il valore che il campo ha in quel
    momento (dopo le voci precedenti dello stesso file); altrimenti è saltata e segnalata;
  - dopo ogni sostituzione il file viene riletto con `ast.parse` e il valore ottenuto deve
    essere esattamente `proposto`; se non lo è, la voce è saltata;
  - un file viene scritto su disco solo alla fine, dopo che tutte le sue voci sono state
    elaborate, e solo se qualcosa è cambiato; con `--a-secco` non si scrive nulla;
  - le voci malformate (chiavi mancanti) fermano lo script PRIMA di leggere o scrivere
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

Limiti noti (si estendono nei lotti che ne hanno bisogno): solo campi di primo livello di
una carta (niente percorsi annidati come `stats.valore`), solo valori scalari (stringhe,
numeri, booleani, None), nessuna eliminazione o inserimento di voci.
"""

from __future__ import annotations

import argparse
import ast
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

RADICE_PROGETTO = Path(__file__).resolve().parents[2]
if str(RADICE_PROGETTO) not in sys.path:
    sys.path.insert(0, str(RADICE_PROGETTO))

# Riuso dello strato dati dell'editor (si importa senza Qt).
from source.gui.editor_carte_gui import (  # noqa: E402
    CARTELLA_DATABASE,
    TIPOLOGIE,
    _trova_nodo_database,
    _trova_valore,
)

# `modulo` della voce (es. «Database_Speciale») -> (file, variabile del dizionario)
DATABASE_PER_MODULO: Dict[str, Tuple[str, str]] = {
    t.file[:-3]: (t.file, t.variabile) for t in TIPOLOGIE
}


def _sostituisci_nodo(testo: str, nodo: ast.expr, frammento: str) -> str:
    """
    Sostituisce nel sorgente il testo del nodo `nodo` con `frammento`.

    Due insidie di `_sostituisci_span` dell'editor, aggirate qui senza toccarlo:
      - `ast` dà le colonne come offset in **byte UTF-8**, la funzione le usa come indici
        di **carattere**: con testi accentati sulla stessa riga la sostituzione taglia nel
        posto sbagliato (PERSONALITÀ, «è», …). Qui gli offset sono convertiti;
      - divide il testo con `str.splitlines()`, che spezza anche su \x0c, \x1c-\x1e,
        \x85, U+2028, U+2029, mentre `ast` conta solo \n (e \r\n): una stringa con uno di
        quei caratteri sposterebbe tutti i numeri di riga. Qui si divide solo su \n; un
        eventuale \r finale (CRLF) resta attaccato alla sua riga e non viene toccato.
    """
    righe = testo.split("\n")

    def a_caratteri(numero_riga: int, colonna_byte: int) -> int:
        return len(righe[numero_riga - 1].encode("utf-8")[:colonna_byte].decode("utf-8"))

    inizio = a_caratteri(nodo.lineno, nodo.col_offset)
    fine = a_caratteri(nodo.end_lineno, nodo.end_col_offset)
    if nodo.lineno == nodo.end_lineno:
        righe[nodo.lineno - 1] = righe[nodo.lineno - 1][:inizio] + frammento + righe[nodo.lineno - 1][fine:]
    else:
        prima = righe[nodo.lineno - 1][:inizio]
        dopo = righe[nodo.end_lineno - 1][fine:]
        righe[nodo.lineno - 1:nodo.end_lineno] = [prima + frammento + dopo]
    return "\n".join(righe)


def _legge(percorso: Path) -> Tuple[str, bool]:
    """Il testo del file senza traduzione dei fine riga, e se aveva il BOM (tolto)."""
    grezzo = percorso.read_bytes()
    bom = grezzo.startswith(b"\xef\xbb\xbf")
    return grezzo[3:].decode("utf-8") if bom else grezzo.decode("utf-8"), bom


def _scrive(percorso: Path, testo: str, bom: bool) -> None:
    percorso.write_bytes((b"\xef\xbb\xbf" if bom else b"") + testo.encode("utf-8"))


def _uguali(a: Any, b: Any) -> bool:
    """Uguaglianza che tiene conto del tipo: 1 e True sono valori diversi."""
    return type(a) is type(b) and a == b


def _letterale(valore: Any) -> str:
    """Il valore come letterale Python. Le stringhe vanno tra doppi apici, come nei database."""
    if isinstance(valore, str):
        return json.dumps(valore, ensure_ascii=False)
    return repr(valore)


def _valore_corrente(testo: str, variabile: str, chiave: str, campo: str):
    """Il nodo AST del valore del campo, oppure (None, motivo) se non lo si trova."""
    albero = ast.parse(testo)
    nodo_database = _trova_nodo_database(albero, variabile)
    nodo_carta = _trova_valore(nodo_database, chiave)
    if nodo_carta is None or not isinstance(nodo_carta, ast.Dict):
        return None, "carta non trovata nel database"
    nodo_valore = _trova_valore(nodo_carta, campo)
    if nodo_valore is None:
        return None, "campo non trovato sulla carta"
    if not isinstance(nodo_valore, ast.Constant):
        return None, f"il valore non è un letterale semplice ({type(nodo_valore).__name__})"
    return nodo_valore, None


CHIAVI_OBBLIGATORIE = ("modulo", "chiave", "campo", "attuale", "proposto")


def _controlla_voci(voci: List[Dict[str, Any]]) -> None:
    """Ferma tutto, prima di toccare qualunque file, se una voce è malformata."""
    for posizione, voce in enumerate(voci, start=1):
        if not isinstance(voce, dict):
            raise ValueError(f"voce n. {posizione}: non è un oggetto")
        mancanti = [k for k in CHIAVI_OBBLIGATORIE if k not in voce]
        if mancanti:
            raise ValueError(f"voce n. {posizione} ({voce.get('id', 'senza id')}): "
                             f"mancano {', '.join(mancanti)}")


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

    for posizione, voce in enumerate(voci):
        modulo = voce["modulo"]
        if modulo not in DATABASE_PER_MODULO:
            saltate.append((voce, f"modulo sconosciuto: {modulo}"))
            continue
        if "." in voce["campo"] or "[" in voce["campo"]:
            saltate.append((voce, "percorso annidato non supportato da questa versione"))
            continue

        nome_file, variabile = DATABASE_PER_MODULO[modulo]
        if nome_file not in testi:
            originali[nome_file], con_bom[nome_file] = _legge(cartella_database / nome_file)
            testi[nome_file] = originali[nome_file]
        testo = testi[nome_file]

        try:
            nodo, motivo = _valore_corrente(testo, variabile, voce["chiave"], voce["campo"])
        except (ValueError, SyntaxError) as errore:
            saltate.append((voce, f"database non leggibile: {errore}"))
            continue
        if nodo is None:
            saltate.append((voce, motivo))
            continue
        if not _uguali(nodo.value, voce["attuale"]):
            # Già applicata: il valore è `proposto`, oppure è quello di una voce successiva
            # sullo stesso campo (una normalizzazione che parte dal testo della prima).
            successivi = [v["proposto"] for v in voci[posizione + 1:]
                          if (v["modulo"], v["chiave"], v["campo"]) == (modulo, voce["chiave"], voce["campo"])]
            if any(_uguali(nodo.value, p) for p in [voce["proposto"], *successivi]):
                gia_applicate.append(voce)
            else:
                saltate.append((voce, f"`attuale` non coincide: nel database c'è {nodo.value!r:.100}"))
            continue

        nuovo = _sostituisci_nodo(testo, nodo, _letterale(voce["proposto"]))
        try:
            nodo_nuovo, motivo = _valore_corrente(nuovo, variabile, voce["chiave"], voce["campo"])
        except SyntaxError as errore:
            saltate.append((voce, f"la sostituzione rompe la sintassi: {errore.msg} (riga {errore.lineno})"))
            continue
        if nodo_nuovo is None or not _uguali(nodo_nuovo.value, voce["proposto"]):
            saltate.append((voce, "dopo la sostituzione il valore letto non è `proposto`"))
            continue

        testi[nome_file] = nuovo
        applicate.append(voce)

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
        print(f"  SALTATA {voce.get('id', '?')} {voce['modulo']}:{voce['chiave']}.{voce['campo']}: {motivo}")
    return 1 if saltate else 0


if __name__ == "__main__":
    sys.exit(main())
