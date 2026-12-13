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


# =====================================================================================
# Lotto 2: percorsi annidati, liste, rimozione di elementi e carte, rinomina di chiavi
# =====================================================================================

DATABASE_GUERRIERI = '''\
# intestazione
GUERRIERI_DATABASE = {
    # === GRUPPO A ===
    "Alfa": {
        "nome": "Alfa",
        "stats": {"valore": 3, "armatura": 4},
        "abilita": [
            {
                "nome": "Prima",
                "descrizione": "Più è meglio, sì",
            },
            {
                "nome": "Seconda",
                "descrizione": "due",
            },
            {
                "nome": "Terza",
                "descrizione": "tre",
            }
        ],
        "keywords": ["Uno", "Due"],
        "restrizioni": [],
        "quantita": 2,
    },

    # === GRUPPO B ===
    "Beta": {
        "nome": "Beta",
        "abilita": [
            {"nome": "Sola", "descrizione": "x"}
        ],
        "keywords": [],
        "quantita": 1,
    },

    "Gamma": {
        "nome": "Gamma",
        "keywords": ["Solo"],
        "tags": ["a", "b", "c"],
    },
}
'''


@pytest.fixture
def guerrieri(tmp_path):
    (tmp_path / "Database_Guerriero.py").write_text(DATABASE_GUERRIERI, encoding="utf-8")
    return tmp_path


def vg(chiave, campo=None, attuale=None, proposto=None, operazione=None, id=None, **resto):
    v = {"id": id or "G", "modulo": "Database_Guerriero", "chiave": chiave}
    for nome, valore in (("campo", campo), ("attuale", attuale), ("proposto", proposto), ("operazione", operazione)):
        if valore is not None or nome in ("attuale", "proposto") and campo is not None:
            v[nome] = valore
    v.update(resto)
    return v


def db_guerrieri(cartella):
    spazio = {}
    exec(compile((cartella / "Database_Guerriero.py").read_text(encoding="utf-8"), "finto", "exec"), spazio)
    return spazio["GUERRIERI_DATABASE"]


def leggi_g(cartella):
    return (cartella / "Database_Guerriero.py").read_text(encoding="utf-8")


def solo_cambia(cartella, atteso_dopo):
    """Il database dopo la modifica è esattamente `atteso_dopo` (dizionario Python)."""
    assert db_guerrieri(cartella) == atteso_dopo


def copia_db():
    spazio = {}
    exec(compile(DATABASE_GUERRIERI, "finto", "exec"), spazio)
    return spazio["GUERRIERI_DATABASE"]


# --- percorsi annidati ------------------------------------------------------------------

def test_sostituisci_un_campo_annidato_in_dizionario(guerrieri):
    applicate, _, saltate = applica_voci.applica_voci(
        [vg("Alfa", "stats.valore", 3, 9)], guerrieri)
    assert len(applicate) == 1 and saltate == []
    atteso = copia_db(); atteso["Alfa"]["stats"]["valore"] = 9
    solo_cambia(guerrieri, atteso)
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI.replace('"valore": 3', '"valore": 9')


def test_sostituisci_un_campo_dentro_un_elemento_di_lista(guerrieri):
    nuovo = "Mentre è in gioco: più è meglio, così"
    applicate, _, saltate = applica_voci.applica_voci(
        [vg("Alfa", "abilita[1].descrizione", "due", nuovo),
         vg("Alfa", "abilita[0].nome", "Prima", "Primissima")], guerrieri)
    assert len(applicate) == 2 and saltate == []
    atteso = copia_db()
    atteso["Alfa"]["abilita"][1]["descrizione"] = nuovo
    atteso["Alfa"]["abilita"][0]["nome"] = "Primissima"
    solo_cambia(guerrieri, atteso)


def test_percorso_inesistente_o_indice_fuori_lista_e_saltato(guerrieri):
    _, _, saltate = applica_voci.applica_voci(
        [vg("Alfa", "abilita[7].nome", "x", "y"),
         vg("Alfa", "stats.inventato", 1, 2),
         vg("Alfa", "nome.sotto", "a", "b"),
         vg("Alfa", "keywords[5]", "Uno", operazione="rimuovi_elemento")], guerrieri)
    assert len(saltate) == 4
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


@pytest.mark.parametrize("campo", ["", "a..b", "a[", "[0]", "a[x]", "a.[0]", "1a", "a b"])
def test_percorso_malformato_ferma_tutto(guerrieri, campo):
    with pytest.raises(ValueError, match="percorso"):
        applica_voci.applica_voci([vg("Alfa", "nome", "Alfa", "Z"), vg("Alfa", campo, 1, 2)], guerrieri)
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


