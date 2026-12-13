"""
Lotto 4d: criterio incrementale delle espansioni (5.1.25) e requisito di Inquisition per Golgotha.

Scegliere un'espansione vuol dire giocare anche con il Set base e con tutte le precedenti
(ordine Base, Inquisition, Warzone, Mortificator, Golgotha). Lista vuota = tutte le espansioni;
«Apocalypse» (senza carte) vale solo come «tutte»; un valore sconosciuto e' un errore.
"""

import random

import pytest

from source.cards.Guerriero import ORDINE_ESPANSIONI, Guerriero, Set_Espansione, espansioni_effettive
from source.data_base_cards.Database_Guerriero import GUERRIERI_DATABASE, crea_guerriero_da_nome
from source.logic.Creatore_Collezione import CollezioneGiocatore
from source.logic.Creatore_Mazzo import CreatoreMazzo, crea_mazzo_da_gioco

TUTTE = ["Base", "Inquisition", "Warzone", "Mortificator", "Golgotha"]


# --------------------------------------------------------------------------
# La funzione che calcola le espansioni effettive
# --------------------------------------------------------------------------


def test_l_ordine_delle_espansioni():
    assert ORDINE_ESPANSIONI == TUTTE


@pytest.mark.parametrize("scelta, atteso", [
    (["Base"], ["Base"]),
    (["Inquisition"], ["Base", "Inquisition"]),
    (["Warzone"], ["Base", "Inquisition", "Warzone"]),
    (["Mortificator"], ["Base", "Inquisition", "Warzone", "Mortificator"]),
    (["Golgotha"], TUTTE),
], ids=lambda x: "+".join(x) if isinstance(x, list) else None)
def test_ogni_scelta_include_le_precedenti(scelta, atteso):
    assert espansioni_effettive(scelta) == atteso


def test_conta_la_piu_alta_tra_le_scelte():
    assert espansioni_effettive(["Warzone", "Base"]) == ["Base", "Inquisition", "Warzone"]
    assert espansioni_effettive(["Mortificator", "Inquisition"]) == TUTTE[:4]


def test_l_elenco_gia_incrementale_resta_uguale():
    assert espansioni_effettive(["Base", "Inquisition", "Warzone"]) == ["Base", "Inquisition", "Warzone"]
    assert espansioni_effettive(espansioni_effettive(["Warzone"])) == ["Base", "Inquisition", "Warzone"]


@pytest.mark.parametrize("vuota", [[], None], ids=["lista-vuota", "None"])
def test_lista_vuota_vuol_dire_tutte_le_espansioni(vuota):
    assert espansioni_effettive(vuota) == TUTTE


@pytest.mark.parametrize("scelta", [["Apocalypse"], ["Base", "Apocalypse"], [Set_Espansione.APOCALYPSE]])
def test_apocalypse_vale_solo_come_tutte(scelta):
    assert espansioni_effettive(scelta) == TUTTE


@pytest.mark.parametrize("scelta", [["Inventata"], ["Base", "warzone"], ["Base", ""], [3]])
def test_un_valore_sconosciuto_e_un_errore_con_un_messaggio_chiaro(scelta):
    with pytest.raises(ValueError) as errore:
        espansioni_effettive(scelta)
    assert "Valori ammessi" in str(errore.value)
    assert "Base" in str(errore.value)


def test_gli_enum_valgono_come_le_stringhe():
    assert espansioni_effettive([Set_Espansione.WARZONE]) == ["Base", "Inquisition", "Warzone"]
    elenco_di_manager_gioco = [Set_Espansione.BASE, Set_Espansione.INQUISITION, Set_Espansione.WARZONE]
    assert espansioni_effettive(elenco_di_manager_gioco) == ["Base", "Inquisition", "Warzone"]


# --------------------------------------------------------------------------
# Il filtro: carte reali, con la loro espansione
# --------------------------------------------------------------------------


@pytest.fixture(scope="module")
def creatore():
    return CreatoreMazzo.__new__(CreatoreMazzo)   # il filtro non usa lo stato


# (nome, espansione della carta): un guerriero per espansione
CARTE = [("Mitch Hunter", "Base"), ("Cacciatore Oscuro", "Inquisition"),
         ("Generale Michael Kell", "Warzone"), ("Crenshaw Il Redentore", "Mortificator")]


def _nomi_disponibili(creatore, espansioni):
    carte = [crea_guerriero_da_nome(n) for n, _ in CARTE]
    return [c.nome for c in creatore.filtra_carte_per_espansioni(carte, espansioni)]


def test_le_carte_reali_sono_delle_espansioni_dichiarate():
    for nome, espansione in CARTE:
        assert crea_guerriero_da_nome(nome).set_espansione == espansione, nome


