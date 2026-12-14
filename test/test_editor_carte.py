"""
Strato dati dell'editor delle carte (`source/gui/editor_carte_gui.py`): scrittura chirurgica dei campi nei
Database_*.py. Tutto su database finti o su copie in tmp_path: nessun file del progetto viene toccato.
"""

import ast
from pathlib import Path

import pytest

import source.gui.editor_carte_gui as ed
SPECIALE = ed.TipologiaCarte("Speciale", "x", "DATABASE_SPECIALI", "Database_Speciale.py")
GUERRIERO = ed.TIPOLOGIE[0]
RADICE = Path(__file__).resolve().parents[1]


@pytest.fixture
def cartella(tmp_path, monkeypatch):
    monkeypatch.setattr(ed, "CARTELLA_DATABASE", tmp_path)
    return tmp_path


def scrivi_finto(cartella, testo: str, tipologia=SPECIALE) -> Path:
    percorso = cartella / tipologia.file
    percorso.write_bytes(testo.encode("utf-8") if isinstance(testo, str) else testo)
    return percorso


def carica(percorso: Path, variabile="DATABASE_SPECIALI"):
    spazio = {}
    exec(compile(percorso.read_bytes().decode("utf-8"), "finto", "exec"), spazio)
    return spazio[variabile]


# --------------------------------------------------------------------------
# Il difetto di _sostituisci_span: colonne in byte usate come indici di carattere
# --------------------------------------------------------------------------

@pytest.mark.parametrize("prima", ["È", "Società", "ààà", "日本", "😀"])
def test_un_carattere_non_ascii_prima_del_valore_sulla_stessa_riga(cartella, prima):
    """Le colonne di ast sono in byte: dopo «È» (2 byte) ogni indice sarebbe sfasato di uno."""
    percorso = scrivi_finto(cartella, f'DATABASE_SPECIALI = {{\n    "A": {{"nome": "{prima}", "quantita": 3 }},\n}}\n')
    ed.scrivi_campo_carta(SPECIALE, "A", "quantita", 4)
    assert carica(percorso)["A"] == {"nome": prima, "quantita": 4}
    assert percorso.read_text(encoding="utf-8").splitlines()[1] == f'    "A": {{"nome": "{prima}", "quantita": 4 }},'


def test_sostituzione_di_un_valore_che_contiene_non_ascii():
    testo = 'X = {"a": "È", "b": 1}\n'
    nodo = ast.parse(testo).body[0].value.values[0]
    nuovo = ed._sostituisci_span(testo, nodo.lineno, nodo.col_offset, nodo.end_lineno, nodo.end_col_offset, '"x"')
    assert nuovo == 'X = {"a": "x", "b": 1}\n'


def test_valore_su_piu_righe_che_finisce_su_una_riga_con_non_ascii():
    testo = 'X = {"a": [\n    1,\n], "n": "È", "b": 1}\n'
    nodo = ast.parse(testo).body[0].value.values[0]
    nuovo = ed._sostituisci_span(testo, nodo.lineno, nodo.col_offset, nodo.end_lineno, nodo.end_col_offset, "[]")
    assert nuovo == 'X = {"a": [], "n": "È", "b": 1}\n'


@pytest.mark.parametrize("carattere", ["\x0b", "\x0c", "\x1c", "\x1d", "\x1e", "\x85", " ", " "])
def test_le_righe_si_contano_come_ast_non_come_splitlines(cartella, carattere):
    """Questi caratteri dentro una stringa non vanno a capo per ast ma sì per str.splitlines: la
    riga di un valore successivo sarebbe quella sbagliata."""
    percorso = scrivi_finto(cartella, 'DATABASE_SPECIALI = {\n    "A": {\n        "nome": "A",\n'
                            f'        "testo_carta": "uno{carattere}due",\n        "quantita": 1,\n    }},\n'
                            '    "B": {\n        "nome": "B",\n        "quantita": 2,\n    },\n}\n')
    ed.scrivi_campo_carta(SPECIALE, "B", "quantita", 9)
    db = carica(percorso)
    assert (db["A"]["quantita"], db["B"]["quantita"], db["A"]["testo_carta"]) == (1, 9, f"uno{carattere}due")


def test_un_solo_cr_e_un_fine_riga_per_ast(cartella):
    percorso = scrivi_finto(cartella, 'DATABASE_SPECIALI = {\r"A": {\r"nome": "È",\r"quantita": 1,\r},\r}\r')
    ed.scrivi_campo_carta(SPECIALE, "A", "quantita", 5)
    assert percorso.read_bytes() == 'DATABASE_SPECIALI = {\r"A": {\r"nome": "È",\r"quantita": 5,\r},\r}\r'.encode()


