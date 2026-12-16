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
    """Le colonne di ast sono in byte UTF-8: con gli accenti sulla stessa riga vanno convertite in
    indici di carattere (PosizioniAst, la stessa traduzione dell'editor)."""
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


def test_il_solo_cr_e_un_fine_riga_come_per_ast(tmp_path):
    """Per ast anche il solo \\r va a capo: un file con quel fine riga ha le righe contate come lui."""
    originale = DATABASE_FINTO.replace("\n", "\r").encode("utf-8")
    percorso = tmp_path / "Database_Speciale.py"
    percorso.write_bytes(originale)
    applicate, _, saltate = applica_voci.applica_voci(
        [voce("Altra", "rarity", "Common", "Rare"), voce("Altra", "testo_carta", "Testo èèè", "Testo è")], tmp_path)
    assert len(applicate) == 2 and saltate == []
    assert percorso.read_bytes() == originale.replace(b'"rarity": "Common",\r        "testo_carta": "Testo',
                                                      b'"rarity": "Rare",\r        "testo_carta": "Testo').replace(
        "Testo èèè".encode(), "Testo è".encode())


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


def _lista_dopo_la_rimozione(chiave, campo):
    """La lista (del database finto originale) senza l'elemento indicato dal percorso `campo`."""
    try:
        radice, _, resto = campo.partition("[")
        indice = int(resto.rstrip("]"))
        lista = list(copia_db()[chiave][radice])
        if indice < len(lista):
            del lista[indice]
        return lista
    except (KeyError, ValueError):
        return []


def vg(chiave, campo=None, attuale=None, proposto=None, operazione=None, id=None, **resto):
    v = {"id": id or "G", "modulo": "Database_Guerriero", "chiave": chiave}
    if operazione == "rimuovi_elemento" and proposto is None:
        proposto = _lista_dopo_la_rimozione(chiave, campo)       # la lista attesa dopo la rimozione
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
         vg("Alfa", "keywords[5]", "Uno", ["Due"], operazione="rimuovi_elemento")], guerrieri)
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
        [vg("Gamma", "tags[1]", "b", ["a", "c"], operazione="rimuovi_elemento"),
         vg("Gamma", "tags[1]", "c", ["a"], operazione="rimuovi_elemento"),
         vg("Gamma", "tags[0]", "a", [], operazione="rimuovi_elemento")], guerrieri)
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
        [vg("X", "tags[0]", "a", ["b"], operazione="rimuovi_elemento")], tmp_path)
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
    applica_voci.applica_voci([vg("Gamma", "tags[0]", "a", ["b"], operazione="rimuovi_elemento")], guerrieri)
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


# =====================================================================================
# Lotto 2e: rilievi della revisione
# =====================================================================================

# --- la riga di comando con voci saltate, e cosa si scrive ----------------------------------

@pytest.mark.parametrize("voce_saltata", [
    vg("Beta", attuale="Altro nome", operazione="rimuovi_carta"),
    vg("Delta", proposto="Il Delta", operazione="rinomina_chiave"),
    vg("Alfa", "keywords", ["Nessuna"], ["X"]),
])
def test_riga_di_comando_riporta_ogni_tipo_di_voce_saltata(guerrieri, tmp_path, capsys, voce_saltata):
    """Prima la stampa leggeva voce['campo'] e dava KeyError per rimuovi_carta e rinomina_chiave,
    DOPO che i file erano già stati scritti: niente motivo, traceback."""
    file_voci = tmp_path / "voci.json"
    file_voci.write_text(json.dumps({"voci": [voce_saltata]}), encoding="utf-8")
    assert applica_voci.main([str(file_voci), "--cartella-database", str(guerrieri)]) == 1
    uscita = capsys.readouterr().out
    assert "saltate: 1" in uscita and "SALTATA" in uscita
    assert "non trovata" in uscita or "non coincide" in uscita          # il motivo non si perde
    if "campo" not in voce_saltata:
        assert voce_saltata["operazione"] in uscita


def test_voci_saltate_non_impediscono_di_scrivere_le_applicate_e_non_scrivono_altro(guerrieri, tmp_path):
    """Contratto reale (dal Lotto 1): una voce saltata si segnala e si prosegue; il file si scrive
    se almeno una voce è applicata, e contiene SOLO le applicate. Con tutte saltate il file non si tocca."""
    file_voci = tmp_path / "voci.json"
    file_voci.write_text(json.dumps({"voci": [
        vg("Delta", attuale="Delta", operazione="rimuovi_carta"),                  # già applicata (non c'è)
        vg("Alfa", "quantita", 99, 5),                                           # saltata: attuale sbagliato
        vg("Gamma", "keywords", ["Solo"], ["Altro"])]}), encoding="utf-8")        # applicata
    assert applica_voci.main([str(file_voci), "--cartella-database", str(guerrieri)]) == 1
    atteso = copia_db(); atteso["Gamma"]["keywords"] = ["Altro"]
    assert db_guerrieri(guerrieri) == atteso
    # solo voci saltate: il file resta identico byte per byte
    prima = (guerrieri / "Database_Guerriero.py").read_bytes()
    file_voci.write_text(json.dumps({"voci": [vg("Alfa", "quantita", 99, 5)]}), encoding="utf-8")
    assert applica_voci.main([str(file_voci), "--cartella-database", str(guerrieri)]) == 1
    assert (guerrieri / "Database_Guerriero.py").read_bytes() == prima


# --- «già applicata» solo se lo stato lo dimostra -----------------------------------------------

def test_rimuovi_carta_con_chiave_scritta_male_non_e_gia_applicata(guerrieri):
    """Scenario «Medico da Campo» (minuscola) mentre la carta «Medico Da Campo» c'è ancora."""
    _, gia, saltate = applica_voci.applica_voci(
        [vg("beta", attuale="Beta", operazione="rimuovi_carta")], guerrieri)
    assert gia == [] and len(saltate) == 1 and "sotto un'altra chiave" in saltate[0][1]
    assert db_guerrieri(guerrieri) == copia_db()


def test_rimuovi_carta_gia_tolta_davvero_resta_gia_applicata(guerrieri):
    voce_carta = vg("Beta", attuale="Beta", operazione="rimuovi_carta")
    applica_voci.applica_voci([voce_carta], guerrieri)
    _, gia, saltate = applica_voci.applica_voci([voce_carta], guerrieri)
    assert len(gia) == 1 and saltate == []


