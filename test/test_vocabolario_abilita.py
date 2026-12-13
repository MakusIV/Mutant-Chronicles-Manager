"""
Il vocabolario di abilità e poteri, che pesa sulla **selezione** invece che sulla
compatibilità.

I due assi sono distinti e leggono campi diversi:

- la **compatibilità** (chi può ricevere la carta) legge `restrizioni_guerriero` e
  `fazioni_permesse` per l'Equipaggiamento, `restrizioni` e `keywords_richieste` per le
  Reliquie — verificati in `test_vocabolario_restrizioni.py`;
- la **selezione** (quanto vale la carta) legge `statistiche`, `modificatori_speciali` e
  `abilita_speciali` per l'Equipaggiamento, `modificatori` e `poteri` per le Reliquie.

Anche qui il confronto è su un vocabolario controllato: il punteggio riconosce i nomi
delle abilità per uguaglianza contro elenchi scritti nel codice. Un nome fuori
vocabolario non solleva errori — l'abilità semplicemente non contribuisce, e la carta
vale meno di quanto dovrebbe. È lo stesso difetto delle restrizioni inerti, spostato
dall'ammissibilità al punteggio.
"""

import collections
import copy
import functools

import pytest

from source.cards.Equipaggiamento import Equipaggiamento
from source.data_base_cards.Database_Equipaggiamento import DATABASE_EQUIPAGGIAMENTO
from source.data_base_cards.Database_Guerriero import GUERRIERI_DATABASE, crea_guerriero_da_nome
from source.data_base_cards.Database_Reliquia import DATABASE_RELIQUIE
from source.logic.Creatore_Mazzo import CreatoreMazzo
from source.logic.vocabolario_potenza import (
    VOCABOLARIO_EQUIPAGGIAMENTO, VOCABOLARIO_GUERRIERO, VOCABOLARIO_RELIQUIA, applica_bonus_abilita,
)


def _vocabolario_del_blocco(vocabolario):
    """
    I nomi che il punteggio riconosce, letti dalla tabella condivisa
    (source/logic/vocabolario_potenza.py) invece che dal codice del metodo.

    Leggerli dalla tabella invece di ricopiarli qui evita che le due liste
    divergano in silenzio: se una regola viene aggiunta o rinominata, il test se
    ne accorge. Prima dell'unificazione in vocabolario_potenza.py questa funzione
    estraeva le stringhe con una regex dal blocco if/elif in Creatore_Mazzo.py;
    ora il vocabolario è dati, non testo sorgente da scansionare.
    """
    return {nome.lower() for regole in vocabolario.values()
            for nomi, _, _ in regole for nome in nomi}


# --------------------------------------------------------------------------
# Equipaggiamento: `abilita_speciali`
# --------------------------------------------------------------------------

# Nomi presenti nel database che il punteggio non riconosce: l'abilità non aggiunge
# nulla alla potenza della carta. Sono 5 voci, e come quelle dei guerrieri (più sotto)
# sono DEBITI DI PESATURA, non abilità ignorate per scelta: anche *Great Grey* («Bombardare») e
# *Jet Pack* («Annulla Bonus Warzone») vanno pesati nella selezione, al pari di C, S, A.
# («Attacca Due Avversari» pesa dal Lotto 3d: ×1.5, provvisorio.)
# `test_ogni_abilita_speciale_e_classificata` tiene l'elenco chiuso: un nome nuovo che nessun
# ramo riconosce fa fallire quel test, e va corretto invece che aggiunto qui.
ABILITA_SENZA_PUNTEGGIO: dict[str, str] = {
    "considerato una fortificazione": (
        "Riclassifica l'oggetto come Fortificazione ai fini del gioco (es. Scudo "
        "Portatile Potenziato); il bonus di potenza è già catturato dal campo "
        "statistiche.armatura, la riclassificazione non ha un impatto autonomo sul punteggio."
    ),
    "fortificazioni raddoppiate contro il bully": (
        "Bauhaus Bully (Inquisition): penalizza il portatore stesso (raddoppia il bonus "
        "fortificazione goduto dall'avversario che si difende da lui), non è un vantaggio "
        "da premiare nel punteggio."
    ),
    "protegge la reliquia": (
        "Reliquiario (Inquisition): protegge un'altra carta (la Reliquia associata) dallo "
        "scarto/distruzione; non esiste un bucket 'protezione' per l'Equipaggiamento "
        "(quello di Reliquia/Fortificazione copre 'protezione punti', non questo caso)."
    ),
    "bombardare": (
        "Great Grey (Warzone): attacco a distanza condizionale (forza in copertura, o "
        "uccide se il bersaglio era già in copertura); non corrisponde a 'uccide "
        "automaticamente' perché l'uccisione non è incondizionata."
    ),
    "annulla bonus warzone": (
        "Jet Pack (Warzone): gli avversari non ricevono i bonus positivi delle WARZONE. Debito di "
        "pesatura (Lotto 3d, decisione dell'utente su M1): il peso dipende dalla presenza delle "
        "Warzone nel gioco, da valutare nei Lotti 5 e 9. Le limitazioni (nessun altro equipaggiamento, "
        "nessun bonus delle fortificazioni) restano come limitazioni."
    ),
}


