"""
Lotto 4b: il peso dell'orientamento Doomtrooper sulle carte di supporto (5.1.18).

`seleziona_carte_supporto` confrontava le fazioni della carta (enum `Fazione`) con le
stringhe dell'orientamento: mai vero, quindi scegliere una fazione non pesava nulla (le
carte della fazione prendevano solo il bonus di specializzazione x4, uguale a quello delle
fazioni non scelte). Ora la fazione scelta pesa x10 (`BONUS_ORIENTAMENTO`).

I punteggi si leggono dalla lista locale `carte_con_punteggio` della funzione, catturata
al ritorno con un profilo di esecuzione: e' l'unico modo di misurare il peso esatto, e non
un suo effetto sulla classifica.
"""

import importlib
import sys

import pytest

from source.cards.Guerriero import Set_Espansione
from source.data_base_cards.Database_Guerriero import crea_guerriero_da_nome
from source.logic.Creatore_Collezione import CollezioneGiocatore
from source.logic.Creatore_Mazzo import CreatoreMazzo

ESPANSIONI = [s.value for s in Set_Espansione]

# Carte reali che nel database ammettono la sola fazione indicata (nome, tipo di carta)
CAPITOL = [
    ("AH_UH-19 Mitraglia Guardiano", "Base"),   # Equipaggiamento (il Cannone Nimrod e' diventato Generica nel 5a)
    ("DPAT-9 Deuce", "Inquisition"),            # Equipaggiamento
    ("Spada Dell'Onore Capitol", "Base"),       # Equipaggiamento
]
BAUHAUS = [
    ("Spada Violator", "Base"),                 # Equipaggiamento
    ("T-32 Wolfclaw", "Base"),                  # Equipaggiamento
    ("AG-17 Panzer_Knacker", "Inquisition"),    # Equipaggiamento
]
# Squadra con guerrieri di entrambe le fazioni: ogni carta di supporto e' utilizzabile
SQUADRA = ["Mitch Hunter", "Fanteria", "Free Marine", "Sea Lion",
           "Martian Banshee", "Mercenario Ex-Capitol",
           "Ussaro", "Incursore Bauhaus", "Ranger Venusiano"]   # i tre Bauhaus: set Base


@pytest.fixture(scope="module")
def creatore_e_squadra():
    equipaggiamento = importlib.import_module("source.data_base_cards.Database_Equipaggiamento")
    collezione = CollezioneGiocatore(1)
    for nome, _ in CAPITOL + BAUHAUS:
        carta = equipaggiamento.crea_equipaggiamento_da_database(nome)
        assert carta is not None, nome
        collezione.aggiungi_carta(carta, 5)
    squadra = [crea_guerriero_da_nome(n) for n in SQUADRA]
    assert all(squadra), SQUADRA
    return CreatoreMazzo(collezione), squadra


def _punteggi(creatore_e_squadra, **orientamento):
    """{nome carta: punteggio} calcolati da `seleziona_carte_supporto`."""
    creatore, squadra = creatore_e_squadra
    catturato = {}

    def profilo(frame, evento, _arg):
        if evento == "return" and frame.f_code.co_name == "seleziona_carte_supporto":
            catturato.update({c.nome: p for c, p in frame.f_locals["carte_con_punteggio"]})

    sys.setprofile(profilo)
    try:
        creatore.seleziona_carte_supporto(
            squadra=squadra, schieramento=[], espansioni_richieste=ESPANSIONI,
            tipo_carta="equipaggiamento", doomtrooper=True, fratellanza=False,
            oscura_legione=False, numero_carte=20, **orientamento)
    finally:
        sys.setprofile(None)
    return catturato


def test_le_carte_in_prova_sono_tutte_valutate(creatore_e_squadra):
    punteggi = _punteggi(creatore_e_squadra)
    mancanti = [n for n, _ in CAPITOL + BAUHAUS if n not in punteggi]
    assert not mancanti, f"carte non valutate: {mancanti}"


@pytest.mark.parametrize("nome, espansione", CAPITOL, ids=[n for n, _ in CAPITOL])
def test_la_fazione_scelta_pesa_dieci_invece_di_quattro(creatore_e_squadra, nome, espansione):
    senza = _punteggi(creatore_e_squadra)[nome]
    con = _punteggi(creatore_e_squadra, orientamento_doomtrooper=["Capitol"])[nome]
    # x10 (BONUS_ORIENTAMENTO) al posto di x4 (BONUS_SPECIALIZZAZIONE): rapporto 2,5
    assert con / senza == pytest.approx(10 / 4), f"{nome} ({espansione})"


@pytest.mark.parametrize("nome, espansione", BAUHAUS, ids=[n for n, _ in BAUHAUS])
def test_una_fazione_non_scelta_non_cambia(creatore_e_squadra, nome, espansione):
    senza = _punteggi(creatore_e_squadra)[nome]
    con = _punteggi(creatore_e_squadra, orientamento_doomtrooper=["Capitol"])[nome]
    assert con == pytest.approx(senza), f"{nome} ({espansione})"


@pytest.mark.parametrize("nome, espansione", CAPITOL, ids=[n for n, _ in CAPITOL])
def test_con_piu_fazioni_scelte_pesano_tutte(creatore_e_squadra, nome, espansione):
    senza = _punteggi(creatore_e_squadra)[nome]
    con = _punteggi(creatore_e_squadra, orientamento_doomtrooper=["Mishima", "Capitol"])[nome]
    assert con / senza == pytest.approx(10 / 4), f"{nome} ({espansione})"


@pytest.mark.parametrize("vuoto", [None, []], ids=["None", "lista-vuota"])
def test_senza_orientamento_nessuna_fazione_pesa_di_piu(creatore_e_squadra, vuoto):
    riferimento = _punteggi(creatore_e_squadra)
    punteggi = _punteggi(creatore_e_squadra, orientamento_doomtrooper=vuoto)
    assert punteggi == pytest.approx(riferimento)
    # senza orientamento la fazione prende solo il bonus di specializzazione, uguale per tutte
    capitol = punteggi["Spada Dell'Onore Capitol"]
    bauhaus = punteggi["Spada Violator"]
    assert capitol > 0 and bauhaus > 0


def test_un_orientamento_con_l_enum_vale_come_con_la_stringa(creatore_e_squadra):
    """Chi passa gli enum `Fazione` invece dei loro `.value` ottiene lo stesso peso."""
    from source.cards.Guerriero import Fazione
    con_stringa = _punteggi(creatore_e_squadra, orientamento_doomtrooper=["Capitol"])
    con_enum = _punteggi(creatore_e_squadra, orientamento_doomtrooper=[Fazione.CAPITOL])
    assert con_enum == pytest.approx(con_stringa)
