"""
Lotto 4g, rilievo 1: «Seguace di tutti gli Apostoli» (Orrore Vesticolare, set Mortificator).

Immagine `image/Oscura Legione/Orrore_Vesticolare.jpg`: «CONSIDERATO UN SEGUACE DI TUTTI E CINQUE GLI
APOSTOLI. L'Orrore Vesticolare puo' ricevere Doni da tutti gli Apostoli.» E' l'unica carta con la keyword.
"""

import pytest

from source.cards.Guerriero import Fazione
from source.cards.regole_associazione import (
    APOSTOLI, SEGUACE_DI_TUTTI_GLI_APOSTOLI, apostoli_di, apostolo_da_keywords, apostolo_di,
    descrizione_seguace_di, e_seguace_di)
from source.data_base_cards.Database_Equipaggiamento import crea_equipaggiamento_da_database
from source.data_base_cards.Database_Fortificazione import crea_fortificazione_da_database
from source.data_base_cards.Database_Missione import crea_missione_da_database
from source.data_base_cards.Database_Guerriero import GUERRIERI_DATABASE, crea_guerriero_da_nome
from source.data_base_cards.Database_Oscura_Simmetria import DATABASE_OSCURA_SIMMETRIA
from source.data_base_cards.Database_Oscura_Simmetria import crea_carta_da_database as crea_oscura_simmetria
from source.logic.Creatore_Collezione import (
    CollezioneGiocatore, _get_dettagli_carta_aggiornati, _get_seguace_sort_key,
    crea_inventario_dettagliato_json, determina_orientamento_collezione, valida_aggiornamenti_collezione)
from source.logic.Creatore_Mazzo import CreatoreMazzo, estrai_apostolo_da_keywords

ORRORE = "Orrore Vesticolare"
NON_SEGUACE = "Mitch Hunter"
TUTTI = "Seguace di tutti gli Apostoli"


def _guerriero(nome):
    carta = crea_guerriero_da_nome(nome)
    assert carta is not None, nome
    return carta


def test_l_orrore_e_l_unica_carta_con_la_keyword():
    con_keyword = [n for n, d in GUERRIERI_DATABASE.items() if TUTTI in (d.get("keywords") or [])]
    assert con_keyword == [ORRORE]
    assert GUERRIERI_DATABASE[ORRORE]["set_espansione"] == "Mortificator"
    assert SEGUACE_DI_TUTTI_GLI_APOSTOLI == TUTTI


@pytest.mark.parametrize("apostolo", APOSTOLI)
def test_l_orrore_e_seguace_di_ogni_apostolo(apostolo):
    assert e_seguace_di(_guerriero(ORRORE), apostolo)


def test_gli_altri_guerrieri_non_cambiano():
    """Il solo Orrore e' seguace di piu' di un Apostolo; un seguace lo e' del suo e di nessun altro."""
    for nome in GUERRIERI_DATABASE:
        atteso = 5 if nome == ORRORE else (0 if apostolo_di(_guerriero(nome)) is None else 1)
        assert len(apostoli_di(_guerriero(nome))) == atteso, nome


def test_apostoli_di():
    assert apostoli_di(_guerriero(ORRORE)) == APOSTOLI
    assert apostoli_di(_guerriero("Necromutante")) == ("Algeroth",)
    assert apostoli_di(_guerriero("Ilian-Signora del Vuoto")) == ("Ilian",)       # l'Apostolo, dal nome
    assert apostoli_di(_guerriero(NON_SEGUACE)) == ()


def test_apostolo_di_e_per_un_apostolo_solo():
    """`apostolo_di` dice l'Apostolo specifico: per chi e' seguace di tutti non ce n'e' uno solo."""
    assert apostolo_di(_guerriero(ORRORE)) is None
    assert apostolo_da_keywords([TUTTI]) is None
    assert apostolo_da_keywords(["Seguace di Semai"]) == "Semai"
    assert apostolo_da_keywords(["Apostolo"], "Semai-Signore dell'Odio") == "Semai"
    assert apostolo_da_keywords(["Apostolo"]) is None


def test_descrizione_seguace_di():
    assert descrizione_seguace_di(_guerriero(ORRORE)) == TUTTI
    assert descrizione_seguace_di(_guerriero("Necromutante")) == "Seguace di Algeroth"
    assert descrizione_seguace_di(_guerriero("Ilian-Signora del Vuoto")) == "Seguace di Ilian"
    assert descrizione_seguace_di(_guerriero(NON_SEGUACE)) is None


# --------------------------------------------------------------------------
# Visualizzazione (collezioni): la keyword si vede com'e' sulla carta
# --------------------------------------------------------------------------