def _abilita_nei_dati():
    contate = collections.Counter()
    for dati in DATABASE_EQUIPAGGIAMENTO.values():
        for abilita in dati.get("abilita_speciali") or []:
            contate[str(abilita.get("nome", "")).lower().strip()] += 1
    return contate


def test_ogni_abilita_speciale_e_classificata():
    """
    Nessun nome di abilità sfugge alle due liste: o il punteggio lo riconosce, o è
    dichiarato qui come non contribuente, con la ragione scritta.
    """
    riconosciuti = _vocabolario_del_blocco(VOCABOLARIO_EQUIPAGGIAMENTO)
    non_classificate = [
        f"{nome!r} ({quante} abilità)"
        for nome, quante in _abilita_nei_dati().items()
        if nome not in riconosciuti and nome not in ABILITA_SENZA_PUNTEGGIO
    ]
    assert not non_classificate, (
        "abilità speciali il cui nome il punteggio non riconosce e che non sono "
        "dichiarate: la carta vale meno di quanto dovrebbe.\n  "
        + "\n  ".join(sorted(non_classificate))
    )


@pytest.mark.parametrize("nome,causa", sorted(ABILITA_SENZA_PUNTEGGIO.items()))
def test_le_abilita_senza_punteggio_sono_ancora_tali(nome, causa):
    """Sentinella: quando un nome viene allineato, questo test lo segnala."""
    riconosciuti = _vocabolario_del_blocco(VOCABOLARIO_EQUIPAGGIAMENTO)
    assert nome not in riconosciuti, (
        f"«{nome}» è ora riconosciuto ({causa}). Toglilo da ABILITA_SENZA_PUNTEGGIO.")
    assert nome in _abilita_nei_dati(), (
        f"«{nome}» non compare più nel database. Toglilo da ABILITA_SENZA_PUNTEGGIO.")


def test_nessuna_stringa_del_vocabolario_porta_maiuscole():
    """
    Il confronto avviene contro il nome dell'abilità **già abbassato a minuscolo**
    (vedi `applica_bonus_abilita` in vocabolario_potenza.py): una stringa del
    vocabolario con una maiuscola non potrebbe mai corrispondere, e la regola che
    la contiene sarebbe scritta ma irraggiungibile. Erano 19 stringhe in quattro
    blocchi — `"Incrementa Azioni"`, `"Attacca sempre per primo"`, `"Immune alle
    ferite durante il combattimento"` fra le altre — e valevano da sole 4 delle 12
    abilità senza punteggio, prima che venissero corrette.
    """
    from source.logic.vocabolario_potenza import (
        VOCABOLARIO_GUERRIERO, VOCABOLARIO_EQUIPAGGIAMENTO, VOCABOLARIO_FORTIFICAZIONE,
        VOCABOLARIO_RELIQUIA, VOCABOLARIO_WARZONE,
    )

    sospette = []
    tabelle = [
        ("Guerriero", VOCABOLARIO_GUERRIERO),
        ("Equipaggiamento", VOCABOLARIO_EQUIPAGGIAMENTO),
        ("Fortificazione", VOCABOLARIO_FORTIFICAZIONE),
        ("Reliquia", VOCABOLARIO_RELIQUIA),
        ("Warzone", VOCABOLARIO_WARZONE),
    ]
    for etichetta, vocabolario in tabelle:
        for tipo, regole in vocabolario.items():
            for nomi, _, _ in regole:
                for stringa in nomi:
                    if any(carattere.isupper() for carattere in stringa):
                        sospette.append(f"{etichetta}[{tipo!r}]: {stringa!r}")

    assert not sospette, (
        "stringhe del vocabolario che il confronto in minuscolo non può raggiungere:\n  "
        + "\n  ".join(sospette))


