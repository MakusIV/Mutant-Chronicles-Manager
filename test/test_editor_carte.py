"""
Strato dati dell'editor delle carte (`source/gui/editor_carte_gui.py`): scrittura chirurgica dei campi nei
Database_*.py, compreso `requisiti_espansione` (tutte le tipologie). Tutto su database finti o su copie in
tmp_path: nessun file del progetto viene toccato.
"""

import ast
from pathlib import Path

import pytest

import source.gui.editor_carte_gui as ed
from source.cards.Guerriero import ORDINE_ESPANSIONI, Set_Espansione, espansioni_effettive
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
        ed.valida_valore_campo(GUERRIERO, campo, valore)


@pytest.mark.parametrize("campo, valore", [
    ("valore_strategico", 0), ("valore_strategico", 10), ("quantita", 999), ("fondamentale", False),
])
def test_valori_ammessi_dei_campi_semplici(campo, valore):
    assert ed.valida_valore_campo(GUERRIERO, campo, valore) == valore


def test_campo_non_modificabile_rifiutato(cartella):
    with pytest.raises(ValueError, match="non modificabile"):
        ed.scrivi_campo_carta(SPECIALE, "A", "nome", "x")


def test_un_valore_non_ammesso_non_tocca_il_file(cartella):
    originale = 'DATABASE_SPECIALI = {\n    "A": {"nome": "A", "quantita": 3},\n}\n'
    percorso = scrivi_finto(cartella, originale)
    with pytest.raises(ValueError):
        ed.scrivi_campo_carta(SPECIALE, "A", "quantita", True)       # un bool non è una quantità
    assert percorso.read_text(encoding="utf-8") == originale


# --------------------------------------------------------------------------
# requisiti_espansione: validazione
# --------------------------------------------------------------------------

@pytest.mark.parametrize("valore", [
    ["Apocalypse"], ["Inventata"], "Inquisition", None, [None], [1], ["Warzone", "Warzone"], ["inquisition"],
    [Set_Espansione.WARZONE],
])
def test_requisiti_non_ammessi(valore):
    with pytest.raises(ValueError):
        ed.normalizza_requisiti_espansione(valore)


def test_requisiti_ammessi_e_nell_ordine_di_uscita():
    assert ed.normalizza_requisiti_espansione([]) == []
    assert ed.normalizza_requisiti_espansione(["Golgotha", "Inquisition", "Base"]) == ["Base", "Inquisition", "Golgotha"]
    assert ed.normalizza_requisiti_espansione(("Warzone",)) == ["Warzone"]


def test_i_requisiti_ammessi_sono_quelli_che_espansioni_effettive_puo_restituire():
    """Una carta con un requisito che nessuna scelta dell'utente soddisfa non sarebbe mai disponibile:
    «Apocalypse» vale come «tutte» ma non compare mai nell'elenco effettivo."""
    possibili = set()
    for r in [*ORDINE_ESPANSIONI, Set_Espansione.APOCALYPSE.value]:
        possibili |= set(espansioni_effettive([r]))
    assert possibili == set(ORDINE_ESPANSIONI)
    for valore in ORDINE_ESPANSIONI:
        assert ed.normalizza_requisiti_espansione([valore]) == [valore]
    with pytest.raises(ValueError):
        ed.normalizza_requisiti_espansione([Set_Espansione.APOCALYPSE.value])


@pytest.mark.parametrize("tipologia", ed.TIPOLOGIE, ids=lambda t: t.nome)
def test_i_requisiti_sono_validi_per_ogni_tipologia(tipologia):
    assert ed.valida_valore_campo(tipologia, ed.CAMPO_REQUISITI, ["Warzone", "Base"]) == ["Base", "Warzone"]


# --------------------------------------------------------------------------
# requisiti_espansione: scrittura (database finto, struttura dei Guerrieri)
# --------------------------------------------------------------------------

DUE_GUERRIERI = '''\
GUERRIERI_DATABASE = {
    "Gamma": {
        "nome": "Gamma",
        "restrizioni": [],
        "requisiti_espansione": [
            "Inquisition"
        ],
        "stato_gioco": {
            "pronto": True
        },
        "quantita": 1
    },
    "Società": {
        "nome": "È",
        "restrizioni": [
            "x"
        ],
        "stato_gioco": {
            "pronto": True
        },
        "quantita": 1
    },
}
'''


