"""
Lotto 5a-5 (D9 rivista, opzione B): una carta con `fazioni_permesse` vuota e la restrizione «Solo Doomtrooper»
vale, nella selezione di mazzi e collezioni, come una carta con le sette fazioni Doomtrooper.

Senza, le carte K84 e l'Armatura Del Vero Assassino perdevano il x4 (x10 con l'orientamento) e uscivano
dai mazzi Doomtrooper (Ticker 20 -> 0 mazzi, Nimrod MK I 16 -> 0). Il peso lo calcola `seleziona_carte_supporto`
(mazzo) e `seleziona_carte_casuali_per_tipo` (collezione): qui si misurano i punteggi veri, non il codice.
"""
import copy
import importlib
import random
import sys
from types import SimpleNamespace

import pytest

from source.cards.Guerriero import DOOMTROOPER, Fazione, Set_Espansione
from source.cards.regole_associazione import (
    fazioni_per_la_selezione, restrizioni_della_carta, riservata_ai_doomtrooper)
from source.data_base_cards.Database_Guerriero import crea_guerriero_da_nome
from source.logic import Creatore_Collezione as CC
from source.logic.Creatore_Collezione import CollezioneGiocatore
from source.logic.Creatore_Mazzo import CreatoreMazzo

ESPANSIONI = [s.value for s in Set_Espansione]
SQUADRA = ["Mitch Hunter", "Fanteria", "Free Marine", "Sea Lion", "Martian Banshee", "Mercenario Ex-Capitol",
           "Ussaro", "Incursore Bauhaus", "Ranger Venusiano"]
SETTE = [Fazione(f) for f in DOOMTROOPER]


# ---- la funzione condivisa --------------------------------------------------------------------------------

def test_le_restrizioni_si_leggono_dove_ogni_tipo_le_tiene():
    eq = importlib.import_module("source.data_base_cards.Database_Equipaggiamento")
    rel = importlib.import_module("source.data_base_cards.Database_Reliquia")
    assert restrizioni_della_carta(eq.crea_equipaggiamento_da_database("Ticker")) == ["Solo Doomtrooper"]        # restrizioni_guerriero
    assert restrizioni_della_carta(rel.crea_reliquia_da_database("Armatura Del Vero Assassino")) == ["Solo Doomtrooper"]  # corporazioni_specifiche
    assert restrizioni_della_carta(SimpleNamespace(restrizioni=["Solo Doomtrooper", "Altro"])) == ["Solo Doomtrooper", "Altro"]  # Speciale
    assert restrizioni_della_carta({"restrizioni_guerriero": ["Solo Doomtrooper"]}) == ["Solo Doomtrooper"]         # database
    assert restrizioni_della_carta({"restrizioni": {"corporazioni_specifiche": ["Solo Doomtrooper"]}}) == ["Solo Doomtrooper"]
    assert restrizioni_della_carta(SimpleNamespace()) == []


@pytest.mark.parametrize("carta, atteso", [
    (SimpleNamespace(restrizioni_guerriero=["Solo Doomtrooper"]), True),
    (SimpleNamespace(restrizioni=["Solo Doomtrooper", "Non utilizzabile da Personalita"]), True),
    (SimpleNamespace(restrizioni=SimpleNamespace(corporazioni_specifiche=["Solo Doomtrooper"])), True),
    (SimpleNamespace(restrizioni_guerriero=["Solo Doomtrooper o Eretici"]), False),   # non e' solo dei Doomtrooper
    (SimpleNamespace(restrizioni_guerriero=["Solo Eretici"]), False),
    (SimpleNamespace(restrizioni_guerriero=[]), False),
])
def test_riservata_ai_doomtrooper(carta, atteso):
    assert riservata_ai_doomtrooper(carta) is atteso


def test_fazioni_vuote_con_solo_doomtrooper_diventano_le_sette():
    carta = SimpleNamespace(restrizioni_guerriero=["Solo Doomtrooper"])
    assert fazioni_per_la_selezione([], carta, come_enum=True) == SETTE
    assert fazioni_per_la_selezione([], carta) == DOOMTROOPER


@pytest.mark.parametrize("fazioni", [[Fazione.GENERICA], [Fazione.OSCURA_LEGIONE], [Fazione.CAPITOL]])
def test_una_carta_che_ha_gia_fazioni_resta_com_e(fazioni):
    """Lancia Castigator (Generica + «Solo Doomtrooper») e Corrotto Dal Male (OL + «Solo Doomtrooper»): non si toccano."""
    carta = SimpleNamespace(restrizioni_guerriero=["Solo Doomtrooper"])
    assert fazioni_per_la_selezione(fazioni, carta, come_enum=True) is fazioni


