"""
Lotto 4c: regola d'attacco dei Mortificator (5.1.13) e V stimato del Mercenario (K60).

Regola (REGOLAMENTO_UNIFICATO.md, «Chi può attaccare chi»): un Mortificator attacca chiunque
e non puo' essere attaccato da un Doomtrooper; la Fratellanza attacca solo l'Oscura Legione.
Il Mortificator si riconosce dalla keyword «Mortificator»: il tipo `TipoGuerriero.MORTIFICATOR`
non e' assegnato a nessuna carta, e «Assassino» spetta anche ai Ninja/Shadow Walker.
"""

import pytest

from source.cards.Guerriero import Fazione, Guerriero, TipoGuerriero
from source.data_base_cards.Database_Guerriero import crea_guerriero_da_nome
from source.logic.Creatore_Mazzo import CreatoreMazzo, VALORE_STIMATO_SENZA_V

# Carte reali, con la loro espansione: un Doomtrooper per corporazione, un guerriero
# dell'Oscura Legione e uno della Fratellanza non Mortificator. Nicholai, Mortificator e
# Crenshaw Il Mortificator sono del set Base, Crenshaw Il Redentore del set Mortificator.
MITCH_HUNTER = "Mitch Hunter"                     # Capitol, Base
GOLDEN_LION = "Golden Lion"                       # Imperiale
CACCIATORE_OSCURO = "Cacciatore Oscuro"           # Oscura Legione, Inquisition
LAURA = "Laura Vestale Benedetta"                 # Fratellanza, Base (non Mortificator)
MORTIFICATOR = ["Nicholai", "Mortificator", "Crenshaw Il Mortificator", "Crenshaw Il Redentore"]


def _puo(attaccante, bersaglio):
    return crea_guerriero_da_nome(attaccante).puo_attaccare(crea_guerriero_da_nome(bersaglio))["puo_attaccare"]


@pytest.mark.parametrize("nome", MORTIFICATOR)
def test_i_mortificator_hanno_la_keyword_e_non_il_tipo(nome):
    carta = crea_guerriero_da_nome(nome)
    assert carta.ha_keyword("Mortificator")
    assert carta.tipo != TipoGuerriero.MORTIFICATOR


@pytest.mark.parametrize("attaccante", MORTIFICATOR)
@pytest.mark.parametrize("bersaglio", [MITCH_HUNTER, GOLDEN_LION, CACCIATORE_OSCURO])
def test_un_mortificator_attacca_un_doomtrooper_e_l_oscura_legione(attaccante, bersaglio):
    assert _puo(attaccante, bersaglio)


@pytest.mark.parametrize("attaccante, bersaglio", [
    (a, b) for a in ["Nicholai", "Mortificator", "Crenshaw Il Mortificator"]
    for b in [LAURA, "Mortificator", "Nicholai"] if a != b
])
def test_un_mortificator_attacca_anche_la_fratellanza(attaccante, bersaglio):
    assert _puo(attaccante, bersaglio)


@pytest.mark.parametrize("attaccante", [MITCH_HUNTER, GOLDEN_LION])
@pytest.mark.parametrize("bersaglio", MORTIFICATOR)
def test_un_doomtrooper_non_attacca_un_mortificator(attaccante, bersaglio):
    assert not _puo(attaccante, bersaglio)


def test_il_motivo_del_rifiuto_e_detto():
    mitch = crea_guerriero_da_nome(MITCH_HUNTER)
    assert "Mortificator" in mitch.puo_attaccare(crea_guerriero_da_nome("Mortificator"))["motivo"]


@pytest.mark.parametrize("bersaglio", MORTIFICATOR)
def test_l_oscura_legione_attacca_i_mortificator(bersaglio):
    assert _puo(CACCIATORE_OSCURO, bersaglio)