@pytest.mark.parametrize("a_capo", ["\n", "\r\n"])
@pytest.mark.parametrize("bom", [False, True])
def test_fine_riga_e_bom_si_conservano_byte_per_byte(cartella, a_capo, bom):
    testo = 'DATABASE_SPECIALI = {\n    "A": {\n        "nome": "È",\n        "quantita": 1,\n    },\n}\n'.replace("\n", a_capo)
    grezzo = (b"\xef\xbb\xbf" if bom else b"") + testo.encode()
    percorso = scrivi_finto(cartella, grezzo)
    ed.scrivi_campo_carta(SPECIALE, "A", "quantita", 2)
    assert percorso.read_bytes() == grezzo.replace(b'"quantita": 1', b'"quantita": 2')


def test_se_la_scrittura_darebbe_un_valore_diverso_non_si_scrive(cartella, monkeypatch):
    """Una sostituzione che lascia il file valido ma con un dato sbagliato (qui '34' al posto di '4') non passa."""
    originale = 'DATABASE_SPECIALI = {\n    "A": {"nome": "A", "quantita": 3 },\n}\n'
    percorso = scrivi_finto(cartella, originale)
    sbagliata = lambda testo, *a: testo.replace('"quantita": 3 }', '"quantita": 34}')
    monkeypatch.setattr(ed, "_sostituisci_span", sbagliata)
    with pytest.raises(ValueError, match="nessuna modifica scritta"):
        ed.scrivi_campo_carta(SPECIALE, "A", "quantita", 4)
    assert percorso.read_text(encoding="utf-8") == originale


def test_se_la_scrittura_tocca_altro_non_si_scrive(cartella, monkeypatch):
    originale = 'DATABASE_SPECIALI = {\n    "A": {"nome": "A", "quantita": 3, "fondamentale": False},\n}\n'
    percorso = scrivi_finto(cartella, originale)
    monkeypatch.setattr(ed, "_sostituisci_span",
                        lambda testo, *a: testo.replace('"quantita": 3', '"quantita": 4').replace("False", "True"))
    with pytest.raises(ValueError, match="toccato altro"):
        ed.scrivi_campo_carta(SPECIALE, "A", "quantita", 4)
    assert percorso.read_text(encoding="utf-8") == originale


def test_golgotha_reale_cambia_una_riga_sola(cartella):
    """Sul file vero: la carta ha accenti nel testo; cambia solo la riga della quantità."""
    originale = (RADICE / "source/data_base_cards/Database_Guerriero.py").read_bytes()
    percorso = scrivi_finto(cartella, originale, GUERRIERO)
    ed.scrivi_campo_carta(GUERRIERO, "Golgotha", "quantita", 3)
    prima, dopo = originale.decode().splitlines(), percorso.read_text(encoding="utf-8").splitlines()
    cambiate = [(a, b) for a, b in zip(prima, dopo) if a != b]
    assert len(prima) == len(dopo) and len(cambiate) == 1
    assert cambiate[0][1].strip() == '"quantita": 3,'


# --------------------------------------------------------------------------
# Validazione dei valori
# --------------------------------------------------------------------------

@pytest.mark.parametrize("campo, valore", [
    ("valore_strategico", 11), ("valore_strategico", -1), ("valore_strategico", True), ("valore_strategico", 5.0),
    ("quantita", 1000), ("quantita", "3"), ("quantita_minima_consigliata", None),
    ("fondamentale", 1), ("fondamentale", "True"),
])
def test_valori_non_ammessi_dei_campi_semplici(campo, valore):
    with pytest.raises(ValueError):
        ed.valida_valore_campo(campo, valore)


@pytest.mark.parametrize("campo, valore", [
    ("valore_strategico", 0), ("valore_strategico", 10), ("quantita", 999), ("fondamentale", False),
])
def test_valori_ammessi_dei_campi_semplici(campo, valore):
    assert ed.valida_valore_campo(campo, valore) == valore


def test_campo_non_modificabile_rifiutato(cartella):
    with pytest.raises(ValueError, match="non modificabile"):
        ed.scrivi_campo_carta(SPECIALE, "A", "nome", "x")


def test_un_valore_non_ammesso_non_tocca_il_file(cartella):
    originale = 'DATABASE_SPECIALI = {\n    "A": {"nome": "A", "quantita": 3},\n}\n'
    percorso = scrivi_finto(cartella, originale)
    with pytest.raises(ValueError):
        ed.scrivi_campo_carta(SPECIALE, "A", "quantita", True)       # un bool non è una quantità
    assert percorso.read_text(encoding="utf-8") == originale
