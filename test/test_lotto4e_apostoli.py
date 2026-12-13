"""
Lotto 4e: keyword «Apostolo» e lettura unica di «Seguace di <Apostolo>» (K68).

Gli Apostoli (Oscura Legione, set Inquisition; sulle immagini «PERSONALITA'. APOSTOLO.», senza
riga «Seguace di») hanno la keyword «Apostolo». Il codice li riconosce dal nome della carta
(`apostolo_di`) e continua a contarli come seguaci di se stessi: tutte le letture di «Seguace di
<Apostolo>» passano da `e_seguace_di` (`regole_associazione.py`).
"""

import pytest

from source.cards.Guerriero import Guerriero
from source.cards.regole_associazione import APOSTOLI, apostolo_di, e_seguace_di
from source.data_base_cards.Database_Equipaggiamento import crea_equipaggiamento_da_database
from source.data_base_cards.Database_Fortificazione import crea_fortificazione_da_database
from source.data_base_cards.Database_Guerriero import GUERRIERI_DATABASE, crea_guerriero_da_nome
from source.data_base_cards.Database_Missione import crea_missione_da_database
from source.data_base_cards.Database_Oscura_Simmetria import crea_carta_da_database as crea_oscura_simmetria
from source.logic.Creatore_Collezione import (
    CollezioneGiocatore, _get_dettagli_carta_aggiornati, _get_seguace_sort_key,
    crea_inventario_dettagliato_json, determina_orientamento_collezione, valida_aggiornamenti_collezione)
from source.logic.Creatore_Mazzo import (
    CreatoreMazzo, calcola_statistiche_aggregate_con_apostoli, estrai_apostolo_da_keywords,
    processa_guerrieri_per_fazioni_con_apostoli)

# Nome esatto dell'Apostolo (set Inquisition) -> Apostolo
NOMI_APOSTOLI = {
    "Algeroth-Apostolo della Guerra": "Algeroth",
    "Muawijhe-Signore dei Sogni": "Muawijhe",
    "Demnogonis il Corruttore": "Demnogonis",
    "Ilian-Signora del Vuoto": "Ilian",
    "Semai-Signore dell'Odio": "Semai",
}
# Un seguace per Apostolo (Oscura Legione), con la sua espansione
SEGUACI = {
    "Necromutante": "Algeroth",                    # Base
    "Legionario Urlante": "Muawijhe",              # Base
    "Il Nefarita Di Demnogonis": "Demnogonis",     # Base
    "Figlio di Ilian": "Ilian",                    # Base
    "Legionario di Semai": "Semai",                # Base
}
NON_SEGUACE = "Mitch Hunter"                        # Capitol, Base


def _guerriero(nome):
    carta = crea_guerriero_da_nome(nome)
    assert carta is not None, nome
    return carta


# --------------------------------------------------------------------------
# Il dato
# --------------------------------------------------------------------------


@pytest.mark.parametrize("nome", NOMI_APOSTOLI)
def test_gli_apostoli_sono_dell_inquisition_e_hanno_la_keyword(nome):
    dati = GUERRIERI_DATABASE[nome]
    assert dati["set_espansione"] == "Inquisition"
    assert dati["fazione"] == "Oscura Legione"
    assert dati["keywords"] == ["Apostolo"]


def test_nessuna_altra_carta_ha_la_keyword_apostolo():
    con_keyword = sorted(n for n, d in GUERRIERI_DATABASE.items() if "Apostolo" in d["keywords"])
    assert con_keyword == sorted(NOMI_APOSTOLI)


@pytest.mark.parametrize("nome, apostolo", SEGUACI.items())
def test_i_seguaci_hanno_ancora_la_keyword_seguace_di(nome, apostolo):
    assert f"Seguace di {apostolo}" in _guerriero(nome).keywords


# --------------------------------------------------------------------------
# apostolo_di e e_seguace_di
# --------------------------------------------------------------------------


@pytest.mark.parametrize("nome, apostolo", NOMI_APOSTOLI.items())
def test_l_apostolo_e_riconosciuto_dal_nome(nome, apostolo):
    assert apostolo_di(_guerriero(nome)) == apostolo