def test_la_fratellanza_che_non_e_mortificator_attacca_solo_l_oscura_legione():
    assert _puo(LAURA, CACCIATORE_OSCURO)
    assert not _puo(LAURA, MITCH_HUNTER)
    assert not _puo(LAURA, "Mortificator")      # nemmeno un Mortificator, della sua stessa fazione
    assert not _puo(LAURA, "Nicholai")


def test_le_regole_dei_doomtrooper_restano():
    assert not _puo(MITCH_HUNTER, "Fanteria")   # Fanteria e' Capitol, Base: stessa corporazione
    assert not _puo(MITCH_HUNTER, LAURA)        # la Fratellanza non si attacca
    assert _puo(MITCH_HUNTER, GOLDEN_LION)
    assert _puo(MITCH_HUNTER, CACCIATORE_OSCURO)


# L'immagine di Crenshaw Il Redentore (set Mortificator) dice: «Il Redentore non Attaccherà mai
# un guerriero della Fratellanza.» Crenshaw Il Mortificator (set Base) invece «Può attaccare
# ogni guerriero in gioco»: sono due carte distinte.
@pytest.mark.parametrize("bersaglio", [LAURA, "Nicholai", "Mortificator", "Crenshaw Il Mortificator"])
def test_crenshaw_il_redentore_non_attacca_la_fratellanza(bersaglio):
    assert not _puo("Crenshaw Il Redentore", bersaglio)


@pytest.mark.parametrize("bersaglio", [MITCH_HUNTER, GOLDEN_LION, CACCIATORE_OSCURO])
def test_crenshaw_il_redentore_attacca_tutti_gli_altri(bersaglio):
    assert _puo("Crenshaw Il Redentore", bersaglio)


@pytest.mark.parametrize("bersaglio", [LAURA, "Nicholai", "Mortificator"])
def test_crenshaw_il_mortificator_attacca_anche_la_fratellanza(bersaglio):
    assert _puo("Crenshaw Il Mortificator", bersaglio)


def test_le_due_crenshaw_sono_carte_distinte():
    redentore = crea_guerriero_da_nome("Crenshaw Il Redentore")
    mortificator = crea_guerriero_da_nome("Crenshaw Il Mortificator")
    assert redentore.set_espansione == "Mortificator"
    assert mortificator.set_espansione == "Base"


def test_assassino_non_basta_per_attaccare_chiunque():
    """Il Ninja/Shadow Walker Mishima e' un Assassino ma non un Mortificator: questa regola non lo riguarda."""
    from source.cards.Guerriero import Fazione as F
    ninja = Guerriero("Cavia", F.MISHIMA, combattimento=1, sparare=1, armatura=1, valore=1)
    ninja.keywords = ["Assassino"]
    assert not ninja.puo_attaccare(crea_guerriero_da_nome(LAURA))["puo_attaccare"]


# --------------------------------------------------------------------------
# K60: V stimato
# --------------------------------------------------------------------------


def test_il_mercenario_ha_v_zero_sul_database():
    mercenario = crea_guerriero_da_nome("Mercenario")     # fazione Mercenario, set Mortificator
    assert mercenario.set_espansione == "Mortificator"
    assert mercenario.stats.valore == 0


def test_la_stima_di_v_e_quindici():
    assert VALORE_STIMATO_SENZA_V == 15


def test_la_potenza_del_mercenario_usa_la_stima():
    creatore = CreatoreMazzo(None)
    mercenario = crea_guerriero_da_nome("Mercenario")     # C = S = A = 15
    potenza = creatore.calcola_potenza_guerriero(mercenario)
    assert potenza == pytest.approx((15 + 15 + 15) * 1.5 / 15)    # 4,5
    # con V = 1 sarebbe stata 67,5: quindici volte la mediana
    assert potenza < 10


def test_un_guerriero_con_v_dichiarato_non_usa_la_stima():
    creatore = CreatoreMazzo(None)
    carta = Guerriero("Cavia", Fazione.CAPITOL, combattimento=6, sparare=6, armatura=6, valore=3)
    assert creatore.calcola_potenza_guerriero(carta) == pytest.approx(6 * 3 * 1.5 / 3)
