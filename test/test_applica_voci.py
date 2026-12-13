"""
Lo script di applicazione delle correzioni (strumenti/correzioni/applica_voci.py),
provato su un database finto: nessun file del progetto viene toccato.
"""

import importlib.util
import json
from pathlib import Path

import pytest

PERCORSO_SCRIPT = Path(__file__).resolve().parents[1] / "strumenti" / "correzioni" / "applica_voci.py"
_spec = importlib.util.spec_from_file_location("applica_voci", PERCORSO_SCRIPT)
applica_voci = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(applica_voci)

DATABASE_FINTO = '''\
# commento da conservare
DATABASE_SPECIALI = {
    "Cecchino": {
        "nome": "Cecchino",
        "rarity": "Common",
        "testo_carta": "GIOCABILE SU QUALSIASI PERSONALITÁ, SE PUÓ PARTECIPARE. Più è meglio.",
        "quantita": 3,
    },
    "Altra": {
        "nome": "Altra",
        "rarity": "Common",
        "testo_carta": "Testo èèè",
        "quantita": 1,
    },
}
'''


@pytest.fixture
def cartella(tmp_path):
    (tmp_path / "Database_Speciale.py").write_text(DATABASE_FINTO, encoding="utf-8")
    return tmp_path


def voce(chiave, campo, attuale, proposto, id_="T"):
    return {"id": id_, "modulo": "Database_Speciale", "chiave": chiave, "campo": campo,
            "attuale": attuale, "proposto": proposto}


def leggi(cartella):
    return (cartella / "Database_Speciale.py").read_text(encoding="utf-8")


def carica(cartella):
    spazio = {}
    exec(compile(leggi(cartella), "finto", "exec"), spazio)
    return spazio["DATABASE_SPECIALI"]


def test_applica_una_voce_e_lascia_il_resto_identico(cartella):
    applicate, _, saltate = applica_voci.applica_voci(
        [voce("Altra", "rarity", "Common", "Rare")], cartella)
    assert (len(applicate), saltate) == (1, [])
    atteso = DATABASE_FINTO.replace('''"nome": "Altra",
        "rarity": "Common"''', '''"nome": "Altra",
        "rarity": "Rare"''')
    assert leggi(cartella) == atteso


def test_salta_se_attuale_non_coincide_e_non_scrive(cartella):
    applicate, _, saltate = applica_voci.applica_voci(
        [voce("Altra", "rarity", "Uncommon", "Rare")], cartella)
    assert applicate == []
    assert len(saltate) == 1 and "non coincide" in saltate[0][1]
    assert leggi(cartella) == DATABASE_FINTO


def test_salta_carta_o_campo_inesistenti(cartella):
    _, _, saltate = applica_voci.applica_voci(
        [voce("Non esiste", "rarity", "Common", "Rare"),
         voce("Altra", "campo_inventato", 1, 2)], cartella)
    assert [m for _, m in saltate] == ["carta non trovata nel database",
                                       "campo non trovato sulla carta"]


def test_testo_con_accenti_sulla_stessa_riga(cartella):
    """_sostituisci_span dell'editor usa gli offset di ast (byte) come indici di carattere:
    con gli accenti taglierebbe nel punto sbagliato. Lo script deve convertirli."""
    vecchio = "GIOCABILE SU QUALSIASI PERSONALITÁ, SE PUÓ PARTECIPARE. Più è meglio."
    nuovo = "GIOCABILE SU QUALSIASI PERSONALITÀ, SE PUÒ PARTECIPARE. Più è meglio."
    applicate, _, saltate = applica_voci.applica_voci(
        [voce("Cecchino", "testo_carta", vecchio, nuovo),
         voce("Altra", "testo_carta", "Testo èèè", "Testo è è è: «così»")], cartella)
    assert saltate == [] and len(applicate) == 2
    db = carica(cartella)
    assert db["Cecchino"]["testo_carta"] == nuovo
    assert db["Cecchino"]["quantita"] == 3          # la virgola e il resto della riga sono intatti
    assert db["Altra"]["testo_carta"] == "Testo è è è: «così»"
    assert "# commento da conservare" in leggi(cartella)