@pytest.mark.parametrize("nome, apostolo", NOMI_APOSTOLI.items())
def test_un_apostolo_e_seguace_di_se_stesso_e_di_nessun_altro(nome, apostolo):
    carta = _guerriero(nome)
    assert e_seguace_di(carta, apostolo)
    assert [a for a in APOSTOLI if e_seguace_di(carta, a)] == [apostolo]


@pytest.mark.parametrize("nome, apostolo", SEGUACI.items())
def test_un_seguace_e_seguace_del_suo_apostolo_e_di_nessun_altro(nome, apostolo):
    carta = _guerriero(nome)
    assert e_seguace_di(carta, apostolo)
    assert [a for a in APOSTOLI if e_seguace_di(carta, a)] == [apostolo]


def test_un_guerriero_non_seguace_non_lo_e_di_nessuno():
    carta = _guerriero(NON_SEGUACE)
    assert apostolo_di(carta) is None
    assert not any(e_seguace_di(carta, a) for a in APOSTOLI)


def test_la_keyword_apostolo_senza_il_nome_dell_apostolo_non_basta():
    """L'identita' viene dal nome: una carta con keyword «Apostolo» ma nome diverso non e' di nessuno."""
    carta = Guerriero("Cavia", _guerriero("Cacciatore Oscuro").fazione, combattimento=1, sparare=1, armatura=1, valore=1)
    carta.keywords = ["Apostolo"]
    assert apostolo_di(carta) is None


def test_il_nome_senza_la_keyword_non_basta():
    carta = Guerriero("Algeroth Finto", _guerriero("Cacciatore Oscuro").fazione, combattimento=1, sparare=1, armatura=1, valore=1)
    carta.keywords = []
    assert apostolo_di(carta) is None


# --------------------------------------------------------------------------
# Le letture: restrizioni, Doni, orientamento, riepiloghi
# --------------------------------------------------------------------------


def _assegnabile(carta, guerriero):
    return carta.puo_essere_assegnato_a_guerriero(guerriero)["puo_assegnare"]


@pytest.mark.parametrize("carta_nome, apostolo, apostolo_nome, seguace, estraneo", [
    # Equipaggiamento, set Inquisition: «Solo Seguaci di Demnogonis»
    ("Plague Gun", "Demnogonis", "Demnogonis il Corruttore", "Il Nefarita Di Demnogonis", "Figlio di Ilian"),
    # Equipaggiamento, set Golgotha: «Solo Seguaci di Algeroth»
    ("Armatura Di Behemoth", "Algeroth", "Algeroth-Apostolo della Guerra", "Necromutante", "Legionario di Semai"),
])
def test_solo_seguaci_di_un_apostolo_per_gli_equipaggiamenti(carta_nome, apostolo, apostolo_nome, seguace, estraneo):
    carta = crea_equipaggiamento_da_database(carta_nome)
    assert _assegnabile(carta, _guerriero(seguace))
    assert _assegnabile(carta, _guerriero(apostolo_nome))      # l'Apostolo e' seguace di se stesso
    assert not _assegnabile(carta, _guerriero(estraneo))
    assert not _assegnabile(carta, _guerriero(NON_SEGUACE))


def test_un_apostolo_non_e_seguace_degli_altri_per_gli_equipaggiamenti():
    carta = crea_equipaggiamento_da_database("Plague Gun")                  # Solo Seguaci di Demnogonis
    for nome, apostolo in NOMI_APOSTOLI.items():
        assert _assegnabile(carta, _guerriero(nome)) is (apostolo == "Demnogonis"), nome


@pytest.mark.parametrize("fortificazione, apostolo_nome, estraneo", [
    ("Cittadella Di Ilian", "Ilian-Signora del Vuoto", "Semai-Signore dell'Odio"),       # Base
    ("Cittadella Di Semai", "Semai-Signore dell'Odio", "Ilian-Signora del Vuoto"),       # Base
])
def test_le_cittadelle_sono_degli_apostoli_e_dei_loro_seguaci(fortificazione, apostolo_nome, estraneo):
    carta = crea_fortificazione_da_database(fortificazione)
    apostolo = apostolo_nome.split("-")[0]
    seguace = next(n for n, a in SEGUACI.items() if a == apostolo)
    assert _assegnabile(carta, _guerriero(seguace))
    assert _assegnabile(carta, _guerriero(apostolo_nome))
    assert not _assegnabile(carta, _guerriero(estraneo))
    assert not _assegnabile(carta, _guerriero(NON_SEGUACE))