# --------------------------------------------------------------------------
# Reliquia: `poteri`
# --------------------------------------------------------------------------

POTERI_SENZA_PUNTEGGIO: dict[str, str] = {}


def _poteri_nei_dati():
    contate = collections.Counter()
    for dati in DATABASE_RELIQUIE.values():
        for potere in dati.get("poteri") or []:
            contate[str(potere.get("nome", "")).lower().strip()] += 1
    return contate


def test_ogni_potere_di_reliquia_e_classificato():
    riconosciuti = _vocabolario_del_blocco(VOCABOLARIO_RELIQUIA)
    non_classificati = [
        f"{nome!r} ({quante} poteri)"
        for nome, quante in _poteri_nei_dati().items()
        if nome not in riconosciuti and nome not in POTERI_SENZA_PUNTEGGIO
    ]
    assert not non_classificati, (
        "poteri il cui nome il punteggio non riconosce e che non sono dichiarati:\n  "
        + "\n  ".join(sorted(non_classificati))
    )


@pytest.mark.parametrize("nome,causa", sorted(POTERI_SENZA_PUNTEGGIO.items()))
def test_i_poteri_senza_punteggio_sono_ancora_tali(nome, causa):
    riconosciuti = _vocabolario_del_blocco(VOCABOLARIO_RELIQUIA)
    assert nome not in riconosciuti, (
        f"«{nome}» è ora riconosciuto ({causa}). Toglilo da POTERI_SENZA_PUNTEGGIO.")
    assert nome in _poteri_nei_dati(), (
        f"«{nome}» non compare più nel database. Toglilo da POTERI_SENZA_PUNTEGGIO.")


# --------------------------------------------------------------------------
# Le convenzioni sulle statistiche
# --------------------------------------------------------------------------


@pytest.mark.parametrize("statistica,attesa", [
    # I due database usano convenzioni diverse: sigle per le Reliquie, nomi estesi per
    # l'Equipaggiamento. Entrambe devono essere riconosciute, altrimenti i modificatori
    # di un'intera tipologia smetterebbero di pesare senza che nulla lo segnali.
    ("C", True), ("S", True), ("A", True),
    ("combattimento", True), ("sparare", True), ("armatura", True),
    ("multiple: S, A, V", True),
    ("combattimento dell'avversario", True),
    # Il Valore non è una statistica di combattimento: resta fuori dal punteggio.
    ("V", False), ("valore", False),
])
def test_le_due_convenzioni_sulle_statistiche_sono_riconosciute(statistica, attesa):
    from source.logic.Creatore_Mazzo import statistica_di_combattimento

    assert statistica_di_combattimento(statistica) is attesa


def test_i_modificatori_delle_reliquie_usano_le_sigle():
    """Il presupposto del test qui sopra, verificato sui dati veri."""
    from source.logic.Creatore_Mazzo import statistica_di_combattimento

    ignorati = []
    for nome_carta, dati in DATABASE_RELIQUIE.items():
        for modificatore in dati.get("modificatori") or []:
            statistica = str(modificatore.get("statistica") or "")
            if statistica and not statistica_di_combattimento(statistica):
                ignorati.append(f"{nome_carta}: {statistica!r}")

    # Il Valore è escluso per scelta, quindi qui restano solo le statistiche su cui il
    # punteggio *dovrebbe* pesare.
    inattesi = [voce for voce in ignorati if not voce.rstrip("'").endswith("V")]
    assert not inattesi, (
        f"modificatori di Reliquia su statistiche non riconosciute: {inattesi}")


