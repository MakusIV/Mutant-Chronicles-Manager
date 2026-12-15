"""
vocabolario_potenza.py

Vocabolario condiviso dei bonus di potenza applicati da CreatoreMazzo.calcola_potenza_*
in base al tipo e al nome di un'abilità/potere/effetto di una carta.

5 metodi (calcola_potenza_{guerriero,equipaggiamento,fortificazione,reliquia,warzone} in
source/logic/Creatore_Mazzo.py) applicavano lo stesso schema — "se il tipo è X e il nome
è tra questi, moltiplica la potenza per N" — con liste di nomi copiate a mano e già
divergenti tra loro (es. "porta rinforzi" riconosciuto solo da Reliquia, "immune allo
specifico warzone" al posto di "...equipaggiamento" solo in Warzone). Questo modulo
sposta lo schema in un'unica funzione; le tabelle sotto riproducono esattamente le liste
di ciascun metodo così com'erano, comprese le divergenze — non è stata presa alcuna
decisione su quali siano intenzionali e quali no (vedi il piano di refactor:
riconciliarle richiede un giudizio di design del gioco, rimandato apposta).

calcola_potenza_{arte,oscura_simmetria,speciale} usano un vocabolario diverso e già
condiviso (_calcola_potenza_carta in Creatore_Mazzo.py) e non sono toccati da questo
modulo.
"""

import re
import unicodedata
from functools import lru_cache
from typing import Dict, List, Tuple

_APOSTROFI = str.maketrans({"\u2019": "'", "\u2018": "'", "`": "'", "\u00b4": "'"})


@lru_cache(maxsize=None)
def normalizza_nome(testo: str) -> str:
    """
    Forma unica di confronto per i nomi delle abilità e per le stringhe del vocabolario:
    minuscole, apostrofi tipografici resi con l'apostrofo semplice, spazi multipli e ai bordi
    ridotti a uno, «di attacco» reso «d'attacco» (come stampato sulle carte).
    """
    t = unicodedata.normalize("NFC", testo).translate(_APOSTROFI).lower()
    t = " ".join(t.split())
    return re.sub(r"\bdi attacco\b", "d'attacco", t)


# Valori non numerici del campo `valore` di un modificatore che indicano un potenziamento molto
# forte o di entità non fissa. Si confrontano come sottostringhe del valore in minuscolo:
# - «raddoppiat»: raddoppiate / raddoppiato (*Armatura Biologica*);
# - «uguale alla più elevata» (Reliquia);
# - «x3»: triplicata (Reliquia, *Senza Tregua*);
# - «+x»: bonus pari a una grandezza che varia (*Impalato*: +X in A, con X il V base dell'impalato).
# Li leggono la potenza di Equipaggiamento, Fortificazione e Warzone (fascia più alta), di Reliquia
# (+10), delle carte Speciale/Arte/Oscura Simmetria (VALORE_EQUIVALENTE_SPECIALE) e la categoria di
# `Speciale.modifica_principale_effettuata`.
VALORI_SPECIALI_MODIFICATORI = ["raddoppiat", "uguale alla più elevata", "x3", "+x"]

# Quanto vale un valore speciale dove serve un numero: il minimo della fascia «molto forte» (>= 5)
# di `livello_bonus_modificatore`.
VALORE_EQUIVALENTE_SPECIALE = 5


def e_valore_speciale_modificatore(valore) -> bool:
    """Vero se il `valore` di un modificatore è uno dei valori non numerici di VALORI_SPECIALI_MODIFICATORI."""
    testo = str(valore or "").lower()
    return any(speciale in testo for speciale in VALORI_SPECIALI_MODIFICATORI)


# (nomi che fanno scattare la regola, moltiplicatore, modalità di confronto).
# modalità "esatto": il nome dell'abilità deve comparire per intero in `nomi`
# (riproduce sia `nome == "x"` sia `nome in ["x", "y"]` dell'originale).
# modalità "sottostringa": basta che uno degli elementi di `nomi` compaia come
# sottostringa nel nome (riproduce gli `any(x in nome ...)` originali).
Regola = Tuple[Tuple[str, ...], float, str]
Vocabolario = Dict[str, List[Regola]]


def applica_bonus_abilita(potenza: float, tipo: str, nome: str, vocabolario: Vocabolario) -> float:
    """
    Applica al massimo un moltiplicatore: la prima regola del tipo corrente il cui
    nome corrisponde. Replica il comportamento originale — le regole all'interno di
    uno stesso tipo erano per lo più elif (solo una si applica), e dove non lo erano
    (es. "combattimento", "guarigione", "punti") gli insiemi di nomi non si
    sovrapponevano mai in nessuno dei 5 metodi, quindi valutarle come elif produce
    lo stesso risultato.

    Il confronto è normalizzato (`normalizza_nome`) sia sul tipo e sul nome in ingresso sia
    sulle stringhe della tabella: maiuscole, spazi doppi, apostrofi tipografici e «di attacco»
    non fanno perdere il moltiplicatore. Il TIPO resta quello della carta: un nome noto sotto
    un altro tipo non pesa (5.1.15: si corregge il tipo nel database, e un test lo controlla).
    """
    tipo, nome = normalizza_nome(tipo), normalizza_nome(nome)
    for nomi, moltiplicatore, modo in vocabolario.get(tipo, []):
        if modo == "esatto":
            colpisce = nome in {normalizza_nome(n) for n in nomi}
        else:
            colpisce = any(normalizza_nome(frammento) in nome for frammento in nomi)
        if colpisce:
            return potenza * moltiplicatore
    return potenza