@pytest.mark.parametrize("scelta, attesi", [
    (["Base"], ["Mitch Hunter"]),
    (["Inquisition"], ["Mitch Hunter", "Cacciatore Oscuro"]),
    (["Warzone"], ["Mitch Hunter", "Cacciatore Oscuro", "Generale Michael Kell"]),
    (["Mortificator"], ["Mitch Hunter", "Cacciatore Oscuro", "Generale Michael Kell", "Crenshaw Il Redentore"]),
    (["Golgotha"], ["Mitch Hunter", "Cacciatore Oscuro", "Generale Michael Kell", "Crenshaw Il Redentore"]),
    ([], ["Mitch Hunter", "Cacciatore Oscuro", "Generale Michael Kell", "Crenshaw Il Redentore"]),
    (["Apocalypse"], ["Mitch Hunter", "Cacciatore Oscuro", "Generale Michael Kell", "Crenshaw Il Redentore"]),
], ids=lambda x: "+".join(x) if isinstance(x, list) and x and isinstance(x[0], str) and x[0] in TUTTE + ["Apocalypse"] else None)
def test_il_filtro_e_incrementale(creatore, scelta, attesi):
    assert _nomi_disponibili(creatore, scelta) == attesi


def test_il_filtro_con_enum(creatore):
    enum = [Set_Espansione.BASE, Set_Espansione.INQUISITION, Set_Espansione.WARZONE]
    assert _nomi_disponibili(creatore, enum) == ["Mitch Hunter", "Cacciatore Oscuro", "Generale Michael Kell"]


def test_il_filtro_con_un_valore_sconosciuto_da_errore(creatore):
    with pytest.raises(ValueError):
        _nomi_disponibili(creatore, ["Inventata"])


# --------------------------------------------------------------------------
# Golgotha: richiede Inquisition (requisiti_espansione)
# --------------------------------------------------------------------------


def test_golgotha_dichiara_il_requisito_nel_dato():
    """Il guerriero Golgotha (Oscura Legione, set Base, Extra-collection): puo' solo essere ferito da una Reliquia."""
    dati = GUERRIERI_DATABASE["Golgotha"]
    assert dati["set_espansione"] == "Base"
    assert dati["requisiti_espansione"] == ["Inquisition"]
    assert crea_guerriero_da_nome("Golgotha").requisiti_espansione == ["Inquisition"]


def test_il_requisito_e_su_una_sola_carta():
    """Nessun'altra carta lo dichiara: la prova per le altre manca (vedi il piano)."""
    con_requisito = [n for n, d in GUERRIERI_DATABASE.items() if d.get("requisiti_espansione")]
    assert con_requisito == ["Golgotha"]


def test_il_requisito_sopravvive_a_to_dict_e_from_dict():
    carta = crea_guerriero_da_nome("Golgotha")
    assert Guerriero.from_dict(carta.to_dict()).requisiti_espansione == ["Inquisition"]
    # un guerriero senza il campo (dati vecchi, collezioni salvate) non ha requisiti
    dati = crea_guerriero_da_nome("Mitch Hunter").to_dict()
    del dati["requisiti_espansione"]
    assert Guerriero.from_dict(dati).requisiti_espansione == []


@pytest.mark.parametrize("scelta, disponibile", [
    (["Base"], False),
    (["Inquisition"], True),
    (["Warzone"], True),
    (["Mortificator"], True),
    (["Golgotha"], True),
    ([], True),
    (["Base", "Inquisition"], True),
], ids=lambda x: "+".join(x) if isinstance(x, list) else None)
def test_golgotha_e_disponibile_dall_inquisition_in_poi(creatore, scelta, disponibile):
    carta = crea_guerriero_da_nome("Golgotha")
    assert bool(creatore.filtra_carte_per_espansioni([carta], scelta)) is disponibile


def test_golgotha_con_enum_di_manager_gioco(creatore):
    carta = crea_guerriero_da_nome("Golgotha")
    assert creatore.filtra_carte_per_espansioni([carta], [Set_Espansione.BASE])  == []
    assert creatore.filtra_carte_per_espansioni(
        [carta], [Set_Espansione.BASE, Set_Espansione.INQUISITION, Set_Espansione.WARZONE]) == [carta]


def test_un_requisito_non_soddisfatto_esclude_una_carta_qualunque(creatore):
    carta = crea_guerriero_da_nome("Mitch Hunter")           # Capitol, Base
    carta.requisiti_espansione = ["Warzone"]
    assert creatore.filtra_carte_per_espansioni([carta], ["Inquisition"]) == []
    assert creatore.filtra_carte_per_espansioni([carta], ["Warzone"]) == [carta]


# --------------------------------------------------------------------------
# crea_mazzo_da_gioco: l'elenco effettivo arriva fino in fondo
# --------------------------------------------------------------------------


