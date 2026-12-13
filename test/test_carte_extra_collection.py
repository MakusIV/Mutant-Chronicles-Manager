"""
Carte di rarità «Extra-collection» (oggi Golgotha e Agente Speciale Wolfe).

Regola dell'utente (12/12/2026): la rarità Extra-collection non è mai un motivo di
esclusione dalle carte disponibili per un mazzo, né nel filtro per espansioni né in
altri filtri. Il test centrale lo prova per confronto: il filtro dà lo stesso risultato
con la rarità Extra-collection e con la rarità precedente (Rare), per ogni lista di
espansioni.

Eccezione (13/12/2026, Lotto 4d): Golgotha richiede anche Inquisition, perche' «puo' solo essere
ferita da una Reliquia». Lo dichiara il campo `requisiti_espansione` della carta (["Inquisition"]):
con ['Base'] soltanto la carta non e' disponibile, con ogni altra scelta si'. Gli altri casi di
`test_la_rarita_non_esclude_mai_una_carta` restano veri: la rarita' non cambia mai l'esito.
"""

import pytest

from source.cards.Guerriero import Rarity
from source.data_base_cards.Database_Guerriero import GUERRIERI_DATABASE, crea_guerriero_da_nome
from source.logic.Creatore_Collezione import CollezioneGiocatore
from source.logic.Creatore_Mazzo import CreatoreMazzo

CARTE_EXTRA = ["Golgotha", "Agente Speciale Wolfe"]
LISTE_ESPANSIONI = [["Base"], ["Base", "Inquisition"], ["Inquisition"], ["Warzone"],
                    ["Mortificator"], ["Golgotha"], ["Base", "Inquisition", "Warzone"]]


@pytest.fixture(scope="module")
def creatore():
    return CreatoreMazzo.__new__(CreatoreMazzo)   # filtra_carte_per_espansioni non usa lo stato


def _disponibile(creatore, nome, espansioni, rarity=None):
    carta = crea_guerriero_da_nome(nome)
    if rarity is not None:
        carta.rarity = rarity
    return bool(creatore.filtra_carte_per_espansioni([carta], espansioni))


@pytest.mark.parametrize("nome", CARTE_EXTRA)
def test_la_rarita_e_extra_collection(nome):
    assert GUERRIERI_DATABASE[nome]["rarity"] == "Extra-collection"
    assert crea_guerriero_da_nome(nome).rarity is Rarity.EXTRA_COLLECTION
    assert Rarity.EXTRA_COLLECTION.value == "Extra-collection"


@pytest.mark.parametrize("nome", CARTE_EXTRA)
@pytest.mark.parametrize("espansioni", LISTE_ESPANSIONI, ids="+".join)
def test_la_rarita_non_esclude_mai_una_carta(creatore, nome, espansioni):
    """Stesso risultato con Extra-collection e con la rarità di prima (Rare)."""
    con_extra = _disponibile(creatore, nome, espansioni, Rarity.EXTRA_COLLECTION)
    con_rare = _disponibile(creatore, nome, espansioni, Rarity.RARE)
    assert con_extra == con_rare


@pytest.mark.parametrize("espansioni", [["Base"], ["Base", "Inquisition"]],
                         ids="+".join)
def test_agente_speciale_wolfe_resta_come_il_set_base(creatore, espansioni):
    assert _disponibile(creatore, "Agente Speciale Wolfe", espansioni)


def test_golgotha_disponibile_con_base_e_inquisition(creatore):
    assert _disponibile(creatore, "Golgotha", ["Base", "Inquisition"])


def test_golgotha_non_e_disponibile_con_il_solo_set_base(creatore):
    """Il guerriero Golgotha (Oscura Legione, Extra-collection) puo' essere ferito solo da una Reliquia:
    le Reliquie escono con Inquisition, quindi con il solo Set base la carta non e' disponibile."""
    assert not _disponibile(creatore, "Golgotha", ["Base"])


@pytest.mark.parametrize("ordine", [("Golgotha", "Blood Beret"), ("Blood Beret", "Golgotha")])
def test_extra_collection_e_la_carta_piu_rara_sopra_ultra_rare(ordine):
    """`rarità_priorità`: Extra-collection (5) sta sopra Ultra Rare (4), in qualunque ordine."""
    collezione = CollezioneGiocatore(1)
    for nome in ordine:
        carta = crea_guerriero_da_nome(nome)
        if nome == "Blood Beret":
            carta.rarity = Rarity.ULTRA_RARE
        collezione.aggiungi_carta(carta, 1)
    piu_rara = collezione.get_statistiche_avanzate()["carta_più_rara"]
    assert (piu_rara["nome"], piu_rara["rarity"]) == ("Golgotha", "Extra-collection")
