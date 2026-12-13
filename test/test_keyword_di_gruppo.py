"""
Le keyword di gruppo dei guerrieri (Lotto 2b, indicazioni K1-K150 del wiki).

Regola unica (K5): una carta porta la keyword del gruppo se lo dice il titolo («Free
Marine», «Sea Lion», …) oppure se il testo la dichiara «considerata» di quel gruppo. Qui sta
la tabella gruppo -> carte che devono averla. Sono le carte toccate dal Lotto 2 (non
l'elenco completo del gruppo: alcuni gruppi hanno altre carte che la keyword l'avevano già,
come *Wolfe* tra i Ranger Venusiani).

*Cacciatore Oscuro* NON è un Cacciatore (regola della casa CY1): il nome somiglia, ma il
gruppo è un altro.

Le keyword nuove non sono ancora lette dal codice (lo faranno i lotti 5, 7 e 10): il test
fissa i dati, non un comportamento.
"""

import pytest

from source.data_base_cards.Database_Guerriero import GUERRIERI_DATABASE

GRUPPI = {
    # K1-K5
    "Free Marine": ["Free Marine", "Big Bob Watts"],
    "Sea Lion": ["Sea Lion", "Chris Jackson"],
    "Fanteria": ["Fanteria", "Mitch Hunter", "Sergente Carter"],
    "Ranger Venusiano": ["Ranger Venusiano", "Max Steiner"],
    "Etoiles Mortant": ["Etoiles Mortant", "Valerie Duval"],
    # K6
    "Comandante": ["Aiuto Di Campo"],
    # K11-K14, K29
    "Samurai": ["Samurai", "Tatsu"],
    "Hatamoto": ["Hatamoto", "Yojimbo"],
    "Porta Stendardo": ["Porta Stendardo", "Bushi"],
    "Assassino": ["Ninja", "Toshiro", "Crenshaw Il Mortificator", "Nicholai"],
    # K15, K24
    "Leader Corporativo": ["Lord Nozaki", "Maresciallo di Campo Johnstone"],
    # K21, K27
    "Membro del Clan": ["Membro del Clan", "Sean Gallagher"],
    # K25, K26
    "Golden Lion": ["Golden Lion", "Murdoch"],
    "Blood Beret": ["Blood Beret"],
    # K28
    "Aeronave": ["Cavalleria Aerea", "Pilota Trevor Bartholomew"],
    "Cavalleria Aerea": ["Pilota Trevor Bartholomew"],
    # K35-K37
    "Cacciatore": ["Cacciatore", "Vince Diamond"],
    "Corazziere": ["Corazziere", "Cyril Dent"],
    # K39
    "Veicolo": ["Droide Eradicator"],
    # K47, K49, K50
    "Mortificator": ["Mortificator", "Nicholai", "Crenshaw Il Mortificator", "Crenshaw Il Redentore"],
    # K52, K58
    "Valkiria": ["Valkiria", "Laura Vestale Benedetta"],
    "Inquisitore": ["Inquisitore"],
    "Arcangelo": ["Arcangelo"],
    # K64
    "Fortificazione": ["Guardia Del Corpo"],
    # K5 esteso e K71
    "Figlio di Ilian": ["Figlio di Ilian", "Rampollo di Ilian"],
    "Zenithiano Assassino dell'Anima": ["Zenithiano Assassino dell'Anima", "Comandante Zenithiano"],
    "Intruso Callistoniano": ["Intruso Callistoniano", "Conquistatore Callistoniano"],
    # K77
    "Pretorian Stalker": ["Pretorian Stalker"],
    "Tutore": ["Tutore"],
    "Templare": ["Templare"],
}

CASI = [(gruppo, carta) for gruppo, carte in GRUPPI.items() for carta in carte]


@pytest.mark.parametrize("gruppo,carta", CASI, ids=[f"{g}-{c}" for g, c in CASI])
def test_la_carta_ha_la_keyword_del_suo_gruppo(gruppo, carta):
    assert gruppo in GUERRIERI_DATABASE[carta]["keywords"]


def test_ogni_gruppo_nel_titolo_ha_la_keyword_con_lo_stesso_nome():
    """I gruppi che compaiono nel titolo di una carta: la carta con quel nome ha la keyword."""
    for gruppo in ("Free Marine", "Sea Lion", "Fanteria", "Ranger Venusiano", "Etoiles Mortant",
                   "Samurai", "Hatamoto", "Porta Stendardo", "Membro del Clan", "Golden Lion",
                   "Blood Beret", "Cacciatore", "Corazziere", "Mortificator", "Valkiria",
                   "Inquisitore", "Arcangelo", "Pretorian Stalker", "Tutore", "Templare",
                   "Figlio di Ilian", "Zenithiano Assassino dell'Anima", "Intruso Callistoniano"):
        assert gruppo in GUERRIERI_DATABASE[gruppo]["keywords"], gruppo


def test_cacciatore_oscuro_non_e_un_cacciatore():
    assert "Cacciatore" not in GUERRIERI_DATABASE["Cacciatore Oscuro"]["keywords"]
    assert GUERRIERI_DATABASE["Cacciatore Oscuro"]["keywords"] == ["Seguace di Algeroth"]


def test_gallagher_non_e_piu_seguace_di_bauhaus():
    assert GUERRIERI_DATABASE["Sean Gallagher"]["keywords"] == ["Membro del Clan"]


def test_un_considerato_si_aggiunge_senza_perdere_le_keyword_che_c_erano():
    """K71 e K5 esteso: la keyword nuova si somma a «Seguace di ...», non la sostituisce."""
    assert GUERRIERI_DATABASE["Figlio di Ilian"]["keywords"] == ["Seguace di Ilian", "Figlio di Ilian"]
    assert GUERRIERI_DATABASE["Zenithiano Assassino dell'Anima"]["keywords"] == [
        "Seguace di Muawijhe", "Zenithiano Assassino dell'Anima"]
    assert GUERRIERI_DATABASE["Intruso Callistoniano"]["keywords"] == [
        "Seguace di Semai", "Intruso Callistoniano"]
    assert GUERRIERI_DATABASE["Toshiro"]["keywords"] == ["Shadow Walker", "Assassino"]


APOSTOLI = ["Algeroth-Apostolo della Guerra", "Muawijhe-Signore dei Sogni", "Demnogonis il Corruttore",
            "Ilian-Signora del Vuoto", "Semai-Signore dell'Odio"]


def test_gli_apostoli_restano_seguaci_di_se_stessi():
    """K68 è RINVIATO al Lotto 4: il codice che sceglie l'Apostolo per l'orientamento e che
    assegna i Doni legge «Seguace di <Apostolo>». Cambiare solo il dato lascerebbe 0 Apostoli
    nei mazzi con orientamento verso un Apostolo (misurato: 40 mazzi su 80 -> 0)."""
    for carta in APOSTOLI:
        keywords = GUERRIERI_DATABASE[carta]["keywords"]
        assert len(keywords) == 1 and keywords[0].startswith("Seguace di "), carta


@pytest.mark.xfail(strict=True, reason="Lotto 4: K68, gli Apostoli prendono la keyword «Apostolo» insieme "
                                       "all'adattamento del codice che legge «Seguace di <Apostolo>»")
def test_gli_apostoli_hanno_la_keyword_apostolo():
    for carta in APOSTOLI:
        assert GUERRIERI_DATABASE[carta]["keywords"] == ["Apostolo"], carta