def test_voce_su_una_carta_tolta_da_rimuovi_carta_e_gia_applicata_solo_con_quella_voce(guerrieri):
    sulla_carta = vg("Gamma", "keywords", ["Solo"], ["Prima di sparire"])
    toglie = vg("Gamma", attuale="Gamma", operazione="rimuovi_carta")
    applicate, _, saltate = applica_voci.applica_voci([sulla_carta, toglie], guerrieri)
    assert (len(applicate), saltate) == (2, [])
    applicate, gia, saltate = applica_voci.applica_voci([sulla_carta, toglie], guerrieri)
    assert (len(applicate), len(gia), len(saltate)) == (0, 2, 0)
    # senza la voce che la toglie, l'assenza della carta è una discordanza
    _, gia, saltate = applica_voci.applica_voci([sulla_carta], guerrieri)
    assert gia == [] and "non trovata" in saltate[0][1]


def test_rimuovi_elemento_con_refuso_in_attuale_non_e_gia_applicata(guerrieri):
    """Scenario «refuso in attuale su Shugo»: l'elemento da togliere non c'è con quel testo e la
    lista NON è ancora quella attesa: prima risultava «già applicata» (niente era stato tolto)."""
    abilita = copia_db()["Alfa"]["abilita"]
    con_refuso = dict(abilita[0], nome="Prima ")                      # refuso
    voce_refuso = vg("Alfa", "abilita[0]", con_refuso, abilita[1:], operazione="rimuovi_elemento")
    applicate, gia, saltate = applica_voci.applica_voci([voce_refuso], guerrieri)
    assert (applicate, gia) == ([], []) and len(saltate) == 1 and "non coincide" in saltate[0][1]
    assert db_guerrieri(guerrieri) == copia_db()


def test_rimuovi_elemento_e_gia_applicata_quando_la_lista_e_quella_attesa(guerrieri):
    abilita = copia_db()["Alfa"]["abilita"]
    voce_giusta = vg("Alfa", "abilita[0]", abilita[0], abilita[1:], operazione="rimuovi_elemento")
    applica_voci.applica_voci([voce_giusta], guerrieri)
    applicate, gia, saltate = applica_voci.applica_voci([voce_giusta], guerrieri)
    assert (len(applicate), len(gia), len(saltate)) == (0, 1, 0)


def test_rimuovi_elemento_con_proposto_sbagliato_non_si_applica(guerrieri):
    """Togliendo l'elemento la lista non diventerebbe quella dichiarata: niente da fare."""
    abilita = copia_db()["Alfa"]["abilita"]
    voce_sbagliata = vg("Alfa", "abilita[0]", abilita[0], [abilita[2]], operazione="rimuovi_elemento")
    _, _, saltate = applica_voci.applica_voci([voce_sbagliata], guerrieri)
    assert "non diventerebbe" in saltate[0][1]
    assert db_guerrieri(guerrieri) == copia_db()


def test_rimuovi_elemento_senza_proposto_e_malformata(guerrieri):
    voce_senza = {"id": "S", "modulo": "Database_Guerriero", "chiave": "Gamma", "campo": "tags[0]",
                  "operazione": "rimuovi_elemento", "attuale": "a"}
    with pytest.raises(ValueError, match="proposto"):
        applica_voci.applica_voci([voce_senza], guerrieri)


def test_il_confronto_di_tipo_vale_anche_dentro_le_liste(guerrieri):
    """[1] e [True] sono liste diverse (come 1 e True): la lista dopo la rimozione si confronta col tipo."""
    assert applica_voci._uguali([1, {"a": 1}], [1, {"a": 1}])
    assert not applica_voci._uguali([1], [True])
    assert not applica_voci._uguali({"a": 1}, {"a": True})
    assert not applica_voci._uguali({"a": 1, "b": 2}, {"b": 2, "a": 1})        # anche l'ordine dei campi


# --- catene di rinomine A -> B -> C ------------------------------------------------------------

def test_catena_di_rinomine_a_lavoro_fatto_e_gia_applicata(guerrieri):
    voci = [vg("Beta", "keywords", [], ["X"], id="V"),
            vg("Beta", proposto="Beta2", operazione="rinomina_chiave", id="R1"),
            vg("Beta2", proposto="Beta3", operazione="rinomina_chiave", id="R2")]
    applicate, gia, saltate = applica_voci.applica_voci(voci, guerrieri)
    assert (len(applicate), len(gia), len(saltate)) == (3, 0, 0)
    assert list(db_guerrieri(guerrieri)) == ["Alfa", "Beta3", "Gamma"]
    applicate, gia, saltate = applica_voci.applica_voci(voci, guerrieri)
    assert (len(applicate), len(gia), len(saltate)) == (0, 3, 0)          # anche la voce sul nome più vecchio


def test_catena_di_rinomine_voce_non_applicata_sul_nome_finale_e_una_discordanza(guerrieri):
    rinomine = [vg("Beta", proposto="Beta2", operazione="rinomina_chiave"),
                vg("Beta2", proposto="Beta3", operazione="rinomina_chiave")]
    applica_voci.applica_voci(rinomine, guerrieri)
    _, gia, saltate = applica_voci.applica_voci([vg("Beta", "keywords", ["Altro"], ["X"])] + rinomine, guerrieri)
    assert len(gia) == 2 and len(saltate) == 1 and "rinominata in 'Beta3'" in saltate[0][1]


def test_catena_circolare_e_malformata(guerrieri):
    with pytest.raises(ValueError, match="circolare"):
        applica_voci.applica_voci([vg("Beta", proposto="Gamma2", operazione="rinomina_chiave"),
                                   vg("Gamma2", proposto="Beta", operazione="rinomina_chiave")], guerrieri)
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


def test_rinomina_gia_applicata_se_la_chiave_nuova_e_a_sua_volta_rinominata(guerrieri):
    rinomine = [vg("Beta", proposto="Beta2", operazione="rinomina_chiave"),
                vg("Beta2", proposto="Beta3", operazione="rinomina_chiave")]
    applica_voci.applica_voci(rinomine, guerrieri)
    _, gia, saltate = applica_voci.applica_voci(rinomine, guerrieri)
    assert len(gia) == 2 and saltate == []
    # una rinomina di una carta che non c'è, il cui nome nuovo non esiste da nessuna parte
    _, gia, saltate = applica_voci.applica_voci([vg("Zeta", proposto="Zeta9", operazione="rinomina_chiave")], guerrieri)
    assert gia == [] and "non trovata" in saltate[0][1]


# --- buchi di mutazione R1, R3, R5, R6, R7 e il confronto sul campo toccato ------------------------

def test_r1_se_cambia_l_ordine_dei_campi_della_carta_toccata_la_voce_e_saltata(guerrieri, monkeypatch):
    originale = applica_voci._togli_elemento

    def scambia(testo, lista, indice):
        return originale(testo, lista, indice).replace(
            '"nome": "Alfa",\n        "stats": {"valore": 3, "armatura": 4},',
            '"stats": {"valore": 3, "armatura": 4},\n        "nome": "Alfa",')

    monkeypatch.setattr(applica_voci, "_togli_elemento", scambia)
    _, _, saltate = applica_voci.applica_voci(
        [vg("Alfa", "abilita[0]", copia_db()["Alfa"]["abilita"][0], operazione="rimuovi_elemento")], guerrieri)
    assert "altri campi della carta" in saltate[0][1]
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


