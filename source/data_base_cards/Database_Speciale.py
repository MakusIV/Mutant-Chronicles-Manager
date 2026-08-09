"""
Database completo delle carte Speciali di Mutant Chronicles/Doomtrooper
Include modificatori di combattimento, situazioni tattiche, contromosse e eventi speciali
dal set base fino alle espansioni. Versione corretta secondo il regolamento ufficiale.
"""

from typing import List
from source.cards.Speciale import (
    Speciale, TipoSpeciale, BersaglioSpeciale, DurataSpeciale, 
    TimingSpeciale, EffettoSpeciale
)
from source.cards.Guerriero import Fazione, Rarity, DOOMTROOPER


DATABASE_SPECIALI = {
    
    # ========== CARTE DI MODIFICA COMBATTIMENTO - SET BASE ==========
  


    "Caduto In Disgrazia": {
        "nome": "Caduto In Disgrazia",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Oscura Legione"],
        "bersaglio": "Guerriero Avversario",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Assegna Carte",
                "tipo_effetto": "Carte",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Una delle carte dell'Oscura Simmetria assegnata a quel guerriero, dovrà essere immediatamente scartata",
                "condizioni": ["Giocabile su un guerriero dell'Oscura Legione in ogni momento a tua scelta"],
                "limitazioni": ["Una carta dell'Oscura Simmetria deve essere scartata"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DELL'OSCURA LEGIONE IN OGNI MOMENTO A TUA SCELTA. Una delle carte dell'Oscura Simmetria assegnata a quel guerriero, dovrà essere immediatamente scartata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 7,
        "quantita": 7,
        "quantita_minima_consigliata": 3,
        "fondamentale": False
    },

    "Giurare Vendetta": {
        "nome": "Giurare Vendetta",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Mishima"],
        "bersaglio": "Guerriero Avversario",
        "durata": "Istantanea",
        "timing": "Quando Ucciso",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Guarisce Guerriero",
                "tipo_effetto": "Guarigione",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero che ha ucciso il soldato Mishima riceve una ferita. Se muore tu guadagni i Punti Promozione",
                "condizioni": ["Guerriero Mishima è stato ucciso in combattimento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN GUERRIERO MISHIMA È STATO UCCISO IN COMBATTIMENTO. Il guerriero che ha ucciso il soldato Mishima riceve una ferita. Se muore tu guadagni i Punti Promozione.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 4,
        "quantita": 9,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Frenesia Dei Necromutanti": {
        "nome": "Frenesia Dei Necromutanti",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Oscura Legione"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "combattimento",
                "descrizione_effetto": "Per il resto della partita, tutti i Necromutanti in gioco risolvono il loro combattimento per primi. Solo se l'avversario sopravvive potrà attaccare il Necromutante",
                "condizioni": ["Applicabile in ogni momento"],
                "limitazioni": ["Solo se l'avversario sopravvive potrà attaccare il Necromutante"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Per il resto della partita, tutti i Necromutanti in gioco (anche introdotti successivamente) risolvono il loro combattimento per primi. Solo se l'avversario sopravvive potrà attaccare il Necromutante.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Necromutanti"],
        "valore_strategico": 7,
        "quantita": 10,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Empatia Della Manipolazione": {
        "nome": "Empatia Della Manipolazione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse":  DOOMTROOPER,
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Lancia Arte",
                "tipo_effetto": "Arte",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero potrà, d'ora in poi, lanciare gli Incantesimi ARTE DELLA MANIPOLAZIONE",
                "condizioni": ["Giocabile su ogni Doomtrooper in ogni momento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER IN OGNI MOMENTO. Il guerriero potrà, d'ora in poi, lanciare gli Incantesimi ARTE DELLA MANIPOLAZIONE.",
        "flavour_text": "",
        "keywords": ["Abilita l'Arte"],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ingannato": {
        "nome": "Ingannato",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Spie nemiche hanno scoperto lo scopo del guerriero e lavorano per defraudare il suo risultato. TUTTI I PUNTI PROMOZIONE appena guadagnati sono persi. Guadagna comunque il doppio del Valore del morto in PUNTI DESTINO",
                "condizioni": ["Giocabile immediatamente dopo che un giocatore ha guadagnato punti promozione"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN GIOCATORE HA GUADAGNATO PUNTI PROMOZIONE. Spie nemiche hanno scoperto lo scopo del guerriero e lavorano per defraudare il suo risultato. TUTTI I PUNTI PROMOZIONE appena guadagnati sono persi. Guadagna comunque il doppio del Valore del morto in PUNTI DESTINO.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Invasione A Sorpresa": {
        "nome": "Invasione A Sorpresa",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Fortificazione",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "1 Azione",
                "statistica_target": "",
                "descrizione_effetto": "Al costo di un'Azione, una Fortificazione in gioco a Tua scelta, è scartata",
                "condizioni": ["Giocabile in ogni momento"],
                "limitazioni": ["Richiede 1 Azione"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Al costo di un'Azione, una Fortificazione in gioco a Tua scelta, è scartata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Complotto": {
        "nome": "Complotto",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Il giocatore avversario perde 1 Punto Promozione per ogni 5D che spendi",
                "condizioni": ["Giocabile su ogni giocatore in ogni momento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GIOCATORE IN OGNI MOMENTO. Il giocatore avversario perde 1 Punto Promozione per ogni 5D che spendi.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 5,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Insubordinazione": {
        "nome": "Insubordinazione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse":  DOOMTROOPER,
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero perde il legame con una Corporazione a Tua scelta. Speciali legami guadagnati attraverso l'assegnazione di carte sono i primi a decadere. Se non esistono legami, il guerriero diventa un Mercenario, e i punti che guadagna possono solo essere convertiti in Punti Destino",
                "condizioni": ["Giocabile su ogni Doomtrooper in ogni momento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER IN OGNI MOMENTO. Il guerriero perde il legame con una Corporazione a Tua scelta. Speciali legami guadagnati attraverso l'assegnazione di carte sono i primi a decadere. Se non esistono legami, il guerriero diventa un Mercenario, e i punti che guadagna possono solo essere convertiti in Punti Destino.",
        "flavour_text": "",
        "keywords": ["Mercenario"],
        "restrizioni": [],
        "valore_strategico": 2,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Iniziativa": {
        "nome": "Iniziativa",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Fino Fine Turno",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Azione",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Potrai eseguire un'Azione extra questo Turno, compreso l'Attacco. Non puoi giocare più di una carta INIZIATIVA per Turno",
                "condizioni": ["Giocabile all'inizio del tuo turno"],
                "limitazioni": ["Non puoi giocare più di una carta INIZIATIVA per Turno"]
            }
        ],
        "testo_carta": "GIOCABILE ALL'INIZIO DEL TUO TURNO. Potrai eseguire un'Azione extra questo Turno, compreso l'Attacco. Non puoi giocare più di una carta INIZIATIVA per Turno.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 7,
        "quantita": 3,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },


    "Essenza Di Chiarezza": {
        "nome": "Essenza Di Chiarezza",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Immune agli effetti dell'Oscura Simmetria",
                "tipo_effetto": "Immunita",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Tutti i Seguaci di Muawijhe in gioco sono feriti e devono scartare tutte le loro carte dell'Oscura Simmetria",
                "condizioni": ["Devi avere un guerriero della Fratellanza nella tua squadra"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. DEVI AVERE UN GUERRIERO DELLA FRATELLANZA NELLA TUA SQUADRA. Tutti i Seguaci di Muawijhe in gioco sono feriti e devono scartare tutte le loro carte dell'Oscura Simmetria.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Devi avere un guerriero della Fratellanza nella tua squadra"],
        "valore_strategico": 1,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Addestrato Nelle Arti Marziali": {
        "nome": "Addestrato Nelle Arti Marziali",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Aumenta effetto",
                "tipo_effetto": "Modificatore",
                "valore": 1,
                "statistica_target": "combattimento",
                "descrizione_effetto": "Il guerriero guadagna un +1 in C per ogni 2D spesi durante il combattimento. Questa carta rimane con il guerriero",
                "condizioni": ["Al costo di tre azioni"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI GUERRIERO AL COSTO DI TRE AZIONI. Il guerriero guadagna un +1 in C per ogni 2D spesi durante il combattimento. Questa carta rimane con il guerriero.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 8,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Nato Fortunato": {
        "nome": "Nato Fortunato",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse":  DOOMTROOPER,
        "bersaglio": "Doomtrooper",
        "durata": "Permanente",
        "timing": "In Risposta",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "5D per 3 Punti Promozione",
                "statistica_target": "",
                "descrizione_effetto": "Il nuovo arrivato ha contatti molto importanti. Spendendo 5D potrai guadagnare 3 PUNTI PROMOZIONE. Questa carta può essere giocata solo una volta per partita",
                "condizioni": ["Giocabile immediatamente dopo che un Doomtrooper, non della Fratellanza, è stato introdotto in una squadra"],
                "limitazioni": ["Può essere giocata solo una volta per partita"]
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN DOOMTROOPER, NON DELLA FRATELLANZA, È STATO INTRODOTTO IN UNA SQUADRA. Il nuovo arrivato ha contatti molto importanti. Spendendo 5D potrai guadagnare 3 PUNTI PROMOZIONE. Questa carta può essere giocata solo una volta per partita.",
        "flavour_text": "",
        "keywords": [],
        # `fazioni_permesse` è DOOMTROOPER, che comprende la Fratellanza: a escluderla
        # deve essere questa restrizione, che però era scritta in un modo che nessun ramo
        # riconosce — quello esistente è «Non utilizzabile dalla Fratellanza».
        "restrizioni": ["Non utilizzabile dalla Fratellanza"],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Baratro": {
        "nome": "Baratro",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri" ,
        "durata": "Fino Prossimo Turno",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "combattimento",
                "descrizione_effetto": "Un enorme crepaccio si apre tra i due combattenti, impedendo il combattimento ravvicinato. Si potrà solo sparare fino all'inizio del Tuo prossimo Turno. Il Baratro pone fine a qualsiasi combattimento Corpo a Corpo",
                "condizioni": ["Giocabile in ogni momento"],
                "limitazioni": ["Effetto termina all'inizio del tuo prossimo turno"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Un enorme crepaccio si apre tra i due combattenti, impedendo il combattimento ravvicinato. Si potrà solo sparare fino all'inizio del Tuo prossimo Turno. Il Baratro pone fine a qualsiasi combattimento Corpo a Corpo.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 6,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Degradato": {
        "nome": "Degradato",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "-2",
                "statistica_target": "valore",
                "descrizione_effetto": "Il guerriero perde un -2 in V. Se il V del guerriero diventa 0, la carta è scartata. Un guerriero può essere Degradato più volte",
                "condizioni": ["Giocabile su ogni guerriero in ogni momento"],
                "limitazioni": ["Se il Valore diventa 0, la carta è scartata"]
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GUERRIERO IN OGNI MOMENTO. Il guerriero perde un -2 in V. Se il V del guerriero diventa 0, la carta è scartata. Un guerriero può essere Degradato più volte.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Empatia Mentale": {
        "nome": "Empatia Mentale",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse":  DOOMTROOPER,
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Lancia Arte",
                "tipo_effetto": "Arte",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero potrà, d'ora in poi, lanciare gli Incantesimi ARTE MENTALI",
                "condizioni": ["Giocabile su ogni Doomtrooper in ogni momento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER IN OGNI MOMENTO. Il guerriero potrà, d'ora in poi, lanciare gli Incantesimi ARTE MENTALI.",
        "flavour_text": "",
        "keywords": ["Abilita l'Arte"],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ammaliatrice": {
        "nome": "Ammaliatrice",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Oscura Legione"],
        "bersaglio": "Guerriero Avversario",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Questa carta sostituisce il guerriero che viene rimescolato nel mazzo di carte da pescare. L'Ammaliatrice non può mai entrare in combattimento ma viene comunque considerata un guerriero ed una PERSONALITA. Mentre l'Ammaliatrice è in una Squadra/Schieramento il giocatore non può aggiungere altri guerrieri",
                "condizioni": ["Giocabile quando un giocatore avversario introduce in gioco un guerriero"],
                "limitazioni": ["Non può entrare in combattimento", "Impedisce l'aggiunta di altri guerrieri nella squadra"]
            }
        ],
        "testo_carta": "GIOCABILE QUANDO UN GIOCATORE AVVERSARIO INTRODUCE IN GIOCO UN GUERRIERO. Questa carta sostituisce il guerriero che viene rimescolato nel mazzo di carte da pescare. L'Ammaliatrice non può mai entrare in combattimento ma viene comunque considerata un guerriero ed una PERSONALITA. Mentre l'Ammaliatrice è in una Squadra/Schieramento il giocatore non può aggiungere altri guerrieri.",
        "flavour_text": "",
        "keywords": ["Personalita"],
        "restrizioni": ["Non può entrare in combattimento", "Impedisce l'aggiunta di altri guerrieri"],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },


    "Senza Munizioni": {
        "nome": "Senza Munizioni",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Equipaggiamento",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "L'Arma bersaglio ha finito le munizioni e non potrà essere usata in questo combattimento. L'Arma è considerata nuovamente carica alla fine del combattimento",
                "condizioni": ["Giocabile su un'arma da fuoco o fuoco/corpo a corpo durante un combattimento"],
                "limitazioni": ["L'arma è considerata nuovamente carica alla fine del combattimento"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN'ARMA DA FUOCO O FUOCO/CORPO A CORPO DURANTE UN COMBATTIMENTO. L'Arma bersaglio ha finito le munizioni e non potrà essere usata in questo combattimento. L'Arma è considerata nuovamente carica alla fine del combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 7,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Nota Efficienza": {
        "nome": "Nota Efficienza",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Mishima", "Imperiale", "Bauhaus", "Capitol"],
        "bersaglio": "Doomtrooper",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero sarà, d'ora in poi, considerato un membro della Cybertronic, ma rimarrà contemporaneamente legato anche alla Corporazione di partenza",
                "condizioni": ["Giocabile su un Doomtrooper non della Fratellanza e non Cybertronic, in ogni momento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN DOOMTROOPER NON DELLA FRATELLANZA E NON CYBERTRONIC, IN OGNI MOMENTO. Il guerriero sarà, d'ora in poi, considerato un membro della Cybertronic, ma rimarrà contemporaneamente legato anche alla Corporazione di partenza.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Non utilizzabile su membri della Fratellanza", "Non utilizzabile su membri Cybertronic"],
        "valore_strategico": 6,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Empatia Di Cambiamento": {
        "nome": "Empatia Di Cambiamento",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse":  DOOMTROOPER,
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Lancia Arte",
                "tipo_effetto": "Arte",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero può, d'ora in poi, lanciare gli Incantesimi ARTE DEL CAMBIAMENTO",
                "condizioni": ["Giocabile su ogni Doomtrooper in ogni momento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER IN OGNI MOMENTO. Il guerriero può, d'ora in poi, lanciare gli Incantesimi ARTE DEL CAMBIAMENTO.",
        "flavour_text": "",
        "keywords": ["Abilita l'Arte"],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Assetato Di Sangue": {
        "nome": "Assetato Di Sangue",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Fino Fine Turno",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Azione",
                "tipo_effetto": "Modificatore",
                "valore": "1 Azione d'Attacco extra",
                "statistica_target": "",
                "descrizione_effetto": "Potrai eseguire un'Azione d'Attacco extra durante questo Turno. Non scegliere l'attaccante e il difensore del secondo Attacco, se non dopo aver risolto il primo",
                "condizioni": ["Giocabile all'inizio del tuo turno"],
                "limitazioni": ["Non scegliere attaccante e difensore del secondo attacco prima di aver risolto il primo"]
            }
        ],
        "testo_carta": "GIOCABILE ALL'INIZIO DEL TUO TURNO. Potrai eseguire un'Azione d'Attacco extra durante questo Turno. Non scegliere l'attaccante e il difensore del secondo Attacco, se non dopo aver risolto il primo.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 7,
        "quantita": 5,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Cambiamenti": {
        "nome": "Cambiamenti",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "1 Azione",
                "statistica_target": "",
                "descrizione_effetto": "I Tuoi Punti Promozione e quelli Destino possono essere scambiati liberamente con una proporzione di 5 Punti Destino per 1 Punto Promozione e viceversa",
                "condizioni": ["Giocabile al costo di un'azione"],
                "limitazioni": ["Proporzione fissa: 5 Punti Destino = 1 Punto Promozione"]
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. I Tuoi Punti Promozione e quelli Destino possono essere scambiati liberamente con una proporzione di 5 Punti Destino per 1 Punto Promozione e viceversa.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 7,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Cambiamento Strategico": {
        "nome": "Cambiamento Strategico",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Fino Fine Turno",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Puoi riprendere in mano una delle Tue carte in gioco",
                "condizioni": ["Giocabile in ogni momento durante il tuo turno, tranne durante il combattimento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO DURANTE IL TUO TURNO, TRANNE DURANTE IL COMBATTIMENTO. Puoi riprendere in mano una delle Tue carte in gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 4,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Rinforzi": {
        "nome": "Rinforzi",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Rinforzo Squadra",
                "tipo_effetto": "Modificatore",
                "valore": "7D per compagno",
                "statistica_target": "combattimento",
                "descrizione_effetto": "Per ogni 7D, un compagno della Squadra del guerriero vede la situazione e si unisce",
                "condizioni": ["Guerriero in combattimento", "Membri della Squadra disponibili"],
                "limitazioni": ["Solo membri non dell'Oscura Legione", "L'avversario può colpire solo uno del gruppo"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DURANTE IL COMBATTIMENTO. Per ogni 7D, un compagno della Squadra del guerriero, vede la situazione e si unisce a lui in battaglia! Membri di una Squadra non possono rinforzare l'Oscura Legione e viceversa. Il gruppo di guerrieri somma il valore delle caratteristiche d'Attacco. L'avversario può colpire solo uno del gruppo.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Non utilizzabile dall'Oscura Legione"],
        "valore_strategico": 9,
        "quantita": 2,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Marcia Forzata": {
        "nome": "Marcia Forzata",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Azione Extra",
                "tipo_effetto": "Modificatore",
                "valore": 1,
                "statistica_target": "azioni",
                "descrizione_effetto": "Il giocatore può compiere un'Azione in meno nel Suo prossimo Turno",
                "condizioni": [],
                "limitazioni": ["Riduce le azioni del turno successivo"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN GIOCATORE IN OGNI MOMENTO. Il giocatore potrà compiere un'Azione in meno nel Suo prossimo Turno.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 2,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ordini Fraintesi": {
        "nome": "Ordini Fraintesi",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scarta Missione",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Una Missione, a Tua scelta, viene scartata",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Una Missione, a Tua scelta, viene scartata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Fortuna": {
        "nome": "Fortuna",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Fase Scartare",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Non devi scartare carte durante la Fase SCARTARE anche se hai più di 7 carte in mano",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Per il resto del gioco, non devi scartare carte durante la Fase \"SCARTARE\" anche se hai più di 7 carte in mano.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Missione Segreta": {
        "nome": "Missione Segreta",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Missione Segreta",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Puoi condurre una Missione in segreto. Una volta completata, mostrerai la carta Missione e devi essere capace di provare agli altri giocatori che l'hai conclusa in maniera corretta",
                "condizioni": ["Devi essere capace di provare che l'hai conclusa correttamente"],
                "limitazioni": []
            }
        ],
        "testo_carta": "Puoi condurre una Missione in segreto. Una volta completata, mostrerai la carta Missione e questa carta. Devi essere capace di provare agli altri giocatori che l'hai conclusa in maniera corretta. Guadagni tutti i benefici della Missione completata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Svolta Del Destino": {
        "nome": "Svolta Del Destino",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Tira Moneta",
                "tipo_effetto": "Modificatore",
                "valore": "20D o -5 Punti Promozione",
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Quando hai 5 Punti Promozione o più, tira una moneta. Se il risultato è testa, guadagni 20D. Se il risultato è croce, perdi 5 Punti Promozione",
                "condizioni": ["Avere 5 Punti Promozione o più"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO QUANDO HAI 5 PUNTI PROMOZIONE O PIU. Tira una moneta. Se il risultato è testa, guadagni 20D. Se il risultato è croce, perdi 5 Punti Promozione.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 5,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Nascosto Nell'Ombra": {
        "nome": "Nascosto Nell'Ombra",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Prossimo Turno",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Nascosto",
                "tipo_effetto": "Modificatore",
                "valore": 3,
                "statistica_target": "attacco",
                "descrizione_effetto": "Deve essere scartata nella prossima Fase Pescare. Nel frattempo, considera un +3 in A",
                "condizioni": [],
                "limitazioni": ["Deve essere scartata nella prossima Fase Pescare"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO IN OGNI MOMENTO. Questa carta deve essere scartata nella prossima Fase \"Pescare\". Nel frattempo, considera un +3 in A.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 4,
        "quantita": 7,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Forza Di Volonta": {
        "nome": "Forza Di Volonta",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Prossimo Turno",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Immune agli effetti dell'Oscura Simmetria",
                "tipo_effetto": "Immunita",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "I Tuoi guerrieri sono immuni alle carte dell'Oscura Simmetria fino all'inizio del Tuo prossimo Turno. I Tuoi guerrieri Legionari possono continuare a usare i Doni dell'Oscura Simmetria",
                "condizioni": [],
                "limitazioni": ["I guerrieri Legionari possono continuare a usare i Doni dell'Oscura Simmetria"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. I Tuoi guerrieri sono immuni alle carte dell'Oscura Simmetria fino all'inizio del Tuo prossimo Turno. I Tuoi guerrieri Legionari possono continuare a usare i Doni dell'Oscura Simmetria.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 8,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Colpo Potente": {
        "nome": "Colpo Potente",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bonus Combattimento",
                "tipo_effetto": "Modificatore",
                "valore": 2,
                "statistica_target": "combattimento",
                "descrizione_effetto": "Il guerriero guadagna un +2 in C per questo combattimento",
                "condizioni": ["In Combattimento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DURANTE IL COMBATTIMENTO. Il guerriero guadagna un +2 in C per questo combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 4,
        "quantita": 9,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Prendere La Mira": {
        "nome": "Prendere La Mira",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bonus Sparare",
                "tipo_effetto": "Modificatore",
                "valore": 1,
                "statistica_target": "sparare",
                "descrizione_effetto": "Il guerriero guadagna un +1 in C e S",
                "condizioni": ["In Combattimento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE I COMBATTIMENTI. Il guerriero guadagna un +1 in C e S.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 2,
        "quantita": 6,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Lama Spuntata": {
        "nome": "Lama Spuntata",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Equipaggiamento",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Disabilita Arma",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "equipaggiamento",
                "descrizione_effetto": "L'Arma è spuntata e non potrà essere utilizzata in questo combattimento. A partire dal prossimo Turno potrà essere nuovamente utilizzata",
                "condizioni": ["Arma da corpo a corpo"],
                "limitazioni": ["Non utilizzabile nel combattimento corrente"]
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI ARMA DA CORPO A CORPO DURANTE IL COMBATTIMENTO. L'Arma è spuntata e non potrà essere utilizzata in questo combattimento. A partire dal prossimo Turno potrà essere nuovamente utilizzata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 10,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Nebbia Fitta": {
        "nome": "Nebbia Fitta",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Prossimo Turno",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Riduce Visibilita",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "sparatoria",
                "descrizione_effetto": "Una Nebbia Fitta scende sul campo di battaglia, eliminando la visibilità. Si potrà combattere solo Corpo a Corpo fino all'inizio del Tuo prossimo Turno",
                "condizioni": [],
                "limitazioni": ["Solo combattimento corpo a corpo", "Termina qualsiasi sparatoria"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Una Nebbia Fitta scende sul campo di battaglia, eliminando la visibilità. Si potrà combattere solo Corpo a Corpo fino all'inizio del Tuo prossimo Turno. La Nebbia Fitta pone fine a qualsiasi sparatoria.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 7,
        "quantita": 5,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Vantaggio Tattico": {
        "nome": "Vantaggio Tattico",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Cambia Tattica",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "tattica",
                "descrizione_effetto": "Puoi cambiare la Tattica di Combattimento per questo combattimento",
                "condizioni": ["In Combattimento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO. Puoi cambiare la Tattica di Combattimento per questo combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 7,
        "quantita": 2,
        "quantita_minima_consigliata": 3,
        "fondamentale": False
    },

    "Salvataggio Di Fortuna": {
        "nome": "Salvataggio Di Fortuna",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "Quando Ucciso",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Guarisce se stesso",
                "tipo_effetto": "Guarigione",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero non è morto, e rimane al suo status corrente",
                "condizioni": ["Guerriero appena ucciso"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UNO DEI TUOI GUERRIERI È STATO UCCISO. Il guerriero non è morto, e rimane al suo status corrente.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 4,
        "quantita_minima_consigliata": 2,
        "fondamentale": True
    },

    "Vittoria": {
        "nome": "Vittoria",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Punti Destino Extra",
                "tipo_effetto": "Modificatore",
                "valore": 5,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "La battaglia è andata esattamente secondo i tuoi piani. Guadagni immediatamente 5D e se il Tuo guerriero era stato ferito, ritorna illeso",
                "condizioni": ["Attaccante sopravvissuto al combattimento"],
                "limitazioni": []
            },
            {
                "nome_effetto": "Guarisce se stesso",
                "tipo_effetto": "Guarigione",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Se il guerriero era ferito, ritorna illeso",
                "condizioni": ["Guerriero ferito"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DOPO CHE UN TUO ATTACCANTE È SOPRAVVISSUTO A UN COMBATTIMENTO, ANCHE SE È STATO FERITO. La battaglia è andata esattamente secondo i tuoi piani. Guadagni immediatamente 5D e se il Tuo guerriero era stato ferito, ritorna illeso.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 8,
        "quantita": 7,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Documenti Persi": {
        "nome": "Documenti Persi",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Riduce Punti Promozione",
                "tipo_effetto": "Modificatore",
                "valore": -3,
                "statistica_target": "punti_promozione",
                "descrizione_effetto": "L'avversario perde 3 Punti Promozione",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GIOCATORE IN OGNI MOMENTO. L'avversario perde 3 Punti Promozione.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 3,
        "quantita_minima_consigliata": 2,
        "fondamentale": True
    },

    "Andare Al Coperto": {
        "nome": "Andare Al Coperto",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Riparo di Fortuna",
                "tipo_effetto": "Modificatore",
                "valore": 3,
                "statistica_target": "valore",
                "descrizione_effetto": "Il guerriero trova un riparo di fortuna. Gira la carta del guerriero, ma per questo primo Turno considera un +3 in V. Se il guerriero sopravvive (anche ferito), allora valgono le regole normali di ANDARE AL COPERTO",
                "condizioni": ["Solo se è il difensore"],
                "limitazioni": ["Solo difensore"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN TUO GUERRIERO IN COMBATTIMENTO, MA SOLO SE È IL DIFENSORE. Il guerriero trova un riparo di fortuna. Gira la carta del guerriero, ma per questo primo Turno considera un +3 in V. Se il guerriero sopravvive (anche ferito), allora valgono le regole normali di ANDARE AL COPERTO.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo difensore"],
        "valore_strategico": 6,
        "quantita": 5,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Ritirata": {
        "nome": "Ritirata",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Fuga dalla Battaglia",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il Tuo guerriero vede la futilità di questo scontro, e fugge dalla battaglia. Il combattimento è finito. Entrambi i guerrieri coinvolti nel combattimento tornano alle basi rispettive. Il Tuo avversario guadagna la metà dei punti V del guerriero codardo (arrotondati per eccesso)",
                "condizioni": [],
                "limitazioni": ["L'avversario guadagna metà punti V del guerriero"]
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO. Il Tuo guerriero vede la futilità di questo scontro, e fugge dalla battaglia. Il combattimento è finito. Entrambi i guerrieri coinvolti nel combattimento tornano alle basi rispettive. Il Tuo avversario guadagna la metà dei punti V del guerriero codardo (arrotondati per eccesso).",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 7,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Vigliaccheria": {
        "nome": "Vigliaccheria",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Andare in Copertura Forzato",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutti i guerrieri del giocatore devono Andare in Copertura",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GIOCATORE IN OGNI MOMENTO. Tutti i guerrieri del giocatore devono Andare in Copertura.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Attacco A Sorpresa": {
        "nome": "Attacco A Sorpresa",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio" ,
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Combattimento Non Simultaneo",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il combattimento non è simultaneo. Prima risolvi l'Attacco dell'attaccante. Se il difensore è ferito, il combattimento termina. Altrimenti, si risolverà anche l'Attacco del difensore",
                "condizioni": [],
                "limitazioni": ["Entrambi i giocatori devono aver giocato tutte le carte relative a questo combattimento"]
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO. Il combattimento non è simultaneo. Prima risolvi l'Attacco dell'attaccante. Se il difensore è ferito, il combattimento termina. Altrimenti, si risolverà anche l'Attacco del difensore. Quanto sopra accade dopo che entrambi i giocatori hanno giocato tutte le carte relative a questo combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Mentalmente Forte": {
        "nome": "Mentalmente Forte",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Immune agli effetti dell'Oscura Simmetria",
                "tipo_effetto": "Immunita",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero diventerà immune agli effetti dell'Oscura Simmetria. Lascia questa carta vicino al guerriero",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO IN OGNI MOMENTO. Il guerriero diventerà immune agli effetti dell'Oscura Simmetria. Lascia questa carta vicino al guerriero.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Scoperto": {
        "nome": "Scoperto",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Rimuove Copertura",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero è stato scoperto e perde gli effetti della copertura. Gira la carta a faccia in su",
                "condizioni": ["Guerriero in copertura"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GUERRIERO IN COPERTURA IN OGNI MOMENTO. Il guerriero è stato scoperto e perde gli effetti della copertura. Gira la carta a faccia in su.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo su guerrieri in copertura"],
        "valore_strategico": 8,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Manifestazione Del Destino": {
        "nome": "Manifestazione Del Destino",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Continua",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Pesca Extra",
                "tipo_effetto": "Modificatore",
                "valore": 10,
                "statistica_target": "pesca",
                "descrizione_effetto": "Per il resto della partita, durante Tua Fase PESCARE, potrai pescare carte fino ad averne un massimo di 10. Ricordati che durante la Fase SCARTARE non potrai avere in mano più di 10. Scarta le eccedenti",
                "condizioni": [],
                "limitazioni": ["Massimo 10 carte durante la fase SCARTARE"]
            }
        ],
        "testo_carta": "GIOCABILE ALL'INIZIO DELLA TUA FASE \"PESCARE\". Per il resto della partita, durante Tua Fase \"PESCARE\", potrai pescare carte fino ad averne un massimo di 10. Ricordati che durante la Fase \"SCARTARE\" non potrai avere in mano più di 10. Scarta le eccedenti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Reintegrato": {
        "nome": "Reintegrato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Mercenario",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bonus Statistiche",
                "tipo_effetto": "Modificatore",
                "valore": 1,
                "statistica_target": "tutte",
                "descrizione_effetto": "La Corporazione ha rivalutato la sua posizione e ha deciso di reintegrarlo. Il guerriero potrà guadagnare Punti Promozione. Non viene più considerato un Mercenario e ottiene un +1 in C, S, A, V",
                "condizioni": ["Mercenario"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN MERCENARIO. La Corporazione ha rivalutato la sua posizione e ha deciso di reintegrarlo. Il guerriero potrà guadagnare Punti Promozione. Non viene più considerato un Mercenario e ottiene un +1 in C, S, A, V.",
        "flavour_text": "",
        "keywords": ["Mercenario"],
        # Il ramo che impone il vincolo cerca «Solo Mercenari»: con il «su» di troppo la
        # restrizione non veniva riconosciuta e la carta andava a 126 guerrieri su 136.
        "restrizioni": ["Solo Mercenari"],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Imboscata": {
        "nome": "Imboscata",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Combattimento Non Simultaneo",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il combattimento non è simultaneo. Prima risolvi l'attacco del difensore. Se l'attaccante è ferito, il combattimento è finito. Altrimenti, anche l'attaccante potrà risolvere il suo combattimento",
                "condizioni": [],
                "limitazioni": ["Accade dopo che entrambi hanno introdotto tutti i modificatori al combattimento"]
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO. Il combattimento non è simultaneo. Prima risolvi l'attacco del difensore. Se l'attaccante è ferito, il combattimento è finito. Altrimenti, anche l'attaccante potrà risolvere il suo combattimento. Quanto detto, comunque, accade dopo aver introdotto tutti i modificatori al combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 3,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Cambiamento Della Fortuna": {
        "nome": "Cambiamento Della Fortuna",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scambia Punti Destino",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Puoi scambiare la Tua Pila Punti Destino con quella dell'avversario",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Puoi scambiare la Tua Pila Punti Destino con quella dell'avversario.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Azione Evasiva": {
        "nome": "Azione Evasiva",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bonus Attacco",
                "tipo_effetto": "Modificatore",
                "valore": 2,
                "statistica_target": "attacco",
                "descrizione_effetto": "Il giocatore guadagna un +2 in A per questo combattimento",
                "condizioni": ["In Combattimento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DURANTE IL COMBATTIMENTO. Il giocatore guadagna un +2 in A per questo combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 4,
        "quantita": 7,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Comunicazione Errata": {
        "nome": "Comunicazione Errata",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Annulla Carta",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "La carta appena giocata non ha nessun effetto sul gioco. Viene immediatamente scartata",
                "condizioni": ["Carta appena giocata"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN GIOCATORE HA GIOCATO UNA QUALSIASI CARTA. La carta appena giocata non ha nessun effetto sul gioco. Viene immediatamente scartata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 1,
        "quantita_minima_consigliata": 3,
        "fondamentale": True
    },

    "Tattica D'Evasione": {
        "nome": "Tattica D'Evasione",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Bonus Attacco per Spesa",
                "tipo_effetto": "Modificatore",
                "valore": 1,
                "statistica_target": "attacco",
                "descrizione_effetto": "Il guerriero guadagna un +1 in A per ogni 2D spesi durante il combattimento. Questa carta rimane con il guerriero",
                "condizioni": ["Costo tre azioni"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GUERRIERO AL COSTO DI TRE AZIONI. Il guerriero guadagna un +1 in A per ogni 2D spesi durante il combattimento. Questa carta rimane con il guerriero.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 8,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Fuoco Mirato": {
        "nome": "Fuoco Mirato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Bonus Sparare per Spesa",
                "tipo_effetto": "Modificatore",
                "valore": 1,
                "statistica_target": "sparare",
                "descrizione_effetto": "Il guerriero guadagna un +1 in S per ogni 2D spesi durante il combattimento. Questa carta rimane con il guerriero",
                "condizioni": ["Costo tre azioni"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GUERRIERO AL COSTO DI TRE AZIONI. Il guerriero guadagna un +1 in S per ogni 2D spesi durante il combattimento. Questa carta rimane con il guerriero.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 8,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Addestramento Efficiente": {
        "nome": "Addestramento Efficiente",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Scambio Equipaggiamento",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Le carte Armi e Equipaggiamento possono essere scambiate tra i Tuoi guerrieri, indipendentemente dal fatto che facciano parte di una Squadra o di uno Schieramento",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCARE QUESTA CARTA COSTA UN'AZIONE. Le carte Armi e Equipaggiamento possono essere scambiate tra i Tuoi guerrieri, indipendentemente dal fatto che facciano parte di una Squadra o di uno Schieramento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Spia Nei Ranghi": {
        "nome": "Spia Nei Ranghi",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Avversario",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Spia Attivata",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "punti_promozione",
                "descrizione_effetto": "Il guerriero che ha compiuto l'impresa era una Tua Spia. Guadagni i Suoi Punti e il Tuo avversario dovrà scartare la carta del guerriero",
                "condizioni": ["Guerriero avversario ha appena guadagnato punti"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN GUERRIERO AVVERSARIO HA GUADAGNATO PUNTI PER AVER COMPLETATO UNA MISSIONE O UCCISO UNO DEI TUOI GUERRIERI. Il guerriero che ha compiuto l'impresa era una Tua Spia. Guadagni i Suoi Punti e il Tuo avversario dovrà scartare la carta del guerriero.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Influenza": {
        "nome": "Influenza",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Riduce Punti Destino Avversario",
                "tipo_effetto": "Modificatore",
                "valore": 1,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Per ogni punto D che spendi, l'avversario perderà 1D. Non potrai ridurre il suo numero di Punti Destino a zero o meno",
                "condizioni": [],
                "limitazioni": ["Non può ridurre i Punti Destino sotto zero"]
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GIOCATORE IN OGNI MOMENTO. Per ogni punto D che spendi, l'avversario perderà 1D. Non potrai ridurre il suo numero di Punti Destino a zero o meno.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 4,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Fuoco Automatico": {
        "nome": "Fuoco Automatico",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Raddoppia Bonus Arma",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "equipaggiamento",
                "descrizione_effetto": "Per questo combattimento, il bonus dato dall'Arma è raddoppiato",
                "condizioni": ["Guerriero con mitragliatrice, mitragliatrice leggera o mitragliatrice pesante"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO, SU UN GUERRIERO CHE USA UNA MITRAGLIATRICE, UNA MITRAGLIATRICE LEGGERA O UN MITRAGLIATOIRE PESANTE. Per questo combattimento, il bonus dato dall'Arma è raddoppiato.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo con mitragliatrici"],
        "valore_strategico": 8,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "L'Eletto": {
        "nome": "L'Eletto",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Oscura Legione"],
        "bersaglio": "Guerriero Avversario",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Assegna Carte",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "A questo guerriero possono essere assegnati i Doni dell'Oscura Simmetria di qualsiasi Apostolo",
                "condizioni": ["Guerriero dell'Oscura Legione"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GUERRIERO DELL'OSCURA LEGIONE IN OGNI MOMENTO. A questo guerriero possono essere assegnati i Doni dell'Oscura Simmetria di qualsiasi Apostolo.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Oscura Legione"],
        "valore_strategico": 10,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Ispirato": {
        "nome": "Ispirato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Azioni Extra",
                "tipo_effetto": "Modificatore",
                "valore": 3,
                "statistica_target": "azioni",
                "descrizione_effetto": "Potrai effettuare immediatamente tre Azioni escluso l'Attacco. Se giochi la carta durante il Tuo Turno, queste tre Azioni sono in aggiunta alle tre che Ti spettano di diritto",
                "condizioni": [],
                "limitazioni": ["Escluso l'Attacco"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Potrai effettuare immediatamente tre Azioni escluso l'Attacco. Se giochi la carta durante il Tuo Turno, queste tre Azioni sono in aggiunta alle tre che Ti spettano di diritto.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 9,
        "quantita_minima_consigliata": 3,
        "fondamentale": True
    },

    "Servizio Deferente": {
        "nome": "Servizio Deferente",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Capitol", "Bauhaus", "Imperiale", "Cybertronic", "Fratellanza"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Cambia Fazione",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero sarà, da adesso in poi, considerato come un membro della Corporazione Mishima, ma rimarrà legato contemporaneamente anche alla Corporazione di partenza",
                "condizioni": ["Doomtrooper non Mishima"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER, NON MISHIMA, IN OGNI MOMENTO. Il guerriero sarà, da adesso in poi, considerato come un membro della Corporazione Mishima, ma rimarrà legato contemporaneamente anche alla Corporazione di partenza.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Colpo Fortunato": {
        "nome": "Colpo Fortunato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bonus Sparare",
                "tipo_effetto": "Modificatore",
                "valore": 2,
                "statistica_target": "sparare",
                "descrizione_effetto": "Il guerriero guadagna un +2 sulla caratteristica S per questo combattimento",
                "condizioni": ["In Combattimento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DURANTE IL COMBATTIMENTO. Il guerriero guadagna un +2 sulla caratteristica S per questo combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 4,
        "quantita": 6,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Corrotto Dall'Oscurita": {
        "nome": "Corrotto Dall'Oscurita",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Converte in Eretico",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero è adesso, a tutti gli effetti, considerato un Eretico dell'Oscura Legione. Non è più un Doomtrooper. Tutte le carte che hanno effetto sugli Eretici, hanno effetto anche su questo guerriero, inoltre gli possono essere assegnate le carte DONI DELL'OSCURA LEGIONE",
                "condizioni": ["Doomtrooper"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER IN OGNI MOMENTO. Il guerriero è adesso, a tutti gli effetti, considerato un Eretico dell'Oscura Legione. Non è più un Doomtrooper. Tutte le carte che hanno effetto sugli Eretici, hanno effetto anche su questo guerriero, inoltre gli possono essere assegnate le carte DONI DELL'OSCURA LEGIONE.",
        "flavour_text": "",
        "keywords": ["Eretico"],
        "restrizioni": ["Solo Doomtroopers"],
        "valore_strategico": 7,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Essenza Di Moralita": {
        "nome": "Essenza Di Moralita",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Tutti i Guerrieri Avversari",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ferisce Seguaci",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutti i Seguaci di Demnogonis in gioco sono feriti e devono scartare tutte le loro carte dell'Oscura Simmetria",
                "condizioni": ["Avere un guerriero della Fratellanza nella squadra"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. DEVI AVERE UN GUERRIERO DELLA FRATELLANZA NELLA TUA SQUADRA. Tutti i Seguaci di Demnogonis in gioco sono feriti e devono scartare tutte le loro carte dell'Oscura Simmetria.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Richiede guerriero della Fratellanza", "Seguaci di Demnogonis"],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Maestro Corrotto": {
        "nome": "Maestro Corrotto",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Eretico",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Lancia Arte",
                "tipo_effetto": "Arte",
                "valore": "3D",
                "statistica_target": "",
                "descrizione_effetto": "Per il resto della partita, l'Eretico a cui è stata assegnata la carta può lanciare ogni incantesimo dell'Arte al costo di 3D",
                "condizioni": ["Eretico"],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE AD UN ERETICO IN OGNI MOMENTO. Per il resto della partita, l'Eretico a cui è stata assegnata la carta può lanciare ogni incantesimo dell'Arte al costo di 3D.",
        "flavour_text": "",
        "keywords": ['Eretico', "Abilita l'Arte"],
        "restrizioni": ["Solo Eretici"],
        "valore_strategico": 5,
        "quantita": 13,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Arte Della Pace": {
        "nome": "Arte Della Pace",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Lancia Arte",
                "tipo_effetto": "Arte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Per il resto della partita, il guerriero a cui è stata assegnata la carta, può lanciare ogni incantesimo dell'Arte non di combattimento",
                "condizioni": ["Guerriero della Fratellanza"],
                "limitazioni": ["Solo incantesimi non di combattimento"]
            }
        ],
        "testo_carta": "ASSEGNABILE AD OGNI GUERRIERO DELLA FRATELLANZA IN OGNI MOMENTO. Per il resto della partita, il guerriero a cui è stata assegnata la carta, può lanciare ogni incantesimo dell'Arte non di combattimento.",
        "flavour_text": "",
        "keywords": ["Abilita l'Arte"],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 6,
        "quantita": 13,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Addestramento Mistico": {
        "nome": "Addestramento Mistico",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Maestro in Arti",
                "tipo_effetto": "Arte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il membro della Fratellanza diventa un Maestro in tutte le ARTI. Questa carta rimane con il guerriero",
                "condizioni": ["Membro della Fratellanza", "Costo tre azioni"],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN MEMBRO DELLA FRATELLANZA AL COSTO DI TRE AZIONI. Il membro della Fratellanza diventa un Maestro in tutte le ARTI. Questa carta rimane con il guerriero.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 8,
        "quantita": 2,
        "quantita_minima_consigliata": 3,
        "fondamentale": False
    },

    "Malfunzionamento": {
        "nome": "Malfunzionamento",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scarta Equipaggiamento",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Scegli un'Arma o un Equipaggiamento di un guerriero avversario e scartala",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GUERRIERO IN OGNI MOMENTO. Scegli un'Arma o un Equipaggiamento di un guerriero avversario e scartala.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 8,
        "quantita_minima_consigliata": 3,
        "fondamentale": True
    },

    "Battesimo Dell'Onore": {
        "nome": "Battesimo Dell'Onore",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Mishima", "Bauhaus", "Imperiale", "Capitol"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Cambia Fazione",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero sarà considerato, d'ora in poi, un membro della Fratellanza, ma rimarrà legato contemporaneamente anche alla Corporazione di partenza. Questa carta non gli conferisce l'abilità di lanciare Incantesimi",
                "condizioni": ["Doomtrooper non affiliato alla Fratellanza o alla Cybertronic"],
                "limitazioni": ["Non conferisce abilità di lanciare Incantesimi"]
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER NON AFFILIATO ALLA FRATELLANZA O ALLA CYBERTRONIC, IN OGNI MOMENTO. Il guerriero sarà considerato, d'ora in poi, un membro della Fratellanza, ma rimarrà legato contemporaneamente anche alla Corporazione di partenza. Questa carta non gli conferisce l'abilità di lanciare Incantesimi.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Empatia Di Premonizione": {
        "nome": "Empatia Di Premonizione",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Lancia Arte di Premonizione",
                "tipo_effetto": "Arte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero potrà, d'ora in poi, lanciare gli Incantesimi ARTE DELLA PREMONIZIONE",
                "condizioni": ["Doomtrooper"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER IN OGNI MOMENTO. Il guerriero potrà, d'ora in poi, lanciare gli Incantesimi ARTE DELLA PREMONIZIONE.",
        "flavour_text": "",
        "keywords": ["Abilita l'Arte"],
        "restrizioni": [],
        "valore_strategico": 2,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Empatia Esorcista": {
        "nome": "Empatia Esorcista",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Lancia Arte dell'Esorcismo",
                "tipo_effetto": "Arte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero potrà, d'ora in poi, lanciare gli Incantesimi ARTE DELL'ESORCISMO",
                "condizioni": ["Doomtrooper"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER IN OGNI MOMENTO. Il guerriero potrà, d'ora in poi, lanciare gli Incantesimi ARTE DELL'ESORCISMO.",
        "flavour_text": "",
        "keywords": ["Abilita l'Arte"],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Stigmate": {
        "nome": "Stigmate",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Eretico",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Riceve Doni Senza Costo",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il Dono in suo possesso gli ha corrotto irrimediabilmente l'anima, e non potrà mai essere convertito. Questo guerriero potrà, d'ora in poi, ricevere qualsiasi Dono di qualsiasi Apostolo senza consumare Azioni",
                "condizioni": ["Eretico già in possesso di un Dono"],
                "limitazioni": ["Non può essere convertito"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN ERETICO GIÀ IN POSSESSO DI UN DONO, IN OGNI MOMENTO. Il Dono in suo possesso gli ha corrotto irrimediabilmente l'anima, e non potrà mai essere convertito. Questo guerriero potrà, d'ora in poi, ricevere qualsiasi Dono di qualsiasi Apostolo senza consumare Azioni.",
        "flavour_text": "",
        "keywords": ["Eretico"],
        "restrizioni": ["Solo Eretici"],
        "valore_strategico": 6,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Carma Positivo": {
        "nome": "Carma Positivo",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Aggiunge Punti Destino",
                "tipo_effetto": "Modificatore",
                "valore": 10,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Aggiungi 10D nella Pila Destino",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Aggiungi 10D nella Pila Destino.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 3,
        "quantita_minima_consigliata": 2,
        "fondamentale": True
    },

    "Quartier Generale Segreto": {
        "nome": "Quartier Generale Segreto",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Continua",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "5D per turno",
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Spendi 5D e introduci questa carta al costo di un'Azione. Se non hai nessun guerriero in gioco, l'avversario non può attaccarti. Devi spendere, ogni Turno, 5D durante la Tua Fase PESCARE per tenere questa carta in gioco",
                "condizioni": ["Nessun guerriero in gioco"],
                "limitazioni": ["Costo di mantenimento 5D per turno", "Se non hai nessun guerriero l'avversario non può attaccarti"]
            }
        ],
        "testo_carta": "Spendi 5D e introduci questa carta al costo di un'Azione. Se non hai nessun guerriero in gioco, l'avversario non può attaccarti. Devi spendere, ogni Turno, 5D durante la Tua Fase \"PESCARE\" per tenere questa carta in gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ricerca Celere": {
        "nome": "Ricerca Celere",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Cerca Carta nel Mazzo",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Cerca, all'interno del Tuo mazzo, una carta. Quando l'hai trovata tienila in mano e mescola nuovamente il mazzo",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO, DURANTE IL TUO TURNO. Cerca, all'interno del Tuo mazzo, una carta. Quando l'hai trovata tienila in mano e mescola nuovamente il mazzo.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 5,
        "quantita_minima_consigliata": 3,
        "fondamentale": True
    },

    # Inquisition

    # Modulo 6: Carte Speciali Doomtrooper (32-39)

# Modulo 7: Carte Speciali Doomtrooper (40-46)

    "Falso": {
        "nome": "Falso",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Qualsiasi Reliquia",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "La Reliquia è un falso e deve essere scartata",
                "condizioni": ["Giocabile su qualsiasi Reliquia, in ogni momento, anche se non sei un famoso collezionista"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI RELIQUIA, IN OGNI MOMENTO, ANCHE SE NON SEI UN FAMOSO COLLEZIONISTA. La Reliquia è un falso e deve essere scartata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 6,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Dissensi Interni": {
        "nome": "Dissensi Interni",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Megacorporazione (non la Fratellanza)",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Scegli una Megacorporazione (non la Fratellanza). Quando questa carta è in gioco, i guerrieri di quella Corporazione possono attaccarsi tra loro",
                "condizioni": ["Giocabile in ogni momento. Questa carta rimane in gioco"],
                "limitazioni": ["Non applicabile alla Fratellanza"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO. Scegli una Megacorporazione (non la Fratellanza). Quando questa carta è in gioco, i guerrieri di quella Corporazione possono attaccarsi tra loro.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ferita Mortale": {
        "nome": "Ferita Mortale",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Qualsiasi guerriero ferito",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Uccide Automaticamente",
                "tipo_effetto": "Combattimento",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero ferito è ucciso. Guadagni i punti normalmente. Non puoi giocare questa carta su un Tuo guerriero. Se più di un giocatore usa questa carta sullo stesso guerriero contemporaneamente dividi i Punti equamente",
                "condizioni": ["Giocabile su un qualsiasi guerriero ferito, in ogni momento tranne che in combattimento"],
                "limitazioni": ["Non puoi giocarla su un tuo guerriero"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN QUALSIASI GUERRIERO FERITO, IN OGNI MOMENTO TRANNE CHE IN COMBATTIMENTO. Il guerriero ferito è ucciso. Guadagni i punti normalmente. Non puoi giocare questa carta su un Tuo guerriero. Se più di un giocatore usa questa carta sullo stesso guerriero contemporaneamente dividi i Punti equamente.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 3,
        "quantita_minima_consigliata": 2,
        "fondamentale": True
    },

    "Distratto": {
        "nome": "Distratto",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero che abbia un'abilità di immunità",
        "durata":  "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero colpito non è immune all'Arte e/o alle carte dell'Oscura Simmetria per questo combattimento",
                "condizioni": ["Giocabile durante il combattimento su un guerriero che abbia un'abilità di immunità"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO SU UN GUERRIERO CHE ABBIA UN'ABILITÀ DI IMMUNITÀ. Il guerriero colpito non è immune all'Arte e/o alle carte dell'Oscura Simmetria per questo combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 7,
        "quantita": 18,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Appropriazione": {
        "nome": "Appropriazione",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Carta in gioco",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Assegna Carte",
                "tipo_effetto": "Carte",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Puoi impadronirti di una carta in gioco e usarla immediatamente per equipaggiare un Tuo guerriero. L'ICONA del destinatario deve essere rispettata. Rendi la carta al suo possessore alla fine della partita",
                "condizioni": ["Giocabile in ogni momento"],
                "limitazioni": ["L'ICONA del destinatario deve essere rispettata", "La carta va restituita a fine partita"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Puoi impadronirti di una carta in gioco e usarla immediatamente per equipaggiare un Tuo guerriero. L'ICONA del destinatario deve essere rispettata. Rendi la carta al suo possessore alla fine della partita.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Deve rispettare l'ICONA del destinatario"],
        "valore_strategico": 10,
        "quantita": 4,
        "quantita_minima_consigliata": 3,
        "fondamentale": True
    },

    "Attrazione": {
        "nome": "Attrazione",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Due Doomtrooper in gioco",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Scegli due Doomtrooper in gioco. Finché questa carta è in gioco, i due non si possono attaccare o danneggiare l'un l'altro. Se uno dei due guerrieri è scartato, questa carta è scartata con lui",
                "condizioni": ["Giocabile in ogni momento. Questa carta rimane in gioco"],
                "limitazioni": ["Se uno dei due guerrieri è scartato, la carta viene scartata"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO. Scegli due Doomtrooper in gioco. Finché questa carta è in gioco, i due non si possono attaccare o danneggiare l'un l'altro. Se uno dei due guerrieri è scartato, questa carta è scartata con lui.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 3,
        "quantita": 15,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Corve": {
        "nome": "Corve",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero con Valore 4 o meno",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "1D per turno",
                "statistica_target": "",
                "descrizione_effetto": "Mentre la Corvè è in gioco, guadagni 1D durante la Tua Fase Pescare per ogni guerriero con Valore 4 o meno che hai in gioco. Puoi avere una sola Corvè alla volta in gioco",
                "condizioni": ["Giocabile in ogni momento. Questa carta rimane in gioco"],
                "limitazioni": ["Puoi avere una sola Corvè alla volta in gioco"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO. Mentre la Corvè è in gioco, guadagni 1D durante la Tua Fase Pescare per ogni guerriero con Valore 4 o meno che hai in gioco. Puoi avere una sola Corvè alla volta in gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Massimo una Corvè per volta in gioco"],
        "valore_strategico": 1,
        "quantita": 20,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Rifornimenti Interrotti": {
        "nome": "Rifornimenti Interrotti",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Qualsiasi giocatore",
        "durata": "Fino Fine Turno",
        "timing": "Duranta la Fase Pescare",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Il giocatore non può pescare carte in questo Turno",
                "condizioni": ["Giocabile su qualsiasi giocatore durante la sua fase pescare, prima che peschi qualsiasi carta"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI GIOCATORE DURANTE LA SUA FASE PESCARE, PRIMA CHE PESCHI QUALSIASI CARTA. Il giocatore non può pescare carte in questo Turno.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 2,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Saccheggio E Devastazione": {
        "nome": "Saccheggio E Devastazione",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "20D o 3 Azioni",
                "statistica_target": "",
                "descrizione_effetto": "Puoi guadagnare 20D, oppure prendere un guerriero non-Personalità dalla Tua Collezione (aggiungilo alla Tua Squadra o Schieramento), oppure prendere una carta Equipaggiamento dal Tuo mazzo di carte da Pescare (per equipaggiare subito un guerriero che possa usarla)",
                "condizioni": ["Giocabile al costo di tre azioni"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI TRE AZIONI. Puoi guadagnare 20D, oppure prendere un guerriero non-Personalità dalla Tua Collezione (aggiungilo alla Tua Squadra o Schieramento), oppure prendere una carta Equipaggiamento dal Tuo mazzo di carte da Pescare (per equipaggiare subito un guerriero che possa usarla).",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Non utilizzabile da Personalita"],
        "valore_strategico": 10,
        "quantita": 3,
        "quantita_minima_consigliata": 2,
        "fondamentale": True
    },

    "Riconoscimento": {
        "nome": "Riconoscimento",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Qualsiasi Doomtrooper",
        "durata": "Permanente",
        "timing": "Dopo Uccisione",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Aumenta effetto",
                "tipo_effetto": "Modificatore",
                "valore": "+3",
                "statistica_target": "sparare",
                "descrizione_effetto": "Il guerriero in questione guadagna un +3 in A e un +1 in V. Non c'è limite al numero di Riconoscimenti che un guerriero può ricevere",
                "condizioni": ["Giocabile su qualsiasi Doomtrooper, subito dopo che ha ucciso un guerriero con un valore maggiore"],
                "limitazioni": []
            },
            {
                "nome_effetto": "Aumenta effetto",
                "tipo_effetto": "Modificatore",
                "valore": "+1",
                "statistica_target": "valore",
                "descrizione_effetto": "Il guerriero guadagna +1 in V",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN QUALSIASI DOOMTROOPER, SUBITO DOPO CHE HA UCCISO UN GUERRIERO CON UN VALORE MAGGIORE. QUESTA CARTA RESTA CON IL GUERRIERO. Il guerriero in questione guadagna un +3 in A e un +1 in V. Non c'è limite al numero di Riconoscimenti che un guerriero può ricevere.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 7,
        "quantita": 5,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Onorificenza": {
        "nome": "Onorificenza",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Qualsiasi Doomtrooper",
        "durata": "Permanente",
        "timing": "Dopo Uccisione",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Aumenta effetto",
                "tipo_effetto": "Modificatore",
                "valore": "+3",
                "statistica_target": "sparare",
                "descrizione_effetto": "Il Doomtrooper guadagna un +3 in S e un +1 in V. Non c'è limite al numero di Onorificenze che un guerriero può ricevere",
                "condizioni": ["Giocabile su qualsiasi Doomtrooper immediatamente dopo che ha ucciso un guerriero di valore maggiore"],
                "limitazioni": []
            },
            {
                "nome_effetto": "Aumenta effetto",
                "tipo_effetto": "Modificatore",
                "valore": "+1",
                "statistica_target": "valore",
                "descrizione_effetto": "Il guerriero guadagna +1 in V",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI DOOMTROOPER IMMEDIATAMENTE DOPO CHE HA UCCISO UN GUERRIERO DI VALORE MAGGIORE. QUESTA CARTA RIMANE CON IL GUERRIERO. Il Doomtrooper guadagna un +3 in S e un +1 in V. Non c'è limite al numero di Onorificenze che un guerriero può ricevere.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 7,
        "quantita": 11,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ferocia": {
        "nome": "Ferocia",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Qualsiasi guerriero durante il combattimento",
        "durata":  "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Uccide Automaticamente",
                "tipo_effetto": "Combattimento",
                "valore": "",
                "statistica_target": "combattimento",
                "descrizione_effetto": "Se il valore di Attacco complessivo (C+S) di questo guerriero è più del doppio del valore A del suo avversario, allora viene direttamente ucciso, invece che ferito",
                "condizioni": ["Giocabile su qualsiasi guerriero durante il combattimento"],
                "limitazioni": ["Il valore di Attacco complessivo deve essere più del doppio del valore A dell'avversario"]
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI GUERRIERO DURANTE IL COMBATTIMENTO. Se il valore di Attacco complessivo (C+S) di questo guerriero è più del doppio del valore A del suo avversario, allora viene direttamente ucciso, invece che ferito.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 19,
        "quantita_minima_consigliata": 3,
        "fondamentale": True
    },

    "Tasse": {
        "nome": "Tasse",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Ogni giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "3D per guerriero",
                "statistica_target": "",
                "descrizione_effetto": "Ogni giocatore deve pagarti 3D per ogni guerriero che ha nella sua Squadra e nel suo Schieramento. Se un giocatore non ha D a sufficienza, prendi gli altri D dalla pila comune",
                "condizioni": ["Giocabile al costo di un'azione"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Ogni giocatore deve pagarti 3D per ogni guerriero che ha nella sua Squadra e nel suo Schieramento. Se un giocatore non ha D a sufficienza, prendi gli altri D dalla pila comune.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 2,
        "fondamentale": True
    },

    "Menzione D'Onore": {
        "nome": "Menzione D'Onore",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Qualsiasi Doomtrooper",
        "durata": "Permanente",
        "timing": "Dopo Uccisione",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Aumenta effetto",
                "tipo_effetto": "Modificatore",
                "valore": "+3",
                "statistica_target": "combattimento",
                "descrizione_effetto": "Il Doomtrooper in questione guadagna un +3 in C e un +1 in V. Non c'è limite al numero di Menzioni d'Onore che un guerriero può ricevere",
                "condizioni": ["Giocabile su qualsiasi Doomtrooper immediatamente dopo che ha ucciso un guerriero di valore maggiore"],
                "limitazioni": []
            },
            {
                "nome_effetto": "Aumenta effetto",
                "tipo_effetto": "Modificatore",
                "valore": "+1",
                "statistica_target": "valore",
                "descrizione_effetto": "Il guerriero guadagna +1 in V",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI DOOMTROOPER IMMEDIATAMENTE DOPO CHE HA UCCISO UN GUERRIERO DI VALORE MAGGIORE. QUESTA CARTA RIMANE CON IL GUERRIERO. Il Doomtrooper in questione guadagna un +3 in C e un +1 in V. Non c'è limite al numero di Menzioni d'Onore che un guerriero può ricevere.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtrooper"],
        "valore_strategico": 7,
        "quantita": 10,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Riserve Segrete": {
        "nome": "Riserve Segrete",
        "valore": "",
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "Puoi subito pescare tante carte quante Te ne servono per arrivare a 7",
                "condizioni": ["Giocabile in ogni momento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Puoi subito pescare tante carte quante Te ne servono per arrivare a 7.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 13,
        "quantita_minima_consigliata": 4,
        "fondamentale": True
    },

    "Formazione Serrata": {
        "nome": "Formazione Serrata",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Azione",
                "tipo_effetto": "Modificatore",
                "valore": "+2 in C, S, A e V",
                "statistica_target": "tutte",
                "descrizione_effetto": "Mentre la carta è in gioco, copie di questo guerriero possono unire le loro forze alle sue. Il gruppo combatte come un singolo guerriero e usa le caratteristiche originali, con un +2 in C, S, A e V per ogni guerriero in più nel gruppo",
                "condizioni": ["Guerriero non-Personalità"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO, SU QUALSIASI GUERRIERO NON-PERSONALITÀ, QUESTA CARTA RIMANE IN GIOCO. Mentre la carta è in gioco, copie di questo guerriero possono unire le loro forze alle sue. Il gruppo combatte come un singolo guerriero e usa le caratteristiche originali, con un +2 in C, S, A e V per ogni guerriero in più nel gruppo.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Non utilizzabile da Personalita"],
        "valore_strategico": 10,
        "quantita": 18,
        "quantita_minima_consigliata": 2,
        "fondamentale": True
    },

    "Scetticismo": {
        "nome": "Scetticismo",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Mentre è in gioco, i guerrieri della Fratellanza possono essere Attaccati dai Doomtrooper. Tuttavia i guerrieri della Fratellanza non possono Attaccare i Doomtrooper né possono Attaccarsi tra loro",
                "condizioni": [],
                "limitazioni": ["Guerrieri della Fratellanza non possono attaccare Doomtrooper o tra loro"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO. Mentre è in gioco, i guerrieri della Fratellanza possono essere Attaccati dai Doomtrooper. Tuttavia i guerrieri della Fratellanza non possono Attaccare i Doomtrooper né possono Attaccarsi tra loro.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 7,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Maledizione Eterna": {
        "nome": "Maledizione Eterna",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero della Fratellanza",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Immune agli effetti delle carte Speciali",
                "tipo_effetto": "Immunita",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero non potrà più essere influenzato da altre carte Speciali a parte questa o da altre carte che la cancellino. Tutte le carte Speciali attualmente in gioco sul guerriero colpito, sono scartate",
                "condizioni": ["Guerriero della Fratellanza"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI GUERRIERO DELLA FRATELLANZA, IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO. Il guerriero non potrà più essere influenzato da altre carte Speciali a parte questa o da altre carte che la cancellino. Tutte le carte Speciali attualmente in gioco sul guerriero colpito, sono scartate.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 10,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Trasfigurazione": {
        "nome": "Trasfigurazione",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Eretico",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Converte in Seguace",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "L'Eretico è Trasfigurato. Togli la carta dell'Eretico e metti al suo posto un qualsiasi SEGUACE DI ALGEROTH NON-PERSONALITÀ preso dal Tuo mazzo di carte da Pescare. Devi pagare il normale V del SEGUACE in D",
                "condizioni": ["Eretico"],
                "limitazioni": ["Deve pagare il costo in D del Seguace"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO SU QUALSIASI ERETICO. L'Eretico è Trasfigurato. Togli la carta dell'Eretico e metti al suo posto un qualsiasi SEGUACE DI ALGEROTH NON-PERSONALITÀ preso dal Tuo mazzo di carte da Pescare. Devi pagare il normale V del SEGUACE in D.",
        "flavour_text": "",
        "keywords": ["Eretico", "Seguace di Algeroth"],
        "restrizioni": ["Solo Eretici"],
        "valore_strategico": 3,
        "quantita": 13,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Essenza Di Rettitudine": {
        "nome": "Essenza Di Rettitudine",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Eretico",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scarta Doni dell'Oscura Simmetria",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutti gli Eretici in gioco devono scartare i loro Doni dell'Oscura Simmetria",
                "condizioni": ["Avere un guerriero della Fratellanza nella squadra"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. DEVI AVERE UN GUERRIERO DELLA FRATELLANZA NELLA TUA SQUADRA. Tutti gli Eretici in gioco devono scartare i loro Doni dell'Oscura Simmetria.",
        "flavour_text": "",
        "keywords": ["Eretico"],
        "restrizioni": ["Richiede guerriero della Fratellanza"],
        "valore_strategico": 4,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Mortificazione": {
        "nome": "Mortificazione",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Guerriero della Fratellanza",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Uccide Automaticamente",
                "tipo_effetto": "Combattimento",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero ha imparato l'Arte segreta della Mortificazione. Gli avversari feriti in combattimento Corpo a Corpo sono automaticamente morti. NON DIVENTA COMUNQUE UN MORTIFICATOR",
                "condizioni": ["Guerriero della Fratellanza", "Costo due azioni"],
                "limitazioni": ["Solo in combattimento Corpo a Corpo"]
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI GUERRIERO DELLA FRATELLANZA AL COSTO DI DUE AZIONI. QUESTA CARTA RIMANE IN GIOCO. Il guerriero ha imparato l'Arte segreta della Mortificazione. Gli avversari feriti in combattimento Corpo a Corpo sono automaticamente morti. NON DIVENTA COMUNQUE UN MORTIFICATOR.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 3,
        "quantita": 12,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Il Primo Direttorato": {
        "nome": "Il Primo Direttorato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Guerriero della Fratellanza",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Lancia Arte",
                "tipo_effetto": "Arte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Mentre il Primo Direttorato (i Mistici) è in gioco, tutti i Tuoi guerrieri della Fratellanza possono lanciare tutti gli incantesimo dell'Arte",
                "condizioni": ["Costo un'azione"],
                "limitazioni": []
            }
        ],
        "testo_carta": "PUOI ASSEGNARLO ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. QUESTA CARTA RIMANE IN GIOCO. Mentre il Primo Direttorato (i Mistici) è in gioco, tutti i Tuoi guerrieri della Fratellanza possono lanciare tutti gli incantesimo dell'Arte.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 10,
        "quantita": 3,
        "quantita_minima_consigliata": 3,
        "fondamentale": True
    },

    "L'Anno Della Catastrofe": {
        "nome": "L'Anno Della Catastrofe",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "5D",
                "statistica_target": "",
                "descrizione_effetto": "Devi spendere 5D per introdurre in gioco questa carta. Una volta giocata, tutte le carte Equipaggiamento in gioco di tutti i giocatori sono scartate e non se ne possono introdurre altre finché questa carta rimane in gioco",
                "condizioni": ["Costo tre azioni", "Costo 5D"],
                "limitazioni": ["Tutte le carte Equipaggiamento scartate", "Non si possono introdurre nuove carte Equipaggiamento"]
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI TRE AZIONI. QUESTA CARTA RIMANE IN GIOCO. Devi spendere 5D per introdurre in gioco questa carta. Una volta giocata, tutte le carte Equipaggiamento in gioco di tutti i giocatori sono scartate e non se ne possono introdurre altre finché questa carta rimane in gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "L'Ira Di Algeroth": {
        "nome": "L'Ira Di Algeroth",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scarta Equipaggiamento",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutte le carte Equipaggiamento in gioco, sono scartate, eccetto quelle che sono nelle mani dei SEGUACI DI ALGEROTH",
                "condizioni": [],
                "limitazioni": ["Eccetto equipaggiamento dei Seguaci di Algeroth"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutte le carte Equipaggiamento in gioco, sono scartate, eccetto quelle che sono nelle mani dei SEGUACI DI ALGEROTH.",
        "flavour_text": "",
        "keywords": ["Seguace di Algeroth"],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Maledizione Di Algeroth": {
        "nome": "Maledizione Di Algeroth",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scarta Carte Speciali",
                "tipo_effetto": "Modificatore",
                "valore": "4D per carta",
                "statistica_target": "",
                "descrizione_effetto": "Puoi subito scartare una carta Speciale attualmente in gioco. Per ogni 4D che spendi, puoi scartare un'altra carta Speciale in gioco",
                "condizioni": ["Avere un Seguace di Algeroth nello schieramento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO SE HAI UN SEGUACE DI ALGEROTH NEL TUO SCHIERAMENTO. Puoi subito scartare una carta Speciale attualmente in gioco. Per ogni 4D che spendi, puoi scartare un'altra carta Speciale in gioco.",
        "flavour_text": "",
        "keywords": ["Seguace di Algeroth"],
        "restrizioni": ["Richiede Seguace di Algeroth nello schieramento"],
        "valore_strategico": 7,
        "quantita": 18,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },


    "Il Terzo Direttorato": {
        "nome": "Il Terzo Direttorato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Guerriero della Fratellanza",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Modifica Azione",
                "tipo_effetto": "Modificatore",
                "valore": 1,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Mentre il Terzo Direttorato (la Missione) è in gioco, guadagni 1D durante la Tua Fase Pescare, per ogni guerriero della Fratellanza attualmente in gioco, anche quelli controllati da altri giocatori",
                "condizioni": ["Costo un'azione"],
                "limitazioni": []
            }
        ],
        "testo_carta": "PUOI AGGIUNGERE QUESTA CARTA ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. QUESTA CARTA RIMANE IN GIOCO. Mentre il Terzo Direttorato (la Missione) è in gioco, guadagni 1D durante la Tua Fase Pescare, per ogni guerriero della Fratellanza attualmente in gioco, anche quelli controllati da altri giocatori.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 10,
        "quantita": 4,
        "quantita_minima_consigliata": 2,
        "fondamentale": True
    },

    "Supporto Tattico": {
        "nome": "Supporto Tattico",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Rinforzo Squadra",
                "tipo_effetto": "Modificatore",
                "valore": "2D per punto V del rinforzo",
                "statistica_target": "combattimento e sparare",
                "descrizione_effetto": "Al costo di 2D per ogni punto V del rinforzo, un compagno della Squadra del guerriero può vedere la situazione e si unisce a lui in battaglia. Compagni che non sono nel gruppo dell'Oscura Legione e viceversa. Il gruppo somma i valori di C e S. L'avversario può colpire solo uno del gruppo durante il combattimento",
                "condizioni": ["In Combattimento"],
                "limitazioni": ["Escluso Oscura Legione", "L'avversario può colpire solo uno del gruppo"]
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI GUERRIERO DURANTE IL COMBATTIMENTO. Al costo di 2D per ogni punto V del rinforzo, un compagno della Squadra del guerriero può vedere la situazione e si unisce a lui in battaglia. Compagni che non sono nel gruppo dell'Oscura Legione e viceversa. Il gruppo somma i valori di C e S. L'avversario può colpire solo uno del gruppo durante il combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 7,
        "quantita": 14,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "Evocazione Essenziale": {
        "nome": "Evocazione Essenziale",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Guerriero della Fratellanza",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Lancia Arte",
                "tipo_effetto": "Arte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Puoi cercare nel Tuo mazzo di carte Scartate, senza pagare alcun D, per trovare la carta del tipo segnato sulla carta Arte d'Evocazione, o cercare nel Tuo mazzo di carte da Pescare al costo indicato per cercarle nel mazzo Scartate",
                "condizioni": ["Guerriero usando Arte d'Evocazione"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN TUO GUERRIERO MENTRE STA USANDO UN'ARTE D' EVOCAZIONE. Puoi cercare nel Tuo mazzo di carte Scartate, senza pagare alcun D, per trovare la carta del tipo segnato sulla carta Arte d'Evocazione, o cercare nel Tuo mazzo di carte da Pescare al costo indicato per cercarle nel mazzo Scartate.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 6,
        "quantita": 10,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Essenza Di Integrita": {
        "nome": "Essenza Di Integrita",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio":  "Guerriero della Fratellanza",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ferisce Seguaci",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutti i Seguaci di Semai in gioco sono feriti e devono scartare tutte le loro carte dell'Oscura Simmetria",
                "condizioni": ["Avere un guerriero della Fratellanza nella squadra"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. DEVI AVERE UN GUERRIERO DELLA FRATELLANZA NELLA TUA SQUADRA. Tutti i Seguaci di Semai in gioco sono feriti e devono scartare tutte le loro carte dell'Oscura Simmetria.",
        "flavour_text": "",
        "keywords": ["Seguace di Semai"],
        "restrizioni": ["Richiede guerriero della Fratellanza"],
        "valore_strategico": 1,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Incantesimo Preferito": {
        "nome": "Incantesimo Preferito",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ripete Incantesimo",
                "tipo_effetto": "Arte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "L'incantesimo che è appena stato lanciato ritorna in mano a chi lo ha giocato. Questa carta non ha effetto su incantesimi che devono essere eliminati dal gioco dopo l'uso",
                "condizioni": ["Incantesimo appena lanciato"],
                "limitazioni": ["Non funziona su incantesimi eliminati dopo l'uso"]
            }
        ],
        "testo_carta": "GIOCABILE SUBITO DOPO CHE UN INCANTESIMO DELL'ARTE È STATO GIOCATO. L'incantesimo che è appena stato lanciato ritorna in mano a chi lo ha giocato. QUESTA CARTA NON HA EFFETTO SU INCANTESIMI CHE DEVONO ESSERE ELIMINATI DAL GIOCO DOPO L'USO.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 18,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Depredato": {
        "nome": "Depredato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Avversario",
        "durata": "Istantanea",
        "timing": "In Combattimento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Prende Equipaggiamento",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Puoi prendere una carta Equipaggiamento del guerriero ucciso per equipaggiare un Tuo guerriero. Il CORNA DI LEGAME del nuovo possessore è irrilevante. Alla fine del gioco, rendi la carta al suo possessore!",
                "condizioni": ["Guerriero ha appena ucciso un altro"],
                "limitazioni": ["Deve restituire la carta a fine gioco"]
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE IL TUO GUERRIERO NE HA UCCISO UN ALTRO IN COMBATTIMENTO. Puoi prendere una carta Equipaggiamento del guerriero ucciso per equipaggiare un Tuo guerriero. Il CORNA DI LEGAME del nuovo possessore è irrilevante. Alla fine del gioco, rendi la carta al suo possessore!",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 3,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "La Desolazione Di Thadeus": {
        "nome": "La Desolazione Di Thadeus",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Quando questa carta è in gioco, i guerrieri non possono andare in Copertura. Arida e sterile, questa landa desolata offre ben pochi ripari naturali",
                "condizioni": [],
                "limitazioni": ["I guerrieri non possono andare in Copertura"]
            }
        ],
        "testo_carta": "GIOCABILE IN QUALSIASI MOMENTO. QUESTA CARTA RIMANE IN GIOCO. Quando questa carta è in gioco, i guerrieri non possono andare in Copertura. Arida e sterile, questa landa desolata offre ben pochi ripari naturali.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 20,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Tangente": {
        "nome": "Tangente",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Fino Fine Turno",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Tassa su Fratellanza",
                "tipo_effetto": "Modificatore",
                "valore": "2D per guerriero",
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Ogni giocatore Ti deve dare 2D per ogni guerriero della Fratellanza nella sua Squadra (non Schieramento). Se un giocatore non ha abbastanza D, prendi il resto dalla pila comune dopodiché scarta questa carta",
                "condizioni": ["Costo un'azione"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Ogni giocatore Ti deve dare 2D per ogni guerriero della Fratellanza nella sua Squadra (non Schieramento). Se un giocatore non ha abbastanza D, prendi il resto dalla pila comune dopodiché scarta questa carta.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 10,
        "quantita": 7,
        "quantita_minima_consigliata": 4,
        "fondamentale": True
    },

    "Empatia Cinetica": {
        "nome": "Empatia Cinetica",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Lancia Arte della Cinetica",
                "tipo_effetto": "Arte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero potrà, d'ora in poi, lanciare gli Incantesimi ARTE DELLA CINETICA",
                "condizioni": ["Doomtrooper"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER IN OGNI MOMENTO. Il guerriero potrà, d'ora in poi, lanciare gli Incantesimi ARTE DELLA CINETICA.",
        "flavour_text": "",
        "keywords": ["Abilita l'Arte"],
        "restrizioni": ["Solo Doomtroopers"],
        "valore_strategico": 1,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Cecchino": {
        "nome": "Cecchino",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Personalita",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "4D",
                "statistica_target": "",
                "descrizione_effetto": "Se può partecipare al combattimento. La Personalità è il bersaglio dell'Attacco di Cecchino. Il possessore della Personalità, ogni Turno, deve spendere 4D durante la sua Fase Pescare, prima di pescare ogni carta, oppure viene ucciso. Se la Personalità muore, guadagni i Punti. Più carte Cecchino possono essere giocate contemporaneamente",
                "condizioni": ["Personalità", "Costo due azioni"],
                "limitazioni": ["Può partecipare al combattimento"]
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI PERSONALITÀ AL COSTO DI DUE AZIONI, SE PUÒ PARTECIPARE AL COMBATTIMENTO. La Personalità è il bersaglio dell'Attacco di Cecchino. Il possessore della Personalità, ogni Turno, deve spendere 4D durante la sua Fase Pescare, prima di pescare ogni carta, oppure viene ucciso. Se la Personalità muore, guadagni i Punti. Più carte Cecchino possono essere giocate contemporaneamente.",
        "flavour_text": "",
        "keywords": ["Personalita"],
        "restrizioni": ["Solo Personalita"],
        "valore_strategico": 1,
        "quantita": 5,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Situazione Disperata": {
        "nome": "Situazione Disperata",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Guadagna Punti Destino",
                "tipo_effetto": "Modificatore",
                "valore": "25D",
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Ogni giocatore può guadagnare 25D se vuole. Essi vengono sistemati separati dalla Pila dei Punti Destino e non possono mai essere toccati dagli altri giocatori. Per il resto del gioco, il giocatore che prende i 25D non può più compiere Azioni di Meditazione",
                "condizioni": [],
                "limitazioni": ["25D separati e intoccabili", "Non può più compiere Azioni di Meditazione"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Ogni giocatore può guadagnare 25D se vuole. Essi vengono sistemati separati dalla Pila dei Punti Destino e non possono mai essere toccati dagli altri giocatori. Per il resto del gioco, il giocatore che prende i 25D non può più compiere Azioni di Meditazione.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Lotta Senza Quartiere": {
        "nome": "Lotta Senza Quartiere",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": "2D extra per attacco",
                "statistica_target": "combattimento",
                "descrizione_effetto": "Tutti i giocatori possono compiere più di un'Azione di Attacco fino all'inizio del Tuo prossimo Turno. Ogni Attacco extra costa 2D. Un giocatore non può eseguire più Azioni di Attacco di quante ne abbia a disposizione. Ogni Attacco viene risolto separatamente",
                "condizioni": [],
                "limitazioni": ["Ogni attacco extra costa 2D", "Limitato dalle azioni disponibili"]
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL TUO TURNO, PRIMA CHE TU COMPIA ALTRE AZIONI. Tutti i giocatori possono compiere più di un'Azione di Attacco fino all'inizio del Tuo prossimo Turno. Ogni Attacco extra costa 2D. Un giocatore non può eseguire più Azioni di Attacco di quante ne abbia a disposizione. Ogni Attacco viene risolto separatamente.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 8,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Il Quarto Direttorato": {
        "nome": "Il Quarto Direttorato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Doomtrooper",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Azione Extra",
                "tipo_effetto": "Modificatore",
                "valore": 1,
                "statistica_target": "azioni",
                "descrizione_effetto": "Mentre il Quarto Direttorato (l'Amministrazione) è in gioco, puoi compiere un'Azione extra non di Attacco ogni Turno. Solo una carta QUARTO DIRETTORATO per giocatore è ammessa in gioco",
                "condizioni": ["Costo un'azione"],
                "limitazioni": ["Azione extra non di Attacco", "Una sola carta per giocatore"]
            }
        ],
        "testo_carta": "PUOI AGGIUNGERE QUESTA CARTA ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. QUESTA CARTA RIMANE IN GIOCO. Mentre il Quarto Direttorato (l'Amministrazione) è in gioco, puoi compiere un'Azione extra non di Attacco ogni Turno. Solo una carta QUARTO DIRETTORATO per giocatore è ammessa in gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtrooper"],
        "valore_strategico": 10,
        "quantita": 5,
        "quantita_minima_consigliata": 2,
        "fondamentale": True
    },

    "Impeto Di Giustizia": {
        "nome": "Impeto Di Giustizia",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Elimina Guerrieri",
                "tipo_effetto": "Modificatore",
                "valore": "10D per eliminazione",
                "statistica_target": "",
                "descrizione_effetto": "Per ogni 10D spesi, un guerriero qualsiasi in gioco, indipendentemente dall'ICONA DI LEGAME, è scartato. Questo non viene considerato un Attacco",
                "condizioni": [],
                "limitazioni": ["Non considerato un Attacco", "Carta eliminata dal gioco dopo l'uso"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. ELIMINA QUESTA CARTA DAL GIOCO DOPO L'USO. Per ogni 10D spesi, un guerriero qualsiasi in gioco, indipendentemente dall'ICONA DI LEGAME, è scartato. Questo non viene considerato un Attacco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 8,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Sdoppiamento": {
        "nome": "Sdoppiamento",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Crea Copia",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Scegli un guerriero in gioco. Questa carta è considerata una sua copia esatta. Le abilità che una delle due carte ha o riceve, interessano entrambi i guerrieri. Se uno dei due viene ferito o ucciso, entrambe le carte sono coinvolte. Il guerriero non può mai attaccare il suo doppio",
                "condizioni": ["Costo un'azione"],
                "limitazioni": ["Effetti condivisi tra le copie", "Non può attaccare il proprio doppio"]
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Scegli un guerriero in gioco. Questa carta è considerata una sua copia esatta. Le abilità che una delle due carte ha o riceve, interessano entrambi i guerrieri. Se uno dei due viene ferito o ucciso, entrambe le carte sono coinvolte. Il guerriero non può mai attaccare il suo doppio.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Il Secondo Direttorato": {
        "nome": "Il Secondo Direttorato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Guerriero della Fratellanza",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Uccide Automaticamente",
                "tipo_effetto": "Combattimento",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Mentre il Secondo Direttorato (l'Inquisizione) è in gioco, puoi uccidere direttamente gli avversari feriti dai Tuoi guerrieri della Fratellanza, ma solo se paghi un numero di D pari al loro V. Altrimenti, sono solo feriti",
                "condizioni": ["Costo un'azione", "Avversari già feriti da guerrieri della Fratellanza"],
                "limitazioni": ["Costo D pari al V del bersaglio"]
            }
        ],
        "testo_carta": "ASSEGNABILE ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. QUESTA CARTA RIMANE IN GIOCO. Mentre il Secondo Direttorato (l'Inquisizione) è in gioco, puoi uccidere direttamente gli avversari feriti dai Tuoi guerrieri della Fratellanza, ma solo se paghi un numero di D pari al loro V. Altrimenti, sono solo feriti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 6,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Carica": {
        "nome": "Carica",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "Prima del Combattimento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Bonus Combattimento per Uscita Coperto",
                "tipo_effetto": "Modificatore",
                "valore": 2,
                "statistica_target": "combattimento",
                "descrizione_effetto": "Il guerriero può immediatamente uscire allo scoperto e Attaccare con un +2 in C e S. Questa è considerata un'Azione di Attacco. Dopo il combattimento, il guerriero NON È PIÙ AL COPERTO",
                "condizioni": ["Guerriero al coperto", "Costo tre azioni"],
                "limitazioni": ["Dopo il combattimento non è più al coperto"]
            },
            {
                "nome_effetto": "Bonus Combattimento per Uscita Coperto",
                "tipo_effetto": "Modificatore",
                "valore": 2,
                "statistica_target": "sparare",
                "descrizione_effetto": "Il guerriero può immediatamente uscire allo scoperto e Attaccare con un +2 in C e S. Questa è considerata un'Azione di Attacco. Dopo il combattimento, il guerriero NON È PIÙ AL COPERTO",
                "condizioni": ["Guerriero al coperto", "Costo tre azioni"],
                "limitazioni": ["Dopo il combattimento non è più al coperto"]
            }
        ],
        "testo_carta": "GIOCABILE SU UNO DEI TUOI GUERRIERI AL COPERTO, AL COSTO DI TRE AZIONI. Il guerriero può immediatamente uscire allo scoperto e Attaccare con un +2 in C e S. Questa è considerata un'Azione di Attacco. Dopo il combattimento, il guerriero NON È PIÙ AL COPERTO.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo guerrieri al coperto"],
        "valore_strategico": 8,
        "quantita": 20,
        "quantita_minima_consigliata": 3,
        "fondamentale": False
    },

    "Empatia D'Evocazione": {
        "nome": "Empatia D'Evocazione",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Guerriero della Fratellanza",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Lancia Arte d'Evocazione",
                "tipo_effetto": "Arte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "D'ora in poi, tutti i guerrieri della Fratellanza nella Tua Squadra potranno usare l'Arte d'Evocazione. Se il guerriero viene ucciso, questa carta è scartata",
                "condizioni": ["Guerriero della Fratellanza", "Costo un'azione"],
                "limitazioni": ["Se il guerriero bersaglio muore, la carta è scartata"]
            }
        ],
        "testo_carta": "GIOCABILE SU UNO DEI TUOI GUERRIERI DELLA FRATELLANZA, AL COSTO DI UN'AZIONE. D'ora in poi, tutti i guerrieri della Fratellanza nella Tua Squadra potranno usare l'Arte d'Evocazione. Se il guerriero viene ucciso, questa carta è scartata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 2,
        "quantita": 14,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },    

    "Appropriazione Indebita": {
        "nome": "Appropriazione Indebita",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Prende Punti Destino",
                "tipo_effetto": "Modificatore",
                "valore": "Metà dei D dell'avversario",
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Prendi la metà dei D dell'avversario (arrotondato per difetto). Se l'avversario ha D dispari, l'ultimo D va a lui",
                "condizioni": [],
                "limitazioni": ["Arrotondamento per difetto"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Prendi la metà dei D dell'avversario (arrotondato per difetto). Se l'avversario ha D dispari, l'ultimo D va a lui.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Contrattacco": {
        "nome": "Contrattacco",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Combattimento Non Simultaneo",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il combattimento non è simultaneo. Prima risolvi l'attacco del difensore. Se l'attaccante è ferito, il combattimento è finito. Altrimenti, anche l'attaccante potrà risolvere il suo combattimento. Quanto detto, comunque, accade dopo aver introdotto tutti i modificatori al combattimento",
                "condizioni": ["In Combattimento"],
                "limitazioni": ["Dopo aver introdotto tutti i modificatori"]
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO. Il combattimento non è simultaneo. Prima risolvi l'attacco del difensore. Se l'attaccante è ferito, il combattimento è finito. Altrimenti, anche l'attaccante potrà risolvere il suo combattimento. Quanto detto, comunque, accade dopo aver introdotto tutti i modificatori al combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Sbarramento D'Artiglieria": {
        "nome": "Sbarramento D'Artiglieria",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ferisce Tutti",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutti i guerrieri in gioco sono feriti",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutti i guerrieri in gioco sono feriti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Campo Di Sterminio": {
        "nome": "Campo Di Sterminio",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Questa carta rimane in gioco. I guerrieri feriti non possono andare in copertura o essere guariti. Possono però essere uccisi",
                "condizioni": [],
                "limitazioni": ["Guerrieri feriti non possono andare in copertura", "Guerrieri feriti non possono essere guariti"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO. I guerrieri feriti non possono andare in copertura o essere guariti. Possono però essere uccisi.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Incontro Ravvicinato": {
        "nome": "Incontro Ravvicinato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Questa carta rimane in gioco. Si può combattere solo Corpo a Corpo. La caratteristica S di tutti i guerrieri diventa inutile",
                "condizioni": [],
                "limitazioni": ["Solo combattimento Corpo a Corpo", "Caratteristica S inutile"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO. Si può combattere solo Corpo a Corpo. La caratteristica S di tutti i guerrieri diventa inutile.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Sabotaggio": {
        "nome": "Sabotaggio",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Rare",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scarta Carte Equipaggiamento",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "equipaggiamento",
                "descrizione_effetto": "Scegli una Corporazione, la Fratellanza o l'Oscura Legione: tutti i guerrieri di quella fazione devono scartare le loro carte Equipaggiamento",
                "condizioni": [],
                "limitazioni": ["Colpisce tutti i guerrieri della fazione scelta"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Scegli una Corporazione, la Fratellanza o l'Oscura Legione: tutti i guerrieri di quella fazione devono scartare le loro carte Equipaggiamento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Intimidazione": {
        "nome": "Intimidazione",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Avversario",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero è intimidito e non può compiere Azioni di Attacco",
                "condizioni": ["Guerriero non-Personalità"],
                "limitazioni": ["Non può compiere Azioni di Attacco"]
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI GUERRIERO NON-PERSONALITÀ IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO. Il guerriero è intimidito e non può compiere Azioni di Attacco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Tregua": {
        "nome": "Tregua",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Prossimo Turno",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Nessun guerriero può compiere o subire Azioni di Attacco fino all'inizio del Tuo prossimo Turno",
                "condizioni": [],
                "limitazioni": ["Nessuna azione di attacco possibile"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Nessun guerriero può compiere o subire Azioni di Attacco fino all'inizio del Tuo prossimo Turno.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Vendetta": {
        "nome": "Vendetta",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Continua",
        "timing": "In Risposta",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bonus Permanente",
                "tipo_effetto": "Modificatore",
                "valore": "+1 in tutte le caratteristiche",
                "statistica_target": "tutte",
                "descrizione_effetto": "Il guerriero guadagna un +1 permanente in tutte le sue caratteristiche per il resto della partita",
                "condizioni": ["Guerriero della stessa squadra ucciso"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN GUERRIERO DELLA TUA SQUADRA È STATO UCCISO. QUESTA CARTA RIMANE IN GIOCO. Il guerriero guadagna un +1 permanente in tutte le sue caratteristiche per il resto della partita.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Trasferimento": {
        "nome": "Trasferimento",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Cambia Controllo",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Scegli un guerriero di un altro giocatore. Quel guerriero passa sotto il Tuo controllo. Se il guerriero muore, l'altro giocatore perde i Punti Promozione",
                "condizioni": [],
                "limitazioni": ["Se muore, l'altro giocatore perde i Punti Promozione"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Scegli un guerriero di un altro giocatore. Quel guerriero passa sotto il Tuo controllo. Se il guerriero muore, l'altro giocatore perde i Punti Promozione.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Mercato Nero": {
        "nome": "Mercato Nero",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scambia Carte",
                "tipo_effetto": "Carte",
                "valore": "5D per carta",
                "statistica_target": "",
                "descrizione_effetto": "Puoi scambiare le carte della Tua mano con quelle del mazzo Scartate. Ogni carta costa 5D",
                "condizioni": [],
                "limitazioni": ["Costo 5D per carta"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Puoi scambiare le carte della Tua mano con quelle del mazzo Scartate. Ogni carta costa 5D.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Medico Da Campo": {
        "nome": "Medico Da Campo",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Sconosciuta",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Guarisce Guerriero",
                "tipo_effetto": "Guarigione",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Un guerriero ferito guarisce",
                "condizioni": ["Guerriero ferito"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Un guerriero ferito guarisce.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Colpo Sporco": {
        "nome": "Colpo Sporco",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Uccide Automaticamente",
                "tipo_effetto": "Combattimento",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Se il guerriero ferisce l'avversario, l'avversario viene automaticamente ucciso",
                "condizioni": ["In Combattimento", "Deve ferire l'avversario"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DURANTE IL COMBATTIMENTO. Se il guerriero ferisce l'avversario, l'avversario viene automaticamente ucciso.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ricerca E Distruzione": {
        "nome": "Ricerca E Distruzione",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Uccide Automaticamente",
                "tipo_effetto": "Combattimento",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Un guerriero Al Coperto viene automaticamente ucciso",
                "condizioni": ["Guerriero Al Coperto"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Un guerriero Al Coperto viene automaticamente ucciso.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Promozione Sul Campo": {
        "nome": "Promozione Sul Campo",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Risposta",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Diventa Personalità",
                "tipo_effetto": "Modificatore",
                "valore": "+1 tutte le caratteristiche",
                "statistica_target": "tutte",
                "descrizione_effetto": "Il guerriero non-Personalità diventa una Personalità e guadagna un +1 in tutte le sue caratteristiche. D'ora in poi è considerato una Personalità a tutti gli effetti",
                "condizioni": ["Guerriero non-Personalità", "Ha appena ucciso un avversario"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN GUERRIERO NON-PERSONALITÀ HA UCCISO UN AVVERSARIO IN COMBATTIMENTO. QUESTA CARTA RIMANE IN GIOCO. Il guerriero non-Personalità diventa una Personalità e guadagna un +1 in tutte le sue caratteristiche. D'ora in poi è considerato una Personalità a tutti gli effetti.",
        "flavour_text": "",
        "keywords": ["Personalita"],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Copertura Di Fuoco": {
        "nome": "Copertura Di Fuoco",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bonus Sparare",
                "tipo_effetto": "Modificatore",
                "valore": 3,
                "statistica_target": "sparare",
                "descrizione_effetto": "Il guerriero guadagna un +3 in S per questo combattimento",
                "condizioni": ["In Combattimento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DURANTE IL COMBATTIMENTO. Il guerriero guadagna un +3 in S per questo combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Azione Concertata": {
        "nome": "Azione Concertata",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Fino Fine Turno",
        "timing": "Turno Proprio",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Azioni Extra",
                "tipo_effetto": "Modificatore",
                "valore": "Azioni pari ai guerrieri in gioco",
                "statistica_target": "azioni",
                "descrizione_effetto": "Puoi compiere tante Azioni quanti sono i Tuoi guerrieri attualmente in gioco, invece delle solite tre",
                "condizioni": ["All'inizio del tuo turno"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE ALL'INIZIO DEL TUO TURNO. Puoi compiere tante Azioni quanti sono i Tuoi guerrieri attualmente in gioco, invece delle solite tre.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Dichiarazione Di Guerra": {
        "nome": "Dichiarazione Di Guerra",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": 1,
                "statistica_target": "combattimento",
                "descrizione_effetto": "Questa carta rimane in gioco. Tutti i guerrieri guadagnano un +1 in C per il resto della partita",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO. Tutti i guerrieri guadagnano un +1 in C per il resto della partita.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Disinformazione": {
        "nome": "Disinformazione",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Fino Fine Turno",
        "timing": "Turno Avversario",
        "set_espansione": "Sconosciuto",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Riduce Azioni",
                "tipo_effetto": "Modificatore",
                "valore": -1,
                "statistica_target": "azioni",
                "descrizione_effetto": "L'avversario può compiere solo due Azioni in questo Turno",
                "condizioni": ["All'inizio del turno dell'avversario"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE ALL'INIZIO DEL TURNO DELL'AVVERSARIO. L'avversario può compiere solo due Azioni in questo Turno.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    # Warzone

    "Grandi Manovre": {
        "nome": "Grandi Manovre",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Azione Extra",
                "tipo_effetto": "Modificatore",
                "valore": 1,
                "statistica_target": "azioni",
                "descrizione_effetto": "Tu puoi immediatamente eseguire un'Azione d'Attacco con uno dei tuoi guerrieri",
                "condizioni": ["Escluso durante i combattimenti"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO AD ECCEZIONE DEI COMBATTIMENTI. Tu puoi immediatamente eseguire un'Azione d'Attacco con uno dei tuoi guerrieri.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 5,
        "quantita_minima_consigliata": 3,
        "fondamentale": True
    },

    "Artiglieria Di Supporto": {
        "nome": "Artiglieria Di Supporto",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bonus Combattimento",
                "tipo_effetto": "Modificatore",
                "valore": 5,
                "statistica_target": "sparare",
                "descrizione_effetto": "Il guerriero guadagna un +5 in S durante questo combattimento. Questa carta non ha effetto se il guerriero avversario utilizza un VEICOLO o è considerato AERONAVI, CARRO ARMATO o VEICOLO",
                "condizioni": ["In Combattimento"],
                "limitazioni": ["Non ha effetto contro VEICOLO, AERONAVI, CARRO ARMATO"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DURANTE IL COMBATTIMENTO. Il guerriero guadagna un +5 in S durante questo combattimento. Questa carta non ha effetto se il guerriero avversario utilizza un VEICOLO o è considerato AERONAVI, CARRO ARMATO o VEICOLO.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Sicario Assoldato": {
        "nome": "Sicario Assoldato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scarta Doomtrooper",
                "tipo_effetto": "Modificatore",
                "valore": "8D",
                "statistica_target": "",
                "descrizione_effetto": "Una volta usata rimuovi questa carta dal gioco. Al costo di 8D puoi scartare un Doomtrooper qualsiasi in gioco. Questa non è considerata un'Azione d'Attacco",
                "condizioni": ["Costo 8D"],
                "limitazioni": ["Carta rimossa dal gioco dopo l'uso", "Non considerata Azione d'Attacco"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. UNA VOLTA USATA RIMUOVI QUESTA CARTA DAL GIOCO. Al costo di 8D puoi scartare un Doomtrooper qualsiasi in gioco. Questa non è considerata un'Azione d'Attacco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Impegno Programmato": {
        "nome": "Impegno Programmato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Cerca Carta nel Mazzo",
                "tipo_effetto": "Carte",
                "valore": 2,
                "statistica_target": "",
                "descrizione_effetto": "Scegli un tipo di COMANDANTE tra SERGENTE e CAPITANO. Tutti i guerrieri con quel grado sono scartati e mescolati nel mazzo di carte da pescare. Tutte le carte equipaggiamento assegnate saranno a loro volta mescolate nel mazzo di carte da pescare. Le carte speciali verranno invece poste nella pila di carte scartate",
                "condizioni": ["Costo due azioni"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI DUE AZIONI. Scegli un tipo di COMANDANTE tra SERGENTE e CAPITANO. Tutti i guerrieri con quel grado sono scartati e mescolati nel mazzo di carte da pescare. Tutte le carte equipaggiamento assegnate saranno a loro volta mescolate nel mazzo di carte da pescare. Le carte speciali verranno invece poste nella pila di carte scartate.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 4,
        "quantita": 6,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Guastatore": {
        "nome": "Guastatore",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scarta Fortificazione e Warzone",
                "tipo_effetto": "Carte",
                "valore": "3 azioni e 1 punto promozione",
                "statistica_target": "",
                "descrizione_effetto": "Questo guerriero può scartare una Fortificazione o una WARZONE al costo di tre Azioni e un Punto Promozione. Nessun Campo Minato ha effetto se hai un Guastatore nella tua Squadra. Giocando questa carta cancelli l'effetto di un Campo Minato appena giocato",
                "condizioni": ["Doomtrooper"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO SU UN DOOMTROOPER. QUESTA CARTA RIMANE IN GIOCO. Questo guerriero può scartare una Fortificazione o una WARZONE al costo di tre Azioni e un Punto Promozione. Nessun Campo Minato ha effetto se hai un Guastatore nella tua Squadra. Giocando questa carta cancelli l'effetto di un Campo Minato appena giocato.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtroopers"],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Incursione Commando": {
        "nome": "Incursione Commando",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Combattimento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Annulla Bonus Fortificazioni",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Nessun bonus per le Fortificazioni viene applicato durante questo combattimento",
                "condizioni": ["Durante i combattimenti"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE I COMBATTIMENTI. Nessun bonus per le Fortificazioni viene applicato durante questo combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 3,
        "quantita": 9,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Svolta Negli Eventi": {
        "nome": "Svolta Negli Eventi",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scambia Caratteristiche",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "tutte",
                "descrizione_effetto": "Puoi scambiare la caratteristica C con S, C con A e S con A. Questo effetto dura fino alla fine del combattimento. Questa carta ti permette di effettuare gli scambi solo una volta e il cambiamento deve essere effettuato immediatamente dopo che la carta è stata giocata",
                "condizioni": [],
                "limitazioni": ["Scambi solo una volta", "Deve essere fatto immediatamente", "Dura fino alla fine del combattimento"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN TUO GUERRIERO DURANTE UN COMBATTIMENTO. Puoi scambiare la caratteristica C con S, C con A e S con A. Questo effetto dura fino alla fine del combattimento. Questa carta ti permette di effettuare gli scambi solo una volta e il cambiamento deve essere effettuato immediatamente dopo che la carta è stata giocata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 5,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "False Credenze": {
        "nome": "False Credenze",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [ {
                "nome_effetto": "Attacco Libero",
                "tipo_effetto": "Azione Combattimento",
                "valore": "1",
                "statistica_target": "",
                "descrizione_effetto": "Mentre è in gioco, i membri della Fratellanza e della Cybertronic possono attaccarsi liberamente",
                "condizioni": ["Doomtrooper"],
                "limitazioni": []
            }],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Mentre è in gioco, i membri della Fratellanza e della Cybertronic possono attaccarsi liberamente",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 5,
        "quantita": 10,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Addestramento Speciale": {
        "nome": "Addestramento Speciale",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Scarta Carte Speciali",
                "tipo_effetto": "Modificatore",
                "valore": "4D per carta",
                "statistica_target": "",
                "descrizione_effetto": "Puoi subito scartare una carta Speciale attualmente in gioco. Per ogni 4D che spendi, puoi scartare un'altra carta Speciale in gioco",
                "condizioni": ["Doomtrooper non Personalità", "Costo un'azione"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER NON PERSONALITÀ AL COSTO DI UN'AZIONE. QUESTA CARTA RIMANE IN GIOCO. Al costo di tre Azioni questo guerriero può scartare una carta Speciale.",
        "flavour_text": "",
        "keywords": [],
        # «OGNI DOOMTROOPER NON PERSONALITÀ»: le due condizioni sono cumulative. Solo la
        # seconda era imposta, e la carta finiva anche ai 40 guerrieri non Doomtrooper.
        "restrizioni": ["Solo Doomtrooper", "Non utilizzabile da Personalita"],
        "valore_strategico": 5,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Campo Minato Anticarro": {
        "nome": "Campo Minato Anticarro",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Combattimento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ferisce Veicoli",
                "tipo_effetto": "Combattimento",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "L'attaccante è automaticamente ferito e il Carro armato viene scartato ponendo fine al combattimento. Se l'attaccante è ucciso dalla ferita, i punti vengono guadagnati normalmente",
                "condizioni": ["Durante combattimento", "Attaccante usa o è considerato un Carro Armato"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO IN CUI L'ATTACCANTE UTILIZZA O È CONSIDERATO UN CARRO ARMATO. Una volta giocata rimuovi questa carta dal gioco. L'attaccante è automaticamente ferito e il Carro armato viene scartato ponendo fine al combattimento. Se l'attaccante è ucciso dalla ferita, i punti vengono guadagnati normalmente.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Incursione Aerea": {
        "nome": "Incursione Aerea",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Combattimento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Annulla Bonus Warzone",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Nessuna Warzone può essere utilizzata in questo combattimento. Le Fortificazioni possono essere utilizzate normalmente",
                "condizioni": ["In Combattimento"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO. Nessuna Warzone può essere utilizzata in questo combattimento. Le Fortificazioni possono essere utilizzate normalmente.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Flusso Di Potere Oscuro": {
        "nome": "Flusso Di Potere Oscuro",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Oscura Legione"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Fine Turno",
        "timing": "In Risposta",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Aumenta effetto",
                "tipo_effetto": "Modificatore",
                "valore": "Raddoppia",
                "statistica_target": "oscura_simmetria",
                "descrizione_effetto": "L'effetto di quella carta è raddoppiato (se applicabile) fino all'inizio del tuo prossimo turno",
                "condizioni": ["Guerriero che usa carta dell'Oscura Simmetria"],
                "limitazioni": ["Solo se applicabile"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO SU UN GUERRIERO CHE USA UNA CARTA DELL'OSCURA SIMMETRIA. L'effetto di quella carta è raddoppiato (se applicabile) fino all'inizio del tuo prossimo turno.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 8,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Programmato": {
        "nome": "Programmato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Continua",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Cambia Fazione",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Paga il valore V del guerriero in punti D quando introduci in gioco questa carta. Il guerriero diventa membro della Cybertronic e perde ogni legame precedente. Il guerriero diventa automaticamente immune ai doni minori dell'Oscura Simmetria, ma non ai doni degli Apostoli. Non potrà mai lanciare incantesimi dell'Arte",
                "condizioni": ["Costo un'azione", "Paga V del guerriero in D"],
                "limitazioni": ["Immune agli effetti dell'Oscura Simmetria", "Non può lanciare Arte"]
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE SU QUALSIASI DOOMTROOPER IN GIOCO. Paga il valore V del guerriero in punti D quando introduci in gioco questa carta. Il guerriero diventa membro della Cybertronic e perde ogni legame precedente. Il guerriero diventa automaticamente immune ai doni minori dell'Oscura Simmetria, ma non ai doni degli Apostoli. Non potrà mai lanciare incantesimi dell'Arte.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Sotterfugio": {
        "nome": "Sotterfugio",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Scarta Carte Mano",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Un giocatore avversario deve scartare completamente tutte le carte in mano",
                "condizioni": ["Costo tre azioni"],
                "limitazioni": ["Carta rimossa dal gioco dopo l'uso"]
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI TRE AZIONI. UNA VOLTA GIOCATA QUESTA CARTA DEVE ESSERE RIMOSSA DAL GIOCO. Un giocatore avversario deve scartare completamente tutte le carte in mano.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Campo Minato": {
        "nome": "Campo Minato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ferisce Attaccante",
                "tipo_effetto": "Combattimento",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Una volta utilizzata elimina questa carta dal gioco. L'attaccante è automaticamente ferito e il combattimento ha termine. Se l'attaccante viene ucciso da questa ferita vengono guadagnati normalmente i punti",
                "condizioni": ["Combattimento corpo a corpo", "Sei il difensore"],
                "limitazioni": ["Carta eliminata dal gioco dopo l'uso"]
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO CORPO A CORPO SE SEI IL DIFENSORE. UNA VOLTA UTILIZZATA ELIMINA QUESTA CARTA DAL GIOCO. L'attaccante è automaticamente ferito e il combattimento ha termine. Se l'attaccante viene ucciso da questa ferita vengono guadagnati normalmente i punti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Arma Difettosa": {
        "nome": "Arma Difettosa",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Risposta",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Arma Esplode Sul Portatore",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "equipaggiamento",
                "descrizione_effetto": "L'arma esplode attaccando chi la utilizza. Risolvete il combattimento come di consueto, ma è il guerriero stesso a subire l'attacco della propria arma difettosa. Dopo il combattimento l'arma viene scartata",
                "condizioni": ["Guerriero con arma da fuoco", "In Combattimento"],
                "limitazioni": ["Arma scartata dopo il combattimento"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO CHE UTILIZZA UN'ARMA DA FUOCO DURANTE UN COMBATTIMENTO. L'arma esplode attaccando chi la utilizza. Risolvete il combattimento come di consueto, ma è il guerriero stesso a subire l'attacco della propria arma difettosa. Dopo il combattimento l'arma viene scartata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Feroce Assassino": {
        "nome": "Feroce Assassino",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Oscura Legione"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Uccide Automaticamente",
                "tipo_effetto": "Combattimento",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Le caratteristiche C, S, A e V sono raddoppiate. Questa carta rimane in gioco. Ogni volta che il guerriero ferisce l'avversario in combattimento, le caratteristiche vengono raddoppiate di nuovo. Se il guerriero viene ucciso, tu guadagni tutti i punti promozione",
                "condizioni": ["Guerriero Oscura Legione", "V pari a 4 o meno", "Costo due azioni"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DELL'OSCURA LEGIONE CON UN V PARI A 4 O MENO AL COSTO DI DUE AZIONI. QUESTA CARTA RIMANE IN GIOCO. Le caratteristiche C, S, A e V sono raddoppiate. Ogni volta che il guerriero ferisce l'avversario in combattimento, le caratteristiche vengono raddoppiate di nuovo. Se il guerriero viene ucciso, tu guadagni tutti i punti promozione.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Oscura Legione"],
        "valore_strategico": 10,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Fiamme Purificatrici": {
        "nome": "Fiamme Purificatrici",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scarta Doni dell'Oscura Simmetria",
                "tipo_effetto": "Modificatore",
                "valore": "Al costo di 8D",
                "statistica_target": "",
                "descrizione_effetto": "Al costo di 8D puoi scartare un qualsiasi guerriero dell'Oscura Legione in gioco. Questa non è considerata un'Azione d'Attacco",
                "condizioni": ["Costo 8D"],
                "limitazioni": ["Non considerata Azione d'Attacco", "Carta rimossa dal gioco dopo l'uso"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. UNA VOLTA USATA RIMUOVI QUESTA CARTA DAL GIOCO. Al costo di 8D puoi scartare un qualsiasi guerriero dell'Oscura Legione in gioco. Questa non è considerata un'Azione d'Attacco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 4,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Posto Di Guardia": {
        "nome": "Posto Di Guardia",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Questa carta rimane in gioco. Muovi il guerriero di fronte alla tua Squadra/Schieramento. Ogni volta che un avversario decide di attaccare i guerrieri posti dietro di lui, in Corpo a Corpo, egli può intervenire prendendo il posto del difensore designato. Se interviene, al termine del combattimento, sarà automaticamente ferito. Se muore a causa di questa ferita l'avversario guadagna normalmente i punti",
                "condizioni": ["Costo un'azione"],
                "limitazioni": ["Ferita automatica se interviene", "Solo in combattimento Corpo a Corpo"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN TUO GUERRIERO AL COSTO DI UN'AZIONE. QUESTA CARTA RIMANE IN GIOCO. Muovi il guerriero di fronte alla tua Squadra/Schieramento. Ogni volta che un avversario decide di attaccare i guerrieri posti dietro di lui, in Corpo a Corpo, egli può intervenire prendendo il posto del difensore designato. Se interviene, al termine del combattimento, sarà automaticamente ferito. Se muore a causa di questa ferita l'avversario guadagna normalmente i punti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 7,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Retroguardia": {
        "nome": "Retroguardia",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Questa carta rimane in gioco. Muovi il guerriero dietro alla tua Squadra/Schieramento. Ogni volta che un avversario decide di attaccare i guerrieri sul fronte di Sparando, egli può intervenire prendendo il posto del difensore designato. Se interviene, al termine del combattimento, sarà automaticamente ferito. Se muore a causa di questa ferita l'avversario guadagna normalmente i punti",
                "condizioni": ["Costo un'azione"],
                "limitazioni": ["Ferita automatica se interviene", "Solo in combattimento Corpo a Corpo"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN TUO GUERRIERO AL COSTO DI UN'AZIONE. QUESTA CARTA RIMANE IN GIOCO. Muovi il guerriero dietro alla tua Squadra/Schieramento. Ogni volta che un avversario decide di attaccare i guerrieri sul fronte di Sparando, egli può intervenire prendendo il posto del difensore designato. Se interviene, al termine del combattimento, sarà automaticamente ferito. Se muore a causa di questa ferita l'avversario guadagna normalmente i punti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 11,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Agnello Da Sacrificare": {
        "nome": "Agnello Da Sacrificare",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Assegna Carte",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tu puoi immediatamente introdurre in gioco un tuo guerriero assegnandolo alla Squadra/Schieramento avversario. Tratta questo guerriero come se fosse stato il tuo avversario ad introdurlo in gioco. Il tuo avversario ha il pieno controllo di questo guerriero e può utilizzarlo ed equipaggiarlo come meglio crede",
                "condizioni": ["Costo un'azione"],
                "limitazioni": ["Il controllo passa all'avversario"]
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Tu puoi immediatamente introdurre in gioco un tuo guerriero assegnandolo alla Squadra/Schieramento avversario. Tratta questo guerriero come se fosse stato il tuo avversario ad introdurlo in gioco. Il tuo avversario ha il pieno controllo di questo guerriero e può utilizzarlo ed equipaggiarlo come meglio crede.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Evaso": {
        "nome": "Evaso",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Assegna Carte",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero riesce a fuggire. Riprendi il tuo guerriero in mano.",
                "condizioni": ["Costo 2 azione"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO IMPRIGIONATO AL COSTO DI DUE AZIONi. Il guerriero riesce a fuggire. Riprendi il tuo guerriero in mano.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 12,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Interferenza": {
        "nome": "Interferenza",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Annulla Incantesimo",
                "tipo_effetto": "Arte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "L'incantesimo non ha effetto e la relativa carta viene scartata. Ogni Azione o punto D speso per lanciare l'incantesimo è perso",
                "condizioni": ["Incantesimo appena lanciato"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN INCANTESIMO DELL'ARTE È STATO LANCIATO. L'incantesimo non ha effetto e la relativa carta viene scartata. Ogni Azione o punto D speso per lanciare l'incantesimo è perso.",
        "flavour_text": "",
        "keywords": ["Arte"],
        "restrizioni": [],
        "valore_strategico": 3,
        "quantita": 13,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Goffaggine": {
        "nome": "Goffaggine",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Fine Combattimento",
        "timing": "In Risposta",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Bersaglio",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "combattimento",
                "descrizione_effetto": "Il guerriero scivola e colpisce un guerriero alleato nella squadra o nello schieramento del giocatore che utilizzava l'arma. La vittima non ottiene guadagni punto non si possono giocare altre carte durante il combattimento",
                "condizioni": ["Guerriero con arma da corpo a corpo"],
                "limitazioni": ["Bersaglio alleato", "Non si possono giocare altre carte"]
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO SU UN GUERRIERO CHE UTILIZZA UN'ARMA DA CORPO A CORPO. Il guerriero scivola e colpisce un guerriero alleato nella squadra o nello schieramento del giocatore che utilizzava l'arma. Il giocatore che gioca questa carta sceglie il bersaglio. La vittima non ottiene guadagni punto non si possono giocare altre carte durante il combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 4,
        "quantita": 5,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Bersaglio Errato": {
        "nome": "Bersaglio Errato",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Fine Combattimento",
        "timing": "In Risposta",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Bersaglio",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "combattimento",
                "descrizione_effetto": "Il guerriero manca il bersaglio designato e colpisce un guerriero alleato nella squadra o nello schieramento del giocatore che utilizzava l'arma. Il giocatore che gioca questa carta sceglie il bersaglio. La vittima non risponde al fuoco e non ottieni guadagni punto non si possono giocare altre carte durante il combattimento.",
                "condizioni": ["Guerriero con arma da corpo a corpo"],
                "limitazioni": ["Bersaglio alleato", "Non si possono giocare altre carte"]
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO SU UN GUERRIERO CHE UTILIZZA UN'ARMA DA FUOCO O CORPO A CORPO. Il guerriero manca il bersaglio designato e colpisce un guerriero alleato nella squadra o nello schieramento del giocatore che utilizzava l'arma. Il giocatore che gioca questa carta sceglie il bersaglio. La vittima non risponde al fuoco e non ottieni guadagni punto non si possono giocare altre carte durante il combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Attacco Suicida": {
        "nome": "Attacco Suicida",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Missione Suicida",
                "tipo_effetto": "Modificatore",
                "valore": "V del guerriero in Punti Promozione",
                "statistica_target": "punti_promozione",
                "descrizione_effetto": "Il guerriero svolge una missione suicida contro il giocatore avversario eliminando un numero di punti Promozione pari alla caratteristica V del guerriero suicida. Questo non è considerato un Attacco e l'avversario non guadagna punti. Il guerriero viene scartato dopo l'Attacco suicida",
                "condizioni": ["Costo tre azioni"],
                "limitazioni": ["Non considerato un Attacco", "Guerriero scartato"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN TUO GUERRIERO AL COSTO DI TRE AZIONI. Il guerriero svolge una missione suicida contro il giocatore avversario eliminando un numero di punti Promozione pari alla caratteristica V del guerriero suicida. Questo non è considerato un Attacco e l'avversario non guadagna punti. Il guerriero viene scartato dopo l'Attacco suicida.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 8,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Grande Stratega": {
        "nome": "Grande Stratega",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Assegna Carte",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Introducendola in gioco diventi un Grande Stratega e puoi assegnare alla tua Squadra/Schieramento una WARZONE al costo di un'azione. Possono essere introdotte anche WARZONE identiche. Quando tutti i tuoi guerrieri si difendono in un combattimento possono scegliere di difendersi in una delle WARZONE assegnate alla Squadra/Schieramento. Durante il combattimento il guerriero guadagnerà i bonus di C, S, A e V previsti per quella particolare WARZONE",
                "condizioni": [],
                "limitazioni": ["Solo durante la difesa", "Una WARZONE per combattimento"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO E NON PUÒ ESSERE SCARTATA. Introducendola in gioco diventi un Grande Stratega e puoi assegnare alla tua Squadra/Schieramento una WARZONE al costo di un'azione. Possono essere introdotte anche WARZONE identiche. Quando tutti i tuoi guerrieri si difendono in un combattimento possono scegliere di difendersi in una delle WARZONE assegnate alla Squadra/Schieramento. Durante il combattimento il guerriero guadagnerà i bonus di C, S, A e V previsti per quella particolare WARZONE. Se il guerriero si difende in una WARZONE nessuno dei due combattenti potrà utilizzare effetti legati a Fortificazioni. Equipaggiamenti e guerrieri considerati Fortificazioni potranno invece essere utilizzati. Il guerriero che attacca non può usare le sue WARZONE. La Squadra potrà utilizzare solo le WARZONE assegnate alla Squadra e lo Schieramento potrà solo utilizzare quelle assegnate allo Schieramento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 12,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Morte Istantanea": {
        "nome": "Morte Istantanea",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Oscura Legione"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Uccide Automaticamente",
                "tipo_effetto": "Combattimento",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il Doomtrooper è scartato immediatamente. Non si guadagnano punti",
                "condizioni": ["Combattimento corpo a corpo", "Guerriero Oscura Legione difensore", "Attaccante è Doomtrooper"],
                "limitazioni": ["Non si guadagnano punti"]
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO CORPO A CORPO IN CUI UN TUO GUERRIERO DELL'OSCURA LEGIONE SI STA DIFENDENDO DALL'ATTACCO DI UN DOOMTROOPER. Il Doomtrooper è scartato immediatamente. Non si guadagnano punti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Oscura Legione"],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Disastro Naturale": {
        "nome": "Disastro Naturale",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scarta Warzone",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Puoi scartare una WARZONE attualmente in gioco",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Puoi scartare una WARZONE attualmente in gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 3,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Supporto Aereo": {
        "nome": "Supporto Aereo",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bonus Combattimento",
                "tipo_effetto": "Modificatore",
                "valore": 5,
                "statistica_target": "combattimento",
                "descrizione_effetto": "Il guerriero guadagna un +5 in C durante questo combattimento. Questa carta non ha effetto se il guerriero avversario utilizza un VEICOLO o è considerato AERONAVE, CARRO ARMATO o VEICOLO",
                "condizioni": ["In Combattimento"],
                "limitazioni": ["Non ha effetto contro VEICOLO, AERONAVE, CARRO ARMATO"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DURANTE IL COMBATTIMENTO. Il guerriero guadagna un +5 in C durante questo combattimento. Questa carta non ha effetto se il guerriero avversario utilizza un VEICOLO o è considerato AERONAVE, CARRO ARMATO o VEICOLO.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 6,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Grave Trauma": {
        "nome": "Grave Trauma",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Risposta",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Metti il guerriero in copertura. Il guerriero non potrà uscire allo scoperto finché non torna sano. Non è consentito giocare questa carta su guerrieri che non possono andare in copertura",
                "condizioni": ["Guerriero ferito", "Costo un'azione"],
                "limitazioni": ["Non può uscire allo scoperto finché ferito", "Non utilizzabile su guerrieri che non possono andare in copertura"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO FERITO AL COSTO DI UN'AZIONE. QUESTA CARTA RIMANE IN GIOCO. Metti il guerriero in copertura. Il guerriero non potrà uscire allo scoperto finché non torna sano. Non è consentito giocare questa carta su guerrieri che non possono andare in copertura.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 2,
        "quantita": 10,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Programma Di Auto-Distruzione": {
        "nome": "Programma Di Auto-Distruzione",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Cybertronic"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Triplica Combattimento",
                "tipo_effetto": "Modificatore",
                "valore": 6,# non è errore ma è congruente per il calcolo della potenza della carta
                "statistica_target": "combattimento",
                "descrizione_effetto": "Il guerriero triplica la sua caratteristica naturale (quella segnata sulla carta) C fino alla fine del combattimento. Dopo il combattimento il guerriero muore facendo guadagnare all'avversario i suoi punti. Non si può salvare il guerriero dalla morte in alcun modo",
                "condizioni": ["Guerriero Cybertronic", "In Combattimento"],
                "limitazioni": ["Guerriero muore dopo il combattimento", "Morte inevitabile"]
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GUERRIERO CYBERTRONIC DURANTE IL COMBATTIMENTO. Il guerriero triplica la sua caratteristica naturale (quella segnata sulla carta) C fino alla fine del combattimento. Dopo il combattimento il guerriero muore facendo guadagnare all'avversario i suoi punti. Non si può salvare il guerriero dalla morte in alcun modo.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Cybertronic"],
        "valore_strategico": 8,
        "quantita": 5,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Bombardamento Strategico": {
        "nome": "Bombardamento Strategico",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Scarta Industrie",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutte le Industrie belliche e i Complessi industriali in gioco sono scartati",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutte le Industrie belliche e i Complessi industriali in gioco sono scartati.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Codice D'Onore": {
        "nome": "Codice D'Onore",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Diventa Bauhaus",
                "tipo_effetto": "Modificatore",
                "valore": 2,
                "statistica_target": "combattimento",
                "descrizione_effetto": "Il guerriero diventa un membro della Bauhaus in aggiunta al precedente legame. Il guerriero guadagna un +2 in C e S ma non potrà mai attaccare un guerriero con una V inferiore alla sua",
                "condizioni": ["Doomtrooper"],
                "limitazioni": ["Non può attaccare guerrieri con V inferiore"]
            },
            {
                "nome_effetto": "Diventa Bauhaus",
                "tipo_effetto": "Modificatore",
                "valore": 2,
                "statistica_target": "sparare",
                "descrizione_effetto": "Il guerriero diventa un membro della Bauhaus in aggiunta al precedente legame. Il guerriero guadagna un +2 in C e S ma non potrà mai attaccare un guerriero con una V inferiore alla sua",
                "condizioni": ["Doomtrooper"],
                "limitazioni": ["Non può attaccare guerrieri con V inferiore"]
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO. Il guerriero diventa un membro della Bauhaus in aggiunta al precedente legame. Il guerriero guadagna un +2 in C e S ma non potrà mai attaccare un guerriero con una V inferiore alla sua.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtrooper"],
        "valore_strategico": 6,
        "quantita": 7,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },    

    "Tessera Del Clan": {
        "nome": "Tessera Del Clan",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Bauhaus", "Mishima", "Capitol", "Mercenario"],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Diventa Imperiale",
                "tipo_effetto": "Modificatore",
                "valore": 2,
                "statistica_target": "combattimento",
                "descrizione_effetto": "Il guerriero diventa un membro del Clan Imperiale in aggiunta al precedente legame. Il guerriero guadagna un +2 in C e S. Il guerriero non è comunque legato (affiliato) alla Corporazione Imperiale",
                "condizioni": ["Doomtrooper"],
                "limitazioni": ["Non può attaccare guerrieri con V inferiore"]
            },
            {
                "nome_effetto": "Diventa Imperiale",
                "tipo_effetto": "Modificatore",
                "valore": 2,
                "statistica_target": "sparare",
                "descrizione_effetto": "Il guerriero diventa un membro del Clan Imperiale in aggiunta al precedente legame. Il guerriero guadagna un +2 in C e S. Il guerriero non è comunque legato (affiliato) alla Corporazione Imperiale",
                "condizioni": ["Doomtrooper"],
                "limitazioni": ["Non può attaccare guerrieri con V inferiore"]
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER NON CYBERTRONIC IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO. Il guerriero diventa un membro del Clan Imperiale in aggiunta al precedente legame. Il guerriero guadagna un +2 in C e S. Il guerriero non è comunque legato (affiliato) alla Corporazione Imperiale",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtrooper"],
        "valore_strategico": 6,
        "quantita": 7,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },    

    "Bottino Di Guerra": {
        "nome": "Bottino Di Guerra",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Assegna Carte",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Questo guerriero può impossessarsi di una carta Equipaggiamento che sta per essere scartata e assegnarla ad un guerriero nella sua Squadra/Schieramento. Il CORNA DI LEGAME del nuovo possessore è irrilevante. Scarta questa carta dopo l'uso",
                "condizioni": ["Costo un'azione"],
                "limitazioni": ["Il CORNA DI LEGAME del nuovo possessore è irrilevante", "Scarta questa carta dopo l'uso"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO AL COSTO DI UN'AZIONE. QUESTA CARTA RIMANE IN GIOCO. Questo guerriero può impossessarsi di una carta Equipaggiamento che sta per essere scartata e assegnarla ad un guerriero nella sua Squadra/Schieramento. Il CORNA DI LEGAME del nuovo possessore è irrilevante. Scarta questa carta dopo l'uso.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 2,
        "fondamentale": True
    },

    "Rifugiato Tra La Folla": {
        "nome": "Rifugiato Tra La Folla",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Combattimento Non Simultaneo",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il combattimento finisce immediatamente. L'Attaccante può attaccare immediatamente un altro guerriero (non può scegliere lo stesso)",
                "condizioni": ["In Combattimento"],
                "limitazioni": ["L'attaccante non può scegliere lo stesso guerriero"]
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO. Il combattimento finisce immediatamente. L'Attaccante può attaccare immediatamente un altro guerriero (non può scegliere lo stesso).",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Avamposto Di Mercurio Turf": {
        "nome": "Avamposto Di Mercurio Turf",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Mishima"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Stato",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Guerrieri Mishima che si difendono in questo Avamposto ignorano tutte le modifiche negative. Ogni guerriero ferito da un guerriero Mishima in difesa in questa Warzone è automaticamente ucciso",
                "condizioni": ["WARZONE: MERCURIO in gioco"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO SU UNA WARZONE: MERCURIO. QUESTA CARTA RIMANE IN GIOCO. Guerrieri Mishima che si difendono in questo Avamposto ignorano tutte le modifiche negative. Ogni guerriero ferito da un guerriero Mishima in difesa in questa Warzone è automaticamente ucciso.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Mishima"],
        "valore_strategico": 5,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Sedile Eiettabile": {
        "nome": "Sedile Eiettabile",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Guarisce se stesso",
                "tipo_effetto": "Guarigione",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero aziona il sedile eiettabile ed evita di essere ferito. Questa opzione è applicabile anche per ferite che uccidono istantaneamente o per ferite che portano alla morte del guerriero. SCARTA IL VEICOLO. Se il guerriero era già ferito rimane ferito",
                "condizioni": ["Guerriero con veicolo", "Appena ferito o ucciso"],
                "limitazioni": ["Veicolo scartato", "Se era già ferito rimane ferito"]
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN GUERRIERO CHE UTILIZZA UN VEICOLO VIENE FERITO O UCCISO. Il guerriero aziona il sedile eiettabile ed evita di essere ferito. Questa opzione è applicabile anche per ferite che uccidono istantaneamente o per ferite che portano alla morte del guerriero. SCARTA IL VEICOLO. Se il guerriero era già ferito rimane ferito.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 2,
        "quantita": 7,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Mancato Rifornimento": {
        "nome": "Mancato Rifornimento",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Annulla Equipaggiamento",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "equipaggiamento",
                "descrizione_effetto": "Annulla istantaneamente una singola carta Equipaggiamento appena giocata dall'avversario, scartandola immediatamente",
                "condizioni": ["Immediatamente dopo che una carta Equipaggiamento è stata giocata"],
                "limitazioni": ["Colpisce una sola carta Equipaggiamento per volta"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO IMMEDIATAMENTE DOPO CHE UNA CARTA EQUIPAGGIAMENTO È STATA GIOCATA. ELIMINA QUESTA CARTA DAL GIOCO DOPO L'USO. Annulla istantaneamente la carta Equipaggiamento appena giocata dall'avversario, scartandola immediatamente.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Stanchezza Mentale": {
        "nome": "Stanchezza Mentale",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Fratellanza"],
        "bersaglio": "Guerriero della Fratellanza",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Lancia Arte",
                "tipo_effetto": "Arte",
                "valore": "3D per turno",
                "statistica_target": "",
                "descrizione_effetto": "A partire da questo momento il guerriero potrà utilizzare solo 3D per turno in Incantesimi dell'Arte. Per Turno si intende da una fase pescare all'altra dello stesso giocatore",
                "condizioni": ["Guerriero della Fratellanza", "Costo un'azione"],
                "limitazioni": ["Solo 3D per turno per Arte"]
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DELLA FRATELLANZA AL COSTO DI UN'AZIONE. QUESTA CARTA RIMANE IN GIOCO. A partire da questo momento il guerriero potrà utilizzare solo 3D per turno in Incantesimi dell'Arte. Per Turno si intende da una fase pescare all'altra dello stesso giocatore.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 1,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Trasferimento Truppe": {
        "nome": "Trasferimento Truppe",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Modifica Azione",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "L'attaccante può scegliere se e quale Warzone utilizzare di quelle a disposizione dei difensori",
                "condizioni": ["Durante i combattimenti"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE I COMBATTIMENTI. L'attaccante può scegliere se e quale Warzone utilizzare di quelle a disposizione dei difensori.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Attestato D'Onore": {
        "nome": "Attestato D'Onore",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Risposta",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bonus Statistiche",
                "tipo_effetto": "Modificatore",
                "valore": "+1 in C, S e A",
                "statistica_target": "combattimento, sparare e armatura",
                "descrizione_effetto": "Questa carta rimane in gioco associata al guerriero. Il guerriero guadagna un +1 in C, S e A. Un guerriero può avere più di un Attestato",
                "condizioni": ["Doomtrooper", "Ha appena ucciso guerriero con V superiore"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN DOOMTROOPER IMMEDIATAMENTE DOPO CHE HA UCCISO UN GUERRIERO CON UNA CARATTERISTICA V MAGGIORE. QUESTA CARTA RIMANE IN GIOCO ASSOCIATA AL GUERRIERO. Il guerriero guadagna un +1 in C, S e A. Un guerriero può avere più di un Attestato.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtroopers"],
        "valore_strategico": 3,
        "quantita": 12,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Atto Eroico": {
        "nome": "Atto Eroico",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Risposta",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bonus Statistiche",
                "tipo_effetto": "Modificatore",
                "valore": "+3 in C, S, A e V",
                "statistica_target": "tutte",
                "descrizione_effetto": "Questa carta rimane con il guerriero. Il guerriero guadagna un +3 in C, S, A e V. Un guerriero può essere premiato in questo modo più volte",
                "condizioni": ["Doomtrooper", "Ha appena ucciso guerriero con V maggiore"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN DOOMTROOPER IMMEDIATAMENTE DOPO CHE HA UCCISO UN GUERRIERO CON UNA CARATTERISTICA V MAGGIORE. QUESTA CARTA RIMANE CON IL GUERRIERO. Il guerriero guadagna un +3 in C, S, A e V. Un guerriero può essere premiato in questo modo più volte.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtrooper"],
        "valore_strategico": 6,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Truppe Speciali": {
        "nome": "Truppe Speciali",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Uncommon",
        "fazioni_permesse": DOOMTROOPER,
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Modifica C, S, A e V",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "Tutte",
                "descrizione_effetto": "Questa carta rimane in gioco. Il guerriero specializzato raddoppia i suoi valori di C, S, A e V. Eventuali bonus o modifiche non vengono raddoppiati",
                "condizioni": ["Doomtrooper", "Costo 2 azionI"],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN DOOMTROOPER CON VALORE PARI A 4 O MENO AL COSTO DI 2 AZIONI. QUESTA CARTA RIMANE IN GIOCO. Il guerriero specializzato raddoppia i suoi valori di C, S, A e V. Eventuali bonus o modifiche non vengono raddoppiati",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtroopers"],
        "valore_strategico": 8,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    # Mancava dal database (vedi AUDIT_DATABASE_CARTE_CORREZIONI.md §11): trascritta
    # dalla scansione in image/Speciali/Famoso_Collezionista.jpg. `tipo_effetto` resta
    # "Modificatore" solo per instanziare la carta: il gioco di ruolo che concede
    # (assegnare Reliquie) non è modellato dal motore, e per regolamento questa carta
    # non è più necessaria per usare le Reliquie in gioco.
    "Famoso Collezionista": {
        "nome": "Famoso Collezionista",
        "valore": 0,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": ["Generica"],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Assegna Reliquie",
                "tipo_effetto": "Modificatore",
                "valore": "",
                "statistica_target": "",
                "descrizione_effetto": "D'ora in poi sei considerato un Famoso Collezionista e puoi assegnare carte Reliquia ai tuoi guerrieri al costo di un'Azione",
                "condizioni": ["Costo 1 Azione per assegnare una Reliquia"],
                "limitazioni": ["Una sola copia in gioco per tipo di Reliquia", "Le Reliquie non sono considerate Equipaggiamento"]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. QUESTA CARTA RIMANE IN GIOCO E NON PUÒ MAI ESSERE SCARTATA. D'ora in poi sei considerato un FAMOSO COLLEZIONISTA e puoi assegnare carte Reliquia ai Tuoi guerrieri al costo di un'Azione. In gioco ci può essere una sola carta Reliquia per tipo. Copie delle Reliquie scartate possono rientrare in gioco in seguito. Le Reliquie non sono considerate Equipaggiamento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 21,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Bauhaus": {
        "nome": "Bauhaus",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Bauhaus"
        ],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bauhaus",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. Le carte Equipaggiamento assegnate ai tuoi guerrieri Bauhaus non possono essere scartate fino a quando lo stesso guerriero non viene scartato.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. Le carte Equipaggiamento assegnate ai tuoi guerrieri Bauhaus non possono essere scartate fino a quando lo stesso guerriero non viene scartato.",
        "flavour_text": "",
        "keywords": [
            "Alleanza"
        ],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Capitol": {
        "nome": "Capitol",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Capitol"
        ],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Capitol",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. Puoi aggiungere in ogni momento guerrieri Capitol alla tua Squadra senza nessun costo in azioni. Devi comunque pagare il loro valore V in D.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. Puoi aggiungere in ogni momento guerrieri Capitol alla tua Squadra senza nessun costo in azioni. Devi comunque pagare il loro valore V in D.",
        "flavour_text": "",
        "keywords": [
            "Alleanza"
        ],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Cybertronic": {
        "nome": "Cybertronic",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Cybertronic"
        ],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Cybertronic",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. Tutti i tuoi guerrieri Cybertronic possono usare qualsiasi carta Equipaggiamento e qualsiasi carta Reliquia ad eccezione di quelle specifiche per l'Oscura Legione.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. Tutti i tuoi guerrieri Cybertronic possono usare qualsiasi carta Equipaggiamento e qualsiasi carta Reliquia ad eccezione di quelle specifiche per l'Oscura Legione.",
        "flavour_text": "",
        "keywords": [
            "Alleanza"
        ],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "La Fratellanza": {
        "nome": "La Fratellanza",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Fratellanza"
        ],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "La Fratellanza",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. Tutti i tuoi guerrieri della Fratellanza possono utilizzare tutte le carte degli incantesimi dell'Arte, considerando ogni INCANTESIMO PERSONALE DI COMBATTIMENTO come INCANTESIMO DI COMBATTIMENTO.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. Tutti i tuoi guerrieri della Fratellanza possono utilizzare tutte le carte degli incantesimi dell'Arte, considerando ogni INCANTESIMO PERSONALE DI COMBATTIMENTO come INCANTESIMO DI COMBATTIMENTO.",
        "flavour_text": "",
        "keywords": [
            "Alleanza"
        ],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Imperiali": {
        "nome": "Imperiali",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Imperiale"
        ],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Imperiali",
                "tipo_effetto": "Guarigione",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. Se uno dei tuoi guerrieri Imperiali viene ferito nel corso di un combattimento contro un guerriero dell'Oscura Legione, viene immediatamente guarito a meno che la ferita causi automaticamente la morte.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. Se uno dei tuoi guerrieri Imperiali viene ferito nel corso di un combattimento contro un guerriero dell'Oscura Legione, viene immediatamente guarito a meno che la ferita causi automaticamente la morte.",
        "flavour_text": "",
        "keywords": [
            "Alleanza"
        ],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Mishima": {
        "nome": "Mishima",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Mishima"
        ],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Mishima",
                "tipo_effetto": "Modificatore",
                "valore": 5,
                "statistica_target": "combattimento, sparare e armatura",
                "descrizione_effetto": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. I tuoi guerrieri Mishima guadagnano un +5 in C, S e A nel combattimento contro i guerrieri dell'Oscura Legione.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. I tuoi guerrieri Mishima guadagnano un +5 in C, S e A nel combattimento contro i guerrieri dell'Oscura Legione.",
        "flavour_text": "",
        "keywords": [
            "Alleanza"
        ],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "L'Oscura Legione": {
        "nome": "L'Oscura Legione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Oscura Legione"
        ],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "L'Oscura Legione",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. Puoi assegnare qualsiasi carta dell'Oscura Simmetria ai tuoi guerrieri dell'Oscura Legione, in qualunque momento e senza nessun costo sia in D che in azioni.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "CARTA ALLEANZA. Fai riferimento alla CARTA DELLE REGOLE DELL'ALLEANZA. Puoi assegnare qualsiasi carta dell'Oscura Simmetria ai tuoi guerrieri dell'Oscura Legione, in qualunque momento e senza nessun costo sia in D che in azioni.",
        "flavour_text": "",
        "keywords": [
            "Alleanza"
        ],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Illuminato": {
        "nome": "Illuminato",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Eretico",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Illuminato",
                "tipo_effetto": "Controllo",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SU QUALSIASI ERETICO IN OGNI MOMENTO. Questo guerriero è stato convertito alla forza del Bene e viene ora considerato un Doomtrooper non affiliato. Tutte le carte dell'Oscura Legione assegnate vengono scartate. Questa carta cancella l'effetto di CORROTTO DALL'OSCURITÀ e CORROTTO DAL MALE.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI ERETICO IN OGNI MOMENTO. Questo guerriero è stato convertito alla forza del Bene e viene ora considerato un Doomtrooper non affiliato. Tutte le carte dell'Oscura Legione assegnate vengono scartate. Questa carta cancella l'effetto di CORROTTO DALL'OSCURITÀ e CORROTTO DAL MALE.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Eretici"],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Inquisizione": {
        "nome": "Inquisizione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero della Fratellanza",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Inquisizione",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE AD OGNI GUERRIERO DELLA FRATELLANZA AL COSTO DI UN'AZIONE. Questo guerriero potrà forzare ogni CULTISTA in gioco a modificare l'affiliazione dichiarata (Doomtrooper o Eretico) in qualunque momento. Questo ha la precedenza sulla volontà del CULTISTA.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE AD OGNI GUERRIERO DELLA FRATELLANZA AL COSTO DI UN'AZIONE. Questo guerriero potrà forzare ogni CULTISTA in gioco a modificare l'affiliazione dichiarata (Doomtrooper o Eretico) in qualunque momento. Questo ha la precedenza sulla volontà del CULTISTA.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Insuccesso Della Simmetria": {
        "nome": "Insuccesso Della Simmetria",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Insuccesso Della Simmetria",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Tutte la carte dell'Oscura Simmetria in gioco vengono scartate.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutte la carte dell'Oscura Simmetria in gioco vengono scartate.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Affaticato Dal Combattimento": {
        "nome": "Affaticato Dal Combattimento",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Prossimo Turno",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Affaticato Dal Combattimento",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "combattimento e sparare",
                "descrizione_effetto": "GIOCABILE SU QUALSIASI SQUADRA O SCHIERAMENTO AL COSTO DI UN'AZIONE. Tutti i guerrieri appartenenti alla Squadra/Schieramento bersaglio dimezzano i loro valori base di C, S e A (arrotondati per eccesso) fino all'inizio del tuo prossimo turno.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI SQUADRA O SCHIERAMENTO AL COSTO DI UN'AZIONE. Tutti i guerrieri appartenenti alla Squadra/Schieramento bersaglio dimezzano i loro valori base di C, S e A (arrotondati per eccesso) fino all'inizio del tuo prossimo turno.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Collasso Economico": {
        "nome": "Collasso Economico",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Collasso Economico",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Tutti i giocatori perdono la metà dei loro punti D (arrotondati per eccesso). Tutte le FABBRICHE e i COMPLESSI INDUSTRIALI in gioco vengono coperti e considerati in disarmo. Dovete spendere due azioni per riattivare una FABBRICA e tre azioni per riattivare un COMPLESSO INDUSTRIALE.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutti i giocatori perdono la metà dei loro punti D (arrotondati per eccesso). Tutte le FABBRICHE e i COMPLESSI INDUSTRIALI in gioco vengono coperti e considerati in disarmo. Dovete spendere due azioni per riattivare una FABBRICA e tre azioni per riattivare un COMPLESSO INDUSTRIALE.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Convoglio": {
        "nome": "Convoglio",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri Propri",
        "durata": "Fino Fine Turno",
        "timing": "Turno Proprio",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Convoglio",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE DURANTE IL TUO TURNO, SOLO NELLE PARTITE A SQUADRE. Tutti i membri della tua squadra possono trasferire carte Equipaggiamento fra i guerrieri in gioco al costo di un'azione. Le carte possono essere trasferite fra Squadre e Schieramento.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL TUO TURNO, SOLO NELLE PARTITE A SQUADRE. Tutti i membri della tua squadra possono trasferire carte Equipaggiamento fra i guerrieri in gioco al costo di un'azione. Le carte possono essere trasferite fra Squadre e Schieramento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Disperso In Azione": {
        "nome": "Disperso In Azione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Disperso In Azione",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE DA OGNI DOOMTROOPER IN QUALUNQUE MOMENTO. Mentre si trova in gioco il guerriero viene considerato DISPERSO IN AZIONE. Il guerriero non può eseguire azioni, essere attaccato o utilizzare gli Incantesimi dell'Arte. I guerrieri dispersi non possono proteggere il GIOCATORE da eventuali attacchi.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE DA OGNI DOOMTROOPER IN QUALUNQUE MOMENTO. Mentre si trova in gioco il guerriero viene considerato DISPERSO IN AZIONE. Il guerriero non può eseguire azioni, essere attaccato o utilizzare gli Incantesimi dell'Arte. I guerrieri dispersi non possono proteggere il GIOCATORE da eventuali attacchi.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtrooper"],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Eclissi Totale": {
        "nome": "Eclissi Totale",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Prossimo Turno",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Eclissi Totale",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Copri TUTTE le carte in gioco. Le carte coperte non hanno NESSUN effetto sul gioco (ad eccezione dei guerrieri, considerati in copertura). Un giocatore deve spendere un'azione per SCOPRIRE una qualsiasi carta. Le carte equipaggiamento non vengono girate insieme con le carte alle quali sono state assegnate, ma devono essere girate individualmente per avere ancora effetto.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Copri TUTTE le carte in gioco. Le carte coperte non hanno NESSUN effetto sul gioco (ad eccezione dei guerrieri, considerati in copertura). Un giocatore deve spendere un'azione per SCOPRIRE una qualsiasi carta. Le carte equipaggiamento non vengono girate insieme con le carte alle quali sono state assegnate, ma devono essere girate individualmente per avere ancora effetto.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Eguaglianza Di Diritti": {
        "nome": "Eguaglianza Di Diritti",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Giocatori",
        "durata": "Fino Prossimo Turno",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Eguaglianza Di Diritti",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI UN'AZIONE. Mentre si trova in gioco nessun giocatore può eseguire più di una azione di attacco tra una fase Pescare e l'altra.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Mentre si trova in gioco nessun giocatore può eseguire più di una azione di attacco tra una fase Pescare e l'altra.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Estorsione": {
        "nome": "Estorsione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore Avversario",
        "durata": "Istantanea",
        "timing": "Turno Avversario",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Estorsione",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "azioni",
                "descrizione_effetto": "GIOCABILE SU QUALSIASI GIOCATORE DURANTE IL SUO TURNO, PRIMA CHE VENGANO COMPIUTE AZIONI. Per ogni 4D che spendi, l'avversario perde un'azione. Non puoi mai privare un avversario della sua ultima azione.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU QUALSIASI GIOCATORE DURANTE IL SUO TURNO, PRIMA CHE VENGANO COMPIUTE AZIONI. Per ogni 4D che spendi, l'avversario perde un'azione. Non puoi mai privare un avversario della sua ultima azione.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ferite Infette": {
        "nome": "Ferite Infette",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ferite Infette",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Tutti i guerrieri feriti vengono scartati senza ricevere punti.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutti i guerrieri feriti vengono scartati senza ricevere punti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Forzatura": {
        "nome": "Forzatura",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Forzatura",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSOCIABILE ALLA PARTITA IN OGNI MOMENTO. Questa carta non può essere scartata. Mentre questa carta è in gioco, anche se vengono uccisi guerrieri della tua Squadra o Schieramento, il giocatore avversario può guadagnare solo punti D.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSOCIABILE ALLA PARTITA IN OGNI MOMENTO. Questa carta non può essere scartata. Mentre questa carta è in gioco, anche se vengono uccisi guerrieri della tua Squadra o Schieramento, il giocatore avversario può guadagnare solo punti D.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Inversione Del Momentum": {
        "nome": "Inversione Del Momentum",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Inversione Del Momentum",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Questa carta può avere effetto solo una volta nel corso di una partita. Se giocata senza successo, altre copie della stessa carta possono essere giocate. La direzione di gioco si inverte dopo il turno del giocatore che utilizza questa carta.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Questa carta può avere effetto solo una volta nel corso di una partita. Se giocata senza successo, altre copie della stessa carta possono essere giocate. La direzione di gioco si inverte dopo il turno del giocatore che utilizza questa carta.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "L'Oro Degli Sciocchi": {
        "nome": "L'Oro Degli Sciocchi",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "L'Oro Degli Sciocchi",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN GUERRIERO E' STATO INTRODOTTO IN GIOCO PAGANDO IL SUO VALORE IN D. I D spesi erano falsi e devono essere ripagati. Se non vengono ripagati, il guerriero deve essere scartato.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN GUERRIERO E' STATO INTRODOTTO IN GIOCO PAGANDO IL SUO VALORE IN D. I D spesi erano falsi e devono essere ripagati. Se non vengono ripagati, il guerriero deve essere scartato.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Lealta": {
        "nome": "Lealta",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Lealta",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE AD OGNI DOOMTROOPER AL COSTO DI UN'AZIONE. Fintanto che questa carta rimane in gioco il guerriero non potrà mai cambiare l'icona di legame, diventare un Eretico o venire reclutato in un'altra. Se il guerriero ha già modificato la sua affiliazione ritornerà al suo status originario.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE AD OGNI DOOMTROOPER AL COSTO DI UN'AZIONE. Fintanto che questa carta rimane in gioco il guerriero non potrà mai cambiare l'icona di legame, diventare un Eretico o venire reclutato in un'altra. Se il guerriero ha già modificato la sua affiliazione ritornerà al suo status originario.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtrooper"],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Logorio": {
        "nome": "Logorio",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Continua",
        "timing": "Turno Proprio",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Logorio",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "GIOCABILE AL COSTO DI DUE AZIONI. Questa carta rimane in gioco. All'inizio del turno di ogni giocatore, prima che altre carte abbiano effetto, il giocatore deve pagare 1D per ogni sua carta guerriero, equipaggiamento, fortificazione, reliquia e Warzone in gioco. Le carte che non vengono pagate sono scartate.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI DUE AZIONI. Questa carta rimane in gioco. All'inizio del turno di ogni giocatore, prima che altre carte abbiano effetto, il giocatore deve pagare 1D per ogni sua carta guerriero, equipaggiamento, fortificazione, reliquia e Warzone in gioco. Le carte che non vengono pagate sono scartate.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Mancanza Di Fede": {
        "nome": "Mancanza Di Fede",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero della Fratellanza",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Mancanza Di Fede",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A OGNI GUERRIERO DELLA FRATELLANZA AL COSTO DI UN'AZIONE. Questo guerriero non potrà più attaccare o usare gli incantesimi dell'Arte fintanto che ha questa carta assegnata. Il guerriero può essere attaccato normalmente.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A OGNI GUERRIERO DELLA FRATELLANZA AL COSTO DI UN'AZIONE. Questo guerriero non potrà più attaccare o usare gli incantesimi dell'Arte fintanto che ha questa carta assegnata. Il guerriero può essere attaccato normalmente.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Fratellanza"],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Martire": {
        "nome": "Martire",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri Propri",
        "durata": "Permanente",
        "timing": "Quando Ucciso",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Martire",
                "tipo_effetto": "Modificatore",
                "valore": 2,
                "statistica_target": "combattimento e sparare",
                "descrizione_effetto": "GIOCABILE IMMEDIATAMENTE DOPO LA MORTE DI UNA PERSONALITÀ DOOMTROOPER. La morte della Personalità ispira tutti i Doomtrooper con la stessa icona di legame in gioco, modificando con un +2 i loro valori di C, S e A. Questa carta rimane in gioco fino a quando la Personalità ispiratrice non ritorna in gioco.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO LA MORTE DI UNA PERSONALITÀ DOOMTROOPER. La morte della Personalità ispira tutti i Doomtrooper con la stessa icona di legame in gioco, modificando con un +2 i loro valori di C, S e A. Questa carta rimane in gioco fino a quando la Personalità ispiratrice non ritorna in gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Missione Di Salvataggio": {
        "nome": "Missione Di Salvataggio",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri Propri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Missione Di Salvataggio",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI UN'AZIONE. Tutti i tuoi guerrieri CATTURATI o considerati DISPERSI IN AZIONE vengono riportati nella Squadra o Schieramento.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Tutti i tuoi guerrieri CATTURATI o considerati DISPERSI IN AZIONE vengono riportati nella Squadra o Schieramento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Niente E' Sacro": {
        "nome": "Niente E' Sacro",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Niente E' Sacro",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI UN'AZIONE. Una volta utilizzata elimina questa carta dal gioco. Puoi immediatamente cambiare posto con un altro giocatore. Viene modificata solo la posizione dei giocatori (i giocatori mantengono il possesso delle proprie carte). Non può essere usato nelle partite con solo 2 giocatori.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Una volta utilizzata elimina questa carta dal gioco. Puoi immediatamente cambiare posto con un altro giocatore. Viene modificata solo la posizione dei giocatori (i giocatori mantengono il possesso delle proprie carte). Non può essere usato nelle partite con solo 2 giocatori.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Primo Emendamento": {
        "nome": "Primo Emendamento",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Primo Emendamento",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSOCIABILE ALLA PARTITA IN OGNI MOMENTO. Questa carta non può essere scartata. Tutti i guerrieri che sono \"considerati\" come qualcosa (es: considerato un Eretico) potranno utilizzare tutte le abilità speciali scritte sulla carta alla quale fanno riferimento solo se una di queste carte è effettivamente in gioco.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSOCIABILE ALLA PARTITA IN OGNI MOMENTO. Questa carta non può essere scartata. Tutti i guerrieri che sono \"considerati\" come qualcosa (es: considerato un Eretico) potranno utilizzare tutte le abilità speciali scritte sulla carta alla quale fanno riferimento solo se una di queste carte è effettivamente in gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Raddoppio": {
        "nome": "Raddoppio",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Raddoppio",
                "tipo_effetto": "Scarto_Carte",
                "valore": 2,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI DUE AZIONI. Con questa carta in gioco puoi scartare fino a due carte nella tua fase scartare. Giocare RADDOPPIO ti obbliga a scartare la carta MANIFESTAZIONE DEL DESTINO (e viceversa).",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI DUE AZIONI. Con questa carta in gioco puoi scartare fino a due carte nella tua fase scartare. Giocare RADDOPPIO ti obbliga a scartare la carta MANIFESTAZIONE DEL DESTINO (e viceversa).",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Recupero Crediti": {
        "nome": "Recupero Crediti",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Recupero Crediti",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "GIOCABILE AL COSTO DI UN'AZIONE. Una volta utilizzata elimina questa carta dal gioco. Scarta uno dei tuoi guerrieri in gioco per guadagnare il doppio del suo attuale valore V in D.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Una volta utilizzata elimina questa carta dal gioco. Scarta uno dei tuoi guerrieri in gioco per guadagnare il doppio del suo attuale valore V in D.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Retribuzione": {
        "nome": "Retribuzione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore Avversario",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Retribuzione",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "punti_promozione",
                "descrizione_effetto": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN GIOCATORE DECIDE DI GUADAGNARE PUNTI PROMOZIONE ATTACCANDO UNO DEI TUOI GUERRIERI. Il giocatore deve pagarti 2D per ogni Punto Promozione ottenuto. Se il giocatore non è in grado di pagare TUTTI i Punti Promozione, non ne guadagna nessuno. Ogni D guadagnato viene mantenuto e può essere usato per convertire punti D in punti P.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UN GIOCATORE DECIDE DI GUADAGNARE PUNTI PROMOZIONE ATTACCANDO UNO DEI TUOI GUERRIERI. Il giocatore deve pagarti 2D per ogni Punto Promozione ottenuto. Se il giocatore non è in grado di pagare TUTTI i Punti Promozione, non ne guadagna nessuno. Ogni D guadagnato viene mantenuto e può essere usato per convertire punti D in punti P.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Richiamo": {
        "nome": "Richiamo",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Richiamo",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IMMEDIATAMENTE DOPO CHE UNA DELLE TUE CARTE SPECIALI CON CARATTERISTICA \"QUESTA CARTA RIMANE IN GIOCO\" VIENE SCARTATA. Una volta utilizzata elimina questa carta. Puoi immediatamente riprendere in mano la carta appena scartata. Puoi avere una sola carta \"RICHIAMO\" nel tuo mazzo.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UNA DELLE TUE CARTE SPECIALI CON CARATTERISTICA \"QUESTA CARTA RIMANE IN GIOCO\" VIENE SCARTATA. Una volta utilizzata elimina questa carta. Puoi immediatamente riprendere in mano la carta appena scartata. Puoi avere una sola carta \"RICHIAMO\" nel tuo mazzo.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ripensamento": {
        "nome": "Ripensamento",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Entrambi i Combattenti",
        "durata": "Istantanea",
        "timing": "In Combattimento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ripensamento",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE DURANTE IL COMBATTIMENTO. Una volta utilizzata elimina questa carta dal gioco. Il combattimento cessa immediatamente e tutti i guerrieri partecipanti ritornano in mano ai legittimi Giocatori. Tutte le carte assegnate a questi guerrieri vengono scartate.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO. Una volta utilizzata elimina questa carta dal gioco. Il combattimento cessa immediatamente e tutti i guerrieri partecipanti ritornano in mano ai legittimi Giocatori. Tutte le carte assegnate a questi guerrieri vengono scartate.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Risorse Limitate": {
        "nome": "Risorse Limitate",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Giocatori",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Risorse Limitate",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSOCIABILE ALLA PARTITA IN OGNI MOMENTO. Questa carta non può essere scartata. Mentre si trova in gioco ogni guerriero che attacca con successo un GIOCATORE guadagna solo Punti Destino. Non vengono guadagnati Punti Promozione.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSOCIABILE ALLA PARTITA IN OGNI MOMENTO. Questa carta non può essere scartata. Mentre si trova in gioco ogni guerriero che attacca con successo un GIOCATORE guadagna solo Punti Destino. Non vengono guadagnati Punti Promozione.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ritorsione": {
        "nome": "Ritorsione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Avversario",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ritorsione",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "combattimento e sparare",
                "descrizione_effetto": "GIOCABILE DURANTE IL COMBATTIMENTO SU UN GUERRIERO AL QUALE E' STATA ASSEGNATA UNA CARTA DELL'OSCURA SIMMETRIA. Tutti i modificatori positivi a C, S o A relativi alla carta dell'Oscura Simmetria diventano negativi nel corso di questo combattimento. I valori non possono comunque scendere al di sotto di 0.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO SU UN GUERRIERO AL QUALE E' STATA ASSEGNATA UNA CARTA DELL'OSCURA SIMMETRIA. Tutti i modificatori positivi a C, S o A relativi alla carta dell'Oscura Simmetria diventano negativi nel corso di questo combattimento. I valori non possono comunque scendere al di sotto di 0.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Scambi": {
        "nome": "Scambi",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri Propri",
        "durata": "Fino Fine Turno",
        "timing": "Turno Proprio",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Scambi",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE DURANTE IL TUO TURNO SOLO NELLE PARTITE A SQUADRE. Giocatori della stessa squadra possono scambiarsi liberamente i guerrieri della squadra/schieramento al costo di un'azione per guerriero. Non è consentito trasferire un guerriero da una squadra ad uno schieramento.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL TUO TURNO SOLO NELLE PARTITE A SQUADRE. Giocatori della stessa squadra possono scambiarsi liberamente i guerrieri della squadra/schieramento al costo di un'azione per guerriero. Non è consentito trasferire un guerriero da una squadra ad uno schieramento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Senza Carburante": {
        "nome": "Senza Carburante",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Senza Carburante",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI UN'AZIONE. Una volta utilizzata elimina questa carta dal gioco. Tutti i VEICOLI in gioco e tutte le carte considerate VEICOLI vengono scartate. I guerrieri scartati in questo modo non fanno guadagnare punti.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Una volta utilizzata elimina questa carta dal gioco. Tutti i VEICOLI in gioco e tutte le carte considerate VEICOLI vengono scartate. I guerrieri scartati in questo modo non fanno guadagnare punti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Soccorso Estremo": {
        "nome": "Soccorso Estremo",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Avversario",
        "durata": "Permanente",
        "timing": "Quando Ucciso",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Soccorso Estremo",
                "tipo_effetto": "Guarigione",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IMMEDIATAMENTE DOPO LA MORTE DI UN DOOMTROOPER DI UN ALTRO GIOCATORE. Il guerriero dell'altro giocatore viene miracolosamente salvato e ripristinato allo status che aveva prima del combattimento. Assegna questa carta al Doomtrooper: nel periodo in cui questa carta rimane assegnata, il guerriero non potrà attaccare i tuoi Doomtrooper.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO LA MORTE DI UN DOOMTROOPER DI UN ALTRO GIOCATORE. Il guerriero dell'altro giocatore viene miracolosamente salvato e ripristinato allo status che aveva prima del combattimento. Assegna questa carta al Doomtrooper: nel periodo in cui questa carta rimane assegnata, il guerriero non potrà attaccare i tuoi Doomtrooper.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Surplus": {
        "nome": "Surplus",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Surplus",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Questa carta rimane in gioco. Mentre questa carta è in gioco sei immune agli effetti delle carte COLLASSO ECONOMICO e LOGORIO.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Questa carta rimane in gioco. Mentre questa carta è in gioco sei immune agli effetti delle carte COLLASSO ECONOMICO e LOGORIO.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Sviluppi Ostili": {
        "nome": "Sviluppi Ostili",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore Avversario",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Sviluppi Ostili",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI UN'AZIONE. Puoi immediatamente eliminare dal gioco qualsiasi carta ALLEANZA.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Puoi immediatamente eliminare dal gioco qualsiasi carta ALLEANZA.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Tabula Rasa": {
        "nome": "Tabula Rasa",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Tabula Rasa",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI TRE AZIONI. Una volta utilizzata elimina questa carta dal gioco. Tutte le carte in gioco ad eccezione dei guerrieri vengono scartate. Puoi avere una sola TABULA RASA nel tuo mazzo.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI TRE AZIONI. Una volta utilizzata elimina questa carta dal gioco. Tutte le carte in gioco ad eccezione dei guerrieri vengono scartate. Puoi avere una sola TABULA RASA nel tuo mazzo.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Tenuto Al Guinzaglio": {
        "nome": "Tenuto Al Guinzaglio",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero dell'Oscura Legione",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Tenuto Al Guinzaglio",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A OGNI GUERRIERO DELL'OSCURA LEGIONE AL COSTO DI UN'AZIONE. Il guerriero bersaglio non può attaccare a meno che il giocatore non paghi 5D.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A OGNI GUERRIERO DELL'OSCURA LEGIONE AL COSTO DI UN'AZIONE. Il guerriero bersaglio non può attaccare a meno che il giocatore non paghi 5D.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Oscura Legione"],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Vantaggio Strategico": {
        "nome": "Vantaggio Strategico",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Attaccante",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Vantaggio Strategico",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "combattimento, sparare e armatura",
                "descrizione_effetto": "GIOCABILE DURANTE UN COMBATTIMENTO SU UN GUERRIERO IN ATTACCO CONTRO UN GUERRIERO CHE UTILIZZA UNA WARZONE. L'attaccante guadagna TUTTI i modificatori positivi OPPURE tutti i modificatori negativi a C, S, A, e V elencati nella carta Warzone (puoi scegliere quali modificatori considerare). Il difensore guadagna normalmente i modificatori della Warzone.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO SU UN GUERRIERO IN ATTACCO CONTRO UN GUERRIERO CHE UTILIZZA UNA WARZONE. L'attaccante guadagna TUTTI i modificatori positivi OPPURE tutti i modificatori negativi a C, S, A, e V elencati nella carta Warzone (puoi scegliere quali modificatori considerare). Il difensore guadagna normalmente i modificatori della Warzone.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Vicino Ma Non Troppo": {
        "nome": "Vicino Ma Non Troppo",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore Avversario",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Vicino Ma Non Troppo",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IMMEDIATAMENTE DOPO CHE L'AVVERSARIO HA VINTO IL GIOCO. Può essere giocata solo una volta per ogni partita, e non può essere annullata. La condizione di vittoria viene aumentata di 3 Punti Promozione rispetto al numero di Punti Promozione raggiunti dall'avversario.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE L'AVVERSARIO HA VINTO IL GIOCO. Può essere giocata solo una volta per ogni partita, e non può essere annullata. La condizione di vittoria viene aumentata di 3 Punti Promozione rispetto al numero di Punti Promozione raggiunti dall'avversario.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Warzone Fortificata": {
        "nome": "Warzone Fortificata",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Warzone Fortificata",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SU UNA TUA WARZONE IN OGNI MOMENTO. I guerrieri non possono più attaccarTI anche se sei senza guerrieri e guadagnare Punti Promozione. Possono ancora attaccarti per guadagnare Punti Destino. Elimina questa carta quando un guerriero viene introdotto nella tua Squadra o Schieramento.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UNA TUA WARZONE IN OGNI MOMENTO. I guerrieri non possono più attaccarTI anche se sei senza guerrieri e guadagnare Punti Promozione. Possono ancora attaccarti per guadagnare Punti Destino. Elimina questa carta quando un guerriero viene introdotto nella tua Squadra o Schieramento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ammutinamento": {
        "nome": "Ammutinamento",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Avversario",
        "durata": "Istantanea",
        "timing": "In Combattimento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Ammutinamento",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI UN'AZIONE DI ATTACCO SU UN GUERRIERO NEMICO DELL'OSCURA LEGIONE CHE PUO' PARTECIPARE AL COMBATTIMENTO. UNA VOLTA UTILIZZATA ELIMINA QUESTA CARTA DAL GIOCO. Il guerriero attacca il proprio controllore e tu guadagni la metà del suo attuale valore V (arrotondato per difetto) in Punti Promozione.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE DI ATTACCO SU UN GUERRIERO NEMICO DELL'OSCURA LEGIONE CHE PUO' PARTECIPARE AL COMBATTIMENTO. UNA VOLTA UTILIZZATA ELIMINA QUESTA CARTA DAL GIOCO. Il guerriero attacca il proprio controllore e tu guadagni la metà del suo attuale valore V (arrotondato per difetto) in Punti Promozione.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Oscura Legione"],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Impalato": {
        "nome": "Impalato",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero dell'Oscura Legione",
        "durata": "Permanente",
        "timing": "In Combattimento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Impalato",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "armatura",
                "descrizione_effetto": "GIOCABILE SU UN GUERRIERO DELL'OSCURA LEGIONE DURANTE IL COMBATTIMENTO CORPO A CORPO. Il guerriero impala permanentemente il suo avversario se decide di ferirlo (non vengono guadagnati punti). Posiziona l'avversario sotto la carta del guerriero dell'Oscura Legione. Il guerriero impalato modifica di +X la caratteristica A dell'impalatore, dove X è il valore base V dell'impalato. Un guerriero può impalare un solo avversario.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DELL'OSCURA LEGIONE DURANTE IL COMBATTIMENTO CORPO A CORPO. Il guerriero impala permanentemente il suo avversario se decide di ferirlo (non vengono guadagnati punti). Posiziona l'avversario sotto la carta del guerriero dell'Oscura Legione. Il guerriero impalato modifica di +X la caratteristica A dell'impalatore, dove X è il valore base V dell'impalato. Un guerriero può impalare un solo avversario.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Oscura Legione"],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Gettale Via!": {
        "nome": "Gettale Via!",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Gettale Via!",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO SU QUALSIASI GIOCATORE. Il giocatore deve sostituire tutte le carte in mano con un identico numero di carte prelevate dal fondo del suo mazzo di carte da pescare (le carte sostituite devono essere messe in fondo al mazzo di carte da pescare).",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO SU QUALSIASI GIOCATORE. Il giocatore deve sostituire tutte le carte in mano con un identico numero di carte prelevate dal fondo del suo mazzo di carte da pescare (le carte sostituite devono essere messe in fondo al mazzo di carte da pescare).",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Documento Rubato": {
        "nome": "Documento Rubato",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore Avversario",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Documento Rubato",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IMMEDIATAMENTE DOPO CHE UNA CARTA SPECIALE È STATA GIOCATA DA UN AVVERSARIO. Una volta utilizzata elimina questa carta dal gioco. Il tuo avversario non può utilizzare questa carta ma Tu sei libero di utilizzarla come credi. Deve comunque essere una carta che puoi utilizzare e la devi giocare immediatamente.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UNA CARTA SPECIALE È STATA GIOCATA DA UN AVVERSARIO. Una volta utilizzata elimina questa carta dal gioco. Il tuo avversario non può utilizzare questa carta ma Tu sei libero di utilizzarla come credi. Deve comunque essere una carta che puoi utilizzare e la devi giocare immediatamente.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Yahoo!": {
        "nome": "Yahoo!",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Yahoo!",
                "tipo_effetto": "Modificatore",
                "valore": 2,
                "statistica_target": "punti_promozione",
                "descrizione_effetto": "ASSEGNABILE A QUALSIASI DOOMTROOPER O ERETICO. Ogni volta che questo guerriero uccide un avversario guadagna 2 punti extra. Tutte le modifiche relative al conteggio dei punti guadagnati devono essere applicate PRIMA di aggiungere questi punti extra.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A QUALSIASI DOOMTROOPER O ERETICO. Ogni volta che questo guerriero uccide un avversario guadagna 2 punti extra. Tutte le modifiche relative al conteggio dei punti guadagnati devono essere applicate PRIMA di aggiungere questi punti extra.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtrooper o Eretici"],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Giorno Di Lutto": {
        "nome": "Giorno Di Lutto",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Prossimo Turno",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Giorno Di Lutto",
                "tipo_effetto": "Modificatore",
                "valore": -5,
                "statistica_target": "combattimento e sparare",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Una volta utilizzata, elimina questa carta dal gioco. Tutti i guerrieri con icona di Legame Bauhaus subiscono un -5 in C, S e A fino all'inizio del tuo prossimo Turno.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Una volta utilizzata, elimina questa carta dal gioco. Tutti i guerrieri con icona di Legame Bauhaus subiscono un -5 in C, S e A fino all'inizio del tuo prossimo Turno.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Qualita Superiore": {
        "nome": "Qualita Superiore",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Equipaggiamento",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Qualita Superiore",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSOCIABILE A UNA CARTA EQUIPAGGIAMENTO AL COSTO DI UN'AZIONE. La carta Equipaggiamento non può venire scartata se prima non viene scartata questa carta.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSOCIABILE A UNA CARTA EQUIPAGGIAMENTO AL COSTO DI UN'AZIONE. La carta Equipaggiamento non può venire scartata se prima non viene scartata questa carta.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Corto Circuito": {
        "nome": "Corto Circuito",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Corto Circuito",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI TRE AZIONI E SPENDENDO 10D. Tutti i guerrieri Cybertronic in gioco si ritirano nei rispettivi mazzi di carte Scartate. Non guadagnate alcun Punto.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI TRE AZIONI E SPENDENDO 10D. Tutti i guerrieri Cybertronic in gioco si ritirano nei rispettivi mazzi di carte Scartate. Non guadagnate alcun Punto.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Tecnologia Scadente": {
        "nome": "Tecnologia Scadente",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Avversario",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Tecnologia Scadente",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSOCIABILE A UN GUERRIERO CYBERTRONIC AL COSTO DI UN'AZIONE. Il guerriero non può compiere nessun'Azione di Attacco finché questa carta non viene rimossa. Se viene Attaccato, può rispondere normalmente.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSOCIABILE A UN GUERRIERO CYBERTRONIC AL COSTO DI UN'AZIONE. Il guerriero non può compiere nessun'Azione di Attacco finché questa carta non viene rimossa. Se viene Attaccato, può rispondere normalmente.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Fede Vacillante": {
        "nome": "Fede Vacillante",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero della Fratellanza",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Fede Vacillante",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GUERRIERO DELLA FRATELLANZA AL COSTO DI DUE AZIONI. Mentre questa carta è in gioco, ogni volta che il guerriero lancia un incantesimo dell'Arte, deve pagare il doppio dei Punti D che occorrono per lanciarlo.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GUERRIERO DELLA FRATELLANZA AL COSTO DI DUE AZIONI. Mentre questa carta è in gioco, ogni volta che il guerriero lancia un incantesimo dell'Arte, deve pagare il doppio dei Punti D che occorrono per lanciarlo.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Solo Fratellanza"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Indizi": {
        "nome": "Indizi",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero dell'Oscura Simmetria",
        "durata": "Istantanea",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Indizi",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SU UN GUERRIERO DELL'OSCURA SIMMETRIA AL COSTO DI DUE AZIONI. Tutti i tuoi MORTIFICATOR possono subito Attaccare una volta questo guerriero. Esegui ogni Attacco separatamente, nell'ordine che preferisci. Elimina questa carta dal gioco dopo averla usata.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DELL'OSCURA SIMMETRIA AL COSTO DI DUE AZIONI. Tutti i tuoi MORTIFICATOR possono subito Attaccare una volta questo guerriero. Esegui ogni Attacco separatamente, nell'ordine che preferisci. Elimina questa carta dal gioco dopo averla usata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Solo Oscura Legione"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Nascosto": {
        "nome": "Nascosto",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Nascosto",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSOCIABILE A UN MORTIFICATOR AL COSTO DI UN'AZIONE. Mentre questa carta è in gioco, il guerriero non può Attaccare né venire Attaccato. Il giocatore interessato può rimuovere questa carta dal gioco in qualsiasi momento (eccetto durante un combattimento) per permettere al suo guerriero di compiere subito un Attacco gratis.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSOCIABILE A UN MORTIFICATOR AL COSTO DI UN'AZIONE. Mentre questa carta è in gioco, il guerriero non può Attaccare né venire Attaccato. Il giocatore interessato può rimuovere questa carta dal gioco in qualsiasi momento (eccetto durante un combattimento) per permettere al suo guerriero di compiere subito un Attacco gratis.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Riflessione": {
        "nome": "Riflessione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Fino Fine Combattimento",
        "timing": "In Risposta",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Riflessione",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SUBITO DOPO IL LANCIO DI UN INCANTESIMO DELL'ARTE. L'effetto dell'incantesimo viene riflesso contro chi lo ha lanciato, che viene colpito dall'incantesimo come se fosse il vero bersaglio. Oppure gli effetti dell'incantesimo possono venire negati, invece che riflessi (come con la carta INTERFERENZA).",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SUBITO DOPO IL LANCIO DI UN INCANTESIMO DELL'ARTE. L'effetto dell'incantesimo viene riflesso contro chi lo ha lanciato, che viene colpito dall'incantesimo come se fosse il vero bersaglio. Oppure gli effetti dell'incantesimo possono venire negati, invece che riflessi (come con la carta INTERFERENZA).",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Santo Protettore": {
        "nome": "Santo Protettore",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Santo Protettore",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SU UN TUO MORTIFICATOR DURANTE UN COMBATTIMENTO NEL QUALE SIA COINVOLTO UN TUO DOOMTROOPER. Il Mortificator Attacca l'avversario del Doomtrooper prima che il tuo Doomtrooper sia Attaccato. L'avversario non può rispondere a questo Attacco.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN TUO MORTIFICATOR DURANTE UN COMBATTIMENTO NEL QUALE SIA COINVOLTO UN TUO DOOMTROOPER. Il Mortificator Attacca l'avversario del Doomtrooper prima che il tuo Doomtrooper sia Attaccato. L'avversario non può rispondere a questo Attacco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Sara Fatto, Eccellenza": {
        "nome": "Sara Fatto, Eccellenza",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero della Fratellanza",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Sara Fatto, Eccellenza",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GUERRIERO DELLA FRATELLANZA IN OGNI MOMENTO. Scegli uno dei cinque Apostoli. Mentre questa carta è in gioco, ogni D speso per lanciare incantesimi dell'Arte contro i Seguaci di quell'Apostolo vale 2D.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GUERRIERO DELLA FRATELLANZA IN OGNI MOMENTO. Scegli uno dei cinque Apostoli. Mentre questa carta è in gioco, ogni D speso per lanciare incantesimi dell'Arte contro i Seguaci di quell'Apostolo vale 2D.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Solo Fratellanza"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Senza Tregua": {
        "nome": "Senza Tregua",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Avversario",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Senza Tregua",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "combattimento",
                "descrizione_effetto": "GIOCABILE DURANTE IL COMBATTIMENTO SU UN QUALSIASI MORTIFICATOR CHE STIA COMBATTENDO. La caratteristica C non modificata del Mortificator è triplicata fino alla fine del combattimento.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO SU UN QUALSIASI MORTIFICATOR CHE STIA COMBATTENDO. La caratteristica C non modificata del Mortificator è triplicata fino alla fine del combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Amnesia": {
        "nome": "Amnesia",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Amnesia",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GUERRIERO IN OGNI MOMENTO. Mentre questa carta è in gioco, il guerriero perde tutte le abilità speciali (ma non le restrizioni) scritte sulla sua carta. I suoi valori C, S, A e V non vengono modificati.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GUERRIERO IN OGNI MOMENTO. Mentre questa carta è in gioco, il guerriero perde tutte le abilità speciali (ma non le restrizioni) scritte sulla sua carta. I suoi valori C, S, A e V non vengono modificati.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Addestramento": {
        "nome": "Addestramento",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Prossimo Turno",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Addestramento",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SU UNA SQUADRA O SCHIERAMENTO AL COSTO DI UN'AZIONE. Scarta questa carta all'inizio del tuo prossimo Turno. Mentre questa carta è in gioco, i guerrieri nella Squadra o Schieramento scelta sono in Addestramento e non possono né Attaccare né venire Attaccati.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UNA SQUADRA O SCHIERAMENTO AL COSTO DI UN'AZIONE. Scarta questa carta all'inizio del tuo prossimo Turno. Mentre questa carta è in gioco, i guerrieri nella Squadra o Schieramento scelta sono in Addestramento e non possono né Attaccare né venire Attaccati.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ambasciata": {
        "nome": "Ambasciata",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Fortificazione",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ambasciata",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Questa carta rimane in gioco. Scegli una qualsiasi carta FORTIFICAZIONE in gioco. Mentre l'Ambasciata è in gioco, anche tu e/o le tue forze guadagnate gli effetti della Fortificazione, come se fosse vostra. Se la Fortificazione viene scartata, viene scartata anche l'Ambasciata.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Questa carta rimane in gioco. Scegli una qualsiasi carta FORTIFICAZIONE in gioco. Mentre l'Ambasciata è in gioco, anche tu e/o le tue forze guadagnate gli effetti della Fortificazione, come se fosse vostra. Se la Fortificazione viene scartata, viene scartata anche l'Ambasciata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Antidoto": {
        "nome": "Antidoto",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Antidoto",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO SU UN GUERRIERO AVVELENATO. Gli effetti del VELENO vengono annullati.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO SU UN GUERRIERO AVVELENATO. Gli effetti del VELENO vengono annullati.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Arma Celata": {
        "nome": "Arma Celata",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Arma Celata",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE DURANTE UN COMBATTIMENTO SU UN GUERRIERO CHE STA COMBATTENDO. Puoi subito equipaggiare il guerriero con un'ARMA che hai in mano. Puoi anche prendere l'Arma dal tuo mazzo di carte Scartate, pagando 8D.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO SU UN GUERRIERO CHE STA COMBATTENDO. Puoi subito equipaggiare il guerriero con un'ARMA che hai in mano. Puoi anche prendere l'Arma dal tuo mazzo di carte Scartate, pagando 8D.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Artefatto Maledetto": {
        "nome": "Artefatto Maledetto",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Reliquia",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Artefatto Maledetto",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSOCIABILE A UNA RELIQUIA AL COSTO DI TRE AZIONI. Chi controlla la Reliquia deve spendere 2 Punti Promozione per usarne i poteri.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSOCIABILE A UNA RELIQUIA AL COSTO DI TRE AZIONI. Chi controlla la Reliquia deve spendere 2 Punti Promozione per usarne i poteri.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Assicurazione Sulla Vita": {
        "nome": "Assicurazione Sulla Vita",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Quando Ucciso",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Assicurazione Sulla Vita",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "GIOCABILE SUBITO DOPO CHE UN TUO DOOMTROOPER VIENE UCCISO. Guadagni i Punti V modificati del guerriero (al momento della morte) in Punti Destino.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SUBITO DOPO CHE UN TUO DOOMTROOPER VIENE UCCISO. Guadagni i Punti V modificati del guerriero (al momento della morte) in Punti Destino.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Barcollare": {
        "nome": "Barcollare",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Quando Ferito",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Barcollare",
                "tipo_effetto": "Modificatore",
                "valore": -4,
                "statistica_target": "combattimento e sparare",
                "descrizione_effetto": "ASSEGNABILE A UN GUERRIERO SUBITO DOPO CHE E' STATO COLPITO, ANCHE SE LA FERITA LO UCCIDE. Il guerriero non viene ferito. Rimettilo nelle condizioni che precedevano il combattimento. Subisce invece un -4 in C, S e A finché questa carta è in gioco.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GUERRIERO SUBITO DOPO CHE E' STATO COLPITO, ANCHE SE LA FERITA LO UCCIDE. Il guerriero non viene ferito. Rimettilo nelle condizioni che precedevano il combattimento. Subisce invece un -4 in C, S e A finché questa carta è in gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Barriera Difensiva": {
        "nome": "Barriera Difensiva",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Fortificazione",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Barriera Difensiva",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "PUOI ASSOCIARE QUESTA CARTA A UNA CARTA FORTIFICAZIONE AL COSTO DI UN'AZIONE. La Fortificazione non può venire scartata o distrutta se prima non viene scartata o distrutta la Barriera Difensiva. Una Fortificazione può avere una sola Barriera Difensiva per volta.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "PUOI ASSOCIARE QUESTA CARTA A UNA CARTA FORTIFICAZIONE AL COSTO DI UN'AZIONE. La Fortificazione non può venire scartata o distrutta se prima non viene scartata o distrutta la Barriera Difensiva. Una Fortificazione può avere una sola Barriera Difensiva per volta.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Bluff": {
        "nome": "Bluff",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Bluff",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SUBITO DOPO CHE UN SEGRETO E' STATO RIVELATO. Le carte Speciali tenute segrete non hanno effetto sul gioco e vengono scartate insieme alla carta SEGRETO.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SUBITO DOPO CHE UN SEGRETO E' STATO RIVELATO. Le carte Speciali tenute segrete non hanno effetto sul gioco e vengono scartate insieme alla carta SEGRETO.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Colpo Grosso": {
        "nome": "Colpo Grosso",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore Avversario",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Colpo Grosso",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "GIOCABILE AL COSTO DI DUE AZIONI, SU UN GIOCATORE CHE HA IN GIOCO LA BANCA DEL CARDINALE. Una volta giocata, rimuovi la carta dal gioco. Le tue spie riescono a rubare tutti i Punti D del giocatore scelto e li danno a te.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI DUE AZIONI, SU UN GIOCATORE CHE HA IN GIOCO LA BANCA DEL CARDINALE. Una volta giocata, rimuovi la carta dal gioco. Le tue spie riescono a rubare tutti i Punti D del giocatore scelto e li danno a te.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Corruzione": {
        "nome": "Corruzione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Avversario",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Corruzione",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE DURANTE IL COMBATTIMENTO SU UN GUERRIERO IN COMBATTIMENTO. Paga due volte il valore V del guerriero in Punti V. Da questo momento il guerriero lavora per te. Controlli il guerriero fino alla fine del combattimento. Se il guerriero guadagna dei Punti durante questo combattimento, sono tuoi.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO SU UN GUERRIERO IN COMBATTIMENTO. Paga due volte il valore V del guerriero in Punti V. Da questo momento il guerriero lavora per te. Controlli il guerriero fino alla fine del combattimento. Se il guerriero guadagna dei Punti durante questo combattimento, sono tuoi.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Cosa Abbiamo Qui?": {
        "nome": "Cosa Abbiamo Qui?",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "Dopo Uccisione",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Cosa Abbiamo Qui?",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SUBITO DOPO UN COMBATTIMENTO NEL QUALE IL TUO GUERRIERO NE UCCIDE UN ALTRO. Puoi prendere una carta Reliquia dal guerriero ucciso e assegnarla subito a un guerriero che faccia legalmente parte della tua Squadra o Schieramento (anche se il tuo guerriero ha un'icona di Legame opposta).",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SUBITO DOPO UN COMBATTIMENTO NEL QUALE IL TUO GUERRIERO NE UCCIDE UN ALTRO. Puoi prendere una carta Reliquia dal guerriero ucciso e assegnarla subito a un guerriero che faccia legalmente parte della tua Squadra o Schieramento (anche se il tuo guerriero ha un'icona di Legame opposta).",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Deja Vu": {
        "nome": "Deja Vu",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Deja Vu",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI TRE AZIONI. Una volta utilizzata elimina questa carta dal gioco. Puoi scambiare il tuo mazzo di carte da Pescare con quello delle carte Scartate. In questo momento gli altri giocatori possono pagare 25D per scambiare anch'essi i loro mazzi. Ciascun mazzo scambiato deve essere mescolato.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI TRE AZIONI. Una volta utilizzata elimina questa carta dal gioco. Puoi scambiare il tuo mazzo di carte da Pescare con quello delle carte Scartate. In questo momento gli altri giocatori possono pagare 25D per scambiare anch'essi i loro mazzi. Ciascun mazzo scambiato deve essere mescolato.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Eliminato!": {
        "nome": "Eliminato!",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore Avversario",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Eliminato!",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO, POI ELIMINA LA CARTA DAL GIOCO. Puoi guardare nel mazzo di carte Scartate di un avversario e rimuovere due carte dal gioco.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO, POI ELIMINA LA CARTA DAL GIOCO. Puoi guardare nel mazzo di carte Scartate di un avversario e rimuovere due carte dal gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Essere O Non Essere": {
        "nome": "Essere O Non Essere",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Essere O Non Essere",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "combattimento e sparare",
                "descrizione_effetto": "GIOCABILE DURANTE UN COMBATTIMENTO SU UN GUERRIERO IN COMBATTIMENTO. Il guerriero guadagna un +4 in C e S, oppure perde un -4 in C e S, a tua scelta. Rimuovi questa carta dal gioco dopo averla usata.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO SU UN GUERRIERO IN COMBATTIMENTO. Il guerriero guadagna un +4 in C e S, oppure perde un -4 in C e S, a tua scelta. Rimuovi questa carta dal gioco dopo averla usata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Etichette Scambiate": {
        "nome": "Etichette Scambiate",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Etichette Scambiate",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SUBITO DOPO CHE UN GUERRIERO FERITO E' STATO CURATO. Il guerriero viene ucciso invece che curato. Guadagni metà dei Punti arrotondati per difetto.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SUBITO DOPO CHE UN GUERRIERO FERITO E' STATO CURATO. Il guerriero viene ucciso invece che curato. Guadagni metà dei Punti arrotondati per difetto.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Fuga Precipitosa": {
        "nome": "Fuga Precipitosa",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Fuga Precipitosa",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE DURANTE IL COMBATTIMENTO SU UN GUERRIERO CHE STA COMBATTENDO. Il guerriero ritorna in mano al suo possessore, insieme con tutto l'Equipaggiamento e le carte Speciali assegnategli. Le carte degli altri giocatori che erano state giocate sul guerriero vengono scartate. Elimina questa carta dal gioco.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL COMBATTIMENTO SU UN GUERRIERO CHE STA COMBATTENDO. Il guerriero ritorna in mano al suo possessore, insieme con tutto l'Equipaggiamento e le carte Speciali assegnategli. Le carte degli altri giocatori che erano state giocate sul guerriero vengono scartate. Elimina questa carta dal gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Fuoco!": {
        "nome": "Fuoco!",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Fuoco!",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GUERRIERO AL COSTO DI DUE AZIONI. Il guerriero può Attaccare anche se è in Copertura, ma solo Sparando.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GUERRIERO AL COSTO DI DUE AZIONI. Il guerriero può Attaccare anche se è in Copertura, ma solo Sparando.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Fuoco Di Sbarramento": {
        "nome": "Fuoco Di Sbarramento",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Fine Turno",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Fuoco Di Sbarramento",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SU UNA SQUADRA O SCHIERAMENTO IN OGNI MOMENTO AL COSTO DI UN'AZIONE. Tutti i guerrieri della Squadra o Schieramento che non sono al Coperto, devono subito andare al Coperto o vengono feriti (anche se il guerriero può solo venire \"automaticamente ucciso\"). I guerrieri che non possono mai andare al Coperto non subiscono gli effetti di questa carta.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UNA SQUADRA O SCHIERAMENTO IN OGNI MOMENTO AL COSTO DI UN'AZIONE. Tutti i guerrieri della Squadra o Schieramento che non sono al Coperto, devono subito andare al Coperto o vengono feriti (anche se il guerriero può solo venire \"automaticamente ucciso\"). I guerrieri che non possono mai andare al Coperto non subiscono gli effetti di questa carta.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Furto": {
        "nome": "Furto",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Reliquia",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Furto",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI TRE AZIONI SU UN QUALSIASI GIOCATORE. Tutte le Reliquie del giocatore vengono scartate.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI TRE AZIONI SU UN QUALSIASI GIOCATORE. Tutte le Reliquie del giocatore vengono scartate.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Giochiamo?": {
        "nome": "Giochiamo?",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Giochiamo?",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GIOCATORE AL COSTO DI UN'AZIONE. Il giocatore deve pagare 1D per ogni carta che pesca dal suo mazzo di carte da Pescare. Scartate questa carta se il giocatore ha 0D all'inizio del suo Turno. Questa carta fa scartare le carte MERCATO IN RIBASSO.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GIOCATORE AL COSTO DI UN'AZIONE. Il giocatore deve pagare 1D per ogni carta che pesca dal suo mazzo di carte da Pescare. Scartate questa carta se il giocatore ha 0D all'inizio del suo Turno. Questa carta fa scartare le carte MERCATO IN RIBASSO.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Grido Di Battaglia": {
        "nome": "Grido Di Battaglia",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri Propri",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Grido Di Battaglia",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "PUOI GIOCARE QUESTA CARTA DURANTE IL TUO TURNO AL COSTO DI TRE AZIONI. Ogni guerriero nella tua Squadra deve Attaccare (se può) un diverso guerriero dell'Oscura Simmetria in gioco. Scegli Attaccanti e Difensori (solo un Attaccante per un Difensore). I membri della tua Squadra in eccedenza non fanno nulla. Effettua ogni combattimento separatamente, nell'ordine che preferisci.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "PUOI GIOCARE QUESTA CARTA DURANTE IL TUO TURNO AL COSTO DI TRE AZIONI. Ogni guerriero nella tua Squadra deve Attaccare (se può) un diverso guerriero dell'Oscura Simmetria in gioco. Scegli Attaccanti e Difensori (solo un Attaccante per un Difensore). I membri della tua Squadra in eccedenza non fanno nulla. Effettua ogni combattimento separatamente, nell'ordine che preferisci.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Il Labirinto Della Morte": {
        "nome": "Il Labirinto Della Morte",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "Dopo Uccisione",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Il Labirinto Della Morte",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "VELENO. ASSEGNABILE A UN MORTIFICATOR. Se il Mortificator sopravvive a un combattimento Corpo a Corpo, subito dopo il combattimento puoi rimuovere questa carta dal gioco per uccidere automaticamente il suo avversario (anche se non era ferito). Guadagni i Punti normalmente.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "VELENO. ASSEGNABILE A UN MORTIFICATOR. Se il Mortificator sopravvive a un combattimento Corpo a Corpo, subito dopo il combattimento puoi rimuovere questa carta dal gioco per uccidere automaticamente il suo avversario (anche se non era ferito). Guadagni i Punti normalmente.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Informatori": {
        "nome": "Informatori",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Continua",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Informatori",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE DURANTE IL TUO TURNO. Tu puoi guardare segretamente le carte nascoste sotto tutte le carte SEGRETO in gioco.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE IL TUO TURNO. Tu puoi guardare segretamente le carte nascoste sotto tutte le carte SEGRETO in gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Inseguimento": {
        "nome": "Inseguimento",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Avversario",
        "durata": "Istantanea",
        "timing": "Dopo il Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Inseguimento",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SUBITO DOPO UN COMBATTIMENTO. L'Attaccante del precedente combattimento deve subito Attaccare di nuovo lo stesso Difensore. Questo non costa Azioni né Punti.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SUBITO DOPO UN COMBATTIMENTO. L'Attaccante del precedente combattimento deve subito Attaccare di nuovo lo stesso Difensore. Questo non costa Azioni né Punti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Intralcio": {
        "nome": "Intralcio",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Intralcio",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GIOCATORE IN OGNI MOMENTO. Mentre questa carta è in gioco, il giocatore non può assegnare carte Equipaggiamento Generiche a una Squadra o Schieramento (quelle che non vengono assegnate direttamente ai guerrieri). Scarta l'Equipaggiamento di questo genere nella Squadra o Schieramento del giocatore.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GIOCATORE IN OGNI MOMENTO. Mentre questa carta è in gioco, il giocatore non può assegnare carte Equipaggiamento Generiche a una Squadra o Schieramento (quelle che non vengono assegnate direttamente ai guerrieri). Scarta l'Equipaggiamento di questo genere nella Squadra o Schieramento del giocatore.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ira": {
        "nome": "Ira",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Ira",
                "tipo_effetto": "Modificatore",
                "valore": 8,
                "statistica_target": "combattimento e sparare",
                "descrizione_effetto": "ASSEGNABILE A UN TUO GUERRIERO AL COSTO DI UN'AZIONE. Scegli un altro guerriero in gioco. Il tuo guerriero guadagna un +8 in C e S quando si scontra con il guerriero da te scelto. Scarta questa carta se il guerriero che avevi scelto viene scartato.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN TUO GUERRIERO AL COSTO DI UN'AZIONE. Scegli un altro guerriero in gioco. Il tuo guerriero guadagna un +8 in C e S quando si scontra con il guerriero da te scelto. Scarta questa carta se il guerriero che avevi scelto viene scartato.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Joker!": {
        "nome": "Joker!",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Carta in gioco",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Joker!",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Questa carta è la copia esatta di una carta attualmente in gioco. Non può rappresentare una Personalità né una Reliquia. Quando giochi questa carta, segui tutte le regole dell'originale.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "Questa carta è la copia esatta di una carta attualmente in gioco. Non può rappresentare una Personalità né una Reliquia. Quando giochi questa carta, segui tutte le regole dell'originale.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "La Regola Del Quattro": {
        "nome": "La Regola Del Quattro",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "La Regola Del Quattro",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GIOCATORE AL COSTO DI TRE AZIONI. Mentre questa carta è in gioco, il giocatore non può mai avere più di quattro carte in mano (deve scartare quelle in eccesso). Ogni volta che gioca una carta ne pesca subito un'altra. Il giocatore non può mai scartare una carta durante la fase Scartare.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GIOCATORE AL COSTO DI TRE AZIONI. Mentre questa carta è in gioco, il giocatore non può mai avere più di quattro carte in mano (deve scartare quelle in eccesso). Ogni volta che gioca una carta ne pesca subito un'altra. Il giocatore non può mai scartare una carta durante la fase Scartare.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "La Zona Morta": {
        "nome": "La Zona Morta",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Warzone",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "La Zona Morta",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSOCIABILE A UNA WARZONE AL COSTO DI DUE AZIONI. Mentre questa carta è in gioco, i guerrieri non possono lanciare incantesimi dell'Arte né usare abilità dell'Oscura Simmetria se combattono in questa Warzone.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSOCIABILE A UNA WARZONE AL COSTO DI DUE AZIONI. Mentre questa carta è in gioco, i guerrieri non possono lanciare incantesimi dell'Arte né usare abilità dell'Oscura Simmetria se combattono in questa Warzone.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Licenza Premio": {
        "nome": "Licenza Premio",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Licenza Premio",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "combattimento e sparare",
                "descrizione_effetto": "GIOCABILE SU UN TUO DOOMTROOPER IN OGNI MOMENTO. Metti da parte questo guerriero; non può fare niente né venire Attaccato. Per ogni Turno intero che rimane in Licenza, guadagna permanentemente un +1 in C, S e A. Puoi rimetterlo in gioco in ogni momento. Se il guerriero era ferito, è guarito.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN TUO DOOMTROOPER IN OGNI MOMENTO. Metti da parte questo guerriero; non può fare niente né venire Attaccato. Per ogni Turno intero che rimane in Licenza, guadagna permanentemente un +1 in C, S e A. Puoi rimetterlo in gioco in ogni momento. Se il guerriero era ferito, è guarito.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtrooper"],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Mercato In Rialzo": {
        "nome": "Mercato In Rialzo",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Mercato In Rialzo",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Questa carta rimane in gioco. Mentre questa carta è in gioco, tutte le Azioni Meditare fruttano 2D. Ci può essere un solo MERCATO IN RIALZO in gioco. Questa carta fa scartare le carte MERCATO IN RIBASSO.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Questa carta rimane in gioco. Mentre questa carta è in gioco, tutte le Azioni Meditare fruttano 2D. Ci può essere un solo MERCATO IN RIALZO in gioco. Questa carta fa scartare le carte MERCATO IN RIBASSO.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Mercato In Ribasso": {
        "nome": "Mercato In Ribasso",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Mercato In Ribasso",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Questa carta rimane in gioco. Mentre questa carta è in gioco, le Azioni Meditare di tutti i giocatori non producono alcun D. Questa carta fa scartare le carte MERCATO IN RIALZO.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Questa carta rimane in gioco. Mentre questa carta è in gioco, le Azioni Meditare di tutti i giocatori non producono alcun D. Questa carta fa scartare le carte MERCATO IN RIALZO.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Missile Anticarro": {
        "nome": "Missile Anticarro",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Veicolo",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Missile Anticarro",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Un CARRO ARMATO in gioco viene scartato. Non guadagni Punti se il CARRO ARMATO è anche un guerriero.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Un CARRO ARMATO in gioco viene scartato. Non guadagni Punti se il CARRO ARMATO è anche un guerriero.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Mordi La Polvere": {
        "nome": "Mordi La Polvere",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Avversario",
        "durata": "Istantanea",
        "timing": "Dopo il Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Mordi La Polvere",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SUBITO DOPO UN COMBATTIMENTO NEL QUALE UN TUO GUERRIERO HA FERITO UN AVVERSARIO. Il tuo guerriero può subito Attaccare il guerriero ferito. Questo non ti costa nessun'Azione.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SUBITO DOPO UN COMBATTIMENTO NEL QUALE UN TUO GUERRIERO HA FERITO UN AVVERSARIO. Il tuo guerriero può subito Attaccare il guerriero ferito. Questo non ti costa nessun'Azione.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Non Chiamatemi!": {
        "nome": "Non Chiamatemi!",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Non Chiamatemi!",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GIOCATORE IN OGNI MOMENTO. Mentre questa carta è in gioco, il guerriero non può compiere Azioni. Chi controlla il guerriero può scartare questa carta spendendo QUATTRO Azioni (le carte che danno \"Azioni di Attacco\" possono essere usate per arrivare a quattro).",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GIOCATORE IN OGNI MOMENTO. Mentre questa carta è in gioco, il guerriero non può compiere Azioni. Chi controlla il guerriero può scartare questa carta spendendo QUATTRO Azioni (le carte che danno \"Azioni di Attacco\" possono essere usate per arrivare a quattro).",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Occasioni Perdute": {
        "nome": "Occasioni Perdute",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Occasioni Perdute",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI UN'AZIONE. Questa carta rimane in gioco. Mentre questa carta è in gioco, nessun giocatore può pescare più di una carta durante la sua fase Pescare.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Questa carta rimane in gioco. Mentre questa carta è in gioco, nessun giocatore può pescare più di una carta durante la sua fase Pescare.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Occhio Vigile": {
        "nome": "Occhio Vigile",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Occhio Vigile",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GIOCATORE AL COSTO DI TRE AZIONI. Mentre questa carta è in gioco, il giocatore deve pagare 1D ogni volta che vuole giocare una carta Speciale. Puoi cumulare gli effetti di più Occhi Vigili.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GIOCATORE AL COSTO DI TRE AZIONI. Mentre questa carta è in gioco, il giocatore deve pagare 1D ogni volta che vuole giocare una carta Speciale. Puoi cumulare gli effetti di più Occhi Vigili.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Operatore Qualificato": {
        "nome": "Operatore Qualificato",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Operatore Qualificato",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSOCIABILE A UN DOOMTROOPER AL COSTO DI DUE AZIONI. Il Doomtrooper può essere equipaggiato con un VEICOLO qualsiasi, eccetto quelli dell'Oscura Simmetria.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSOCIABILE A UN DOOMTROOPER AL COSTO DI DUE AZIONI. Il Doomtrooper può essere equipaggiato con un VEICOLO qualsiasi, eccetto quelli dell'Oscura Simmetria.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtrooper"],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Pensaci Bene": {
        "nome": "Pensaci Bene",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Avversario",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Pensaci Bene",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE DURANTE UN COMBATTIMENTO SUBITO DOPO CHE SONO STATI ANNUNCIATI L'ATTACCANTE E IL DIFENSORE. Nessun giocatore ECCETTO TE può giocare carte Speciali durante questo combattimento.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO SUBITO DOPO CHE SONO STATI ANNUNCIATI L'ATTACCANTE E IL DIFENSORE. Nessun giocatore ECCETTO TE può giocare carte Speciali durante questo combattimento.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Prendi Questo!": {
        "nome": "Prendi Questo!",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Prendi Questo!",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Tutti i guerrieri in gioco vengono immediatamente feriti, anche quelli che possono solo venire \"automaticamente uccisi\" o che vengono \"uccisi se vengono feriti\". I guerrieri già feriti non subiscono gli effetti di questa carta.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutti i guerrieri in gioco vengono immediatamente feriti, anche quelli che possono solo venire \"automaticamente uccisi\" o che vengono \"uccisi se vengono feriti\". I guerrieri già feriti non subiscono gli effetti di questa carta.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Provate A Fermarmi!": {
        "nome": "Provate A Fermarmi!",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Provate A Fermarmi!",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GUERRIERO AL COSTO DI UN'AZIONE. Il guerriero non può venire \"automaticamente ucciso\". Se il guerriero subisce una ferita che \"uccide automaticamente\", viene solamente ferito. Questa carta non impedisce che il guerriero sia ucciso, se viene ferito successivamente.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GUERRIERO AL COSTO DI UN'AZIONE. Il guerriero non può venire \"automaticamente ucciso\". Se il guerriero subisce una ferita che \"uccide automaticamente\", viene solamente ferito. Questa carta non impedisce che il guerriero sia ucciso, se viene ferito successivamente.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Riprovaci": {
        "nome": "Riprovaci",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Riprovaci",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI UN'AZIONE SPENDENDO 10D, POI ELIMINA LA CARTA DAL GIOCO. Puoi subito mescolare il tuo mazzo di carte Scartate con il tuo mazzo di carte da Pescare, per formare un nuovo mazzo di carte da Pescare.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE SPENDENDO 10D, POI ELIMINA LA CARTA DAL GIOCO. Puoi subito mescolare il tuo mazzo di carte Scartate con il tuo mazzo di carte da Pescare, per formare un nuovo mazzo di carte da Pescare.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Roulette Russa": {
        "nome": "Roulette Russa",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Roulette Russa",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Scegli due guerrieri in gioco con lo stesso valore V non modificato. Assegna loro testa e croce e lancia una moneta. Il guerriero che perde (il suo lato della moneta è a faccia in giù) viene scartato con Tutti gli oggetti in suo possesso. Non guadagni Punti.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Scegli due guerrieri in gioco con lo stesso valore V non modificato. Assegna loro testa e croce e lancia una moneta. Il guerriero che perde (il suo lato della moneta è a faccia in giù) viene scartato con Tutti gli oggetti in suo possesso. Non guadagni Punti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Sangue Benedetto": {
        "nome": "Sangue Benedetto",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Sangue Benedetto",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GUERRIERO AL COSTO DI UN'AZIONE. Il guerriero è immune al VELENO. Non si possono giocare carte VELENO contro il guerriero, ma lui può usare i suoi Veleni (se gli è permesso).",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GUERRIERO AL COSTO DI UN'AZIONE. Il guerriero è immune al VELENO. Non si possono giocare carte VELENO contro il guerriero, ma lui può usare i suoi Veleni (se gli è permesso).",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Segreto": {
        "nome": "Segreto",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Segreto",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI UN'AZIONE. Questa carta non può mai venire scartata. Puoi giocare carte Speciali e nasconderle sotto questa carta al costo di un'Azione per ogni carta. Rimuovi questa carta dal gioco in ogni momento per giocare TUTTE le carte che nascondeva. Devi cercare di utilizzare tutte le carte. Se non ci riesci, le carte non giocate vengono eliminate dal gioco.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Questa carta non può mai venire scartata. Puoi giocare carte Speciali e nasconderle sotto questa carta al costo di un'Azione per ogni carta. Rimuovi questa carta dal gioco in ogni momento per giocare TUTTE le carte che nascondeva. Devi cercare di utilizzare tutte le carte. Se non ci riesci, le carte non giocate vengono eliminate dal gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Signore Dei Travestimenti": {
        "nome": "Signore Dei Travestimenti",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Signore Dei Travestimenti",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SU UN GUERRIERO NELLA TUA SQUADRA AL COSTO DI DUE AZIONI. Puoi sostituire il guerriero con un qualsiasi Doomtrooper non-Personalità che hai in mano. Tutte le carte aggregate al guerriero originale restano al nuovo guerriero (se gli sono concesse). Scarta il guerriero originale.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO NELLA TUA SQUADRA AL COSTO DI DUE AZIONI. Puoi sostituire il guerriero con un qualsiasi Doomtrooper non-Personalità che hai in mano. Tutte le carte aggregate al guerriero originale restano al nuovo guerriero (se gli sono concesse). Scarta il guerriero originale.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Singolar Tenzone": {
        "nome": "Singolar Tenzone",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Entrambi i Combattenti",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Singolar Tenzone",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE DURANTE UN COMBATTIMENTO SUBITO DOPO CHE SIANO STATI DICHIARATI L'ATTACCANTE E IL DIFENSORE. Nessun altro giocatore eccetto i due coinvolti in questo combattimento può influenzarlo.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO SUBITO DOPO CHE SIANO STATI DICHIARATI L'ATTACCANTE E IL DIFENSORE. Nessun altro giocatore eccetto i due coinvolti in questo combattimento può influenzarlo.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Sorpresa...": {
        "nome": "Sorpresa...",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Sorpresa...",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SUBITO DOPO CHE UN GIOCATORE HA CERCATO UNA CARTA SPECIALE NEL SUO MAZZO DI CARTE SCARTATE O DA PESCARE. Sostituisci la carta pescata con una carta presa a caso dallo stesso mazzo. Metti la carta che era stata scelta in fondo al mazzo.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SUBITO DOPO CHE UN GIOCATORE HA CERCATO UNA CARTA SPECIALE NEL SUO MAZZO DI CARTE SCARTATE O DA PESCARE. Sostituisci la carta pescata con una carta presa a caso dallo stesso mazzo. Metti la carta che era stata scelta in fondo al mazzo.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Spalle Al Muro": {
        "nome": "Spalle Al Muro",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Entrambi i Combattenti",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Spalle Al Muro",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE DURANTE UN COMBATTIMENTO. Nessun giocatore può giocare carte Speciali per modificare questo combattimento (neppure tu), eccetto quelle che influenzano questa carta.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO. Nessun giocatore può giocare carte Speciali per modificare questo combattimento (neppure tu), eccetto quelle che influenzano questa carta.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Sul Filo Del Rasoio": {
        "nome": "Sul Filo Del Rasoio",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Sul Filo Del Rasoio",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI TRE AZIONI. Tutti i giocatori devono eliminare dal gioco i loro mazzi di carte Scartate, o pagare 20D.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI TRE AZIONI. Tutti i giocatori devono eliminare dal gioco i loro mazzi di carte Scartate, o pagare 20D.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Trappola Esplosiva": {
        "nome": "Trappola Esplosiva",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Avversario",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Trappola Esplosiva",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE SUBITO DOPO CHE UN GUERRIERO E' STATO AGGIUNTO IN GIOCO. Il guerriero fa scattare una trappola e viene subito ferito, anche se potrebbe solo essere \"automaticamente ucciso\".",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SUBITO DOPO CHE UN GUERRIERO E' STATO AGGIUNTO IN GIOCO. Il guerriero fa scattare una trappola e viene subito ferito, anche se potrebbe solo essere \"automaticamente ucciso\".",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Trasmissione Disturbata": {
        "nome": "Trasmissione Disturbata",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Trasmissione Disturbata",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "AL COSTO DI DUE AZIONI, ASSEGNA QUESTA CARTA A UN GUERRIERO CHE FORNISCE MODIFICHE ALLE CARATTERISTICHE O ABILITÀ SPECIALI DI ALTRI GUERRIERI. Questa carta rimane in gioco. Mentre questa carta è in gioco, il guerriero non può più fornire le modifiche o le abilità.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "AL COSTO DI DUE AZIONI, ASSEGNA QUESTA CARTA A UN GUERRIERO CHE FORNISCE MODIFICHE ALLE CARATTERISTICHE O ABILITÀ SPECIALI DI ALTRI GUERRIERI. Questa carta rimane in gioco. Mentre questa carta è in gioco, il guerriero non può più fornire le modifiche o le abilità.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Uscita Secondaria": {
        "nome": "Uscita Secondaria",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Attaccante",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Uscita Secondaria",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE DURANTE UN COMBATTIMENTO NEL QUALE UN CONTENDENTE SI STIA DIFENDENDO IN UNA WARZONE. L'Attaccante guadagna le modifiche (positive e negative) C, S, A e V che la Warzone offre.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO NEL QUALE UN CONTENDENTE SI STIA DIFENDENDO IN UNA WARZONE. L'Attaccante guadagna le modifiche (positive e negative) C, S, A e V che la Warzone offre.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Verso L'Ignoto": {
        "nome": "Verso L'Ignoto",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Difensore",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Verso L'Ignoto",
                "tipo_effetto": "Modificatore",
                "valore": -5,
                "statistica_target": "combattimento e sparare",
                "descrizione_effetto": "GIOCABILE DURANTE UN COMBATTIMENTO DURANTE IL QUALE UN GUERRIERO SI DIFENDE IN UNA WARZONE. Il Difensore è messo in difficoltà dal terreno sconosciuto e subisce un ulteriore -5 in C, S e A.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE DURANTE UN COMBATTIMENTO DURANTE IL QUALE UN GUERRIERO SI DIFENDE IN UNA WARZONE. Il Difensore è messo in difficoltà dal terreno sconosciuto e subisce un ulteriore -5 in C, S e A.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Gung Ho": {
        "nome": "Gung Ho",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Mishima"
        ],
        "bersaglio": "Guerriero Proprio",
        "durata": "Durante questo Combattimento",
        "timing": "In Combattimento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Gung Ho",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI UN'AZIONE. Mentre questa carta è in gioco, tutti i tuoi guerrieri Mishima colpiscono per primi in ogni combattimento. Se l'avversario sopravvive, può rispondere.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Mentre questa carta è in gioco, tutti i tuoi guerrieri Mishima colpiscono per primi in ogni combattimento. Se l'avversario sopravvive, può rispondere.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Attacco Terroristico": {
        "nome": "Attacco Terroristico",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Fortificazione",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Attacco Terroristico",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO. Puoi subito rimuovere dal gioco una qualsiasi Fortificazione che abbia l'icona di Legame della FRATELLANZA.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Puoi subito rimuovere dal gioco una qualsiasi Fortificazione che abbia l'icona di Legame della FRATELLANZA.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Benedetto Dall'Apostolo": {
        "nome": "Benedetto Dall'Apostolo",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero dell'Oscura Simmetria",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Benedetto Dall'Apostolo",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GUERRIERO DELL'OSCURA SIMMETRIA AL COSTO DI UN'AZIONE. Il guerriero viene da ora considerato un SEGUACE di un Apostolo (scegli tu quale) oltre al suo Legame normale. Può ricevere i DONI di quell'Apostolo, ammesso che gli sia concesso usare le carte dell'Oscura simmetria.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GUERRIERO DELL'OSCURA SIMMETRIA AL COSTO DI UN'AZIONE. Il guerriero viene da ora considerato un SEGUACE di un Apostolo (scegli tu quale) oltre al suo Legame normale. Può ricevere i DONI di quell'Apostolo, ammesso che gli sia concesso usare le carte dell'Oscura simmetria.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Solo Oscura Legione"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Comando Imperioso": {
        "nome": "Comando Imperioso",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri Avversari",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Comando Imperioso",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "PUOI GIOCARE QUESTA CARTA DURANTE IL TUO TURNO AL COSTO DI TRE AZIONI. Ogni guerriero nel tuo Schieramento deve Attaccare un guerriero Doomtrooper diverso in gioco (se può). Scegli Attaccanti e Difensori (un solo attaccante per un Difensore). I tuoi guerrieri dello Schieramento in eccedenza non fanno nulla. Effettua ogni combattimento separatamente, nell'ordine che preferisci.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "PUOI GIOCARE QUESTA CARTA DURANTE IL TUO TURNO AL COSTO DI TRE AZIONI. Ogni guerriero nel tuo Schieramento deve Attaccare un guerriero Doomtrooper diverso in gioco (se può). Scegli Attaccanti e Difensori (un solo attaccante per un Difensore). I tuoi guerrieri dello Schieramento in eccedenza non fanno nulla. Effettua ogni combattimento separatamente, nell'ordine che preferisci.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Fiducia Nelle Armi": {
        "nome": "Fiducia Nelle Armi",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Fino Prossimo Turno",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Fiducia Nelle Armi",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI UN'AZIONE. Tutti i guerrieri in gioco perdono l'abilità di lanciare incantesimi dell'Arte fino alla fine del tuo prossimo Turno. Questo vale anche per i guerrieri aggiunti dopo che la carta è stata giocata.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Tutti i guerrieri in gioco perdono l'abilità di lanciare incantesimi dell'Arte fino alla fine del tuo prossimo Turno. Questo vale anche per i guerrieri aggiunti dopo che la carta è stata giocata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Il Dono Del Curatore": {
        "nome": "Il Dono Del Curatore",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero dell'Oscura Legione",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Il Dono Del Curatore",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN SEGUACE DI DEMNOGONIS AL COSTO DI UN'AZIONE. Il guerriero può usare i VELENI come se fosse un MORTIFICATOR.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN SEGUACE DI DEMNOGONIS AL COSTO DI UN'AZIONE. Il guerriero può usare i VELENI come se fosse un MORTIFICATOR.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Solo Seguaci di Demnogonis"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Illuminazione": {
        "nome": "Illuminazione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Illuminazione",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSEGNABILE A UN GUERRIERO IMMUNE ALL'OSCURA SIMMETRIA, AL COSTO DI UN'AZIONE. Il guerriero non è più immune alle carte dell'Oscura Simmetria.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A UN GUERRIERO IMMUNE ALL'OSCURA SIMMETRIA, AL COSTO DI UN'AZIONE. Il guerriero non è più immune alle carte dell'Oscura Simmetria.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Libero Scambio": {
        "nome": "Libero Scambio",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Giocatori",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Libero Scambio",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO DURANTE UNA PARTITA A SQUADRE. Una volta giocata questa carta tu e i tuoi compagni potete scambiarvi liberamente i Punti D.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO DURANTE UNA PARTITA A SQUADRE. Una volta giocata questa carta tu e i tuoi compagni potete scambiarvi liberamente i Punti D.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ordine Di Resistere": {
        "nome": "Ordine Di Resistere",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero dell'Oscura Simmetria",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Ordine Di Resistere",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI TRE AZIONI. Questa carta rimane in gioco. Mentre questa carta è in gioco, tutti i guerrieri dell'Oscura Simmetria possono Attaccare solo guerrieri della Fratellanza, se ce ne sono, in gioco. Un giocatore non è costretto ad Attaccare i suoi stessi guerrieri.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI TRE AZIONI. Questa carta rimane in gioco. Mentre questa carta è in gioco, tutti i guerrieri dell'Oscura Simmetria possono Attaccare solo guerrieri della Fratellanza, se ce ne sono, in gioco. Un giocatore non è costretto ad Attaccare i suoi stessi guerrieri.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Solo Oscura Legione"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Pazzia Temporanea": {
        "nome": "Pazzia Temporanea",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero dell'Oscura Legione",
        "durata": "Istantanea",
        "timing": "In Risposta",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Pazzia Temporanea",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE, SPENDENDO 10D, QUANDO IL TUO GUERRIERO DELL'OSCURA LEGIONE VIENE ATTACCATO DA UN DOOMTROOPER. Il Doomtrooper diventa pazzo! Scegli un altro guerriero in gioco, il Doomtrooper Attacca questo guerriero. Se uno dei due rimane ucciso, tu guadagni i Punti.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE, SPENDENDO 10D, QUANDO IL TUO GUERRIERO DELL'OSCURA LEGIONE VIENE ATTACCATO DA UN DOOMTROOPER. Il Doomtrooper diventa pazzo! Scegli un altro guerriero in gioco, il Doomtrooper Attacca questo guerriero. Se uno dei due rimane ucciso, tu guadagni i Punti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Solo Oscura Legione"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "A Piene Mani!": {
        "nome": "A Piene Mani!",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Giocatori",
        "durata": "Istantanea",
        "timing": "Turno Avversario",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "A Piene Mani!",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE IN OGNI MOMENTO ECCETTO CHE DURANTE IL TUO TURNO. Tutti i giocatori possono subito pescare fino ad avere sette carte in mano.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO ECCETTO CHE DURANTE IL TUO TURNO. Tutti i giocatori possono subito pescare fino ad avere sette carte in mano.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Carneficina": {
        "nome": "Carneficina",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Giocatori",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Carneficina",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "GIOCABILE AL COSTO DI TRE AZIONI. DEVI AVERE ALMENO UN GUERRIERO IN GIOCO. Tutti i giocatori devono scartare i loro guerrieri in gioco fino ad avere tutti lo stesso numero di guerrieri che ha chi ne ha di meno. Ogni giocatore sceglie quali guerrieri scartare.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI TRE AZIONI. DEVI AVERE ALMENO UN GUERRIERO IN GIOCO. Tutti i giocatori devono scartare i loro guerrieri in gioco fino ad avere tutti lo stesso numero di guerrieri che ha chi ne ha di meno. Ogni giocatore sceglie quali guerrieri scartare.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Intoccabile": {
        "nome": "Intoccabile",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Intoccabile",
                "tipo_effetto": "Immunita",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "ASSOCIABILE A UN GIOCATORE IN OGNI MOMENTO. Mentre questa carta è in gioco, il GIOCATORE è immune agli effetti dell'Arte e dell'Oscura Simmetria. Le truppe del giocatore non subiscono gli effetti di questa carta.",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSOCIABILE A UN GIOCATORE IN OGNI MOMENTO. Mentre questa carta è in gioco, il GIOCATORE è immune agli effetti dell'Arte e dell'Oscura Simmetria. Le truppe del giocatore non subiscono gli effetti di questa carta.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Tracollo Economico": {
        "nome": "Tracollo Economico",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Giocatori",
        "durata": "Continua",
        "timing": "In Ogni Momento",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Tracollo Economico",
                "tipo_effetto": "Modificatore",
                "valore": 0,
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Nessun giocatore può avere più di 15D; tutti i giocatori devono rimuovere i Punti D in eccesso",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Questa carta rimane in gioco. Mentre questa carta è in gioco, nessun giocatore può avere più di 15D. Tutti i giocatori devono rimuovere i Punti in eccesso. Le carte che impediscono la manipolazione dei Punti D (per esempio la BANCA DEL CARDINALE) non hanno alcun effetto sul Tracollo Economico.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Agente Infiltrato": {
        "nome": "Agente Infiltrato",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Carta in gioco",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Agente Infiltrato",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Per ogni 3D spesi scarta una Missione in gioco",
                "condizioni": [
                    "Costo di un'Azione",
                    "3D per ogni Missione scartata"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Per ogni 3D spesi scarta una Missione in gioco.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Maledetto": {
        "nome": "Maledetto",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Maledetto",
                "tipo_effetto": "Modificatore",
                "valore": "-3",
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Il giocatore perde 3D all'inizio della sua Fase Pescare ogni Turno",
                "condizioni": [],
                "limitazioni": [
                    "Se il giocatore rimane con 0D all'inizio della Fase Pescare, questa carta è scartata"
                ]
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GIOCATORE IN OGNI MOMENTO. Il giocatore perde 3D all'inizio della sua Fase \"PESCARE\" ogni Turno. Se il giocatore rimane con 0D all'inizio della sua Fase \"PESCARE\", questa carta è scartata.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Pentimento": {
        "nome": "Pentimento",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Eretico",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Pentimento",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutti gli Eretici in gioco sono scartati",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutti gli Eretici in gioco sono scartati.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Presagi Di Vittoria": {
        "nome": "Presagi Di Vittoria",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Dopo il Combattimento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Presagi Di Vittoria",
                "tipo_effetto": "Modificatore",
                "valore": "+2",
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Per ogni Punto Promozione appena guadagnato, poni 2D nella Pila Destino",
                "condizioni": [
                    "Giocabile immediatamente dopo che un Tuo guerriero ha guadagnato Punti Promozione"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE DOPO CHE UNO DEI TUOI GUERRIERI HA GUADAGNATO PUNTI PROMOZIONE. L'azione del Tuo guerriero vittorioso ispira il Tuo esercito. Per ogni Punto Promozione appena guadagnato, poni 2D nella Pila Destino.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Raccomandazione": {
        "nome": "Raccomandazione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Capitol"
        ],
        "bersaglio": "Qualsiasi Doomtrooper",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Raccomandazione",
                "tipo_effetto": "Controllo",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero sarà, da adesso in poi, considerato come un membro della Corporazione Capitol, ma rimarrà legato contemporaneamente anche alla Corporazione di partenza",
                "condizioni": [],
                "limitazioni": [
                    "Non applicabile a un Doomtrooper già Capitol"
                ]
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER, NON CAPITOL, IN OGNI MOMENTO. Il guerriero sarà, da adesso in poi, considerato come un membro della Corporazione Capitol, ma rimarrà legato contemporaneamente anche alla Corporazione di partenza.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Raffica Di Vento": {
        "nome": "Raffica Di Vento",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Veicolo",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Raffica Di Vento",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutte le Aeronavi in gioco sono scartate",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutte le Aeronavi in gioco sono scartate.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 4,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Reputazione": {
        "nome": "Reputazione",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Reputazione",
                "tipo_effetto": "Modificatore",
                "valore": "+3",
                "statistica_target": "valore",
                "descrizione_effetto": "Il guerriero guadagna un +3 in V; questa carta rimane con il guerriero",
                "condizioni": [
                    "Costo di tre Azioni"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "ASSEGNABILE A QUALSIASI GUERRIERO AL COSTO DI TRE AZIONI. Il guerriero guadagna un +3 in V. Questa carta rimane con il guerriero.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Scudo Corruttore": {
        "nome": "Scudo Corruttore",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Oscura Legione"
        ],
        "bersaglio": "Guerriero dell'Oscura Legione",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Immune all'Arte",
                "tipo_effetto": "Immunita",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero sarà immune agli effetti dell'Arte; questa carta rimane con il guerriero",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN GUERRIERO DELL'OSCURA LEGIONE IN OGNI MOMENTO. Il guerriero sarà immune agli effetti dell'Arte. Questa carta rimane con il guerriero.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Terremoto": {
        "nome": "Terremoto",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Fortificazione",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Terremoto",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutte le Cittadelle e le Città sono scartate",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutte le Cittadelle e le Città sono scartate.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 9,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Carma Negativo": {
        "nome": "Carma Negativo",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Carma Negativo",
                "tipo_effetto": "Modificatore",
                "valore": "0",
                "statistica_target": "punti_destino",
                "descrizione_effetto": "I Punti Destino del giocatore sono tutti persi",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI GIOCATORE IN OGNI MOMENTO. I Punti Destino del giocatore sono tutti persi.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Cavalierato": {
        "nome": "Cavalierato",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Imperiale"
        ],
        "bersaglio": "Qualsiasi Doomtrooper",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Cavalierato",
                "tipo_effetto": "Controllo",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero sarà, d'ora in poi, considerato un membro della Corporazione Imperiale, ma rimarrà contemporaneamente legato anche alla Corporazione di partenza",
                "condizioni": [],
                "limitazioni": [
                    "Non applicabile a un Doomtrooper già Imperiale"
                ]
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER NON IMPERIALE IN OGNI MOMENTO. Il guerriero sarà, d'ora in poi, considerato un membro della Corporazione Imperiale, ma rimarrà contemporaneamente legato anche alla Corporazione di partenza.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Corporativo Shenigans": {
        "nome": "Corporativo Shenigans",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Giocatori",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Perdita Punti Promozione",
                "tipo_effetto": "Modificatore",
                "valore": "meta",
                "statistica_target": "punti_promozione",
                "descrizione_effetto": "Tutti i giocatori perdono metà dei loro Punti Promozione (arrotondare per difetto)",
                "condizioni": [],
                "limitazioni": []
            },
            {
                "nome_effetto": "Perdita Punti Destino",
                "tipo_effetto": "Modificatore",
                "valore": "0",
                "statistica_target": "punti_destino",
                "descrizione_effetto": "Tutti i giocatori perdono tutti i loro Punti Destino",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutti i giocatori perdono metà dei loro Punti Promozione (arrotondare per difetto) e tutti i loro Punti Destino.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Corrotto Dal Male": {
        "nome": "Corrotto Dal Male",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Oscura Legione"
        ],
        "bersaglio": "Qualsiasi Doomtrooper",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Corrotto Dal Male",
                "tipo_effetto": "Controllo",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero mantiene i precedenti legami ma è anche considerato un Eretico: può ricevere tutte le carte relative agli Eretici, compresi i Doni dell'Oscura Simmetria",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER IN OGNI MOMENTO. Il guerriero mantiene i precedenti legami ma, d'ora in poi, sarà anche considerato un Eretico. Potrà quindi ricevere tutte le carte relative agli Eretici compresi i DONI DELL'OSCURA SIMMETRIA.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": ["Solo Doomtrooper"],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Decisione Disperata": {
        "nome": "Decisione Disperata",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Carta in gioco",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Decisione Disperata",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutte le Missioni in gioco sono scartate",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutte le Missioni in gioco sono scartate.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Dono Del Destino": {
        "nome": "Dono Del Destino",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Dono Del Destino",
                "tipo_effetto": "Carte",
                "valore": "8D",
                "statistica_target": "",
                "descrizione_effetto": "Puoi riprendere in mano una carta dal Tuo mazzo di carte scartate; spendendo 8D potrai ripetere questa operazione più volte",
                "condizioni": [
                    "Giocabile durante il proprio Turno"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO, DURANTE IL TUO TURNO. Puoi riprendere in mano una carta dal Tuo mazzo di carte scartate. Spendendo 8D potrai ripetere questa operazione più volte.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 10,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Efficienza Incredibile": {
        "nome": "Efficienza Incredibile",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Efficienza Incredibile",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Puoi immediatamente iniziare un altro Turno",
                "condizioni": [
                    "Giocabile alla fine del proprio Turno"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE ALLA FINE DEL TUO TURNO. Puoi immediatamente iniziare un altro Turno.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Empatia Elementare": {
        "nome": "Empatia Elementare",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Fratellanza"
        ],
        "bersaglio": "Qualsiasi Doomtrooper",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Empatia Elementare",
                "tipo_effetto": "Arte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero potrà, d'ora in poi, lanciare gli Incantesimi dell'Arte Elementare",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER IN OGNI MOMENTO. Il guerriero potrà, d'ora in poi, lanciare gli Incantesimi ARTE ELEMENTARE.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Solo Doomtrooper"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Essenza Di Purezza": {
        "nome": "Essenza Di Purezza",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Fratellanza"
        ],
        "bersaglio": "Guerriero dell'Oscura Legione",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ferita",
                "tipo_effetto": "Combattimento",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutti i Seguaci di Ilian in gioco sono feriti",
                "condizioni": [
                    "Devi avere un guerriero della Fratellanza nella Tua Squadra"
                ],
                "limitazioni": []
            },
            {
                "nome_effetto": "Scarto Doni",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "oscura_simmetria",
                "descrizione_effetto": "I Seguaci di Ilian devono scartare tutte le loro carte dell'Oscura Simmetria",
                "condizioni": [
                    "Devi avere un guerriero della Fratellanza nella Tua Squadra"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. DEVI AVERE UN GUERRIERO DELLA FRATELLANZA NELLA TUA SQUADRA. Tutti i Seguaci di Ilian in gioco sono feriti e devono scartare tutte le loro carte dell'Oscura Simmetria.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 7,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Essenza Di Virtu": {
        "nome": "Essenza Di Virtu",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Fratellanza"
        ],
        "bersaglio": "Guerriero dell'Oscura Legione",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ferita",
                "tipo_effetto": "Combattimento",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutti i Seguaci di Algeroth in gioco sono feriti",
                "condizioni": [
                    "Devi avere un guerriero della Fratellanza nella Tua Squadra"
                ],
                "limitazioni": []
            },
            {
                "nome_effetto": "Scarto Doni",
                "tipo_effetto": "Scarto_Carte",
                "valore": 0,
                "statistica_target": "oscura_simmetria",
                "descrizione_effetto": "I Seguaci di Algeroth devono scartare tutte le loro carte dell'Oscura Simmetria",
                "condizioni": [
                    "Devi avere un guerriero della Fratellanza nella Tua Squadra"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. DEVI AVERE UN GUERRIERO DELLA FRATELLANZA NELLA TUA SQUADRA. Tutti i Seguaci di Algeroth in gioco sono feriti e devono scartare tutte le loro carte dell'Oscura Simmetria.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Impantanato": {
        "nome": "Impantanato",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore Avversario",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Impantanato",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il giocatore avversario perde il Suo prossimo Turno",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN AVVERSARIO DURANTE UN TUO TURNO. Il giocatore avversario perde il Suo prossimo Turno.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ingranaggio Nella Ruota": {
        "nome": "Ingranaggio Nella Ruota",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Bauhaus"
        ],
        "bersaglio": "Qualsiasi Doomtrooper",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ingranaggio Nella Ruota",
                "tipo_effetto": "Controllo",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero sarà, a partire da questo momento, considerato un membro della Bauhaus, ma rimarrà legato contemporaneamente anche alla Corporazione di partenza",
                "condizioni": [],
                "limitazioni": [
                    "Non applicabile a un Doomtrooper già Bauhaus"
                ]
            }
        ],
        "testo_carta": "GIOCABILE SU OGNI DOOMTROOPER NON-BAUHAUS IN OGNI MOMENTO. Il guerriero sarà, a partire da questo momento, considerato un membro della Bauhaus, ma rimarrà legato contemporaneamente anche alla Corporazione di partenza.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ispirazione Divina": {
        "nome": "Ispirazione Divina",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Giocatore",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Base",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Ispirazione Divina",
                "tipo_effetto": "Carte",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Al costo di tre Azioni, puoi cercare nella Tua Collezione e prendere una carta in mano",
                "condizioni": [
                    "Costo di tre Azioni",
                    "Giocabile durante il proprio Turno"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO DURANTE IL TUO TURNO. Al costo di tre Azioni, puoi cercare nella Tua Collezione e prendere una carta in mano.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Agente Sovversivo": {
        "nome": "Agente Sovversivo",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Bauhaus",
            "Mishima",
            "Cybertronic",
            "Imperiale",
            "Capitol",
            "Mercenario",
            "Fratellanza"
        ],
        "bersaglio": "Qualsiasi Doomtrooper",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Estende Attacco",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il Doomtrooper, d'ora in poi può Attaccare qualsiasi guerriero in gioco. Quando viene Attaccato, si applicano le normali restrizioni derivanti dall'icona di legame",
                "condizioni": [
                    "Giocabile su un Doomtrooper al costo di un'Azione, resta in gioco"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE SU UN DOOMTROOPER, AL COSTO DI UN'AZIONE. QUESTA CARTA RIMANE IN GIOCO. Il Doomtrooper, d'ora in poi può Attaccare qualsiasi guerriero in gioco. Quando viene Attaccato, si applicano le normali restrizioni derivanti dall'ICONA DI LEGAME.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Rimane in gioco dopo essere stata giocata"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Riassegnato": {
        "nome": "Riassegnato",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Qualsiasi Guerriero",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Rimescola Guerriero",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Il guerriero scelto e il suo equipaggiamento vengono nuovamente mescolati nel mazzo di carte da Pescare del loro possessore. Le carte Speciali del guerriero sono scartate. Il possessore del guerriero riceve nuovamente i Punti V del guerriero spesi in D. Questo non viene considerato un Attacco e non si guadagnano Punti",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Scegli un guerriero in gioco. Quel guerriero e il suo equipaggiamento vengono nuovamente mescolati nel mazzo di carte da Pescare del loro possessore. Le carte Speciali del guerriero sono scartate. Il possessore del guerriero riceve nuovamente i Punti V del guerriero spesi in D. Questo non viene considerato un Attacco e non si guadagnano Punti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 8,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Affare Urgente": {
        "nome": "Affare Urgente",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Giocatori",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Forza La Copertura",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Durante la fase pescare di ogni giocatore, i suoi guerrieri con un V pari a 7 o maggiore dovranno andare in copertura, salvo che la carta specifichi che non è possibile andare in copertura",
                "condizioni": [
                    "Giocabile immediatamente prima della propria Fase Scartare, resta in gioco"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IMMEDIATAMENTE PRIMA DELLA TUA FASE SCARTARE. QUESTA CARTA RIMANE IN GIOCO. Durante la fase pescare di ogni giocatore, i suoi guerrieri con un V pari a 7 o maggiore dovranno andare in copertura salvo che la carta specifichi che non è possibile andare in copertura.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Rimane in gioco dopo essere stata giocata"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Amnistia": {
        "nome": "Amnistia",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Tutti i Guerrieri",
        "durata": "Istantanea",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Rilascia Prigionieri",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Tutti i guerrieri Imprigionati vengono immediatamente rilasciati tornando in mano al legittimo proprietario con ogni carta ancora in loro possesso",
                "condizioni": [],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Tutti i guerrieri Imprigionati vengono immediatamente rilasciati tornando in mano al legittimo proprietario con ogni carta ancora in loro possesso.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Avamposto Di Marte Turf": {
        "nome": "Avamposto Di Marte Turf",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Capitol"
        ],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ignora Modifiche Negative",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Guerrieri Capitol che si difendono nell'Avamposto di Marte ignorano le modifiche negative legate all'utilizzo dei WARZONE di Marte. Ogni guerriero ferito da un guerriero Capitol in difesa nell'Avamposto di Marte è automaticamente ucciso",
                "condizioni": [
                    "Giocabile in ogni momento su WARZONE di Marte, resta in gioco"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO SU WARZONE di MARTE. QUESTA CARTA RIMANE IN GIOCO. Guerrieri Capitol che si difendono in questo Avamposto ignorano le modifiche negative legate all'utilizzo dei WARZONE di Marte. Ogni guerriero ferito da un guerriero Capitol in difesa nell'Avamposto di Marte è automaticamente ucciso.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Rimane in gioco dopo essere stata giocata"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Avamposto Di Venere Turf": {
        "nome": "Avamposto Di Venere Turf",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Bauhaus"
        ],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ignora Modifiche Negative",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Guerrieri Bauhaus che si difendono in questo Avamposto ignorano tutte le modifiche negative. Ogni guerriero ferito da un guerriero Bauhaus in difesa in questa Warzone è automaticamente ucciso",
                "condizioni": [
                    "Giocabile in ogni momento su una WARZONE: Venere, resta in gioco"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO SU UNA WARZONE: VENERE. QUESTA CARTA RIMANE IN GIOCO. Guerrieri Bauhaus che si difendono in questo Avamposto ignorano tutte le modifiche negative. Ogni guerriero ferito da un guerriero Bauhaus in difesa in questa Warzone è automaticamente ucciso.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Rimane in gioco dopo essere stata giocata"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Avamposto Stellare Turf": {
        "nome": "Avamposto Stellare Turf",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Imperiale"
        ],
        "bersaglio": "Guerriero Proprio",
        "durata": "Permanente",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": False,
        "effetti": [
            {
                "nome_effetto": "Ignora Modifiche Negative",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Guerrieri Imperiali che si difendono in questo Avamposto ignorano tutte le modifiche negative. Ogni guerriero ferito da un guerriero Imperiale in difesa nella Fascia di Asteroidi è automaticamente ucciso",
                "condizioni": [
                    "Giocabile in ogni momento su una WARZONE: Fascia di Asteroidi, resta in gioco"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO SU UNA WARZONE: FASCIA DI ASTEROIDI. QUESTA CARTA RIMANE IN GIOCO. Guerrieri Imperiali che si difendono in questo Avamposto ignorano tutte le modifiche negative. Ogni guerriero ferito da un guerriero Imperiale in difesa nella Fascia di Asteroidi è automaticamente ucciso.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [
            "Rimane in gioco dopo essere stata giocata"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Esecuzione Sommaria": {
        "nome": "Esecuzione Sommaria",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [],
        "bersaglio": "Guerriero Proprio",
        "durata": "Istantanea",
        "timing": "Turno Proprio",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Scarta Guerriero Imprigionato",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Puoi scartare il guerriero Imprigionato pagando il suo valore V in D. Guerrieri scartati in questo modo non fanno guadagnare punti",
                "condizioni": [
                    "Giocabile al costo di un'Azione su un guerriero Imprigionato"
                ],
                "limitazioni": []
            }
        ],
        "testo_carta": "GIOCABILE AL COSTO DI UNA AZIONE SU UN GUERRIERO INPRIGIONATO. Puoi scartare questo guerriero pagando il suo valore V in D. Guerrieri scartati in questo modo non fanno guadagnare punti.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Reclutato": {
        "nome": "Reclutato",
        "valore": None,
        "tipo": "Speciale",
        "rarity": "Common",
        "fazioni_permesse": [
            "Bauhaus",
            "Mishima",
            "Imperiale",
            "Capitol",
            "Mercenario",
            "Fratellanza",
            "Oscura Legione"
        ],
        "bersaglio": "Qualsiasi Guerriero",
        "durata": "Permanente",
        "timing": "In Ogni Momento",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "max_copie_per_combattimento": 1,
        "max_copie_per_turno": 1,
        "richiede_azione": True,
        "effetti": [
            {
                "nome_effetto": "Cambia Fazione",
                "tipo_effetto": "Speciale",
                "valore": 0,
                "statistica_target": "",
                "descrizione_effetto": "Paga il valore V del guerriero in punti D quando introduci in gioco questa carta. Il guerriero diventa membro della Fratellanza e perde ogni legame precedente. Il guerriero può lanciare ogni incantesimo dell'Arte pur mantenendo tutte le sue abilità specifiche",
                "condizioni": [
                    "Giocabile in ogni momento su un qualsiasi guerriero non Cybertronic, al costo di un'Azione"
                ],
                "limitazioni": [
                    "Non giocabile su guerrieri Cybertronic"
                ]
            }
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO SU UN QUALSIASI GUERRIERO NON CYBERTRONIC AL COSTO DI UN'AZIONE. Paga il valore V del guerriero in punti D quando introduci in gioco questa carta. Il guerriero diventa membro della Fratellanza e perde ogni legame precedente. Il guerriero può lanciare ogni incantesimo dell'Arte pur mantenendo tutte le sue abilità specifiche.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

}


# Funzioni di utilità per il database

def get_carte_per_set(espansione: str) -> List[str]:
    """
    Restituisce una lista dei nomi di tutte le carte speciali di una specifica espansione
    
    Args:
        espansione: Nome dell'espansione
        
    Returns:
        Lista dei nomi delle carte speciali dell'espansione
    """
    return [nome for nome, data in DATABASE_SPECIALI.items() 
            if data["set_espansione"] == espansione]


def get_carte_per_tipo(tipo: str) -> dict:
    """Restituisce tutte le carte di un determinato tipo"""
    return {nome: data for nome, data in DATABASE_SPECIALI.items() 
            if data["tipo"] == tipo}


def get_carte_per_fazione(fazione: str) -> dict:
    """Restituisce tutte le carte utilizzabili da una fazione"""
    return {nome: data for nome, data in DATABASE_SPECIALI.items() 
            if not data["fazioni_permesse"] or fazione in data["fazioni_permesse"]}


def get_carte_per_timing(timing: str) -> dict:
    """Restituisce tutte le carte giocabili in un determinato timing"""
    return {nome: data for nome, data in DATABASE_SPECIALI.items() 
            if data["timing"] == timing or data["timing"] == "Qualsiasi Momento"}


def get_carte_per_rarità(rarity: str) -> dict:
    """Restituisce tutte le carte di una determinata rarità"""
    return {nome: data for nome, data in DATABASE_SPECIALI.items() 
            if data["rarity"] == rarity}


def crea_carta_da_database(nome_carta: str):
    """
    Crea un'istanza della classe Speciale dal database
    đ
    Args:
        nome_carta: Nome della carta nel database
        
    Returns:
        Istanza di Speciale o None se non trovata
    """
    if nome_carta not in DATABASE_SPECIALI:
        return None
    
    data = DATABASE_SPECIALI[nome_carta]    
    return Speciale.from_dict(data)



def verifica_integrita_database() -> dict:
    """Verifica l'integrità e la coerenza del database"""
    errori = {
        "fazioni_errate": [],
        "apostoli_inconsistenti": [],
        "doni_senza_restrizioni": [],
        "costi_invalidi": [],
        "effetti_mancanti": [],
        "timing_errato": [],
        "durata_errata": [],
        "bersaglio_errato": []
    }
    
    for nome, carta in DATABASE_SPECIALI.items():
        # Verifica fazioni (deve essere solo Oscura Legione)
        for fazione in carta["fazioni_permesse"]: 
            if fazione not in [t.value for t in Fazione]:
                errori["fazioni_errate"].append(f"{nome}: {carta['fazioni_permesse']}")
        
        
        if carta["timing"] not in [t.value for t in TimingSpeciale]:
           errori["timing_errato"].append(f"{nome}: {carta['timing']}")

        if carta["durata"] not in [t.value for t in DurataSpeciale]:
           errori["durata_errata"].append(f"{nome}: {carta['durata']}")


        # Verifica effetti presenti
        if not carta["effetti"]:
            errori["effetti_mancanti"].append(nome)
    
    return errori



# Test del database
if __name__ == "__main__":
    print("=== DATABASE CARTE SPECIALI ===")
    print(f"Totale carte: {len(DATABASE_SPECIALI)}")
    
    # Test creazione carte
    for nome in ["Atto Eroico", "Codice D'Onore", "Sicario Assoldato"]:
        carta = crea_carta_da_database(nome)
        if carta:
            print(f"✓ {carta.nome} creata correttamente")
        else:
            print(f"✗ Errore nella creazione di {nome}")

    # Verifica integrità
    print(f"\n=== VERIFICA INTEGRITÀ ===")
    errori = verifica_integrita_database()
    totale_errori = sum(len(lista) for lista in errori.values())
    
    if totale_errori == 0:
        print("✓ Database integro - nessun errore trovato")
    else:
        print(f"⚠ Trovati {totale_errori} errori:")
        for categoria, lista_errori in errori.items():
            if lista_errori:
                print(f"  {categoria}: {lista_errori}\n")
    
    
    print("Database pronto per l'uso!")







