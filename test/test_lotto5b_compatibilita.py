"""
Lotto 5b: compatibilita' di Speciali, Arti e Oscura Simmetria, carta per carta, sui guerrieri veri.
Ogni test ha il caso positivo e quello negativo. K111: Famoso Collezionista e Grande Stratega fuori da mazzi e collezioni.
"""
import importlib
import random

import pytest

from conftest import SPEC_CARTE
from source.cards.regole_associazione import CARTE_NON_DA_COSTRUIRE, esclusa_dalla_costruzione, fazioni_per_la_selezione
from source.data_base_cards.Database_Guerriero import GUERRIERI_DATABASE, crea_guerriero_da_nome

GUERRIERI = [(n, g) for n in GUERRIERI_DATABASE if (g := crea_guerriero_da_nome(n)) is not None]
DOOMTROOPER = {"Bauhaus", "Mishima", "Cybertronic", "Imperiale", "Capitol", "Mercenario", "Fratellanza"}


def _dt(n):
    d = GUERRIERI_DATABASE[n]
    return d["fazione"] in DOOMTROOPER or "Doomtrooper senza legame" in (d.get("keywords") or [])


def _spe(nome, tipo="Speciale", modulo="Database_Speciale", factory="crea_carta_da_database"):
    db = importlib.import_module(f"source.data_base_cards.{modulo}")
    carta = getattr(db, factory)(nome)
    assert carta is not None, f"{nome} non e' costruibile"
    spec = SPEC_CARTE[tipo]
    return {n for n, g in GUERRIERI if spec.permesso(carta, g)}


def _os(nome):
    return _spe(nome, "Oscura_Simmetria", "Database_Oscura_Simmetria")


def _dt_senza(fazioni):
    return {n for n in GUERRIERI_DATABASE if _dt(n) and GUERRIERI_DATABASE[n]["fazione"] not in fazioni}


# ---- K94, K95, K97: «Solo Doomtrooper» con fazioni vuote ----------------------------------------------

K94 = ["Agente Sovversivo", "Attestato D'Onore", "Atto Eroico", "Codice D'Onore", "Corrotto Dall'Oscurita",
       "Empatia Della Manipolazione", "Empatia Mentale", "Empatia Di Cambiamento", "Empatia Di Premonizione",
       "Empatia Esorcista", "Empatia Cinetica", "Guastatore", "Insubordinazione", "Menzione D'Onore",
       "Onorificenza", "Programmato", "Riconoscimento"]


@pytest.mark.parametrize("nome", K94 + ["Corrotto Dal Male", "Empatia Elementare"])
def test_le_speciali_per_un_doomtrooper_ne_ammettono_126(nome):
    ammessi = _spe(nome)
    assert ammessi == {n for n in GUERRIERI_DATABASE if _dt(n)} and len(ammessi) == 126


@pytest.mark.parametrize("nome", K94 + ["Corrotto Dal Male", "Empatia Elementare", "Truppe Speciali"])
def test_le_speciali_per_un_doomtrooper_pesano_come_le_sette_fazioni(nome):
    """D9 (5a-5): fazioni vuote + «Solo Doomtrooper» vale come le sette fazioni nella selezione (e la forma e' quella esatta)."""
    from source.data_base_cards.Database_Speciale import DATABASE_SPECIALI
    dati = DATABASE_SPECIALI[nome]
    assert dati["fazioni_permesse"] == [] and "Solo Doomtrooper" in dati["restrizioni"]
    assert sorted(fazioni_per_la_selezione([], dati)) == sorted(DOOMTROOPER)


def test_nessuna_speciale_usa_il_plurale_solo_doomtroopers():
    """«Solo Doomtroopers» e' accettata da `valuta_restrizioni` (sottostringa) ma non da `riservata_ai_doomtrooper`: perderebbe il peso."""
    from source.data_base_cards.Database_Speciale import DATABASE_SPECIALI
    assert not [n for n, d in DATABASE_SPECIALI.items() if "Solo Doomtroopers" in d["restrizioni"]]


def test_empatia_elementare_e_come_le_altre_empatie():
    from source.data_base_cards.Database_Speciale import DATABASE_SPECIALI as S
    for nome in ("Empatia Mentale", "Empatia Cinetica"):
        assert S[nome]["keywords"] == ["Abilita l'Arte"]
    assert S["Empatia Elementare"]["keywords"] == ["Abilita l'Arte"]


def test_truppe_speciali_solo_doomtrooper_con_v_4_o_meno():
    attesi = {n for n in GUERRIERI_DATABASE if _dt(n) and GUERRIERI_DATABASE[n]["stats"]["valore"] <= 4}
    assert _spe("Truppe Speciali") == attesi and len(attesi) == 57


def test_feroce_assassino_oscura_legione_con_v_4_o_meno():
    attesi = {n for n, d in GUERRIERI_DATABASE.items() if d["fazione"] == "Oscura Legione" and d["stats"]["valore"] <= 4}
    assert _spe("Feroce Assassino") == attesi and len(attesi) == 16


