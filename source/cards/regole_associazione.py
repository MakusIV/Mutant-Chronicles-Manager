"""
regole_associazione.py

Vocabolario condiviso delle stringhe di restrizione carta-guerriero.

Sei classi (Speciale, Equipaggiamento, Fortificazione, Missione, Reliquia, Warzone)
valutavano le stesse stringhe di restrizione ("Solo Doomtrooper", "Solo Mercenari",
...) con una propria catena if/elif copiata a mano, quasi identica ma non condivisa.
La prova che questo produce bug reali, non solo il rischio: la correzione dell'ordine
tra "Solo Mercenari o Eretici" e "Solo Mercenari" (di cui il primo è prefisso) per la
carta "Furga 750" è dovuta essere ri-applicata sapendo a memoria quali delle altre
classi avevano già l'ordine giusto.

Ogni classe resta responsabile del proprio campo (`restrizioni`,
`restrizioni_guerriero`, campi annidati sotto `self.restrizioni`) e della propria
chiave di ritorno (`puo_assegnare`/`puo_lanciare`) — questo modulo valuta solo il
contenuto delle stringhe di restrizione contro un guerriero, tutto il resto (controllo
fazioni_permesse, stato in gioco, blocchi di corporazione propri di una sola classe)
resta locale a ciascuna classe.

Arte.py e Oscura_Simmetria.py non usano questo modulo: la loro logica è
strutturalmente diversa (disciplina/abilità per Arte, controlli diretti per
membership per Oscura Simmetria), non una catena elif su stringhe di restrizione.
"""

from typing import Any, Dict, List, Optional, Tuple

from source.cards.Guerriero import (
    Fazione, TipoGuerriero, DOOMTROOPER, vale_come_doomtrooper, ApostoloOscuraSimmetria)

APOSTOLI = tuple(a.value for a in ApostoloOscuraSimmetria if a.value)


SEGUACE_DI_TUTTI_GLI_APOSTOLI = "Seguace di tutti gli Apostoli"

# Keyword di gruppo che una carta puo' richiedere con la forma «Solo <keyword>» (K59, K80, Icarus,
# K137): il guerriero deve portare la keyword, scritta al singolare come sta nel database
# («Solo Tutore», non «Solo Tutori»). Elenco chiuso: «Solo X» con X fuori elenco resta ignorata come
# prima (es. «Solo Mishima» di Speciale, che e' una fazione e non una keyword). Per aggiungere un gruppo
# basta una voce qui, con il caso positivo e quello negativo in test_restrizioni_associazione.py.
KEYWORD_DI_GRUPPO_RISERVATE = ("Mortificator", "Tutore", "Arcangelo", "Membro del Clan")

# «Non utilizzabile su membri <fazione>» (K96, K94: «un Doomtrooper non della Fratellanza»): la fazione e'
# il valore di un membro di `Fazione`, tolta «Generica» (non e' la fazione di un guerriero). Elenco chiuso
# come quello delle keyword di gruppo: un nome fuori elenco (un refuso) resta ignorato.
PREFISSO_NON_SU_MEMBRI = "Non utilizzabile su membri "
FAZIONI_NOMINABILI = tuple(f.value for f in Fazione if f != Fazione.GENERICA)

# K111 (decisione dell'utente, 16/12/2026): i giocatori sono SEMPRE abilitati a usare Reliquie e Warzone, quindi le
# due Speciali che lo abilitano non servono mai e non vanno ne' nei mazzi ne' nelle collezioni generate.
# Elenco nel codice e non campo della carta: e' una regola della casa, non un dato stampato sulla carta.
CARTE_NON_DA_COSTRUIRE = ("Famoso Collezionista", "Grande Stratega")


def apostolo_da_keywords(keywords: Optional[List[str]], nome: str = "") -> Optional[str]:
    """
    L'Apostolo specifico a cui appartiene un guerriero, date le sue keyword e il suo nome, o None.

    Due vie: la keyword «Seguace di X» (i seguaci) oppure, per un Apostolo (keyword «Apostolo»,
    che non ha piu' «Seguace di <se stesso>»), l'Apostolo che e' lui stesso, riconosciuto dal
    NOME della carta, che comincia con quello dell'Apostolo («Algeroth-Apostolo della Guerra»,
    «Demnogonis il Corruttore», ...). Un Apostolo conta come seguace di se stesso (K68).
    Vale None anche per chi e' «Seguace di tutti gli Apostoli»: non ha un Apostolo solo (vedi `apostoli_di`).
    """
    keywords = keywords or []
    for apostolo in APOSTOLI:
        if f"Seguace di {apostolo}" in keywords:
            return apostolo
    if "Apostolo" in keywords:
        for apostolo in APOSTOLI:
            if (nome or "").startswith(apostolo):
                return apostolo
    return None