def test_voci_in_sequenza_sullo_stesso_campo(cartella):
    """La normalizzazione parte dal testo proposto dalla voce precedente."""
    applicate, _, saltate = applica_voci.applica_voci(
        [voce("Altra", "testo_carta", "Testo èèè", "uno", "A"),
         voce("Altra", "testo_carta", "uno", "due", "B"),
         voce("Altra", "testo_carta", "uno", "tre", "C")], cartella)
    assert [v["id"] for v in applicate] == ["A", "B"]
    assert [v["id"] for v, _ in saltate] == ["C"]
    assert carica(cartella)["Altra"]["testo_carta"] == "due"


def test_sintassi_rotta_intercettata(cartella, monkeypatch):
    """Se la sostituzione producesse sintassi non valida, la voce è saltata e il file resta com'era."""
    monkeypatch.setattr(applica_voci, "_letterale", lambda valore: '"rotto')
    applicate, _, saltate = applica_voci.applica_voci(
        [voce("Altra", "rarity", "Common", "Rare")], cartella)
    assert applicate == []
    assert "sintassi" in saltate[0][1]
    assert leggi(cartella) == DATABASE_FINTO


def test_valore_riletto_diverso_da_proposto_e_saltato(cartella, monkeypatch):
    monkeypatch.setattr(applica_voci, "_letterale", lambda valore: '"altro"')
    _, _, saltate = applica_voci.applica_voci(
        [voce("Altra", "rarity", "Common", "Rare")], cartella)
    assert "non è `proposto`" in saltate[0][1]
    assert leggi(cartella) == DATABASE_FINTO


def test_a_secco_non_scrive(cartella):
    applicate, _, saltate = applica_voci.applica_voci(
        [voce("Altra", "rarity", "Common", "Rare")], cartella, a_secco=True)
    assert len(applicate) == 1 and saltate == []
    assert leggi(cartella) == DATABASE_FINTO


def test_percorso_annidato_non_supportato(cartella):
    _, _, saltate = applica_voci.applica_voci(
        [voce("Altra", "stats.valore", 1, 2)], cartella)
    assert "annidato" in saltate[0][1]


def test_riga_di_comando_codice_di_uscita(cartella, tmp_path):
    file_voci = tmp_path / "voci.json"
    file_voci.write_text(json.dumps({"voci": [voce("Altra", "rarity", "Common", "Rare")]}), encoding="utf-8")
    assert applica_voci.main([str(file_voci), "--cartella-database", str(cartella)]) == 0
    # Rieseguito a cose fatte: la voce è «già applicata», non una discordanza.
    assert applica_voci.main([str(file_voci), "--cartella-database", str(cartella)]) == 0
    assert carica(cartella)["Altra"]["rarity"] == "Rare"

    # Una discordanza vera dà 1.
    file_voci.write_text(json.dumps({"voci": [voce("Altra", "rarity", "Uncommon", "Epic")]}), encoding="utf-8")
    assert applica_voci.main([str(file_voci), "--cartella-database", str(cartella)]) == 1


# --- «già applicata» -----------------------------------------------------------------

def test_gia_applicata_non_e_una_discordanza(cartella):
    applicate, gia, saltate = applica_voci.applica_voci(
        [voce("Altra", "rarity", "Uncommon", "Common")], cartella)   # il database ha già Common
    assert (applicate, saltate) == ([], []) and len(gia) == 1
    assert leggi(cartella) == DATABASE_FINTO


def test_catena_di_voci_riesegue_senza_saltare_niente(cartella):
    """Voce del wiki + normalizzazione: a lavoro fatto sono entrambe «già applicate»."""
    catena = [voce("Altra", "testo_carta", "Testo èèè", "uno", "W"),
              voce("Altra", "testo_carta", "uno", "due", "N")]
    applicate, gia, saltate = applica_voci.applica_voci(catena, cartella)
    assert (len(applicate), len(gia), len(saltate)) == (2, 0, 0)
    dopo = leggi(cartella)
    applicate, gia, saltate = applica_voci.applica_voci(catena, cartella)
    assert (len(applicate), len(gia), len(saltate)) == (0, 2, 0)
    assert leggi(cartella) == dopo


def test_un_valore_che_non_e_ne_attuale_ne_proposto_resta_una_discordanza(cartella):
    _, gia, saltate = applica_voci.applica_voci(
        [voce("Altra", "rarity", "Uncommon", "Rare")], cartella)
    assert gia == [] and len(saltate) == 1


# --- il tipo conta ---------------------------------------------------------------------

