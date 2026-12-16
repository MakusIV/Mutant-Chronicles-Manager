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


# ---- spostamenti e doppioni (K88, K92) ---------------------------------------------------------

def test_il_vaso_di_pandora_e_un_equipaggiamento_dell_oscura_legione():
    from source.data_base_cards.Database_Equipaggiamento import DATABASE_EQUIPAGGIAMENTO
    from source.data_base_cards.Database_Fortificazione import DATABASE_FORTIFICAZIONI
    assert "Il Vaso Di Pandora" in DATABASE_EQUIPAGGIAMENTO
    assert "Il Vaso Di Pandora" not in DATABASE_FORTIFICAZIONI
    assert _eq("Il Vaso Di Pandora") == {n for n, d in GUERRIERI_DATABASE.items() if d["fazione"] == "Oscura Legione"}


def test_il_vaso_di_pandora_ha_l_immagine_nella_cartella_degli_equipaggiamenti():
    """La carta e' stata spostata di tipo: il file dell'immagine la segue (stessa cartella che la legge)."""
    from pathlib import Path
    radice = Path(__file__).resolve().parents[1] / "image"
    assert (radice / "Equipaggiamento" / "Il_Vaso_Di_Pandora.jpg").exists()
    assert not (radice / "Fortificazioni" / "Il_Vaso_Di_Pandora.jpg").exists()


def test_la_pistola_coaugulante_e_una_sola():
    from source.data_base_cards.Database_Equipaggiamento import DATABASE_EQUIPAGGIAMENTO as D
    assert "Pistola Coagulante" not in D and "Pistola Coaugulante" in D
    assert D["Pistola Coaugulante"]["quantita"] == 6 and D["Pistola Coaugulante"]["valore_strategico"] == 4


def test_il_vaso_di_pandora_e_la_carta_stampata_nel_mortificator():
    """La voce e' scritta a mano (nessun file di voci la protegge): set, tipo, rarita', fazione, quantita' e testo."""
    from source.data_base_cards.Database_Equipaggiamento import DATABASE_EQUIPAGGIAMENTO, crea_equipaggiamento_da_database
    d = DATABASE_EQUIPAGGIAMENTO["Il Vaso Di Pandora"]
    assert d["nome"] == "Il Vaso Di Pandora"
    assert d["set_espansione"] == "Mortificator" and d["rarity"] == "Common"
    assert d["tipo"] == "Equipaggiamento" and d["categoria_arma"] == "Accessorio"
    assert d["fazioni_permesse"] == ["Oscura Legione"] and d["restrizioni_guerriero"] == []
    assert d["quantita"] == 0   # i set Mortificator e Golgotha hanno tutti quantita' 0: tema a parte, nel piano
    assert d["testo_carta"].startswith("ASSEGNABILE A UN GUERRIERO DELL'OSCURA LEGIONE.")
    assert "Oscura Simmetria" in d["testo_carta"] and "+1 in C e S" in d["testo_carta"]
    carta = crea_equipaggiamento_da_database("Il Vaso Di Pandora")      # from_dict: nessun errore, la carta si carica
    assert carta is not None and carta.nome == "Il Vaso Di Pandora"
    assert getattr(carta.set_espansione, "value", carta.set_espansione) == "Mortificator"
    assert [getattr(f, "value", f) for f in carta.fazioni_permesse] == ["Oscura Legione"]