def apostoli_della_carta(carta: Any) -> Tuple[str, ...]:
    """
    Gli Apostoli a cui una CARTA (non un guerriero) e' legata, indipendentemente dall'orientamento
    del mazzo; () se non e' legata a nessuno. Nell'ordine:
      1. `apostolo_padre` (Oscura Simmetria) e `apostolo_specifico` (Cittadelle);
      2. «Seguace di tutti gli Apostoli»: i cinque (come `apostoli_di` per l'Orrore Vesticolare);
      3. «Seguace di X» / «Solo Seguaci di X» in `keywords`, `restrizioni_guerriero` e `restrizioni`
         (Plague Gun, la Missione *Portale Del Grande Conquistatore*), per ogni Apostolo.
    Non si usa `apostolo_da_keywords`: restituisce un solo Apostolo, legge solo le keyword e riconosce
    gli Apostoli dal nome, che per una carta non vale. Il plurale «Seguaci di X» non e' una keyword.
    """
    for campo in ("apostolo_padre", "apostolo_specifico"):
        valore = getattr(carta, campo, None)
        valore = getattr(valore, "value", valore)
        if valore in APOSTOLI:
            return (valore,)
    vincoli: List[str] = []
    for campo in ("keywords", "restrizioni_guerriero", "restrizioni"):
        elenco = getattr(carta, campo, None)
        if isinstance(elenco, list):
            vincoli.extend(v for v in elenco if isinstance(v, str))
    if SEGUACE_DI_TUTTI_GLI_APOSTOLI in vincoli or "Solo Seguaci di tutti gli Apostoli" in vincoli:
        return APOSTOLI
    return tuple(a for a in APOSTOLI if f"Seguace di {a}" in vincoli or f"Solo Seguaci di {a}" in vincoli)


def apostolo_di(guerriero: Any) -> Optional[str]:
    """L'Apostolo specifico a cui appartiene il guerriero (es. "Algeroth"), o None."""
    return apostolo_da_keywords(getattr(guerriero, "keywords", None), getattr(guerriero, "nome", ""))


def apostoli_di(guerriero: Any) -> Tuple[str, ...]:
    """
    Tutti gli Apostoli di cui il guerriero e' seguace: uno solo, nessuno, oppure i cinque per
    chi e' «considerato un seguace di tutti e cinque gli Apostoli» (Orrore Vesticolare).
    """
    if SEGUACE_DI_TUTTI_GLI_APOSTOLI in (getattr(guerriero, "keywords", None) or []):
        return APOSTOLI
    apostolo = apostolo_di(guerriero)
    return (apostolo,) if apostolo else ()


def descrizione_seguace_di(guerriero: Any) -> Optional[str]:
    """«Seguace di <Apostolo>» o «Seguace di tutti gli Apostoli», per la visualizzazione; None se non e' seguace."""
    if SEGUACE_DI_TUTTI_GLI_APOSTOLI in (getattr(guerriero, "keywords", None) or []):
        return SEGUACE_DI_TUTTI_GLI_APOSTOLI
    apostolo = apostolo_di(guerriero)
    return f"Seguace di {apostolo}" if apostolo else None


def e_seguace_di(guerriero: Any, apostolo: str) -> bool:
    """Vero se il guerriero e' un seguace dell'Apostolo indicato, o l'Apostolo stesso."""
    return apostolo in apostoli_di(guerriero)


def e_personalita(guerriero: Any) -> bool:
    """
    Vero se il guerriero e' una Personalita'. Basta una delle due dichiarazioni: nel
    database 27 Personalita' su 29 portano il solo `tipo`, e nessuna la sola keyword.

    `tipo` e' un enum `TipoGuerriero`: confrontarlo con la stringa 'Personalita' non
    e' mai vero (era il difetto 5.1.1 in `Creatore_Mazzo.py`).
    """
    return (guerriero.tipo == TipoGuerriero.PERSONALITA
            or bool(guerriero.keywords and "Personalita" in guerriero.keywords))


def e_nefarita(guerriero: Any) -> bool:
    """
    Vero se il guerriero e' un Nefarita. "Nefarita" non e' un valore di `TipoGuerriero`:
    si dichiara solo con la keyword.
    """
    return bool(guerriero.keywords and "Nefarita" in guerriero.keywords)


RESTRIZIONE_SOLO_DOOMTROOPER = "Solo Doomtrooper"


def _campo(carta: Any, nome: str) -> Any:
    """Il campo di una carta oggetto o di una carta del database (dizionario)."""
    if isinstance(carta, dict):
        return carta.get(nome)
    return getattr(carta, nome, None)