def test_la_chiave_di_ordinamento_dell_orrore_e_la_keyword():
    assert _get_seguace_sort_key(_guerriero(ORRORE)) == TUTTI
    assert _get_seguace_sort_key(_guerriero(NON_SEGUACE)) == "ZZZ_Nessun_Seguace"


def test_i_dettagli_dell_orrore_dicono_seguace_di_tutti():
    assert f"👹 {TUTTI}" in _get_dettagli_carta_aggiornati(_guerriero(ORRORE), "guerriero")


def test_l_inventario_dice_che_l_orrore_e_seguace_di_tutti():
    collezione = CollezioneGiocatore(1)
    collezione.aggiungi_carta(_guerriero(ORRORE), 1)
    dettaglio = crea_inventario_dettagliato_json(collezione)["carte_per_tipo"]["guerriero"]["dettaglio_carte"]
    assert dettaglio[ORRORE]["seguace_di"] == TUTTI


def test_la_validazione_della_collezione_trova_il_seguace_anche_per_l_orrore():
    collezione = CollezioneGiocatore(1)
    collezione.aggiungi_carta(_guerriero(ORRORE), 1)
    dettagli = valida_aggiornamenti_collezione(collezione)["aggiornamenti_applicati"]["guerriero"]["dettagli"]
    assert "Seguace trovato per Oscura Legione" in dettagli


# --------------------------------------------------------------------------
# Compatibilita' e orientamento
# --------------------------------------------------------------------------


def test_l_orrore_riceve_i_doni_di_tutti_gli_apostoli():
    orrore, estraneo = _guerriero(ORRORE), _guerriero(NON_SEGUACE)
    con_apostolo = 0
    for nome in DATABASE_OSCURA_SIMMETRIA:
        dono = crea_oscura_simmetria(nome)
        if dono is not None and dono.apostolo_padre.value:
            con_apostolo += 1
            assert dono.puo_essere_associata_a_guerriero(orrore)["puo_lanciare"] or "Solo Nefarita" in dono.restrizioni, nome
            assert not dono.puo_essere_associata_a_guerriero(estraneo)["puo_lanciare"], nome
    assert con_apostolo >= 30


@pytest.mark.parametrize("fortificazione", ["Cittadella Di Algeroth", "Cittadella Di Semai", "Cittadella Di Ilian",
                                            "Cittadella Di Muawijhe", "Cittadella Di Demnogonis"])
def test_le_cittadelle_sono_anche_dell_orrore(fortificazione):
    carta = crea_fortificazione_da_database(fortificazione)
    assert carta.puo_essere_assegnato_a_guerriero(_guerriero(ORRORE))["puo_assegnare"]
    assert not carta.puo_essere_assegnato_a_guerriero(_guerriero(NON_SEGUACE))["puo_assegnare"]


@pytest.mark.parametrize("carta_nome", ["Plague Gun", "Armatura Di Behemoth"])   # Solo Seguaci di Demnogonis / Algeroth
def test_solo_seguaci_di_un_apostolo_ammette_l_orrore(carta_nome):
    carta = crea_equipaggiamento_da_database(carta_nome)
    assert carta.puo_essere_assegnato_a_guerriero(_guerriero(ORRORE))["puo_assegnare"]


def test_la_missione_dedicata_ai_seguaci_di_algeroth_ammette_l_orrore():
    """«Portale Del Grande Conquistatore» (Base): «Solo Nefarita» e «Solo Seguaci di Algeroth»; l'Orrore non e' Nefarita."""
    carta = crea_missione_da_database("Portale Del Grande Conquistatore")
    errori = carta.puo_essere_associata_a(_guerriero(ORRORE))["errori"]
    assert "Solo Seguaci di Algeroth" not in errori
    assert "Solo Seguaci di Algeroth" in carta.puo_essere_associata_a(_guerriero(NON_SEGUACE))["errori"]


def test_un_dono_e_utilizzabile_se_nel_mazzo_c_e_l_orrore():
    creatore = CreatoreMazzo.__new__(CreatoreMazzo)
    dono = crea_oscura_simmetria("Mano Della Morte")                      # Ilian
    assert creatore._dono_utilizzabile_dai_guerrieri(dono, [_guerriero(ORRORE)])
    assert not creatore._dono_utilizzabile_dai_guerrieri(dono, [_guerriero(NON_SEGUACE)])


def test_con_l_orientamento_apostolo_l_orrore_entra_come_un_seguace():
    collezione = CollezioneGiocatore(1)
    for nome in [ORRORE, "Figlio di Ilian", "Necromutante"]:
        collezione.aggiungi_carta(_guerriero(nome), 1)
    squadra, schieramento = CreatoreMazzo(collezione).seleziona_guerrieri(
        espansioni_richieste=[], oscura_legione=True, orientamento_apostolo=["Ilian"], numero_guerrieri_target=10)
    nomi = {g.nome for g in squadra + schieramento}
    assert {ORRORE, "Figlio di Ilian"} <= nomi
    assert "Necromutante" not in nomi            # seguace di Algeroth: fuori orientamento


