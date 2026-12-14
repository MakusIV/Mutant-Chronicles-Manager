"""
Lotto 4g-2: espansioni effettive nell'orientamento della collezione (rilievo 6), argomento stringa di
`espansioni_effettive` (rilievo 7) e `determina_orientamento_collezione` senza un'etichetta (UnboundLocalError).
"""

import pytest

from source.cards.Guerriero import Set_Espansione, espansioni_effettive
from source.data_base_cards.Database_Guerriero import crea_guerriero_da_nome
from source.logic.Creatore_Collezione import CollezioneGiocatore, determina_orientamento_collezione

MITCH_HUNTER = "Mitch Hunter"           # Capitol, Base
LAURA = "Laura Vestale Benedetta"       # Fratellanza, Base


# --------------------------------------------------------------------------
# Rilievo 6: l'orientamento della collezione conta le espansioni effettive
# --------------------------------------------------------------------------


def _collezione_base():
    collezione = CollezioneGiocatore(1)
    for nome in [MITCH_HUNTER, "Fanteria", "Legionario di Semai", "Necromutante"]:     # tutti del set Base
        collezione.aggiungi_carta(crea_guerriero_da_nome(nome), 1)
    return collezione


def test_scegliere_warzone_conta_anche_i_guerrieri_del_set_base():
    collezione = _collezione_base()
    atteso = determina_orientamento_collezione(collezione, ["Base", "Inquisition", "Warzone"])
    assert determina_orientamento_collezione(collezione, ["Warzone"]) == atteso
    assert atteso["orientamento_apostolo"], "il test non misura nulla se la collezione non ha seguaci"


def test_senza_espansioni_scelte_conta_tutte():
    collezione = _collezione_base()
    assert determina_orientamento_collezione(collezione, []) == determina_orientamento_collezione(
        collezione, ["Base", "Inquisition", "Warzone", "Mortificator", "Golgotha"])


# --------------------------------------------------------------------------
# Rilievo 7: una stringa sola non e' un elenco
# --------------------------------------------------------------------------


@pytest.mark.parametrize("sbagliata", ["Warzone", "", Set_Espansione.WARZONE])
def test_espansioni_effettive_rifiuta_un_valore_che_non_e_un_elenco(sbagliata):
    with pytest.raises(TypeError, match="elenco"):
        espansioni_effettive(sbagliata)


def test_espansioni_effettive_accetta_ancora_gli_elenchi():
    assert espansioni_effettive(["Warzone"]) == ["Base", "Inquisition", "Warzone"]
    assert espansioni_effettive(("Warzone",)) == ["Base", "Inquisition", "Warzone"]
    assert espansioni_effettive([Set_Espansione.WARZONE]) == ["Base", "Inquisition", "Warzone"]
    assert espansioni_effettive(None) == espansioni_effettive([])


# --------------------------------------------------------------------------
# Nessuno dei tre confronti fra i gruppi si applica: niente UnboundLocalError
# --------------------------------------------------------------------------

TUTTE = ["Base", "Inquisition", "Warzone", "Mortificator", "Golgotha"]


def _orientamento(nomi, espansioni=TUTTE):
    collezione = CollezioneGiocatore(1)
    for nome in nomi:
        collezione.aggiungi_carta(crea_guerriero_da_nome(nome), 1)
    return determina_orientamento_collezione(collezione, espansioni)


def test_il_filtro_per_espansione_esclude_le_espansioni_piu_alte():
    """
    Mitch Hunter (Base), Toshiro (Golgotha) e Orrore Vesticolare (Mortificator): con ["Base"] contano i soli
    Doomtrooper di Base; con [] (tutte) anche l'Oscura Legione (l'Orrore) e la Mishima (Toshiro). Se il filtro
    contasse sempre tutte le espansioni, i due casi sarebbero uguali.
    """
    nomi = [MITCH_HUNTER, "Toshiro", "Orrore Vesticolare"]
    solo_base = _orientamento(nomi, ["Base"])
    assert solo_base["doomtrooper"] and not solo_base["oscura_legione"]
    assert "Mishima" not in solo_base["orientamento_doomtrooper"]
    tutte = _orientamento(nomi, [])
    assert tutte["doomtrooper"] and tutte["oscura_legione"]
    assert "Mishima" in tutte["orientamento_doomtrooper"]
    assert tutte == _orientamento(nomi, TUTTE)


def test_una_collezione_vuota_non_ha_nessun_orientamento():
    orientamento = _orientamento([])
    assert not any(orientamento[k] for k in
                   ("doomtrooper", "fratellanza", "oscura_legione", "orientamento_eretico", "orientamento_cultista"))


@pytest.mark.parametrize("nomi, gruppo", [
    ([MITCH_HUNTER, "Fanteria"], "doomtrooper"),
    ([LAURA], "fratellanza"),
    (["Legionario di Semai", "Necromutante"], "oscura_legione"),
])
def test_una_collezione_di_un_solo_gruppo_sceglie_quel_gruppo(nomi, gruppo):
    """Con un solo gruppo nessuno dei tre confronti a coppie e' vero: prima la funzione sollevava UnboundLocalError."""
    orientamento = _orientamento(nomi)
    attesi = {"doomtrooper", "fratellanza", "oscura_legione"}
    assert orientamento[gruppo]
    assert not any(orientamento[altro] for altro in attesi - {gruppo})


def test_un_pareggio_fra_i_due_gruppi_minori_sceglie_tutti_e_tre():
    """
    Doomtrooper 7 (Mitch Hunter), Fratellanza 5 (Laura Vestale Benedetta, «Tutte le Discipline») e Oscura Legione
    2 + 3 = 5 (Legionario di Semai, Legionario Urlante): i due gruppi minori pareggiano e nessun confronto a coppie
    e' vero. Prima la funzione sollevava UnboundLocalError.
    """
    orientamento = _orientamento([MITCH_HUNTER, LAURA, "Legionario di Semai", "Legionario Urlante"])
    assert orientamento["doomtrooper"] and orientamento["fratellanza"] and orientamento["oscura_legione"]
    # le stesse liste del caso a tre gruppi: 2 fazioni, 3 arti, 2 Apostoli
    assert len(orientamento["orientamento_doomtrooper"]) == 2
    assert len(orientamento["orientamento_arte"]) == 3
    assert len(orientamento["orientamento_apostolo"]) == 2
