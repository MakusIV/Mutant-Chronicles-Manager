"""
Le quattro Speciali con modificatore 0 (decisione dell'utente del 15/12/2026, opzione B).

Prima `Speciale.modifica_principale_effettuata` mandava in "combattimento" ogni carta con
C = S = A = 0 (pareggio a 0): *Goffaggine*, *Bersaglio Errato*, *Impalato*, *Senza Tregua*.
Ora una carta senza bonus positivo è "azioni", e i valori non numerici del vocabolario
(`VALORI_SPECIALI_MODIFICATORI`: «x3», il nuovo «+X»…) contano come bonus forte, sia nella
categoria sia nella potenza (VALORE_EQUIVALENTE_SPECIALE).
"""

import pytest

from source.cards.Speciale import EffettoSpeciale, Speciale
from source.data_base_cards.Database_Equipaggiamento import crea_equipaggiamento_da_database
from source.data_base_cards.Database_Speciale import crea_carta_da_database
from source.logic.Creatore_Mazzo import (
    CreatoreMazzo, bersaglio_e_avversario, livello_bonus_modificatore, peso_modificatore,
)
from source.logic.vocabolario_potenza import (
    VALORE_EQUIVALENTE_SPECIALE, e_valore_speciale_modificatore,
)


def _speciale(*effetti):
    carta = Speciale("Prova")
    carta.effetti = [EffettoSpeciale(tipo_effetto=t, valore=v, statistica_target=s) for t, s, v in effetti]
    return carta


# --------------------------------------------------------------------------
# Categoria (DISTRIBUZIONE_SPECIALE)
# --------------------------------------------------------------------------


# Verificate sulle immagini (image/Speciali): Goffaggine e Bersaglio Errato! deviano il colpo su un
# alleato (nessun bonus); Impalato dà +X in A (X = V base dell'impalato); Senza Tregua triplica la C
# base del Mortificator. Le ultime quattro sono carte con bonus numerico, per controllo.
@pytest.mark.parametrize("nome, atteso", [
    ("Goffaggine", "azioni"),
    ("Bersaglio Errato", "azioni"),
    ("Impalato", "armatura"),
    ("Senza Tregua", "combattimento"),
    ("Colpo Potente", "combattimento"),
    ("Prendere La Mira", "sparare"),
    ("Carica", "combattimento"),
    ("Fuoco Mirato", "sparare"),
])
def test_categoria_di_carte_reali(nome, atteso):
    assert crea_carta_da_database(nome).modifica_principale_effettuata() == atteso


@pytest.mark.parametrize("effetti, atteso", [
    ([("Modificatore", "combattimento", 0)], "azioni"),            # il caso delle quattro carte
    ([("Modificatore", "armatura", -2)], "azioni"),                # solo penalità: nessun bonus
    ([("Modificatore", "sparare", 2)], "sparare"),
    ([("Modificatore", "armatura", "+X")], "armatura"),
    ([("Modificatore", "combattimento", "x3")], "combattimento"),
    ([("Modificatore", "combattimento", 3), ("Modificatore", "sparare", "x3")], "sparare"),  # x3 vale 5
    ([("Modificatore", "combattimento", 6), ("Modificatore", "sparare", "x3")], "combattimento"),
    ([("Modificatore", "combattimento", 2), ("Modificatore", "sparare", 2)], "combattimento"),  # pareggio
    ([("Modificatore", "sparare", 2), ("Modificatore", "armatura", 2)], "sparare"),             # pareggio
    ([("Modificatore", "combattimento", 2), ("Controllo", "", 0)], "azioni"),
    # Un numero scritto come testo resta "azioni" (7 carte reali, annotate per il Lotto 6).
    ([("Modificatore", "sparare", "+3")], "azioni"),
])
def test_categoria_di_carte_sintetiche(effetti, atteso):
    assert _speciale(*effetti).modifica_principale_effettuata() == atteso


# --------------------------------------------------------------------------
# Vocabolario dei valori speciali
# --------------------------------------------------------------------------


@pytest.mark.parametrize("valore", ["raddoppiate", "raddoppiato", "Uguale alla più elevata", "x3", "+X", "+x"])
def test_valori_speciali_riconosciuti(valore):
    assert e_valore_speciale_modificatore(valore)
    assert livello_bonus_modificatore(valore) == 3


@pytest.mark.parametrize("valore", ["+3", "3", "-2", 0, 5, None, "", "8D", "7D per compagno"])
def test_valori_non_speciali(valore):
    assert not e_valore_speciale_modificatore(valore)


def test_armatura_biologica_raddoppiato_e_riconosciuto():
    """«raddoppiato» (singolare) non conteneva «raddoppiate»: il bonus di C non contava."""
    carta = crea_equipaggiamento_da_database("Armatura Biologica")
    valori = [m.valore for m in carta.modificatori_speciali if m.statistica == "combattimento"]
    assert valori == ["raddoppiato"]
    assert livello_bonus_modificatore(valori[0]) == 3


# --------------------------------------------------------------------------
# Potenza delle Speciali
# --------------------------------------------------------------------------


def _potenza_statistiche(carta):
    return CreatoreMazzo(None)._calcola_potenza_carta_stats(carta)


def test_un_valore_speciale_vale_cinque_nella_potenza():
    atteso = 1.0 + peso_modificatore(VALORE_EQUIVALENTE_SPECIALE) * VALORE_EQUIVALENTE_SPECIALE
    assert _potenza_statistiche(_speciale(("Modificatore", "combattimento", "x3"))) == pytest.approx(atteso)
    assert _potenza_statistiche(_speciale(("Modificatore", "armatura", "+X"))) == pytest.approx(atteso)
    # Prima «x3» era letto come +3 (la prima cifra del testo).
    assert _potenza_statistiche(_speciale(("Modificatore", "combattimento", "x3"))) != pytest.approx(
        _potenza_statistiche(_speciale(("Modificatore", "combattimento", 3))))


def test_il_valore_speciale_su_un_avversario_e_una_penalita():
    carta = _speciale(("Modificatore", "combattimento", "x3"))
    carta.bersaglio = "Guerriero Avversario"
    assert _potenza_statistiche(carta) < 1.0


def test_senza_tregua_e_impalato_contano_nella_potenza():
    """Senza Tregua non è più rivolta all'avversario (si gioca su un qualsiasi Mortificator)."""
    senza_tregua = crea_carta_da_database("Senza Tregua")
    assert not bersaglio_e_avversario(senza_tregua)
    atteso = 1.0 + peso_modificatore(VALORE_EQUIVALENTE_SPECIALE) * VALORE_EQUIVALENTE_SPECIALE
    assert _potenza_statistiche(senza_tregua) == pytest.approx(atteso)
    assert _potenza_statistiche(crea_carta_da_database("Impalato")) == pytest.approx(atteso)
