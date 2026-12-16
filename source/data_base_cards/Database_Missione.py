"""
Database delle carte Missione di Mutant Chronicles/Doomtrooper
Contiene tutte le informazioni e metodi necessari per la creazione di istanze 
della classe Missione basate sulle carte ufficiali del gioco.
VERSIONE CORRETTA - Allineata alle regole ufficiali del regolamento
"""

from typing import Dict, List, Optional, Any
from source.cards.Missione import (
    Missione, TipoMissione, DifficoltaMissione, TipoBersaglioMissione,
    ObiettivoMissione, RicompensaMissione, StatoMissione
)
from source.cards.Guerriero import Fazione, Rarity, DOOMTROOPER


# Database completo delle carte Missione
DATABASE_MISSIONI = {
    # MISSIONI GENERICHE - UCCISIONE
    "Quindici Minuti Di Fama": {
        "nome": "Quindici Minuti Di Fama",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": ["Generica"],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": ["Non Personalita"],
        "obiettivo": {
            "descrizione": "Uccidi un guerriero personalita nemico",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 1,
            "condizioni_speciali": ["Guerriero personalita nemico"]
        },
        "ricompensa": {
            "punti_promozione": 4,
            "punti_destino": 4,
            "effetti_speciali": [],
            "descrizione": "4 punti in più rispetto al normale V"
        },
        "set_espansione": "Base",
        "numero_carta": "M002",
        "testo_carta": "ASSEGNABILE A UN GUERRIERO (NON A UNA PERSONALITÀ). Il guerriero deve uccidere una Personalità per completare la Missione. Guadagna 4 Punti in più rispetto al normale V.",
        "flavour_text": "La vendetta è un piatto che va servito freddo... e letale.",
        "keywords": ["Missione", "Uccisione"],
        # Nessun vincolo di fazione: il testo la assegna a un guerriero qualsiasi purché
        # non Personalita, e quel vincolo è già dichiarato in `restrizioni_guerriero`.
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 4,
        "quantita":1,
        "quantita_minima_consigliata":1, # utilizzata per la creazione del mazzo
        "fondamentale": False # utilizzata per la creazione del mazzo: indica se la carta è importante per la preparazione del mazzo (es. personaggi unici, carte speciali fondamentali)        ,        
    },

    "Lotta Fraticida": {
        "nome": "Lotta Fraticida",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Difficile",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": ["Imperiale"],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Il guerriero deve uccidere un Doomtrooper Imperiale per completare la missione",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 0,
            "condizioni_speciali": ["Doomtrooper Imperiale", "Stesso turno"]
        },
        "ricompensa": {
            "punti_promozione": 2,
            "punti_destino": 2,
            "effetti_speciali": [],
            "descrizione": "il doppio del valore V del guerriero ucciso"
        },
        "set_espansione": "Base",
        "numero_carta": "M003",
        "testo_carta": "ASSEGNABILE A QUALSIASI DOOMTROOPER IMPERIALE. Il guerriero deve uccidere un Doomtrooper Imperiale per completare la propria Missione e per guadagnare un numero di Punti eguali a due volte la caratteristica V del guerriero ucciso. Il guerriero attaccante non può essere identico al difensore.",
        "flavour_text": "Un massacro metodico che lascia il campo di battaglia cosparso di cadaveri.",
        "keywords": ["Missione", "Uccisione", "Difficile"],
        "restrizioni": ["Solo Imperiale"],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita":3,
        "quantita_minima_consigliata":1, # utilizzata per la creazione del mazzo
        "fondamentale": False # utilizzata per la creazione del mazzo: indica se la carta è importante per la preparazione del mazzo (es. personaggi unici, carte speciali fondamentali)        ,        
    },

   
    "Cospirazione Eretica": {
        "nome": "Cospirazione Eretica",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Common",
        "bersaglio": "Proprio Guerriero",
        # Gli Eretici sono guerrieri dell'Oscura Legione: senza di essa il controllo di
        # fazione li respingerebbe prima ancora di arrivare alla restrizione.
        "fazioni_permesse": DOOMTROOPER + ["Oscura Legione"],
        # Svuotato: `Eretico` qui imponeva la keyword a *tutti* i destinatari, quindi
        # anche ai Doomtrooper, che il testo ammette senza altre condizioni.
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Uccideri una personalita della fratellanza. Una volta completata la missione, tutti i tuoi guerrieri nella squadra (se la missione era assegnata ad un Doomtrooper) oppure del tuo schieramento (se era assegnata ad un Eretico) saranno immuni a tutti gli effetti delle arti",
            "tipo_obiettivo": "Uccisione",
            "valore_richiesto": 0,
            "condizioni_speciali": []
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "Una volta completata la missione, tutti i tuoi guerrieri nella squadra (se la missione era assegnata ad un Doomtrooper) oppure del tuo schieramento (se era assegnata ad un Eretico) saranno immuni a tutti gli effetti delle arti"
        },
        "set_espansione": "Warzone",
        "numero_carta": "M004",
        "testo_carta": "ASSEGNABILE A UN DOOMTROOPER O A UN ERETICO. Per completare questa missione devi uccidere una personalità della Fratellanza. Una volta completata tutti i tuoi guerrieri nella squadra (se era assegnata ad un Doomtrooper) o nello schieramento (se era assegnata ad un eretico) saranno immuni a tutti gli effetti delle Arti.",
        "flavour_text": "La vera forza si manifesta quando tutto sembra perduto.",
        "keywords": ["Eretico"],
        # «ASSEGNABILE AD UN DOOMTROOPER O AD UN ERETICO»: le due condizioni sono in
        # alternativa, non cumulative. Erano due voci separate, che il consumatore legge
        # in AND — nessun guerriero è insieme Doomtrooper ed Eretico, e la missione
        # risultava assegnabile a nessuno. La forma «X o Y» in una stringa sola è la
        # stessa già usata da «Solo Mercenari o Eretici».
        "restrizioni": ["Solo Doomtrooper o Eretici"],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita":2,
        "quantita_minima_consigliata":1, # utilizzata per la creazione del mazzo
        "fondamentale": False # utilizzata per la creazione del mazzo: indica se la carta è importante per la preparazione del mazzo (es. personaggi unici, carte speciali fondamentali)        ,        
    },

    "Dimostra Il Tuo Valore": {
        "nome": "Dimostra Il Tuo Valore",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Difficile",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": ["Generica"],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Scegli un guerriero avversario con una V almeno due volte più grande di questo guerriero. Il tuo guerriero deve uccidere il suo avversario e sopravvivere al combattimento per completare la missione. Se riesce guadagna tre volte la V del guerriero ucciso",
            "tipo_obiettivo": "Uccisione",
            "valore_richiesto": 0,
            "condizioni_speciali": []
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "Il tuo guerriero deve uccidere il suo avversario e sopravvivere al combattimento per completare la missione. Se riesce guadagna tre volte la V del guerriero ucciso"
        },
        "set_espansione": "Base",
        "numero_carta": "M005",
        "testo_carta": "ASSEGNABILE A OGNI GUERRIERO. Scegli un guerriero avversario con una V almeno due volte più grande di questo guerriero. Il Tuo guerriero deve uccidere il Suo avversario e sopravvivere al combattimento per completare la Missione. Se ci riesce guadagna tre volte la V del guerriero ucciso.",
        "flavour_text": "",
        "keywords": ["Missione", "Sopravvivenza"],
        "restrizioni": [],
        "condizioni_speciali": ["Tutti gli altri guerrieri devono essere fuori gioco"],
        "valore_strategico": 6,
        "quantita":1,
        "quantita_minima_consigliata":1, # utilizzata per la creazione del mazzo
        "fondamentale": False # utilizzata per la creazione del mazzo: indica se la carta è importante per la preparazione del mazzo (es. personaggi unici, carte speciali fondamentali)        ,        
    },

    "Offesa Al Cardinale": {
        "nome": "Offesa Al Cardinale",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": ["Fratellanza"],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Dovrai convertire un membro della fratellanza in un Eretico per completare la missione e guadagnare 5 punti promozione",
            "tipo_obiettivo": "Conversione",
            "valore_richiesto": 1,
            "condizioni_speciali": []
        },
        "ricompensa": {
            "punti_promozione": 5,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "5 punti promozione"
        },
        "set_espansione": "Base",
        "numero_carta": "M006",
        "testo_carta": "ASSEGNABILE A OGNI GIOCATORE. Dovrai convertire un membro della Fratellanza in un Eretico per completare questa Missione e guadagnare 5 Punti Promozione.",
        "flavour_text": "L'ingegneria Bauhaus conquista anche le fortezze più imprendibili.",
        "keywords": ["Missione", "Eretico"],
        "restrizioni": ["Solo Fratellanza"],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita":2,
        "quantita_minima_consigliata":1, # utilizzata per la creazione del mazzo
        "fondamentale": False # utilizzata per la creazione del mazzo: indica se la carta è importante per la preparazione del mazzo (es. personaggi unici, carte speciali fondamentali)        ,        
    },

    "Portale Del Grande Conquistatore": {
        "nome": "Portale Del Grande Conquistatore",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": ["Oscura Legione"],
        "corporazioni_specifiche": ["Seguace di Algeroth"],
        "restrizioni_guerriero": ["Solo Nefarita"],
        "obiettivo": {
            "descrizione": "Questo Nefarita deve uccidere un guerriero della Fratellanza con un Valore di 3 o più come sacrificio. Non guadagni punti del guerriero ucciso ma tutti i guerrieri in gioco della Fratellanza perdono la capacità di usare le arti per tutta la partita",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 1,
            "condizioni_speciali": ["Guerriero della Fratellanza con Valore 3 o più"]
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "Tutti i guerrieri in gioco della Fratellanza perdono la capacità di usare le arti per tutta la partita"
        },
        "set_espansione": "Base",
        "numero_carta": "M007",
        "testo_carta": "ASSEGNABILE A UN NEFARITA DI ALGEROTH solo se una CITTADELLA DI ALGEROTH è nel Tuo Schieramento. Questo Nefarita deve uccidere un guerriero della Fratellanza del Valore di 3 o più come sacrificio. Non puoi guadagnare i Punti del guerriero sacrificato, ma la Missione è completata, e tutti i guerrieri della Fratellanza in gioco perdono la capacità di usare l'ARTE per il resto della partita.",
        "flavour_text": "La superiorità tecnologica Capitol si manifesta in ogni colpo sparato.",
        "keywords": ["Missione", "Capitol", "Armi da Fuoco"],
        "restrizioni": ["Solo Nefarita", "Solo Seguaci di Algeroth"],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita":1,
        "quantita_minima_consigliata":1, # utilizzata per la creazione del mazzo
        "fondamentale": False # utilizzata per la creazione del mazzo: indica se la carta è importante per la preparazione del mazzo (es. personaggi unici, carte speciali fondamentali)        ,        
    },

    "Assedio Alla Cittadella": {
        "nome": "Assedio Alla Cittadella",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": ["Imperiale"],
        "corporazioni_specifiche": ["Imperiale"],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Devi distruggere una Cittadella degli Apostoli Oscuri in gioco per completare la missione e ricevere 3 punti promozione",
            "tipo_obiettivo": "Distruggere",
            "valore_richiesto": 0,
            "condizioni_speciali": []
        },
        "ricompensa": {
            "punti_promozione": 3,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "3 Punti Promozione"
        },
        "set_espansione": "Base",
        "numero_carta": "M008",
        "testo_carta": "ASSEGNABILE A OGNI GIOCATORE. Devi distruggere una Cittadella degli Apostoli Oscuri in gioco per completare la Missione e ricevere 3 Punti Promozione.",
        "flavour_text": "",
        "keywords": [],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita":1,
        "quantita_minima_consigliata":1, # utilizzata per la creazione del mazzo
        "fondamentale": False # utilizzata per la creazione del mazzo: indica se la carta è importante per la preparazione del mazzo (es. personaggi unici, carte speciali fondamentali)        ,        
    },

    "Onora L'Imperatore": {
        "nome": "Onora L'Imperatore",
        "costo_azione": 1,
        "tipo": "Giocatore",
        "difficolta": "Normale",
        "rarity": "Common",
        "bersaglio": "Giocatore Stesso",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Guadagna 1 Punto Promozione per ogni guerriero Mishima messo in gioco da qualsiasi giocatore, finché la missione resta attiva",
            "tipo_obiettivo": "Accumulo",
            "valore_richiesto": 1,
            "condizioni_speciali": []
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "1 Punto Promozione per ogni guerriero Mishima messo in gioco da qualsiasi giocatore"
        },
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A QUALSIASI GIOCATORE. Mentre questa Missione è attiva il giocatore assegnato guadagna 1 Punto Promozione per ogni guerriero Mishima messo in gioco da qualsiasi giocatore. Questa Missione rimane sempre attiva. Solo scartandola ha termine.",
        "flavour_text": "",
        "keywords": [
            "Missione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Missione Speciale": {
        "nome": "Missione Speciale",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Common",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": ["Solo Personalita"],
        "obiettivo": {
            "descrizione": "Uccidi una Personalità con il guerriero assegnato",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 1,
            "condizioni_speciali": []
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 20,
            "effetti_speciali": [],
            "descrizione": "20D oltre ai Punti V del guerriero personalità ucciso"
        },
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A UNA PERSONALITÀ. Il guerriero può Attaccare solo Personalità fino al completamento di questa missione. Se il guerriero uccide una Personalità, la missione è completata e chi controlla il guerriero guadagna 20D oltre ai Punti V.",
        "flavour_text": "",
        "keywords": [
            "Missione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Solidarieta": {
        "nome": "Solidarieta",
        "costo_azione": 1,
        "tipo": "Giocatore",
        "difficolta": "Normale",
        "rarity": "Uncommon",
        "bersaglio": "Giocatore Stesso",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Guadagna un Punto Promozione o due Punti Destino per ogni guerriero della Corporazione scelta aggiunto alla Squadra",
            "tipo_obiettivo": "Accumulo",
            "valore_richiesto": 1,
            "condizioni_speciali": []
        },
        "ricompensa": {
            "punti_promozione": 1,
            "punti_destino": 2,
            "effetti_speciali": [],
            "descrizione": "1 Punto Promozione o 2 Punti Destino per ogni guerriero della Corporazione scelta aggiunto alla Squadra"
        },
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A UN GIOCATORE. Scegli un'icona di Legame Corporativa (non la FRATELLANZA). Ogni volta che il giocatore aggiunge alla sua Squadra un guerriero della Corporazione scelta, guadagna un Punto Promozione o due Punti Destino. Scarta questa missione quando nella Squadra non ci sono più guerrieri della Corporazione scelta.",
        "flavour_text": "",
        "keywords": [
            "Missione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Traditore Scoperto": {
        "nome": "Traditore Scoperto",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": [
            "Bauhaus"
        ],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Il guerriero deve uccidere un Doomtrooper Bauhaus per completare la Missione",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 0,
            "condizioni_speciali": [
                "Doomtrooper Bauhaus",
                "Non è ammesso attaccare guerrieri identici"
            ]
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "il doppio del Valore V del guerriero ucciso"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A OGNI DOOMTROOPER BAUHAUS. Questo guerriero deve uccidere un Doomtrooper Bauhaus per completare la Missione e guadagnare un numero di Punti pari al doppio di V del guerriero ucciso. Non è ammesso attaccare guerrieri identici.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Uccisione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Richiamato": {
        "nome": "Richiamato",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": [
            "Cybertronic"
        ],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Il guerriero deve uccidere un Doomtrooper Cybertronic per completare la Missione",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 0,
            "condizioni_speciali": [
                "Doomtrooper Cybertronic",
                "Non è ammesso attaccare un guerriero identico"
            ]
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "il doppio del Valore V del guerriero ucciso"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A OGNI DOOMTROOPER CYBERTRONIC. Questo guerriero deve uccidere un Doomtrooper Cybertronic per completare la Missione e guadagnare un numero di Punti eguali al doppio del valore V del guerriero ucciso. Non è ammesso attaccare un guerriero identico.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Uccisione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ronin Rinnegato": {
        "nome": "Ronin Rinnegato",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": [
            "Mishima"
        ],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Il guerriero deve uccidere un Mishima Doomtrooper per completare la Missione",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 0,
            "condizioni_speciali": [
                "Mishima Doomtrooper",
                "Non si possono attaccare guerrieri identici"
            ]
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "il doppio del Valore V del guerriero ucciso"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A OGNI MISHIMA DOOMTROOPER. Questo guerriero deve uccidere un Mishima Doomtrooper per completare la Missione e guadagnare un numero di Punti uguali al doppio di V del guerriero ucciso. Non si possono attaccare guerrieri identici per completare la Missione.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Uccisione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Scandalo Negli Affari Interni": {
        "nome": "Scandalo Negli Affari Interni",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": [
            "Capitol"
        ],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Il guerriero deve uccidere un guerriero Capitol Doomtrooper per completare la Missione",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 0,
            "condizioni_speciali": [
                "Capitol Doomtrooper",
                "Non è consentito attaccare un guerriero identico"
            ]
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "il doppio del Valore V del guerriero ucciso"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A QUALSIASI CAPITOL DOOMTROOPER. Questo guerriero deve uccidere un guerriero Capitol Doomtrooper per completare la Missione e guadagnare un numero di Punti pari al doppio di V del guerriero ucciso. Non è consentito attaccare un guerriero identico.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Uccisione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Sussurri Di Eresia": {
        "nome": "Sussurri Di Eresia",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": [
            "Fratellanza"
        ],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Il guerriero deve uccidere un membro della Fratellanza per completare la Missione",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 0,
            "condizioni_speciali": [
                "Membro della Fratellanza",
                "Non è possibile attaccare un guerriero identico"
            ]
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "il doppio del Valore V del guerriero ucciso"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A OGNI MEMBRO DELLA FRATELLANZA. Questo guerriero deve uccidere un membro della Fratellanza per completare la Missione e guadagnare il doppio dei Punti V del guerriero ucciso. Non è possibile attaccare un guerriero identico.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Uccisione"
        ],
        "restrizioni": [
            "Solo Fratellanza"
        ],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Missione Suicida": {
        "nome": "Missione Suicida",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Il guerriero deve essere ucciso per completare la Missione",
            "tipo_obiettivo": "Uccisione",
            "valore_richiesto": 0,
            "condizioni_speciali": []
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "un numero di Punti Promozione pari a V; 3 Punti ulteriori se, nello scontro finale, il guerriero uccide il suo avversario"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A OGNI GUERRIERO. Se questo guerriero è ucciso, la sua Missione è completata. Il possessore di questo guerriero guadagna un numero di Punti Promozione pari a V. Se, nello scontro finale uccide il suo avversario, guadagna 3 ulteriori Punti.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Uccisione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Smascherare Il Codardo": {
        "nome": "Smascherare Il Codardo",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "È necessario uccidere un guerriero in copertura per completare la Missione",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 0,
            "condizioni_speciali": [
                "Il guerriero ucciso deve essere in copertura"
            ]
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "un numero di Punti eguale al doppio del Valore del guerriero ucciso"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A QUALSIASI GUERRIERO. È necessario uccidere un guerriero in copertura per completare la Missione e guadagnare un numero di Punti eguali al doppio del Valore del guerriero ucciso.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Uccisione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Schieramento Oscuro": {
        "nome": "Schieramento Oscuro",
        "costo_azione": 1,
        "tipo": "Giocatore",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Giocatore Stesso",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Avere almeno un Seguace dei cinque Apostoli Oscuri nel proprio Schieramento per un Turno intero",
            "tipo_obiettivo": "Accumulo",
            "valore_richiesto": 1,
            "condizioni_speciali": [
                "Almeno un Seguace di uno dei cinque Apostoli Oscuri nello Schieramento per un Turno intero"
            ]
        },
        "ricompensa": {
            "punti_promozione": 5,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "5 Punti Promozione"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A QUALSIASI GIOCATORE. Per completare la Missione e guadagnare 5 Punti Promozione, dovrai avere almeno un Seguace dei cinque Apostoli Oscuri nel Tuo Schieramento, per un Tuo Turno intero.",
        "flavour_text": "",
        "keywords": [
            "Missione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Squadra Ben Addestrata": {
        "nome": "Squadra Ben Addestrata",
        "costo_azione": 1,
        "tipo": "Giocatore",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Giocatore Stesso",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Possedere, per un Turno intero, un guerriero di ciascuna Corporazione e uno della Fratellanza",
            "tipo_obiettivo": "Accumulo",
            "valore_richiesto": 1,
            "condizioni_speciali": [
                "Un guerriero di ciascuna Corporazione e uno della Fratellanza, per un Turno intero"
            ]
        },
        "ricompensa": {
            "punti_promozione": 5,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "5 Punti Promozione"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A OGNI GIOCATORE. Se possiedi, per un Turno intero, un guerriero di ciascuna Corporazione e uno della Fratellanza, completi la Missione e guadagni 5 Punti Promozione.",
        "flavour_text": "",
        "keywords": [
            "Missione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Stabilire Un Perimetro Difensivo": {
        "nome": "Stabilire Un Perimetro Difensivo",
        "costo_azione": 1,
        "tipo": "Giocatore",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Giocatore Stesso",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Guadagna un Punto Promozione per ogni carta Fortificazione introdotta in gioco",
            "tipo_obiettivo": "Accumulo",
            "valore_richiesto": 1,
            "condizioni_speciali": [
                "Missione mai completata definitivamente",
                "Non è ammesso guadagnare Punti introducendo la stessa Fortificazione più volte"
            ]
        },
        "ricompensa": {
            "punti_promozione": 1,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "1 Punto Promozione per ogni nuova Fortificazione introdotta in gioco"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A QUALSIASI GIOCATORE. Per ogni carta Fortificazione che introduci in gioco, guadagni un Punto Promozione. Questa Missione non è mai completata, ma non è ammesso guadagnare Punti Promozione introducendo la stessa Fortificazione più volte.",
        "flavour_text": "",
        "keywords": [
            "Missione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Assassinio": {
        "nome": "Assassinio",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Il guerriero deve scegliere un guerriero illeso e ucciderlo per completare la Missione",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 0,
            "condizioni_speciali": [
                "Il guerriero bersaglio deve essere illeso"
            ]
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "un numero di punti pari a due volte il Valore del guerriero assassinato"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A QUALSIASI GUERRIERO. Questo guerriero deve scegliere un guerriero illeso e ucciderlo per portare a termine la Missione e per guadagnare un numero di punti, pari a due volte il Valore del guerriero assassinato.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Uccisione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Caccia Al Nefarita": {
        "nome": "Caccia Al Nefarita",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [
            "Doomtrooper"
        ],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Il guerriero deve uccidere un Nefarita per completare la Missione",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 0,
            "condizioni_speciali": [
                "Il guerriero ucciso deve avere la keyword Nefarita"
            ]
        },
        "ricompensa": {
            "punti_promozione": 5,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "5 Punti Promozione aggiuntivi"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A OGNI DOOMTROOPER. Uccidi un Nefarita per completare la Missione e guadagnare 5 Punti aggiuntivi.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Uccisione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Distruggi Una Squadra": {
        "nome": "Distruggi Una Squadra",
        "costo_azione": 1,
        "tipo": "Giocatore",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Giocatore Stesso",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Uno dei Tuoi guerrieri dell'Oscura Legione deve uccidere l'ultimo membro di una Squadra avversaria",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 0,
            "condizioni_speciali": [
                "Il guerriero che uccide deve essere dell'Oscura Legione",
                "Membri supplementari della Squadra possono entrare in gioco dopo"
            ]
        },
        "ricompensa": {
            "punti_promozione": 5,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "5 Punti Promozione"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A QUALSIASI GIOCATORE. Uno dei Tuoi guerrieri dell'Oscura Legione deve uccidere l'ultimo membro di una Squadra per completare la Missione e guadagnare 5 Punti Promozione. Membri supplementari della Squadra possono entrare nel gioco dopo.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Uccisione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Distruggi Uno Schieramento": {
        "nome": "Distruggi Uno Schieramento",
        "costo_azione": 1,
        "tipo": "Giocatore",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Giocatore Stesso",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Uno dei Tuoi Doomtroopers deve uccidere l'ultimo membro di uno Schieramento avversario",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 0,
            "condizioni_speciali": [
                "Il guerriero che uccide deve essere un Doomtrooper",
                "Membri supplementari dello Schieramento possono entrare in gioco dopo"
            ]
        },
        "ricompensa": {
            "punti_promozione": 5,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "5 Punti Promozione"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A QUALSIASI GIOCATORE. Uno dei Tuoi Doomtroopers deve uccidere l'ultimo membro di uno Schieramento per completare la Missione e guadagnare 5 Punti aggiuntivi. Membri supplementari dello Schieramento possono entrare in gioco dopo.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Uccisione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Infiltrazione": {
        "nome": "Infiltrazione",
        "costo_azione": 1,
        "tipo": "Giocatore",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Giocatore Stesso",
        "fazioni_permesse": [],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Distruggi una qualsiasi Città in gioco per completare la Missione",
            "tipo_obiettivo": "Distruggere",
            "valore_richiesto": 0,
            "condizioni_speciali": []
        },
        "ricompensa": {
            "punti_promozione": 3,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "3 Punti Promozione"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A QUALSIASI GIOCATORE. Distruggi una qualsiasi Città in gioco per completare la Missione e ricevere 3 Punti Promozione.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Distruggere"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Ispirare Le Masse": {
        "nome": "Ispirare Le Masse",
        "costo_azione": 3,
        "tipo": "Guerriero",
        "difficolta": "Difficile",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": [
            "Fratellanza"
        ],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Assegnabile al Cardinale Dominic se la Cattedrale è in gioco; Ufficiare Messa costa 2D per ogni Doomtrooper in gioco e tre Azioni per completare la Missione",
            "tipo_obiettivo": "Accumulo",
            "valore_richiesto": 1,
            "condizioni_speciali": [
                "Assegnabile solo al Cardinale Dominic",
                "La Cattedrale deve essere in gioco",
                "Costo di 2D per ogni Doomtrooper in gioco e tre Azioni"
            ]
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [
                "Tutti i Doomtroopers in gioco sono illesi e diventano immuni agli effetti dell'Oscura Simmetria",
                "Tutti i membri della Fratellanza in gioco diventano Maestri in tutte le Arti",
                "I Doomtroopers che entrano in gioco dopo la Messa non ne sono affetti"
            ],
            "descrizione": "Tutti i Doomtroopers in gioco sono illesi e immuni agli effetti dell'Oscura Simmetria; tutti i membri della Fratellanza in gioco diventano Maestri in tutte le Arti"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE AL CARDINALE DOMINIC SE LA CATTEDRALE È IN GIOCO. Ufficiare Messa costa 2D per ogni Doomtrooper in gioco e completa la Tua Missione. Ufficiare Messa costa tre Azioni. Tutti i Doomtroopers in gioco sono illesi e diventano immuni agli effetti dell'Oscura Simmetria. In più, tutti i membri della Fratellanza in gioco diventano Maestri in tutte le ARTI. I Doomtroopers che entrano in gioco dopo la Messa non ne sono affetti.",
        "flavour_text": "",
        "keywords": [
            "Missione"
        ],
        "restrizioni": [
            "Solo Fratellanza"
        ],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "La Furia Del Clan": {
        "nome": "La Furia Del Clan",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Rare",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": [
            "Imperiale"
        ],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Uccidi un guerriero dell'Oscura Legione in gioco per completare la Missione",
            "tipo_obiettivo": "Uccidere",
            "valore_richiesto": 0,
            "condizioni_speciali": [
                "Il guerriero ucciso deve essere dell'Oscura Legione",
                "Assegnabile a ogni membro del Clan"
            ]
        },
        "ricompensa": {
            "punti_promozione": 0,
            "punti_destino": 0,
            "effetti_speciali": [],
            "descrizione": "il V del guerriero ucciso moltiplicato per quattro in Punti Destino, oppure per due in Punti Promozione (a scelta)"
        },
        "set_espansione": "Base",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A OGNI MEMBRO DEL CLAN. Devi uccidere un guerriero dell'Oscura Legione in gioco per completare la Missione e ricevere il suo V moltiplicato per quattro in Punti Destino, oppure per due in Punti Promozione.",
        "flavour_text": "",
        "keywords": [
            "Missione",
            "Uccisione"
        ],
        "restrizioni": [],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Yahoo!": {
        "nome": "Yahoo!",
        "costo_azione": 1,
        "tipo": "Guerriero",
        "difficolta": "Normale",
        "rarity": "Common",
        "bersaglio": "Proprio Guerriero",
        "fazioni_permesse": ["Generica"],
        "corporazioni_specifiche": [],
        "restrizioni_guerriero": [],
        "obiettivo": {
            "descrizione": "Nessun obiettivo da completare: la Missione resta attiva e il guerriero guadagna 2 punti extra a ogni uccisione",
            "tipo_obiettivo": "Accumulo",
            "valore_richiesto": 0,
            "condizioni_speciali": []
        },
        "ricompensa": {
            "punti_promozione": 2,
            "punti_destino": 2,
            "effetti_speciali": [
                "Ogni volta che il guerriero uccide un avversario guadagna 2 punti extra, da aggiungere DOPO tutte le altre modifiche al conteggio dei punti guadagnati"
            ],
            "descrizione": "2 punti extra (Punti Promozione o Punti Destino, a scelta) per ogni avversario ucciso dal guerriero"
        },
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "testo_carta": "ASSEGNABILE A QUALSIASI DOOMTROOPER O ERETICO. Ogni volta che questo guerriero uccide un avversario guadagna 2 punti extra. Tutte le modifiche relative al conteggio dei punti guadagnati devono essere applicate PRIMA di aggiungere questi punti extra.",
        "flavour_text": "",
        "keywords": [
            "Missione"
        ],
        "restrizioni": ["Solo Doomtrooper o Eretici"],
        "condizioni_speciali": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

}


# Funzioni per gestire il database delle missioni

def crea_missione_da_database(nome_missione: str) -> Optional[Missione]:
    """
    Crea un'istanza di Missione basata sui dati del database
    
    Args:
        nome_missione: Nome della missione nel database
        
    Returns:
        Istanza di Missione o None se non trovata
    """
    if nome_missione not in DATABASE_MISSIONI:
        return None
    
    dati = DATABASE_MISSIONI[nome_missione]
    return Missione.from_dict(dati)


def get_tutte_le_missioni() -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le missioni del database"""
    return DATABASE_MISSIONI.copy()


def get_missioni_per_fazione(fazione_nome: str) -> Dict[str, Dict[str, Any]]:
    """
    Restituisce le missioni utilizzabili da una fazione specifica
    
    Args:
        fazione_nome: Nome della fazione (es. "Bauhaus", "Capitol", etc.)
    
    Returns:
        Dizionario con le missioni utilizzabili dalla fazione
    """
    missioni_fazione = {}
    
    for nome_missione, dati_missione in DATABASE_MISSIONI.items():
        if fazione_nome in dati_missione["fazioni_permesse"]:
            missioni_fazione[nome_missione] = dati_missione
    
    return missioni_fazione


def get_missioni_per_tipo(tipo_missione: str) -> Dict[str, Dict[str, Any]]:
    """
    Restituisce tutte le missioni di un tipo specifico
    
    Args:
        tipo_missione: Tipo di missione ("Guerriero", "Giocatore", "Avversario")
    
    Returns:
        Dizionario con le missioni del tipo specificato
    """
    missioni_tipo = {}
    
    for nome_missione, dati_missione in DATABASE_MISSIONI.items():
        if dati_missione["tipo"] == tipo_missione:
            missioni_tipo[nome_missione] = dati_missione
    
    return missioni_tipo


def get_missioni_per_difficolta(difficolta: str) -> Dict[str, Dict[str, Any]]:
    """
    Restituisce tutte le missioni di una difficoltà specifica
    
    Args:
        difficolta: Difficoltà richiesta ("Facile", "Normale", "Difficile", "Epica")
    
    Returns:
        Dizionario con le missioni della difficoltà specificata
    """
    missioni_difficolta = {}
    
    for nome_missione, dati_missione in DATABASE_MISSIONI.items():
        if dati_missione["difficolta"] == difficolta:
            missioni_difficolta[nome_missione] = dati_missione
    
    return missioni_difficolta


def get_missioni_per_set(nome_set: str) -> Dict[str, Dict[str, Any]]:
    """
    Restituisce tutte le missioni di un set specifico
    
    Args:
        nome_set: Nome del set (es. "Base", "Inquisition", "Warzone")
    
    Returns:
        Dizionario con le missioni del set specificato
    """
    missioni_set = {}
    
    for nome_missione, dati_missione in DATABASE_MISSIONI.items():
        if dati_missione["set_espansione"] == nome_set:
            missioni_set[nome_missione] = dati_missione
    
    return missioni_set


def get_missioni_per_rarità(rarity: str) -> Dict[str, Dict[str, Any]]:
    """
    Restituisce tutte le missioni di una rarità specifica
    
    Args:
        rarity: Rarità richiesta ("Common", "Uncommon", "Rare", "Ultra Rare")
    
    Returns:
        Dizionario con le missioni della rarità specificata
    """
    missioni_rarity = {}
    
    for nome_missione, dati_missione in DATABASE_MISSIONI.items():
        if dati_missione["rarity"] == rarity:
            missioni_rarity[nome_missione] = dati_missione
    
    return missioni_rarity


def get_missioni_per_ricompensa_promozione(min_punti: int = None, max_punti: int = None) -> Dict[str, Dict[str, Any]]:
    """
    Restituisce missioni in un range di Punti Promozione
    
    Args:
        min_punti: Punti Promozione minimi (opzionale)
        max_punti: Punti Promozione massimi (opzionale)
    
    Returns:
        Dizionario con le missioni nel range specificato
    """
    risultati = {}
    for nome_missione, dati_missione in DATABASE_MISSIONI.items():
        punti = dati_missione["ricompensa"]["punti_promozione"]
        if min_punti is not None and punti < min_punti:
            continue
        if max_punti is not None and punti > max_punti:
            continue
        risultati[nome_missione] = dati_missione
    return risultati


def get_missioni_uccisione() -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le missioni che richiedono uccisioni"""
    missioni_uccisione = {}
    
    for nome_missione, dati_missione in DATABASE_MISSIONI.items():
        if dati_missione["obiettivo"]["tipo_obiettivo"] == "Uccidere":
            missioni_uccisione[nome_missione] = dati_missione
    
    return missioni_uccisione


def get_missioni_sopravvivenza() -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le missioni di sopravvivenza"""
    missioni_sopravvivenza = {}
    
    for nome_missione, dati_missione in DATABASE_MISSIONI.items():
        if dati_missione["obiettivo"]["tipo_obiettivo"] == "Sopravvivere":
            missioni_sopravvivenza[nome_missione] = dati_missione
    
    return missioni_sopravvivenza


def get_missioni_controllo() -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le missioni di controllo"""
    missioni_controllo = {}
    
    for nome_missione, dati_missione in DATABASE_MISSIONI.items():
        if dati_missione["obiettivo"]["tipo_obiettivo"] == "Controllare":
            missioni_controllo[nome_missione] = dati_missione
    
    return missioni_controllo


def get_missioni_per_keyword(keyword: str) -> Dict[str, Dict[str, Any]]:
    """
    Restituisce tutte le missioni con una keyword specifica
    
    Args:
        keyword: Keyword da cercare
    
    Returns:
        Dizionario con le missioni che contengono la keyword
    """
    missioni_keyword = {}
    
    for nome_missione, dati_missione in DATABASE_MISSIONI.items():
        if keyword in dati_missione["keywords"]:
            missioni_keyword[nome_missione] = dati_missione
    
    return missioni_keyword


def get_missioni_con_effetti_speciali() -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le missioni che danno effetti speciali come ricompensa"""
    missioni_effetti = {}
    
    for nome_missione, dati_missione in DATABASE_MISSIONI.items():
        if dati_missione["ricompensa"]["effetti_speciali"]:
            missioni_effetti[nome_missione] = dati_missione
    
    return missioni_effetti


def verifica_compatibilita_guerriero(nome_missione: str, guerriero: object) -> Dict[str, Any]:
    """
    Verifica se un guerriero può ricevere una specifica missione
    
    Args:
        nome_missione: Nome della missione nel database
        guerriero: Oggetto guerriero da verificare
    
    Returns:
        Dict con risultato della verifica
    """
    if nome_missione not in DATABASE_MISSIONI:
        return {"compatibile": False, "motivo": "Missione non trovata nel database"}
    
    # Crea la missione e verifica compatibilità
    missione = crea_missione_da_database(nome_missione)
    if not missione:
        return {"compatibile": False, "motivo": "Errore nella creazione della missione"}
    
    return {"compatibile": missione.puo_essere_assegnata_a(guerriero)}


def get_statistiche_database() -> Dict[str, Any]:
    """Restituisce statistiche sul database delle missioni"""
    total_missioni = len(DATABASE_MISSIONI)
    
    # Conta per tipo
    tipi = {}
    difficolta = {}
    fazioni = {}
    rarità = {}
    
    for dati in DATABASE_MISSIONI.values():
        # Tipo missione
        tipo = dati["tipo"]
        tipi[tipo] = tipi.get(tipo, 0) + 1
        
        # Difficoltà
        diff = dati["difficolta"]
        difficolta[diff] = difficolta.get(diff, 0) + 1
        
        # Rarità
        rar = dati["rarity"]
        rarità[rar] = rarità.get(rar, 0) + 1
        
        # Fazioni
        for fazione in dati["fazioni_permesse"]:
            fazioni[fazione] = fazioni.get(fazione, 0) + 1
    
    return {
        "totale_missioni": total_missioni,
        "per_tipo": tipi,
        "per_difficolta": difficolta,
        "per_rarita": rarità,
        "per_fazione": fazioni
    }


# Esempi di utilizzo del database

if __name__ == "__main__":
    print("=== DATABASE MISSIONI DOOMTROOPER ===\n")
    
    # Statistiche generali
    stats = get_statistiche_database()
    print(f"Totale missioni nel database: {stats['totale_missioni']}")
    print(f"Tipi disponibili: {list(stats['per_tipo'].keys())}")
    print(f"Difficoltà disponibili: {list(stats['per_difficolta'].keys())}")
    
    # Esempio 1: Creare una missione dal database
    print(f"\n=== ESEMPIO CREAZIONE MISSIONE ===")
    caccia = crea_missione_da_database("Caccia al Nemico")
    if caccia:
        print(f"✓ {caccia}")
        print(f"  Obiettivo: {caccia.obiettivo.descrizione}")
        print(f"  Ricompensa: {caccia.ricompensa.punti_promozione} Punti Promozione")
    
    # Esempio 2: Missioni per fazione specifica
    print(f"\n=== MISSIONI BAUHAUS ===")
    missioni_bauhaus = get_missioni_per_fazione("Bauhaus")
    for nome in list(missioni_bauhaus.keys())[:3]:  # Prime 3
        print(f"• {nome}")
    
    # Esempio 3: Missioni per difficoltà
    print(f"\n=== MISSIONI DIFFICILI ===")
    missioni_difficili = get_missioni_per_difficolta("Difficile")
    for nome in missioni_difficili.keys():
        print(f"• {nome}")
    
    # Esempio 4: Missioni di uccisione
    print(f"\n=== MISSIONI DI UCCISIONE ===")
    missioni_uccisione = get_missioni_uccisione()
    for nome in list(missioni_uccisione.keys())[:4]:  # Prime 4
        print(f"• {nome}")
    
    # Esempio 5: Missioni con effetti speciali
    print(f"\n=== MISSIONI CON EFFETTI SPECIALI ===")
    missioni_speciali = get_missioni_con_effetti_speciali()
    for nome, dati in list(missioni_speciali.items())[:3]:  # Prime 3
        effetti = ", ".join(dati["ricompensa"]["effetti_speciali"])
        print(f"• {nome}: {effetti}")
    
    # Esempio 6: Test compatibilità con guerriero
    print(f"\n=== TEST COMPATIBILITÀ ===")
    
    # Simula un guerriero per il test
    class GuerrieroTest:
        def __init__(self, nome, fazione):
            self.nome = nome
            self.fazione = fazione
            self.keywords = []
    
    guerriero_bauhaus = GuerrieroTest("Blitzer Test", Fazione.BAUHAUS)
    
    # Test alcune missioni
    missioni_test = ["Operazione Heimburg", "Caccia al Nemico", "Via del Bushido"]
    
    for nome_missione in missioni_test:
        compatibilita = verifica_compatibilita_guerriero(nome_missione, guerriero_bauhaus)
        status = "✓" if compatibilita["compatibile"] else "✗"
        print(f"{status} {nome_missione}: {compatibilita.get('motivo', 'Compatibile')}")

