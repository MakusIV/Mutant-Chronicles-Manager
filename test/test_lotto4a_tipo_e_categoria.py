"""
Lotto 4a: tipo del guerriero confrontato con l'enum (5.1.1) e categoria
dell'equipaggiamento senza bonus a C e S (5.1.14).

Prima, `guerriero.tipo == 'Personalita'` (un enum contro una stringa) era sempre falso,
e `modifica_principale_effettuata` mandava in "combattimento" ogni carta con C = S = 0.
"""

import random

import pytest

from source.cards.Equipaggiamento import Equipaggiamento
from source.cards.Guerriero import TipoGuerriero
from source.cards.regole_associazione import e_nefarita, e_personalita
from source.data_base_cards.Database_Equipaggiamento import crea_equipaggiamento_da_database
from source.logic.Creatore_Mazzo import guerriero_del_tipo_dedicato, quantita_consigliata_di_default

from conftest import crea_guerriero


# --------------------------------------------------------------------------
# 5.1.1: Personalita' e Nefarita
# --------------------------------------------------------------------------


def test_la_personalita_si_riconosce_dal_tipo():
    assert e_personalita(crea_guerriero(tipo=TipoGuerriero.PERSONALITA))
    assert not e_personalita(crea_guerriero(tipo=TipoGuerriero.NORMALE))


def test_la_personalita_si_riconosce_anche_dalla_keyword():
    assert e_personalita(crea_guerriero(keywords=["Personalita"]))


def test_il_nefarita_si_riconosce_dalla_keyword_e_non_dal_tipo():
    assert e_nefarita(crea_guerriero(keywords=["Nefarita"]))
    assert not e_nefarita(crea_guerriero(tipo=TipoGuerriero.PERSONALITA))
    assert not e_nefarita(crea_guerriero())


@pytest.mark.parametrize("solo_nefarita, solo_personalita, guerriero, atteso", [
    (False, True, crea_guerriero(tipo=TipoGuerriero.PERSONALITA), True),
    (False, True, crea_guerriero(tipo=TipoGuerriero.NORMALE), False),
    (True, False, crea_guerriero(keywords=["Nefarita"]), True),
    (True, False, crea_guerriero(tipo=TipoGuerriero.PERSONALITA), False),
    (False, False, crea_guerriero(tipo=TipoGuerriero.PERSONALITA, keywords=["Nefarita"]), False),
], ids=["personalita", "personalita-assente", "nefarita", "nefarita-assente", "nessuna-dedica"])
def test_la_carta_dedicata_e_riconosciuta_nel_mazzo(solo_nefarita, solo_personalita, guerriero, atteso):
    """Il fattore x1,5 di una carta "Solo Personalita"/"Solo Nefarita" scatta solo se c'e' uno di loro."""
    altro = crea_guerriero(nome="Altro")
    assert guerriero_del_tipo_dedicato([altro, guerriero], solo_nefarita, solo_personalita) is atteso


def _copie_consigliate(guerriero, seme):
    random.seed(seme)
    return quantita_consigliata_di_default(guerriero)


def test_una_personalita_senza_quantita_consigliata_entra_in_una_sola_copia():
    """
    L'euristica "valore alto o Personalita' -> 1 copia" non scattava mai per la
    Personalita'. Si distingue da un guerriero normale dello stesso valore, che con la
    stessa euristica riceve da 1 a 5 copie a caso: su 20 semi lo si vede.
    """
    personalita = [_copie_consigliate(
        crea_guerriero(tipo=TipoGuerriero.PERSONALITA, valore=5), s) for s in range(20)]
    normale = [_copie_consigliate(
        crea_guerriero(tipo=TipoGuerriero.NORMALE, valore=5), s) for s in range(20)]
    assert set(personalita) == {1}
    assert max(normale) > 1


def test_il_valore_alto_resta_in_una_sola_copia():
    assert _copie_consigliate(crea_guerriero(valore=10), 1) == 1


# --------------------------------------------------------------------------
# 5.1.14: categoria dell'equipaggiamento
# --------------------------------------------------------------------------


def _carta(c=0, s=0, a=0, tipo=None):
    carta = Equipaggiamento("Cavia")
    carta.modificatori_combattimento = c
    carta.modificatori_sparare = s
    carta.modificatori_armatura = a
    if tipo is not None:
        carta.tipo = tipo
    return carta


@pytest.mark.parametrize("c, s, a, atteso", [
    (2, 0, 0, "combattimento"),
    (2, 2, 0, "combattimento"),     # a parita' vince il combattimento
    (0, 3, 0, "sparare"),
    (2, 4, 0, "sparare"),
    (0, 0, 5, "armatura"),          # solo bonus all'Armatura
    (0, 0, 0, "azioni"),            # nessun bonus numerico
    (3, 0, 5, "combattimento"),     # C o S hanno la precedenza sull'Armatura
    (0, 3, 5, "sparare"),
])
def test_categoria_dell_equipaggiamento(c, s, a, atteso):
    assert _carta(c, s, a).modifica_principale_effettuata() == atteso


def test_la_categoria_armatura_non_richiede_il_tipo_armatura():
    """Un veicolo o uno scudo che danno solo +A (e' il caso di tre carte reali) valgono come armatura."""
    from source.cards.Equipaggiamento import TipoEquipaggiamento
    assert _carta(a=5, tipo=TipoEquipaggiamento.VEICOLO).modifica_principale_effettuata() == "armatura"
    assert _carta(a=5, tipo=TipoEquipaggiamento.ARMATURA).modifica_principale_effettuata() == "armatura"


# Verificate sulle immagini (image/Equipaggiamento): le prime tre danno +5/+5/+6 in A e nient'altro;
# "Fumogeno" non ha alcun bonus; "Armatura Benedetta" (tipo Armatura) da' solo immunita', quindi A = 0.
@pytest.mark.parametrize("nome, atteso", [
    ("Klein Helitek Dragonfly", "armatura"),
    ("Reaver Trasporto Truppe", "armatura"),
    ("Scudo Portatile Potenziato", "armatura"),
    ("Armatura Composita", "armatura"),
    ("Fumogeno", "azioni"),
    ("Armatura Benedetta", "azioni"),
    ("Lanciafiamme Tormentor", "combattimento"),
    ("Kratac", "sparare"),
])
def test_categoria_di_carte_reali(nome, atteso):
    carta = crea_equipaggiamento_da_database(nome)
    assert carta is not None, nome
    assert carta.modifica_principale_effettuata() == atteso