# --------------------------------------------------------------------------
# Campi letti ma privi di dati
# --------------------------------------------------------------------------


def test_requisiti_speciali_delle_reliquie_resta_vuoto():
    """
    `requisiti_speciali` è letto da `puo_essere_associata_a_guerriero` ma nessuna
    Reliquia lo popola: è codice pronto per dati che non esistono. Il test lo fissa
    perché, se un giorno il campo venisse riempito, la sua logica vada verificata —
    oggi non è esercitata da nulla.
    """
    popolati = {nome for nome, dati in DATABASE_RELIQUIE.items()
                if dati.get("requisiti_speciali")}
    assert not popolati, (
        "queste Reliquie ora dichiarano `requisiti_speciali`, la cui logica non è mai "
        f"stata esercitata: {sorted(popolati)}")


# --------------------------------------------------------------------------
# Guerriero: `abilita` (Lotto 3b)
# --------------------------------------------------------------------------

# DEBITI DI PESATURA, non «abilità ignorate». Richiesta dell'utente (13/12/2026): le
# caratteristiche delle carte che non sono C, S, A (permessi, effetti di gruppo, abilità non
# registrate) devono essere considerate e pesate nella selezione delle carte al pari della
# potenza. Questo elenco è l'INVENTARIO di quei debiti nei dati di oggi: un'abilità vi compare se,
# misurata sulla potenza vera del guerriero (`calcola_potenza_guerriero` con e senza l'abilità),
# non la cambia. Le cause sono due: il nome non è nel vocabolario dei guerrieri, oppure il
# moltiplicatore c'è ma agisce su una base 0 (C, S, A = 0: Leader Corporativi, Apostoli, ...) e
# quindi non pesa nulla. Ogni voce porta il lotto che la chiude, o «da decidere».
#
# NON ci sono qui le abilità che il database non registra affatto (K78: Sundancer Callistoniano,
# Necromagus Supremo, Eaonian Justifier, ...): non esistono nei dati, quindi non c'è nulla da
# misurare. Si aggiungono con il lotto che le registra (10), e solo allora entrano nell'elenco
# se non pesano.
#
# Non si aggiunge un moltiplicatore per far tornare il test: si chiude il debito nel lotto indicato
# e si toglie la voce; il test sentinella la segnala appena la voce pesa.
# Chiave: (carta, nome dell'abilità) come nel database.
CAUSA_BASE_ZERO = "da decidere (Lotto 10/11): moltiplicatore su base 0 (C,S,A = 0)"

