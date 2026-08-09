# Carte mancanti dal database

Elenco di riscontro tra le immagini estratte in `documentazione/Immagini set/*/estratte/` e i
dizionari presenti in `source/data_base_cards/Database_*.py`. Una carta è "mancante" se non
esiste un dizionario il cui campo `nome` coincide col nome del file immagine (spazi ↔ underscore).

Per ogni carta creata: `quantita=0`, `rarity="Common"`, `set_espansione=<espansione>`,
`valore_strategico=1`, `quantita_minima_consigliata=1`, `fondamentale=False`. Copiare l'immagine
in `image/<sottocartella>/` (per i Guerrieri la sottocartella è la fazione).

Stato al 2026-08-08. Metodo di verifica gap: `documentazione/Immagini set/*/estratte/*.jpg` vs
chiavi top-level di tutti i `Database_*.py` (script one-off, non salvato nel repo).

**Golgotha e Mortificator: 201/201 carte completate e verificate** (0 immagini ancora prive di
corrispondenza nel DB, verificato con ricalcolo completo del gap + istanziazione di ogni singola
carta nuova via `crea_*_da_database`/`crea_guerriero_da_nome` + `pytest test/` verde). Restano
da fare Set Base (90), Inquisition (30), Warzone (25) — 145 carte, mai categorizzate né lette in
questa sessione, vedi sezione dedicata sotto.

## Legenda stato
- `[ ]` da fare
- `[x]` dizionario creato + immagine copiata

## Golgotha (79 carte) — COMPLETATO

Nota: "Bandito" e "Potere Del Cambiamento" (elencate sotto in Database_Speciale.py) sono in
realtà finite in Database_Arte.py (Arte della Manipolazione) e Database_Oscura_Simmetria.py
(Dono di Ilian) — il testo lo dichiarava esplicitamente, l'icona da sola aveva tratto in
inganno la categorizzazione iniziale. "Tregua" NON è stata ricreata: esisteva già nel DB
(quantita 4, set_espansione "Golgotha") ma con un testo_carta diverso da quanto letto sulla
scansione — probabile discrepanza pre-esistente, non ancora verificata, lasciata per una
sessione futura.

### Database_Guerriero.py (18)
- [x] Chris Jackson (Capitol)
- [x] Scorpioni Del Deserto (Capitol)
- [x] Sergente Carter (Capitol)
- [x] Tiratore Scelto (Capitol)
- [x] Atilla III (Cybertronic)
- [x] Coral Beach (Cybertronic)
- [x] Furia-Guardia Di Elite (Fratellanza)
- [x] Simon L'Inquisitore (Fratellanza)
- [x] Timothy Macguire (Imperiale)
- [x] Shinobi (Mishima)
- [x] Toshiro (Mishima)
- [x] Yuichiro (Mishima)
- [x] Golgotha-Signora Della Simmetria (Oscura Legione, Nefarita di Algeroth)
- [x] L'Ultimo Sacerdote (Oscura Legione, Seguace di Demnogonis)
- [x] Predicatore Del Giorno Del Giudizio (Oscura Legione, Seguace di Muawijhe)
- [x] Pretorian Di Behemoth (Oscura Legione, Seguace di Algeroth)
- [x] Saladino (Oscura Legione, Seguace/Nefarita di Algeroth)
- [x] Sundancer Callistoniano (Oscura Legione, Seguace di Semai)

### Database_Fortificazione.py (3)
- [x] Banca Bauhaus
- [x] Armeria
- [x] Caserma

### Database_Equipaggiamento.py (5)
- [x] Dispositivo Di Disturbo
- [x] Occhiali All'Infra-Rosso
- [x] Armatura Biologica
- [x] Armatura Di Behemoth
- [x] Specchio Di Golgotha

### Database_Missione.py (1)
- [x] Onora L'Imperatore

