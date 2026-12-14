"""
Lotto 4g-3, rilievi minori 2-5 della revisione del Lotto 4.

2: le regole d'attacco sul Mortificator provate con un Mortificator di un'altra fazione;
3: il Ninja (Assassino) non e' un Mortificator, e attacca qualsiasi guerriero (xfail strict, voce R-ASSASSINO);
4: il x1,5 delle carte dedicate a Nefarita / Personalita' provato sul punteggio;
5: la categoria «armatura» con A negativo (Giubbotto Antiproiettile).
"""

import copy
import sys

import pytest

from source.cards.Guerriero import Fazione, Guerriero, Set_Espansione
from source.cards.Equipaggiamento import Equipaggiamento
from source.data_base_cards.Database_Equipaggiamento import crea_equipaggiamento_da_database
from source.data_base_cards.Database_Guerriero import crea_guerriero_da_nome
from source.data_base_cards.Database_Oscura_Simmetria import crea_carta_da_database as crea_oscura_simmetria
from source.data_base_cards.Database_Speciale import crea_carta_da_database as crea_speciale
from source.logic.Creatore_Collezione import CollezioneGiocatore
from source.logic.Creatore_Mazzo import CreatoreMazzo

MITCH_HUNTER = "Mitch Hunter"           # Capitol, Base
LAURA = "Laura Vestale Benedetta"       # Fratellanza, Base (non Mortificator)


def _sintetico(nome, fazione, keywords):
    g = Guerriero(nome, fazione, combattimento=1, sparare=1, armatura=1, valore=1)
    g.keywords = list(keywords)
    return g


# --------------------------------------------------------------------------
# Rilievo 2: Mortificator di un'altra fazione (oggi sono tutti della Fratellanza)
# --------------------------------------------------------------------------


@pytest.mark.parametrize("fazione", [Fazione.OSCURA_LEGIONE, Fazione.MERCENARIO])
def test_un_doomtrooper_non_attacca_un_mortificator_di_un_altra_fazione(fazione):
    """REGOLAMENTO_UNIFICATO.md, riga 263: i Mortificator «non possono essere attaccati dai Doomtrooper»."""
    mortificator = _sintetico("Cavia Mortificator", fazione, ["Mortificator"])
    risposta = crea_guerriero_da_nome(MITCH_HUNTER).puo_attaccare(mortificator)
    assert not risposta["puo_attaccare"]
    assert "Mortificator" in risposta["motivo"]
    # lo stesso guerriero senza la keyword si attacca: e' la keyword a fare la differenza, non la fazione
    assert crea_guerriero_da_nome(MITCH_HUNTER).puo_attaccare(_sintetico("Cavia", fazione, []))["puo_attaccare"]


@pytest.mark.parametrize("fazione", [Fazione.OSCURA_LEGIONE, Fazione.MERCENARIO, Fazione.MISHIMA])
def test_un_mortificator_di_un_altra_fazione_attacca_chiunque(fazione):
    mortificator = _sintetico("Cavia Mortificator", fazione, ["Mortificator"])
    for bersaglio in (MITCH_HUNTER, LAURA, "Cacciatore Oscuro", "Ussaro"):
        assert mortificator.puo_attaccare(crea_guerriero_da_nome(bersaglio))["puo_attaccare"], (fazione, bersaglio)


# --------------------------------------------------------------------------
# Rilievo 3: Ninja e Shadow Walker (Assassini) non sono Mortificator
# --------------------------------------------------------------------------


@pytest.mark.parametrize("nome", ["Ninja", "Toshiro"])
def test_ninja_e_shadow_walker_non_sono_mortificator(nome):
    carta = crea_guerriero_da_nome(nome)                 # Ninja: Mishima, Inquisition; Toshiro: Mishima, Golgotha
    assert carta.ha_keyword("Assassino")
    assert not carta.ha_keyword("Mortificator")
    assert "non attacca mai" not in carta.puo_attaccare(crea_guerriero_da_nome(LAURA))["motivo"]


@pytest.mark.xfail(strict=True, reason=(
    "Ninja.jpg: «Può Attaccare qualsiasi guerriero»; REGOLAMENTO_UNIFICATO.md 261 e 464: gli Assassini attaccano "
    "chiunque. La regola dei Ninja/Shadow Walker non e' ancora in puo_attaccare (voce aperta del Lotto 4g)."))
@pytest.mark.parametrize("attaccante", ["Ninja", "Toshiro"])
@pytest.mark.parametrize("bersaglio", [LAURA, "Samurai"])      # Fratellanza; stessa corporazione (Mishima)
def test_un_assassino_mishima_attacca_qualsiasi_guerriero(attaccante, bersaglio):
    assert crea_guerriero_da_nome(attaccante).puo_attaccare(crea_guerriero_da_nome(bersaglio))["puo_attaccare"]