def test_attuale_1_non_coincide_con_true(tmp_path):
    (tmp_path / "Database_Speciale.py").write_text(
        'DATABASE_SPECIALI = {\n    "X": {\n        "fondamentale": True,\n    },\n}\n', encoding="utf-8")
    applicate, gia, saltate = applica_voci.applica_voci(
        [voce("X", "fondamentale", 1, False)], tmp_path)
    assert applicate == [] and gia == [] and "non coincide" in saltate[0][1]
    assert "True" in (tmp_path / "Database_Speciale.py").read_text(encoding="utf-8")


def test_proposto_1_non_vale_come_gia_applicata_su_true(tmp_path):
    (tmp_path / "Database_Speciale.py").write_text(
        'DATABASE_SPECIALI = {\n    "X": {\n        "fondamentale": True,\n    },\n}\n', encoding="utf-8")
    _, gia, saltate = applica_voci.applica_voci([voce("X", "fondamentale", 0, 1)], tmp_path)
    assert gia == [] and len(saltate) == 1


# --- voce malformata: nessun file scritto ------------------------------------------------

def test_voce_malformata_in_coda_non_scrive_nessun_file(cartella):
    voci = [voce("Altra", "rarity", "Common", "Rare"),
            {"id": "ROTTA", "modulo": "Database_Speciale", "campo": "rarity",
             "attuale": "Common", "proposto": "Rare"}]            # manca la chiave
    with pytest.raises(ValueError, match="chiave"):
        applica_voci.applica_voci(voci, cartella)
    assert leggi(cartella) == DATABASE_FINTO


def test_riga_di_comando_con_voce_malformata_esce_con_2(cartella, tmp_path):
    file_voci = tmp_path / "voci.json"
    file_voci.write_text(json.dumps({"voci": [voce("Altra", "rarity", "Common", "Rare"),
                                              {"modulo": "Database_Speciale"}]}), encoding="utf-8")
    assert applica_voci.main([str(file_voci), "--cartella-database", str(cartella)]) == 2
    assert leggi(cartella) == DATABASE_FINTO


# --- fine riga, BOM, separatori di riga insoliti -------------------------------------------

def test_crlf_e_bom_si_conservano_byte_per_byte(tmp_path):
    originale = DATABASE_FINTO.replace("\n", "\r\n").encode("utf-8")
    percorso = tmp_path / "Database_Speciale.py"
    percorso.write_bytes(b"\xef\xbb\xbf" + originale)
    vecchio = "GIOCABILE SU QUALSIASI PERSONALITÁ, SE PUÓ PARTECIPARE. Più è meglio."
    nuovo = "GIOCABILE SU QUALSIASI PERSONALITÀ, SE PUÒ PARTECIPARE. Più è meglio."
    applicate, _, saltate = applica_voci.applica_voci(
        [voce("Cecchino", "testo_carta", vecchio, nuovo), voce("Altra", "rarity", "Common", "Rare")], tmp_path)
    assert len(applicate) == 2 and saltate == []
    atteso = originale.replace(vecchio.encode(), nuovo.encode()).replace(
        b'"rarity": "Common",\r\n        "testo_carta": "Testo', b'"rarity": "Rare",\r\n        "testo_carta": "Testo')
    risultato = percorso.read_bytes()
    assert risultato == b"\xef\xbb\xbf" + atteso
    assert risultato.count(b"\r\n") == originale.count(b"\r\n")
    assert risultato.count(b"\n") == risultato.count(b"\r\n")          # nessun LF isolato


def test_separatori_di_riga_insoliti_non_sfalsano_le_righe(tmp_path):
    """str.splitlines() spezza anche su U+2028, \\x0c, \\x85: ast no. Una stringa che li
    contiene, prima della carta da modificare, sposterebbe tutte le righe successive."""
    database = (
        'DATABASE_SPECIALI = {\n'
        '    "Prima": {\n        "testo_carta": "uno\u2028due\x0ctre\x85quattro",\n    },\n'
        '    "Dopo": {\n        "rarity": "Common",\n        "quantita": 2,\n    },\n'
        '}\n')
    (tmp_path / "Database_Speciale.py").write_text(database, encoding="utf-8")
    applicate, _, saltate = applica_voci.applica_voci(
        [voce("Dopo", "rarity", "Common", "Rare")], tmp_path)
    assert len(applicate) == 1 and saltate == []
    assert (tmp_path / "Database_Speciale.py").read_text(encoding="utf-8") == database.replace('"Common"', '"Rare"')