### Database_Speciale.py (50 — incluse 7 carte Alleanza; Bandito e Potere Del Cambiamento spostate altrove, Tregua già esistente)
- [x] Bauhaus (Alleanza)
- [x] Capitol (Alleanza)
- [x] Cybertronic (Alleanza)
- [x] La Fratellanza (Alleanza)
- [x] Imperiali (Alleanza)
- [x] Mishima (Alleanza)
- [x] L'Oscura Legione (Alleanza)
- [x] Illuminato
- [x] Inquisizione
- [x] Insuccesso Della Simmetria
- [x] Affaticato Dal Combattimento
- [x] Collasso Economico
- [x] Convoglio
- [x] Disperso In Azione
- [x] Eclissi Totale
- [x] Eguaglianza Di Diritti
- [x] Estorsione
- [x] Ferite Infette
- [x] Forzatura
- [x] Inversione Del Momentum
- [x] L'Oro Degli Sciocchi
- [x] Lealta
- [x] Logorio
- [x] Mancanza Di Fede
- [x] Martire
- [x] Missione Di Salvataggio (nome duplicato sullo stesso foglio, 1 sola voce)
- [x] Niente E' Sacro
- [x] Primo Emendamento
- [x] Raddoppio
- [x] Recupero Crediti
- [x] Retribuzione
- [x] Richiamo
- [x] Ripensamento
- [x] Risorse Limitate
- [x] Ritorsione
- [x] Scambi
- [x] Senza Carburante
- [x] Soccorso Estremo
- [x] Surplus
- [x] Sviluppi Ostili
- [x] Tabula Rasa
- [x] Tenuto Al Guinzaglio
- [x] Vantaggio Strategico
- [x] Vicino Ma Non Troppo
- [x] Warzone Fortificata
- [x] Ammutinamento
- [x] Impalato
- [x] Gettale Via!
- [x] Documento Rubato
- [x] Yahoo!

### Database_Arte.py (1)
- [x] Bandito (Arte della Manipolazione)

### Database_Oscura_Simmetria.py (1)
- [x] Potere Del Cambiamento (Dono di Ilian)

## Mortificator (122 carte) — COMPLETATO

### Database_Guerriero.py (10)
- [x] Guardia Di Sicurezza Bauhaus (Bauhaus)
- [x] Wolfe (Bauhaus)
- [x] Jake Kramer (Capitol)
- [x] Crenshaw Il Redentore (Fratellanza, tipo Mortificator)
- [x] Spirito Di Nathaniel (Fratellanza)
- [x] Mercenario (Mercenario)
- [x] Thug (fazione "Generica" — caso senza precedente nel DB, verificare se emergono problemi)
- [x] Erwin Stahler (fazione "Oscura Legione", keyword "Doomtrooper senza legame"+"Eretico")
- [x] Golgotha Scatenato (Oscura Legione, Nefarita di Algeroth)
- [x] Orrore Vesticolare (Oscura Legione, Seguace di tutti gli Apostoli)

### Database_Fortificazione.py (8)
- [x] Il Vaso Di Pandora
- [x] Luna Memorial Hospital
- [x] Club Arkadin
- [x] Piastre Reattive
- [x] Torre Di Guardia
- [x] Laboratorio Per La Replicazione
- [x] La Cittadella Del Golgotha
- [x] Palazzo Stahler

### Database_Equipaggiamento.py (17)
- [x] Autogyro
- [x] Sachs 9000GL
- [x] Nave Scout
- [x] Fiore Di Loto (veleno)
- [x] Gocce Di Incenso (veleno)
- [x] Il Sangue Del Cardinale (veleno)
- [x] Mindslayer (veleno)
- [x] Sogno Di Platino (veleno)
- [x] Spirale Di Morte (veleno)
- [x] Talismano Della Preveggenza (veleno)
- [x] Veleno Nero (veleno)
- [x] Cortina Fumogena
- [x] Emergenza
- [x] Giubbotto Antiproiettile
- [x] Granata Paralizzante
- [x] Missile Terra-Aria
- [x] Proiettili Perforanti