def test_la_missione_dedicata_ai_seguaci_di_un_apostolo():
    """«Portale Del Grande Conquistatore» (Base): corporazione «Seguace di Algeroth» (e «Solo Nefarita»)."""
    carta = crea_missione_da_database("Portale Del Grande Conquistatore")
    errori = lambda nome: carta.puo_essere_associata_a(_guerriero(nome))["errori"]
    assert errori("Golgotha") == []                                        # Nefarita e Seguace di Algeroth
    assert "Solo Seguaci di Algeroth" not in errori("Algeroth-Apostolo della Guerra")   # l'Apostolo lo e' di se' stesso
    assert "Solo Seguaci di Algeroth" not in errori("Necromutante")
    assert "Solo Seguaci di Algeroth" in errori("Semai-Signore dell'Odio")
    assert "Solo Seguaci di Algeroth" in errori("Legionario di Semai")
    assert "Solo Seguaci di Algeroth" in errori(NON_SEGUACE)


@pytest.mark.parametrize("dono, apostolo_nome, seguace, estraneo", [
    ("Mano Della Morte", "Ilian-Signora del Vuoto", "Figlio di Ilian", "Necromutante"),          # Ilian, Base
    ("Evocazione Oscura", "Algeroth-Apostolo della Guerra", "Necromutante", "Figlio di Ilian"),  # Algeroth, Inquisition
])
def test_i_doni_vanno_ai_seguaci_e_all_apostolo(dono, apostolo_nome, seguace, estraneo):
    carta = crea_oscura_simmetria(dono)
    assert carta.puo_essere_associata_a_guerriero(_guerriero(seguace))["puo_lanciare"]
    assert carta.puo_essere_associata_a_guerriero(_guerriero(apostolo_nome))["puo_lanciare"]
    assert not carta.puo_essere_associata_a_guerriero(_guerriero(estraneo))["puo_lanciare"]
    assert not carta.puo_essere_associata_a_guerriero(_guerriero(NON_SEGUACE))["puo_lanciare"]


def test_un_dono_e_utilizzabile_se_nel_mazzo_c_e_l_apostolo():
    """`_dono_utilizzabile_dai_guerrieri`: l'Apostolo basta, senza seguaci, per i propri Doni."""
    creatore = CreatoreMazzo.__new__(CreatoreMazzo)
    dono = crea_oscura_simmetria("Mano Della Morte")                      # Ilian
    assert creatore._dono_utilizzabile_dai_guerrieri(dono, [_guerriero("Ilian-Signora del Vuoto")])
    assert creatore._dono_utilizzabile_dai_guerrieri(dono, [_guerriero("Figlio di Ilian")])
    assert not creatore._dono_utilizzabile_dai_guerrieri(dono, [_guerriero("Semai-Signore dell'Odio")])
    assert not creatore._dono_utilizzabile_dai_guerrieri(dono, [_guerriero(NON_SEGUACE)])


def test_l_orientamento_apostolo_sceglie_l_apostolo_e_i_suoi_seguaci():
    """Nei mazzi con orientamento verso Ilian entrano l'Apostolo e i suoi seguaci, non quelli di un altro."""
    collezione = CollezioneGiocatore(1)
    for nome in ["Ilian-Signora del Vuoto", "Figlio di Ilian", "Necromutante", "Semai-Signore dell'Odio"]:
        collezione.aggiungi_carta(_guerriero(nome), 1)
    squadra, schieramento = CreatoreMazzo(collezione).seleziona_guerrieri(
        espansioni_richieste=[], oscura_legione=True, orientamento_apostolo=["Ilian"], numero_guerrieri_target=10)
    nomi = {g.nome for g in squadra + schieramento}
    assert "Ilian-Signora del Vuoto" in nomi
    assert "Figlio di Ilian" in nomi
    assert "Necromutante" not in nomi and "Semai-Signore dell'Odio" not in nomi