def test_il_campo_toccato_cambia_solo_nel_punto_indicato(tmp_path, monkeypatch):
    """Limite di _resto_invariato (esclude il campo toccato): un elemento ESTRANEO dello stesso
    campo di primo livello che cambiasse di nascosto passerebbe, perché la lista toccata resta
    giusta. Ora il campo si confronta anche come valore, e la voce è saltata."""
    database = ('GUERRIERI_DATABASE = {\n    "X": {\n        "nome": "X",\n'
                '        "abilita": [\n            {"nome": "a", "lista": ["p", "q"]},\n'
                '            {"nome": "b", "lista": []},\n        ],\n    },\n}\n')
    (tmp_path / "Database_Guerriero.py").write_text(database, encoding="utf-8")
    originale = applica_voci._togli_elemento

    def tocca_un_altro_elemento(testo, lista, indice):
        return originale(testo, lista, indice).replace('{"nome": "b"', '{"nome": "B"')

    monkeypatch.setattr(applica_voci, "_togli_elemento", tocca_un_altro_elemento)
    _, _, saltate = applica_voci.applica_voci(
        [vg("X", "abilita[0].lista[0]", "p", ["q"], operazione="rimuovi_elemento")], tmp_path)
    assert len(saltate) == 1 and "anche fuori dal punto indicato" in saltate[0][1]
    assert (tmp_path / "Database_Guerriero.py").read_text(encoding="utf-8") == database


def test_sostituisci_annidato_senza_manomissioni_si_applica(tmp_path):
    database = ('GUERRIERI_DATABASE = {\n    "X": {\n        "abilita": [\n'
                '            {"nome": "a", "lista": ["p", "q"]},\n            {"nome": "b"},\n        ],\n    },\n}\n')
    (tmp_path / "Database_Guerriero.py").write_text(database, encoding="utf-8")
    applicate, _, saltate = applica_voci.applica_voci(
        [vg("X", "abilita[1].nome", "b", "bb"), vg("X", "abilita[0].lista", ["p", "q"], ["p", "qq"])], tmp_path)
    assert len(applicate) == 2 and saltate == []


def test_r3_carta_che_non_sta_su_righe_sue_non_si_toglie(tmp_path):
    database = ('DATABASE_SPECIALI = {\n'
                '    "A": {"nome": "A"}, "B": {"nome": "B"},\n'
                '    "C": {\n        "nome": "C",\n    }, "D": {"nome": "D"},\n'
                '}\n')
    (tmp_path / "Database_Speciale.py").write_text(database, encoding="utf-8")
    voci = [{"id": "B", "modulo": "Database_Speciale", "chiave": "B", "attuale": "B", "operazione": "rimuovi_carta"},
            {"id": "A", "modulo": "Database_Speciale", "chiave": "A", "attuale": "A", "operazione": "rimuovi_carta"},
            {"id": "C", "modulo": "Database_Speciale", "chiave": "C", "attuale": "C", "operazione": "rimuovi_carta"}]
    applicate, _, saltate = applica_voci.applica_voci(voci, tmp_path)
    assert applicate == []
    assert [m for _, m in saltate] == ["la carta non sta su righe sue: non si toglie in automatico"] * 3
    assert (tmp_path / "Database_Speciale.py").read_text(encoding="utf-8") == database


def test_r5_dizionari_resi_con_lo_spazio_dopo_i_due_punti(guerrieri):
    nuovo = {"valore": 9, "armatura": 4, "extra": {"a": [1, True], "b": None}}
    applicate, _, saltate = applica_voci.applica_voci(
        [vg("Alfa", "stats", {"valore": 3, "armatura": 4}, nuovo)], guerrieri)
    assert len(applicate) == 1 and saltate == []
    assert ('"stats": {"valore": 9, "armatura": 4, "extra": {"a": [1, True], "b": None}},'
            in leggi_g(guerrieri))
    assert db_guerrieri(guerrieri)["Alfa"]["stats"] == nuovo


def test_r6_sostituisci_con_percorso_che_finisce_con_un_indice_e_malformata(guerrieri):
    with pytest.raises(ValueError, match="sostituisci"):
        applica_voci.applica_voci([vg("Gamma", "tags[0]", "a", "z")], guerrieri)
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


@pytest.mark.parametrize("chiave", ["Alfa", "Beta", "Gamma"])
def test_r7_rimuovi_carta_togliendo_la_carta_sbagliata_e_saltata(guerrieri, monkeypatch, chiave):
    """Se la rimozione portasse via un'altra carta (o più carte), l'elenco delle carte non è quello atteso."""
    altra = "Gamma" if chiave != "Gamma" else "Alfa"
    originale = applica_voci._togli_carta

    def sbagliata(testo, nodo_database, indice):
        # toglie la carta `altra` e non quella chiesta
        chiavi = [k.value for k in nodo_database.keys]
        return originale(testo, nodo_database, chiavi.index(altra))

    monkeypatch.setattr(applica_voci, "_togli_carta", sbagliata)
    _, _, saltate = applica_voci.applica_voci([vg(chiave, attuale=chiave, operazione="rimuovi_carta")], guerrieri)
    assert "elenco delle carte" in saltate[0][1]
    assert leggi_g(guerrieri) == DATABASE_GUERRIERI


# --- inserisci_elemento (Lotto 3a) --------------------------------------------------------------------

DATABASE_INSERIMENTI = '''\
# testa del file
GUERRIERI_DATABASE = {
    "Vuoto": {
        "nome": "Vuoto",
        "abilita": [],
        "keywords": ["Uno", "Due"],
        "quantita": 1,
    },

    "Pieno": {
        "nome": "Pieno",
        "abilita": [
            {
                "nome": "Prima",
                "tipo": "Azioni"
            },
            # commento fra gli elementi
            {
                "nome": "Seconda",
                "tipo": "Arte"
            },
        ],
        "keywords": [],
        "quantita": 2,
    },

    "Solo": {
        "nome": "Solo",
        "tags": ["a"],
        "abilita": [{"nome": "Unica", "tipo": "Azioni"}],
        "conta": [1],
    },

    "Nidi": {
        "nome": "Nidi",
        "abilita": [{"nome": "A", "tags": ["x"]}, {"nome": "B", "tags": []}],
    },

    "Commento": {
        "nome": "Commento",
        "tags": [
            "s1",
            "s2",  # commento sull'ultimo
        ],
        "altre": [
            "t1",
            "t2"  # senza virgola finale
        ],
    },
}
'''
NUOVA_ABILITA = {"nome": "Nuova", "descrizione": "Più è meglio: così", "tipo": "Azioni", "costo_destino": 0,
                 "target": "Guerrieri Mishima", "timing": "Sempre"}