ABILITA_GUERRIERI_SENZA_PUNTEGGIO: dict[tuple[str, str], str] = {
    # Nota: il Carro Armato Grizzly («Immune agli effetti dell'Oscura Simmetria», K8) è stato rinominato
    # nel Lotto 3b e pesa; è candidato a una nuova revisione del nome nel Lotto 8 (immunità minore/completa).
    ("Laura Vestale Benedetta", "Immunita"):
        "Lotto 8: nome e contenuto delle immunità (K52); l'immunità è delle Valkirie, non sua",
    ("L'Arcinquisitore Nikodemus", "Immunita"):
        "Lotto 8: nome e contenuto delle immunità (K53); immunità completa",
    ("Cardinale Durand", "Immunita"):
        "Lotto 8 (K51): la carta non dà immunità, la toglie; l'abilità va riscritta, non rinominata",
    ("Valpurgius", "Assegna Carte"):
        "Lotto 9 (K73): permesso sui Doni di un Apostolo non modellato; nome da decidere",
    ("Alakhai Il Furbo", "Assegna Carte"):
        "Lotto 9 (K73): riceve i Doni di ogni Apostolo, non modellato",
    ("Billy", "Riceve Doni Apostoli"):
        "Lotto 9 (K67, K73): tipo «Dono degli Apostoli», letto da Oscura_Simmetria.py, non pesa nella potenza",
    ("Cacciatore Oscuro", "Ataccabile solo dalla Fratellanza"):
        "Lotto 10 (K78): abilità da riscrivere (il -3 in A non è registrato)",
    ("Semai-Signore dell'Odio", "Combattimento tra Doomtrooper"):
        "Lotto 10 (K68): effetto degli Apostoli non modellato",
    ("Cardinale Dominic", "Modifica Azione"):
        "Lotto 12 (K54, rinviata dal Lotto 3, da confermare): obbligo di scegliere l'avversario, non un bonus",
    ("Lane Chung", "Modifica Azione"):
        "Lotto 12 (5.3): obbligo di annuncio dell'attacco",
    ("Pam Afton", "Sinergia con Lane Chung"):
        "Lotto 12 (5.3): legame fra due carte, senza voce nel catalogo",
    ("L'Innominabile", "Uccisione Automatica dei Feriti"):
        "Lotto 12 (5.3): Non-Combattente a potenza 0, il valore sta nell'effetto",
    ("Cavalleria Leggera Wolfbane", "Decrementa caratteristiche"):
        "da decidere (K31): il malus è sugli avversari, rinominarla «Aumenta caratteristica» lo nasconderebbe",
    ("Nicholai", "Lancia Incantesimi di Combattimento Personale"):
        "da decidere: nome fuori catalogo (K47/K50 trattano solo la keyword)",
    # Il nome è nel vocabolario, ma il guerriero ha C, S, A = 0: il moltiplicatore agisce su 0.
    ("Il Diciannovesimo Executive", "Converte azioni in azioni d'attacco"):
        CAUSA_BASE_ZERO,
    ("Maresciallo di Campo Johnstone", "Converte azioni in azioni d'attacco"):
        CAUSA_BASE_ZERO,
    ("Lord Nozaki", "Converte azioni in azioni d'attacco"):
        CAUSA_BASE_ZERO,
    ("Charles W. Colding", "Converte azioni in azioni d'attacco"):
        CAUSA_BASE_ZERO,
    ("Generale Costance Romanov", "Converte azioni in azioni d'attacco"):
        CAUSA_BASE_ZERO,
    ("Algeroth-Apostolo della Guerra", "Assegna Carta"):
        CAUSA_BASE_ZERO,
    ("Algeroth-Apostolo della Guerra", "Scarta Carta"):
        CAUSA_BASE_ZERO,
    ("Demnogonis il Corruttore", "Scarta Carta"):
        CAUSA_BASE_ZERO,
    ("Ilian-Signora del Vuoto", "Annulla Immunita dell'Oscura Simmetria"):
        CAUSA_BASE_ZERO,
    ("Ilian-Signora del Vuoto", "Assegna Carta"):
        CAUSA_BASE_ZERO,
    ("Muawijhe-Signore dei Sogni", "Permette ai guerrieri di attaccare per primi"):
        CAUSA_BASE_ZERO,
    ("Golgotha-Signora Della Simmetria", "Lancia Arte e/o Incantesimo dell'Arte"):
        CAUSA_BASE_ZERO,
    ("Spirito Di Nathaniel", "Lancia Arte e/o Incantesimo dell'Arte"):
        CAUSA_BASE_ZERO,
}


def _potenza_guerriero(guerriero, abilita):
    """La potenza che il progetto dà al guerriero, con le sole `abilita` indicate."""
    copia = copy.copy(guerriero)
    copia.abilita = abilita
    creatore = CreatoreMazzo.__new__(CreatoreMazzo)
    creatore.potenze_calcolate = {"Guerriero": {}}
    return creatore.calcola_potenza_guerriero(copia)


@functools.lru_cache(maxsize=None)
def _abilita_dei_guerrieri():
    """(carta, indice, tipo, nome, pesa): `pesa` è vero se l'abilità, da sola, cambia la potenza vera."""
    righe = []
    for carta in GUERRIERI_DATABASE:
        guerriero = crea_guerriero_da_nome(carta)
        senza = _potenza_guerriero(guerriero, [])
        for i, abilita in enumerate(guerriero.abilita):
            pesa = abs(_potenza_guerriero(guerriero, [abilita]) - senza) > 1e-9
            righe.append((carta, i, abilita.tipo, abilita.nome, pesa))
    return tuple(righe)


def _pesa(vocabolario, tipo, nome):
    return applica_bonus_abilita(1.0, str(tipo), str(nome), vocabolario) != 1.0