def _punteggi_guerrieri(nomi, orientamento):
    """{nome: punteggio} calcolati da `seleziona_guerrieri` (variabile locale `punteggi`, letta al ritorno)."""
    import random
    import sys
    collezione = CollezioneGiocatore(1)
    for nome in nomi:
        collezione.aggiungi_carta(_guerriero(nome), 1)
    catturato = {}

    def profilo(frame, evento, _arg):
        if evento == "return" and frame.f_code.co_name == "seleziona_guerrieri":
            catturato.update(frame.f_locals.get("punteggi", {}))

    random.seed(1)
    sys.setprofile(profilo)
    try:
        CreatoreMazzo(collezione).seleziona_guerrieri(
            espansioni_richieste=[], oscura_legione=True, orientamento_apostolo=orientamento,
            numero_guerrieri_target=10)
    finally:
        sys.setprofile(None)
    return catturato


def test_il_bonus_d_orientamento_dell_orrore_si_applica_una_volta_sola():
    """
    L'Orrore e' seguace di tutti e cinque gli Apostoli, ma come ogni seguace riceve il bonus d'orientamento una
    volta sola: il suo punteggio con due o con cinque Apostoli scelti e' quello con uno solo. Se il bonus si
    moltiplicasse per ogni Apostolo scelto (x6 alla n) l'Orrore passerebbe sempre per primo.
    """
    nomi = [ORRORE, "Figlio di Ilian", "Necromutante"]
    con_ilian = _punteggi_guerrieri(nomi, ["Ilian"])
    con_due = _punteggi_guerrieri(nomi, ["Semai", "Ilian"])
    con_cinque = _punteggi_guerrieri(nomi, list(APOSTOLI))
    assert ORRORE in con_ilian and "Figlio di Ilian" in con_ilian
    assert con_due[ORRORE] == pytest.approx(con_ilian[ORRORE])
    assert con_cinque[ORRORE] == pytest.approx(con_ilian[ORRORE])
    # un seguace di un solo Apostolo non cambia: il bonus c'e' finche' il suo Apostolo e' fra i scelti
    assert con_due["Figlio di Ilian"] == pytest.approx(con_ilian["Figlio di Ilian"])
    assert con_cinque["Figlio di Ilian"] == pytest.approx(con_ilian["Figlio di Ilian"])
    assert "Necromutante" not in con_ilian      # seguace di Algeroth: fuori orientamento, non e' valutato


def _apostoli_dell_orientamento(nomi):
    collezione = CollezioneGiocatore(1)
    for nome in nomi:
        collezione.aggiungi_carta(_guerriero(nome), 1)
    return determina_orientamento_collezione(
        collezione, ["Base", "Inquisition", "Warzone", "Mortificator", "Golgotha"])["orientamento_apostolo"]


def test_l_orrore_conta_per_l_oscura_legione_nell_orientamento_della_collezione():
    """
    Orrore (V = 7) e Mitch Hunter (V = 7): l'Oscura Legione pesa 7 contro 7 dei Doomtrooper, quindi e' «preponderante»
    (> 0,66 x 7) e gli Apostoli scelti sono tre. Se l'Orrore pesasse solo per un Apostolo (1,4 invece di 7 in totale)
    non lo sarebbe e gli Apostoli sarebbero due.
    """
    assert len(_apostoli_dell_orientamento([ORRORE, "Mitch Hunter"])) == 3


def test_il_peso_dell_orrore_e_diviso_fra_i_cinque_apostoli():
    """
    Con 22 di peso Doomtrooper l'Oscura Legione (7 in tutto) non e' preponderante e gli Apostoli scelti sono due.
    Se l'Orrore pesasse 7 per ciascun Apostolo (35 in tutto) lo sarebbe, e gli Apostoli sarebbero tre.
    """
    nomi = [ORRORE, "Mitch Hunter", "Max Steiner", "Fanteria", "Ussaro", "Golden Lion"]     # V = 7, 8, 2, 2, 3
    assert len(_apostoli_dell_orientamento(nomi)) == 2


# --------------------------------------------------------------------------
# Rilievo 8: una sola lettura di «Seguace di» / «Apostolo»
# --------------------------------------------------------------------------