PRIMA = {"nome": "Prima", "tipo": "Azioni"}
SECONDA = {"nome": "Seconda", "tipo": "Arte"}


@pytest.fixture
def inserimenti(tmp_path):
    (tmp_path / "Database_Guerriero.py").write_text(DATABASE_INSERIMENTI, encoding="utf-8")
    return tmp_path


def vi(chiave, campo, attuale, proposto, **resto):
    return {"id": "I", "operazione": "inserisci_elemento", "modulo": "Database_Guerriero", "chiave": chiave,
            "campo": campo, "attuale": attuale, "proposto": proposto, **resto}


def db_inserimenti(cartella):
    return db_guerrieri(cartella)


def copia_inserimenti():
    spazio = {}
    exec(compile(DATABASE_INSERIMENTI, "finto", "exec"), spazio)
    return spazio["GUERRIERI_DATABASE"]


def test_inserisci_in_una_lista_vuota_scrive_su_piu_righe_con_l_indentazione_del_file(inserimenti):
    applicate, _, saltate = applica_voci.applica_voci([vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA)], inserimenti)
    assert len(applicate) == 1 and saltate == []
    atteso = DATABASE_INSERIMENTI.replace('''        "abilita": [],
        "keywords": ["Uno", "Due"],''', '''        "abilita": [
            {
                "nome": "Nuova",
                "descrizione": "Più è meglio: così",
                "tipo": "Azioni",
                "costo_destino": 0,
                "target": "Guerrieri Mishima",
                "timing": "Sempre"
            }
        ],
        "keywords": ["Uno", "Due"],''')
    assert leggi_g(inserimenti) == atteso
    voluto = copia_inserimenti(); voluto["Vuoto"]["abilita"] = [NUOVA_ABILITA]
    solo_cambia(inserimenti, voluto)


def test_accoda_a_una_lista_su_piu_righe_conserva_virgola_finale_e_commento(inserimenti):
    applicate, _, saltate = applica_voci.applica_voci(
        [vi("Pieno", "abilita[2]", [PRIMA, SECONDA], {"nome": "Terza", "tipo": "Azioni"})], inserimenti)
    assert len(applicate) == 1 and saltate == []
    atteso = DATABASE_INSERIMENTI.replace('''                "tipo": "Arte"
            },
        ],''', '''                "tipo": "Arte"
            },
            {
                "nome": "Terza",
                "tipo": "Azioni"
            },
        ],''')
    assert leggi_g(inserimenti) == atteso


@pytest.mark.parametrize("indice,ordine", [(0, ["Nuova", "Prima", "Seconda"]), (1, ["Prima", "Nuova", "Seconda"]),
                                           (2, ["Prima", "Seconda", "Nuova"])])
def test_inserisci_nella_posizione_indicata(inserimenti, indice, ordine):
    applicate, _, saltate = applica_voci.applica_voci(
        [vi("Pieno", f"abilita[{indice}]", [PRIMA, SECONDA], {"nome": "Nuova", "tipo": "Azioni"})], inserimenti)
    assert len(applicate) == 1 and saltate == []
    assert [a["nome"] for a in db_inserimenti(inserimenti)["Pieno"]["abilita"]] == ordine
    assert "# commento fra gli elementi" in leggi_g(inserimenti) and "# testa del file" in leggi_g(inserimenti)
    assert db_inserimenti(inserimenti)["Vuoto"] == copia_inserimenti()["Vuoto"]


def test_inserisci_in_una_lista_su_una_riga_resta_su_una_riga(inserimenti):
    applica_voci.applica_voci([vi("Vuoto", "keywords[1]", ["Uno", "Due"], "Mezzo")], inserimenti)
    applica_voci.applica_voci([vi("Vuoto", "keywords[3]", ["Uno", "Mezzo", "Due"], "Fine")], inserimenti)
    assert '"keywords": ["Uno", "Mezzo", "Due", "Fine"],' in leggi_g(inserimenti)


def test_inserisci_una_stringa_in_una_lista_vuota(inserimenti):
    applica_voci.applica_voci([vi("Pieno", "keywords[0]", [], "Prima")], inserimenti)
    assert '''        "keywords": [
            "Prima"
        ],''' in leggi_g(inserimenti)


def test_inserisci_con_attuale_diverso_e_saltato_e_non_scrive(inserimenti):
    _, _, saltate = applica_voci.applica_voci([vi("Pieno", "abilita[1]", [PRIMA], NUOVA_ABILITA)], inserimenti)
    assert len(saltate) == 1 and "non coincide" in saltate[0][1]
    assert leggi_g(inserimenti) == DATABASE_INSERIMENTI


def test_inserisci_oltre_la_fine_e_saltato(inserimenti):
    _, _, saltate = applica_voci.applica_voci([vi("Pieno", "abilita[3]", [PRIMA, SECONDA], NUOVA_ABILITA)], inserimenti)
    assert len(saltate) == 1 and "oltre la fine" in saltate[0][1]
    assert leggi_g(inserimenti) == DATABASE_INSERIMENTI


def test_inserisci_e_gia_applicata_solo_se_la_lista_e_quella_attesa(inserimenti):
    voce_ = vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA)
    applica_voci.applica_voci([voce_], inserimenti)
    dopo = leggi_g(inserimenti)
    applicate, gia, saltate = applica_voci.applica_voci([voce_], inserimenti)
    assert (applicate, len(gia), saltate) == ([], 1, [])
    assert leggi_g(inserimenti) == dopo
    # un elemento diverso nella stessa posizione NON è «già applicata»
    diversa = vi("Vuoto", "abilita[0]", [], {**NUOVA_ABILITA, "nome": "Altra"})
    applicate, gia, saltate = applica_voci.applica_voci([diversa], inserimenti)
    assert (applicate, gia) == ([], []) and len(saltate) == 1


def test_inserisci_non_tocca_il_resto_del_database_ne_i_campi_della_carta(inserimenti):
    applica_voci.applica_voci([vi("Pieno", "abilita[0]", [PRIMA, SECONDA], NUOVA_ABILITA)], inserimenti)
    atteso = copia_inserimenti(); atteso["Pieno"]["abilita"].insert(0, NUOVA_ABILITA)
    solo_cambia(inserimenti, atteso)
    assert list(db_inserimenti(inserimenti)["Pieno"]) == list(copia_inserimenti()["Pieno"])