@pytest.fixture
def guerrieri(cartella):
    return scrivi_finto(cartella, DUE_GUERRIERI, GUERRIERO)


def test_requisiti_chiave_presente_si_sostituisce_nello_stile_del_file(guerrieri):
    ed.scrivi_campo_carta(GUERRIERO, "Gamma", ed.CAMPO_REQUISITI, ["Warzone", "Inquisition"])
    atteso = DUE_GUERRIERI.replace('            "Inquisition"\n', '            "Inquisition",\n            "Warzone"\n', 1)
    assert guerrieri.read_text(encoding="utf-8") == atteso


def test_requisiti_svuotati_restano_come_lista_vuota(guerrieri):
    ed.scrivi_campo_carta(GUERRIERO, "Gamma", ed.CAMPO_REQUISITI, [])
    atteso = DUE_GUERRIERI.replace('[\n            "Inquisition"\n        ]', "[]", 1)
    assert guerrieri.read_text(encoding="utf-8") == atteso


def test_requisiti_chiave_assente_si_inserisce_dopo_restrizioni_nei_guerrieri(guerrieri):
    ed.scrivi_campo_carta(GUERRIERO, "Società", ed.CAMPO_REQUISITI, ["Mortificator", "Inquisition"])
    atteso = DUE_GUERRIERI.replace(
        '            "x"\n        ],\n',
        '            "x"\n        ],\n        "requisiti_espansione": [\n            "Inquisition",\n            "Mortificator"\n        ],\n', 1)
    assert guerrieri.read_text(encoding="utf-8") == atteso
    assert carica(guerrieri, "GUERRIERI_DATABASE")["Società"]["requisiti_espansione"] == ["Inquisition", "Mortificator"]


def test_requisiti_lista_vuota_con_chiave_assente_non_scrive(guerrieri):
    ed.scrivi_campo_carta(GUERRIERO, "Società", ed.CAMPO_REQUISITI, [])
    assert guerrieri.read_text(encoding="utf-8") == DUE_GUERRIERI


def test_requisiti_inseriti_con_fine_riga_crlf(cartella):
    percorso = scrivi_finto(cartella, DUE_GUERRIERI.replace("\n", "\r\n"), GUERRIERO)
    ed.scrivi_campo_carta(GUERRIERO, "Società", ed.CAMPO_REQUISITI, ["Warzone"])
    grezzo = percorso.read_bytes()
    assert grezzo.count(b"\n") == grezzo.count(b"\r\n")           # nessun LF solo
    assert carica(percorso, "GUERRIERI_DATABASE")["Società"]["requisiti_espansione"] == ["Warzone"]


def test_golgotha_svuotato_e_ripristinato_torna_identico_al_file_vero(cartella):
    """Lo stile scritto dall'editor coincide con quello scritto a mano per Golgotha: andata e ritorno = nessuna differenza."""
    originale = (RADICE / "source/data_base_cards/Database_Guerriero.py").read_bytes()
    percorso = scrivi_finto(cartella, originale, GUERRIERO)
    ed.scrivi_campo_carta(GUERRIERO, "Golgotha", ed.CAMPO_REQUISITI, [])
    assert percorso.read_bytes() != originale
    ed.scrivi_campo_carta(GUERRIERO, "Golgotha", ed.CAMPO_REQUISITI, ["Inquisition"])
    assert percorso.read_bytes() == originale


def test_inserimento_rifiutato_se_le_chiavi_non_hanno_una_riga_propria(cartella):
    testo = 'GUERRIERI_DATABASE = {\n    "A": {\n        "nome": "A", "restrizioni": [], "stato_gioco": {}\n    },\n}\n'
    percorso = scrivi_finto(cartella, testo, GUERRIERO)
    with pytest.raises(ValueError, match="riga propria"):
        ed.scrivi_campo_carta(GUERRIERO, "A", ed.CAMPO_REQUISITI, ["Warzone"])
    assert percorso.read_text(encoding="utf-8") == testo