def test_sostituisci_una_lista_intera(guerrieri):
    applicate, _, saltate = applica_voci.applica_voci(
        [vg("Alfa", "keywords", ["Uno", "Due"], ["Due", "Tre è così"]),
         vg("Alfa", "restrizioni", [], ["Non può attaccare"]),
         vg("Beta", "keywords", [], ["Nuova"])], guerrieri)
    assert len(applicate) == 3 and saltate == []
    atteso = copia_db()
    atteso["Alfa"]["keywords"] = ["Due", "Tre è così"]
    atteso["Alfa"]["restrizioni"] = ["Non può attaccare"]
    atteso["Beta"]["keywords"] = ["Nuova"]
    solo_cambia(guerrieri, atteso)
    assert '"keywords": ["Due", "Tre è così"],' in leggi_g(guerrieri)


def test_una_lista_con_ordine_diverso_non_coincide(guerrieri):
    _, _, saltate = applica_voci.applica_voci([vg("Alfa", "keywords", ["Due", "Uno"], ["X"])], guerrieri)
    assert "non coincide" in saltate[0][1]


def test_lista_e_tupla_o_tipi_diversi_non_coincidono(guerrieri):
    _, _, saltate = applica_voci.applica_voci([vg("Alfa", "stats", {"valore": True, "armatura": 4}, {})], guerrieri)
    assert "non coincide" in saltate[0][1]          # 3 non è True anche dentro un dizionario


def test_sostituisci_una_lista_gia_applicata(guerrieri):
    voce_lista = vg("Alfa", "keywords", ["Uno", "Due"], ["Nuova"])
    applica_voci.applica_voci([voce_lista], guerrieri)
    applicate, gia, saltate = applica_voci.applica_voci([voce_lista], guerrieri)
    assert (len(applicate), len(gia), len(saltate)) == (0, 1, 0)


# --- rimuovi_elemento ---------------------------------------------------------------------

@pytest.mark.parametrize("indice", [0, 1, 2])
def test_rimuovi_un_elemento_di_lista_di_dizionari_multiriga(guerrieri, indice):
    originale = copia_db()["Alfa"]["abilita"][indice]
    applicate, _, saltate = applica_voci.applica_voci(
        [vg("Alfa", f"abilita[{indice}]", originale, operazione="rimuovi_elemento")], guerrieri)
    assert len(applicate) == 1 and saltate == []
    atteso = copia_db(); del atteso["Alfa"]["abilita"][indice]
    solo_cambia(guerrieri, atteso)
    assert "# === GRUPPO B ===" in leggi_g(guerrieri)


def test_rimuovi_l_unico_elemento_lascia_la_lista_vuota(guerrieri):
    applicate, _, _ = applica_voci.applica_voci(
        [vg("Beta", "abilita[0]", {"nome": "Sola", "descrizione": "x"}, operazione="rimuovi_elemento")], guerrieri)
    assert len(applicate) == 1
    assert '"abilita": [],' in leggi_g(guerrieri)
    atteso = copia_db(); atteso["Beta"]["abilita"] = []
    solo_cambia(guerrieri, atteso)


def test_rimuovi_elementi_di_una_lista_su_una_riga(guerrieri):
    applicate, _, saltate = applica_voci.applica_voci(
        [vg("Gamma", "tags[1]", "b", operazione="rimuovi_elemento"),
         vg("Gamma", "tags[1]", "c", operazione="rimuovi_elemento"),
         vg("Gamma", "tags[0]", "a", operazione="rimuovi_elemento")], guerrieri)
    assert len(applicate) == 3 and saltate == []
    atteso = copia_db(); atteso["Gamma"]["tags"] = []
    solo_cambia(guerrieri, atteso)


def test_rimuovi_elemento_con_attuale_diverso_e_saltato(guerrieri):
    _, gia, saltate = applica_voci.applica_voci(
        [vg("Alfa", "abilita[0]", {"nome": "Seconda", "descrizione": "due"}, operazione="rimuovi_elemento")], guerrieri)
    assert gia == [] and "non coincide" in saltate[0][1]
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