def test_inserisci_conserva_i_fine_riga_crlf(tmp_path):
    (tmp_path / "Database_Guerriero.py").write_bytes(DATABASE_INSERIMENTI.replace("\n", "\r\n").encode("utf-8"))
    applicate, _, _ = applica_voci.applica_voci([vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA)], tmp_path)
    assert len(applicate) == 1
    grezzo = (tmp_path / "Database_Guerriero.py").read_bytes()
    assert grezzo.count(b"\n") == grezzo.count(b"\r\n") and b"Nuova" in grezzo


def test_inserisci_usa_la_tabulazione_se_il_file_la_usa(tmp_path):
    testo = 'GUERRIERI_DATABASE = {\n\t"A": {\n\t\t"nome": "A",\n\t\t"abilita": [],\n\t},\n}\n'
    (tmp_path / "Database_Guerriero.py").write_text(testo, encoding="utf-8")
    applica_voci.applica_voci([vi("A", "abilita[0]", [], {"nome": "X", "tipo": "Y"})], tmp_path)
    assert '\t\t"abilita": [\n\t\t\t{\n\t\t\t\t"nome": "X",\n\t\t\t\t"tipo": "Y"\n\t\t\t}\n\t\t],' in leggi_g(tmp_path)


def test_inserisci_in_una_lista_con_elementi_non_letterali_e_saltato(tmp_path):
    testo = 'X = 1\nGUERRIERI_DATABASE = {\n    "A": {\n        "nome": "A",\n        "keywords": [X, "b"],\n    },\n}\n'
    (tmp_path / "Database_Guerriero.py").write_text(testo, encoding="utf-8")
    _, _, saltate = applica_voci.applica_voci([vi("A", "keywords[0]", [1, "b"], "c")], tmp_path)
    assert len(saltate) == 1 and "letterale" in saltate[0][1]


def test_inserisci_su_un_campo_che_non_e_una_lista_e_saltato(inserimenti):
    _, _, saltate = applica_voci.applica_voci([vi("Vuoto", "nome[0]", [], "x")], inserimenti)
    assert len(saltate) == 1 and "lista" in saltate[0][1]


def test_inserisci_carta_o_campo_inesistenti_sono_saltati(inserimenti):
    _, _, saltate = applica_voci.applica_voci([vi("Non c'è", "abilita[0]", [], "x"),
                                               vi("Vuoto", "inventato[0]", [], "x")], inserimenti)
    assert [m for _, m in saltate] == ["carta non trovata nel database", "campo non trovato sulla carta"]


@pytest.mark.parametrize("campo,attuale", [("abilita", []), ("abilita[x]", []), ("abilita[0]", "non una lista")])
def test_inserisci_malformata_ferma_tutto_senza_scrivere(inserimenti, campo, attuale):
    with pytest.raises(ValueError):
        applica_voci.applica_voci([vi("Vuoto", "keywords[1]", ["Uno", "Due"], "x"), vi("Vuoto", campo, attuale, "x")],
                                  inserimenti)
    assert leggi_g(inserimenti) == DATABASE_INSERIMENTI


def test_inserisci_sintassi_rotta_intercettata(inserimenti, monkeypatch):
    monkeypatch.setattr(applica_voci, "_inserisci_elemento", lambda testo, lista, indice, elemento: testo + "[")
    _, _, saltate = applica_voci.applica_voci([vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA)], inserimenti)
    assert len(saltate) == 1 and "sintassi" in saltate[0][1]
    assert leggi_g(inserimenti) == DATABASE_INSERIMENTI


def test_inserisci_lista_diversa_da_attesa_dopo_l_inserimento_e_saltata(inserimenti, monkeypatch):
    originale = applica_voci._inserisci_elemento
    monkeypatch.setattr(applica_voci, "_inserisci_elemento",
                        lambda testo, lista, indice, elemento: originale(testo, lista, indice, {"nome": "Altro"}))
    _, _, saltate = applica_voci.applica_voci([vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA)], inserimenti)
    assert len(saltate) == 1 and "non è quella attesa" in saltate[0][1]
    assert leggi_g(inserimenti) == DATABASE_INSERIMENTI


def test_inserisci_altra_carta_toccata_e_saltata(inserimenti, monkeypatch):
    originale = applica_voci._inserisci_elemento

    def sbagliata(testo, lista, indice, elemento):
        return originale(testo, lista, indice, elemento).replace('"quantita": 2', '"quantita": 3')

    monkeypatch.setattr(applica_voci, "_inserisci_elemento", sbagliata)
    _, _, saltate = applica_voci.applica_voci([vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA)], inserimenti)
    assert len(saltate) == 1 and "altre carte o campi" in saltate[0][1]


def test_inserisci_un_commento_perso_e_saltato(inserimenti, monkeypatch):
    originale = applica_voci._inserisci_elemento
    monkeypatch.setattr(applica_voci, "_inserisci_elemento",
                        lambda testo, lista, indice, elemento: originale(testo, lista, indice, elemento)
                        .replace("# commento fra gli elementi", ""))
    _, _, saltate = applica_voci.applica_voci([vi("Pieno", "abilita[0]", [PRIMA, SECONDA], NUOVA_ABILITA)], inserimenti)
    assert len(saltate) == 1 and "commento" in saltate[0][1]


def test_inserisci_campo_toccato_cambiato_fuori_dal_punto_e_saltato(inserimenti, monkeypatch):
    originale = applica_voci._inserisci_elemento
    monkeypatch.setattr(applica_voci, "_inserisci_elemento",
                        lambda testo, lista, indice, elemento: originale(testo, lista, indice, elemento)
                        .replace('"nome": "Seconda"', '"nome": "Cambiata"'))
    _, _, saltate = applica_voci.applica_voci([vi("Pieno", "abilita[0]", [PRIMA, SECONDA], NUOVA_ABILITA)], inserimenti)
    assert len(saltate) == 1 and "non è quella attesa" in saltate[0][1]


def test_inserisci_il_file_riletto_con_la_riga_di_comando(inserimenti, tmp_path):
    percorso = tmp_path / "voci.json"
    percorso.write_text(json.dumps({"voci": [vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA)]}), encoding="utf-8")
    argomenti = [str(percorso), "--cartella-database", str(inserimenti)]
    assert applica_voci.main(argomenti) == 0
    assert applica_voci.main(argomenti) == 0            # rieseguita: già applicata
    assert db_inserimenti(inserimenti)["Vuoto"]["abilita"] == [NUOVA_ABILITA]


@pytest.mark.parametrize("indice,atteso", [(0, '["b", "a"]'), (1, '["a", "b"]')])
def test_inserisci_in_una_lista_di_un_solo_elemento_su_una_riga(inserimenti, indice, atteso):
    applica_voci.applica_voci([vi("Solo", f"tags[{indice}]", ["a"], "b")], inserimenti)
    assert f'"tags": {atteso},' in leggi_g(inserimenti)


