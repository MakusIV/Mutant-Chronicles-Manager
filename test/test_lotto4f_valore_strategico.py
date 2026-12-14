"""
Lotto 4f (5.1.19): `valore_strategico` e `fondamentale` pesano la carta di supporto in OGNI ramo.

Prima del lotto il fattore (1 + 0,4 * valore_strategico, oppure x100 se fondamentale) entrava solo nei rami
Doomtrooper, Fratellanza e Dono dell'Oscura Legione / Apostolo orientato. Le carte che non passavano da un ramo
(Generiche, senza fazione, dell'Oscura Legione fuori dai Doni) restavano a x1 qualunque fosse il valore.

Ogni test mette a confronto DUE carte clonate da una carta vera, che differiscono per un solo campo: cosi' il confronto
misura il peso del campo e non quello della potenza o della compatibilita'. La carta che deve restare in coda e'
inserita PER PRIMA: a parita' di punteggio l'ordinamento e' stabile e vincerebbe lei, quindi un ramo che ignora il campo
fa fallire il test invece di passare per caso.
"""
import copy
import importlib
import io
import contextlib
import random

import pytest

from source.data_base_cards.Database_Guerriero import crea_guerriero_da_nome
from source.logic.Creatore_Collezione import CollezioneGiocatore
from source.logic.Creatore_Mazzo import CreatoreMazzo

ESPANSIONI = ["Base", "Inquisition", "Warzone", "Mortificator", "Golgotha"]


def _mod(nome):
    return importlib.import_module(f"source.data_base_cards.Database_{nome}")


def _clone(db, modello, nome, **campi):
    dati = copy.deepcopy(db[modello])
    dati.update(nome=nome, **campi)
    return dati


def _prima_in_classifica(carte, squadra, tipo_carta, **orientamento):
    """Nome della carta che `seleziona_carte_supporto` mette per prima, con `numero_carte=1`."""
    collezione = CollezioneGiocatore(1)
    for carta in carte:
        collezione.aggiungi_carta(carta, 3)
    parametri = dict(doomtrooper=False, fratellanza=False, oscura_legione=False)
    parametri.update(orientamento)
    random.seed(7)
    with contextlib.redirect_stdout(io.StringIO()):
        scelte = CreatoreMazzo(collezione).seleziona_carte_supporto(
            squadra=squadra, schieramento=[], espansioni_richieste=ESPANSIONI,
            tipo_carta=tipo_carta, numero_carte=1, **parametri)
    assert len(scelte) == 1, "il presupposto non regge: nessuna carta selezionata"
    return scelte[0].nome


def _speciali(*varianti):
    """Speciali clonate da «Ingannato» (Generica, nessuna restrizione): ogni variante e' (nome, campi)."""
    from source.cards.Speciale import Speciale
    db = _mod("Speciale").DATABASE_SPECIALI
    return [Speciale.from_dict(_clone(db, "Ingannato", nome, **campi)) for nome, campi in varianti]


def _guerrieri(*nomi):
    g = [crea_guerriero_da_nome(n) for n in nomi]
    assert all(g), nomi
    return g


# -- rami che prima ignoravano i campi --------------------------------------------------------------------------

def test_generica_valore_strategico_alto_precede_quella_a_valore_basso():
    carte = _speciali(("Bassa", dict(valore_strategico=1)), ("Alta", dict(valore_strategico=10)))
    assert _prima_in_classifica(carte, _guerrieri("Blood Beret"), "speciale", doomtrooper=True) == "Alta"


def test_senza_fazione_fondamentale_precede_quella_con_valore_strategico_massimo():
    """Come il *Guanto dell'Esorcista*: fazioni_permesse vuoto e fondamentale. x100 contro x5."""
    carte = _speciali(("Strategica", dict(valore_strategico=10)),
                      ("Fondamentale", dict(fazioni_permesse=[], fondamentale=True, valore_strategico=1)))
    assert _prima_in_classifica(carte, _guerrieri("Blood Beret"), "speciale", doomtrooper=True) == "Fondamentale"


def test_oscura_legione_fuori_dai_doni_pesa_il_valore_strategico_e_il_fondamentale():
    """Nel mazzo dell'Oscura Legione una Speciale OL non e' un Dono: il ramo non la raggiungeva."""
    squadra = _guerrieri("Necromutante")
    carte = _speciali(("OL_bassa", dict(fazioni_permesse=["Oscura Legione"], valore_strategico=1)),
                      ("OL_alta", dict(fazioni_permesse=["Oscura Legione"], valore_strategico=10)))
    assert _prima_in_classifica(carte, squadra, "speciale", oscura_legione=True) == "OL_alta"
    carte = _speciali(("OL_strategica", dict(fazioni_permesse=["Oscura Legione"], valore_strategico=10)),
                      ("OL_fondamentale", dict(fazioni_permesse=["Oscura Legione"], fondamentale=True, valore_strategico=1)))
    assert _prima_in_classifica(carte, squadra, "speciale", oscura_legione=True) == "OL_fondamentale"


# -- il fattore entra UNA volta sola, e con il suo peso, nei rami che lo leggevano gia' --------------------------