def test_inserimento_rifiutato_senza_la_chiave_di_ancoraggio(cartella):
    testo = 'GUERRIERI_DATABASE = {\n    "A": {\n        "nome": "A",\n    },\n}\n'
    percorso = scrivi_finto(cartella, testo, GUERRIERO)
    with pytest.raises(ValueError, match="manca la chiave"):
        ed.scrivi_campo_carta(GUERRIERO, "A", ed.CAMPO_REQUISITI, ["Warzone"])
    assert percorso.read_text(encoding="utf-8") == testo


def test_requisiti_non_validi_non_toccano_il_file(guerrieri):
    with pytest.raises(ValueError):
        ed.scrivi_campo_carta(GUERRIERO, "Gamma", ed.CAMPO_REQUISITI, ["Apocalypse"])
    assert guerrieri.read_text(encoding="utf-8") == DUE_GUERRIERI


def test_un_campo_assente_non_inseribile_e_un_errore(guerrieri):
    with pytest.raises(KeyError, match="non trovato"):
        ed.scrivi_campo_carta(GUERRIERO, "Gamma", "fondamentale", True)      # la carta finta non ha `fondamentale`


# --------------------------------------------------------------------------
# requisiti_espansione: inserimento nei database veri, una tipologia alla volta
# --------------------------------------------------------------------------

@pytest.mark.parametrize("tipologia", ed.TIPOLOGIE, ids=lambda t: t.nome)
def test_inserimento_nel_database_vero_di_ogni_tipologia(cartella, tipologia):
    """Sulla copia del file vero: la chiave compare nella carta, una sola riga-blocco in piu', nel punto
    d'ancoraggio della tipologia, e la carta si legge ancora (resto dell'albero identico)."""
    originale = (RADICE / "source/data_base_cards" / tipologia.file).read_bytes()
    percorso = scrivi_finto(cartella, originale, tipologia)
    chiave = next(k for k, d in ed.carica_database(tipologia).items() if "requisiti_espansione" not in d)
    ed.scrivi_campo_carta(tipologia, chiave, ed.CAMPO_REQUISITI, ["Warzone", "Inquisition"])
    prima, dopo = originale.decode().splitlines(), percorso.read_text(encoding="utf-8").splitlines()
    assert len(dopo) == len(prima) + 4
    inizio = next(i for i, (a, b) in enumerate(zip(prima, dopo)) if a != b)
    assert dopo[inizio:inizio + 4] == ['        "requisiti_espansione": [', '            "Inquisition",',
                                       '            "Warzone"', '        ],']
    assert dopo[:inizio] == prima[:inizio] and dopo[inizio + 4:] == prima[inizio:]
    assert carica(percorso, tipologia.variabile)[chiave]["requisiti_espansione"] == ["Inquisition", "Warzone"]
    # il punto, letto dall'albero: Guerrieri subito dopo `restrizioni`, gli altri subito prima di `valore_strategico`
    chiavi = list(carica(percorso, tipologia.variabile)[chiave])
    i = chiavi.index("requisiti_espansione")
    if tipologia.nome == "Guerriero":
        assert chiavi[i - 1] == "restrizioni"
    else:
        assert chiavi[i + 1] == "valore_strategico"


# --------------------------------------------------------------------------
# espansione_minima: coerente con il filtro vero
# --------------------------------------------------------------------------

@pytest.mark.parametrize("set_carta", ORDINE_ESPANSIONI)
@pytest.mark.parametrize("requisiti", [[], ["Base"], ["Inquisition"], ["Warzone", "Golgotha"], ["Mortificator"]])
def test_espansione_minima_coincide_con_la_disponibilita_reale(set_carta, requisiti):
    minima = ed.espansione_minima(set_carta, requisiti)
    for scelta in ORDINE_ESPANSIONI:
        effettive = set(espansioni_effettive([scelta]))
        disponibile = set_carta in effettive and set(requisiti) <= effettive
        assert disponibile == (ORDINE_ESPANSIONI.index(scelta) >= ORDINE_ESPANSIONI.index(minima))


def test_espansione_minima_accetta_l_enum_e_il_set_senza_carte():
    assert ed.espansione_minima(Set_Espansione.WARZONE, ["Inquisition"]) == "Warzone"      # Fortificazione e Reliquia
    assert ed.espansione_minima("Sconosciuto", []) is None