@pytest.fixture(scope="module")
def collezione():
    """Tre copie di ogni carta dei nove database: la scelta delle espansioni non dipende dal caso della collezione."""
    import importlib
    tipi = [("Database_Equipaggiamento", "DATABASE_EQUIPAGGIAMENTO", "crea_equipaggiamento_da_database"),
            ("Database_Fortificazione", "DATABASE_FORTIFICAZIONI", "crea_fortificazione_da_database"),
            ("Database_Reliquia", "DATABASE_RELIQUIE", "crea_reliquia_da_database"),
            ("Database_Warzone", "DATABASE_WARZONE", "crea_istanza_warzone"),
            ("Database_Speciale", "DATABASE_SPECIALI", "crea_carta_da_database"),
            ("Database_Arte", "CARTE_ARTE_DATABASE", "crea_carta_da_database"),
            ("Database_Oscura_Simmetria", "DATABASE_OSCURA_SIMMETRIA", "crea_carta_da_database"),
            ("Database_Missione", "DATABASE_MISSIONI", "crea_missione_da_database")]
    collezione = CollezioneGiocatore(1)
    for nome in GUERRIERI_DATABASE:
        collezione.aggiungi_carta(crea_guerriero_da_nome(nome), 3)
    for modulo, variabile, costruttore in tipi:
        m = importlib.import_module("source.data_base_cards." + modulo)
        for nome in getattr(m, variabile):
            carta = getattr(m, costruttore)(nome)
            if carta is not None:
                collezione.aggiungi_carta(carta, 3)
    return collezione


def _mazzo(collezione, espansioni, seme=1):
    random.seed(seme)
    return crea_mazzo_da_gioco(collezione, 80, 60, espansioni, doomtrooper=True, fratellanza=True,
                               oscura_legione=True)


def _per_espansione(mazzo):
    conteggio = {}
    for carta in mazzo["squadra"] + mazzo["schieramento"] + mazzo["carte_supporto"]:
        valore = str(getattr(carta.set_espansione, "value", carta.set_espansione))
        conteggio[valore] = conteggio.get(valore, 0) + 1
    return conteggio


def test_con_il_solo_base_non_ci_sono_reliquie_ne_warzone(collezione):
    mazzo = _mazzo(collezione, ["Base"])
    assert set(_per_espansione(mazzo)) == {"Base"}
    assert mazzo["statistiche"]["espansioni_utilizzate"] == ["Base"]


def test_con_inquisition_ci_sono_anche_le_carte_del_base_e_le_reliquie(collezione):
    mazzo = _mazzo(collezione, ["Inquisition"])
    per_esp = _per_espansione(mazzo)
    assert set(per_esp) == {"Base", "Inquisition"}
    assert mazzo["statistiche"]["distribuzione_per_tipo"].get("reliquia", 0) > 0
    assert mazzo["statistiche"]["espansioni_utilizzate"] == ["Base", "Inquisition"]


def test_con_warzone_ci_sono_reliquie_e_carte_warzone(collezione):
    mazzo = _mazzo(collezione, ["Warzone"])
    per_esp = _per_espansione(mazzo)
    assert {"Base", "Inquisition", "Warzone"} <= set(per_esp)
    tipi = mazzo["statistiche"]["distribuzione_per_tipo"]
    assert tipi.get("reliquia", 0) > 0 and tipi.get("warzone", 0) > 0


def test_con_mortificator_ci_sono_le_espansioni_precedenti(collezione):
    mazzo = _mazzo(collezione, ["Mortificator"])
    assert {"Base", "Inquisition", "Warzone"} <= set(_per_espansione(mazzo))
    assert mazzo["statistiche"]["espansioni_utilizzate"] == TUTTE[:4]


def test_con_golgotha_le_espansioni_sono_tutte(collezione):
    assert _mazzo(collezione, ["Golgotha"])["statistiche"]["espansioni_utilizzate"] == TUTTE


def test_il_percorso_con_la_lista_di_enum_ha_reliquie_e_warzone(collezione):
    """Manager_Gioco passa [Set_Espansione.BASE, INQUISITION, WARZONE]: prima nessuna Reliquia e nessuna Warzone."""
    enum = [Set_Espansione.BASE, Set_Espansione.INQUISITION, Set_Espansione.WARZONE]
    tipi = _mazzo(collezione, enum)["statistiche"]["distribuzione_per_tipo"]
    assert tipi.get("reliquia", 0) > 0 and tipi.get("warzone", 0) > 0


def test_una_scelta_equivale_all_elenco_incrementale_scritto_per_esteso(collezione):
    uno = _mazzo(collezione, ["Warzone"], seme=7)
    esteso = _mazzo(collezione, ["Base", "Inquisition", "Warzone"], seme=7)
    nomi = lambda m: sorted(c.nome for c in m["squadra"] + m["schieramento"] + m["carte_supporto"])
    assert nomi(uno) == nomi(esteso)


def test_golgotha_non_entra_in_un_mazzo_con_il_solo_base(collezione):
    for seme in range(5):
        mazzo = _mazzo(collezione, ["Base"], seme=seme)
        assert "Golgotha" not in [c.nome for c in mazzo["squadra"] + mazzo["schieramento"]]


def test_un_valore_sconosciuto_solleva_un_errore(collezione):
    with pytest.raises(ValueError):
        _mazzo(collezione, ["Inventata"])