def test_ogni_abilita_dei_guerrieri_e_classificata():
    """Cambia la potenza vera del guerriero (col suo tipo, su base non nulla), oppure è un debito dichiarato."""
    fuori = [f"{carta} [{i}] tipo {tipo!r} nome {nome!r}"
             for carta, i, tipo, nome, pesa in _abilita_dei_guerrieri()
             if not pesa and (carta, nome) not in ABILITA_GUERRIERI_SENZA_PUNTEGGIO]
    assert not fuori, ("abilità dei guerrieri che non pesano e non sono dichiarate fra i debiti di pesatura:\n  "
                       + "\n  ".join(fuori))


@pytest.mark.parametrize("chiave,causa", sorted(ABILITA_GUERRIERI_SENZA_PUNTEGGIO.items()))
def test_i_debiti_di_pesatura_dei_guerrieri_sono_ancora_tali(chiave, causa):
    """Sentinella: quando un debito si chiude (il nome pesa, o l'abilità sparisce) la voce va tolta."""
    carta, nome = chiave
    presenti = [pesa for c, _, _, n, pesa in _abilita_dei_guerrieri() if c == carta and n == nome]
    assert presenti, f"{carta}: «{nome}» non compare più nel database. Togli la voce ({causa})."
    assert not any(presenti), (
        f"{carta}: «{nome}» ora pesa nella potenza. Togli la voce dall'elenco ({causa}).")


# --------------------------------------------------------------------------
# Ogni abilità pesa con il PROPRIO tipo (5.1.15)
# --------------------------------------------------------------------------


def test_ogni_abilita_degli_equipaggiamenti_pesa_con_il_proprio_tipo():
    """
    `test_ogni_abilita_speciale_e_classificata` confronta solo il NOME, sotto qualunque tipo: non vede
    un nome riconosciuto sotto un altro tipo (23 abilità prima del Lotto 3: «Modifica Azione» come
    Modificatore, «Guarisce Guerriero» come Azione, ...), che invece non pesava.
    """
    fuori = []
    for carta, dati in DATABASE_EQUIPAGGIAMENTO.items():
        for i, a in enumerate(dati.get("abilita_speciali") or []):
            nome = str(a.get("nome", "")).lower().strip()
            if nome not in ABILITA_SENZA_PUNTEGGIO and not _pesa(VOCABOLARIO_EQUIPAGGIAMENTO, a.get("tipo_attivazione", ""), nome):
                fuori.append(f"{carta} [{i}] tipo {a.get('tipo_attivazione')!r} nome {a.get('nome')!r}")
    assert not fuori, "abilità che non pesano con il proprio tipo:\n  " + "\n  ".join(fuori)


def test_ogni_potere_delle_reliquie_pesa_con_il_proprio_tipo():
    fuori = []
    for carta, dati in DATABASE_RELIQUIE.items():
        for i, p in enumerate(dati.get("poteri") or []):
            nome = str(p.get("nome", "")).lower().strip()
            if nome not in POTERI_SENZA_PUNTEGGIO and not _pesa(VOCABOLARIO_RELIQUIA, p.get("tipo_potere", ""), nome):
                fuori.append(f"{carta} [{i}] tipo {p.get('tipo_potere')!r} nome {p.get('nome')!r}")
    assert not fuori, "poteri che non pesano con il proprio tipo:\n  " + "\n  ".join(fuori)


# --------------------------------------------------------------------------
# Le sei carte del Lotto 3d (rilievo M1): moltiplicatore atteso sulla potenza VERA
# --------------------------------------------------------------------------

def _potenza_equipaggiamento(carta, con_abilita=True):
    dati = copy.deepcopy(DATABASE_EQUIPAGGIAMENTO[carta])
    if not con_abilita:
        dati["abilita_speciali"] = []
    creatore = CreatoreMazzo.__new__(CreatoreMazzo)
    creatore.potenze_calcolate = {"Equipaggiamento": {}}
    return creatore.calcola_potenza_equipaggiamento(Equipaggiamento.from_dict(dati))