def test_una_carta_senza_restrizione_con_fazioni_vuote_non_diventa_dedicata():
    carta = SimpleNamespace(restrizioni_guerriero=[])
    assert fazioni_per_la_selezione([], carta, come_enum=True) == []
    assert fazioni_per_la_selezione([], SimpleNamespace(restrizioni_guerriero=["Solo Doomtrooper o Eretici"])) == []


# ---- il mazzo: i punteggi veri -----------------------------------------------------------------------------

def _carta(modulo, factory, nome, **campi):
    carta = getattr(importlib.import_module(f"source.data_base_cards.{modulo}"), factory)(nome)
    assert carta is not None, nome
    for k, v in campi.items():
        setattr(carta, k, v)
    return carta


def _punteggi(carte, tipo_carta, **orientamento):
    """{nome: punteggio} di `seleziona_carte_supporto` per le carte date (una collezione nuova ogni volta)."""
    collezione = CollezioneGiocatore(1)
    for carta in carte:
        collezione.aggiungi_carta(carta, 5)
    squadra = [crea_guerriero_da_nome(n) for n in SQUADRA]
    assert all(squadra)
    catturato = {}

    def profilo(frame, evento, _arg):
        if evento == "return" and frame.f_code.co_name == "seleziona_carte_supporto":
            catturato.update({c.nome: p for c, p in frame.f_locals["carte_con_punteggio"]})

    sys.setprofile(profilo)
    try:
        CreatoreMazzo(collezione).seleziona_carte_supporto(
            squadra=squadra, schieramento=[], espansioni_richieste=ESPANSIONI, tipo_carta=tipo_carta,
            doomtrooper=True, fratellanza=False, oscura_legione=False, numero_carte=20, **orientamento)
    finally:
        sys.setprofile(None)
    return catturato


def _con_le_sette(carta, campo_fazioni):
    """La stessa carta come si scriveva prima del 5a: le sette fazioni in `fazioni_permesse`, senza «Solo Doomtrooper»."""
    copia = copy.deepcopy(carta)
    if campo_fazioni == "equipaggiamento":
        copia.fazioni_permesse = list(SETTE)
        copia.restrizioni_guerriero = []
    else:
        copia.restrizioni.fazioni_permesse = list(SETTE)
        copia.restrizioni.corporazioni_specifiche = []
    return copia


CASI = [
    ("Ticker", "Database_Equipaggiamento", "crea_equipaggiamento_da_database", "equipaggiamento", "equipaggiamento"),
    ("Nimrod MK I", "Database_Equipaggiamento", "crea_equipaggiamento_da_database", "equipaggiamento", "equipaggiamento"),
    ("Armatura Del Vero Assassino", "Database_Reliquia", "crea_reliquia_da_database", "reliquia", "reliquia"),
]


@pytest.mark.parametrize("nome, modulo, factory, tipo_carta, campo", CASI, ids=[c[0] for c in CASI])
@pytest.mark.parametrize("orientamento", [{}, {"orientamento_doomtrooper": ["Capitol"]}], ids=["senza", "con-Capitol"])
def test_solo_doomtrooper_con_fazioni_vuote_pesa_come_le_sette_fazioni(nome, modulo, factory, tipo_carta, campo, orientamento):
    carta = _carta(modulo, factory, nome)
    fazioni = getattr(carta, "fazioni_permesse", None) or getattr(getattr(carta, "restrizioni", None), "fazioni_permesse", None)
    assert not fazioni, f"{nome}: il dato non e' piu' nella forma «fazioni vuote + Solo Doomtrooper»"
    com_e = _punteggi([carta], tipo_carta, **orientamento)[nome]
    prima_del_5a = _punteggi([_con_le_sette(carta, campo)], tipo_carta, **orientamento)[nome]
    assert com_e > 0 and com_e == pytest.approx(prima_del_5a)


@pytest.mark.parametrize("nome, modulo, factory, tipo_carta, campo", CASI, ids=[c[0] for c in CASI])
def test_la_fazione_scelta_pesa_dieci_invece_di_quattro_anche_per_solo_doomtrooper(nome, modulo, factory, tipo_carta, campo):
    carta = _carta(modulo, factory, nome)
    senza = _punteggi([carta], tipo_carta)[nome]
    con = _punteggi([carta], tipo_carta, orientamento_doomtrooper=["Capitol"])[nome]
    assert con / senza == pytest.approx(10 / 4)