def restrizioni_della_carta(carta: Any) -> List[str]:
    """
    Le stringhe di restrizione sul guerriero di una carta, ovunque le tenga il suo tipo:
    `restrizioni_guerriero` (Equipaggiamento), `restrizioni` come lista (Speciale, Missione, Warzone)
    oppure `restrizioni.corporazioni_specifiche` (Reliquia, Warzone con oggetto). Accetta la carta
    oggetto e la carta come dizionario del database.
    """
    trovate: List[str] = []
    per_guerriero = _campo(carta, "restrizioni_guerriero")
    if isinstance(per_guerriero, list):
        trovate.extend(r for r in per_guerriero if isinstance(r, str))
    restrizioni = _campo(carta, "restrizioni")
    if isinstance(restrizioni, list):
        trovate.extend(r for r in restrizioni if isinstance(r, str))
    elif restrizioni is not None:
        specifiche = _campo(restrizioni, "corporazioni_specifiche")
        if isinstance(specifiche, list):
            trovate.extend(r for r in specifiche if isinstance(r, str))
    return trovate


def riservata_ai_doomtrooper(carta: Any) -> bool:
    """La carta ha la restrizione «Solo Doomtrooper» (forma esatta: «Solo Doomtrooper o Eretici» no)."""
    return RESTRIZIONE_SOLO_DOOMTROOPER in restrizioni_della_carta(carta)


def esclusa_dalla_costruzione(carta: Any) -> bool:
    """La carta (oggetto o dizionario del database) e' fra `CARTE_NON_DA_COSTRUIRE`: la costruzione di mazzi e collezioni la salta."""
    return _campo(carta, "nome") in CARTE_NON_DA_COSTRUIRE


def fazioni_per_la_selezione(fazioni: List[Any], carta: Any, come_enum: bool = False) -> List[Any]:
    """
    Le fazioni con cui la selezione di mazzi e collezioni pesa una carta di supporto. Una carta con
    `fazioni_permesse` vuota e «Solo Doomtrooper» vale come una carta con le sette fazioni Doomtrooper
    (la restrizione sta fuori da `fazioni_permesse`, che la selezione legge per prima: 5a-5, D9 rivista).
    Ogni altra carta (con fazioni, o «Generica», o senza la restrizione) torna com'e'.
    `come_enum`: le fazioni come `Fazione` (il mazzo) invece che come stringhe (le collezioni).
    """
    if fazioni or not riservata_ai_doomtrooper(carta):
        return fazioni
    return [Fazione(f) for f in DOOMTROOPER] if come_enum else list(DOOMTROOPER)