def test_inserisci_in_una_lista_di_dizionari_su_una_riga_resta_su_una_riga(inserimenti):
    applica_voci.applica_voci([vi("Solo", "abilita[1]", [{"nome": "Unica", "tipo": "Azioni"}], {"nome": "Due"})],
                              inserimenti)
    assert '"abilita": [{"nome": "Unica", "tipo": "Azioni"}, {"nome": "Due"}],' in leggi_g(inserimenti)


def test_inserisci_prima_di_un_elemento_scrive_l_esatto_testo_con_il_commento_al_suo_posto(inserimenti):
    applica_voci.applica_voci([vi("Pieno", "abilita[1]", [PRIMA, SECONDA], {"nome": "Nuova", "tipo": "Azioni"})],
                              inserimenti)
    assert '''            # commento fra gli elementi
            {
                "nome": "Nuova",
                "tipo": "Azioni"
            },
            {
                "nome": "Seconda",''' in leggi_g(inserimenti)


def test_inserisci_non_e_gia_applicata_se_il_tipo_dell_elemento_e_diverso(inserimenti):
    """`[1]` e `[True]` sono uguali per Python ma non per lo script."""
    _, gia, saltate = applica_voci.applica_voci([vi("Solo", "conta[0]", [], True)], inserimenti)
    assert gia == [] and len(saltate) == 1


def test_inserisci_senza_attuale_e_malformata(inserimenti):
    voce_ = vi("Vuoto", "keywords[0]", ["Uno", "Due"], "x")
    del voce_["attuale"]
    with pytest.raises(ValueError, match="mancano attuale"):
        applica_voci.applica_voci([voce_], inserimenti)


def test_inserisci_in_una_lista_annidata_e_controlla_anche_il_resto_del_campo(inserimenti, monkeypatch):
    voce_ = vi("Nidi", "abilita[0].tags[1]", ["x"], "y")
    applicate, _, saltate = applica_voci.applica_voci([voce_], inserimenti)
    assert len(applicate) == 1 and saltate == []
    assert '"abilita": [{"nome": "A", "tags": ["x", "y"]}, {"nome": "B", "tags": []}],' in leggi_g(inserimenti)
    # se l'inserimento portasse un'altra modifica nello stesso campo `abilita`, la voce è saltata
    (inserimenti / "Database_Guerriero.py").write_text(DATABASE_INSERIMENTI, encoding="utf-8")
    originale = applica_voci._inserisci_elemento
    monkeypatch.setattr(applica_voci, "_inserisci_elemento",
                        lambda testo, lista, indice, elemento: originale(testo, lista, indice, elemento)
                        .replace('"nome": "B"', '"nome": "C"'))
    _, _, saltate = applica_voci.applica_voci([voce_], inserimenti)
    assert len(saltate) == 1 and "fuori dal punto indicato" in saltate[0][1]


# --- accodare dopo un commento (Lotto 3d) ------------------------------------------------------

def test_accodando_il_commento_finale_resta_all_ultimo_elemento(inserimenti):
    applicate, _, saltate = applica_voci.applica_voci([vi("Commento", "tags[2]", ["s1", "s2"], "s3")], inserimenti)
    assert len(applicate) == 1 and saltate == []
    assert '''            "s2",  # commento sull'ultimo
            "s3",
        ],''' in leggi_g(inserimenti)
    assert db_inserimenti(inserimenti)["Commento"]["tags"] == ["s1", "s2", "s3"]


def test_accodando_senza_virgola_finale_la_virgola_va_all_ultimo_prima_del_commento(inserimenti):
    applica_voci.applica_voci([vi("Commento", "altre[2]", ["t1", "t2"], "t3")], inserimenti)
    assert '''            "t2",  # senza virgola finale
            "t3"
        ],''' in leggi_g(inserimenti)
    assert db_inserimenti(inserimenti)["Commento"]["altre"] == ["t1", "t2", "t3"]


def test_accodando_dopo_un_commento_con_crlf_conserva_i_fine_riga(tmp_path):
    (tmp_path / "Database_Guerriero.py").write_bytes(DATABASE_INSERIMENTI.replace("\n", "\r\n").encode("utf-8"))
    applicate, _, _ = applica_voci.applica_voci([vi("Commento", "tags[2]", ["s1", "s2"], "s3")], tmp_path)
    assert len(applicate) == 1
    grezzo = (tmp_path / "Database_Guerriero.py").read_bytes()
    assert grezzo.count(b"\n") == grezzo.count(b"\r\n")
    assert b'"s2",  # commento sull\'ultimo\r\n            "s3",\r\n' in grezzo


def test_inserendo_prima_di_un_elemento_con_il_commento_sulla_riga_precedente_il_commento_non_si_sposta(inserimenti):
    applica_voci.applica_voci([vi("Commento", "tags[1]", ["s1", "s2"], "mezzo")], inserimenti)
    assert '''            "s1",
            "mezzo",
            "s2",  # commento sull'ultimo''' in leggi_g(inserimenti)


# --- «già applicata» anche dopo voci successive sulla stessa lista (Lotto 3c) ------------------------------

def vs(chiave, campo, attuale, proposto, **resto):
    return {"id": "S", "modulo": "Database_Guerriero", "chiave": chiave, "campo": campo,
            "attuale": attuale, "proposto": proposto, **resto}


def _rieseguite(cartella, voci):
    """Applica le voci e le riesegue: (esito della prima volta, esito della seconda)."""
    return (applica_voci.applica_voci(voci, cartella), applica_voci.applica_voci(voci, cartella))


def test_inserisci_e_gia_applicata_se_una_voce_successiva_ha_cambiato_l_elemento(inserimenti):
    voci = [vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA),
            vs("Vuoto", "abilita[0].target", "Guerrieri Mishima", "Guerrieri Capitol")]
    (a1, g1, s1), (a2, g2, s2) = _rieseguite(inserimenti, voci)
    assert (len(a1), g1, s1) == (2, [], [])
    assert (a2, len(g2), s2) == ([], 2, [])
    assert db_inserimenti(inserimenti)["Vuoto"]["abilita"][0]["target"] == "Guerrieri Capitol"


def test_inserisci_e_gia_applicata_con_due_inserimenti_sulla_stessa_lista(inserimenti):
    voci = [vi("Pieno", "abilita[2]", [PRIMA, SECONDA], {"nome": "Terza", "tipo": "X"}),
            vi("Pieno", "abilita[3]", [PRIMA, SECONDA, {"nome": "Terza", "tipo": "X"}], {"nome": "Quarta", "tipo": "Y"})]
    (a1, _, s1), (a2, g2, s2) = _rieseguite(inserimenti, voci)
    assert (len(a1), s1) == (2, [])
    assert (a2, len(g2), s2) == ([], 2, [])