# ---- K94 (elenchi parziali) e K96: «Non utilizzabile su membri <fazione>» -------------------------------

@pytest.mark.parametrize("nome,escluse,quanti", [
    ("Nato Fortunato", {"Fratellanza"}, 105),
    ("Battesimo Dell'Onore", {"Fratellanza", "Cybertronic"}, 86),
    ("Nota Efficienza", {"Fratellanza", "Cybertronic"}, 86),
    ("Tessera Del Clan", {"Cybertronic"}, 107),
    ("Cavalierato", {"Imperiale"}, 108),
    ("Ingranaggio Nella Ruota", {"Bauhaus"}, 107),
    ("Raccomandazione", {"Capitol"}, 105),
])
def test_un_doomtrooper_non_di_una_fazione(nome, escluse, quanti):
    ammessi = _spe(nome)
    assert ammessi == _dt_senza(escluse) and len(ammessi) == quanti
    # il caso negativo: i membri della fazione esclusa e chi non e' Doomtrooper (Oscura Legione) restano fuori
    assert not any(GUERRIERI_DATABASE[n]["fazione"] in escluse for n in ammessi)
    assert not any(GUERRIERI_DATABASE[n]["fazione"] == "Oscura Legione" and not _dt(n) for n in ammessi)


# ---- K98, K100: Mortificator e Necromutanti -------------------------------------------------------------

@pytest.mark.parametrize("nome", ["Il Labirinto Della Morte", "Nascosto", "Santo Protettore", "Senza Tregua"])
def test_le_speciali_per_un_mortificator_vanno_ai_soli_quattro_mortificator(nome):
    attesi = {n for n, d in GUERRIERI_DATABASE.items() if "Mortificator" in (d.get("keywords") or [])}
    assert len(attesi) == 4
    assert _spe(nome) == attesi


@pytest.mark.parametrize("nome", ["Tecnologia Scadente", "Soccorso Estremo"])
def test_le_speciali_giocate_su_un_guerriero_avversario_restano_aperte_a_tutti(nome):
    """Il destinatario stampato e' il guerriero AVVERSARIO (5.1.7): nessuna restrizione su chi la usa."""
    assert _spe(nome) == set(GUERRIERI_DATABASE)


def test_frenesia_dei_necromutanti_va_a_tutta_l_oscura_legione():
    assert _spe("Frenesia Dei Necromutanti") == {n for n, d in GUERRIERI_DATABASE.items() if d["fazione"] == "Oscura Legione"}


# ---- K125, K126, K130: Oscura Simmetria -------------------------------------------------------------------

@pytest.mark.parametrize("nome", ["Flusso Della Simmetria", "Metti Giu"])
def test_i_doni_non_concedibili_a_un_eretico(nome):
    ol = {n for n, d in GUERRIERI_DATABASE.items() if d["fazione"] == "Oscura Legione"}
    eretici = {n for n in ol if "Eretico" in (GUERRIERI_DATABASE[n].get("keywords") or [])}
    assert len(eretici) == 13
    ammessi = _os(nome)
    assert ammessi.isdisjoint(eretici) and ammessi and ammessi <= ol


def test_plagio_lo_riceve_anche_una_personalita():
    """K126: «non-Personalita'» riguarda il guerriero copiato. Billy riceve ogni Dono, Ilian-Signora del Vuoto e' l'Apostolo."""
    ammessi = _os("Plagio")
    assert {"Billy", "Ilian-Signora del Vuoto"} <= ammessi


def test_ogni_dono_degli_apostoli_ha_la_keyword_dell_apostolo():
    from source.data_base_cards.Database_Oscura_Simmetria import DATABASE_OSCURA_SIMMETRIA as O
    mancanti = [k for k, d in O.items()
                if d["tipo"] == "Dono degli Apostoli" and f"Seguace di {d['apostolo_padre']}" not in d["keywords"]]
    assert not mancanti


# ---- K120: la keyword che descrive il bersaglio ----------------------------------------------------------

def test_esorcismo_non_ha_la_keyword_eretico():
    from source.data_base_cards.Database_Arte import CARTE_ARTE_DATABASE as A
    assert "Eretico" not in A["Esorcismo"]["keywords"]


# ---- K112: Yahoo! e' una Missione ------------------------------------------------------------------------

def test_yahoo_e_una_missione_non_una_speciale():
    from source.data_base_cards.Database_Missione import DATABASE_MISSIONI
    from source.data_base_cards.Database_Speciale import DATABASE_SPECIALI
    assert "Yahoo!" in DATABASE_MISSIONI and "Yahoo!" not in DATABASE_SPECIALI


def test_yahoo_va_a_doomtrooper_ed_eretici_come_prima():
    ammessi = _spe("Yahoo!", "Missione", "Database_Missione", "crea_missione_da_database")
    attesi = {n for n, d in GUERRIERI_DATABASE.items() if _dt(n) or "Eretico" in (d.get("keywords") or [])}
    assert ammessi == attesi and len(attesi) == 133