def valuta_restrizioni(restrizioni: List[str], guerriero: Any) -> Dict[str, Any]:
    """
    Valuta una lista di stringhe di restrizione contro un guerriero.

    Le restrizioni della lista sono in AND: tutte devono essere soddisfatte perché
    il guerriero sia idoneo. A differenza di alcune delle implementazioni originali,
    non si interrompe alla prima restrizione non soddisfatta: valuta l'intera lista
    e accumula in "errori" ogni motivo di rifiuto, non solo il primo — il risultato
    booleano non cambia, cambia solo quanto dettaglio viene riportato.

    Returns:
        {"puo_assegnare": bool, "errori": List[str]}
    """
    risultato: Dict[str, Any] = {"puo_assegnare": True, "errori": []}

    if not restrizioni:
        return risultato

    for restrizione in restrizioni:

        # Le condizioni composte vanno valutate prima delle rispettive forme
        # semplici, di cui sono un prefisso ("Solo Mercenari o Eretici" contiene
        # "Solo Mercenari"; "Solo Doomtrooper o Eretici" contiene "Solo Doomtrooper").
        if "Solo Doomtrooper o Eretici" in restrizione:
            e_doomtrooper = vale_come_doomtrooper(guerriero)
            e_eretico = bool(guerriero.keywords) and "Eretico" in guerriero.keywords
            if not (e_doomtrooper or e_eretico):
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Solo Doomtrooper o Eretici")

        elif "Solo Mercenari o Eretici" in restrizione:
            # Le due condizioni sono in alternativa: si nega solo a chi non
            # soddisfa né l'una né l'altra.
            e_mercenario = (guerriero.fazione == Fazione.MERCENARIO
                             or (bool(guerriero.keywords) and "Mercenario" in guerriero.keywords))
            e_eretico = bool(guerriero.keywords) and "Eretico" in guerriero.keywords
            if not (e_mercenario or e_eretico):
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Solo Mercenari o Eretici")

        elif "Solo Doomtrooper" in restrizione:
            # Un Cultista e' Oscura Legione ma vale come Doomtrooper: il suo
            # testo lo dichiara, e vale_come_doomtrooper lo riconosce.
            if not vale_come_doomtrooper(guerriero):
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Solo per Doomtrooper")

        elif "Solo Oscura Legione" in restrizione:
            if guerriero.fazione != Fazione.OSCURA_LEGIONE:
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Solo per Oscura Legione")

        elif "Solo Fratellanza" in restrizione:
            if guerriero.fazione != Fazione.FRATELLANZA:
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Solo per Fratellanza")

        elif "Solo Seguaci di" in restrizione:
            apostolo_richiesto = restrizione.split("Solo Seguaci di ")[1].strip()
            if not e_seguace_di(guerriero, apostolo_richiesto):
                risultato["puo_assegnare"] = False
                risultato["errori"].append(f"Solo Seguaci di {apostolo_richiesto}")

        elif "Solo Eretici" in restrizione:
            if not guerriero.keywords or "Eretico" not in guerriero.keywords:
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Solo Eretici")

        elif "Solo Necromutanti" in restrizione:
            if not guerriero.keywords or "Necromutante" not in guerriero.keywords:
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Solo Necromutanti")

        elif "Solo Mercenari" in restrizione:
            # Il solo campo fazione non basta, e nemmeno la sola keyword: 5
            # guerrieri con fazione Mercenario non portano la keyword
            # "Mercenario" (es. Agente Nick Michaels), e 5 guerrieri "Ex-X
            # Mercenario" portano la keyword pur avendo un'altra fazione.
            if not (guerriero.fazione == Fazione.MERCENARIO
                    or (bool(guerriero.keywords) and "Mercenario" in guerriero.keywords)):
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Solo Mercenari")

        elif "Solo Comandant" in restrizione:  # copre "Comandante" e "Comandanti"
            if not guerriero.keywords or "Comandante" not in guerriero.keywords:
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Solo Comandanti")

        elif "Solo Nefarit" in restrizione:  # copre "Nefarita" e "Nefariti"
            if not e_nefarita(guerriero):
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Solo Nefarita")

        elif "Non utilizzabile da Personalita" in restrizione:
            if e_personalita(guerriero):
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Non utilizzabile da Personalita")

        elif "Solo Personalita" in restrizione:
            # Basta una delle due dichiarazioni: nel database 27 Personalita' su
            # 29 portano il solo `tipo`, e nessuna la sola keyword. Pretenderle
            # entrambe lasciava fuori quasi tutte le Personalita' del gioco.
            if not e_personalita(guerriero):
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Solo Personalita")

        elif restrizione.startswith(PREFISSO_NON_SU_MEMBRI):
            # Il nome fuori da `FAZIONI_NOMINABILI` non respinge nessuno (come ogni restrizione sconosciuta)
            fazione = restrizione[len(PREFISSO_NON_SU_MEMBRI):].strip()
            if fazione in FAZIONI_NOMINABILI and guerriero.fazione.value == fazione:
                risultato["puo_assegnare"] = False
                risultato["errori"].append(f"Non utilizzabile su membri {fazione}")

        elif "Non utilizzabile dalla Fratellanza" in restrizione:
            if guerriero.fazione == Fazione.FRATELLANZA:
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Non utilizzabile dalla Fratellanza")

        elif "Non utilizzabile dalla Oscura Legione" in restrizione:
            if guerriero.fazione == Fazione.OSCURA_LEGIONE:
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Non utilizzabile dalla Oscura Legione")

        elif "Non utilizzabile dai Doomtroopers" in restrizione:
            # DOOMTROOPER è una lista di stringhe: va confrontata con fazione.value
            if guerriero.fazione.value in DOOMTROOPER:
                risultato["puo_assegnare"] = False
                risultato["errori"].append("Non utilizzabile dai Doomtrooper")

        elif "Assegnabile a guerrieri con V <= " in restrizione:
            valore_richiesto = int(
                restrizione.split("Assegnabile a guerrieri con V <= ")[1].strip()
            )
            if guerriero.stats.valore > valore_richiesto:
                risultato["puo_assegnare"] = False
                risultato["errori"].append(
                    f"Solo guerrieri con valore inferiore o uguale a {valore_richiesto}"
                )

        elif "Assegnabile a guerrieri con V >= " in restrizione:
            # V stampato (E7a): `stats.valore`, non il V modificato da carte o abilita'
            valore_richiesto = int(
                restrizione.split("Assegnabile a guerrieri con V >= ")[1].strip()
            )
            if guerriero.stats.valore < valore_richiesto:
                risultato["puo_assegnare"] = False
                risultato["errori"].append(
                    f"Solo guerrieri con valore maggiore o uguale a {valore_richiesto}"
                )

        elif (restrizione.startswith("Solo ")
              and restrizione[len("Solo "):].strip() in KEYWORD_DI_GRUPPO_RISERVATE):
            # Ultimo ramo: le forme specifiche («Solo Eretici», «Solo Seguaci di ...») hanno la precedenza.
            keyword = restrizione[len("Solo "):].strip()
            if keyword not in (guerriero.keywords or []):
                risultato["puo_assegnare"] = False
                risultato["errori"].append(f"Solo {keyword}")

    return risultato
