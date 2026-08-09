"""
Database delle carte Fortificazione di Mutant Chronicles/Doomtrooper
Contiene tutte le informazioni e metodi necessari per la creazione di istanze 
della classe Fortificazione basate sulle carte ufficiali del gioco.
VERSIONE CORRETTA - Allineata alle regole ufficiali del regolamento
"""

from typing import Dict, List, Optional, Any
from source.cards.Fortificazione import (
    Fortificazione, TipoFortificazione, AreaCompatibile, 
    BeneficiarioFortificazione, ModificatoreFortificazione, 
    AbilitaFortificazione
)
from source.cards.Guerriero import Fazione, Rarity, Set_Espansione, ApostoloPadre, CorporazioneSpecifica, DOOMTROOPER


# Database completo delle carte Fortificazione
DATABASE_FORTIFICAZIONI = {
    
    "Cittadella Di Algeroth": {
        "nome": "Cittadella Di Algeroth",
        "costo_destino": 0,
        "tipo": "Cittadella Apostolo",
        "rarity": "Uncommon",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Schieramento",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Seguaci di Algeroth",
        "apostolo_specifico": "Algeroth",
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": ["Solo Seguaci di Algeroth"],
        "fazioni_permesse": ["Oscura Legione"],
        "testo_carta": "QUESTA CARTA PUÒ ESSERE ASSEGNATA ALLA TUA SQUADRA AL COSTO DI UN'AZIONE. Tutti i Seguaci di Algeroth nel Tuo Schieramento guadagnano un +2 in A mentre la Cittadella di Algeroth è in gioco.",
        "flavour_text": "",
        "keywords": ["Algeroth", "Seguace di Algeroth", "Cittadella", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "La Cattedrale Di Longshore": {
        "nome": "La Cattedrale Di Longshore",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Uncommon",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Lancia Arte",
                "descrizione": "Mentre in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte degli Elementi",
                "tipo_abilita": "Arte",
                "costo_attivazione": None,
                "condizioni_attivazione": [],
                "effetti_speciali": ["Permette uso Arte degli Elementi"]
            }
        ],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": DOOMTROOPER,
        "testo_carta": "ASSEGNABILE ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. Mentre in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte degli Elementi. Puoi avere solo una Cattedrale di Longshore in gioco.",
        "flavour_text": "",
        "keywords": ['Cattedrale', 'Longshore', 'Arte', 'Elementi', 'Fortificazione', "Abilita l'Arte"],
        "valore_strategico": 2,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "La Cattedrale Di Heimburg": {
        "nome": "La Cattedrale Di Heimburg",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Uncommon",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Lancia Arte",
                "descrizione": "Mentre è in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte dell'Esorcismo",
                "tipo_abilita": "Arte",
                "costo_attivazione": None,
                "condizioni_attivazione": [],
                "effetti_speciali": ["Permette uso Arte dell'Esorcismo"]
            }
        ],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": DOOMTROOPER,
        "testo_carta": "PUOI ASSEGNARLA ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. Mentre è in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte dell'Esorcismo. Puoi solo avere una Cattedrale di Heimburg in gioco.",
        "flavour_text": "",
        "keywords": ['Cattedrale', 'Heimburg', 'Arte', 'Esorcismo', 'Fortificazione', "Abilita l'Arte"],
        "valore_strategico": 2,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "San Dorado": {
        "nome": "San Dorado",
        "costo_destino": 0,
        "tipo": "Città Corporazione",
        "rarity": "Uncommon",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Capitol",
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": ["Capitol"],
        "testo_carta": "QUESTA CARTA PUÒ ESSERE ASSEGNATA ALLA TUA SQUADRA AL COSTO DI UN'AZIONE. CITTÀ CAPITOL. Tutti i Tuoi membri della Corporazione Capitol guadagnano un +2 in A mentre San Dorado è in gioco.",
        "flavour_text": "",
        "keywords": ["Capitol", "Città", "San Dorado", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Complesso Industriale": {
        "nome": "Complesso Industriale",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Uncommon",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Squadra o Schieramento",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": False,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Produce punti",
                "descrizione": "Mentre il Complesso Industriale è in gioco, guadagni 3D ogni tua Fase Pescare",
                "tipo_abilita": "Punti",
                "costo_attivazione": None,
                "condizioni_attivazione": [],
                "effetti_speciali": ["Produce 3D durante la Fase Pescare"]
            }
        ],
        "requisiti": [],
        "restrizioni": ["Non c'è limite al numero di complessi Industriali che puoi avere in gioco contemporaneamente"],
        "fazioni_permesse": ["Generica"],
        "testo_carta": "PUOI AGGIUNGERE QUESTA CARTA ALLA TUA SQUADRA O AL TUO SCHIERAMENTO, AL COSTO DI UN'AZIONE. Mentre il Complesso Industriale è in gioco, guadagni 3D ogni tua Fase Pescare. Non c'è limite al numero di complessi Industriali che puoi avere in gioco contemporaneamente.",
        "flavour_text": "",
        "keywords": ["Industriale", "Complesso", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 5,
        "quantita_minima_consigliata": 3,
        "fondamentale": True
    },

    "Longshore": {
        "nome": "Longshore",
        "costo_destino": 0,
        "tipo": "Città Corporazione",
        "rarity": "Uncommon",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Mishima",
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": ["Mishima"],
        "testo_carta": "QUESTA CARTA PUÒ ESSERE ASSEGNATA ALLA TUA SQUADRA AL COSTO DI UN'AZIONE. CITTÀ MISHIMA. Tutti i Tuoi membri della Corporazione Mishima guadagnano un +2 in A mentre Longshore è in gioco.",
        "flavour_text": "",
        "keywords": ["Mishima", "Città", "Longshore", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Trincea": {
        "nome": "Trincea",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Uncommon",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Squadra o Schieramento",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": False,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [
            {
                "statistica": "C",
                "valore": -2,
                "condizione": "sempre",
                "descrizione": "Il guerriero guadagna un +2 in A, e un -2 in C",
                "permanente": True
            }
        ],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": ["Non può cominciare un combattimento Corpo a Corpo", "Può essere mossa su un altro guerriero al costo di un'Azione"],
        "fazioni_permesse": ["Generica"],
        "testo_carta": "ASSEGNA QUESTA CARTA A UN GUERRIERO AL COSTO DI UN'AZIONE. Il guerriero trova protezione in una Trincea. Questo guerriero guadagna un +2 in A, e un -2 in C. Il guerriero non può cominciare un combattimento Corpo a Corpo, (ma può difendersi se è attaccato). Questa carta può essere mossa su un altro guerriero al costo di un'Azione.",
        "flavour_text": "",
        "keywords": ["Trincea", "Protezione", "Fortificazione"],
        "valore_strategico": 6,
        "quantita": 6,
        "quantita_minima_consigliata": 3,
        "fondamentale": False
    },

    "Campo Di Prigionia": {
        "nome": "Campo Di Prigionia",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [{
                "nome": "Imprigiona Guerrieri",
                "descrizione": "Se uno dei tuoi Doomtrooper ferisce (non uccide) un guerriero Doomtrooper avversario e sopravvive allo scontro, può imprigionarlo. Quando lo imprigioni tutte le carte assegnate o associate al guerriero vengono scartate. I prigionieri non possono attaccare o essere attaccati. Se il Campo di Prigionia viene scartato tutti i suoi prigionieri tornano nella Squadra di appartenenza.",
                "tipo_abilita": "Modificatore",
                "costo_attivazione": None,
                "condizioni_attivazione": [],
                "effetti_speciali": ["Imprigiona guerrieri"]
            }],
        "requisiti": [],
        "restrizioni": ["I prigionieri non possono attaccare o essere attaccati", "Quando lo imprigioni tutte le carte assegnate o associate al guerriero vengono scartate"],
        "fazioni_permesse": ["Generica"],
        "testo_carta": "AL COSTO DI UN'AZIONE PUÒ ESSERE ASSEGNATO ALLA TUA SQUADRA. Se uno dei tuoi Doomtrooper ferisce (non uccide) un guerriero Doomtrooper avversario e sopravvive allo scontro, può imprigionarlo. Quando lo imprigioni tutte le carte assegnate o associate al guerriero vengono scartate. I prigionieri non possono attaccare o essere attaccati. Se il Campo di Prigionia viene scartato tutti i suoi prigionieri tornano nella Squadra di appartenenza.",
        "flavour_text": "",
        "keywords": ["Prigionia", "Campo", "Prigionieri", "Fortificazione"],
        "valore_strategico": 1,
        "quantita": 5,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Cattedrale": {
        "nome": "Cattedrale",
        "costo_destino": 0,
        "tipo": "Città Corporazione",
        "rarity": "Uncommon",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Fratellanza",
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": ["Fratellanza"],
        "testo_carta": "QUESTA CARTA PUÒ ESSERE ASSEGNATA A UNA TUA SQUADRA AL COSTO DI UN'AZIONE. CITTÀ DELLA FRATELLANZA. Tutti i Tuoi membri della Fratellanza guadagnano un +2 in A mentre la CATTEDRALE è in gioco.",
        "flavour_text": "",
        "keywords": ["Fratellanza", "Cattedrale", "Città", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Industria Bellica": {
        "nome": "Industria Bellica",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Squadra o Schieramento",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": False,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Produce punti",
                "descrizione": "Mentre l'Industria Bellica è in gioco, guadagni 1D durante la Tua Fase Pescare. Non c'è limite al numero di Industrie Belliche che puoi avere in gioco contemporaneamente.",
                "tipo_abilita": "Punti",
                "costo_attivazione": None,
                "condizioni_attivazione": [],
                "effetti_speciali": ["Produce 1D durante la Fase Pescare"]
            }
        ],
        "requisiti": [],
        "restrizioni": ["Non c'è limite al numero di Industrie Belliche che puoi avere in gioco contemporaneamente"],
        "fazioni_permesse": ["Generica"],
        "testo_carta": "PUOI AGGIUNGERE QUESTA CARTA ALLA TUA SQUADRA O AL TUO SCHIERAMENTO, AL COSTO DI UN'AZIONE. Mentre l'Industria Bellica è in gioco, guadagni 1D durante la Tua Fase Pescare. Non c'è limite al numero di Industrie Belliche che puoi avere in gioco contemporaneamente.",
        "flavour_text": "",
        "keywords": ["Industria", "Bellica", "Fortificazione"],
        "quantita": 14,
        "valore_strategico": 10,
        "quantita_minima_consigliata": 3,
        "fondamentale": True
    },

    "Luna": {
        "nome": "Luna",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Squadra o Schieramento",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 1,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [            
            {
                "statistica": "A",
                "valore": 1,
                "condizione": "Uso ristretto: Mercenari",
                "descrizione": "Tutti i tuoi Mercenari guadagnano +2 in A (bonus aggiuntivo di +1 rispetto al +1 base di bonus_armatura, che il motore somma)",
                "permanente": True
            }
        ],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": ["Generica"],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE Per il resto della partita, tutti i tuoi guerrieri guadagnano un +1 in A; tutti i tuoi Mercenari guadagnano +2 in A.",
        "flavour_text": "",
        "keywords": ["Luna", "Mercenari", "Fortificazione"],
        "valore_strategico": 5,
        "quantita": 9,
        "quantita_minima_consigliata": 2,
        "fondamentale": False
    },

    "La Cattedrale Di Burroughs": {
        "nome": "La Cattedrale Di Burroughs",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Uncommon",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Lancia Arte",
                "descrizione": "Mentre è in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte della Premonizione",
                "tipo_abilita": "Arte",
                "costo_attivazione": None,
                "condizioni_attivazione": [],
                "effetti_speciali": ["Permette uso Arte della Premonizione"]
            }
        ],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": DOOMTROOPER,
        "testo_carta": "PUOI AGGIUNGERLA ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. Mentre è in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte della Premonizione. Puoi solo avere una Cattedrale Burroughs in gioco.",
        "flavour_text": "",
        "keywords": ['Cattedrale', 'Burroughs', 'Arte', 'Premonizione', 'Fortificazione', "Abilita l'Arte"],
        "valore_strategico": 2,
        "quantita": 6,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "La Cattedrale Di Volksburg": {
        "nome": "La Cattedrale Di Volksburg",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Uncommon",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Lancia Arte",
                "descrizione": "Mentre è in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte Cinetica",
                "tipo_abilita": "Arte",
                "costo_attivazione": None,
                "condizioni_attivazione": [],
                "effetti_speciali": ["Permette uso Arte Cinetica"]
            }
        ],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": DOOMTROOPER,
        "testo_carta": "PUOI ASSEGNARE QUESTA CARTA ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. Mentre è in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte Cinetica. Puoi solo avere una Cattedrale Volksburg in gioco.",
        "flavour_text": "",
        "keywords": ['Cattedrale', 'Volksburg', 'Arte', 'Cinetica', 'Fortificazione', "Abilita l'Arte"],
        "valore_strategico": 2,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Fogne": {
        "nome": "Fogne",
        "costo_destino": 0,
        "tipo": "Città Corporazione",
        "rarity": "Common",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Schieramento",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Eretici",
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Attacco in uscita da Copertura",
                "descrizione": "I tuoi Eretici possono uscire dalla Copertura e Attaccare nello stesso Turno",
                "tipo_abilita": "Azioni",
                "costo_attivazione": "1 Azione",
                "condizioni_attivazione": [],
                "effetti_speciali": ["Entrambe le operazioni costano un'Azione"]
            }
        ],
        "requisiti": [],
        "restrizioni": ["Solo Eretici"],
        "fazioni_permesse": ["Generica"],
        "testo_carta": "PUOI AGGIUNGERE QUESTA CARTA AL TUO SCHIERAMENTO, AL COSTO DI UN'AZIONE. Mentre la carta è in gioco, i tuoi Eretici possono uscire dalla Copertura e Attaccare nello stesso Turno. Entrambe le operazioni costano un'Azione.",
        "flavour_text": "",
        "keywords": ["Fogne", "Eretici", "Copertura", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 9,
        "quantita_minima_consigliata": 4,
        "fondamentale": True
    },

    "La Cattedrale Di Fukido": {
        "nome": "La Cattedrale Di Fukido",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Uncommon",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Lancia Arte",
                "descrizione": "Mentre è in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte Mentale",
                "tipo_abilita": "Arte",
                "costo_attivazione": None,
                "condizioni_attivazione": [],
                "effetti_speciali": ["Permette uso Arte Mentale"]
            }
        ],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": DOOMTROOPER,
        "testo_carta": "PUOI ASSEGNARLA ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. Mentre è in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte Mentale. Puoi solo avere una Cattedrale Fukido in gioco.",
        "flavour_text": "",
        "keywords": ['Cattedrale', 'Fukido', 'Arte', 'Mentale', 'Fortificazione', "Abilita l'Arte"],
        "valore_strategico": 2,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Heimburg": {
        "nome": "Heimburg",
        "costo_destino": 0,
        "tipo": "Città Corporazione",
        "rarity": "Uncommon",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Bauhaus",
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": ["Bauhaus"],
        "testo_carta": "QUESTA CARTA PUÒ ESSERE ASSEGNATA ALLA TUA SQUADRA AL COSTO DI UN'AZIONE. CITTÀ BAUHAUS. Tutti i Tuoi membri della Corporazione Bauhaus guadagnano un +2 in A mentre Heimburg è in gioco.",
        "flavour_text": "",
        "keywords": ["Bauhaus", "Città", "Heimburg", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Cittadella Di Muawijhe": {
        "nome": "Cittadella Di Muawijhe",
        "costo_destino": 0,
        "tipo": "Cittadella Apostolo",
        "rarity": "Uncommon",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Schieramento",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Seguaci di Muawijhe",
        "apostolo_specifico": "Muawijhe",
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": ["Solo Seguaci di Muawijhe"],
        "fazioni_permesse": ["Oscura Legione"],
        "testo_carta": "QUESTA CARTA PUÒ ESSERE ASSEGNATA A UNA TUA SQUADRA AL COSTO DI UN'AZIONE. Tutti i Seguaci di Muawijhe guadagnano un +2 in A mentre la CITTADELLA DI MUAWIJHE è in gioco.",
        "flavour_text": "",
        "keywords": ["Muawijhe", "Seguace di Muawijhe", "Cittadella", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 3,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Barriera Rinforzata": {
        "nome": "Barriera Rinforzata",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Squadra o Schieramento",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": False,
        "distruttibile": True,
        "bonus_armatura": 1,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": ["Non potrà attaccare i nemici in Corpo a Corpo", "Potrà difendersi", "Potrai spostare la barriera su un altro guerriero al costo di un'Azione"],
        "fazioni_permesse": ["Generica"],
        "testo_carta": "ASSOCIARE QUESTA CARTA A UN GUERRIERO COSTA UN'AZIONE. Il guerriero è protetto dietro una barriera in cemento armato e filo spinato guadagnando un +1 in A. Il guerriero non potrà attaccare i nemici in Corpo a Corpo, ma potrà difendersi. Potrai spostare la barriera su un altro guerriero al costo di un'Azione.",
        "flavour_text": "",
        "keywords": ["Barriera", "Rinforzata", "Protezione", "Fortificazione"],
        "valore_strategico": 1,
        "quantita": 8,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Nascondiglio": {
        "nome": "Nascondiglio",
        "costo_destino": 0,
        "tipo": "Città Corporazione",
        "rarity": "Common",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Schieramento",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Eretici",
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": ["Puoi introdurre in gioco un solo Nascondiglio", "Solo Eretici"],
        "fazioni_permesse": ["Oscura Legione"],
        "testo_carta": "PUOI AGGIUNGERE QUESTA CARTA AL TUO SCHIERAMENTO AL COSTO DI UN'AZIONE. Mentre è in gioco, tutti i Tuoi Eretici guadagnano un +2 in A. Puoi introdurre in gioco un solo Nascondiglio.",
        "flavour_text": "",
        "keywords": ["Nascondiglio", "Eretici", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 12,
        "quantita_minima_consigliata": 2,
        "fondamentale": True
    },

    "La Cattedrale Di Gibson": {
        "nome": "La Cattedrale Di Gibson",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Uncommon",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Lancia Arte",
                "descrizione": "Mentre è in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte del Cambiamento",
                "tipo_abilita": "Arte",
                "costo_attivazione": None,
                "condizioni_attivazione": [],
                "effetti_speciali": ["Permette uso Arte del Cambiamento"]
            }
        ],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": DOOMTROOPER,
        "testo_carta": "PUOI ASSEGNARLA ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. Mentre è in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte del Cambiamento. Puoi solo avere una Cattedrale Gibson in gioco.",
        "flavour_text": "",
        "keywords": ['Cattedrale', 'Gibson', 'Arte', 'Cambiamento', 'Fortificazione', "Abilita l'Arte"],
        "valore_strategico": 2,
        "quantita": 5,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Cittadella Di Semai": {
        "nome": "Cittadella Di Semai",
        "costo_destino": 0,
        "tipo": "Cittadella Apostolo",
        "rarity": "Uncommon",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Schieramento",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Seguaci di Semai",
        "apostolo_specifico": "Semai",
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": ["Solo Seguaci di Semai"],
        "fazioni_permesse": ["Oscura Legione"],
        "testo_carta": "QUESTA CARTA PUÒ ESSERE ASSEGNATA A UNA TUA SQUADRA AL COSTO DI UN'AZIONE. Tutti i Seguaci di Semai nel Tuo Schieramento guadagnano un +2 in A mentre la CITTADELLA DI SEMAI è in gioco.",
        "flavour_text": "",
        "keywords": ["Semai", "Seguace di Semai", "Cittadella", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 3,
        "quantita_minima_consigliata": 2,
        "fondamentale": True
    },

    "Gli Archivi Di Pietra": {
        "nome": "Gli Archivi Di Pietra",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Uncommon",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Lancia Arte",
                "descrizione": "Mentre in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte d'Evocazione",
                "tipo_abilita": "Arte",
                "costo_attivazione": None,
                "condizioni_attivazione": [],
                "effetti_speciali": ["Permette uso Arte d'Evocazione"]
            }
        ],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": DOOMTROOPER,
        "testo_carta": "PUOI AGGIUNGERE QUESTA CARTA ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. Mentre in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte d'Evocazione. Puoi solo avere un Archivio di Pietra in gioco.",
        "flavour_text": "",
        "keywords": ['Archivi', 'Pietra', 'Arte', 'Evocazione', 'Fortificazione', "Abilita l'Arte"],
        "valore_strategico": 2,
        "quantita": 4,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "La Riserva Del Cardinale": {
        "nome": "La Riserva Del Cardinale",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Uncommon",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Protezione Punti",
                "descrizione": "I Punti Destino e i Punti Promozione guadagnati, non possono essere influenzati da carte degli altri giocatori",
                "tipo_abilita": "Punti",
                "costo_attivazione": None,
                "condizioni_attivazione": [],
                "effetti_speciali": ["Immunità da interferenze sui punti"]
            }
        ],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": DOOMTROOPER,
        "testo_carta": "PUOI ASSEGNARLA ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. Mentre in gioco, i Punti Destino e i Punti Promozione guadagnati, non possono essere influenzati da carte degli altri giocatori. Puoi solo avere una Riserva in gioco.",
        "flavour_text": "",
        "keywords": ["Riserva", "Cardinale", "Protezione", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Quartier Generale": {
        "nome": "Quartier Generale",
        "costo_destino": 0,
        "tipo": "Città Corporazione",
        "rarity": "Uncommon",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Cybertronic",
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": ["Cybertronic"],
        "testo_carta": "QUESTA CARTA PUÒ ESSERE ASSEGNATA ALLA TUA SQUADRA AL COSTO DI UN'AZIONE. CITTÀ CYBERTRONIC. Tutti i Tuoi membri della Corporazione Cybertronic guadagnano un +2 in A mentre il Quartier Generale è in gioco.",
        "flavour_text": "",
        "keywords": ["Cybertronic", "Quartier Generale", "Città", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 1,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "Fukido": {
        "nome": "Fukido",
        "costo_destino": 0,
        "tipo": "Città Corporazione",
        "rarity": "Uncommon",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Imperiale",
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": ["Imperiale"],
        "testo_carta": "QUESTA CARTA PUÒ ESSERE ASSEGNATA ALLA TUA SQUADRA AL COSTO DI UNA AZIONE. CITTÀ IMPERIALE. Tutti i Tuoi membri della Corporazione Imperiale guadagnano un +2 in A mentre Fukido è in gioco.",
        "flavour_text": "",
        "keywords": ["Imperiale", "Fukido", "Città", "Fortificazione"],
        "valore_strategico": 10,
        "quantita": 2,
        "quantita_minima_consigliata": 1,
        "fondamentale": True
    },

    "La Cattedrale Di San Dorado": {
        "nome": "La Cattedrale Di San Dorado",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Uncommon",
        "set_espansione": "Inquisition",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Lancia Arte",
                "descrizione": "Mentre in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte della Manipolazione",
                "tipo_abilita": "Arte",
                "costo_attivazione": None,
                "condizioni_attivazione": [],
                "effetti_speciali": ["Permette uso Arte della Manipolazione"]
            }
        ],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": DOOMTROOPER,
        "testo_carta": "PUOI AGGIUNGERLA ALLA TUA SQUADRA, AL COSTO DI UN'AZIONE. Mentre in gioco, tutti i Tuoi Doomtrooper possono usare l'Arte della Manipolazione. Puoi solo avere una Cattedrale di San Dorado in gioco.",
        "flavour_text": "",
        "keywords": ['Cattedrale', 'San Dorado', 'Arte', 'Manipolazione', 'Fortificazione', "Abilita l'Arte"],
        "valore_strategico": 2,
        "quantita": 5,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },
    "Banca Bauhaus": {
        "nome": "Banca Bauhaus",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Bauhaus",
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": [
            "Bauhaus"
        ],
        "testo_carta": "GIOCABILE IN OGNI MOMENTO. Non può mai essere scartata o eliminata dal gioco. Puoi spendere D che ancora non possiedi. Tieni il conto dei D che spendi con la \"carta di credito\". I D in credito possono essere pagati in ogni momento al costo di 2D per ogni D di credito ricevuto. Non puoi vincere il gioco avendo D in credito ancora da pagare. I D ricevuti con questa carta non vengono influenzati dagli effetti della carta COLLASSO ECONOMICO.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Armeria": {
        "nome": "Armeria",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": [],
        "testo_carta": "ASSEGNABILE ALLA TUA SQUADRA AL COSTO DI UN'AZIONE. Puoi assegnare all'ARMERIA carte Equipaggiamento in ogni momento senza nessun costo. L'ARMERIA non può contenere più di 5 carte. I guerrieri della tua Squadra possono depositare o prelevare Equipaggiamento dall'ARMERIA al costo di un'azione per ogni carta depositata o prelevata. Il contenuto dell'ARMERIA può essere scartato in ogni momento.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Caserma": {
        "nome": "Caserma",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Golgotha",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": [],
        "testo_carta": "ASSEGNABILE ALLA TUA SQUADRA AL COSTO DI UN'AZIONE. Mentre la carta CASERMA è in gioco puoi pagare solo la metà del valore V (arrotondato per eccesso) per l'acquisto di Doomtroopers. Personalità, guerrieri della Fratellanza e guerrieri che sono considerati VEICOLI o COMANDANTI sono esclusi dagli effetti di questa carta.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Il Vaso Di Pandora": {
        "nome": "Il Vaso Di Pandora",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "area_compatibile": "Assegnata a Guerriero",
        "beneficiario": "Singolo Guerriero",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": [
            "Oscura Legione"
        ],
        "testo_carta": "ASSEGNABILE A UN GUERRIERO DELL'OSCURA LEGIONE. Al costo di un'Azione, puoi mettere una carta dell'Oscura Simmetria nel Vaso. Per ogni carta messa nel Vaso, il guerriero guadagna un +1 in C e S. Gli effetti dell'Oscura Simmetria vengono ignorati.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Luna Memorial Hospital": {
        "nome": "Luna Memorial Hospital",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": [
            "Fratellanza"
        ],
        "testo_carta": "ASSOCIABILE ALLA TUA SQUADRA AL COSTO DI UN'AZIONE. Mentre questa carta è in gioco, i guerrieri feriti nella tua Squadra possono venire curati al costo di due Azioni. Spendendo altre due Azioni puoi ripescare questa carta, anche dal mazzo di carte Scartate. Puoi avere un solo Luna Memorial Hospital in gioco.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Club Arkadin": {
        "nome": "Club Arkadin",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "area_compatibile": "Qualsiasi Area",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": [],
        "testo_carta": "GIOCABILE AL COSTO DI UN'AZIONE. Il Club ArkaDin non fa parte della Tua Squadra o Schieramento, è separato. Mentre è in gioco, tutti i guerrieri con l'icona Generica guadagnano un +5 in C, S e A. Puoi avere un solo Club ArkaDin in gioco per volta.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Piastre Reattive": {
        "nome": "Piastre Reattive",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Singolo Guerriero",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": [],
        "testo_carta": "ASSOCIA QUESTA CARTA A UN VEICOLO AL COSTO DI DUE AZIONI. Il Veicolo non può venire scartato se prima non viene scartata questa carta. Se il guerriero nel Veicolo viene ucciso o scartato, questa carta e il Veicolo vengono scartate con lui. Un Veicolo può avere una sola carta Piastre Reattive per volta.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Torre Di Guardia": {
        "nome": "Torre Di Guardia",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": [],
        "testo_carta": "ASSOCIABILE ALLA TUA SQUADRA AL COSTO DI UN'AZIONE. Puoi muovere un guerriero dentro o fuori della Torre di Guardia (può contenere un guerriero) al costo di un'ulteriore Azione. Mentre il guerriero è dentro, tutti i tuoi membri della Squadra che hanno la sua stessa icona di Legame attaccano per primi nel combattimento. Se l'avversario sopravvive, può rispondere. Puoi avere fino a due Torri di guardia in gioco.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Laboratorio Per La Replicazione": {
        "nome": "Laboratorio Per La Replicazione",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "area_compatibile": "Squadra o Schieramento",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": [],
        "testo_carta": "ASSEGNABILE ALLA TUA SQUADRA O SCHIERAMENTO AL COSTO DI UN'AZIONE. Mentre questa carta è in gioco, puoi aggiungere alla tua Squadra o Schieramento, senza spendere alcun D, copie dei tuoi guerrieri non-Personalità già in gioco. Un guerriero può usare il Laboratorio solo se esso si trova nella sua stessa Squadra o Schieramento. Puoi avere un solo Laboratorio per la Replicazione in gioco.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "La Cittadella Del Golgotha": {
        "nome": "La Cittadella Del Golgotha",
        "costo_destino": 0,
        "tipo": "Cittadella Apostolo",
        "rarity": "Common",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "area_compatibile": "Schieramento",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Seguaci di Algeroth",
        "apostolo_specifico": "Algeroth",
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [
            "Solo Seguaci di Algeroth"
        ],
        "fazioni_permesse": [
            "Oscura Legione"
        ],
        "testo_carta": "ASSEGNABILE AL TUO SCHIERAMENTO AL COSTO DI UN'AZIONE. Mentre questa carta è in gioco, tutti i tuoi SEGUACI DI ALGEROTH uccidono automaticamente qualsiasi guerriero feriscano. Puoi avere una sola Cittadella del Golgotha in gioco. Se viene scartata elimina dal gioco.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Palazzo Stahler": {
        "nome": "Palazzo Stahler",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Mortificator",
        "numero_carta": "",
        "area_compatibile": "Schieramento",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [],
        "fazioni_permesse": [
            "Oscura Legione"
        ],
        "testo_carta": "ASSEGNA QUESTA CARTA AL TUO SCHIERAMENTO AL COSTO DI UN'AZIONE. Mentre questa carta è in gioco, i tuoi Eretici possono venire Attaccati solo se l'Attaccante paga prima 10D. I MORTIFICATOR non subiscono gli effetti di questa carta. Puoi avere un solo Palazzo Stahler in gioco.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Cittadella Di Demnogonis": {
        "nome": "Cittadella Di Demnogonis",
        "costo_destino": 0,
        "tipo": "Cittadella Apostolo",
        "rarity": "Common",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Schieramento",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Seguaci di Demnogonis",
        "apostolo_specifico": "Demnogonis",
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [
            "Solo Seguaci di Demnogonis"
        ],
        "fazioni_permesse": [
            "Oscura Legione"
        ],
        "testo_carta": "QUESTA CARTA PUÒ ESSERE ASSEGNATA A UNA TUA SQUADRA AL COSTO DI UN'AZIONE. Tutti i Seguaci di Demnogonis nel Tuo Schieramento guadagnano un +2 in A mentre la CITTADELLA DI DEMNOGONIS è in gioco.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Cittadella Di Ilian": {
        "nome": "Cittadella Di Ilian",
        "costo_destino": 0,
        "tipo": "Cittadella Apostolo",
        "rarity": "Common",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Schieramento",
        "beneficiario": "Corporazione Specifica",
        "corporazione_specifica": "Seguaci di Ilian",
        "apostolo_specifico": "Ilian",
        "unica_per_giocatore": True,
        "distruttibile": True,
        "bonus_armatura": 2,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [
            "Solo Seguaci di Ilian"
        ],
        "fazioni_permesse": [
            "Oscura Legione"
        ],
        "testo_carta": "QUESTA CARTA PUÒ ESSERE ASSEGNATA A UNA TUA SQUADRA AL COSTO DI UN'AZIONE. Tutti i Seguaci di Ilian nel Tuo Schieramento guadagnano un +2 in A mentre la CITTADELLA DI ILIAN è in gioco.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Installazione Militare": {
        "nome": "Installazione Militare",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Base",
        "numero_carta": "",
        "area_compatibile": "Squadra o Schieramento",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": False,
        "distruttibile": True,
        "bonus_armatura": 3,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [
            {
                "statistica": "C",
                "valore": -3,
                "condizione": "sempre",
                "descrizione": "Il guerriero guadagna un +3 in A, e un -3 in C",
                "permanente": True
            }
        ],
        "abilita_speciali": [],
        "requisiti": [],
        "restrizioni": [
            "Non può cominciare un combattimento Corpo a Corpo"
        ],
        "fazioni_permesse": [
            "Generica"
        ],
        "testo_carta": "Assegna questa carta a un guerriero al costo di un'Azione. Il guerriero andrà in copertura in un'installazione militare. Questo guerriero guadagna un +3 in A, e un -3 in C; non può eseguire attacchi Corpo a Corpo (ma potrà difendersi). Questa carta può essere spostata ad un altro guerriero al costo di un'Azione.",
        "flavour_text": "",
        "keywords": [],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

    "Palloni Di Sbarramento": {
        "nome": "Palloni Di Sbarramento",
        "costo_destino": 0,
        "tipo": "Fortificazione Generica",
        "rarity": "Common",
        "set_espansione": "Warzone",
        "numero_carta": "",
        "area_compatibile": "Squadra",
        "beneficiario": "Tutti",
        "corporazione_specifica": None,
        "apostolo_specifico": None,
        "unica_per_giocatore": False,
        "distruttibile": True,
        "bonus_armatura": 0,
        "punti_struttura": 0,
        "resistenza_attacchi": False,
        "modificatori": [],
        "abilita_speciali": [
            {
                "nome": "Difende Da Aeronavi",
                "descrizione": "Considerato un Campo Minato. Se il tuo Doomtrooper è un difensore contro un avversario che utilizza un'aeronave, puoi attivare i Palloni di Sbarramento rimuovendo questa carta dal gioco completamente. L'attaccante è automaticamente ferito, l'Aeronave è scartata e il combattimento ha termine. Se l'attaccante viene ucciso da questa ferita i punti sono guadagnati normalmente",
                "tipo_abilita": "Combattimento",
                "costo_attivazione": None,
                "condizioni_attivazione": [
                    "Solo in difesa contro un attaccante che utilizza un'aeronave"
                ],
                "effetti_speciali": [
                    "Rimuove la carta dal gioco per ferire automaticamente l'attaccante e scartarne l'Aeronave"
                ]
            }
        ],
        "requisiti": [],
        "restrizioni": [
            "Solo in difesa contro un attaccante che utilizza un'aeronave"
        ],
        "fazioni_permesse": [
            "Generica"
        ],
        "testo_carta": "ASSOCIABILI ALLA TUA SQUADRA AL COSTO DI UN'AZIONE. CONSIDERATO UN CAMPO MINATO. Se il tuo Doomtrooper è un difensore contro un avversario che utilizza un'aeronave, tu puoi attivare i Palloni di Sbarramento rimuovendo questa carta dal gioco completamente. L'attaccante è automaticamente ferito, l'Aeronave è scartata e il combattimento ha termine. Se l'attaccante viene ucciso da questa ferita i punti sono guadagnati normalmente.",
        "flavour_text": "",
        "keywords": [
            "Campo Minato"
        ],
        "valore_strategico": 1,
        "quantita": 0,
        "quantita_minima_consigliata": 1,
        "fondamentale": False
    },

}


# Funzioni di utilità per il database

def get_fortificazioni_per_tipo(tipo: str) -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le fortificazioni di un determinato tipo"""
    return {nome: data for nome, data in DATABASE_FORTIFICAZIONI.items() 
            if data["tipo"] == tipo}


def get_fortificazioni_per_area(area: str) -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le fortificazioni compatibili con un'area"""
    compatibili = {}
    for nome, data in DATABASE_FORTIFICAZIONI.items():
        area_comp = data["area_compatibile"]
        if (area_comp == "Qualsiasi Area" or 
            area_comp == area or
            (area_comp == "Squadra o Schieramento" and area in ["Squadra", "Schieramento"])):
            compatibili[nome] = data
    return compatibili


def get_fortificazioni_per_fazione(fazione: str) -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le fortificazioni utilizzabili da una fazione"""
    return {nome: data for nome, data in DATABASE_FORTIFICAZIONI.items() 
            if not data["fazioni_permesse"] or fazione in data["fazioni_permesse"]}

def get_fortificazioni_per_set(nome_set: str) -> Dict[str, Dict[str, Any]]:
    """
    Restituisce tutte le fortificazioni di un set specifico
    
    Args:
        nome_set: Nome del set (es. "Base", "Inquisition", "Warzone")
    
    Returns:
        Dizionario con le missioni del set specificato
    """
    fortificazione_set = {}
    
    for nome_fortificazione, dati_fortificazione in DATABASE_FORTIFICAZIONI.items():
        if dati_fortificazione["set_espansione"] == nome_set:
            fortificazione_set[nome_fortificazione] = dati_fortificazione
    
    return fortificazione_set

def get_fortificazioni_per_corporazione(corporazione: str) -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le fortificazioni specifiche per una corporazione"""
    return {nome: data for nome, data in DATABASE_FORTIFICAZIONI.items() 
            if data["corporazione_specifica"] == corporazione}


def get_fortificazioni_per_apostolo(apostolo: str) -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le fortificazioni specifiche per un apostolo"""
    return {nome: data for nome, data in DATABASE_FORTIFICAZIONI.items() 
            if data["apostolo_specifico"] == apostolo}


def get_fortificazioni_per_rarità(rarity: str) -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le fortificazioni di una determinata rarità"""
    return {nome: data for nome, data in DATABASE_FORTIFICAZIONI.items() 
            if data["rarity"] == rarity}


def get_fortificazioni_per_costo(costo_min: int = 0, costo_max: int = 999) -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le fortificazioni in un range di costo"""
    return {nome: data for nome, data in DATABASE_FORTIFICAZIONI.items() 
            if costo_min <= data["costo_destino"] <= costo_max}


def get_fortificazioni_unique() -> Dict[str, Dict[str, Any]]:
    """Restituisce tutte le fortificazioni uniche per giocatore"""
    return {nome: data for nome, data in DATABASE_FORTIFICAZIONI.items() 
            if data["unica_per_giocatore"]}


def filtra_fortificazioni(filtri: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
    """
    Filtra le fortificazioni secondo criteri multipli
    
    Args:
        filtri: Dizionario con criteri di filtro
               - tipo: tipo fortificazione
               - area: area compatibile
               - costo_min/costo_max: range di costo
               - rarity: rarità
               - fazione: fazione che può usarla
               - corporazione: corporazione specifica
               - apostolo: apostolo specifico
               - unica: solo fortificazioni uniche
               - distruttibile: solo fortificazioni distruttibili
               
    Returns:
        Dizionario con fortificazioni che soddisfano i criteri
    """
    risultato = DATABASE_FORTIFICAZIONI.copy()
    
    if "tipo" in filtri:
        risultato = {k: v for k, v in risultato.items() if v["tipo"] == filtri["tipo"]}
    
    if "area" in filtri:
        area = filtri["area"]
        risultato = {k: v for k, v in risultato.items() 
                    if (v["area_compatibile"] == "Qualsiasi Area" or 
                        v["area_compatibile"] == area or
                        (v["area_compatibile"] == "Squadra o Schieramento" and 
                         area in ["Squadra", "Schieramento"]))}
    
    if "costo_min" in filtri:
        risultato = {k: v for k, v in risultato.items() 
                    if v["costo_destino"] >= filtri["costo_min"]}
    
    if "costo_max" in filtri:
        risultato = {k: v for k, v in risultato.items() 
                    if v["costo_destino"] <= filtri["costo_max"]}
    
    if "rarity" in filtri:
        risultato = {k: v for k, v in risultato.items() if v["rarity"] == filtri["rarity"]}
    
    if "fazione" in filtri:
        fazione = filtri["fazione"]
        risultato = {k: v for k, v in risultato.items() 
                    if not v["fazioni_permesse"] or fazione in v["fazioni_permesse"]}
    
    if "corporazione" in filtri:
        risultato = {k: v for k, v in risultato.items() 
                    if v["corporazione_specifica"] == filtri["corporazione"]}
    
    if "apostolo" in filtri:
        risultato = {k: v for k, v in risultato.items() 
                    if v["apostolo_specifico"] == filtri["apostolo"]}
    
    if "unica" in filtri:
        risultato = {k: v for k, v in risultato.items() 
                    if v["unica_per_giocatore"] == filtri["unica"]}
    
    if "distruttibile" in filtri:
        risultato = {k: v for k, v in risultato.items() 
                    if v["distruttibile"] == filtri["distruttibile"]}
    
    return risultato


def crea_fortificazione_da_database(nome_fortificazione: str):
    """
    Crea un'istanza della classe Fortificazione dal database
    
    Args:
        nome_fortificazione: Nome della fortificazione nel database
        
    Returns:
        Istanza di Fortificazione o None se non trovata
    """
    if nome_fortificazione not in DATABASE_FORTIFICAZIONI:
        return None
    
    data = DATABASE_FORTIFICAZIONI[nome_fortificazione]
    return Fortificazione.from_dict(data)


def get_statistiche_database_fortificazioni() -> Dict[str, Any]:
    """Restituisce statistiche complete del database fortificazioni"""
    totale = len(DATABASE_FORTIFICAZIONI)
    
    # Conteggi per categoria
    per_tipo = {}
    per_rarity = {}
    per_set = {}
    per_area = {}
    per_beneficiario = {}
    distribuzione_costo = {}
    fortificazioni_uniche = 0
    fortificazioni_distruttibili = 0
    
    for fort in DATABASE_FORTIFICAZIONI.values():
        # Per tipo
        tipo = fort["tipo"]
        per_tipo[tipo] = per_tipo.get(tipo, 0) + 1
        
        # Per rarità
        rarity = fort["rarity"]
        per_rarity[rarity] = per_rarity.get(rarity, 0) + 1
        
        # Per set
        set_esp = fort["set_espansione"]
        per_set[set_esp] = per_set.get(set_esp, 0) + 1
        
        # Per area
        area = fort["area_compatibile"]
        per_area[area] = per_area.get(area, 0) + 1
        
        # Per beneficiario
        beneficiario = fort["beneficiario"]
        per_beneficiario[beneficiario] = per_beneficiario.get(beneficiario, 0) + 1
        
        # Distribuzione costo
        costo = fort["costo_destino"]
        distribuzione_costo[costo] = distribuzione_costo.get(costo, 0) + 1
        
        # Conteggi speciali
        if fort["unica_per_giocatore"]:
            fortificazioni_uniche += 1
        if fort["distruttibile"]:
            fortificazioni_distruttibili += 1
    
    return {
        "totale_fortificazioni": totale,
        "per_tipo": per_tipo,
        "per_rarity": per_rarity,
        "per_set_espansione": per_set,
        "per_area_compatibile": per_area,
        "per_beneficiario": per_beneficiario,
        "distribuzione_costo": distribuzione_costo,
        "fortificazioni_uniche": fortificazioni_uniche,
        "fortificazioni_distruttibili": fortificazioni_distruttibili,
        "percentuale_uniche": round((fortificazioni_uniche / totale) * 100, 1),
        "percentuale_distruttibili": round((fortificazioni_distruttibili / totale) * 100, 1),
        "costo_medio": round(sum(f["costo_destino"] for f in DATABASE_FORTIFICAZIONI.values()) / totale, 1)
    }


def verifica_integrita_database() -> dict:
    """Verifica l'integrità e la coerenza del database"""
    errori = {
        "area_compatibile_errata": [],
        "beneficiario_errato": [],
        "corporazione_specifica_errata": [],
        "apostolo_inconsistente": [],
        
    }
    
    for nome, carta in DATABASE_FORTIFICAZIONI.items():
       
        
        if carta["area_compatibile"] not in [t.value for t in AreaCompatibile]:
           errori["area_compatibile_errata"].append(f"{nome}: {carta['area_compatibile']}")

        if carta["beneficiario"] not in [t.value for t in BeneficiarioFortificazione]:
           errori["beneficiario_errato"].append(f"{nome}: {carta['beneficiario']}")

        if carta["beneficiario"] == "Corporazione Specifica":
                      
           corporazioni = [t.value for t in CorporazioneSpecifica]
           corporazioni.extend(t.value for t in Fazione)
           
           if carta["corporazione_specifica"] not in corporazioni:
                errori["corporazione_specifica_errata"].append(f"{nome}: {carta['corporazione_specifica']}")

        if carta["apostolo_specifico"] and carta["apostolo_specifico"] not in [t.value for t in ApostoloPadre]:
           errori["apostolo_inconsistente"].append(f"{nome}: {carta['apostolo_specifico']}")


    
    return errori



# Test del database
if __name__ == "__main__":
    print("=== TEST DATABASE FORTIFICAZIONI ===")
    
    # Test creazione da database
    print("\n=== TEST CREAZIONE DA DATABASE ===")
    heimburg = crea_fortificazione_da_database("Heimburg")
    if heimburg:
        print(f"Fortificazione creata: {heimburg}")
        print(f"Tipo: {heimburg.tipo}")
        print(f"Corporazione: {heimburg.corporazione_specifica if heimburg.corporazione_specifica else 'Nessuna'}")
        print(f"Bonus armatura: {heimburg.bonus_armatura}")
        print(f"Abilità: {len(heimburg.abilita_speciali)}")
    
    # Test filtri
    print(f"\n=== TEST FILTRI ===")
    citta_corp = get_fortificazioni_per_tipo("Città Corporazione")
    print(f"Città Corporazione: {len(citta_corp)}")
    
    cittadelle = get_fortificazioni_per_tipo("Cittadella Apostolo")
    print(f"Cittadelle Apostoli: {len(cittadelle)}")
    
    per_squadra = get_fortificazioni_per_area("Squadra")
    print(f"Compatibili con Squadra: {len(per_squadra)}")
    
    # Test statistiche
    print(f"\n=== STATISTICHE DATABASE ===")
    stats = get_statistiche_database_fortificazioni()
    print(f"Totale fortificazioni: {stats['totale_fortificazioni']}")
    print(f"Per tipo: {stats['per_tipo']}")
    print(f"Per rarità: {stats['per_rarity']}")
    print(f"Costo medio: {stats['costo_medio']}D")
    print(f"Fortificazioni uniche: {stats['percentuale_uniche']}%")
    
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
                print(f"  {categoria}: {lista_errori}")
    