@pytest.mark.parametrize("keywords, nome, atteso", [
    (["Seguace di Algeroth"], "", "Algeroth"),
    (["Apostolo"], "Semai-Signore dell'Odio", "Semai"),
    (["Apostolo"], "", "Oscura Legione"),
    (["Cultista di Ilian"], "", "Ilian"),
    (["Seguace di Ilian", "Cultista di Ilian"], "", "Ilian"),
    ([TUTTI], ORRORE, "Oscura Legione"),                            # raggruppamento: nessuna cartella per Apostolo
    ([], "Mitch Hunter", "Oscura Legione"),
])
def test_estrai_apostolo_da_keywords(keywords, nome, atteso):
    assert estrai_apostolo_da_keywords(keywords, nome) == atteso


def test_estrai_apostolo_da_keywords_concorda_con_apostolo_di_su_tutte_le_carte():
    for nome in GUERRIERI_DATABASE:
        g = _guerriero(nome)
        atteso = apostolo_di(g) or "Oscura Legione"
        cultista = next((k.split(" di ")[1] for k in g.keywords if k.startswith("Cultista di ")), None)
        assert estrai_apostolo_da_keywords(g.keywords, g.nome) == (atteso if apostolo_di(g) else (cultista or "Oscura Legione")), nome


# --------------------------------------------------------------------------
# «Solo Nefarita» dei Doni: la lettura passa da `e_nefarita`
# --------------------------------------------------------------------------


@pytest.mark.parametrize("nome, atteso", [
    ("Il Nefarita Di Algeroth", True),       # keyword Nefarita
    ("Alakhai Il Furbo", True),
    ("Necromutante", False),                 # seguace di Algeroth, non Nefarita
    (NON_SEGUACE, False),
])
def test_un_dono_solo_nefarita_va_ai_soli_nefarita(nome, atteso):
    dono = crea_oscura_simmetria("Portale Della Cura Oscura")          # «Solo Nefarita», Dono di qualsiasi Apostolo
    assert "Solo Nefarita" in dono.restrizioni
    risposta = dono.puo_essere_associata_a_guerriero(_guerriero(nome))
    assert risposta["puo_lanciare"] is atteso
    assert ("Solo Nefarita" in risposta["errori"]) is (not atteso)


def test_un_dono_solo_nefarita_non_si_rompe_con_un_guerriero_senza_keyword():
    from conftest import crea_guerriero
    dono = crea_oscura_simmetria("Portale Della Cura Oscura")
    senza = crea_guerriero(nome="Cavia", fazione=Fazione.OSCURA_LEGIONE)
    senza.keywords = None
    assert not dono.puo_essere_associata_a_guerriero(senza)["puo_lanciare"]


# --------------------------------------------------------------------------
# «Personalita» dei Doni e delle Missioni: la lettura passa da `e_personalita`
# (tipo oppure keyword; sui dati reali coincidono, quindi servono guerrieri sintetici)
# --------------------------------------------------------------------------


@pytest.mark.parametrize("tipo, keywords, e_una_personalita", [
    ("PERSONALITA", [], True),                  # solo il tipo
    ("NORMALE", ["Personalita"], True),         # solo la keyword
    ("NORMALE", [], False),
])
def test_un_dono_non_utilizzabile_su_personalita_le_riconosce_dal_tipo_e_dalla_keyword(tipo, keywords, e_una_personalita):
    from conftest import SPEC_CARTE, crea_guerriero
    from source.cards.Guerriero import TipoGuerriero
    carta = SPEC_CARTE["Oscura_Simmetria"].costruisci("Non può essere usato su Personalita")
    guerriero = crea_guerriero(fazione=Fazione.OSCURA_LEGIONE, tipo=getattr(TipoGuerriero, tipo), keywords=keywords)
    assert SPEC_CARTE["Oscura_Simmetria"].permesso(carta, guerriero) is (not e_una_personalita)


@pytest.mark.parametrize("tipo, keywords, e_una_personalita", [
    ("PERSONALITA", [], True),
    ("NORMALE", ["Personalita"], True),
    ("NORMALE", [], False),
])
def test_una_missione_solo_personalita_le_riconosce_dal_tipo_e_dalla_keyword(tipo, keywords, e_una_personalita):
    """«Missione Speciale» (Base): restrizioni_guerriero «Solo Personalita»."""
    from conftest import crea_guerriero
    from source.cards.Guerriero import TipoGuerriero
    carta = crea_missione_da_database("Missione Speciale")
    assert carta.restrizioni_guerriero == ["Solo Personalita"]
    guerriero = crea_guerriero(fazione=Fazione.CAPITOL, tipo=getattr(TipoGuerriero, tipo), keywords=keywords)
    errori = carta.puo_essere_associata_a(guerriero)["errori"]
    assert ("Solo Personalita" in errori) is (not e_una_personalita)