def test_inserisci_e_gia_applicata_se_una_voce_successiva_toglie_un_elemento(inserimenti):
    nuova, extra = {"nome": "Seconda", "tipo": "Z"}, {"nome": "Extra", "tipo": "W"}
    voci = [vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA),
            vi("Vuoto", "abilita[1]", [NUOVA_ABILITA], extra),
            vs("Vuoto", "abilita[0]", NUOVA_ABILITA, [extra], operazione="rimuovi_elemento")]
    (a1, _, s1), (a2, g2, s2) = _rieseguite(inserimenti, voci)
    assert (len(a1), s1) == (3, [])
    assert (a2, len(g2), s2) == ([], 3, [])
    assert db_inserimenti(inserimenti)["Vuoto"]["abilita"] == [extra]


def test_inserisci_e_gia_applicata_se_una_voce_successiva_riscrive_tutta_la_lista(inserimenti):
    riscritta = [{"nome": "Riscritta", "tipo": "Z"}]
    voci = [vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA), vs("Vuoto", "abilita", [NUOVA_ABILITA], riscritta)]
    (a1, _, s1), (a2, g2, s2) = _rieseguite(inserimenti, voci)
    assert (len(a1), s1) == (2, [])
    assert (a2, len(g2), s2) == ([], 2, [])


def test_inserisci_non_e_gia_applicata_se_la_lista_e_stata_cambiata_fuori_dall_elenco(inserimenti):
    voci = [vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA)]
    applica_voci.applica_voci(voci, inserimenti)
    applica_voci.applica_voci([vs("Vuoto", "abilita[0].target", "Guerrieri Mishima", "Altro")], inserimenti)
    a, g, s = applica_voci.applica_voci(voci, inserimenti)
    assert (a, g) == ([], []) and len(s) == 1


def test_inserisci_e_gia_applicata_anche_se_le_voci_sono_state_applicate_solo_in_parte(inserimenti):
    voci = [vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA),
            vs("Vuoto", "abilita[0].target", "Guerrieri Mishima", "Guerrieri Capitol"),
            vs("Vuoto", "abilita[0].target", "Guerrieri Capitol", "Guerrieri Bauhaus")]
    applica_voci.applica_voci(voci[:2], inserimenti)             # lista a uno stato intermedio
    applicate, gia, saltate = applica_voci.applica_voci(voci, inserimenti)
    assert [v["target"] if False else v["proposto"] for v in applicate] == ["Guerrieri Bauhaus"]
    assert len(gia) == 2 and saltate == []


def test_inserisci_una_voce_su_un_altro_campo_non_rende_gia_applicata_la_lista(inserimenti):
    voci = [vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA)]
    applica_voci.applica_voci(voci, inserimenti)
    altra = [{"nome": "Altra", "tipo": "Q"}]
    applica_voci.applica_voci([vs("Vuoto", "abilita", [NUOVA_ABILITA], altra)], inserimenti)
    # una voce successiva su un campo diverso con `proposto` uguale alla lista di oggi non conta
    a, g, s = applica_voci.applica_voci(voci + [vs("Vuoto", "keywords", ["Uno", "Due"], altra)], inserimenti)
    assert g == [] and len(s) >= 1


def test_inserisci_una_voce_successiva_su_un_altra_carta_o_lista_non_conta(inserimenti):
    voci = [vi("Vuoto", "abilita[0]", [], NUOVA_ABILITA)]
    applica_voci.applica_voci(voci, inserimenti)
    applica_voci.applica_voci([vs("Vuoto", "abilita[0].target", "Guerrieri Mishima", "Altro")], inserimenti)
    # voci successive che non riguardano questa lista (altro campo, altra carta) non rendono «già applicata»
    a, g, s = applica_voci.applica_voci(
        voci + [vs("Vuoto", "quantita", 1, 2), vs("Pieno", "abilita[0].tipo", "Azioni", "Arte")], inserimenti)
    assert g == [] and len(s) >= 1


# --- tutti i lotti, in ordine, sul database di oggi (Lotto 3c) ---------------------------------------------

ORDINE_LOTTI = ["lotto_01.json", "lotto_01b.json", "lotto_01c.json", "lotto_02a.json", "lotto_02b.json",
                "lotto_02d.json", "lotto_02c.json", "lotto_02f.json", "lotto_03.json", "lotto_03_tipi.json",
                "lotto_03d.json", "lotto_04e.json", "lotto_04f.json", "lotto_speciali_mod0.json", "lotto_03e.json",
                "lotto_05a.json", "lotto_05a_k88_k92.json", "lotto_05a_revisione.json",
                "lotto_05b.json", "lotto_05b_k112.json"]
CARTELLA_CORREZIONI = PERCORSO_SCRIPT.parent
CARTELLA_DATABASE_REALE = PERCORSO_SCRIPT.parents[2] / "source" / "data_base_cards"


def _voci_di_tutti_i_lotti():
    return applica_voci.carica_voci([CARTELLA_CORREZIONI / nome for nome in ORDINE_LOTTI])


def test_ogni_file_di_voci_e_nell_elenco_dei_lotti():
    """Un file lotto_*.json nuovo va aggiunto a ORDINE_LOTTI (nell'ordine in cui si applica)."""
    presenti = sorted(p.name for p in CARTELLA_CORREZIONI.glob("lotto_*.json"))
    assert presenti == sorted(ORDINE_LOTTI)


@pytest.mark.lento
def test_riesecuzione_a_secco_di_tutti_i_lotti_non_applica_ne_salta_nulla():
    """
    Il database di oggi è già corretto: tutte le voci, nell'ordine dei commit, devono risultare
    «già applicate». Una voce applicata o saltata vuol dire che una correzione è stata persa, o
    che una voce posteriore ne ha cambiato il risultato senza che le voci lo sappiano.
    """
    applicate, gia, saltate = applica_voci.applica_voci(_voci_di_tutti_i_lotti(), CARTELLA_DATABASE_REALE, a_secco=True)
    assert [(v["id"], m) for v, m in saltate] == []
    assert [v["id"] for v in applicate] == []
    assert len(gia) == len(_voci_di_tutti_i_lotti())