def test_rimuovi_elemento_gia_tolto_non_e_una_discordanza(guerrieri):
    voce_rimozione = vg("Gamma", "tags[2]", "c", operazione="rimuovi_elemento")
    applica_voci.applica_voci([voce_rimozione], guerrieri)
    applicate, gia, saltate = applica_voci.applica_voci([voce_rimozione], guerrieri)
    assert (len(applicate), len(gia), len(saltate)) == (0, 1, 0)


def test_rimuovi_elemento_non_porta_via_un_commento(tmp_path):
    (tmp_path / "Database_Guerriero.py").write_text(
        'GUERRIERI_DATABASE = {\n    "X": {\n        "tags": [\n            "a",  # nota\n            "b",\n        ],\n    },\n}\n',
        encoding="utf-8")
    _, _, saltate = applica_voci.applica_voci(
        [vg("X", "tags[0]", "a", operazione="rimuovi_elemento")], tmp_path)
    assert "commento" in saltate[0][1]
    assert "# nota" in (tmp_path / "Database_Guerriero.py").read_text(encoding="utf-8")


def test_rimuovi_elemento_richiede_indice_nel_percorso(guerrieri):
    with pytest.raises(ValueError, match="indice"):
        applica_voci.applica_voci([vg("Alfa", "keywords", ["Uno", "Due"], operazione="rimuovi_elemento")], guerrieri)


# --- rimuovi_carta ----------------------------------------------------------------------------

@pytest.mark.parametrize("chiave", ["Alfa", "Beta", "Gamma"])
def test_rimuovi_una_carta(guerrieri, chiave):
    applicate, _, saltate = applica_voci.applica_voci(
        [vg(chiave, attuale=chiave, operazione="rimuovi_carta")], guerrieri)
    assert len(applicate) == 1 and saltate == []
    atteso = copia_db(); del atteso[chiave]
    solo_cambia(guerrieri, atteso)
    testo = leggi_g(guerrieri)
    assert "# intestazione" in testo and "# === GRUPPO A ===" in testo and "# === GRUPPO B ===" in testo
    assert "\n\n\n" not in testo                         # non resta una doppia riga vuota


def test_rimuovi_carta_con_nome_diverso_e_saltata(guerrieri):
    _, _, saltate = applica_voci.applica_voci(
        [vg("Beta", attuale="Altro nome", operazione="rimuovi_carta")], guerrieri)
    assert "nome" in saltate[0][1]
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


def test_rimuovi_carta_gia_tolta(guerrieri):
    voce_carta = vg("Beta", attuale="Beta", operazione="rimuovi_carta")
    applica_voci.applica_voci([voce_carta], guerrieri)
    applicate, gia, saltate = applica_voci.applica_voci([voce_carta], guerrieri)
    assert (len(applicate), len(gia), len(saltate)) == (0, 1, 0)


# --- rinomina_chiave ---------------------------------------------------------------------------

def test_rinomina_la_chiave_e_poi_il_campo_nome(guerrieri):
    voci = [vg("Beta", proposto="Il Beta", operazione="rinomina_chiave"),
            vg("Il Beta", "nome", "Beta", "Il Beta"),
            vg("Il Beta", "keywords", [], ["Dopo"])]          # le voci successive usano la chiave nuova
    applicate, _, saltate = applica_voci.applica_voci(voci, guerrieri)
    assert len(applicate) == 3 and saltate == []
    atteso = copia_db()
    atteso = {("Il Beta" if k == "Beta" else k): v for k, v in atteso.items()}   # ordine conservato
    atteso["Il Beta"]["nome"] = "Il Beta"; atteso["Il Beta"]["keywords"] = ["Dopo"]
    effettivo = db_guerrieri(guerrieri)
    assert effettivo == atteso and list(effettivo) == ["Alfa", "Il Beta", "Gamma"]
    # riesecuzione sul risultato: niente applicate, niente saltate
    applicate, gia, saltate = applica_voci.applica_voci(voci, guerrieri)
    assert (len(applicate), len(gia), len(saltate)) == (0, 3, 0)


def test_rinomina_verso_una_chiave_esistente_e_saltata(guerrieri):
    _, _, saltate = applica_voci.applica_voci(
        [vg("Beta", proposto="Gamma", operazione="rinomina_chiave")], guerrieri)
    assert "esiste già" in saltate[0][1]
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


def test_rinomina_una_carta_che_non_c_e_e_saltata(guerrieri):
    _, gia, saltate = applica_voci.applica_voci(
        [vg("Delta", proposto="Il Delta", operazione="rinomina_chiave")], guerrieri)
    assert gia == [] and "non trovata" in saltate[0][1]