def test_yahoo_e_la_carta_stampata_nel_golgotha():
    """La voce e' scritta a mano (nessun file di voci la protegge)."""
    from source.data_base_cards.Database_Missione import DATABASE_MISSIONI, crea_missione_da_database
    d = DATABASE_MISSIONI["Yahoo!"]
    assert d["nome"] == "Yahoo!" and d["set_espansione"] == "Golgotha" and d["rarity"] == "Common"
    assert d["testo_carta"].startswith("ASSEGNABILE A QUALSIASI DOOMTROOPER O ERETICO. Ogni volta che questo guerriero uccide")
    assert d["restrizioni"] == ["Solo Doomtrooper o Eretici"] and d["quantita"] == 0
    assert d["keywords"] == ["Missione"]          # non «Eretico»: descriverebbe il bersaglio (K102)
    assert crea_missione_da_database("Yahoo!") is not None


def test_yahoo_ha_l_immagine_nella_cartella_delle_missioni():
    from pathlib import Path
    radice = Path(__file__).resolve().parents[1] / "image"
    assert (radice / "Missioni" / "Yahoo!.jpg").exists()
    assert not (radice / "Speciali" / "Yahoo!.jpg").exists()


# ---- K111: Famoso Collezionista e Grande Stratega ---------------------------------------------------------

def test_le_carte_non_da_costruire_sono_due_speciali_del_database():
    from source.data_base_cards.Database_Speciale import DATABASE_SPECIALI
    assert set(CARTE_NON_DA_COSTRUIRE) == {"Famoso Collezionista", "Grande Stratega"}
    assert all(n in DATABASE_SPECIALI for n in CARTE_NON_DA_COSTRUIRE)


def test_esclusa_dalla_costruzione_legge_oggetti_e_dizionari():
    from source.data_base_cards.Database_Speciale import DATABASE_SPECIALI, crea_carta_da_database
    for nome in CARTE_NON_DA_COSTRUIRE:
        assert esclusa_dalla_costruzione(DATABASE_SPECIALI[nome]) and esclusa_dalla_costruzione(crea_carta_da_database(nome))
    assert not esclusa_dalla_costruzione(DATABASE_SPECIALI["Cecchino"])
    assert not esclusa_dalla_costruzione(crea_carta_da_database("Cecchino"))


@pytest.mark.lento
def test_un_mazzo_non_prende_le_carte_non_da_costruire_neppure_se_la_collezione_le_ha():
    from source.logic.Creatore_Mazzo import CreatoreMazzo
    from source.logic.Creatore_Collezione import CollezioneGiocatore
    from source.data_base_cards.Database_Speciale import DATABASE_SPECIALI, crea_carta_da_database
    squadra = [g for g in (crea_guerriero_da_nome(n) for n in ("Blood Beret", "Ussaro", "Sergente")) if g]
    # una collezione di sole tre Speciali, due delle quali da escludere: senza il filtro entrerebbero tutte e tre
    collezione = CollezioneGiocatore(1)
    for nome in ("Famoso Collezionista", "Grande Stratega", "Onorificenza"):
        collezione.aggiungi_carta(crea_carta_da_database(nome), 3)
    creatore = CreatoreMazzo(collezione)
    random.seed(1)
    scelte = creatore.seleziona_carte_supporto(squadra=squadra, schieramento=[], espansioni_richieste=["Inquisition", "Warzone"],
                                               tipo_carta="speciale", doomtrooper=True, fratellanza=False,
                                               oscura_legione=False, numero_carte=20)
    nomi = {c.nome for c in scelte}
    assert nomi == {"Onorificenza"}


@pytest.mark.parametrize("seme", range(1, 6))
def test_le_collezioni_generate_non_contengono_le_carte_non_da_costruire(seme):
    from source.logic.Creatore_Collezione import creazione_Collezione_Giocatore
    from source.cards.Guerriero import Set_Espansione as SE
    random.seed(seme)
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        collezioni = creazione_Collezione_Giocatore(4, [SE.BASE, SE.INQUISITION, SE.WARZONE], orientamento=True)
    for c in collezioni:
        assert not [x for x in c.carte.get("speciale", []) if x.nome in CARTE_NON_DA_COSTRUIRE]


def test_il_totale_per_tipo_dei_limiti_non_conta_le_carte_non_da_costruire():
    from source.logic.Creatore_Collezione import calcola_numero_carte_assegnabili
    from source.cards.Guerriero import Set_Espansione as SE
    import io, contextlib
    from source.data_base_cards.Database_Speciale import DATABASE_SPECIALI
    with contextlib.redirect_stdout(io.StringIO()):
        limiti = calcola_numero_carte_assegnabili([SE.INQUISITION, SE.WARZONE], 1)
    totale = sum(d["quantita"] for d in DATABASE_SPECIALI.values()
                 if d["set_espansione"] in ("Inquisition", "Warzone") and d["nome"] not in CARTE_NON_DA_COSTRUIRE)
    assert limiti["Speciale"]["max"] == totale