# carta -> (nome canonico, tipo, moltiplicatore atteso). Il 1.5 di «Attacca Due Avversari» è
# PROVVISORIO (valore del coordinatore, non fissato dall'utente).
LOTTO_3D = {
    "Icarus": ("Scarta Carta", "Carte", 1.3),
    "Furga 750": ("Attacca Sempre Per Primo", "Azioni", 1.3),
    "AG-17 Panzer_Knacker": ("Attacca Due Avversari", "Azioni", 1.5),
    "Rattlesnake": ("Attacca Due Avversari", "Azioni", 1.5),
    "Il Cannone Automatico Nimrod": ("Attacca Due Avversari", "Azioni", 1.5),
    "Jet Pack": ("Annulla Bonus Warzone", "Azioni", 1.0),
}


@pytest.mark.parametrize("carta", sorted(LOTTO_3D))
def test_le_sei_carte_del_lotto_3d_pesano_come_deciso(carta):
    nome, tipo, moltiplicatore = LOTTO_3D[carta]
    abilita = DATABASE_EQUIPAGGIAMENTO[carta]["abilita_speciali"]
    assert len(abilita) == 1
    assert (abilita[0]["nome"], abilita[0]["tipo_attivazione"]) == (nome, tipo)
    senza = _potenza_equipaggiamento(carta, con_abilita=False)
    assert senza > 0
    assert _potenza_equipaggiamento(carta) == pytest.approx(senza * moltiplicatore)


def test_nimrod_mk_i_non_e_il_cannone_automatico_nimrod():
    """Due carte diverse (la tabella dell'utente le fondeva): l'MK I ha un bonus incrementale in S, non
    «Attacca Due Avversari». Non si tocca: candidata del Lotto 6 (bonus condizionati/incrementali)."""
    mk1 = DATABASE_EQUIPAGGIAMENTO["Nimrod MK I"]
    assert mk1["abilita_speciali"] == []
    assert "incrementa con costo" in mk1["modificatori_speciali"][0]["condizione"]
    assert mk1["set_espansione"] != DATABASE_EQUIPAGGIAMENTO["Il Cannone Automatico Nimrod"]["set_espansione"]


def test_icarus_scarta_a_costo_tre_e_mantiene_il_divieto_di_altre_armi():
    a = DATABASE_EQUIPAGGIAMENTO["Icarus"]["abilita_speciali"][0]
    assert a["costo_attivazione"] == 3
    assert "scartare" in a["descrizione"] and "Fortificazione o VEICOLO" in a["descrizione"]
    assert "Non si possono usare altre Armi" in a["limitazioni"]
    assert "Quando utilizzi l'Icarus non si possono usare altre Armi" in DATABASE_EQUIPAGGIAMENTO["Icarus"]["requisiti"]


def test_attacca_due_avversari_e_nel_vocabolario_degli_equipaggiamenti():
    assert "attacca due avversari" in _vocabolario_del_blocco(VOCABOLARIO_EQUIPAGGIAMENTO)
    assert applica_bonus_abilita(1.0, "Azioni", "Attacca Due Avversari", VOCABOLARIO_EQUIPAGGIAMENTO) == 1.5
    # il tipo e' quello della carta: sotto «Azione» (singolare) non pesa
    assert applica_bonus_abilita(1.0, "Azione", "Attacca Due Avversari", VOCABOLARIO_EQUIPAGGIAMENTO) == 1.0


# --------------------------------------------------------------------------
# Confronto normalizzato dei nomi (5.1.10, Lotto 3a)
# --------------------------------------------------------------------------

_VOC_PROVA = {"azioni": [(("converte azioni in azioni d'attacco",), 1.3, "esatto")],
              "arte": [(("lancia arte e/o incantesimo dell'arte specifica",), 1.2, "esatto")]}


