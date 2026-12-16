"""
Lotto 5a: compatibilita' di Equipaggiamenti e Reliquie, carta per carta, sui guerrieri veri.
Ogni test ha il caso positivo (chi deve ricevere la carta) e quello negativo (chi non deve).
"""
import importlib

import pytest

from conftest import SPEC_CARTE, crea_guerriero
from source.cards.Guerriero import Fazione
from source.data_base_cards.Database_Guerriero import GUERRIERI_DATABASE, crea_guerriero_da_nome

GUERRIERI = [(n, g) for n in GUERRIERI_DATABASE if (g := crea_guerriero_da_nome(n)) is not None]
DOOMTROOPER = {"Bauhaus", "Mishima", "Cybertronic", "Imperiale", "Capitol", "Mercenario", "Fratellanza"}


def _ammessi(tipo, modulo, factory, nome):
    db = importlib.import_module(f"source.data_base_cards.{modulo}")
    carta = getattr(db, factory)(nome)
    assert carta is not None, f"{nome} non e' costruibile"
    spec = SPEC_CARTE[tipo]
    return {n for n, g in GUERRIERI if spec.permesso(carta, g)}


def _eq(nome):
    return _ammessi("Equipaggiamento", "Database_Equipaggiamento", "crea_equipaggiamento_da_database", nome)


def _rel(nome):
    return _ammessi("Reliquia", "Database_Reliquia", "crea_reliquia_da_database", nome)


def _doomtrooper(n):
    d = GUERRIERI_DATABASE[n]
    return d["fazione"] in DOOMTROOPER or "Doomtrooper senza legame" in (d.get("keywords") or [])


# ---- carta per carta --------------------------------------------------------------------------

MORTIFICATOR = ["Fiore Di Loto", "Gocce Di Incenso", "Granata Paralizzante", "Il Sangue Del Cardinale",
                "Mindslayer", "Sogno Di Platino", "Spirale Di Morte", "Talismano Della Preveggenza", "Veleno Nero"]


@pytest.mark.parametrize("nome", MORTIFICATOR)
def test_gli_equipaggiamenti_dei_mortificator_vanno_ai_soli_quattro_mortificator(nome):
    attesi = {n for n, d in GUERRIERI_DATABASE.items() if "Mortificator" in (d.get("keywords") or [])}
    assert len(attesi) == 4, "K59: i Mortificator devono essere esattamente 4"
    assert _eq(nome) == attesi


def test_combat_coordinator_solo_al_tutore():
    assert _eq("Combat Coordinator") == {"Tutore"}


def test_icarus_solo_all_arcangelo():
    assert _eq("Icarus") == {"Arcangelo"}


def test_lanciafiamme_tormentor_oscura_legione_con_v_5_o_meno():
    attesi = {n for n, d in GUERRIERI_DATABASE.items()
              if d["fazione"] == "Oscura Legione" and d["stats"]["valore"] <= 5}
    assert _eq("Lanciafiamme Tormentor") == attesi and len(attesi) == 24


@pytest.mark.parametrize("nome", ["Armatura Benedetta", "Fuoristrada GT B52", "Necromower", "Nimrod MK I",
                                  "Spada E Pistola Punisher", "Ticker"])
def test_equipaggiamenti_per_un_doomtrooper_ne_ammettono_126(nome):
    ammessi = _eq(nome)
    assert ammessi == {n for n in GUERRIERI_DATABASE if _doomtrooper(n)} and len(ammessi) == 126


@pytest.mark.parametrize("nome", ["HMG MK.XIXB Charger", "Southpaw Imperiale", "Il Cannone Automatico Nimrod",
                                  "Retine Cibernetiche", "Bauhaus Great Infurior",
                                  "Incrociatore Leggero Lancelot", "TA 6500 Cybermech"])
def test_senza_restrizione_stampata_l_icona_non_limita(nome):
    assert _eq(nome) == set(GUERRIERI_DATABASE) and len(GUERRIERI_DATABASE) == 187


def test_il_dragonfly_va_solo_ai_bauhaus():
    assert _eq("Klein Helitek Dragonfly") == {n for n, d in GUERRIERI_DATABASE.items() if d["fazione"] == "Bauhaus"}


def test_liber_ereticus_fratellanza_con_v_6_o_piu():
    attesi = {n for n, d in GUERRIERI_DATABASE.items() if d["fazione"] == "Fratellanza" and d["stats"]["valore"] >= 6}
    assert _rel("Liber Ereticus") == attesi and len(attesi) == 11


def test_armatura_del_vero_assassino_ad_ogni_doomtrooper():
    ammessi = _rel("Armatura Del Vero Assassino")
    assert ammessi == {n for n in GUERRIERI_DATABASE if _doomtrooper(n)} and len(ammessi) == 126


# ---- Hellblaster, K87, K142 -------------------------------------------------------------------

def test_hellblaster_resta_come_era():
    """5a/D3: il legame «serve un Veicolo OL nel mazzo» e' rinviato al Lotto 7c; qui nessuna restrizione nuova."""
    from source.data_base_cards.Database_Equipaggiamento import DATABASE_EQUIPAGGIAMENTO as D
    assert D["Hellblaster"]["restrizioni_guerriero"] == []
    assert D["Hellblaster"]["fazioni_permesse"] == ["Oscura Legione"]


@pytest.mark.parametrize("nome, tipo", [
    ("AC-40 Justifier", "Arma da Fuoco e da Corpo a Corpo"), ("Granata Batteriologica", "Arma da Fuoco e da Corpo a Corpo"),
    ("Pistola Punisher", "Arma da Fuoco e da Corpo a Corpo"), ("Sherman.74 Modello 13 Bolter", "Arma da Fuoco e da Corpo a Corpo"),
    ("Paramenti Sacri", "Equipaggiamento"), ("Tenuta da Battaglia", "Equipaggiamento"), ("Lancia Granate", "Equipaggiamento"),
    ("Jet Pack", "Veicolo"), ("Mandible_SA-SG 7200", "Arma da Fuoco")])
def test_k87_il_tipo_corrisponde_alla_carta_stampata(nome, tipo):
    from source.data_base_cards.Database_Equipaggiamento import DATABASE_EQUIPAGGIAMENTO as D
    assert D[nome]["tipo"] == tipo


def test_le_reliquie_non_hanno_effetti_fra_le_keywords_richieste():
    from source.data_base_cards.Database_Reliquia import DATABASE_RELIQUIE as R
    assert not {k for k, c in R.items() if c["restrizioni"]["keywords_richieste"]}
