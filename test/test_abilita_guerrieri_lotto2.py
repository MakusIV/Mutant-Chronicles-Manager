"""
Abilità e restrizioni corrette dal Lotto 2c (indicazioni K17, K22, K32, K33, K34, K66, K69, K71, K90, K124).

I punteggi di potenza sono già fissati dal golden (test_potenza_carte.py); qui si fissa il
dato che li spiega: quali abilità una carta ha davvero, così che un'uccisione automatica o
un'immunità che la carta non stampa non rientri dal database.
"""

import pytest

from source.data_base_cards.Database_Equipaggiamento import DATABASE_EQUIPAGGIAMENTO
from source.data_base_cards.Database_Guerriero import GUERRIERI_DATABASE


def nomi_abilita(chiave):
    return [a["nome"] for a in GUERRIERI_DATABASE[chiave]["abilita"]]


@pytest.mark.parametrize("chiave", ["Shugo", "Capitano Cybertronic", "Rampollo di Ilian",
                                    "Comandante Zenithiano", "Conquistatore Callistoniano"])
def test_nessuna_uccisione_automatica_propria_dove_la_carta_non_la_da(chiave):
    """K17, K32, K71: la carta fa uccidere automaticamente i compagni, non sé stessa."""
    assert "Uccide Automaticamente" not in nomi_abilita(chiave)


def test_shugo_ha_solo_l_effetto_per_i_compagni_mishima():
    assert nomi_abilita("Shugo") == ["I guerrieri alleati uccidono automaticamente"]


def test_comandante_in_capo_ha_l_effetto_stampato_per_i_compagni_imperiali():
    abilita = GUERRIERI_DATABASE["Comandante in Capo"]["abilita"][0]
    assert abilita["nome"] == "I guerrieri alleati uccidono automaticamente"
    assert "guerrieri Imperiali" in abilita["descrizione"] and "V uguale a 8 o meno" in abilita["descrizione"]


def test_il_nefarita_di_semai_non_si_guarisce_da_solo():
    assert "Guarisce se stesso" not in nomi_abilita("Il Nefarita Di Semai")


def test_cairath_e_furia_immacolata_senza_immunita_non_stampata():
    """K66, K124: l'immunità all'Oscura Simmetria non è sulla carta."""
    assert not any("Immun" in n for n in nomi_abilita("Cairath"))
    assert nomi_abilita("Furia Immacolata") == []


def test_hellhound_non_ha_l_uccisione_automatica_dell_hellblaster():
    assert DATABASE_EQUIPAGGIAMENTO["Hellhound"]["abilita_speciali"] == []


@pytest.mark.parametrize("chiave", ["Atilla III", "Coral Beach"])
def test_atilla_e_coral_beach_non_ricevono_arti(chiave):
    """K33, K34: come gli altri Cybertronic."""
    assert GUERRIERI_DATABASE[chiave]["restrizioni"] == ["Carte delle Arti non Assegnabili"]