def test_fattore_una_volta_sola_nel_ramo_orientato():
    """Capitol orientato: x10 * (1 + 0,4*2) = 18 contro Bauhaus non orientato: x4 * (1 + 0,4*10) = 20.
    Se il fattore entrasse due volte (nel ramo e di nuovo in coda) la prima passerebbe a 32,4."""
    squadra = _guerrieri("Fanteria", "Ussaro")  # Capitol, Bauhaus
    carte = _speciali(("Orientata", dict(fazioni_permesse=["Capitol"], valore_strategico=2)),
                      ("NonOrientata", dict(fazioni_permesse=["Bauhaus"], valore_strategico=10)))
    assert _prima_in_classifica(carte, squadra, "speciale", doomtrooper=True,
                                orientamento_doomtrooper=["Capitol"]) == "NonOrientata"


def test_fattore_resta_nel_ramo_doomtrooper():
    """Bauhaus non orientata vs=10: x4 * 5 = 20, contro una Generica vs=10: x5. Se il fattore valesse solo per le
    carte fuori dai rami, la prima scenderebbe a x4 e passerebbe dietro."""
    squadra = _guerrieri("Fanteria", "Ussaro")
    carte = _speciali(("Generica", dict(valore_strategico=10)),
                      ("Bauhaus", dict(fazioni_permesse=["Bauhaus"], valore_strategico=10)))
    assert _prima_in_classifica(carte, squadra, "speciale", doomtrooper=True,
                                orientamento_doomtrooper=["Capitol"]) == "Bauhaus"


def test_fondamentale_precede_il_valore_strategico_massimo():
    """Fondamentale = x100 (e non 1 + 0,4 * valore): una generica fondamentale precede una generica a valore 10 (x5),
    anche quando la fondamentale e' inserita dopo."""
    carte = _speciali(("Generica_vs10", dict(valore_strategico=10)),
                      ("Generica_fond", dict(fondamentale=True, valore_strategico=10)))
    assert _prima_in_classifica(carte, _guerrieri("Blood Beret"), "speciale", doomtrooper=True) == "Generica_fond"


# -- l'orientamento scelto non viene scavalcato dal fattore (opzione B) -----------------------------------------

def test_arte_di_disciplina_non_scelta_non_scavalca_quella_scelta():
    """Orientamento Arte = Mentale. Una Arte fondamentale (x100) di un'altra disciplina non deve passare avanti
    a una Arte non fondamentale della disciplina scelta (x10 * 1,4): sarebbe l'orientamento ignorato."""
    from source.cards.Arte import Arte
    db = _mod("Arte").CARTE_ARTE_DATABASE
    carte = [Arte.from_dict(_clone(db, "Volare", "Fuori", disciplina="Esorcismo", fondamentale=True, valore_strategico=10)),
             Arte.from_dict(_clone(db, "Volare", "Scelta", disciplina="Mentale", fondamentale=False, valore_strategico=1))]
    assert _prima_in_classifica(carte, _guerrieri("Mistico"), "arte", fratellanza=True,
                                orientamento_arte=["Mentale"]) == "Scelta"


def test_dono_di_apostolo_non_scelto_non_scavalca_quello_scelto():
    """Orientamento Algeroth: il Dono fondamentale di Semai (x100 se non fosse fuori orientamento) non scavalca quello
    di Algeroth con valore strategico 10 (x10 * 5 = 50). Lo «Scelto» ha vs=10: con vs=1 (x14) non avrebbe misurato
    che conserva il fattore (revisione del 4f, mutazioni R17-R19)."""
    from source.cards.Oscura_Simmetria import Oscura_Simmetria
    db = _mod("Oscura_Simmetria").DATABASE_OSCURA_SIMMETRIA
    sq = _guerrieri("Necromutante", "Legionario di Semai")  # Seguaci di Algeroth e di Semai
    carte = [Oscura_Simmetria.from_dict(_clone(db, "Apertura Dimensionale", "Fuori", apostolo_padre="Semai", restrizioni=["Solo Seguaci di Semai"],
                                               keywords=["Seguace di Semai"], fondamentale=True, valore_strategico=10)),
             Oscura_Simmetria.from_dict(_clone(db, "Apertura Dimensionale", "Scelto", apostolo_padre="Algeroth", restrizioni=["Solo Seguaci di Algeroth"],
                                               keywords=["Seguace di Algeroth"], fondamentale=False, valore_strategico=10))]
    assert _prima_in_classifica(carte, sq, "oscura_simmetria", oscura_legione=True,
                                orientamento_apostolo=["Algeroth"]) == "Scelto"


def test_carta_oscura_legione_senza_apostolo_non_e_fuori_orientamento():
    """Con un orientamento Apostolo una carta OL che non appartiene a nessun Apostolo (come *Ammaliatrice*)
    non e' esclusa dall'orientamento: il suo fondamentale conta."""
    squadra = _guerrieri("Necromutante")
    carte = _speciali(("OL_strategica", dict(fazioni_permesse=["Oscura Legione"], valore_strategico=10)),
                      ("OL_fondamentale", dict(fazioni_permesse=["Oscura Legione"], fondamentale=True, valore_strategico=1)))
    assert _prima_in_classifica(carte, squadra, "speciale", oscura_legione=True,
                                orientamento_apostolo=["Algeroth"]) == "OL_fondamentale"