VOCABOLARIO_GUERRIERO: Vocabolario = {
    "combattimento": [
        (("uccide automaticamente",), 1.5, "esatto"),
        (("permette ai guerrieri di attaccare per primi",
          "i guerrieri alleati uccidono automaticamente"), 1.3, "esatto"),
    ],
    "immunita": [
        (("immune agli effetti dell'arte", "immune agli effetti dell'oscura simmetria",
          "annulla immunita dell'oscura simmetria", "immune ai doni degli apostoli"), 1.4, "esatto"),
        (("immune agli effetti della specifica arte", "immune allo specifico equipaggiamento",
          "immune alla specifica fortificazione"), 1.2, "sottostringa"),
    ],
    "modificatore": [
        (("aumenta effetto", "aumenta caratteristica"), 1.3, "esatto"),
        (("trasforma guerrieri uccisi in alleati",), 1.1, "esatto"),
        (("sostituisce guerrieri",), 1.2, "esatto"),
    ],
    "guarigione": [
        (("guarisce se stesso",), 1.3, "sottostringa"),
        (("guarisce guerriero",), 1.3, "esatto"),
    ],
    "arte": [
        (("lancia arte e/o incantesimo dell'arte",), 1.3, "esatto"),
        (("lancia arte e/o incantesimo dell'arte specifica",), 1.2, "esatto"),
    ],
    "carte": [
        (("assegna carta", "scarta carta", "elimina carta"), 1.3, "esatto"),
    ],
    "azioni": [
        (("converte azioni in azioni d'attacco",), 1.3, "esatto"),
    ],
}

VOCABOLARIO_EQUIPAGGIAMENTO: Vocabolario = {
    "combattimento": [
        (("uccide automaticamente",), 1.5, "esatto"),
        (("permette ai guerrieri di attaccare per primi",
          "i guerrieri alleati uccidono automaticamente"), 1.3, "esatto"),
    ],
    "immunita": [
        (("immune agli effetti dell'arte", "immune agli effetti dell'oscura simmetria",
          "annulla immunita dell'oscura simmetria", "immune ai doni degli apostoli"), 1.4, "esatto"),
        (("immune agli effetti della specifica arte", "immune allo specifico equipaggiamento",
          "immune alla specifica fortificazione", "immune alle ferite durante il combattimento",
          "immune alla cecità"),
         1.2, "sottostringa"),
    ],
    "modificatore": [
        (("aumenta effetto", "aumenta caratteristica"), 1.3, "esatto"),
        (("trasforma guerrieri uccisi in alleati",), 1.1, "esatto"),
        (("sostituisce guerrieri",), 1.2, "esatto"),
    ],
    "guarigione": [
        (("guarisce se stesso", "guarisce guerriero"), 1.3, "esatto"),
        (("ripara equipaggiamento o fortificazione",), 1.1, "esatto"),
    ],
    "arte": [
        (("lancia arte e/o incantesimo dell'arte", "lancia arte"), 1.3, "esatto"),
        (("lancia arte e/o incantesimo dell'arte specifica",), 1.2, "esatto"),
    ],
    "carte": [
        (("assegna carta", "assegna carte", "scarta carta", "elimina carta"), 1.3, "esatto"),
    ],
    "azioni": [
        (("converte azioni in azioni d'attacco", "incrementa azioni", "attacca sempre per primo",
          "attacca sempre per primo se sceglie di sparare"), 1.3, "esatto"),
        # PROVVISORIO: il valore 1.5 e' del coordinatore (Lotto 3d), non fissato dall'utente
        (("attacca due avversari",), 1.5, "esatto"),
        (("modifica azione", "modifica stato"), 1.1, "esatto"),
    ],
}