@pytest.mark.parametrize("tipo,nome", [
    ("azioni", "Converte Azioni in Azioni d'Attacco"),          # maiuscole
    ("azioni", "converte azioni in azioni di attacco"),         # «di attacco»
    ("azioni", "converte  azioni in azioni d'attacco"),         # spazio doppio
    ("azioni", " converte azioni in azioni d’attacco "),   # apostrofo tipografico, spazi ai bordi
    ("Azioni", "converte azioni in azioni d'attacco"),          # maiuscole nel tipo
    ("azioni", "converte azioni in azioni d\u2018attacco"),    # altri apostrofi: ‘ ` ´
    ("azioni", "converte azioni in azioni d`attacco"),
    ("azioni", "converte azioni in azioni d\u00b4attacco"),
    ("arte", "Lancia Arte e/o Incantesimo dell'Arte  specifica"),   # il caso del Mortificator
])
def test_il_confronto_dei_nomi_e_normalizzato(tipo, nome):
    from source.logic.vocabolario_potenza import applica_bonus_abilita
    assert applica_bonus_abilita(1.0, tipo, nome, _VOC_PROVA) != 1.0


def test_la_normalizzazione_non_confonde_nomi_diversi():
    from source.logic.vocabolario_potenza import applica_bonus_abilita
    assert applica_bonus_abilita(1.0, "azioni", "converte azioni", _VOC_PROVA) == 1.0
    assert applica_bonus_abilita(1.0, "arte", "lancia arte", _VOC_PROVA) == 1.0
    assert applica_bonus_abilita(1.0, "arte", "lancia arte e/o incantesimo dell'arte", _VOC_PROVA) == 1.0


def test_il_tipo_non_viene_cercato_altrove():
    """Un nome noto sotto un altro tipo non pesa: il tipo sbagliato si corregge nel database (5.1.15)."""
    from source.logic.vocabolario_potenza import applica_bonus_abilita
    assert applica_bonus_abilita(1.0, "modificatore", "converte azioni in azioni d'attacco", _VOC_PROVA) == 1.0


def test_il_vocabolario_e_scritto_in_forma_normalizzata():
    """Una stringa che non coincide con la propria forma normalizzata (maiuscole, spazi doppi,
    «di attacco») funzionerebbe solo grazie alla normalizzazione: meglio scriverla com'è."""
    from source.logic import vocabolario_potenza as V
    storte = [f"{et}[{tipo!r}]: {s!r}"
              for et, voc in (("Guerriero", V.VOCABOLARIO_GUERRIERO), ("Equipaggiamento", V.VOCABOLARIO_EQUIPAGGIAMENTO),
                              ("Fortificazione", V.VOCABOLARIO_FORTIFICAZIONE), ("Reliquia", V.VOCABOLARIO_RELIQUIA),
                              ("Warzone", V.VOCABOLARIO_WARZONE))
              for tipo, regole in voc.items() for nomi, _, _ in regole for s in nomi
              if V.normalizza_nome(s) != s]
    assert not storte, "stringhe del vocabolario non in forma normalizzata:\n  " + "\n  ".join(storte)


def test_la_normalizzazione_vale_anche_per_la_tabella():
    from source.logic.vocabolario_potenza import applica_bonus_abilita
    tabella = {"azioni": [(("Converte  Azioni in Azioni di Attacco",), 1.3, "esatto"),
                          (("Immune alla Cecità",), 1.2, "sottostringa")]}
    assert applica_bonus_abilita(1.0, "azioni", "converte azioni in azioni d'attacco", tabella) == pytest.approx(1.3)
    assert applica_bonus_abilita(1.0, "azioni", "immune alla cecità totale", tabella) == pytest.approx(1.2)
    # lettera accentata scritta in forma scomposta (a + accento): stessa parola
    assert applica_bonus_abilita(1.0, "azioni", "immune alla cecita\u0300 totale", tabella) == pytest.approx(1.2)


def test_i_guerrieri_che_guariscono_un_altro_guerriero_pesano_come_gli_equipaggiamenti():
    """«Guarisce guerriero» (Medico da Campo) vale ×1,3, come per gli Equipaggiamenti."""
    from source.logic.vocabolario_potenza import applica_bonus_abilita, VOCABOLARIO_GUERRIERO
    assert applica_bonus_abilita(1.0, "guarigione", "Guarisce guerriero", VOCABOLARIO_GUERRIERO) == pytest.approx(1.3)
    assert applica_bonus_abilita(1.0, "guarigione", "Guarisce se stesso", VOCABOLARIO_GUERRIERO) == pytest.approx(1.3)