def test_l_orientamento_della_collezione_conta_gli_apostoli():
    """Gli Apostoli Demnogonis il Corruttore e Ilian-Signora del Vuoto (Inquisition) pesano come seguaci
    nell'orientamento della collezione (insieme a un Doomtrooper, Mitch Hunter, Base)."""
    collezione = CollezioneGiocatore(1)
    for nome in ["Demnogonis il Corruttore", "Ilian-Signora del Vuoto", NON_SEGUACE]:
        collezione.aggiungi_carta(_guerriero(nome), 1)
    orientamento = determina_orientamento_collezione(collezione, ["Base", "Inquisition"])
    # i primi tre apostoli per peso: i due Apostoli in collezione (peso 20 ciascuno) sono davanti agli altri
    assert set(orientamento["orientamento_apostolo"][:2]) == {"Demnogonis", "Ilian"}


@pytest.mark.parametrize("nome, apostolo", NOMI_APOSTOLI.items())
def test_estrai_apostolo_da_keywords_riconosce_l_apostolo_dal_nome(nome, apostolo):
    assert estrai_apostolo_da_keywords(["Apostolo"], nome) == apostolo
    assert estrai_apostolo_da_keywords(["Apostolo"]) == "Oscura Legione"      # senza nome: nessun Apostolo
    assert estrai_apostolo_da_keywords(["Seguace di Semai"], "Legionario di Semai") == "Semai"


@pytest.mark.parametrize("nome, apostolo", NOMI_APOSTOLI.items())
def test_la_chiave_di_ordinamento_dei_seguaci_include_l_apostolo(nome, apostolo):
    assert _get_seguace_sort_key(_guerriero(nome)) == f"Seguace di {apostolo}"
    assert _get_seguace_sort_key(_guerriero(NON_SEGUACE)) == "ZZZ_Nessun_Seguace"


def test_l_inventario_dice_di_quale_apostolo_e_seguace_ogni_guerriero():
    collezione = CollezioneGiocatore(1)
    for nome in ["Ilian-Signora del Vuoto", "Figlio di Ilian", NON_SEGUACE]:
        collezione.aggiungi_carta(_guerriero(nome), 1)
    dettaglio = crea_inventario_dettagliato_json(collezione)["carte_per_tipo"]["guerriero"]["dettaglio_carte"]
    assert dettaglio["Ilian-Signora del Vuoto"]["seguace_di"] == "Seguace di Ilian"
    assert dettaglio["Figlio di Ilian"]["seguace_di"] == "Seguace di Ilian"
    assert "seguace_di" not in dettaglio[NON_SEGUACE]


@pytest.mark.parametrize("nome, apostolo", NOMI_APOSTOLI.items())
def test_i_dettagli_di_un_guerriero_nominano_l_apostolo(nome, apostolo):
    assert f"👹 Seguace di {apostolo}" in _get_dettagli_carta_aggiornati(_guerriero(nome), "guerriero")
    assert not any("Seguace di" in riga for riga in _get_dettagli_carta_aggiornati(_guerriero(NON_SEGUACE), "guerriero"))


def test_il_riepilogo_dei_guerrieri_mette_l_apostolo_con_i_suoi_seguaci():
    riepilogo = processa_guerrieri_per_fazioni_con_apostoli(
        [_guerriero("Ilian-Signora del Vuoto"), _guerriero("Figlio di Ilian"), _guerriero(NON_SEGUACE)])
    assert set(riepilogo["Oscura Legione"]) == {"Ilian"}
    assert set(riepilogo["Oscura Legione"]["Ilian"]) == {"Ilian-Signora del Vuoto", "Figlio di Ilian"}


def test_le_statistiche_dei_mazzi_contano_l_apostolo():
    mazzo = {"squadra": [_guerriero(NON_SEGUACE)],
             "schieramento": [_guerriero("Ilian-Signora del Vuoto"), _guerriero("Figlio di Ilian")],
             "carte_supporto": [], "statistiche": {}}
    statistiche = calcola_statistiche_aggregate_con_apostoli([mazzo])
    assert dict(statistiche["distribuzione_apostoli"]) == {"Ilian": 2}


def test_la_validazione_della_collezione_trova_il_seguace_anche_per_un_apostolo():
    collezione = CollezioneGiocatore(1)
    collezione.aggiungi_carta(_guerriero("Ilian-Signora del Vuoto"), 1)
    dettagli = valida_aggiornamenti_collezione(collezione)["aggiornamenti_applicati"]["guerriero"]["dettagli"]
    assert "Seguace trovato per Oscura Legione" in dettagli