def test_rinomina_con_proposto_non_testuale_e_malformata(guerrieri):
    with pytest.raises(ValueError, match="nuova chiave"):
        applica_voci.applica_voci([vg("Beta", proposto="", operazione="rinomina_chiave")], guerrieri)


# --- garanzie generali delle nuove operazioni ---------------------------------------------------

def test_operazione_sconosciuta_ferma_tutto(guerrieri):
    with pytest.raises(ValueError, match="operazione"):
        applica_voci.applica_voci([vg("Alfa", "nome", "Alfa", "Z"),
                                   vg("Alfa", "nome", "Alfa", "Z", operazione="cancella")], guerrieri)
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


def test_a_secco_non_scrive_le_nuove_operazioni(guerrieri):
    voci = [vg("Alfa", "abilita[0]", copia_db()["Alfa"]["abilita"][0], operazione="rimuovi_elemento"),
            vg("Gamma", attuale="Gamma", operazione="rimuovi_carta"),
            vg("Beta", proposto="Il Beta", operazione="rinomina_chiave")]
    applicate, _, saltate = applica_voci.applica_voci(voci, guerrieri, a_secco=True)
    assert len(applicate) == 3 and saltate == []
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


def test_se_il_resto_del_database_cambia_la_voce_e_saltata(guerrieri, monkeypatch):
    """Rete di sicurezza: una modifica che toccasse anche altro (qui simulata con un
    `_togli_elemento` che si porta via un'altra carta) viene scartata."""
    originale = applica_voci._togli_elemento

    def troppo(testo, lista, indice):
        return originale(testo, lista, indice).replace('"quantita": 1,', '"quantita": 99,')

    monkeypatch.setattr(applica_voci, "_togli_elemento", troppo)
    _, _, saltate = applica_voci.applica_voci(
        [vg("Alfa", "abilita[0]", copia_db()["Alfa"]["abilita"][0], operazione="rimuovi_elemento")], guerrieri)
    assert "altre carte" in saltate[0][1]
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


def test_rimozione_con_virgola_perduta_e_intercettata(guerrieri, monkeypatch):
    """Se la rimozione lasciasse una lista diversa da quella attesa, la voce è saltata."""
    monkeypatch.setattr(applica_voci, "_togli_elemento", lambda testo, lista, indice: testo.replace(
        '"keywords": ["Solo"],', '"keywords": ["Solo"],'))
    _, _, saltate = applica_voci.applica_voci(
        [vg("Gamma", "tags[0]", "a", operazione="rimuovi_elemento")], guerrieri)
    assert "lista non è quella attesa" in saltate[0][1]


def test_crlf_con_le_nuove_operazioni(tmp_path):
    originale = DATABASE_GUERRIERI.replace("\n", "\r\n").encode("utf-8")
    percorso = tmp_path / "Database_Guerriero.py"
    percorso.write_bytes(b"\xef\xbb\xbf" + originale)
    voci = [vg("Alfa", "abilita[1]", copia_db()["Alfa"]["abilita"][1], operazione="rimuovi_elemento"),
            vg("Beta", attuale="Beta", operazione="rimuovi_carta"),
            vg("Gamma", proposto="Il Gamma", operazione="rinomina_chiave"),
            vg("Alfa", "keywords", ["Uno", "Due"], ["Tre"])]
    applicate, _, saltate = applica_voci.applica_voci(voci, tmp_path)
    assert len(applicate) == 4 and saltate == []
    risultato = percorso.read_bytes()
    assert risultato.startswith(b"\xef\xbb\xbf")
    assert risultato.count(b"\n") == risultato.count(b"\r\n")       # nessun LF isolato
    spazio = {}
    exec(compile(risultato[3:].decode("utf-8"), "finto", "exec"), spazio)
    assert list(spazio["GUERRIERI_DATABASE"]) == ["Alfa", "Il Gamma"]


def test_riga_di_comando_con_le_nuove_operazioni(guerrieri, tmp_path):
    file_voci = tmp_path / "voci.json"
    file_voci.write_text(json.dumps({"voci": [
        vg("Gamma", "tags[2]", "c", operazione="rimuovi_elemento"),
        vg("Beta", proposto="Il Beta", operazione="rinomina_chiave")]}), encoding="utf-8")
    assert applica_voci.main([str(file_voci), "--cartella-database", str(guerrieri)]) == 0
    assert applica_voci.main([str(file_voci), "--cartella-database", str(guerrieri)]) == 0   # già applicate
    assert list(db_guerrieri(guerrieri)) == ["Alfa", "Il Beta", "Gamma"]