# --------------------------------------------------------------------------
# Rilievo 4: il x1,5 delle carte dedicate («Solo Nefarita» / «Solo Personalita»)
# --------------------------------------------------------------------------

ESPANSIONI = [s.value for s in Set_Espansione]


def _punteggi(carte, squadra, tipo, **orientamento):
    """{nome carta: punteggio} dalla lista locale `carte_con_punteggio` di `seleziona_carte_supporto`."""
    collezione = CollezioneGiocatore(1)
    for carta in carte:
        collezione.aggiungi_carta(carta, 3)
    catturato = {}

    def profilo(frame, evento, _arg):
        if evento == "return" and frame.f_code.co_name == "seleziona_carte_supporto":
            catturato.update({c.nome: p for c, p in frame.f_locals.get("carte_con_punteggio", [])})

    sys.setprofile(profilo)
    try:
        CreatoreMazzo(collezione).seleziona_carte_supporto(
            squadra=squadra, schieramento=[], espansioni_richieste=ESPANSIONI,
            tipo_carta=tipo, numero_carte=20, **orientamento)
    finally:
        sys.setprofile(None)
    return catturato


def _senza_restrizione(carta, restrizione, nome):
    copia = copy.deepcopy(carta)
    copia.nome = nome
    copia.restrizioni = [r for r in copia.restrizioni if r != restrizione]
    return copia


@pytest.mark.parametrize("nome", ["Portale Della Cura Oscura", "Legame Necrovisuale", "Portale Dei Non Morti"])
def test_una_carta_solo_nefarita_pesa_una_volta_e_mezza_con_un_nefarita_in_squadra(nome):
    """
    Carte reali dell'Oscura Simmetria con «Solo Nefarita» (set Base). Stessa squadra di soli Nefarita, quindi stesso
    fattore di compatibilita' (tutti i guerrieri la possono usare): la copia senza la restrizione pesa un terzo in meno.
    """
    carta = crea_oscura_simmetria(nome)
    altra = _senza_restrizione(carta, "Solo Nefarita", nome + " (senza)")
    squadra = [crea_guerriero_da_nome("Il Nefarita Di Algeroth"), crea_guerriero_da_nome("Alakhai Il Furbo")]
    punteggi = _punteggi([carta, altra], squadra, "oscura_simmetria", doomtrooper=False, fratellanza=False,
                         oscura_legione=True, orientamento_apostolo=["Algeroth"])
    assert punteggi[nome] / punteggi[nome + " (senza)"] == pytest.approx(1.5)


def test_una_carta_solo_personalita_pesa_una_volta_e_mezza_con_una_personalita_in_squadra():
    """
    Nessuna carta reale lo mostra: l'unica «Solo Personalita» (Cecchino, Speciale, Inquisition) e' Generica e non entra
    in nessun ramo che usi il fattore. Si prova con una copia di Cecchino dedicata alla Capitol.
    """
    cecchino = crea_speciale("Cecchino")
    dedicata = copy.deepcopy(cecchino)
    dedicata.nome, dedicata.fazioni_permesse = "Cecchino Capitol", [Fazione.CAPITOL]
    altra = _senza_restrizione(dedicata, "Solo Personalita", "Cecchino Capitol (senza)")
    punteggi = _punteggi([dedicata, altra], [crea_guerriero_da_nome(MITCH_HUNTER)], "speciale",
                         doomtrooper=True, fratellanza=False, oscura_legione=False)
    assert punteggi["Cecchino Capitol"] / punteggi["Cecchino Capitol (senza)"] == pytest.approx(1.5)


# --------------------------------------------------------------------------
# Rilievo 5: «armatura» anche con A negativo
# --------------------------------------------------------------------------


def test_il_giubbotto_antiproiettile_e_un_armatura():
    """Immagine: «L'Armatura del guerriero è -4», tipo Armatura (set Mortificator): C = S = 0, A = -4."""
    carta = crea_equipaggiamento_da_database("Giubbotto Antiproiettile")
    assert carta is not None
    assert (carta.modificatori_combattimento, carta.modificatori_sparare, carta.modificatori_armatura) == (0, 0, -4)
    assert carta.modifica_principale_effettuata() == "armatura"


def test_la_categoria_armatura_vale_anche_per_un_modificatore_negativo():
    carta = Equipaggiamento("Cavia")
    carta.modificatori_combattimento, carta.modificatori_sparare, carta.modificatori_armatura = 0, 0, -4
    assert carta.modifica_principale_effettuata() == "armatura"