### Database_Missione.py (2)
- [x] Missione Speciale
- [x] Solidarieta (nome senza accento: combacia col file immagine)

### Database_Oscura_Simmetria.py (3)
- [x] Decadenza Morale (Dono di Demnogonis)
- [x] Flusso Della Simmetria (Dono dell'Oscura Simmetria)
- [x] Metti Giu (Dono dell'Oscura Simmetria; nome senza accento: combacia col file immagine)

### Database_Speciale.py (81 — inclusa "Tracollo Economico" dimenticata nel primo giro)
- [x] Tutte le 81 carte (81 nomi unici, 82 copie fisiche: "Amnesia" compare due volte con
  testo identico su fogli diversi). Fatto il 2026-08-08.

### Database_Arte.py (1)
- [x] Ripudio — mal classificata inizialmente come Fortificazione per via dell'icona
  (foglio 04, stessa griglia di Il Vaso Di Pandora/Palazzo Stahler): il testo dichiara invece
  "QUESTO INCANTESIMO PUÒ ESSERE LANCIATO DA UN QUALSIASI GUERRIERO IN GRADO DI LANCIARE
  INCANTESIMI DELL'ARTE" — scoperta solo dal controllo incrociato finale immagini/DB, non
  dalla lettura iniziale dei fogli. Lezione: non fidarsi solo dell'icona, controllare sempre
  l'apertura in maiuscolo del testo_carta per "ARTE DELLA X" / "DONO DI X" / "DONO DELL'X"
  prima di assegnare il file di destinazione.

## Set Base (90 rilevate, 89 realmente mancanti) — 89/89 COMPLETATO

Verificato il 2026-08-10 ricalcolando il gap completo (immagini `estratte/*.jpg` vs chiavi di
tutti i `Database_*.py`, con conversione spazio↔underscore): 0 carte mancanti, a parte il solito
falso positivo "AH_UH-19 Mitraglia Guardiano" (mai stato davvero mancante). `pytest test/` verde.

Nota: "AH_UH-19 Mitraglia Guardiano" era stata segnalata come mancante dal metodo di
confronto automatico ma esisteva già nel DB (l'underscore letterale nel nome traeva in
inganno l'euristica spazio↔underscore) — non è mai stata ricreata, giustamente.

### Completate 2026-08-09/10 (40 carte)
Arte (2): Suggestione, Telepatia Maggiore.
Oscura_Simmetria (6): Morti Animati, Portale Dei Non Morti, Portale Della Verita, Possesso,
Shroud, Tempo Morto.
Guerriero (6): Max Steiner, Murdoch, Pam Afton, Razide, Valerie Duval, Yojimbo.
Missione (10): Traditore Scoperto, Richiamato, Ronin Rinnegato, Scandalo Negli Affari
Interni, Sussurri Di Eresia, Missione Suicida, Smascherare Il Codardo, Schieramento
Oscuro, Squadra Ben Addestrata, Stabilire Un Perimetro Difensivo.
Equipaggiamento (7): Armatura Benedetta, Retine Cibernetiche, Scudo Portatile Potenziato,
Southpaw Imperiale, Spada Dell'Onore Capitol, Spada Violator, T-32 Wolfclaw.
Speciale (9): Agente Infiltrato, Maledetto, Pentimento, Presagi Di Vittoria, Raccomandazione,
Raffica Di Vento, Reputazione, Scudo Corruttore, Terremoto.

Note di modellazione emerse in questo lotto:
- **"Spada Violator"** ha icona Bauhaus ma il testo dichiara "DOOMTROOPER IMPERIALE" —
  verificato riaprendo l'immagine, usata la fazione dichiarata dal testo (Imperiale), non
  quella dell'icona. Stesso errore-tipo già visto su Bandito/Ripudio/Potere Del Cambiamento.
- **`corporazioni_specifiche` in Missione.py accetta solo pattern `"Doomtrooper"` /
  `"Seguace di X"` / `"Eretico"` / `"Mercenario"`**: un nome di fazione semplice
  (`"Bauhaus"`, `"Cybertronic"`, ecc.) è silenziosamente inerte in quel campo — la
  restrizione di fazione reale va messa solo in `fazioni_permesse` (controllato più avanti
  nello stesso metodo). Scoperto da `test_vocabolario_restrizioni.py`, non dalla lettura del
  codice.
- **`restrizioni` in Missione riconosce solo `"Solo Oscura Legione"` e `"Solo Fratellanza"`**
  come restrizioni di fazione — non esistono rami per `"Solo Bauhaus"`, `"Solo Capitol"`,
  `"Solo Cybertronic"`, `"Solo Mishima"` in `regole_associazione.py`: usare `fazioni_permesse`
  da solo per queste corporazioni, senza aggiungere una `restrizioni` decorativa e inerte.
- **Abilità nuove non coperte dal vocabolario di punteggio** (`source/logic/vocabolario_potenza.py`):
  "immune alla cecità" aggiunta come sinonimo di immunità narrow (1.2x, stesso livello di
  "immune alle ferite durante il combattimento"); "considerato una fortificazione" dichiarata
  in `ABILITA_SENZA_PUNTEGGIO` (test/test_vocabolario_abilita.py) perché riclassifica il tipo
  di carta senza un impatto di potenza proprio (il bonus è già nel campo statistiche).

### Completate 2026-08-10, secondo lotto (20 carte)
Guerriero (5): Alakhai Il Furbo, Big Bob Watts, Cairath, Cardinale Dominic, Crenshaw Il
Mortificator.
Missione (4): Assassinio, Caccia Al Nefarita, Distruggi Una Squadra, Distruggi Uno
Schieramento.
Equipaggiamento (3): Bauhaus Great Infurior, CAP 7000P, Death-Lockdrum.
Fortificazione (2): Cittadella Di Demnogonis, Cittadella Di Ilian.
Speciale (6): Carma Negativo, Cavalierato, Corporativo Shenigans, Corrotto Dal Male,
Decisione Disperata, Dono Del Destino.

**Correzione retroattiva al primo lotto** — riaprendo le immagini di questo secondo lotto è
emerso che un'icona ovale blu con fulmine e nastro (vista su Terremoto, Armeria, Agente
Infiltrato) è un simbolo **universale** ("nessuna fazione"), non un'icona di Corporazione. 5
carte del primo lotto erano state etichettate con una fazione dalla vecchia trascrizione
(scritta in una sessione precedente, mai riverificata sull'immagine da chi ha scritto i
dizionari) senza avere in realtà quell'icona sulla carta:
- Maledetto, Presagi Di Vittoria, Raffica Di Vento, Reputazione: `fazioni_permesse` da
  `["Capitol"]` a `[]` (icona universale, confermato riaprendo le 4 immagini).
- Pentimento: da `["Oscura Legione"]` a `[]` (testo non nomina nessuna fazione: "GIOCABILE IN
  OGNI MOMENTO. Tutti gli Eretici in gioco sono scartati.").
- Scudo Portatile Potenziato (Equipaggiamento): `fazioni_permesse` da una lista con le 7
  fazioni Doomtrooper (restrizione introdotta per errore, il testo non ne impone nessuna) a
  `[]`.
- Raccomandazione (Capitol) e Scudo Corruttore (Oscura Legione) restano invariate: verificate,
  la prima ha davvero l'icona/stemma Capitol (aquila e stelle), la seconda ha testo esplicito
  ("GIOCABILE SU UN GUERRIERO DELL'OSCURA LEGIONE").
Lezione: per Speciale/Equipaggiamento **non fidarsi di una categorizzazione di fazione scritta
in una sessione precedente senza riaprire l'immagine** — stessa cautela già nota per icona vs
testo su una singola carta, estesa qui al riuso di note scritte da un'altra sessione. Vedi
l'avviso analogo in `TRASCRIZIONI_CARTE_MANCANTI.md` per le carte ancora da fare.

Altre note di modellazione di questo lotto:
- **"Corrotto Dal Male"**: il testo dichiara "GIOCABILE SU OGNI DOOMTROOPER" — serve una
  `restrizioni: ["Solo Doomtrooper"]` reale (non decorativa, questa frase è nel vocabolario
  riconosciuto di `regole_associazione.py`) altrimenti `test_testo_contro_vincoli.py` segnala lo
  scostamento fra testo e vincolo imposto.
- **Vocabolario abilità Equipaggiamento**: il nome riconosciuto per lo scarto di una carta è
  al singolare, `"scarta carta"`, non `"scarta carte"` — un'abilità chiamata al plurale non
  viene riconosciuta dal punteggio (visto su "Bauhaus Great Infurior").
- **Cittadella Di Demnogonis/Ilian** (Fortificazione, tipo "Cittadella Apostolo"): stesso
  schema di "La Cittadella Del Golgotha" (Mortificator) — `beneficiario: "Corporazione
  Specifica"`, `corporazione_specifica`/`apostolo_specifico` valorizzati, bonus fisso in
  `bonus_armatura` invece che in `modificatori` quando il bonus si applica a un intero gruppo
  di Seguaci (coerente con "Trincea", che usa lo stesso campo per un bonus assegnato a un
  singolo guerriero).

### Completate 2026-08-10, terzo lotto (29 carte) — SET BASE COMPLETATO
Guerriero (6): Ezoghoul, Furia Immacolata, Il Nefarita Di Algeroth, Il Nefarita Di Ilian, Il
Nefarita Di Muawijhe, Lane Chung.
Missione (3): Infiltrazione, Ispirare Le Masse, La Furia Del Clan.
Equipaggiamento (7): Doomlord Imperiale, Falce Di Semai, Gehenna Puker, HMG MK.XIXB Charger,
Il Cannone Automatico Nimrod, Kit Di Demolizione, La Spada Del Clan.
Fortificazione (1): Installazione Militare.
Oscura_Simmetria (4): Getto Di Acido, Invecchiare, Invocare Dolore, Invocare Pazzia.
Arte (1): Esplosione.
Speciale (7): Efficienza Incredibile, Empatia Elementare, Essenza Di Purezza, Essenza Di Virtu,
Impantanato, Ingranaggio Nella Ruota, Ispirazione Divina.

Correzioni alla vecchia trascrizione confermate riaprendo le immagini (icona ovale blu
universale, non Capitol): Gehenna Puker, Impantanato, Infiltrazione, Installazione Militare,
Ispirazione Divina, Kit Di Demolizione → `fazioni_permesse: []`. "La Furia Del Clan"/"La Spada
Del Clan" erano segnate "Imperiale" nella vecchia trascrizione ed erano corrette (icona
roundel Imperiale, non l'aquila Capitol — le due icone si assomigliano a un primo sguardo,
controllate con più attenzione dopo l'errore del lotto precedente). "HMG MK.XIXB Charger" era
segnata "generica" ma l'icona è chiaramente il roundel Imperiale pur non essendo nominata nel
testo: usata l'icona quando il testo tace, come da regola generale.

Altre note di modellazione:
- **Fortificazione "Installazione Militare"**: stesso schema di "Trincea" (tipo "Fortificazione
  Generica", bonus in `bonus_armatura` + `modificatori` per il malus in C, `fazioni_permesse:
  ["Generica"]`). La frase descrittiva "non può iniziare un combattimento Corpo a Corpo" va
  scritta **esattamente** come già presente in `NOTE_DESCRITTIVE`
  (`test/test_vocabolario_restrizioni.py`) — "Non può cominciare un combattimento Corpo a
  Corpo" — non una parafrasi, altrimenti il test la considera una restrizione normativa nuova
  e non riconosciuta.
- **Arte, campo `statistica_target` sui Modificatori**: il validatore
  `Database_Arte.py::valida_database_arte` accetta solo `combattimento`, `sparare`,
  `armatura`, `valore`, `nessuna`, `tutte` — **non** stringhe combinate come "combattimento e
  sparare" (valide invece per Speciale, vocabolario diverso). Una carta che dà bonus a più
  statistiche va modellata con un `effetto` separato per ciascuna statistica (visto su
  "Esplosione", +5 a C e +5 a S: due voci in `effetti`, non una con statistica combinata).
- **"Il Nefarita Di Algeroth/Ilian/Muawijhe"**: la vecchia trascrizione li marcava
  "Personalita", ma il testo_carta non dichiara mai "PERSONALITÀ" (a differenza di es. "Il
  Nefarita Di Ilian" che dice solo "SEGUACE DI ILIAN") — usato `tipo: "Seguace"` fidandosi del
  testo, non della vecchia nota (il flavour text di "Il Nefarita Di Algeroth" parla anche al
  plurale, "questi guerrieri", coerente con un archetipo ripetibile e non un personaggio
  unico).

**Verificato il 2026-08-10**: ricalcolato il gap completo Set Base (confronto immagini
`estratte/*.jpg` vs chiavi `Database_*.py`, con conversione spazio↔underscore) — 0 carte
mancanti a parte il solito falso positivo "AH_UH-19 Mitraglia Guardiano". `pytest test/` verde.

## Inquisition (11) e Warzone (14) — COMPLETATO il 2026-08-09

Ricalcolando il gap reale (stesso metodo di Set Base) le stime iniziali di 30+25 erano per
eccesso: le carte davvero mancanti erano 12 in Inquisition e 16 in Warzone, di cui 3 **falsi
positivi** (nome del file immagine diverso dal nome già presente nel DB per una variante
grammaticale, mai una carta mancante davvero):
- `Muawijhe-Signora_Dei_Sogni.jpg` → già in DB come "Muawijhe-Signore dei Sogni" (Inquisition).
- `Reaver_Trasporta_Truppe.jpg` → già in DB come "Reaver Trasporto Truppe" (Warzone), immagine
  già presente in `image/Equipaggiamento/Reaver_Trasporto_Truppe.jpg`.
- `Technomancer.jpg` → già in DB come "Techno-Mancer" (Warzone), immagine già presente in
  `image/Oscura Legione/Techno-Mancer.jpg`.

Le restanti 11 (Inquisition) + 14 (Warzone) = 25 carte sono state scritte nel DB, immagini
copiate, `pytest test/` verde. Icone di tipo carta identificate per confronto pixel diretto con
carte di riferimento già nel DB (non assunte): chiave dorata = Speciale, aereo/missile = Equipaggiamento,
calice = Reliquia, pianeta con anello = Missione, colonna = Fortificazione, freccia/cartello
colorato = Warzone, X incrociata = Guerriero. Lezioni di modellazione emerse in questo lotto:
- `requisiti_speciali` sulle Reliquie **deve restare sempre vuoto** (`[]`): il campo esiste nel
  codice (`puo_essere_associata_a_guerriero`) ma non è mai stato popolato di proposito, c'è un
  test-sentinella dedicato (`test_requisiti_speciali_delle_reliquie_resta_vuoto`) che lo verifica.
  La condizione "SE SEI UN FAMOSO COLLEZIONISTA" presente nel testo di molte Reliquie non va
  modellata da nessuna parte (l'errata del regolamento l'ha resa obsoleta).
- Il campo `"nome"` di `abilita`/`abilita_speciali`/`poteri` è **vocabolario controllato** letto
  da `source/logic/vocabolario_potenza.py` (confrontato in minuscolo): un nome inventato di
  proposito (anche descrittivo e corretto) non contribuisce al punteggio e fa fallire
  `test_vocabolario_abilita.py`. Riusare le frasi già presenti nel vocabolario quando l'effetto
  corrisponde (es. "Guarisce Guerriero" per una cura, "Aumenta Effetto" per un bonus
  condizionale, "Lancia Arte" per un incantesimo, "Incrementa Azioni" per azioni estra, "Porta
  Rinforzi" per un tutor/ricerca in Collezione, "Assegna Carta" per introdurre una carta gratis).
  Solo se l'effetto è genuinamente un caso a sé (es. un malus per il portatore, o una protezione
  di un'altra carta) va dichiarato in `ABILITA_SENZA_PUNTEGGIO`/`POTERI_SENZA_PUNTEGGIO` in
  `test/test_vocabolario_abilita.py`, con la motivazione scritta.
- `restrizioni_guerriero` su Equipaggiamento non è mai letto da nessun codice di gioco (a
  differenza di Missione): ogni stringa lì è puramente descrittiva e va o dichiarata in
  `NOTE_DESCRITTIVE` (`test/test_vocabolario_restrizioni.py`) o riusare una frase da vocabolario
  controllato già riconosciuta altrove (es. "Solo Comandanti", trovata riguardando "Elmetto
  Comando" come precedente).
- **`python3 test/test_potenza_carte.py` scrive il file di riferimento da sé** internamente
  (`FILE_GOLDEN.write_text(...)`), stampa solo un messaggio di conferma su stdout: **non
  redirigere mai lo stdout su quel file** (`> potenze_golden.json`) — tronca il file scritto
  correttamente e lo sovrascrive parzialmente col solo messaggio di conferma, corrompendo il
  JSON. Lanciare lo script così com'è, senza redirect.

## Note tecniche per chi riprende il lavoro

- **Script di generazione**: `strumenti/creazione_carte/gen_cards.py`, funzione
  `insert_entries(db_key, [(nome, campi_dict), ...])` che serializza ogni dict Python in blocco
  letterale (via `json.dumps` + sostituzione `null/true/false` → `None/True/False`) e lo inserisce
  prima della graffa di chiusura del dizionario top-level indicato in `INSERT_LINE` (da
  aggiornare ad ogni uso, vedi punto sotto). **Corregge da solo la virgola finale mancante** se
  l'ultima voce del file originale non ce l'aveva (era legale essendo l'ultima) — controllare
  comunque con `ast.parse()` dopo ogni inserimento, non fidarsi. I file `batch*.py` con i dati
  delle singole infornate (Guerrieri, Fortificazioni, ecc.) sono rimasti solo nello scratchpad di
  sessione, non nel repo — utili come riferimento di stile ma non riutilizzabili direttamente.
- Riga di inserimento (prima della graffa di chiusura del dizionario top-level) — cambia ad ogni
  inserimento, ricalcolare sempre con: ultima riga `}` da sola prima del primo `def`/`if
  __name__` (`awk '/^def |^if __name__/{print NR; exit}' file.py` poi cercare l'ultima `^}$`
  prima di quella riga). Non fidarsi di un valore fissato in questa nota, cambia ogni volta che
  si inserisce.
- **Il nome della carta (chiave del dict + campo "nome") deve combaciare ESATTAMENTE col nome del
  file immagine** (spazi↔underscore, stesso trattamento degli accenti). Le immagini estratte
  hanno già gli accenti rimossi per convenzione (`Solidarieta.jpg`, non `Solidarietà.jpg`): usare
  la stessa forma senza accento anche nel campo "nome", altrimenti il gioco non trova l'immagine
  a runtime pur avendo la carta nel DB. Verificare con
  `os.path.exists(f"image/<cartella>/{nome.replace(' ','_')}.jpg")` prima di considerare una
  carta completata.
- Vocabolario controllato per `effetti[].tipo_effetto` / `statistica_target` / `bersaglio` /
  `durata` / `timing` (e campi analoghi delle altre classi): NON inventare valori. Verificare la
  distribuzione reale con:
  `grep -ohP '"campo":\s*"\K[^"]*' source/data_base_cards/Database_X.py | sort | uniq -c | sort -rn`
  prima di scrivere. Vedi [[feedback-normalized-fields-cards-db]].
- `durata`/`timing`/`tipo` sono veri `Enum` Python (validati da `from_dict` con `Enum(valore)`):
  un valore fuori enumerazione rompe il caricamento. `bersaglio` in `Speciale` invece NON è
  convertito in enum da `from_dict` (resta stringa libera) — verificato leggendo
  `source/cards/Speciale.py`.
- **`restrizioni`/`restrizioni_guerriero` sono vocabolario controllato** da
  `source/cards/regole_associazione.py::valuta_restrizioni()` (Speciale, Equipaggiamento,
  Fortificazione, Missione, Reliquia, Warzone) — frasi esatte tipo `"Solo Doomtrooper"`, `"Solo
  Doomtrooper o Eretici"`, `"Solo Oscura Legione"`, `"Solo Seguaci di <Apostolo>"`, `"Solo
  Eretici"`, `"Solo Mercenari"`, `"Solo Comandanti"`, `"Solo Nefarita"`, `"Solo Personalita"`
  (quest'ultima aggiunta il 2026-08-08 in `Missione.puo_essere_associata_a`, non esisteva prima).
  Una frase fuori da questo elenco è silenziosamente inerte — se una carta dichiara nel testo un
  vincolo non coperto, o si estende `regole_associazione.py`/il metodo di classe pertinente (come
  fatto per "Solo Personalita"), o si lascia `restrizioni`/`restrizioni_guerriero` vuoto e ci si
  affida solo al testo_carta (scelta più sicura quando il vincolo non è centrale).
- `modificatori_speciali[].guerrieri_avvantaggiati` (Equipaggiamento) richiede che
  `condizione` inizi con `"Uso ristretto: "`, altrimenti `test_selezione.py` segnala doppio
  conteggio del bonus.
- `test_testo_contro_vincoli.py` confronta euristicamente il testo con i vincoli reali: se una
  carta dichiara "X O Y" come alternativa (es. "QUALSIASI DOOMTROOPER O ERETICO") e il vincolo è
  correttamente implementato come OR, il confronto lo segnala comunque come falso scostamento —
  va aggiunto a `FALSI_SCOSTAMENTI` con la motivazione, non è un difetto.
- `ESPANSIONI_NOTE` in `test_testo_contro_vincoli.py` elenca le espansioni "riconosciute": conteneva
  Base/Inquisition/Warzone/Golgotha ma non Mortificator — aggiunta il 2026-08-08.
- Dopo ogni carta aggiunta va rigenerato il riferimento di
  `test/test_potenza_carte.py` (`python3 test/test_potenza_carte.py`, non rediregere lo stdout)
  altrimenti quel test fallisce per ogni nome nuovo.
- Mappatura tipo carta → sottocartella immagine (`source/logic/Creatore_Mazzo.py`,
  `ottieni_percorso_cartella_immagini_sorgente`): Guerriero → `image/<Fazione>/` (creata anche
  `image/Generica/` per guerrieri senza fazione, es. "Thug" — nessun precedente nel DB per
  fazione "Generica" su un guerriero, tenere d'occhio); altri tipi →
  `image/Equipaggiamento`, `image/Arte`, `image/Fortificazioni`, `image/Missioni`,
  `image/Speciali`, `image/Oscura Simmetria`, `image/Reliquie`, `image/Warzone`.

Vedi [[project-estrazione-immagini-rarity]], [[project-lavoro-da-fare]].