# --- testo esatto dopo le rimozioni (virgole, righe vuote) ---------------------------------------

def test_rimozione_di_elementi_di_lista_su_una_riga_testo_esatto(guerrieri):
    applica_voci.applica_voci([vg("Gamma", "tags[2]", "c", operazione="rimuovi_elemento")], guerrieri)
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI.replace('"tags": ["a", "b", "c"],', '"tags": ["a", "b"],')
    applica_voci.applica_voci([vg("Gamma", "tags[0]", "a", operazione="rimuovi_elemento")], guerrieri)
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI.replace('"tags": ["a", "b", "c"],', '"tags": ["b"],')


BLOCCO_BETA = '''    # === GRUPPO B ===
    "Beta": {
        "nome": "Beta",
        "abilita": [
            {"nome": "Sola", "descrizione": "x"}
        ],
        "keywords": [],
        "quantita": 1,
    },

'''
BLOCCO_GAMMA = '''    "Gamma": {
        "nome": "Gamma",
        "keywords": ["Solo"],
        "tags": ["a", "b", "c"],
    },
'''


def test_rimuovi_carta_testo_esatto(guerrieri):
    applica_voci.applica_voci([vg("Beta", attuale="Beta", operazione="rimuovi_carta")], guerrieri)
    # la carta e la riga vuota che la seguiva; il commento di gruppo che la precedeva resta
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI.replace(
        BLOCCO_BETA, "    # === GRUPPO B ===\n")


def test_rimuovi_ultima_carta_testo_esatto(guerrieri):
    applica_voci.applica_voci([vg("Gamma", attuale="Gamma", operazione="rimuovi_carta")], guerrieri)
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI.replace("\n" + BLOCCO_GAMMA, "")


def test_rinomina_che_produce_una_chiave_diversa_da_quella_chiesta_e_saltata(guerrieri, monkeypatch):
    monkeypatch.setattr(applica_voci, "_letterale", lambda valore: '"Zeta"')
    _, _, saltate = applica_voci.applica_voci(
        [vg("Beta", proposto="Il Beta", operazione="rinomina_chiave")], guerrieri)
    assert "elenco delle carte" in saltate[0][1]
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


# --- rieseguire dopo una rinomina -------------------------------------------------------------

def test_voci_su_una_carta_poi_rinominata_sono_gia_applicate_a_lavoro_fatto(guerrieri):
    """Il Lotto 1 parla del «Nefarita di Semai», il Lotto 2d lo rinomina: rieseguire tutti i file
    sul repository corretto non deve dare una discordanza per le voci col nome vecchio."""
    voci = [vg("Beta", "keywords", [], ["Prima"], id="W"),
            vg("Beta", "keywords", ["Prima"], ["Seconda"], id="N"),         # normalizzazione in catena
            vg("Beta", "abilita[0]", {"nome": "Sola", "descrizione": "x"}, operazione="rimuovi_elemento"),
            vg("Beta", proposto="Il Beta", operazione="rinomina_chiave")]
    applicate, gia, saltate = applica_voci.applica_voci(voci, guerrieri)
    assert (len(applicate), len(gia), len(saltate)) == (4, 0, 0)
    dopo = leggi_g(guerrieri)
    applicate, gia, saltate = applica_voci.applica_voci(voci, guerrieri)
    assert (len(applicate), len(gia), len(saltate)) == (0, 4, 0)
    assert leggi_g(guerrieri) == dopo


def test_carta_rinominata_ma_voce_non_applicata_e_una_discordanza(guerrieri):
    """La carta ha già il nome nuovo, ma il valore non è quello della voce: non è «già applicata»."""
    applica_voci.applica_voci([vg("Beta", proposto="Il Beta", operazione="rinomina_chiave")], guerrieri)
    voci = [vg("Beta", "keywords", ["Altro"], ["X"]),
            vg("Beta", proposto="Il Beta", operazione="rinomina_chiave")]
    applicate, gia, saltate = applica_voci.applica_voci(voci, guerrieri)
    assert applicate == [] and len(gia) == 1
    assert len(saltate) == 1 and "rinominata" in saltate[0][1]


def test_carta_assente_senza_rinomina_resta_una_discordanza(guerrieri):
    _, gia, saltate = applica_voci.applica_voci([vg("Delta", "keywords", [], ["X"])], guerrieri)
    assert gia == [] and "non trovata" in saltate[0][1]