def test_una_carta_generica_senza_restrizione_non_e_dedicata():
    """Caso negativo: il Cannone Nimrod (Generica, nessuna restrizione) non prende il bonus ne' con ne' senza orientamento."""
    nome = "Il Cannone Automatico Nimrod"
    carta = _carta("Database_Equipaggiamento", "crea_equipaggiamento_da_database", nome)
    ticker = _carta("Database_Equipaggiamento", "crea_equipaggiamento_da_database", "Ticker")
    punteggi = _punteggi([carta, ticker], "equipaggiamento")
    con = _punteggi([carta, ticker], "equipaggiamento", orientamento_doomtrooper=["Capitol"])
    assert con[nome] == pytest.approx(punteggi[nome])                 # l'orientamento non la sposta
    assert con["Ticker"] / punteggi["Ticker"] == pytest.approx(10 / 4)  # mentre sposta il Ticker


def test_senza_la_restrizione_le_fazioni_vuote_non_pesano():
    """Caso negativo: stessa carta del Ticker senza «Solo Doomtrooper»: nessun bonus (e' il comportamento voluto per le carte aperte)."""
    ticker = _carta("Database_Equipaggiamento", "crea_equipaggiamento_da_database", "Ticker", restrizioni_guerriero=[])
    sette = _con_le_sette(_carta("Database_Equipaggiamento", "crea_equipaggiamento_da_database", "Ticker"), "equipaggiamento")
    assert _punteggi([ticker], "equipaggiamento")["Ticker"] < _punteggi([sette], "equipaggiamento")["Ticker"]


# ---- la collezione: carte «orientate» ----------------------------------------------------------------------

DB_COLLEZIONE = {
    "Solo DT": {"set_espansione": "Base", "quantita": 50, "fondamentale": False, "fazioni_permesse": [],
                "restrizioni_guerriero": ["Solo Doomtrooper"]},
    "Reliquia Solo DT": {"set_espansione": "Base", "quantita": 50, "fondamentale": False,
                         "restrizioni": {"fazioni_permesse": [], "corporazioni_specifiche": ["Solo Doomtrooper"]}},
    "Sette": {"set_espansione": "Base", "quantita": 50, "fondamentale": False, "fazioni_permesse": list(DOOMTROOPER)},
    "Aperta": {"set_espansione": "Base", "quantita": 50, "fondamentale": False, "fazioni_permesse": [],
               "restrizioni_guerriero": []},
    "Oscura Legione": {"set_espansione": "Base", "quantita": 50, "fondamentale": False, "fazioni_permesse": ["Oscura Legione"]},
    "Generica": {"set_espansione": "Base", "quantita": 50, "fondamentale": False, "fazioni_permesse": ["Generica"],
                 "restrizioni_guerriero": ["Solo Doomtrooper"]},
}


def _scelte(orientamento):
    scelte = set()
    for seme in range(40):
        random.seed(seme)
        CC.resetta_tracciamento_quantita()
        risultato = CC.seleziona_carte_casuali_per_tipo(
            DB_COLLEZIONE, lambda n: SimpleNamespace(nome=n), [Set_Espansione.BASE], fazioni_orientamento=orientamento,
            min_carte=1, max_carte=1, numero_giocatori=3, numero_mazzo=0, probabilita_orientamento=1.0)
        scelte.update(c.nome for c in risultato)
    return scelte


def test_nella_collezione_orientata_solo_doomtrooper_con_fazioni_vuote_e_orientata():
    scelte = _scelte([Fazione.CAPITOL])
    assert {"Solo DT", "Reliquia Solo DT", "Sette"} <= scelte


def test_nella_collezione_orientata_le_carte_aperte_o_generiche_non_sono_orientate():
    """Caso negativo: con probabilita 1 solo le orientate escono; «Aperta» (nessuna restrizione) e «Generica» no."""
    scelte = _scelte([Fazione.CAPITOL])
    assert "Aperta" not in scelte and "Generica" not in scelte and "Oscura Legione" not in scelte


def test_una_fazione_non_doomtrooper_non_orienta_solo_doomtrooper():
    """Orientata Oscura Legione: escono solo le carte OL; le carte «Solo Doomtrooper» non sono orientate."""
    assert _scelte([Fazione.OSCURA_LEGIONE]) == {"Oscura Legione"}