VOCABOLARIO_FORTIFICAZIONE: Vocabolario = {
    "combattimento": [
        (("uccide automaticamente",), 1.5, "esatto"),
        (("permette ai guerrieri di attaccare per primi",
          "i guerrieri alleati uccidono automaticamente"), 1.3, "esatto"),
    ],
    "immunita": [
        (("immune agli effetti dell'arte", "immune agli effetti dell'oscura simmetria",
          "annulla immunita dell'oscura simmetria", "immune ai doni degli apostoli"), 1.4, "esatto"),
        (("immune agli effetti della specifica arte", "immune allo specifico equipaggiamento",
          "immune alla specifica fortificazione", "immune alle ferite durante il combattimento"),
         1.2, "sottostringa"),
    ],
    "modificatore": [
        (("aumenta effetto", "aumenta caratteristica"), 1.3, "esatto"),
        (("trasforma guerrieri uccisi in alleati", "imprigiona guerrieri"), 1.1, "esatto"),
        (("sostituisce guerrieri",), 1.2, "esatto"),
    ],
    "guarigione": [
        (("guarisce se stesso", "guarisce guerriero"), 1.3, "esatto"),
        (("ripara equipaggiamento o fortificazione",), 1.1, "esatto"),
    ],
    "arte": [
        (("lancia arte",), 1.3, "esatto"),
        (("lancia arte specifica",), 1.2, "esatto"),
    ],
    "carte": [
        (("assegna carta", "scarta carta", "elimina carta"), 1.3, "esatto"),
    ],
    "punti": [
        (("produce punti",), 1.3, "esatto"),
        (("protezione punti",), 1.5, "esatto"),
    ],
    "azioni": [
        (("converte azioni in azioni d'attacco", "incrementa azioni", "attacca sempre per primo",
          "attacco in uscita da copertura"), 1.3, "esatto"),
        (("modifica azione", "modifica stato"), 1.1, "esatto"),
    ],
}

VOCABOLARIO_RELIQUIA: Vocabolario = {
    "combattimento": [
        (("uccide automaticamente", "porta rinforzi"), 1.5, "esatto"),
        (("permette ai guerrieri di attaccare per primi",
          "i guerrieri alleati uccidono automaticamente"), 1.3, "esatto"),
    ],
    "immunita": [
        (("immune agli effetti dell'arte", "immune agli effetti dell'oscura simmetria",
          "annulla immunita dell'oscura simmetria", "immune ai doni degli apostoli"), 1.4, "esatto"),
        (("immune agli effetti della specifica arte", "immune allo specifico equipaggiamento",
          "immune alla specifica fortificazione", "immune alle ferite durante il combattimento"),
         1.2, "sottostringa"),
    ],
    "modificatore": [
        (("aumenta effetto", "aumenta caratteristica"), 1.3, "esatto"),
        (("trasforma guerrieri uccisi in alleati", "imprigiona guerrieri"), 1.1, "esatto"),
        (("sostituisce guerrieri",), 1.2, "esatto"),
    ],
    "guarigione": [
        (("guarisce se stesso", "guarisce guerriero"), 1.3, "esatto"),
        (("ripara equipaggiamento o fortificazione",), 1.1, "esatto"),
    ],
    "arte": [
        (("lancia arte", "annulla effetto arte"), 1.3, "esatto"),
        (("lancia arte specifica",), 1.2, "esatto"),
    ],
    "carte": [
        (("assegna carta", "scarta carta", "elimina carta"), 1.3, "esatto"),
    ],
    "punti": [
        (("produce punti",), 1.3, "esatto"),
        (("protezione punti",), 1.5, "esatto"),
    ],
    "azioni": [
        (("converte azioni in azioni d'attacco", "incrementa azioni", "attacca sempre per primo",
          "attacco in uscita da copertura"), 1.3, "esatto"),
        (("modifica azione", "modifica stato"), 1.1, "esatto"),
    ],
}

VOCABOLARIO_WARZONE: Vocabolario = {
    "combattimento": [
        (("uccide automaticamente",), 1.5, "esatto"),
        (("permette ai guerrieri di attaccare per primi",
          "i guerrieri alleati uccidono automaticamente"), 1.3, "esatto"),
    ],
    "punti": [
        (("produce punti", "guadagna punti"), 1.3, "esatto"),
        (("protezione punti",), 1.5, "esatto"),
    ],
    "immunita": [
        (("immune agli effetti dell'arte", "immune agli effetti dell'oscura simmetria",
          "annulla immunita dell'oscura simmetria", "immune ai doni degli apostoli"), 1.4, "esatto"),
        (("immune agli effetti della specifica arte", "immune allo specifico warzone",
          "immune alla specifica fortificazione", "immune alle ferite durante il combattimento"),
         1.2, "sottostringa"),
    ],
    "modificatore": [
        (("aumenta effetto", "aumenta caratteristica"), 1.3, "esatto"),
        (("trasforma guerrieri uccisi in alleati",), 1.1, "esatto"),
        (("sostituisce guerrieri",), 1.2, "esatto"),
    ],
    "guarigione": [
        (("guarisce se stesso", "guarisce guerriero"), 1.3, "esatto"),
        (("ripara equipaggiamento o fortificazione",), 1.1, "esatto"),
    ],
    "arte": [
        (("lancia arte e/o incantesimo dell'arte",), 1.3, "esatto"),
        (("lancia arte e/o incantesimo dell'arte specifica",), 1.2, "esatto"),
    ],
    "carte": [
        (("assegna carta", "scarta carta", "elimina carta"), 1.3, "esatto"),
    ],
    "azioni": [
        (("converte azioni in azioni d'attacco", "incrementa azioni", "attacca sempre per primo"),
         1.3, "esatto"),
        (("modifica azione", "modifica stato"), 1.1, "esatto"),
    ],
}