def test_una_voce_dopo_i_lotti_che_cambia_un_inserimento_non_rompe_la_riesecuzione(tmp_path):
    """Lo scenario del Lord Nozaki: una voce posteriore cambia il `target` dell'abilità inserita dal Lotto 3."""
    import shutil
    copia = tmp_path / "db"
    shutil.copytree(CARTELLA_DATABASE_REALE, copia, ignore=shutil.ignore_patterns("__pycache__"))
    successiva = {"id": "L99", "modulo": "Database_Guerriero", "chiave": "Lord Nozaki",
                  "campo": "abilita[0].target", "attuale": "Guerrieri Mishima", "proposto": "Guerrieri Mishima e Capitol"}
    voci = applica_voci.carica_voci([CARTELLA_CORREZIONI / "lotto_03.json"]) + [successiva]
    applicate, _, saltate = applica_voci.applica_voci(voci, copia)
    assert [v["id"] for v in applicate] == ["L99"] and saltate == []
    applicate, gia, saltate = applica_voci.applica_voci(voci, copia)
    assert applicate == [] and saltate == [] and len(gia) == len(voci)


# --- il nome DOOMTROOPER (Lotto 5a-1) ------------------------------------------------------------

DOOMTROOPER_LISTA = ["Bauhaus", "Mishima", "Cybertronic", "Imperiale", "Capitol", "Mercenario", "Fratellanza"]
DATABASE_CON_NOME = '''\
from source.cards.Guerriero import DOOMTROOPER

DATABASE_EQUIPAGGIAMENTO = {
    "Ticker": {
        "nome": "Ticker",
        "fazioni_permesse": DOOMTROOPER,
        "restrizioni_guerriero": [],
    },
    "Altra": {
        "nome": "Altra",
        "fazioni_permesse": DOOMTROOPER,
        "restrizioni_guerriero": [],
    },
}
'''


def voce_nome(chiave, attuale, proposto, campo="fazioni_permesse"):
    return {"id": "N", "modulo": "Database_Equipaggiamento", "chiave": chiave, "campo": campo,
            "attuale": attuale, "proposto": proposto}


def test_i_nomi_noti_coincidono_con_quelli_del_progetto():
    """`NOMI_NOTI` e' una copia: se `DOOMTROOPER` cambia, la copia va aggiornata."""
    from source.cards.Guerriero import DOOMTROOPER
    assert applica_voci.NOMI_NOTI == {"DOOMTROOPER": list(DOOMTROOPER)} and DOOMTROOPER == DOOMTROOPER_LISTA


def test_una_voce_sostituisce_il_nome_doomtrooper(tmp_path):
    (tmp_path / "Database_Equipaggiamento.py").write_text(DATABASE_CON_NOME, encoding="utf-8")
    applicate, gia, saltate = applica_voci.applica_voci(
        [voce_nome("Ticker", DOOMTROOPER_LISTA, [])], tmp_path)
    assert len(applicate) == 1 and not saltate
    testo = (tmp_path / "Database_Equipaggiamento.py").read_text(encoding="utf-8")
    # solo la carta indicata cambia; l'altra conserva il nome
    assert testo.count("DOOMTROOPER,") == 1 and '"fazioni_permesse": [],' in testo


def test_il_nome_doomtrooper_si_confronta_con_attuale(tmp_path):
    (tmp_path / "Database_Equipaggiamento.py").write_text(DATABASE_CON_NOME, encoding="utf-8")
    _, _, saltate = applica_voci.applica_voci([voce_nome("Ticker", ["Bauhaus"], [])], tmp_path)
    assert len(saltate) == 1 and "non coincide" in saltate[0][1]
    assert (tmp_path / "Database_Equipaggiamento.py").read_text(encoding="utf-8") == DATABASE_CON_NOME


def test_una_voce_su_un_nome_non_noto_resta_saltata(tmp_path):
    testo = DATABASE_CON_NOME.replace("DOOMTROOPER,\n        \"restrizioni_guerriero\": [],\n    },\n    \"Altra\"",
                                      "ALTRO_NOME,\n        \"restrizioni_guerriero\": [],\n    },\n    \"Altra\"")
    (tmp_path / "Database_Equipaggiamento.py").write_text(testo, encoding="utf-8")
    _, _, saltate = applica_voci.applica_voci([voce_nome("Ticker", DOOMTROOPER_LISTA, [])], tmp_path)
    assert len(saltate) == 1 and "letterale" in saltate[0][1]


def test_la_voce_sul_nome_e_gia_applicata_alla_seconda_esecuzione(tmp_path):
    (tmp_path / "Database_Equipaggiamento.py").write_text(DATABASE_CON_NOME, encoding="utf-8")
    voce = voce_nome("Ticker", DOOMTROOPER_LISTA, [])
    applica_voci.applica_voci([voce], tmp_path)
    applicate, gia, saltate = applica_voci.applica_voci([voce], tmp_path)
    assert not applicate and len(gia) == 1 and not saltate


# --- il controllo «cambia solo il punto indicato» conosce i nomi noti (Lotto 5a-5) ----------------

CARTA_CON_NOME = '''\
DATABASE_RELIQUIE = {
    "Armatura": {
        "nome": "Armatura",
        "restrizioni": {"fazioni_permesse": %s, "corporazioni_specifiche": %s},
    },
}
'''


def _radice(prima_fazioni, prima_corp, dopo_fazioni, dopo_corp, proposto=("Solo Doomtrooper",)):
    return applica_voci._radice_come_atteso(
        CARTA_CON_NOME % (prima_fazioni, prima_corp), CARTA_CON_NOME % (dopo_fazioni, dopo_corp),
        "DATABASE_RELIQUIE", "Armatura", applica_voci._percorso("restrizioni.corporazioni_specifiche"),
        "sostituisci", list(proposto))


def test_la_radice_con_il_nome_doomtrooper_e_controllata():
    """L5A-42: dentro `restrizioni` c'era `fazioni_permesse: DOOMTROOPER` e il controllo veniva saltato."""
    motivo = _radice("DOOMTROOPER", "[]", "[]", '["Solo Doomtrooper"]')   # la voce ha cambiato anche fazioni_permesse
    assert motivo and "fuori dal punto indicato" in motivo


def test_la_radice_con_il_nome_doomtrooper_intatto_e_a_posto():
    assert _radice("DOOMTROOPER", "[]", "DOOMTROOPER", '["Solo Doomtrooper"]') is None


def test_la_radice_con_un_nome_non_noto_non_si_confronta():
    """Un nome fuori da NOMI_NOTI non e' leggibile: nessun giudizio (resta il controllo sul resto della carta)."""
    assert _radice("ALTRO_NOME", "[]", "[]", '["Solo Doomtrooper"]') is None


def test_la_radice_con_il_nome_doomtrooper_dopo_la_modifica_e_controllata():
    """Anche il testo DOPO la modifica contiene il nome: se il punto indicato non e' quello atteso, si vede."""
    motivo = _radice("DOOMTROOPER", "[]", "DOOMTROOPER", "[]")   # la voce non ha cambiato nulla
    assert motivo and "fuori dal punto indicato" in motivo
