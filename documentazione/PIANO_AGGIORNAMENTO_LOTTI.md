# Piano di sviluppo a lotti — aggiornamento di Mutant-Chronicles-Manager

Fonte: `/home/marco/Sviluppo/WIKI_LLM_DOOMTROOPER/INDICAZIONI_PER_AGGIORNAMENTO_PROGETTO_MUTANT.md`, letta per intero (sezioni 1-8, K1-K150, 5.1.1-5.1.25). Nessun file è stato scritto, né nel progetto né nel wiki. Non ho eseguito la suite di test: ho solo contato i test con `--collect-only`.

## 0. Stato verificato del progetto

- **Commit**: `HEAD` è `2a4bfbc` su `main`, quindi i riferimenti `file:riga` del documento valgono sul codice attuale. Ho controllato a campione questi punti e tornano tutti:
  - `Creatore_Mazzo.py`: `:138`, `:302`, `:456-459`, `:1000-1028`, `:1062`, `:1265`, `:1269-1278`, `:1435-1443`, `:1473`, `:1499`, `:1535-1568`, `:1739`, `:1808-1809`, `:1823-1844`, `:1883`, `:1935`, `:2005-2006`, `:5148`, `:5587`;
  - `cards/Guerriero.py`: `:12-19`, `:115-121`, `:334-366`;
  - `cards/Equipaggiamento.py:192`, `cards/Oscura_Simmetria.py:174-176` e `:202-210`, `cards/Arte.py:188-200`, `cards/regole_associazione.py:156-163`, `cards/Reliquia.py:556-560`;
  - `gui/creatore_gui.py:415-491` e `:515`.
- **Una imprecisione del documento**: `applica_bonus_abilita` è in `vocabolario_potenza.py:34-50`. Le righe `52-82` citate sono la tabella `VOCABOLARIO_GUERRIERO`.
- **Modifiche non committate**, come descritte nel Lotto 0 del documento:
  - 5 immagini cancellate o spostate; 2 immagini non tracciate (`image/Equipaggiamento/Il_Vaso_Di_Pandora.jpg`, `image/Missioni/Yahoo!.jpg`);
  - `Database_Speciale.py` con una riga cambiata (*Riconoscimento* → Inquisition);
  - `.claude/` non tracciata: contiene `settings.local.json` e non va committata.
- **`correzioni_db.json`**: confronto a secco in sola lettura. Tutte le 329 voci hanno `attuale` uguale al valore oggi nel database (0 da saltare al momento). I conteggi per campo e per modulo coincidono con la sezione 4.1.
- **Database**: letterali Python. Variabili: `GUERRIERI_DATABASE`, `CARTE_ARTE_DATABASE`, `DATABASE_EQUIPAGGIAMENTO`, `DATABASE_FORTIFICAZIONI`, `DATABASE_MISSIONI`, `DATABASE_OSCURA_SIMMETRIA`, `DATABASE_RELIQUIE`, `DATABASE_SPECIALI`, `DATABASE_WARZONE`.
- **Scrittura chirurgica già presente**: `source/gui/editor_carte_gui.py` ha uno strato dati basato su `ast` (`_trova_nodo_database`, `_trova_valore`, `_sostituisci_span`, `scrivi_campo_carta`, righe 109-198). Sostituisce solo lo span del valore, ricontrolla la sintassi e si importa senza PySide6 (l'import di Qt è dentro `avvia_interfaccia`). Limitato a `CAMPI_MODIFICABILI`. È la base naturale per lo script di applicazione. [Dopo il Lotto E (14/12/2026): `_sostituisci_span` lavora in byte e conta le righe come `ast` (classe `PosizioniAst`, usata anche da `applica_voci.py`), lettura e scrittura sono in byte, `scrivi_campo_carta` verifica il risultato prima di scrivere e valida il valore (`valida_valore_campo`); `CAMPI_MODIFICABILI` comprende anche `requisiti_espansione`, che in assenza della chiave viene inserita. I numeri di riga sopra sono quelli di prima.]
- **Test**: 1192 raccolti in 13 file. Si eseguono con `.venv/bin/python -m pytest` (vedi `test/README.md`); il marcatore `lento` copre i test che costruiscono mazzi interi.
- **Immagini**: il percorso è derivato dai dati, cioè `image/<fazione>/` per i guerrieri e `nome.replace(' ', '_')` per il file. I punti sono `Creatore_Mazzo.py:4382-4461`, `editor_carte_gui.py:204-236` e gli omologhi in `Creatore_Collezione.py:3688-3766`. Cambiare `fazione` o `nome` nel database senza spostare o rinominare il file fa sparire l'immagine da GUI, esportazioni e PDF.
- **Sul campo `normalizzati`**: nel progetto non esiste un campo con questo nome (`grep` vuoto su `source/`, `test/`, `strumenti/`). Il principio vale per i campi a vocabolario controllato elencati al §6.3: prima di toccarli lo sviluppatore cerca il consumatore con `grep`.

## 1. Regole comuni a tutti i lotti

**Fase A (sola lettura).** Lo sviluppatore:
1. rilegge le righe del catalogo del lotto e, nei dubbi, `wiki/carte/<nome>.md` o l'analisi `wiki/analyses/*-tre-livelli.md`;
2. verifica nel codice e nel database attuali che ogni difetto esista ancora;
3. produce la proposta per l'orchestratore:
   - elenco delle voci dati nel formato `{id, modulo, chiave, campo (percorso a punti), attuale, proposto, motivo}`;
   - elenco delle funzioni da modificare, con il diff previsto a parole;
   - punti di progetto da approvare (campi nuovi, valori nuovi di vocabolario o enum);
   - voci che non tornano;
   - test esistenti che la modifica farà cambiare.

**Fase B (dopo l'approvazione).**
1. Misura «prima» (§6.2).
2. Applicazione:
   - **dati**: script che applica una voce solo se `attuale` coincide e stampa le saltate con il motivo. Non forza mai.
   - **codice**: modifiche alle sole funzioni approvate.
3. Controlli: `strumenti/misure/validate.py`, poi `pytest`.
4. Misura «dopo» e confronto con i valori di verifica del documento.
5. Rigenerazione di `test/dati_test/potenze_golden.json` solo se il cambio di potenza è voluto (`python3 test/test_potenza_carte.py`, senza ridirigere lo stdout). Il diff va riletto: devono cambiare solo le carte attese.
6. Un commit per lotto o sotto-lotto. Nessun push.

**Script di applicazione dei dati** (da proporre all'utente nel Lotto 1, perché aggiunge file al repo).
- Posizione proposta: `strumenti/correzioni/applica_voci.py`, con un file di voci per lotto (`strumenti/correzioni/lotto_NN.json`) committato insieme al lotto come traccia. L'alternativa è tenere script e voci fuori dal repo: decide l'utente.
- Riusa `_trova_nodo_database`, `_trova_valore`, `_sostituisci_span` di `editor_carte_gui.py`, estesi a:
  - percorsi annidati (`stats.valore`, `abilita[2].nome`, `restrizioni.fazioni_permesse`);
  - sostituzione dell'intero letterale di un campo lista (`keywords`, `abilita`);
  - eliminazione o inserimento di una voce intera.
- Garanzie: confronta `attuale` sul valore valutato; riesegue `ast.parse` prima di scrivere; ha una modalità `--a-secco`; stampa applicate, saltate e motivi.
- Lo spostamento di una voce fra due database (K88, K112) non è meccanico: gli schemi sono diversi, quindi la nuova voce va scritta per intero e mostrata all'utente.

**Voce che non torna** (valore attuale diverso, la carta dice altro, la correzione rompe un test): si segnala e si salta. Un test che cambia esito non si corregge alla cieca: si mostra all'utente l'atteso vecchio e quello nuovo.

**Messaggio di commit** (in coda le righe di attribuzione previste dalla sessione che committa):
```
Lotto <N>[<lettera>]: <titolo breve>

Voci: <ID del catalogo coperti, es. K1-K6, K11-K13, F1; 5.1.10>
Applicate: <n> — Saltate: <m> (<ID>: <motivo>; ...)
Verifica: <valori di verifica ottenuti, es. «Hellhound 24 -> 16»>
Test: pytest <passati>/<totali>; falliti preesistenti: <elenco o «nessuno»>
Golden: potenze_golden.json rigenerato (<n> voci) | invariato
Decisioni dell'utente: <riferimenti, es. 7.4 = ...>
```

## 2. Tabella riassuntiva

| Ordine | Lotto | Titolo | Natura | Dipende da | Decisioni §7 | Sotto-lotti | Impegno | Rinviabile |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | Preparazione e misure di partenza | controllo | — | — | — | S | no |
| 2 | 1 | Correzioni meccaniche (329 voci) | dati | 0 | 7.4 solo per 1b | 1a (327), 1b (2 Extra-collection + enum) | M | 1b sì, 1a no |
| 3 | 2 | Guerrieri: dati | dati | 1a | 7.5 per le immagini di F1 e K70; conferma 4.4 per K62 | 2a identità, 2b keyword, 2c abilità e restrizioni, 2d nomi e doppioni | M | no |
| 4 | 3 | Nomi delle abilità e vocabolario | dati + codice piccolo | 2 | — | — | S | no |
| 5 | 4 | Difetti locali della logica | codice | 2 | — (K60 provvisorio non aspetta 7.1) | 4a enum e ordine, 4b Mortificator + K60, 4c espansioni incrementali, 4d proposta 5.1.19 | M | 4d sì |
| 6 | 5 | Carte di supporto: compatibilità | dati + vocabolario | 2, 3 | — | 5a, 5b, 5c | L | no |
| 7 | 8 | Immunità minore e completa | vocabolario + dati | 3 | — | — | M | sì |
| 8 | 6 | Statistiche, effetti, costi, condizioni | dati + campi nuovi | 5 | 7.1 solo per la forma definitiva di K147 | 6a dati con vocabolario esistente, 6b campi nuovi, 6c Missioni e Warzone | L | parzialmente |
| 9 | 7 | Vincoli di composizione e destinatari | codice + campi | 5 | — | 7a restrizioni dei guerrieri, 7b bersaglio, 7c destinatari e requisiti, 7d copie e unicità, 7e Arte senza Fratellanza e Riserva | L | 7e sì |
| 10 | 9 | Affiliazioni e permessi | modello | 7, 8 | **7.2** | 9a doppia icona (ferma), 9b Mercenari e Area separata, 9c permessi, 9d Arte ai compagni, 9e contrasto e conversioni | L | sì |
| 11 | 10 | Abilità di gruppo e sinergie | modello | 9 | FR7 condizionata (7.6) | 10a bersagli e dati, 10b potenza degli effetti sui compagni, 10c combinazioni | L | sì |
| 12 | 11 | Statistiche non intere | modello | — | **7.1** | — | M | sì |
| 13 | 12 | Effetti di gioco non modellati | facoltativo | scelta dell'utente | — | — | non stimabile | sì |
| trasversale | C | Collezioni (`Creatore_Collezione.py`) | codice piccolo | 1a, 1b | 7.4 per C1 | C1 dentro 1b, C2 misura, C3 facoltativo | S | C3 sì |

Note sull'ordine:
- Il Lotto 8 dipende solo dal 3 e può andare prima o dopo 5-7. L'ho messo dopo il 5 perché K33 e K34 toccano gli stessi guerrieri del Lotto 2 e il confronto normalizzato del Lotto 3 gli serve.
- I lotti 4, 5 e 8 non dipendono tra loro. Vanno comunque uno alla volta, perché le misure prima/dopo si sovrappongono.

## 3. Decisioni aperte della sezione 7

Nessuna è decisa qui. Per ognuna: la domanda pronta, chi si ferma, chi procede.

**7.1 — Formato di C/S/A/V non interi («?», «×2», «+N», «—»).**
- Domanda: «Come vuoi rappresentare nel database le statistiche non intere?»
  - (a) Resta l'intero e si aggiunge un campo parallelo con simbolo stampato e significato.
  - (b) Il campo della statistica accetta anche una stringa («?», «x2», «+2», «—») e la classe `Statistiche` la interpreta.
  - (c) Oggetto strutturato `{simbolo, valore, significato}`.
- Seconda domanda: come le tratta la logica?
  - «?» del *Mercenario*: escluso dalla formula, V stimato, o altro;
  - «—» dei Non-Combattenti: potenza dagli effetti, o esclusione dalla graduatoria per potenza;
  - «×2» e «+N» delle Warzone.
- Si ferma: Lotto 11 per intero. Restano provvisorie le voci K60 (Lotto 4b), K147 (Lotto 6), «—» di K68 e di *Colding*/*Romanov* (4.5).
- Procedono: tutti gli altri lotti.

**7.2 — Icone doppie (*Erwin Stahler*; di riflesso *Nick Michaels*).**
- Domanda: «Come rappresentare un guerriero con più affiliazioni?»
  - (a) `fazione` diventa una lista.
  - (b) `fazione` resta singola e si aggiunge un campo di affiliazioni aggiuntive.
  - (c) Si usano keyword o abilità («considerato …») lette da `valuta_restrizioni`.
- Seconda domanda: chi sceglie l'area d'ingresso (Squadra o Schieramento) e con quale criterio.
- Si ferma: Lotto 9a (F2, K61, 5.1.5).
- Dipendono probabilmente dallo stesso modello: Mercenari Ex- come guerrieri della Corporazione (C4), *Tecnico VAC* (CY3b), *Armatura del Vero Assassino* (R1b).
- A mio giudizio possono procedere 9c (Doni di ogni Apostolo), 9d (Arte ai compagni), 9e (contrasto), l'Area separata di 9b e l'attributo «Mercenario» di K123. Il documento però lega tutto il Lotto 9 alla 7.2: l'orchestratore chieda conferma all'utente.
- Lotto 10: aspetta il 9, secondo il documento.
- Procedono: lotti 0-8, 11, 12.

**7.3 — Le 20 voci non trovate sui fogli di set (4 Arti e 16 Speciali).**
- Domanda: «Le elimino o le tengo?»
  - (a) Eliminarle.
  - (b) Tenerle come sono, fuori da collezioni e mazzi finché hanno un set non valido.
  - (c) Tenerle marcate come «non verificate».
- *Tregua* è un caso a parte: esiste, ma con testo diverso e senza foto. Resta rinviata.
- Non ferma nessun lotto. Se la risposta è (a) nasce un sotto-lotto di pulizia da agganciare al 5b.
- Elenchi sentinella da aggiornare in quel caso: `VINCOLI_NON_IMPOSTI` e `test_le_carte_fuori_espansione_restano_note` in `test/test_testo_contro_vincoli.py` (citano *Intimidazione* e *Promozione Sul Campo*).
- K62 (seconda voce *Medico Da Campo* in `Database_Speciale`) chiede una conferma a parte, nel Lotto 2d.

**7.4 — Nome del membro «Extra-collection» nell'enum `Rarity`.**
- Domanda: «Che nome do al nuovo membro di `Rarity` (`source/cards/Guerriero.py:115-121`) e che stringa di valore?»
  - (a) `EXTRA_COLLECTION = "Extra-collection"`, la stringa già usata in `correzioni_db.json`.
  - (b) Un altro nome o valore: lo script tradurrà il `proposto` delle 2 voci.
- Seconda domanda: «Dove lo colloco nella graduatoria `rarità_priorità` di `Creatore_Collezione.py:540` (statistica "carta più rara")? Oggi non conosce nemmeno Promo.»
- Si ferma: solo 1b (2 voci: *Golgotha*, *Agente Speciale Wolfe*) e C1.
- Procedono: 1a e tutti gli altri lotti.

**7.5 — Spostamento delle immagini e nomi dei file (4.6).**
- Domanda 1: «Sposto `image/Cybertronic/Valerie_Duval.jpg` in `image/Bauhaus/` nello stesso commit che corregge la fazione (F1)?» Il codice cerca l'immagine nella cartella della fazione: senza lo spostamento non la trova più.
- Domanda 2: «Rinomino i file con il nome stampato?» I casi:
  - *Pistola Coaugulante*, *Reaver Trasporta Truppe*, *Lotta Fratricida*;
  - `Nefarita_di_Demnogonis.jpg` e `Nefarita_di_Semai.jpg` → `Il_Nefarita_Di_…`, legati al cambio di nome K70.
- Si fermano: solo le parti «immagine» di F1 e K70 nel Lotto 2. Le opzioni sono:
  - dato e file nello stesso commit;
  - solo il dato, accettando l'immagine mancante;
  - rinviare F1 e K70.
- Procede: il resto del Lotto 2 e tutti gli altri.

**7.6 — Quesiti di regole.** Non ferma nessun lotto. La sola voce condizionata è FR7 (*Cardinale Dominic*, Lotto 10), che è descrittiva e senza moltiplicatore. Domanda di cortesia: «Hai verificato sul regolamento cartaceo se la Squadra può attaccare il proprio Schieramento?»

**7.7 — Regole della casa nel codice.** È già decisa dall'utente il 12/12/2026. Ripartizione:
- Lotto 2: CY1.
- Lotto 5: E7a, F1a/R4c.
- Lotto 6: E7a, E2b, O5b, F3b, F3d, R2c.
- Lotto 7: S2, G3a, I1b, OL10a, E3b, E5b, E6b, M4, S1, OL6d.
- Lotto 8: B2.
- Lotto 9: C4, B1a, R1b, CY3b, FR2, FR5c, OL5c, O3b.
- Lotto 10: E7a, CY1, OL9, MI4b, R3a, R3b, G3c, I2b, FR7.
- Al tavolo, eventualmente Lotto 12: E4b, O2b, C8, B3, MI5a.

### Altre scelte da sottoporre all'utente (fuori dalla sezione 7)

- **Lotto 0**: committare ora le modifiche pendenti? E come trattare `.claude/` (per esempio aggiungerla a `.gitignore`)?
- **Lotto 1**: dove vivono script e file di voci (nel repo, in `strumenti/correzioni/`, o fuori).
- **Lotto 2**: regola unica K5; conferma K62.
- **Lotto 3**: cercare il nome in tutti i tipi di attivazione, oppure correggere il `tipo` nel database (5.1.15).
- **Lotto 4**:
  - forma provvisoria di K60 (escludere V 0 dalla formula o V stimato);
  - 5.1.19, da proporre e non da correggere; [Superato il 13/12/2026: l'utente conferma che è un difetto da correggere; il 4f richiede Fase A con misura dell'impatto, vedi «Aggiornamenti in corso d'opera», decisione 9. Chiuso il 14/12/2026 dal Lotto 4f.]
  - GUI delle espansioni: scelta multipla che mostra le effettive, oppure scelta singola della più alta;
  - requisito d'espansione di *Golgotha* come dato della carta (campo nuovo) o come regola nel codice.
- **Lotto 5**: valori nuovi di vocabolario (elenco nel lotto); come escludere *Grande Stratega* e *Famoso Collezionista* (K111).
- **Lotto 6**: campo «costo»; campo «condizione»; estensione del prefisso «ristretto:».
- **Lotto 7**:
  - campo bersaglio proprio/avversario; campo limite di copie; campo requisiti di partita; destinatario non guerriero;
  - Riserva di 25 carte (5.1.11);
  - legami fra carte;
  - Arte senza Fratellanza: è in conflitto con una scelta esplicita documentata nel codice (vedi Lotto 7e).
- **Lotto 8**: nomi dei due valori di vocabolario e i due moltiplicatori.
- **Lotto 9**: attributo «Mercenario»; attributo «Area separata»; forma dei permessi concessi.
- **Lotto 10**: modello degli effetti sui compagni.
- **Lotto C3**: la generazione delle collezioni deve rispettare la rarità?

## 4. Lotti in dettaglio

### Lotto 0 — Preparazione (S)

1. **Obiettivo**: stato pulito e misure di partenza. Voci: Lotto 0 del documento, 4.6.
2. **Prerequisiti**: nessuno.
3. **Interventi**:
   - **Fase A**: `git status`, elenco delle modifiche pendenti. Verifica dell'effetto degli spostamenti delle immagini:
     - `image/Missioni/Yahoo!.jpg` con la voce ancora in `DATABASE_SPECIALI` → il codice cerca in `image/Speciali/` e non la trova;
     - `Il_Vaso_Di_Pandora.jpg` con la voce ancora in `DATABASE_FORTIFICAZIONI` → stessa cosa.
   - **Domanda all'utente**:
     - (a) committare tutto ora, accettando le due immagini non trovate fino al Lotto 5;
     - (b) committare ora cancellazioni e *Riconoscimento*, e tenere i due spostamenti per il commit di K88/K112;
     - (c) anticipare K88 e K112 subito dopo il Lotto 1.
   - **Test di partenza**: `.venv/bin/python -m pytest` (con `QT_QPA_PLATFORM=offscreen` se serve). Annotare totali ed eventuali fallimenti preesistenti.
   - **Misure di partenza fuori dal repo**: in una cartella concordata (per esempio `~/Sviluppo/_misure_mutant/partenza/`; `out/` è ignorata da git ma è dentro l'albero). Contenuto:
     - potenza di ogni carta dei 9 tipi;
     - compatibilità carta × tutti i 187 guerrieri (conteggio ed elenco);
     - misure aggregate dei mazzi (`fascia1.py`, `redistrib.py`, `punteggi.py`, `compat.py`).
   - Il seme (`random.seed`) si fissa nello script di confronto, mai in `Creatore_Mazzo.py`.
   - Gli strumenti presenti non coprono tutto: `potenze.py` copre 4 tipi, `punteggi.py` 3, `compat.py` un campione di guerrieri. Serve uno script di istantanea completa: da proporre se aggiungerlo a `strumenti/misure/` (va committato) o tenerlo fuori dal repo.
4. **Verifica**: file di partenza presenti; elenco dei test falliti preesistenti consegnato all'orchestratore.
5. **Rischi**: `strumenti/misure/README.md` avverte che dopo una correzione il flusso casuale diverge anche a parità di seme. I confronti sui mazzi vanno fatti su proprietà aggregate, non carta per carta.
6. **Commit**: `Lotto 0: preparazione (immagini doppie rimosse, Riconoscimento -> Inquisition)`, solo per ciò che l'utente approva.

### Lotto 1 — Correzioni meccaniche del database (M)

1. **Obiettivo**: applicare le 329 voci di `wiki/_lavoro/confronto_db/correzioni_db.json` (183 `rarity`, 126 `testo_carta`, 20 `set_espansione`). Comprende i testi di K19, K27, K90, K99, K110, K119.
2. **Prerequisiti**: Lotto 0.
   - **1a**: 327 voci, nessuna decisione.
   - **1b**: 2 voci Extra-collection + membro dell'enum. Aspetta la 7.4.
3. **Interventi**:
   - **Script** (vedi §1): legge il JSON del wiki in sola lettura, per percorso assoluto.
   - **1b, codice**:
     - nuovo membro in `Rarity` (`source/cards/Guerriero.py:115-121`);
     - `grep -rn "Rarity\|rarity"` su `source/` per ogni lettore: i `from_dict` delle 9 classi fanno `Rarity(data["rarity"])` (es. `cards/Reliquia.py:554`); le funzioni `get_*_per_rarity` dei `Database_*.py`; `StatisticheCollezione.per_rarity` (`Creatore_Collezione.py:169-259`, generico sulla stringa); `rarità_priorità` (`:540`); le due GUI (`visualizzatore_collezione.py:532`, `visualizzatore_mazzo.py:576`, sola visualizzazione); `editor_carte_gui.py`.
     - Regola dell'utente: la rarità non entra in `filtra_carte_per_espansioni` né in altri filtri. La Fase A controlla che nessun punto del mazzo filtri per rarità.
4. **Verifica**:
   - 329 applicate, oppure elenco delle saltate con motivo;
   - `strumenti/misure/validate.py` senza fallimenti;
   - `test_integrita_database.py` e `test_testo_contro_vincoli.py` verdi;
   - statistiche per rarità prima/dopo (misura C2);
   - **test nuovo per 1b**: *Golgotha* e *Agente Speciale Wolfe* restano fra le carte disponibili di un mazzo con il Set base, identiche prima e dopo il cambio di rarità. Va scritto sul filtro, perché dal Lotto 4c *Golgotha* richiederà Inquisition e l'aspettativa andrà aggiornata lì.
5. **Rischi**:
   - Un `testo_carta` cambiato può far emergere scostamenti in `test_nessuno_scostamento_nuovo_fra_testo_e_vincoli` (testi che cambiano la regola: *Membro del Clan*, *Supporto Tattico*, *Comandante di Reparto*, *Hellhound*, *Invulnerabile*). Vanno segnalati uno per uno; spesso il vincolo arriva nei lotti 2 e 5-7. Non allungare `VINCOLI_NON_IMPOSTI` senza approvazione.
   - Le 20 voci `set_espansione` cambiano le carte disponibili per espansione in collezioni e mazzi.
   - Il valore di stringa «Extra-collection» deve coincidere fra enum e database, altrimenti `from_dict` fallisce e la carta sparisce in silenzio (lo intercetta `validate.py`).
6. **Commit**: `Lotto 1a: correzioni meccaniche del database (327 voci: rarity, testo_carta, set_espansione)`; `Lotto 1b: rarità Extra-collection (enum Rarity, Golgotha, Agente Speciale Wolfe)`.

### Lotto 2 — Guerrieri: dati (M)

1. **Obiettivo**: correggere fazione, tipo, keyword, restrizioni, abilità sbagliate o doppie, nomi e doppioni. Voci per sotto-lotto:
   - **2a identità**: F1; K45, K46.
   - **2b keyword**: K1-K6, K11-K13, K15, K24, K25, K29, K37, K50, K58, K77; la parte keyword di K14, K21, K26, K27, K28, K35, K36, K39, K47, K49, K52, K64, K68, K71, K80, K124.
   - **2c restrizioni e abilità**: K33, K34 («Carte delle Arti non Assegnabili»); K17, K22, K32, K69, K71, K90; immunità non dovuta a *Furia Immacolata* e *Cairath* (K66, K124).
   - **2d nomi e doppioni**: K70, K62.
2. **Prerequisiti**: Lotto 1a (i testi corretti sono la base). Decisione 7.5 per le immagini di F1 e K70. Conferma dell'utente per K62 (4.4).
3. **File**: `source/data_base_cards/Database_Guerriero.py`; `Database_Speciale.py` (K62); `Database_Equipaggiamento.py` (K90, *Hellhound*). Solo dati, tramite lo script.
   - Prima di aggiungere una keyword, `grep` di chi la legge:
     - `cards/regole_associazione.py`: «Eretico», «Mercenario», «Comandante», «Nefarita», «Necromutante», «Personalita», «Seguace di …»;
     - `cards/Oscura_Simmetria.py:202-210`;
     - `Creatore_Mazzo.py:1550`, `:1564-1568`, e `estrai_apostolo_da_keywords` (`:3556`);
     - `vale_come_doomtrooper` in `cards/Guerriero.py`.
   - Attenzioni:
     - «Comandante» ad *Aiuto di Campo* (K6) attiva subito gli Equipaggiamenti «Solo Comandanti»: effetto voluto, da misurare.
     - «Apostolo» al posto di «Seguace di <sé stesso>» (K68) toglie ai cinque Apostoli i Doni del proprio Apostolo: da mostrare nella proposta.
     - K46 (tipo «Personalita» ai due *Crenshaw*) lascia morto il ramo `TipoGuerriero.MORTIFICATOR` di `Guerriero.puo_attaccare` fino al Lotto 4b. È innocuo: il mazzo non lo chiama.
4. **Verifica** (valori del documento):
   - *Valerie Duval* compatibile con le 15 carte Bauhaus di F1 e non con le 7 Cybertronic;
   - *L'Inquisitore Massimo* compatibile con *Quindici Minuti di Fama*, *Addestramento Speciale*, *Formazione Serrata*, *Saccheggio e Devastazione*;
   - *Il Nefarita di Semai* 5,39 (golden attuale: 7,007); *Hellhound* 16 (golden: 24,0);
   - *Shugo* senza ×1,95; *Capitano Cybertronic* senza ×2,73.
   - **Test nuovo** (per esempio `test/test_keyword_di_gruppo.py`): per ogni gruppo di K1-K150 una tabella gruppo → carte attese, con la keyword presente su tutte. *Cacciatore Oscuro* non deve avere «Cacciatore» (CY1).
   - Golden rigenerato; il diff deve toccare solo i guerrieri di K17, K22, K32, K66, K69, K71 e l'*Hellhound*.
5. **Rischi**:
   - **K70** cambia la chiave e il nome di due voci. Riferimenti per nome da aggiornare: `test/test_vincoli_per_carta.py:546-547`, `strumenti/misure/compat.py:18`, eventuali `guerrieri_avvantaggiati` (cercare con `grep`), le chiavi del golden, i file immagine (7.5).
   - **F1**: immagine (7.5).
   - **K5**: proporre all'utente la regola unica (titolo e «considerato» danno entrambi la keyword) prima di applicarla a *Free Marine*, *Sea Lion*, *Fanteria*, *Ranger Venusiano*, *Etoiles Mortant*.
   - **K21**: togliere «Seguace di Bauhaus» può toccare `test_le_keyword_composte_del_database_hanno_sempre_il_complemento` in `test_selezione.py`.
   - **K62**: controllare che nessun test o strumento usi la Speciale *Medico Da Campo*.
   - Le nuove keyword restano senza effetto finché le restrizioni non le leggono (lotti 5, 7, 10): dichiararlo nel rapporto.
6. **Commit**: `Lotto 2a: guerrieri, fazione e tipo (F1, K45, K46)`; `Lotto 2b: guerrieri, keyword di gruppo e di ruolo (K1-K6, ...)`; `Lotto 2c: ...`; `Lotto 2d: ...`. In alternativa un solo `Lotto 2: guerrieri, dati` se l'utente preferisce.

### Lotto 3 — Nomi delle abilità e vocabolario (S)

1. **Obiettivo**: i nomi delle abilità coincidono con il vocabolario e il confronto è robusto. Voci: K7, K8, K9, K16, K31, K43, K44, K49, K54, K62 («Guarisce guerriero ferito»), nomi «Immunita» di K51-K53; codice 5.1.10 e 5.1.15.
2. **Prerequisiti**: Lotto 2.
3. **File**:
   - `source/logic/vocabolario_potenza.py`: `applica_bonus_abilita` (`:34-50`) con una normalizzazione unica (minuscole, spazi multipli, «di attacco»/«d'attacco»), applicata sia alla tabella sia al nome in ingresso.
   - Chiamanti in `Creatore_Mazzo.py`: `calcola_potenza_guerriero` (`:463-466`), `calcola_potenza_equipaggiamento` (`:586`), `_fortificazione` (`:650`), `_reliquia` (`:739`), `_warzone` (`:784`).
   - Dati: `Database_Guerriero.py`; per 5.1.15 `Database_Equipaggiamento.py` (23 abilità con tipo sbagliato) e `Database_Reliquia.py` (*Il Falcone dei Pellegrini*, K144).
   - **Da proporre**: per 5.1.15 scegliere fra correggere il `tipo` nel database (puntuale e verificabile) e cercare il nome in tutti i tipi (più largo, può attivare moltiplicatori non previsti: misurare con il diff del golden).
4. **Verifica**:
   - *Mortificator* ×1,2 (era ×1,0);
   - *Jito* e *Aiuto di Campo* con lo stesso moltiplicatore (oggi ×1,69 e ×1,3);
   - *Colding*, *Romanov*, *Il Diciannovesimo Executive* con il moltiplicatore di «converte azioni in azioni d'attacco»;
   - `test_vocabolario_abilita.py` esteso a `VOCABOLARIO_GUERRIERO` su tutti i guerrieri (oggi copre solo Equipaggiamento e Reliquia), con un elenco «senza punteggio» motivato, come `ABILITA_SENZA_PUNTEGGIO`;
   - `test_nessuna_stringa_del_vocabolario_porta_maiuscole` resta verde.
5. **Rischi**:
   - L'estensione del test farà emergere molte abilità dei guerrieri fuori vocabolario (K14, K30, K40, K42, …), che sono dei lotti 8-10. Vanno messe nell'elenco sentinella con la causa «Lotto N», senza inventare moltiplicatori.
   - I nomi «Immunita» di K51-K53 cambiano solo forma: il contenuto è del Lotto 8.
6. **Commit**: `Lotto 3: nomi delle abilità e confronto normalizzato del vocabolario (K7-K9, K16, K31, K43, K44, K49, K54; 5.1.10, 5.1.15)`.

### Lotto 4 — Difetti locali della logica (M)

1. **Obiettivo e voci**:
   - **4a**: 5.1.1, 5.1.18, 5.1.14, commento di `DISTRIBUZIONE_BASE` (5.1.22).
   - **4b**: 5.1.13, K60 provvisorio.
   - **4c**: 5.1.25 (espansioni incrementali e carta *Golgotha*).
   - **4d**: 5.1.19, solo proposta. [Superato il 13/12/2026: l'utente conferma che è un difetto da correggere; il 4f richiede Fase A con misura dell'impatto, vedi «Aggiornamenti in corso d'opera», decisione 9. Chiuso il 14/12/2026 dal Lotto 4f.]
2. **Prerequisiti**: Lotto 2 (tipo e keyword «Mortificator», K45, K46).
3. **File e funzioni**:
   - **5.1.1** — `Creatore_Mazzo.py:1265` (`seleziona_guerrieri`) e `:1473` (`seleziona_carte_supporto`): confrontare con `TipoGuerriero.PERSONALITA`. «Nefarita» non è un valore dell'enum: proporre il confronto sulla keyword «Nefarita», come fa `valuta_restrizioni`.
   - **5.1.18** — `Creatore_Mazzo.py:1499`: confrontare `f.value`, oppure convertire `orientamento_doomtrooper` in enum all'ingresso (la GUI passa stringhe, `creatore_gui.py:515`).
   - **5.1.14** — `cards/Equipaggiamento.py:192-199`, `modifica_principale_effettuata`: controllare prima l'Armatura e il caso C = S = 0. In Fase A cercare con `grep` i chiamanti e il metodo analogo delle Speciali.
   - **5.1.22** — `Creatore_Mazzo.py:138`: solo il commento.
   - **5.1.13** — `cards/Guerriero.py:334-366`, `puo_attaccare`: riordinare i rami e usare la keyword «Mortificator» (`ha_keyword`).
   - **K60** — `Creatore_Mazzo.py:456-459`: proporre la forma provvisoria. In Fase A elencare tutti i guerrieri con V 0.
   - **5.1.25**:
     - una sola funzione che dall'espansione più alta ricava l'elenco effettivo nell'ordine dell'enum `Set_Espansione` (`cards/Guerriero.py:12-19`);
     - chiamata all'ingresso di `crea_mazzo_da_gioco` (`:1883`), così la ricevono `calcola_distribuzione_carte` (`:1831-1844`), `tipi_ammessi` (`:2005-2006`) e i due filtri (`:1072`, `:1409`);
     - controllare le altre vie: `Manager_Gioco.py:272`, i menu `:5148` e `:5587`, i test e `strumenti/misure/*` che chiamano `seleziona_guerrieri` e `seleziona_carte_supporto` direttamente. Proporre se normalizzare anche dentro `filtra_carte_per_espansioni` (idempotente);
     - da precisare con l'utente: lista vuota (oggi «tutte le carte»); carte con set fuori enum; *Apocalypse* dopo Golgotha;
     - *Golgotha*: requisito d'espansione come dato della carta. È un campo nuovo, da proporre: tocca `Guerriero.to_dict`/`from_dict` (`:556-660`) ed eventualmente l'editor;
     - GUI `source/gui/creatore_gui.py:415-491`: scelta multipla che mostra le effettive, o scelta singola (PySide6). La GUI delle collezioni (`:282-322`) non cambia.
   - **5.1.19**: solo una relazione dei rami che non leggono `valore_strategico` e `fondamentale` (`:1447-1451`, `:1484`, `:1535-1566`, ramo Fratellanza ×400). Non si scrive finché l'utente non conferma che è un difetto. [Superato il 13/12/2026: l'utente conferma che è un difetto da correggere; il 4f richiede Fase A con misura dell'impatto, vedi «Aggiornamenti in corso d'opera», decisione 9. Chiuso il 14/12/2026 dal Lotto 4f.]
4. **Verifica**:
   - *Avamposto di Marte* con orientamento Capitol ×14, punteggio 61,99 (oggi ×5,6 e 24,8);
   - il +50% «Solo Personalita» scatta; l'euristica delle copie distingue le Personalità;
   - un *Golden Lion* non può attaccare *Crenshaw il Mortificator*, un Mortificator può attaccare un *Golden Lion*;
   - il *Mercenario* non ha più potenza 67,5;
   - `["Warzone"]` → carte di Base, Inquisition e Warzone, con posti per Reliquie e Warzone;
   - `["Mortificator"]` → mancano solo le carte di Golgotha;
   - `["Base"]` → la carta *Golgotha* non entra; `["Inquisition"]` → sì.
   - **Test nuovi**: funzione delle espansioni effettive (tabella della sezione 2); `puo_attaccare`; confronto con l'enum; estensione di `test_creatore_gui.py` se cambia la GUI. Aggiornare l'aspettativa del test 1b su *Golgotha*.
5. **Rischi**:
   - 5.1.18 è il cambio di maggiore impatto sui mazzi: ×10 al posto di ×4 per tutte le carte della fazione orientata, e *Foresta di Shinrikyo* a ×1000. Va misurato con `fascia1.py`, `redistrib.py`, `punteggi.py` e mostrato all'utente. Possono cambiare esito i test di graduatoria in `test_selezione.py` (`test_la_sinergia_fa_salire_la_carta_in_classifica`).
   - 5.1.1 cambia il consumo del generatore casuale: confronti solo aggregati.
   - 5.1.25 cambia il significato del parametro per `strumenti/misure/fascia1.py`, che misura il «rispetto dell'espansione» con `['Base']`: resta valido per Base, da rivedere per le altre.
6. **Commit**: `Lotto 4a: confronti con gli enum e categoria armatura (5.1.1, 5.1.18, 5.1.14, 5.1.22)`; `Lotto 4b: regola d'attacco dei Mortificator e Mercenario provvisorio (5.1.13, K60)`; `Lotto 4c: espansioni incrementali e requisito di Golgotha (5.1.25)`.

### Lotto 5 — Carte di supporto: compatibilità (L)

Principio (5.1.7): `fazioni_permesse` riguarda solo il proprio guerriero; l'icona di una carta non guerriero non limita chi la usa. Le soglie di V si leggono sul V stampato (E7a, già coerente con `regole_associazione.py:156-163`, che legge `guerriero.stats.valore`).

1. **Voci**:
   - **5a Equipaggiamenti e Reliquie**: K59, K80-K88, K92, K140, K141, K142.
   - **5b Speciali, Arti, Oscura Simmetria**: K94-K101, K111, K112, K113, K114, K115, K120, K125, K126, K130.
   - **5c Fortificazioni, Missioni, Warzone**: K132-K138, K145, K149, K150; Cittadelle degli Apostoli nello Schieramento (F1a/R4c).
2. **Prerequisiti**: Lotti 2 (keyword «Mortificator», «Tutore», «Arcangelo», «Membro del Clan») e 3.
3. **File**:
   - **Dati**: `Database_Equipaggiamento.py`, `Database_Reliquia.py`, `Database_Fortificazione.py`, `Database_Speciale.py`, `Database_Arte.py`, `Database_Oscura_Simmetria.py`, `Database_Missione.py`, `Database_Warzone.py`.
   - **Codice / vocabolario — valori nuovi da proporre prima di scrivere**:
     - `cards/regole_associazione.py`, `valuta_restrizioni`:
       - «Solo Tutori», restrizione per i Mortificator, «Solo Arcangeli» (*Icarus*), restrizione sui Membri del Clan (K137). Proporre una forma generica «Solo <keyword>» invece di un ramo per gruppo;
       - «Assegnabile a guerrieri con V >= N» (K140);
       - «Non utilizzabile su membri <fazione>» (K96);
       - restrizione per nome sul *Cardinale Dominic* (K137).
     - `cards/Oscura_Simmetria.py`, `puo_essere_associata_a_guerriero`: «Non può essere concesso a un Eretico» (K125).
     - `cards/Arte.py:188-200`: disciplina «Qualsiasi» (nuovo valore di `DisciplinaArte`, K115).
     - `cards/Reliquia.py:556-560`: accettare «Solo Doomtrooper» senza l'errore stampato (K141).
     - K111: come escludere *Grande Stratega* e *Famoso Collezionista* dalla costruzione (campo sulla carta o elenco nel codice).
   - **Spostamenti di voci**: K88 (*Il Vaso di Pandora* → `DATABASE_EQUIPAGGIAMENTO`) e K112 (*Yahoo!* → `DATABASE_MISSIONI`). Voce nuova scritta per intero e mostrata all'utente, insieme agli spostamenti delle immagini del Lotto 0. K92: togliere il doppione *Pistola Coagulante*.
4. **Verifica**:
   - **5a**:
     - i 9 Equipaggiamenti dei Mortificator con i soli 4 Mortificator (oggi 187);
     - *Combat Coordinator* 1 (oggi 66); *Lanciafiamme Tormentor* 24 (oggi 66);
     - *Armatura Benedetta* e i cinque di K84 126 (oggi 21 e 120);
     - *Liber Ereticus* con gli 11 della Fratellanza con V ≥ 6;
     - *Armatura del Vero Assassino* 126.
   - **5b**:
     - le 18 Speciali di K94 e *Corrotto dal Male* con 126;
     - *Maestro Corrotto* entra in un mazzo dell'Oscura Legione con Eretici;
     - *Nicholai* lancia *Fantasma*;
     - *Ripudio* lanciabile da chiunque lanci l'Arte;
     - *Flusso della Simmetria* e *Metti Giù* non compatibili con i 13 Eretici.
   - **5c**:
     - *Assedio alla Cittadella* e *Offesa al Cardinale* nel mazzo dell'Oscura Legione;
     - *Portale del Grande Conquistatore* ×14 con orientamento Algeroth;
     - *Phobos & Deimos* con orientamento Semai 699,93 (oggi 49,99);
     - *Linea Difensiva McCraig* per tutte le fazioni dei Doomtrooper.
   - **Test**: per ogni valore nuovo il caso positivo e quello negativo in `test_restrizioni_associazione.py` (principio di `test/README.md`); aggiornare `RESTRIZIONI_IGNORATE`, `NOTE_DESCRITTIVE`, `RIDONDANTI` in `test_vocabolario_restrizioni.py` (i test sentinella falliscono apposta quando un difetto è corretto); test per carta in `test_vincoli_per_carta.py`.
5. **Rischi**:
   - Test esistenti che fissano il comportamento attuale (mostrare all'utente atteso vecchio e nuovo):
     - `test_nato_fortunato_esclude_la_fratellanza` (K94: entrano i Cultisti);
     - `test_le_missioni_di_corporazione_ammettono_solo_quella_fazione` (K136, se le due Missioni sono nei parametri);
     - `test_portale_del_grande_conquistatore_vuole_un_nefarita_seguace_di_algeroth` (K138);
     - `FALSI_SCOSTAMENTI` cita `("Speciale", "Yahoo!", …)` (K112);
     - `test_requisiti_speciali_delle_reliquie_resta_vuoto` (K142);
     - `test_ogni_carta_ha_almeno_un_destinatario`.
   - **K101** (*Maestro Corrotto*): togliere «Abilita l'Arte» o introdurre un'eccezione in `:1435-1443` è una scelta legata alla 5.1.21 (Lotto 7e). Proporre, non decidere.
   - **Hellblaster e Combat Coordinator [Inquisition]** (aperta dalla revisione del 4f): *Hellblaster* è «associabile a qualsiasi Veicolo dell'Oscura Legione» e *Combat Coordinator* «assegnabile a un Tutore»; nel codice sono compatibili con Necromutante, Legionario di Semai e Tutore, e la restrizione «Tutore» è ignorata (`test_vocabolario_restrizioni.py:163`). Dal 4f entrano in 200 mazzi su 400 (tutti quelli OL), *Combat Coordinator* con un Tutore solo in 12. Da proporre: «Tutore» per nome e «Veicolo dell'Oscura Legione» (verificare quali guerrieri OL sono Veicoli) in Fase A.
   - **K59** dipende dalla keyword «Mortificator» su tutti e 4 i Mortificator: se il conteggio non è 4, segnalare.
   - **K149**: una sola forma per i Seguaci («Seguace di Semai»), con `grep` dei consumatori (`:1550`).
   - **K150**: le «otto fazioni» per *Arcipelago Graveton* dipendono dall'Area separata del *Thug* (Lotto 9b). Qui solo ciò che è esprimibile oggi.
   - Le Cittadelle nello Schieramento (F1a/R4c): verificare in Fase A dove il codice decide l'area delle Fortificazioni.
6. **Commit**: `Lotto 5a: equipaggiamenti e reliquie, compatibilità (K59, K80-K88, K92, K140-K142)`; `Lotto 5b: ...`; `Lotto 5c: ...`.

### Lotto 8 — Immunità minore e completa (M)

1. **Voci**: 5.1.9; K10, K18, K26, K33, K34, K21, K51, K52, K53, K72; regola della casa B2.
2. **Prerequisiti**: Lotto 3. Nessuna decisione della sezione 7. **Da proporre**: i due nomi di vocabolario e i due moltiplicatori. Oggi c'è una sola riga a ×1,4 che contiene sia «immune agli effetti dell'oscura simmetria» sia «immune ai doni degli apostoli», ripetuta nei 5 vocabolari.
3. **File**:
   - `source/logic/vocabolario_potenza.py`: tabelle `VOCABOLARIO_*`, chiave «immunita».
   - `Database_Guerriero.py`: le immunità passano da keyword ad abilità (K18, K33, K34, K72); bersagli (K21); *Durand* (K51: toglie, non dà).
   - Dati non guerrieri con immunità «agli effetti dell'Oscura Simmetria» (*Mentalmente Forte*, *Ispirare le Masse*, *Disturbo*, K123).
   - In Fase A: `grep -rni "immun"` su `source/cards` e `source/logic` per trovare altri lettori (`_calcola_potenza_carta_azioni` tratta `tipo_effetto == "immunita"` a ×1,4 fisso).
4. **Verifica**: la tabella carta ↔ database di `wiki/analyses/guerrieri-cybertronic-tre-livelli.md` coincide con il database; test parametrico minore/completa; golden rigenerato (cambiano solo i guerrieri con immunità).
5. **Rischi**: togliere «Immune all'Oscura Simmetria» dalle keyword. Verificare che nessuno la legga come keyword (test `test_selezione.py` sulle keyword composte).
6. **Commit**: `Lotto 8: immunità minore e completa (5.1.9; K10, K18, K21, K26, K33, K34, K51-K53, K72; B2)`.

### Lotto 6 — Statistiche, effetti, costi e bonus condizionati (L)

1. **Voci**: K89, K91, K103-K107, K116-K119 (durata e tempo di *Invulnerabile*), K121, K127-K129, K131, K139, K143, K144, K146-K148; 5.1.22 (potenza delle Missioni dalla ricompensa); 5.1.24 (V della Warzone come costo, effetti simmetrici, bonus di gruppo); costi in D pari al V stampato (K124, E7a). Regole della casa: E2b, O5b, F3b, F3d, R2c.
2. **Prerequisiti**: Lotto 5. Sotto-lotti:
   - **6a**: correzioni esprimibili con il vocabolario esistente (statistiche, tipi d'effetto, durate, bersagli: K103, K104, K107, K116, K117, K119, K121, K127-K129, K131, K139, K144, K146).
   - **6b**: campi nuovi «costo» e «condizione» (K89, K105, K106, K118, K143, K148, *Fay & Klaus*).
   - **6c**: potenza delle Missioni e delle Warzone (5.1.22, 5.1.24, K147).
3. **File**:
   - **Dati**: tutti i database non guerrieri.
   - **Codice** in `Creatore_Mazzo.py`:
     - `numero_statistiche_combattimento` (`:224`), `SINONIMI_STATISTICHE_EFFETTI` e `STATISTICHE_TARGET_TUTTE` (`:151-162`): K127;
     - `_calcola_potenza_carta_stats` (`:878`) e `_calcola_potenza_carta_azioni` (`:919-978`): K128, tipo d'effetto «uccide»;
     - `modificatore_utilizzabile` (`:392`) e `_bonus_condizionato_attivabile` (`:519`): condizione e «ristretto:»;
     - `calcola_potenza_warzone` (`:784-859`): V come costo, effetti simmetrici, `STATISTICHE_MODIFICATORI` (`:270`);
     - potenza delle Missioni (`:1654-1655`; `cards/Missione.py`).
   - **Campi nuovi, da proporre con schema ed esempi prima di scrivere**:
     - (i) un costo separato dal bonus («per ogni N D spesi»);
     - (ii) una condizione letta dalla potenza, unica per Speciali, Equipaggiamenti, Reliquie e Warzone. Valutare se estendere il prefisso «ristretto:» già usato dalle Reliquie e dal `target` delle Warzone.
     - Ogni campo nuovo passa da `to_dict`/`from_dict` delle classi in `source/cards/` e dall'editor.
4. **Verifica**:
   - *Rinforzi* senza il +7 in C (oggi 6,55);
   - *Ira* non più prima per potenza (oggi 12,4);
   - *Rifugio Sacro* 38,65 (golden attuale: 28,756);
   - *Terra di Nessuno* 8 o meno (oggi 16);
   - *Esplosione* sotto 8,5;
   - *Citadella Sanctum* senza il +2 in V;
   - *Globo dei Servi Minori* senza il ×3 se mancano i cinque Legionari.
   - Misura dei valori distinti con `strumenti/misure/punteggi.py`; golden rigenerato.
5. **Rischi**:
   - `test_i_modificatori_delle_reliquie_usano_le_sigle`, `test_il_campo_accompagna_sempre_una_condizione_ristretta`, `test_i_guerrieri_avvantaggiati_esistono_nel_database` vincolano la forma dei modificatori.
   - K146: «combattimento dell'avversario» va scritto per esteso; «C dell'avversario» non è riconosciuto.
   - K147: «V 0» è provvisorio in attesa della 7.1.
   - K91 (`guerrieri_avvantaggiati` da gruppo) si chiude nel Lotto 10 (5.1.17): qui solo i nomi mancanti, se l'utente vuole.
   - K139 «Lotta Fraticida»: il cambio di nome tocca il file immagine (7.5).
6. **Commit**: `Lotto 6a: ...`, `Lotto 6b: campi costo e condizione (...)`, `Lotto 6c: potenza di Missioni e Warzone (5.1.22, 5.1.24, K147)`.

### Lotto 7 — Vincoli di composizione e destinatari (L)

1. **Voci**: 5.1.2, 5.1.6, 5.1.7, 5.1.16, 5.1.20, 5.1.21, 5.1.23, 5.1.24 (copie e Aree); K28, K39, K62, K63, K75, K66, K76, K93, K102, K108, K109, K122 (*Trincea*), K124 (*Pipistrelli*, *Pretorian di Behemoth*); 5.2 (Doni «AGLI ERETICI» e «a un Nefarita»). Regole della casa: E3b, E5b, E6b, M4, S1, OL6d, S2, G3a, I1b, OL10a.
2. **Prerequisiti**: Lotto 5. Sotto-lotti:
   - **7a restrizioni dei guerrieri**: lette nella scelta e nella compatibilità. Comprende «Nessuna carta dell'Oscura Simmetria» (K66), *Farabutto* (I1b), *Grizzly* (Dragoni; costo d'ingresso diverso da V, 5.1.6), Non-Combattenti.
   - **7b bersaglio proprio/avversario**: campo nuovo; K102.
   - **7c destinatari non guerrieri e requisiti**: Equipaggiamenti d'Area, perfezionamenti, i 27 vincoli nei `requisiti`, requisiti di partita, carte delle partite a squadre.
   - **7d copie e unicità**: K93, K108, K109, Alleanze, Reliquie, Warzone, *Trincea*, *Guardia del Corpo*, *Brass Apocalypt*.
   - **7e**: Arte senza Fratellanza (5.1.21), Riserva (5.1.11), legami fra carte. Solo su decisione dell'utente.
3. **File**:
   - `Creatore_Mazzo.py`:
     - `seleziona_guerrieri` (`:1030-1363`): incompatibilità fra guerrieri, requisiti come i Dragoni;
     - `_carta_compatibile_con_guerrieri` (`:1739-1787`): leggere `guerriero.restrizioni`; destinatari non guerrieri;
     - `seleziona_carte_supporto` (`:1364-1738`, copie `:1684-1712`): limite di copie per carta, unicità;
     - `calcola_distribuzione_carte` (`:1788`) e `crea_mazzo_da_gioco` (`:1935`, `:2003`): posti per l'Arte;
     - `calcola_potenza_guerriero` (`:437`): costo d'ingresso del *Grizzly*.
   - `source/cards/`:
     - `Oscura_Simmetria.py:165-215`: nuova restrizione del guerriero;
     - `Reliquia.py:174-243`: vincoli bloccanti solo dopo K142; `livello_minimo` legge `guerriero.livello`, che non esiste;
     - `Warzone.py`: `solo_una_per_area`, `aree_utilizzabili`;
     - `Fortificazione.py`: `unica_per_giocatore` (esiste già, `:117`);
     - `Equipaggiamento.py`, `Speciale.py`.
   - **Campi nuovi da proporre**: bersaglio (su chi si gioca la carta), limite di copie nel mazzo, requisiti di partita, tipo di destinatario (guerriero, Area, Fortificazione, altra carta), «solo partite a squadre». Per le restrizioni dei guerrieri, proporre un vocabolario letto da una funzione unica, simmetrica a `valuta_restrizioni`.
4. **Verifica**:
   - *Carro Armato Grizzly*, *Droide Eradicator*, *Medico da Campo*, *Paparazzo*, *Cavalleria Aerea* senza Equipaggiamenti (oggi 57-59);
   - nessun mazzo con *Farabutto* e altri Imperiali in Squadra;
   - nessun Dono agli 11 guerrieri di K66;
   - un solo *Specchio di Golgotha*;
   - al massimo una *Foresta di Shinrikyo* giocabile;
   - i Doni «AGLI ERETICI» e «a un Nefarita» chiedono Eretici e Nefariti nel mazzo;
   - se l'utente approva 7e: un mazzo dell'Oscura Legione con *Valpurgius* riceve Arti.
   - **Test**: estendere `test_limite_copie_mazzo.py` (limiti per carta), `test_selezione.py` (incompatibilità, requisiti), `test_vincoli_per_carta.py`. Misura con `redistrib.py`: mazzi sotto 60 carte e copie massime.
5. **Rischi e punti da sottoporre**:
   - **5.1.21 è in conflitto con una scelta documentata.** Il commento a `Creatore_Mazzo.py:1434-1441` motiva la rinuncia all'Arte senza Fratellanza («È una scommessa che, non riuscendo, satura la mano»). La proteggono in `test_selezione.py`: `test_senza_fratellanza_niente_carte_che_abilitano_l_arte`, `test_senza_lanciatori_il_mazzo_non_prende_arti`, `test_nessuna_arte_senza_chi_la_lanci`, `test_valpurgius_non_dipende_dall_arte`. La proposta del wiki va presentata come cambio di una scelta del gestore, non come correzione.
   - `test_cecchino_e_giocabile_su_qualsiasi_personalita` fissa *Cecchino* sulle proprie Personalità: K102 e 5.1.7 lo cambiano.
   - `test_chi_riceve_solo_doni_di_apostoli_e_escluso_dai_generici` e `test_un_seguace_riceve_i_doni_del_proprio_apostolo_e_i_generici` toccano gli otto guerrieri di K66.
   - Rendere bloccanti i vincoli riduce le carte disponibili: rischio di mazzi sotto il minimo. La ridistribuzione degli slot va misurata prima e dopo.
   - Riserva di 25 carte (5.1.11) e legami (*Esperto in Trincee* → *Trincea*, *Contorsionista* → *Ticker*, legami dell'Oscura Legione di 5.3): solo domanda all'utente, nessuna implementazione senza risposta.
6. **Commit**: `Lotto 7a: restrizioni dei guerrieri lette nella composizione (5.1.2, 5.1.6; K28, K39, K62, K63, K66, K75)` e simili per 7b-7e.

### Lotto 9 — Affiliazioni e permessi (L, rinviabile)

1. **Voci**: F2, K61, K123, K41, K65, K67, K73, K79, K122, K124, K51, K52, K56, K57, K72; 5.1.4, 5.1.5, 5.1.20 (permessi). Regole della casa: B1a, C4, CY3b, R1b, FR2, FR5c, OL5c, O3b.
2. **Prerequisiti**: Lotti 7 e 8; decisione 7.2. Sotto-lotti:
   - **9a** doppia icona (*Stahler*, *Nick Michaels*): fermo sulla 7.2.
   - **9b** Mercenari (attributo «Mercenario» per la carta *Mercenario* e i cinque Ex-; costo 3 D; C4) e Area separata (K65).
   - **9c** permessi concessi: Doni di ogni Apostolo, eccezioni di *Kramer* e *Jackson*, Alleanza *Cybertronic*, Speciali che danno affiliazioni.
   - **9d** Arte data ai compagni (*Durand*, *Laura*, *Nathaniel*, *Famoso Evocatore*, *Furia - Guardia di Elite*).
   - **9e** relazione `contrasta` (*Saladino*/*Alakhai*) e conversioni (*Possesso*).
   - **9f** R-ASSASSINO (aperta dal Lotto 4g): la keyword «Assassino» (*Ninja*, *Toshiro*, *Nicholai*, *Crenshaw Il Mortificator*) vale «attacca qualsiasi guerriero» in `Guerriero.puo_attaccare`; l'xfail strict `test_un_assassino_mishima_attacca_qualsiasi_guerriero` diventa un test normale.
3. **File**:
   - `cards/Guerriero.py`: modello di fazione e affiliazioni; `vale_come_doomtrooper`; `to_dict`/`from_dict`.
   - `cards/regole_associazione.py`: rami «Solo Mercenari» e «Solo Mercenari o Eretici». Oggi leggono `fazione == MERCENARIO` oppure la keyword: K123 chiede che le carte «per Mercenari» non leggano il campo `fazione`.
   - `cards/Oscura_Simmetria.py:202-210`: esiste già l'abilità di tipo «Dono degli Apostoli» usata da *Billy*, riusabile per K67 e K73.
   - `Creatore_Mazzo.py`: `_guerriero_riceve_doni_di_ogni_apostolo` (`:471`), `_dono_utilizzabile_dai_guerrieri` (`:490`), area d'ingresso (`:1300-1310`).
   - `cards/Arte.py:176-200`: discipline lette anche dai compagni.
   - `cards/Equipaggiamento.py`: eccezioni.
   - Tutti gli attributi nuovi vanno proposti prima di scrivere.
4. **Verifica**:
   - *Erwin Stahler* riceve le carte Bauhaus e i 9 Doni di Algeroth;
   - *Nick Michaels* i 26 Equipaggiamenti corporativi;
   - *Jake Kramer* i 39 Equipaggiamenti non dell'Oscura Legione che oggi gli mancano;
   - *Orrore Vesticolare* i Doni di tutti gli Apostoli;
   - con *Durand* o *Nathaniel* il mazzo sceglie più Arti.
   - **Test**: `test_i_cultisti_vanno_sempre_in_squadra` deve restare verde (i Cultisti restano in Squadra, *Stahler* sceglie); `test_reintegrato_solo_ai_mercenari` e `test_furga_750_va_ai_mercenari_oppure_agli_eretici` cambiano atteso con K123.
5. **Rischi**: cambiare il tipo di `fazione` tocca ogni confronto `guerriero.fazione == …` nel progetto (cards, logic, gui, esportazione delle immagini). La Fase A deve dare l'elenco completo dei punti (`grep -n "\.fazione"`) per ogni opzione della 7.2. 9d interagisce con la scelta di 7e.
6. **Commit**: `Lotto 9b: attributo Mercenario e Area separata (K123, K65; C4)` e simili.

### Lotto 10 — Abilità di gruppo ed effetti sui compagni (L, rinviabile)

1. **Voci**: 5.1.3, 5.1.8, 5.1.12, 5.1.17, 5.1.24 (guerrieri dedicati per keyword); K14, K20, K21, K23, K30, K35, K36, K38, K40, K42, K47, K48, K55, K56, K63, K64, K67, K68, K78, K91, K122. Regole della casa: CY1, OL9, MI4b, R3a, R3b, G3c, I2b, FR7.
2. **Prerequisiti**: Lotto 9. Sotto-lotti:
   - **10a**: dati (abilità mancanti, bersagli corretti, cinque Sergenti uniformi).
   - **10b**: potenza (gli effetti sui compagni non moltiplicano chi li porta).
   - **10c**: scelta per combinazioni; `guerrieri_avvantaggiati` e guerrieri dedicati delle Warzone letti dalle keyword di gruppo.
3. **File**:
   - `vocabolario_potenza.py` (`applica_bonus_abilita`, `VOCABOLARIO_GUERRIERO`) e `calcola_potenza_guerriero` (`:437-469`): leggere `abilita.target`.
   - `seleziona_guerrieri` (`:1030-1363`): valutazione delle combinazioni.
   - `_bonus_condizionato_attivabile` (`:519-545`): gruppo oltre al nome.
   - Ramo dei guerrieri dedicati delle Warzone (`:1583-1611`): keyword, e il `break` che moltiplica una volta per modificatore.
   - `Database_Guerriero.py`.
   - **Modello da proporre**: come esprimere «effetto sui compagni» (bersaglio normalizzato) e come pesa nella scelta.
4. **Verifica**: *Capitano Capitol*, *Capitano Bauhaus*, *Max Steiner* non più moltiplicati per un bonus che non ricevono; *Kell* preferito in un mazzo con altri Capitol, *Big Bob Watts* con i Free Marines. Golden rigenerato; `test_selezione.py` (`CARTE_CON_SINERGIA`) esteso ai gruppi.
5. **Rischi**: la scelta per combinazioni cambia la struttura di `seleziona_guerrieri` (334 righe, con casualità): proporla come progetto a sé, con misure aggregate. FR7 resta descrittiva e condizionata alla verifica della 7.6.
6. **Commit**: `Lotto 10a: ...`, `Lotto 10b: ...`, `Lotto 10c: ...`.

### Lotto 11 — Statistiche non intere (M, fermo sulla 7.1)

1. **Voci**: 7.1; 4.5; K60 definitivo; K68 («—»); K147 («×2»); «+N» delle Warzone; *Colding* e *Romanov*. Anche le 2 voci `da_decidere` di `correzioni_db.json` (*Mercenario* `stats.valore`, *Citadella Sanctum* `stats.valore`).
2. **Prerequisiti**: decisione 7.1. Sessione dedicata. Sostituisce i provvisori dei lotti 4b e 6.
3. **File**: `cards/Guerriero.py` (`Statistiche`, `:153`), `cards/Warzone.py`, `from_dict`/`to_dict`; ogni lettore di `stats.*` (potenza `:437-469`, `:784-859`; soglie di V in `regole_associazione.py:156-163`; GUI ed esportazioni JSON/PDF); i database.
4. **Verifica**: test di integrità su tutti i database; golden; casi dedicati per «?», «×2», «+N», «—».
5. **Rischi**: i JSON di mazzi e collezioni già salvati in `out/` potrebbero non ricaricarsi: verificare `ricostruisci_mazzo_da_json` (`:4741`) e `ricostruisci_collezione_da_json`.
6. **Commit**: `Lotto 11: formato delle statistiche non intere (7.1; K60, K68, K147)`.

### Lotto 12 — Effetti di gioco non modellati (facoltativo)

Solo se l'utente lo chiede: 5.3; K48, K53, K54, K55, K21, K74; 5.1.13 in una simulazione; regole «al tavolo» (E4b, O2b, C8, B3, MI5a). Prima di tutto una proposta di perimetro. Non stimabile ora.

### Lotto C — Collezioni (`source/logic/Creatore_Collezione.py`) (S)

Il documento dice che il wiki non ha analizzato il modulo (sezione 6): le voci certe sono poche.

- **C1 (dentro 1b)**: il nuovo valore di `Rarity` nelle statistiche.
  - `per_rarity` (`:169-259`, `:380`, `:2061-2109`) è generico e lo accoglie da sé.
  - `rarità_priorità` (`:540`) non lo conosce (vedi domanda 7.4).
  - **Attenzione**: nel file più funzioni sono definite due volte e vale l'ultima: `crea_inventario_dettagliato_json` a `:1873` e `:2693`; `salva_collezioni_json_migliorato` a `:2123` e `:3267`; `carica_collezioni_json_migliorato` a `:2189` e `:3345`; `stampa_statistiche_da_json` a `:2222` e `:3235`. Toccando la rarità si interviene sulla definizione attiva.
- **C2 (misura, nei lotti 1, 2d, 5)**: le 20 correzioni di `set_espansione` e gli spostamenti o le eliminazioni di voci (K62, K88, K92, K112) cambiano le carte disponibili per tipo in `seleziona_carte_casuali_per_tipo` (`:709`), `distribuisci_missioni_round_robin` (`:891`), `calcola_numero_carte_assegnabili` (`:953`). Verifica con `test_bilanciamento_collezioni.py` e con le statistiche per rarità ed espansione prima/dopo.
- **C3 (facoltativo, domanda all'utente)**: «La generazione delle collezioni deve rispettare la rarità?» Oggi non c'è distribuzione per rarità. Se sì, la fonte è `wiki/_lavoro/rarita/rarita_carte.tsv`, e il wiki può prima analizzare il modulo su richiesta dell'utente.
- Il criterio incrementale delle espansioni non riguarda le collezioni (5.1.25). `determina_orientamento_collezione` (`:1244`) filtra per espansione ma oggi ha un solo chiamante, commentato (`Creatore_Mazzo.py:5969`).
- **Commit**: C1 nel commit `Lotto 1b`; C3 eventuale `Lotto C3: ...`.

## 5. Dove una voce potrebbe non tornare (riepilogo)

- Conteggi di verifica («126», «187», «4 Mortificator», «11 con V ≥ 6»): dipendono dai lotti precedenti e dal numero di guerrieri nel database. Se il Lotto 2 ha saltato una keyword, il conteggio a valle non torna: segnalare, non aggiustare il dato per far tornare il numero.
- Potenze attese (5,39; 16; 38,65; 61,99; 699,93): sono state calcolate dal wiki a `2a4bfbc`, una voce alla volta. Dopo più lotti il valore può differire per l'effetto combinato: riportare all'utente il valore ottenuto e la causa.
- Testi (Lotto 1): il wiki conserva i refusi, il database li corregge. Una differenza di sola punteggiatura non è un errore.
- Voci spostate fra database (K88, K112): la voce nuova è scritta a mano, quindi va riletta contro `RAW/carte_MD/<Categoria>/<Nome>.md` del wiki (sola lettura).

## 6. Come evitare regressioni

### 6.1 Rete esistente (dopo ogni lotto)

Eseguire sempre `.venv/bin/python -m pytest`. I file che contano di più:

| File | Cosa protegge | Lotti che lo toccano |
|---|---|---|
| `test/test_integrita_database.py` (733) | `from_dict` e factory su tutte le carte, chiavi duplicate, validatori | tutti i lotti dati; 1b; 11 |
| `test/test_testo_contro_vincoli.py` | testo ↔ vincoli; `VINCOLI_NON_IMPOSTI`, `FALSI_SCOSTAMENTI`, `ESPANSIONI_NOTE` | 1, 5, 7 |
| `test/test_vocabolario_abilita.py` | nomi delle abilità ↔ vocabolario; `ABILITA_SENZA_PUNTEGGIO` | 3 (estensione ai guerrieri), 6, 8, 10 |
| `test/test_vocabolario_restrizioni.py` (93) | ogni stringa di restrizione classificata; `RESTRIZIONI_IGNORATE`, `NOTE_DESCRITTIVE`, `RIDONDANTI`, `DEROGHE` | 2c, 5, 7 |
| `test/test_restrizioni_associazione.py` (115) | caso positivo e negativo per ogni restrizione e classe (`SPEC_CARTE` in `conftest.py`) | 5, 7, 9 |
| `test/test_vincoli_per_carta.py` | vincoli di carte reali | 2d, 5, 7, 9 |
| `test/test_selezione.py` (43, in parte `lento`) | orientamenti, quote, sinergie, Arte senza Fratellanza | 4, 7, 9, 10 |
| `test/test_potenza_carte.py` + `test/dati_test/potenze_golden.json` | potenza di ogni Guerriero, Equipaggiamento, Fortificazione, Reliquia, Warzone | 2, 3, 4b, 6, 8, 10, 11 |
| `test/test_limite_copie_mazzo.py` | tetto di 5 copie | 7d |
| `test/test_bilanciamento_collezioni.py` | distribuzione delle collezioni | 1, C |
| `test/test_arte.py` (116) | discipline | 5b, 9d |
| `test/test_creatore_gui.py`, `test_visualizzatore_mazzo.py` | GUI PySide6 | 4c, 1b |

Regole per gli elenchi sentinella: non si allungano per far passare un test. Si svuotano quando il difetto è corretto, perché il test sentinella fallisce apposta. Ogni voce aggiunta porta la causa e il lotto che la chiuderà, con approvazione dell'utente.

### 6.2 Strumenti di misura (`strumenti/misure/`, prima e dopo ogni lotto)

- `validate.py`: sempre, dopo ogni modifica ai `Database_*.py`. Intercetta i valori fuori enum, che farebbero sparire la carta in silenzio.
- `potenze.py` e `punteggi.py`: potenze e numero di valori distinti (lotti 3, 6, 8, 10).
- `compat.py`: matrice carta × guerriero su un campione, per i lotti 2, 5, 7, 9. Il campione cita «Nefarita di Semai»: va aggiornato con K70.
- `fascia1.py`, `redistrib.py`: quote, rispetto di espansione e orientamento, dimensione dei mazzi, copie massime, mazzi sotto 60 (lotti 4, 7).
- `diffmap.py`: associa ogni blocco del `git diff` dei database alla carta. Serve alla rilettura prima del commit dei lotti dati.
- **Prima/dopo**: uscite salvate fuori dal repo, una cartella per lotto (`…/lotto_NN/prima`, `…/dopo`). Il `random.seed` sta nello script di confronto. Per i mazzi si confrontano proprietà aggregate su più semi, non le singole carte.
- Il wiki ha `tools/livello3/guerrieri.py` e `supporto.py`, che estraggono un commit in `~/.cache/wiki-doomtrooper/` senza toccare il progetto. Usarli è compito del wiki nel «Ritorno al wiki», non di questa sessione.

### 6.3 Campi a vocabolario controllato: cercare il consumatore prima di toccarli

I punti contrassegnati «da confermare in Fase A» non li ho letti riga per riga.

- **Abilità dei guerrieri**
  - `abilita[].nome` e `tipo` → `applica_bonus_abilita` e `VOCABOLARIO_*` (`vocabolario_potenza.py`).
  - `abilita.tipo == "Arte"` e `abilita.target` → `cards/Arte.py:176-200`.
  - `abilita.tipo == "Dono degli Apostoli"` → `cards/Oscura_Simmetria.py:206`.
- **Guerrieri: `keywords` e `restrizioni`**
  - `keywords` → `cards/regole_associazione.py` (tutta la catena), `cards/Oscura_Simmetria.py:203` e `:213`, `Creatore_Mazzo.py:1550`, `:1564`, `:1568`, `:3556`.
  - `restrizioni` → oggi solo `cards/Oscura_Simmetria.py:174` e `:199` («Solo doni degli Apostoli», «Solo doni dell'Oscura Simmetria»).
- **Carte: `restrizioni` e `keywords`**
  - `restrizioni` → `valuta_restrizioni`; «Dono di qualsiasi Apostolo» e «Solo Eretici» in `Oscura_Simmetria.py`; «Solo Nefarita» e «Solo Personalita» in `Creatore_Mazzo.py:1468-1469`.
  - `keywords` → «Abilita l'Arte» (`Creatore_Mazzo.py:127`, `:1442`), «Eretico», «Cultista…», «Seguace di …», «Ulteriore incremento…» (ramo Warzone, da confermare in Fase A).
- **Effetti**
  - `effetti[].tipo_effetto`, `descrizione_effetto`, `valore`, `statistica_target` → `_calcola_potenza_carta_azioni` (`:919-978`), `_calcola_potenza_carta_stats` (`:878`, da confermare in Fase A), `numero_statistiche_combattimento` (`:224`), `SINONIMI_STATISTICHE_EFFETTI` (`:151`).
  - `bersaglio` → `bersaglio_e_avversario` (`:165`).
- **Modificatori**
  - `statistica`, `valore`, `condizione`, `guerrieri_avvantaggiati` → `statistica_penalizza_avversario` (`:184`), `statistica_di_combattimento` (`:305`), `livello_bonus_modificatore` (`:355`), `modificatore_utilizzabile` (`:392`: «Uso ristretto:», «incrementa con costo:»), `_bonus_condizionato_attivabile` (`:519`), `STATISTICHE_MODIFICATORI` (`:270`), `VALORI_SPECIALI_MODIFICATORI` (`:273`).
- **Warzone**: `effetti_combattimento[].target` con prefisso «ristretto:» → `:851`.
- **Enum letti dai `from_dict`**: `Rarity`, `Set_Espansione`, `Fazione`, `TipoGuerriero`, `DisciplinaArte`, `CorporazioneSpecifica`, tipi di carta.

### Critical Files for Implementation
- /home/marco/Sviluppo/Mutant-Chronicles-Manager/source/logic/Creatore_Mazzo.py
- /home/marco/Sviluppo/Mutant-Chronicles-Manager/source/logic/vocabolario_potenza.py
- /home/marco/Sviluppo/Mutant-Chronicles-Manager/source/cards/regole_associazione.py
- /home/marco/Sviluppo/Mutant-Chronicles-Manager/source/cards/Guerriero.py
- /home/marco/Sviluppo/Mutant-Chronicles-Manager/source/gui/editor_carte_gui.py (strato dati `ast` da riusare per lo script di applicazione; i dati stanno in /home/marco/Sviluppo/Mutant-Chronicles-Manager/source/data_base_cards/Database_*.py)

Altri percorsi rilevanti:
- /home/marco/Sviluppo/Mutant-Chronicles-Manager/source/logic/Creatore_Collezione.py
- /home/marco/Sviluppo/Mutant-Chronicles-Manager/source/gui/creatore_gui.py
- /home/marco/Sviluppo/Mutant-Chronicles-Manager/test/test_potenza_carte.py
- /home/marco/Sviluppo/Mutant-Chronicles-Manager/test/dati_test/potenze_golden.json
- /home/marco/Sviluppo/Mutant-Chronicles-Manager/strumenti/misure/README.md
- /home/marco/Sviluppo/WIKI_LLM_DOOMTROOPER/wiki/_lavoro/confronto_db/correzioni_db.json (sola lettura)
- /home/marco/Sviluppo/WIKI_LLM_DOOMTROOPER/INDICAZIONI_PER_AGGIORNAMENTO_PROGETTO_MUTANT.md (sola lettura)

## Aggiornamenti in corso d'opera (orchestratore)

- **13/12/2026, richiesta dell'utente (Lotto 3, punto 7):** le caratteristiche delle carte che non sono C, S, A (permessi sulle carte, effetti di gruppo, abilità non registrate) devono essere considerate e pesate nella selezione al pari della potenza. L'elenco `ABILITA_GUERRIERI_SENZA_PUNTEGGIO` è quindi un elenco di **debiti di pesatura**, non di abilità ignorate. I Lotti 9 e 10 includono come punto esplicito della Fase A una proposta di pesatura per le voci dell'elenco (Valpurgius, Alakhai, Billy, Durand, Cacciatore Oscuro, Semai, Wolfbane, ...).
- **K68 (Apostoli -> «Apostolo")** rinviata dal Lotto 2 al Lotto 4, insieme all'adattamento di `estrai_apostolo_da_keywords` e delle letture di «Seguace di <Apostolo>».
- **Lotto E (nuovo, dopo il Lotto 3):** correzione di `editor_carte_gui._sostituisci_span` (offset in byte usati come indici di carattere; `splitlines`), decisa dall'utente. **Fatto il 14/12/2026** (E-1 … E-5, vedi la voce «Lotto E» più sotto).
- **Carte omonime non toccate dalla regola K5 (da segnalare al wiki):** Mercenario, L'Arcinquisitore Nikodemus.
- **Wiki:** la pagina e l'analisi dei Cybertronic mettono Valerie Duval fra i Cybertronic; il progetto la ha Bauhaus dal Lotto 2a (segnalato dall'utente).
- **13/12/2026, Lotto 3d (rilievo M1, decisioni dell'utente):** corrette le abilità di sei Equipaggiamenti (`lotto_03d.json`). *Icarus*: «Scarta Carta», tipo Carte, costo 3 (il divieto di usare altre Armi resta in limitazioni e requisiti). *Furga 750*: «Attacca Sempre Per Primo». *AG-17 Panzer_Knacker*, *Rattlesnake*, *Il Cannone Automatico Nimrod*: «Attacca Due Avversari», tipo Azioni, con la voce nuova del vocabolario sotto «azioni». *Jet Pack*: «Annulla Bonus Warzone», debito di pesatura. **Il moltiplicatore ×1.5 di «attacca due avversari» è PROVVISORIO**: è un valore del coordinatore, non fissato dall'utente (stesso livello di «uccide automaticamente»), da confermare. Il +3 in S «per ogni Attacco» del Cannone non è raddoppiato nel punteggio, come il +4 dell'AG-17 e il +5 del Rattlesnake: la statistica conta una volta sola.
- **Candidati e debiti segnalati dal Lotto 3d:**
  - *K8 Carro Armato Grizzly*: candidato del Lotto 8.
  - *Contorsionista*: debito **per eccesso** nel Lotto 6 (il ×1.3 di «Aumenta caratteristica» è sovrastimato: il vero bonus è +1 C e S solo con il Ticker).
  - *Cardinale Dominic (K54)*: resta nei debiti di pesatura, con causa Lotto 12.
  - *Jet Pack* (il peso dipende dalla presenza delle Warzone nel gioco) e *Furga 750* (la compatibilità richiede S e A base alti; `valore_minimo_richiesto_sparare` non è stato toccato): per il Lotto 5.
  - *Jet Pack* («Annulla Bonus Warzone», debito di pesatura): Lotti 5 e 9.
  - Effetti «scarta carte» da valutare in modo sistematico nei Lotti 9 e 10: le carte con abilità «Scarta Carta» e quelle il cui testo scarta ma la cui abilità ha un altro nome (*Hellblaster*, «Modifica Azione»; *Nave Scout*, *Pipistrello Velenoso*, *Dispositivo di Disturbo*, *Spirito di Nathaniel*, *Pugnale Sacrificale*).
  - *Nimrod MK I* (Inquisition) NON ha «Attacca Due Avversari» e non è stato modificato: bonus incrementale in S («per ogni ulteriore Azione +4»). Candidato del Lotto 6 (bonus condizionati e incrementali). Non è la stessa carta de *Il Cannone Automatico Nimrod* (Base, Capitol, Lancia Razzi): la tabella dell'utente le fondeva. Un test lo tiene fermo.
  - Dalla scansione semantica (`/home/marco/Sviluppo/_misure_mutant/lotto_03d/scansione_semantica.md`): 8 Equipaggiamenti «Assegna Carte» e 7 «Uccide automaticamente» condizionati sono pesati per eccesso rispetto alla descrizione (da vedere nei Lotti 9 e 10).
- **13/12/2026, Lotto 4a (5.1.1, 5.1.14, 5.1.22):** il confronto del tipo del guerriero passa dalla stringa all'enum tramite `e_personalita` e `e_nefarita` (`regole_associazione.py`, usate anche dalle restrizioni «Solo Personalita» / «Solo Nefarita»); l'euristica delle copie consigliate è in `quantita_consigliata_di_default` e il fattore ×1,5 delle carte dedicate in `guerriero_del_tipo_dedicato` (`Creatore_Mazzo.py`). `Equipaggiamento.modifica_principale_effettuata`: con C = S = 0 la carta è «armatura» se dà un bonus ad A (qualunque tipo), altrimenti «azioni». Il commento di `DISTRIBUZIONE_BASE` per le Missioni dice ora «non usato, 2-5 a caso». Misure: nessuna differenza di potenze e compatibilità; mazzi da 80 cambiati 1/20 (std), 6/20 (solo Warzone), 2/20 (lista di enum); 5.1.1 nessuna differenza. Restano «azioni» le Armature senza bonus numerico (es. Armatura Benedetta, solo immunità). Le 4 Speciali con modificatore 0 (Goffaggine, Bersaglio Errato, Senza Tregua, Impalato) non sono state toccate: punto a parte.
- **Decisioni dell'utente sulla Fase A del Lotto 4 (13/12/2026):**
  1. 5.1.18 (4b): orientamento Doomtrooper ×10 invece di ×4, accettato.
  2. 5.1.14: Klein Helitek Dragonfly, Reaver Trasporto Truppe e Scudo Portatile Potenziato vanno in «armatura» (fatto nel 4a).
  3. K60 (4c): Mercenario con V stimato 15 (potenza 4,5).
  4. 5.1.13 (4c): regola dei Mortificator come proposta (keyword «Mortificator»; chiunque attacca, un Doomtrooper non li attacca; Crenshaw Il Redentore non attacca la Fratellanza).
  5-8. (4d, 4e) come raccomandato: lista vuota di espansioni = tutte, valore sconosciuto = errore, Apocalypse accettata solo come «tutte»; GUI delle espansioni intatta nel 4d (poi scelta singola «espansione più alta»); requisito di Golgotha come campo dato `requisiti_espansione`; K68: gli Apostoli restano seguaci di se stessi tramite `e_seguace_di`, identità dal nome della carta.
  9. 5.1.19 è un difetto da correggere; il 4f richiede Fase A con misura dell'impatto.
  10. Crenshaw Il Mortificator è del set Base e Crenshaw Il Redentore del set Mortificator: verificato nel database, entrambi corretti, nessuna modifica.
- **13/12/2026, Lotto 4b (5.1.18):** in `seleziona_carte_supporto` il confronto tra le fazioni della carta (enum `Fazione`) e l'orientamento Doomtrooper (stringhe) non era mai vero; ora si confrontano i `.value` (un orientamento passato come enum vale come la stringa). È l'unico ramo di quel tipo: la selezione dei guerrieri (`seleziona_guerrieri`) già usava `.value`, e tutte le sorgenti dell'orientamento (GUI, `determina_orientamento_collezione`, `Manager_Gioco`) producono stringhe. Effetto: la carta della fazione scelta pesa ×10 (`BONUS_ORIENTAMENTO`) invece di ×4, cioè ×2,5 sul punteggio; le fazioni non scelte e i mazzi senza orientamento non cambiano. Misure su mazzi da 80 (20 semi per scenario): 0 differenze in potenze e compatibilità, nessun guerriero cambiato; con orientamento i mazzi cambiano 20/20 (Capitol 77 copie, Capitol+Bauhaus 87, Bauhaus+Capitol+Mishima 82, Imperiale+Cybertronic 75, Mishima 45), senza orientamento e con gli orientamenti Apostolo 0.
- **13/12/2026, Lotto 4c (5.1.13, K60):** `Guerriero.puo_attaccare` riconosce il Mortificator dalla keyword «Mortificator» (il tipo `TipoGuerriero.MORTIFICATOR` non è assegnato a nessuna carta e il ramo era morto; «Assassino» non basta, spetta anche ai Ninja/Shadow Walker). Un Mortificator attacca chiunque; un Doomtrooper non può attaccarlo; la Fratellanza non Mortificator attacca solo l'Oscura Legione. Eccezione dal testo della carta («Il Redentore non Attaccherà mai un guerriero della Fratellanza»): *Crenshaw Il Redentore* (set Mortificator), elencato in `MORTIFICATOR_CHE_NON_ATTACCANO_LA_FRATELLANZA` (per nome, nessun dato nuovo); *Crenshaw Il Mortificator* (set Base, «Può attaccare ogni guerriero in gioco») è una carta distinta e non ha l'eccezione. Matrice su 34.782 coppie: 460 coppie diventano consentite, 0 vietate (480 senza l'eccezione, meno 20 bersagli della Fratellanza del Redentore). Nessun effetto sui mazzi: la costruzione dei mazzi non chiama `puo_attaccare`. K60: `VALORE_STIMATO_SENZA_V = 15` in `calcola_potenza_guerriero` (prima V = 0 valeva 1); *Mercenario* (fazione Mercenario, set Mortificator, C = S = A = 15, V «?» stampato) passa da potenza 67,5 a 4,5; golden aggiornato di quella sola riga. Provvisorio, in attesa della regola dell'asta.
- **13/12/2026, Lotto 4d (5.1.25, requisito di Golgotha):** criterio incrementale delle espansioni in una sola funzione, `espansioni_effettive` (`Guerriero.py`, ordine Base, Inquisition, Warzone, Mortificator, Golgotha): scegliere un'espansione include anche il Set base e le precedenti; lista vuota o `None` = tutte; «Apocalypse» (senza carte) vale solo come «tutte»; un valore sconosciuto solleva `ValueError` con l'elenco dei valori ammessi; accetta stringhe ed enum. Applicata all'ingresso di `crea_mazzo_da_gioco` (anche `espansioni_utilizzate` delle statistiche è quella effettiva) e, in modo idempotente, in `filtra_carte_per_espansioni`; il percorso con lista di enum di `Manager_Gioco` ora ha Reliquie e carte Warzone (prima 0 e 0). Campo dati nuovo `requisiti_espansione` (lista di espansioni che devono essere in uso, vuota per default; `Guerriero.to_dict`/`from_dict` con `data.get(..., [])`, quindi le collezioni salvate restano valide): marcata **una sola carta**, il guerriero *Golgotha* (Oscura Legione, set Base, Extra-collection) con `["Inquisition"]`, perché l'immagine dice «Può solo essere ferita da una Reliquia» e le Reliquie escono con Inquisition. Scansione dei testi delle carte del set Base: nessun'altra richiama le Reliquie. Le carte dei set Mortificator e Golgotha che nominano Reliquie o Warzone (es. *Logorio*, *Furto*) non sono state marcate: con la cascata hanno già Inquisition e Warzone attive, e senza prova sull'immagine non si marca. Il test strict di Golgotha è diventato un test normale. Il dato è stato scritto direttamente nel database (nessun file `lotto_04d.json`: `applica_voci` non aggiunge chiavi nuove a un dizionario). **Non fatto, da annotare:** (a) la GUI resta com'è (caselle con tutte le espansioni); passo successivo, scelta singola «espansione più alta» con l'elenco effettivo mostrato nell'etichetta; (b) ~~Lotto E: l'editor mostra `requisiti_espansione` ma non lo rende modificabile (`CAMPI_MODIFICABILI`)~~ **fatto dal Lotto E** (il campo è modificabile per tutte e nove le tipologie); (c) la creazione delle collezioni (`Creatore_Collezione.py`, righe 712, 893, 953) filtra ancora per le sole espansioni elencate: non toccata **(ancora così dopo il Lotto E: non applica `requisiti_espansione`; fuori dal lotto, da allineare quando la GUI passerà alla scelta singola)**; (d) 17 carte con set «Sconosciuto» (16 Speciali e 1 Arte) restano fuori da ogni scelta, come prima con la lista di tutte le espansioni, ma ora anche con la lista vuota (prima la lista vuota non filtrava).
- **13/12/2026, Lotto 4e (K68, `lotto_04e.json`):** i cinque Apostoli (*Algeroth-Apostolo della Guerra*, *Muawijhe-Signore dei Sogni*, *Demnogonis il Corruttore*, *Ilian-Signora del Vuoto*, *Semai-Signore dell'Odio*, tutti set Inquisition; immagini: «PERSONALITÀ. APOSTOLO.», nessuna riga «Seguace di») hanno la keyword «Apostolo» al posto di «Seguace di <se stessi>» (5 voci, applicate con `applica_voci.py`; le 486 voci di tutti i lotti restano «già applicate»). Codice insieme al dato: `apostolo_di` e `e_seguace_di` in `regole_associazione.py`; l'Apostolo si riconosce dal NOME della carta (keyword «Apostolo» e nome che comincia con quello dell'Apostolo, nessun campo nuovo) e conta ancora come seguace di se stesso (decisione 8). Letture passate da lì: «Solo Seguaci di» (regole di associazione), Missioni, Fortificazioni, Doni dell'Oscura Simmetria, `_dono_utilizzabile_dai_guerrieri`, orientamento Apostolo dei guerrieri e della collezione, `estrai_apostolo_da_keywords` (nuovo parametro `nome`, passato dai due riepiloghi dei mazzi), inventario, dettagli, ordinamento e validazione delle collezioni. Misure: 0 potenze, 0 compatibilità, 0 mazzi cambiati (18 scenari, 20 semi); senza il codice il solo dato toglie gli Apostoli dai mazzi con orientamento e 41 compatibilità. Test riscritto: `test_gli_apostoli_restano_seguaci_di_se_stessi` (`test_keyword_di_gruppo.py`) non fissa più il dato vecchio ma verifica che ogni Apostolo sia seguace di se stesso e di nessun altro tramite `e_seguace_di`; l'xfail K68 è un test normale. **Lotto E:** nessun campo nuovo da esporre nell'editor. **Non toccate** (leggono carte, non guerrieri): `Creatore_Mazzo.py` ripiego sulla keyword «Seguace di» delle carte, e gli elenchi `Guerriero.py` `SEGUACI_DI_*`.
- ~~**PUNTO APERTO, 17 carte con set «Sconosciuto» (16 Speciali e 1 Arte):** restano fuori da ogni scelta di espansione, come già con la lista di tutte le espansioni; dal Lotto 4d anche con la lista vuota (prima non filtrava). Scelta aperta dell'utente: assegnare loro un'espansione o includerle sempre. Non toccate.~~ **Chiuso il 15/12/2026: carte inesistenti, tolte dal database** (vedi «Carte con set «Sconosciuto»» in fondo).
- **14/12/2026, Lotto 4g (4g-1, 4g-2, 4g-3, 4g-4; chiude gli 8 rilievi della revisione del Lotto 4 e i rilievi della revisione del 4g).** Nessuna voce dati; solo codice e test. Decisioni dell'utente: tutte le raccomandazioni accettate.
  - **4g-1 (rilievi 1 e 8).** *Orrore Vesticolare* (Oscura Legione, set Mortificator; immagine: «CONSIDERATO UN SEGUACE DI TUTTI E CINQUE GLI APOSTOLI») è seguace di tutti e cinque gli Apostoli: `regole_associazione.py` ha `apostolo_da_keywords`, `apostolo_di` (un Apostolo specifico, None per l'Orrore), `apostoli_di` (i cinque per la keyword «Seguace di tutti gli Apostoli», l'unica carta che la porta), `descrizione_seguace_di` e `e_seguace_di` = `a in apostoli_di(g)`. Le quattro visualizzazioni delle collezioni mostrano di nuovo la keyword; nell'orientamento della collezione l'Orrore pesa /5 su ciascun Apostolo, senza `break`; nelle cartelle dei riepiloghi resta in «Oscura Legione». `estrai_apostolo_da_keywords` usa `apostolo_da_keywords`; «Personalita» (`Oscura_Simmetria.py`, `Missione.py`) e «Nefarita» (`Oscura_Simmetria.py`, `Missione.py`) passano da `e_personalita` / `e_nefarita`. Misure: 0 potenze, 42 compatibilità guadagnate (solo l'Orrore: 33 Doni di Apostolo, 6 Fortificazioni, *Plague Gun*, *Armatura Di Behemoth*, *Il Dono Del Curatore*), 0 perse; mazzi: 80/180 cambiati nella misura fatta a 4g-1, **numero poi corretto dal 4g-4** (il bonus d'orientamento dell'Orrore si moltiplicava per ogni Apostolo scelto: con la correzione i mazzi diversi dalla partenza sono 52/180, vedi 4g-4); 0 senza orientamento, con Algeroth o con tutte le fazioni.
  - **4g-2 (rilievi 6 e 7).** `determina_orientamento_collezione` usa `espansioni_effettive` (con `[]` sollevava `UnboundLocalError`, non restituiva «vuoto») e non solleva più `UnboundLocalError` quando nessuno dei tre confronti fra i gruppi è vero (collezione vuota, di un solo gruppo, due gruppi minori a pari peso): sceglie tutti i gruppi presenti. `espansioni_effettive` solleva `TypeError` per una stringa (anche vuota) o un `Set_Espansione` singolo. Nessun chiamante in produzione: nessun effetto sui mazzi.
  - **4g-3 (rilievi 2, 3, 4, 5).** Tolto il ramo «Fratellanza non può attaccare Mortificator» (inerte sui dati reali, dove ogni Mortificator è della Fratellanza, ma **non equivalente**: con un Mortificator dell'Oscura Legione lo vieterebbe; il test arriva con il 4g-4); la regola «un Doomtrooper non attacca un Mortificator» resta **indipendente dalla fazione** (decisione dell'utente) ed è provata con Mortificator sintetici di Oscura Legione e di Mercenario. Il test che fissava il comportamento sbagliato del Ninja è sostituito da un test «il Ninja non è un Mortificator» e da un **xfail strict**. Il ×1,5 delle carte dedicate è provato con le tre carte reali «Solo Nefarita» (*Portale Della Cura Oscura*, *Legame Necrovisuale*, *Portale Dei Non Morti*, Base) e con una copia sintetica di *Cecchino* dedicata alla Capitol. Il commento di `modifica_principale_effettuata` dice «modifica l'Armatura» (il *Giubbotto Antiproiettile*, set Mortificator, A −4, è un'Armatura; test sulla carta reale e su un caso sintetico).
  - **4g-4 (revisione del Lotto 4g; testo in `/home/marco/Sviluppo/_misure_mutant/revisione_lotto_04g/REVISIONE.md`, mutazioni in `esito_mutazioni.md`).** Nessun rilievo bloccante; 49 mutazioni, 41 uccise, 8 sopravvissute (2 equivalenti). Rilievi e chiusura:
    1. **Importante, chiuso.** In `seleziona_guerrieri` (`Creatore_Mazzo.py`, ramo «Orientamento Apostolo») il ciclo `for apostolo in orientamento_apostolo` moltiplicava `BONUS_ORIENTAMENTO` una volta per Apostolo: finché un guerriero era seguace di uno solo, al più una volta; con l'Orrore Vesticolare (seguace di tutti e cinque) ×6 con due Apostoli e ×6⁴ con cinque, e l'Orrore passava sempre per primo. Ora `any(e_seguace_di(...))`: il bonus vale **una volta sola** (decisione dell'utente). Test `test_il_bonus_d_orientamento_dell_orrore_si_applica_una_volta_sola`: il punteggio dell'Orrore con [Semai, Ilian] e con tutti e cinque è uguale a quello con [Ilian] (punteggi letti dalla variabile locale `punteggi` con `sys.setprofile`). **Mazzi (9 scenari × 20 semi):** 52/180 diversi da `51fc8a3` (non più 80) e 28/180 diversi da `8003f6f`; OL_tutti5 torna identico alla partenza (0 Orrore su 20, prima 20 su 20); OL_Semai_Ilian 12 Orrore su 20 (prima 20 su 20); OL_Golgotha_Muawijhe e OL_Demnogonis_cultisti 20/20 (un solo Apostolo nell'orientamento), 0 negli altri quattro. **Correzione della frase «+1 Orrore al posto di un seguace»:** vale in 47 dei 52 mazzi; nei 5 restanti (tutti OL_Semai_Ilian) cambiano anche carte di supporto (Doni, Cittadelle, Fortificazioni, secondo i guerrieri presenti); il guerriero tolto dall'Orrore è un seguace, non solo un Cultista: in OL_Golgotha_Muawijhe l'Orrore toglie anche gli Apostoli stessi (*Muawijhe-Signore dei Sogni* in 3 mazzi) e in OL_Demnogonis_cultisti *Demnogonis il Corruttore* in 1.
    2. **Minore, chiuso (mutazione 3d).** Test `test_la_fratellanza_attacca_un_mortificator_dell_oscura_legione`: *Laura Vestale Benedetta* attacca un Mortificator sintetico dell'Oscura Legione (vero) e non uno Mercenario. Rimettere il ramo vecchio lo fa cadere.
    3. **Minore, chiuso (2b).** `test_il_filtro_per_espansione_esclude_le_espansioni_piu_alte`: *Mitch Hunter* + *Toshiro* (Golgotha) + *Orrore Vesticolare* (Mortificator): con [Base] solo Doomtrooper; con [] Doomtrooper e Oscura Legione, con la Mishima fra le fazioni.
    4. **Minore, chiuso (1s, 1v).** Due test con guerrieri sintetici (Personalità solo per `tipo`, solo per keyword, nessuna delle due): Dono «Non può essere usato su Personalita» (`Oscura_Simmetria.py`) e *Missione Speciale* «Solo Personalita» (`Missione.py`).
    5. **Minore, chiuso (2i, 2j).** Il test del pareggio controlla le lunghezze delle liste del ripiego: 2 fazioni, 3 arti, 2 Apostoli.
    6. **Minore, chiuso.** L'xfail strict R-ASSASSINO ha `raises=AssertionError` (un guerriero rinominato non passa per un XFAIL) e porta «R-ASSASSINO» nella motivazione (grep); `test_ninja_e_shadow_walker_non_sono_mortificator` confronta la risposta di *Ninja* e *Toshiro* con quella di un Mishima sintetico qualunque su cinque bersagli: cade se passano dal ramo Mortificator.
    7. **Piano.** Il Lotto 4g è tolto dalle «Prossime attività» e la frase sui mazzi è corretta (sopra).
  - **Annotati, NON corretti (decisione dell'utente).** (a) *Collezioni di soli guerrieri dell'Oscura Legione senza Apostolo* (*Billy*, *Eretico*, *Apostata*, *Erwin Stahler*, *L'Innominabile*): `determina_orientamento_collezione` non sceglie nessun gruppo (`oscura_legione` falso) e la stringa interna vale «-eretici», con il trattino iniziale. La funzione non ha chiamanti, nessun effetto. **Collocazione proposta: Lotto C (Collezioni)**, insieme all'allineamento della cascata delle espansioni. (b) *Campo `e_personalita` dei riepiloghi JSON dei mazzi* (`Creatore_Mazzo.py` circa 2288, `crea_info_guerriero_sicura`): legge l'attributo `Guerriero.e_personalita`, vero solo per `crea_personalita` (nessun chiamante), quindi sempre falso per le 61 Personalità del database. Da passare a `e_personalita(g)` (`regole_associazione.py`). **Collocazione proposta: primo lotto che tocca i riepiloghi dei mazzi** (il Lotto 7 o un piccolo Lotto 4h), con test sul JSON; da decidere dall'utente. Codice morto vicino: `crea_personalita` aggiunge la keyword «Personalità» con l'accento, che nessuna lettura riconosce.
  - **VOCE APERTA R-ASSASSINO (da chiudere nel Lotto 9, affiliazioni e permessi).** Un guerriero con la keyword «Assassino» attacca qualsiasi guerriero senza le restrizioni di legame/affiliazione (immagine di *Ninja*: «Può Attaccare qualsiasi guerriero»; `REGOLAMENTO_UNIFICATO.md` righe 261 e 464: Mortificator e Ninja/Shadow Walker sono Assassini; gli altri guerrieri rispettano comunque le proprie regole verso di lui). Oggi *Ninja* (Mishima, Inquisition) e *Toshiro* (Mishima, Golgotha) non possono attaccare né la Fratellanza né la propria corporazione. Realizzazione proposta: in `Guerriero.puo_attaccare` il ramo dei Mortificator diventa «Mortificator o Assassino», con l'eccezione per nome di *Crenshaw Il Redentore*. Il test `test_un_assassino_mishima_attacca_qualsiasi_guerriero` (`test_lotto4g_rilievi_minori.py`) è un xfail strict: alla correzione l'XPASS costringe a togliere il marcatore. Nessun effetto sui mazzi (la costruzione non chiama `puo_attaccare`).
  - **Voci che non tornano, segnalate.** (a) Il ×1,5 per «Solo Personalita» è inerte sui dati reali: l'unica carta con la restrizione, *Cecchino* (Speciale, Inquisition), è Generica e non entra in nessun ramo che usi il fattore (rapporto misurato 1,0); agisce solo per «Solo Nefarita». Lasciato com'è (decisione dell'utente). (b) Il *Ninja* nel database ha la sola keyword «Assassino», non «Shadow Walker», mentre il regolamento li accomuna; la regola R-ASSASSINO deve partire da «Assassino». (c) *Orrore Vesticolare* ha «Attacca sempre per primo» nel testo ma nessuna abilità corrispondente nei dati: debito di pesatura, non toccato.
- **14/12/2026, Lotto 4f (5.1.19; 4f-1 `da2af00` codice e test, 4f-2 `c5d7a89` dati).** Fase A in `/home/marco/Sviluppo/_misure_mutant/lotto_04f/PROPOSTA.md`. Decisioni dell'utente: correzione B; `fondamentale` resta ×100 al posto del fattore strategico (non si compone); la saturazione delle quote da parte delle fondamentali resta com'è (lotto dedicato, vedi «Prossime attività»); il ×1,5 «Solo Nefarita/Personalita» fuori dai rami va bene; dati 5a e 5b sì, 5c no.
  - **Codice (4f-1).** In `seleziona_carte_supporto` il fattore `fattore_incremento` (1 + 0,4·`valore_strategico`, oppure ×100 se `fondamentale`, che lo sostituisce) pesa il punteggio **una volta sola, in coda** (`potenza · compatibilità · bonus · fattore`), non più dentro i soli rami Doomtrooper, Fratellanza e Dono/Apostolo orientato. Prima restavano a ×1: le Generiche e le carte senza fazione (il *Guanto dell'Esorcista*), le carte dell'Oscura Legione fuori dai Doni (*Ammaliatrice*, *Feroce Assassino*, *L'Eletto*, *Morte Istantanea*, *Scudo Corruttore*, le Reliquie e le Warzone OL fondamentali, gli Equipaggiamenti OL) e le Missioni. **Eccezione (`fuori_orientamento`):** l'Arte di una disciplina non scelta e la carta di un Apostolo non scelto non ricevono il fattore (restano a ×1): senza l'eccezione un'Arte fondamentale di un'altra disciplina scavalcava le Arti dell'orientamento (aderenza 100% → 44-71% in `fascia1.py`; 34 Doni su 153 di un Apostolo non scelto nel mazzo OL con Muawijhe). Tolto il ×100 separato della Generica fondamentale e la variabile `carta_generica_fondamentale`. Una carta OL senza Apostolo non è fuori orientamento. Nessuna carta di Arte o Oscura Simmetria ha «Generica» fra le fazioni, quindi l'esenzione della Generica fondamentale non servirebbe.
  - **Test.** `test/test_lotto4f_valore_strategico.py`, 9 test (suite 1824 passati, 2 saltati, 4 xfail); 4 cadono su HEAD. 10 mutazioni, tutte uccise: fattore non applicato in coda; fattore riapplicato nel ramo orientato; Arte e Apostolo non scelti non marcati; `fondamentale` senza ×100; `valore_strategico` non letto; carta senza Apostolo marcata fuori orientamento; `BONUS_FONDAMENTALE` 100→3; `BONUS_STRATEGICO` 4→1; fattore solo alle carte senza ramo. Nessun test esistente cambia esito; `test_applica_voci.py` ha il nuovo file in `ORDINE_LOTTI`.
  - **Misure (codice).** Potenze 0 cambiate (850), compatibilità 0 cambiate, golden invariato (md5 `18e40728…`), `validate.py` 0 fallite. 20 scenari × 20 semi: **318/400 mazzi diversi**, in media 7,9 carte di supporto sostituite (mediana 7, max 25); tutti i mazzi con Oscura Legione o Fratellanza di sola Fratellanza cambiano, quelli solo Doomtrooper poco (Capitol 6/20, Bauhaus+Capitol+Mishima 3/20). [Precisato dal 4f-3: «poco» vale solo per quei due scenari; i Doomtrooper senza orientamento cambiano 16/20 mazzi e quelli di sola espansione Base 20/20 (4,1 carte sostituite per mazzo).] Collezioni realistiche: **67/80**, 4,4 carte. `fascia1.py` identico a prima; 0 Doni di un Apostolo non scelto. [Corretto dal 4f-3: lo «0» valeva per le sole Oscura Simmetria. Le Cittadelle degli Apostoli non scelti e *Plague Gun* [Inquisition] non erano marcate fuori orientamento e, con una copia per carta, entravano in 44 mazzi su 60; dal 4f-3 sono 0/60.] Entrano soprattutto *Hellblaster*, *Combat Coordinator*, *Black Widow*, *Nazgaroth* (Equipaggiamenti OL fondamentali), *Foresta di Shinrikyo*, *Montagne di Helstrom*, *Quindici Minuti di Fama*, *Dimostra il Tuo Valore*, *Scudo Corruttore*, *L'Eletto*, *Guanto dell'Esorcista*; escono *Sherman.74 Modello 13 Bolter*, *Armatura Composita*, *Fumogeno*, *Braccio Cibernetico*, *Terra di Nessuno*.
  - **Dati (4f-2, `lotto_04f.json`, 9 voci applicate, 0 saltate).** *Legionario Benedetto* [Base] `valore_strategico` 11 → 10 (la scala è 0-10: l'editor GUI la limita a 10; la carta uccide automaticamente i guerrieri feriti); le 8 fondamentali con valore diverso da 10 → 10 (Speciali *Nato Fortunato*, *Cambiamento Della Fortuna*, *Carma Positivo* [Base], *Corve*, *Ferocia*, *L'Ira Di Algeroth* [Inquisition], *Morte Istantanea* [Warzone], da 1; *Evocazione Oscura* [Inquisition], da 7). Misura separata dal codice: per le 8 fondamentali 0 punteggi cambiati su 43.308 voci e 0 mazzi diversi (fondamentale vale ×100 al posto del fattore); per *Legionario Benedetto* il fattore dei guerrieri passa da 5,4 a 5,0, 37/400 mazzi diversi, tutti con Oscura Legione, le sue copie scendono da 233 a 143 (mazzi che la contengono da 83 a 50) e al suo posto entrano altre fondamentali OL; collezioni realistiche 0/80. Altri lettori del campo (grep): schede carta (`to_dict`/`from_dict`), visualizzatori e riepiloghi JSON dei mazzi (solo lo mostrano), `Creatore_Collezione` (lo copia nell'inventario), editor GUI: nessuno ne fa una decisione.
  - **Annotato, NON toccato (decisione dell'utente 5c): 14 carte con `valore_strategico` 10 e non fondamentali**, che dopo la correzione pesano ×5: i guerrieri *Charles Sykes*, *Comandante in Capo*, *Jito*, *Shugo*, *Karnofago*, *Mietitori di Anime*, *Destroyer* (Warzone), *Tatsu*, *L'Inquisitore Massimo*, *Golgotha* (Base), *L'Innominabile* (Inquisition); l'Equipaggiamento *SR MX XII Assailant* [Inquisition]; le Speciali *Invasione A Sorpresa* e *Dono Del Destino* [Base]. [Precisato dal 4f-3: il «pesano ×5» dopo la correzione vale solo per queste tre; per gli 11 guerrieri non cambia nulla, `seleziona_guerrieri` applicava già 1 + 0,4·`valore_strategico`.] Da rivedere in una successiva sessione di analisi, bilanciamento e ottimizzazione dei valori.
  - **Aperto, saturazione delle quote (decisione dell'utente: lasciare com'è, lotto dedicato).** Con ×100 le fondamentali occupano già quasi tutta la quota di Speciali (93-100% dei mazzi), Equipaggiamenti (64-100%) e Fortificazioni (90-100%): `valore_strategico` incide solo su Missioni, Oscura Simmetria, Reliquie, Warzone e Equipaggiamenti Doomtrooper. Da affrontare in un **lotto dedicato a `BONUS_FONDAMENTALE` e al bilanciamento** (con la sessione sui valori sopra).
  - **Osservazione dell'orchestratore (CORRETTA dal 4f-3).** ~~Con la correzione *Hellblaster* [Inquisition] entra in 397 mazzi su 400 ed è una delle carte del Lotto 3e: il Lotto 3e diventa più urgente.~~ La misura della revisione dà *Hellblaster* in **200 mazzi su 400** (tutti e soli quelli con l'Oscura Legione; 397 sono le **copie**, il «397» veniva da un conteggio di copie) e *Combat Coordinator* [Inquisition] in 200 mazzi (400 copie; prima 12 mazzi). La causa **non** è il ×1,3 di «Scarta Carta»: sono Equipaggiamenti OL fondamentali (×100), compatibili con ogni guerriero OL, e fra le fondamentali si ordina per potenza (13,2 con il ×1,3, 10,2 senza: resterebbe comunque sopra le Generiche fondamentali che sostituisce). **Il Lotto 3e non diventa più urgente.** A monte c'è un problema di **compatibilità**, preesistente e reso visibile dal lotto: *Hellblaster* è «associabile a qualsiasi Veicolo dell'Oscura Legione» e *Combat Coordinator* «assegnabile a un Tutore» (immagini), ma nel codice sono compatibili con Necromutante, Legionario di Semai e Tutore (la restrizione «Tutore» è dichiarata ignorata in `test_vocabolario_restrizioni.py:163`; *Combat Coordinator* entra in 200 mazzi ma solo 12 contengono un Tutore). Aperta una voce nel Lotto 5.
  - **VOCE APERTA 5.1.26 (da fare in un lotto successivo, non ora).** Nei mazzi di sola Fratellanza le carte che hanno insieme le fazioni Doomtrooper e la Fratellanza (le sette fazioni; molte Speciali, Equipaggiamenti, Fortificazioni e Warzone) restano senza lo ×4 di specializzazione: `fratellanza_dedicata` richiede `not doomtrooper_dedicata`, quindi non entrano nel ramo Fratellanza, e senza `doomtrooper` non entrano nemmeno nel ramo Doomtrooper. Nel mazzo `FR_senza_arte` (seme 1): 18 Speciali, 8 Equipaggiamenti, 8 Fortificazioni e 7 Warzone a ×1. [Conteggio rifatto dalla revisione, criterio: carte con fazioni Doomtrooper + Fratellanza valutate con bonus 1, in tutte le chiamate, senza duplicati: **20 Speciali, 8 Equipaggiamenti, 9 Fortificazioni, 8 Warzone, più 1 Missione e 1 Reliquia**, identico su `e466fcd` e `0132c42`. La differenza con i numeri sopra è di criterio (un solo mazzo e un solo seme); il meccanismo è confermato.] Con il 4f hanno almeno il fattore strategico, ma non lo ×4.
  - **Voci che non tornano, segnalate (non corrette).** (a) Il ramo `else: pass` del Doomtrooper in `seleziona_carte_supporto` è irraggiungibile (`doomtrooper_dedicata` rende vera la seconda condizione dell'`elif`) e il confronto `"Doomtrooper" in fazioni` (stringa contro enum) è sempre falso: codice morto. (b) 11 Fortificazioni hanno potenza 0 (*Il Vaso Di Pandora*, *Club Arkadin*, *Piastre Reattive*, *Torre Di Guardia*, *Laboratorio Per La Replicazione*, *La Cittadella Del Golgotha*, *Palazzo Stahler*, *Luna Memorial Hospital* [Mortificator]; *Armeria*, *Caserma*, *Banca Bauhaus* [Golgotha]): potenza × fattori dà 0 e nessun moltiplicatore le può far salire; oggi nessuna ha valore strategico o fondamentale, quindi nessun effetto; tema di dati/potenza. (c) `seleziona_guerrieri` fa `valore_strategico * 4` senza controllare `None` (`seleziona_carte_supporto` lo controlla): nessun guerriero ha `None`. (d) Il wiki dà 59 Speciali Generiche o senza fazione, non fondamentali, con `valore_strategico` > 1: nel database sono **62** (58 con «Generica», 4 con `fazioni_permesse` vuoto). (e) Il ×1,5 «Solo Personalita» che il 4g segnalava inerte ora agisce su *Cecchino* [Inquisition] (e il ×1,5 «Solo Nefarita» su *Portale Dei Non Morti* e *Portale Del Grande Conquistatore* [Base], che non passano da nessun ramo): rapporto misurato 2,1 (1,4·1,5); accettato dall'utente. (f) Per i guerrieri `fondamentale` sostituisce la potenza con `random.uniform(20, 25)` e il fattore strategico si moltiplica (i due effetti si compongono); per le carte di supporto `fondamentale` sostituisce il fattore: differenza voluta, decisione dell'utente.

- **14/12/2026, Lotto 4f-3: revisione del Lotto 4f (rilievi della revisione indipendente, tutti approvati dall'utente).** Materiale in `/home/marco/Sviluppo/_misure_mutant/revisione_lotto_04f/` (REVISIONE.md), misure del 4f-3 in `/home/marco/Sviluppo/_misure_mutant/lotto_04f3/`. Commit nuovi sopra `0132c42`, nessun commit precedente modificato.
  - **Rilievo 1 (importante), chiuso.** In `seleziona_carte_supporto` l'Apostolo di una carta si riconosceva solo per le Oscura Simmetria (`apostolo_padre`) o fra gli Apostoli scelti (keyword «Seguace di X»): una carta non Oscura Simmetria di un Apostolo non scelto non era mai marcata `fuori_orientamento` e, con ×100, scavalcava quelle dell'orientamento (con una copia per carta le Cittadelle di Algeroth/Semai/Muawijhe entravano in 44 mazzi su 60; *Plague Gun* [Inquisition] aveva ×100 invece di ×1). Ora `regole_associazione.apostoli_della_carta` riconosce l'Apostolo indipendentemente dall'orientamento, nell'ordine `apostolo_padre`, `apostolo_specifico`, «Seguace di tutti gli Apostoli» (i cinque, come `apostoli_di`), «Seguace di X» / «Solo Seguaci di X» in `keywords`, `restrizioni_guerriero`, `restrizioni`; la carta è fuori orientamento se **nessuno** dei suoi Apostoli è scelto (una carta di tutti gli Apostoli non lo è mai). **Variante «solo per marcare»:** il risultato serve solo a marcare, il ×10 resta dato come prima. Non riusa `apostolo_da_keywords` (un solo Apostolo, solo keyword, e riconosce dal nome) né `apostoli_di` (leggono guerrieri). Decisione 2: la Missione *Portale Del Grande Conquistatore* [Base] («Solo Seguaci di Algeroth») conta come carta di Algeroth, resta ×1 se Algeroth non è scelto. Le carte non Oscura Simmetria riconosciute sono 14: Cittadelle (*Di Algeroth*, *Di Muawijhe*, *Di Semai*, *Di Demnogonis*, *Di Ilian*, *La Cittadella Del Golgotha*), *Plague Gun*, *Armatura Di Behemoth*, *Portale Del Grande Conquistatore*, *Trasfigurazione*, *L'Ira Di Algeroth*, *Maledizione Di Algeroth*, *Essenza Di Integrita*, *Il Dono Del Curatore*. Misure: 0/400 e 0/80 mazzi diversi rispetto a `0132c42`; con una copia per carta, mazzi con carte legate a un Apostolo non scelto da 44/60 a 0/60; potenze, compatibilità, golden (md5 `18e40728…`) invariati.
  - **Annotato per la sessione di bilanciamento (NON fatto): variante «×10 anche alle carte legate all'Apostolo scelto».** Il ×10 resta dato solo come oggi (`apostolo_padre` o «Seguace di X» in `keywords` fra gli scelti). *Cittadella Di Demnogonis*, *Cittadella Di Ilian* e *Plague Gun* non lo ricevono quando il loro Apostolo è scelto. Estenderlo (patch `correzione_proposta_apostolo.patch` della revisione) cambierebbe 37/400 mazzi, tutti in OL_Demnogonis_cultisti e OL_tutti5: entrerebbero *Plague Gun* (26 copie) e *Cittadella Di Demnogonis* (17).
  - **Rilievo 2, chiuso.** 12 delle 20 mutazioni della revisione sopravvivevano: aggiunti i 12 test di forza (`test/test_lotto4f_revisione.py`: `fondamentale` che non si compone, fattore una sola volta in ogni ramo, `fuori_orientamento` nei soli casi giusti, Missione che pesa il valore strategico) e rafforzato `test_dono_di_apostolo_non_scelto_non_scavalca_quello_scelto` (lo «Scelto» ora ha `valore_strategico` 10: con 1 non misurava né il fattore doppio né la sua perdita). Nota: i cloni di *Apertura Dimensionale* (fondamentale) vanno forzati con `fondamentale=False`, altrimenti il ×100 maschera il confronto. Più i 2 test del rilievo 1 e 4 nuovi (riconoscimento in tutte le forme, carta di tutti gli Apostoli, *Plague Gun*, Missione). Mutazioni (con `PYTHONDONTWRITEBYTECODE=1`, su copie): le 10 dichiarate, le 20 della revisione (R1-R20) e 9 nuove sul riconoscimento dell'Apostolo (lettura di ogni campo, «tutti gli Apostoli», `any` al posto di `all`, inversione, riconoscimento solo da `apostolo_padre`), **tutte uccise, nessuna equivalenza**: anche «fuori orientamento solo per le Oscura Simmetria» (R12), equivalente sui dati vecchi, ora cade. Suite 1842 passati, 2 saltati, 4 xfail.
  - **Rilievo 3, chiuso nel piano.** *Hellblaster* è in 200/400 mazzi (397 copie): corretti sopra l'«osservazione dell'orchestratore» e la priorità del 3e; aperta nel Lotto 5 la voce di compatibilità di *Hellblaster* e *Combat Coordinator*.
  - **Rilievi 4 e 5, chiusi nel piano.** Precisati sopra «poco» per i Doomtrooper (16/20, 20/20, 4,1 carte), il «pesano ×5» (solo 3 carte su 14), lo «0 Doni di Apostoli non scelti» (valeva per le sole Oscura Simmetria) e i conteggi della voce 5.1.26 (20/8/9/8 più 1 Missione e 1 Reliquia, con il criterio).
- **14/12/2026, Lotto E (E-1 `4390958`, E-2 `4991fcf`, E-3 `9b04fbf`, E-4 `017dc39`, E-5 questo documento):** correzione dell'editor e `requisiti_espansione` per tutte le tipologie. Decisioni dell'utente (domande 1-9 della proposta): 1. `applica_voci.py` usa la stessa classe dell'editor (`PosizioniAst`) invece di una copia; 2. le liste si scrivono una stringa per riga; 3. lista vuota con la chiave presente = `[]`, con la chiave assente nessuna scrittura; 4. etichetta «Compare scegliendo almeno: X (con le precedenti)» calcolata da `espansione_minima`; 5. validazione dei campi semplici nello strato dati; 6. **estensione del campo a tutte e nove le tipologie**, decisa dopo la ricerca dei candidati (sotto); 7. «Base» e i requisiti ridondanti sono ammessi; 8. aggiornamento di piano e README; 9. sotto-commit.
  - **E-1 (bug, `_sostituisci_span`):** `ast` dà `col_offset`/`end_col_offset` in **byte UTF-8** e conta le righe solo a `\n`, `\r\n` e `\r` isolato; l'editor li usava come indici di carattere e con `str.splitlines()` (che spezza anche su `\x0b`, `\x0c`, `\x1c`-`\x1e`, `\x85`, U+2028/9). Effetti riprodotti: `SyntaxError` o corruzione silenziosa (quantita 3 → 4 scritta come `34}`), CRLF riscritto come LF, BOM che dà `SyntaxError`. Impatto reale prima della correzione: nessuno sui dati (0 valori a rischio su 3505 campi modificabili; le 495 voci già applicate sono tutte «già applicate» e la rigiocata dei 13 commit con voci è identica byte per byte). Ora: `PosizioniAst`, lettura e scrittura in byte (BOM e fine riga conservati), valore riletto e resto dell'albero confrontato **prima** di scrivere (altrimenti `ValueError`, file intatto), `valida_valore_campo` con limiti (`LIMITI_CAMPI`, usati anche dagli spinbox). 38 test, 11 mutazioni intercettate.
  - **E-2:** `applica_voci.py` perde la sua classe locale `_Posizioni` (alias di `PosizioniAst`); test del solo `\r` come fine riga; README di `strumenti/correzioni` aggiornato (la sezione «bug noto» è diventata una nota sul bug corretto). Rigiocata dei 13 commit: 0 differenze.
  - **E-3:** `requisiti_espansione` (lista vuota per default) in Arte, Speciale, Oscura_Simmetria, Fortificazione, Reliquia, Missione, Equipaggiamento e Warzone: attributo, `to_dict`, `from_dict` con `data.get(..., [])`; ora anche `Guerriero.from_dict` ne fa una copia (condivideva la lista con il database). Strato dati dell'editor: `normalizza_requisiti_espansione` (solo valori di `ORDINE_ESPANSIONI`, nell'ordine di uscita, senza ripetizioni; «Apocalypse» no, perché `espansioni_effettive` non la restituisce mai), `espansione_minima`, inserimento della chiave se assente: Guerrieri subito dopo `restrizioni` (come *Golgotha*), gli altri subito prima di `valore_strategico` (esiste in tutte e nove le tipologie; `restrizioni` manca in Equipaggiamento); si rifiuta (`ValueError`) se le chiavi non stanno su righe proprie. Misurato per tipo: dizionario del database → fabbrica del modulo → oggetto con la chiave inserita su una copia, e il filtro `filtra_carte_per_espansioni` esclude la carta con un requisito non soddisfatto e la include altrimenti (in Fortificazione e Reliquia il set è un enum solo dopo `from_dict`). *Golgotha* svuotato e ripristinato torna identico al file byte per byte. 34 mutazioni intercettate. Nessuna carta marcata nei dati.
  - **E-4:** riga «Richiede le espansioni:» con le cinque caselle e l'etichetta, per tutte le tipologie (griglia a due righe: su una riga sola il pannello centrale passava da 507 a 612 px). Prova della finestra in un sottoprocesso offscreen (`test/pilota_editor_gui.py`), perché un `QApplication` non può convivere nel processo con il `QCoreApplication` degli altri test GUI. 8 mutazioni su 9 intercettate; la nona è equivalente.
  - **Ricerca delle carte da marcare (solo testi del database, immagini guardate per ogni candidata):** l'unica carta che richiama un'espansione successiva come **requisito** è *Golgotha* [Base] («Può solo essere ferita da una Reliquia», `["Inquisition"]`, già marcata). Interazioni solo facoltative: nessuna. Scartate: *Nicholai, Mortificator*, *Crenshaw Il Mortificator*, *Armatura Del Vero Assassino*, *Mortificazione* («Mortificator» è una classe di guerrieri presente già nel set Base, non l'espansione); *La Cittadella Del Golgotha* (richiama il proprio nome); *Il Secondo Direttorato* («l'Inquisizione» è un'organizzazione); *Brass Apocalypt* («Apocalypt» è il suo nome). **Limite:** una ricerca sui soli testi non trova un richiamo scritto solo sull'immagine; verificare a campione se serve.
  - **Misure per ogni commit:** 849 potenze e 689 × 187 compatibilità identiche, 180 mazzi (9 scenari × 20 semi) identici, `potenze_golden.json` e i nove `Database_*.py` invariati (md5), `validate.py` 0 FALLITE. Suite: 1880 (E-1), 1881 (E-2), 2008 (E-3), 2013 (E-4), sempre 2 saltati e 4 xfail.
  - **Difetti notati, non toccati:** `Equipaggiamento.from_dict` (secondo percorso) ha una virgola finale in `equipaggiamento.fondamentale = data.get("fondamentale", False),` (diventa una tupla); `Equipaggiamento.to_dict` e `from_dict` non sono l'una l'inversa dell'altra (`from_dict` legge `statistiche`, che `to_dict` non scrive); in un oggetto da `from_dict` Speciale tiene `bersaglio` e Fortificazione `corporazione_specifica` come stringa mentre il loro `to_dict` chiama `.value`.
  - **Fuori dal lotto:** `Creatore_Collezione.py` non applica ancora `requisiti_espansione` (punto (c) del 4d).

## Chiusura della sessione del 13/12/2026: revisione del Lotto 4 e prossime attività

**Stato.** Fatti e committati i Lotti 0, 1 (a, b, c), 2 (a-f), 3 (a-d) e 4 (a-e; ultimo commit `2d68459`). Suite al 4e: 1743 passati, 2 saltati, nessun xfail. Restano fuori dai commit, di proposito, `.claude/` e le due immagini spostate (`Il_Vaso_Di_Pandora.jpg`, `Yahoo!.jpg`, Lotto 5).

**Revisione Opus del Lotto 4a-4e** (testo completo in `/home/marco/Sviluppo/_misure_mutant/revisione_lotto_04/REVISIONE.md`, mutazioni in `esito_mutazioni.md`). Nessun rilievo bloccante. I conteggi dei test e le «0 differenze» dei messaggi di commit sono confermati. 55 mutazioni, 51 intercettate. Rilievi, chiusi dal **Lotto 4g** (fatto il 14/12/2026, 4 commit, vedi la voce 4g sopra):
1. **Importante (4e):** la keyword «Seguace di tutti gli Apostoli» (*Orrore Vesticolare*; l'immagine dice «considerato un seguace di tutti e cinque gli Apostoli… può ricevere Doni da tutti gli Apostoli») non è riconosciuta da `e_seguace_di`/`apostolo_di` (`regole_associazione.py:34-57`). Il difetto precede il lotto, ma 4e ha tolto la visualizzazione della keyword in inventario, ordinamento, dettagli e validazione (`Creatore_Collezione.py` circa righe 2797, 3075, 3492, 3629). Correzione: `e_seguace_di` vero per ogni Apostolo con quella keyword; le funzioni di visualizzazione mostrano la keyword.
2. **Minore (4c):** due regole di `puo_attaccare` senza effetto con i dati attuali (tutti i Mortificator sono della Fratellanza). Toglierle non fa cadere nulla, salvo un test sul motivo del rifiuto. Correzione: test con un Mortificator sintetico di altra fazione, oppure togliere il ramo irraggiungibile. Domanda aperta all'utente: la regola Mortificator deve valere indipendentemente dalla fazione?
3. **Minore (4c):** `test_assassino_non_basta_per_attaccare_chiunque` afferma che un Assassino Mishima non attacca la Fratellanza; l'immagine del Ninja dice «Può Attaccare qualsiasi guerriero» e il regolamento (righe 261, 464) dice che gli Assassini attaccano chiunque. Il comportamento sbagliato precede il lotto e non ha effetti sui mazzi. Correzione: il test controlla solo che il Ninja non passi dal ramo Mortificator, e si apre una voce per la regola di Ninja e Shadow Walker.
4. **Minore (4a):** il ×1,5 di `Creatore_Mazzo.py` circa 1499 non è provato dove si applica (mutazione sopravvissuta). Serve un test sul punteggio di una carta «Solo Personalita» con e senza una Personalità nel mazzo.
5. **Minore (4a):** in `Equipaggiamento.py` circa 205 il commento dice «bonus» ad Armatura, il codice usa `!= 0` (il Giubbotto Antiproiettile, A −4, finisce in «armatura»). Allineare il commento e aggiungere il Giubbotto al test sulle carte reali.
6. **Minore (4d):** `determina_orientamento_collezione` (`Creatore_Collezione.py` circa 1253) filtra con l'elenco grezzo e non con `espansioni_effettive`. Oggi nessuno la chiama.
7. **Minore (4d):** `espansioni_effettive("Warzone")` (stringa sola) dà un errore illeggibile. Accettarla come elenco di un elemento oppure dare un TypeError chiaro.
8. **Minore:** letture duplicate. `estrai_apostolo_da_keywords` ripete il riconoscimento dal nome invece di usare `apostolo_di`; letture dirette di «Personalità» in `Oscura_Simmetria.py` (circa 223) e `Missione.py` (circa 197, 203).

Altre note della revisione: la creazione delle collezioni (`Creatore_Collezione.py` circa 730, 914, 961) filtra ancora per le sole espansioni elencate mentre i mazzi usano la cascata (da allineare quando la GUI passerà alla scelta singola «espansione più alta»). Le 17 carte con set «Sconosciuto» non entrano mai nelle collezioni generate dal programma, quindi l'impatto reale è nullo; si vede solo con collezioni costruite a mano dall'intero database.

**Prossime attività, in ordine proposto** (ognuna con Fase A e via libera dell'utente):
1. **Verifica, una per una, delle 17 carte con set «Sconosciuto»** (16 Speciali e 1 Arte): decisa dall'utente per una sessione successiva. Serve guardare ogni immagine e assegnare il set.
2. ~~**Lotto 4g:** i rilievi 1-8 sopra.~~ **Fatto il 14/12/2026** (4g-1, 4g-2, 4g-3 e 4g-4 per i rilievi della sua revisione; vedi la voce 4g in «Aggiornamenti in corso d'opera»). Restano annotate, non fatte: la collezione di soli OL senza Apostolo (Lotto C) e il campo `e_personalita` dei riepiloghi dei mazzi.
3. ~~**Lotto 4f:** 5.1.19 (rami che non leggono `valore_strategico` e `fondamentale`).~~ **Fatto il 14/12/2026** (4f-1 `da2af00`, 4f-2 `c5d7a89`; vedi la voce 4f in «Aggiornamenti in corso d'opera»). [Revisione del 4f chiusa dal 4f-3.] Da questo lotto restano: la **voce 5.1.26**, il **lotto dedicato a `BONUS_FONDAMENTALE` e al bilanciamento** (con la sessione di analisi dei valori, 14 carte con valore 10 non fondamentali), e le voci che non tornano annotate nella voce 4f.
4. ~~**Lotto E:** correzione di `editor_carte_gui._sostituisci_span` (offset in byte usati come indici di carattere, `splitlines`); esporre `requisiti_espansione` nell'editor.~~ **Fatto il 14/12/2026** (E-1 `4390958`, E-2 `4991fcf`, E-3 `9b04fbf`, E-4 `017dc39`, E-5; vedi la voce «Lotto E» in «Aggiornamenti in corso d'opera»). Resta fuori: `Creatore_Collezione.py` non applica `requisiti_espansione`.
5. **Lotto 3e (facoltativo; NON più urgente: dopo il 4f *Hellblaster* entra in 200 mazzi su 400 per la compatibilità, non per il ×1,3, vedi la revisione del 4f):** *Hellblaster* («Scarta Carta» ×1,3) ed *Elmetto Comando* («Incrementa Azioni»), dalla scansione semantica del 3d.
6. ~~**Le 4 Speciali con modificatore 0 che finiscono in «combattimento»** (*Goffaggine*, *Bersaglio Errato*, *Senza Tregua*, *Impalato*): da verificare a parte.~~ **Fatto il 15/12/2026** (vedi «Speciali con modificatore 0» in fondo).
7. **Lotti 5, 8, 6, 7, 9, 10, 11, 12** come da piano. Nel Lotto 5: K88/K112 con le due immagini ancora fuori dal commit, K92 Pistola Coagulante/Coaugulante (quale quantità e valore strategico tenere), compatibilità di *Jet Pack* e *Furga 750*, compatibilità di *Hellblaster* e *Combat Coordinator* [Inquisition] (vedi la voce «Revisione del Lotto 4f»), eccezione di Crenshaw Il Redentore (oggi per nome nel codice). Lotti 9 e 10: debiti di pesatura da proporre esplicitamente. Decisioni di sezione 7 ancora aperte: 7.1, 7.2, 7.3, 7.5 (parte non decisa), 7.6, 7.7.
8. **Da segnalare al wiki quando l'utente lo avvisa:** *Valerie Duval* è Bauhaus (commit `6a186b7`); omonime non toccate dalla regola K5 (*Mercenario*, *L'Arcinquisitore Nikodemus*); K122 «Veicolo» rinviata; nessuna keyword «Inquisitore» per *L'Inquisitore Massimo*; il testo di *Erwin Stahler* («Oscura Simmetria») da rileggere sull'immagine; i cinque testi che cambiano regole (*Invulnerabile*, *Hellhound*, *Comandante di Reparto*, *Membro del Clan*, *Supporto Tattico*); *Nimrod MK I* (un solo avversario, +4 S per azione) e *Il Cannone Automatico Nimrod* (due avversari, +3 S per attacco) sono carte distinte.

## Chiusura della sessione del 14/12/2026

**Stato.** In questa sessione sono stati fatti, rivisti dove indicato, committati e pushati su `origin/main`:
- **Lotto 4g** (4g-1 `11e2c8e`, 4g-2 `cdbbfd7`, 4g-3 `8003f6f`, 4g-4 `e466fcd` per i rilievi della revisione Opus): *Orrore Vesticolare* seguace di tutti gli Apostoli, letture uniche di Apostolo/Personalità/Nefarita, voce R-ASSASSINO (Lotto 9f).
- **Lotto 4f** (4f-1 `da2af00`, 4f-2 `c5d7a89` dati, docs `0132c42`, 4f-3 `f6a5e57` per i rilievi della revisione Opus, docs `04bf906`): 5.1.19 chiusa con la correzione B; voce 5.1.26 aperta.
- **Lotto E** (E-1 `4390958`, E-2 `4991fcf`, E-3 `9b04fbf`, E-4 `017dc39`, E-5 `7c7ea33`): bug di `_sostituisci_span` corretto e unificato con `applica_voci`; `requisiti_espansione` esteso a tutti e 9 i tipi di carta e modificabile nell'editor; la ricerca delle candidate ha trovato solo *Golgotha* [Base].

Suite finale: 2013 passati, 2 saltati, 4 xfail, 0 falliti. Golden e compatibilità invariati dal 4g in poi; i mazzi cambiano solo dove voluto (4g: Orrore nei mazzi con orientamento Apostolo; 4f: correzione B e *Legionario Benedetto*). Restano fuori dai commit, di proposito, `.claude/` e le due immagini spostate (Lotto 5). Le copie di lavoro in `_misure_mutant` sono state rimosse (restano relazioni, misure e script).

**Prossime attività, in ordine:**
1. ~~**Revisione Opus del Lotto E** (non ancora fatta: la sessione si è chiusa subito dopo E-5). Punti da guardare: inserimento della chiave nei 9 database, `valida_valore_campo`, la GUI a griglia; difetti preesistenti emersi e non toccati (`Equipaggiamento.from_dict` con `fondamentale` che diventa una tupla per una virgola, `to_dict`/`from_dict` non inversi per Equipaggiamento, `to_dict` di Speciale e Fortificazione che falliscono su oggetti creati da `from_dict`).~~ **Fatta il 15/12/2026** (vedi «Revisione del Lotto E» più sotto).
2. ~~Verifica delle 17 carte con set «Sconosciuto» (rinviata dall'utente il 14/12/2026).~~ **Fatta il 15/12/2026:** carte tolte dal database (vedi in fondo).
3. Lotto 3e (facoltativo), le 4 Speciali con modificatore 0, poi Lotti 5, 8, 6, 7, 9, 10, 11, 12 come al punto 7 della chiusura del 13/12; voce 5.1.26; lotto di bilanciamento dei valori (`BONUS_FONDAMENTALE`, 14 carte con valore 10 non fondamentali, ×10 alle carte legate all'Apostolo scelto); `Creatore_Collezione.py` e `requisiti_espansione`.

## Revisione del Lotto E (15/12/2026, VM osboxes)

**Esito: nessun difetto bloccante.** Letti i diff di E-1…E-4 (`4390958`…`017dc39`).
- **Suite su osboxes:** 2013 passati, 2 saltati, 4 xfail, 0 falliti (come alla chiusura del 14/12). Con `addopts = -q` in `pytest.ini`, `-q` sulla riga di comando toglie anche la riga di riepilogo.
- **Database:** nei 9 `Database_*.py` (876 carte) i quattro campi numerici e booleani hanno il tipo giusto e stanno in `LIMITI_CAMPI`; nessuna carta ha chiavi ripetute (l'editor scriverebbe la prima occorrenza, Python usa l'ultima).
- **Inserimento della chiave (punto 1):** prova su una copia dei database, carta per carta in tutte e 9 le tipologie: inserimento di `requisiti_espansione` (`["Golgotha"]`, `["Inquisition", "Warzone"]`, `[]`) e riscrittura di `quantita`, poi svuotamento a `[]` e nuova scrittura. 876 su 876 riuscite, valori riletti corretti; `["Apocalypse"]`, una stringa sola, valori ripetuti e `[None]` rifiutati.
- **Dal database al mazzo:** le fabbriche dei 9 moduli passano tutte da `from_dict`, che legge il campo; `filtra_carte_per_espansioni` lo applica a ogni tipo. `Creatore_Collezione.py` resta fuori, come già annotato (punto (c) del 4d).
- **`valida_valore_campo` (punto 2):** corretta; il parametro `tipologia` non è usato.
- **GUI a griglia (punto 3):** corretta. Limite non raggiungibile oggi: un requisito presente nel database ma senza casella (per esempio «Apocalypse» scritto a mano) verrebbe sovrascritto, senza avviso, salvando un qualunque altro campo della carta, perché `salva_modifiche` confronta il valore del database con le caselle spuntate.
- **Difetti preesistenti del 14/12, ridimensionati:**
  - la virgola su `fondamentale` stava in un blocco irraggiungibile dopo il `return` di `Equipaggiamento.from_dict`: blocco eliminato (commit `95307c4`, suite invariata);
  - `to_dict`/`from_dict` non inversi (Equipaggiamento, Speciale, Fortificazione): nessun chiamante di `to_dict` in `source/` o `strumenti/`, quindi latenti.
- **Da tenere presente per il Lotto 5:** `Equipaggiamento.from_dict` non carica `compatibilita` (`compatibile_con`, `equipaggiamenti_richiesti`), che lo leggeva solo nel blocco eliminato. 14 equipaggiamenti hanno `compatibile_con` non vuoto nel database; oggi nessuna logica legge questi attributi dell'oggetto.
- **Igiene del repo:** 47 file `.pyc` erano tracciati (committati prima della regola di `.gitignore`) e i test li riscrivevano, sporcando l'albero su ogni macchina: tolti dall'indice (commit `1a755b0`), restano su disco.
- **Wiki:** `WIKI_LLM_DOOMTROOPER` non c'è su osboxes. Servono il wiki: Lotti 5, 8, 6, 7, 9, 10, 11, 12 e voce 5.1.26. Non serve: verifica delle 17 carte «Sconosciuto».

**Prossime attività:** invariate dal punto 2 della chiusura del 14/12 (verifica delle 17 carte con set «Sconosciuto», poi il punto 3). Aggiornate più sotto.

## Carte con set «Sconosciuto»: tolte dal database (15/12/2026, VM osboxes)

**Esito della verifica.** La verifica prevista («guardare ogni immagine e assegnare il set») non era possibile: nessuna delle 17 carte ha una scansione, né in `image/` né altrove sulla macchina (già annotato in `VERIFICA_VINCOLI_2026-08-03.md` e, per *Guarire*, in `AUDIT_DATABASE_CARTE_CORREZIONI.md`).

- **Dati anomali:** le 16 Speciali formavano un blocco unico (`Database_Speciale.py`, ex righe 3908-4469, dal commit `310973e` del 15/09/2025); tutte e 17 erano «Common», senza `numero_carta`.
- **DoomtrooperDB** ([doomtrooperdb.com/it](https://doomtrooperdb.com/it), già doomtrooperdb.altervista.org): le liste complete degli 8 set (Doomtrooper, Inquisition, Warzone, Mortificator, Golgotha, Apocalypse, Paradise Lost, Promo; 1104 carte) sono state confrontate con tutti i 17 nomi.
  - 16 nomi non esistono; ci sono solo titoli simili di carte diverse (*Appropriazione*, *Giurare Vendetta*, *Fuoco di Sbarramento*, *Mercato in Rialzo*/*Ribasso*…).
  - *Trasferimento* esiste in Paradise Lost, ma con un altro effetto: la carta vera sposta i propri guerrieri, la nostra prendeva un guerriero avversario.
  - Controlli positivi: *Appropriazione* (Inquisition) e *Trasferimento Truppe* (Warzone) sono stati trovati.
- **Conclusione:** carte inesistenti, probabilmente generate alla creazione del database.

**Decisione dell'utente (opzione A):** togliere le 17 carte.
- Arte: *Guarire*.
- Speciali: *Appropriazione Indebita*, *Contrattacco*, *Sbarramento D'Artiglieria*, *Campo Di Sterminio*, *Incontro Ravvicinato*, *Intimidazione*, *Vendetta*, *Trasferimento*, *Mercato Nero*, *Colpo Sporco*, *Ricerca E Distruzione*, *Promozione Sul Campo*, *Copertura Di Fuoco*, *Azione Concertata*, *Dichiarazione Di Guerra*, *Disinformazione*.

**Fatto:**
- **Database:** voci intere tolte con uno script `ast` (`~/Sviluppo/_misure_mutant/carte_sconosciute/rimuovi.py`, sulla VM): 561 righe cancellate, nessuna aggiunta. Arte passa da 70 a 69 carte, Speciale da 342 a 326.
- **`test/test_testo_contro_vincoli.py`:**
  - `VINCOLI_NON_IMPOSTI` è vuoto (le due voci erano *Intimidazione* e *Promozione Sul Campo*);
  - `test_le_carte_fuori_espansione_restano_note` (== 17) diventa `test_nessuna_carta_fuori_espansione` (nessuna carta fuori da `ESPANSIONI_NOTE`).

**Misure** (`~/Sviluppo/_misure_mutant/carte_sconosciute/prima` e `dopo`, sulla VM):
- `potenze`, `fascia1` e `redistrib` sono identici.
- `validate`: 0 FALLITE.
- `compat`: spariscono solo le 238 righe delle 17 carte (17 × 14 guerrieri del campione), nessun'altra cambia.
- `punteggi`: spariscono solo le 17 carte; min, max, mediana e numero di valori distinti sono invariati.
- **Mazzi carta per carta** (`mazzi.py`: collezione completa e collezioni generate; 4 scenari Base, Inquisition, Golgotha e «tutte»; più semi; 56 mazzi): identici, stessa impronta md5.
- **Suite:** 1993 passati, 3 saltati, 4 xfail, 0 falliti. Rispetto a 2013/2 mancano solo i 18 test parametrici sulle carte tolte e le 2 sentinelle di `VINCOLI_NON_IMPOSTI`, che ora è un parametro vuoto e quindi un test saltato.

~~Da fare sul notebook: confermare con il wiki (`RAW/carte_MD/`) che nessuna delle 17 esiste. Se una esistesse, ripristinarla da `git show 0b9bb7d:source/data_base_cards/Database_Speciale.py` (o `Database_Arte.py`) e assegnarle il set. Da segnalare al wiki, se le cita.~~ **Fatto il 16/12/2026 sul notebook:** nessuna delle 17 ha immagine o scheda in `RAW/carte/` e `RAW/carte_MD/`; il wiki le elenca già tutte come «non è su nessun foglio di set: probabilmente inventata» (`wiki/_lavoro/confronto_db/RICONCILIAZIONE.md`, righe 108-128; `wiki/_lavoro/rarita/RARITA.md`). Nulla da ripristinare né da segnalare al wiki. Sul notebook anche: suite 2031 passati, 3 saltati, 4 xfail; `applica_voci --a-secco` su tutti i lotti 499 già applicate, 0 saltate; i testi del wiki di *Goffaggine*, *Bersaglio Errato!*, *Impalato* e *Senza Tregua* coincidono con le correzioni delle Speciali con modificatore 0.

**Prossime attività, in ordine:**
1. ~~Lotto 3e (facoltativo).~~ **Fatto il 16/12/2026** (vedi «Lotto 3e» in fondo).
2. ~~Le 4 Speciali con modificatore 0.~~ **Fatto il 15/12/2026** (vedi sotto).
3. Lotti 5, 8, 6, 7, 9, 10, 11, 12 (servono il wiki, quindi il notebook o una copia del wiki su osboxes) e voce 5.1.26.
4. Lotto di bilanciamento dei valori.
5. `Creatore_Collezione.py` e `requisiti_espansione`.

## Speciali con modificatore 0 (15/12/2026, VM osboxes)

**Problema.** *Goffaggine*, *Bersaglio Errato*, *Impalato* e *Senza Tregua* avevano un solo effetto «Modificatore» con valore 0. `Speciale.modifica_principale_effettuata` dava loro la categoria «combattimento» per il pareggio a 0 (lo stesso difetto della 5.1.14 negli Equipaggiamenti); la categoria pesa nel punteggio tramite `DISTRIBUZIONE_SPECIALE` (×1,12 per combattimento/sparare/armatura, ×1,64 per azioni).

**Testi letti sulle immagini.**

| Carta | Effetto stampato |
|---|---|
| *Goffaggine* | devia su un alleato un colpo corpo a corpo |
| *Bersaglio Errato!* | devia su un alleato un colpo d'arma da fuoco |
| *Impalato* | +X in A, con X il V base dell'impalato |
| *Senza Tregua* | C base del Mortificator ×3 |

**Decisione dell'utente: opzione B.** *Impalato* resta un bonus d'armatura e *Senza Tregua* uno di combattimento, tramite il vocabolario dei valori speciali. Valore nuovo `"+X"`, peso +5 nella potenza, correzione di «raddoppiato» nello stesso lotto.

**Fatto:**
- **Vocabolario:** `VALORI_SPECIALI_MODIFICATORI` passa da `Creatore_Mazzo.py` a `source/logic/vocabolario_potenza.py`, che non importa nulla dal progetto, così lo legge anche `Speciale.py`. Si aggiungono:
  - `e_valore_speciale_modificatore`;
  - `VALORE_EQUIVALENTE_SPECIALE = 5`, il minimo della fascia «molto forte».

  Valori: `"raddoppiat"`, che ora copre anche «raddoppiato» di *Armatura Biologica*; `"uguale alla più elevata"`; `"x3"`; `"+x"`, nuovo. Prima di aggiungerli è stato verificato che nessun altro `valore` dei 9 database contenga queste sottostringhe.
- **`Speciale.modifica_principale_effettuata`:**
  - un valore del vocabolario su C/S/A vale 5;
  - senza bonus positivo la carta è «azioni».

  Cambiano solo *Goffaggine* e *Bersaglio Errato* (combattimento → azioni) e *Impalato* (combattimento → armatura); *Senza Tregua* resta «combattimento». Confronto carta per carta delle 326 Speciali.
- **`_calcola_potenza_carta_stats`** (Speciale, Arte, Oscura Simmetria): un valore del vocabolario vale ±5, con il segno del bersaglio. Prima «x3» era letto come +3 (la prima cifra) e «+X» non contava. Arte e Oscura Simmetria non hanno valori del vocabolario: punteggi invariati.
- **Dati** (`strumenti/correzioni/lotto_speciali_mod0.json`, 4 voci, aggiunto a `ORDINE_LOTTI` e al README):
  - SM0-01: *Senza Tregua* `effetti[0].valore` 0 → `"x3"`;
  - SM0-02: *Senza Tregua* `bersaglio` «Guerriero Avversario» → «Qualsiasi Guerriero» (la carta si gioca «su un qualsiasi Mortificator»; il bersaglio avversario capovolgeva il segno nella potenza);
  - SM0-03: *Impalato* `effetti[0].valore` 0 → `"+X"`;
  - SM0-04: *Bersaglio Errato* `effetti[0].condizioni` «arma da corpo a corpo» → «arma da fuoco o fuoco/corpo a corpo».

  La rigiocata a secco di tutti i lotti dà 499 voci già applicate, 0 saltate.
- **Test:** `test/test_speciali_modificatore_zero.py`, 38 test (carte reali e sintetiche, vocabolario, potenza, segno). 8 mutazioni su 8 intercettate.

**Misure** (`~/Sviluppo/_misure_mutant/speciali_mod0/`, sulla VM):
- 56 mazzi carta per carta: identici. Le quattro carte non entrano in questi mazzi né prima né dopo; per esempio, nel mazzo Golgotha con la collezione completa *Bersaglio Errato* è 45ª su 312 Speciali e ne servono 23.
- `compat`, `fascia1`, `redistrib`, `validate`: identici.
- `potenze`: cambia solo *Armatura Biologica* (6,0 → 7,17), con `potenze_golden.json` rigenerato su quella sola riga.
- `punteggi`: cambiano solo *Impalato* e *Senza Tregua* (2,0 → 5,25).
- **Suite:** 2031 passati, 3 saltati, 4 xfail, 0 falliti.

**Resta, per il Lotto 6 (statistiche ed effetti):** 7 Speciali classificate «azioni» per valori non interi o effetti misti:
- valori scritti come testo: *Riconoscimento*, *Onorificenza* (`'+3'` S e `'+1'` V), *Menzione D'Onore* (`'+3'` C e `'+1'` V);
- valori descrittivi: *Rinforzi* (`'7D per compagno'`), *Lotta Senza Quartiere* (`'2D extra per attacco'`);
- valori vuoti: *Frenesia Dei Necromutanti*, *Baratro*.

**Per il Lotto 5:** *Senza Tregua* («su un qualsiasi Mortificator») non ha ancora una restrizione «Solo Mortificator».

## Lotto 3e (16/12/2026, notebook)

**Voci** (`strumenti/correzioni/lotto_03e.json`, dalla scansione semantica del Lotto 3d, punto 1a; testi riletti sul wiki, `RAW/carte_MD/Equipaggiamento/`):
- L3E-01: *Hellblaster* [Inquisition] `abilita_speciali[1].nome` «Modifica Azione» → «Scarta Carta» («Spendendo un'Azione, puoi scartare una Fortificazione in gioco», come *Icarus*);
- L3E-02: *Hellblaster* `abilita_speciali[1].tipo_attivazione` «Azioni» → «Carte» (tipo sotto cui il vocabolario conosce «Scarta Carta», 5.1.15);
- L3E-03: *Elmetto Comando* [Warzone] `abilita_speciali[0].nome` «Modifica Azione» → «Incrementa Azioni» («un'azione extra di combattimento ogni turno»; tipo Azioni invariato).

Applicate 3, saltate 0. Decisione dell'utente: approvate le tre voci; lotto piccolo, senza revisione Opus (il flusso sviluppatore/revisore riprende dal Lotto 5).

**Misure** (`~/Sviluppo/_misure_mutant/lotto_03e/`, copie prima/dopo):
- `potenze`: cambiano solo *Hellblaster* 13,2 → 15,6 e *Elmetto Comando* 1,1 → 1,3; golden rigenerato su quelle due righe.
- `compat` (istantanea, tutte le carte × tutti i guerrieri), `validate`, `punteggi`, `fascia1`, `redistrib`: identici.
- Mazzi (`lotto_04g/mazzi.py`, 9 scenari × 20 semi, 80 carte): 2 su 180 cambiati (*tutte_fazioni_Mortificator* e *tutte_fazioni_Algeroth*, seme 3: una copia di *Hellblaster* al posto di *Nazgaroth*). *Hellblaster* era già in 180/180 mazzi (copie 358 → 360); *Elmetto Comando* in 0 mazzi prima e dopo («Solo Comandanti»).
- **Suite:** 2031 passati, 3 saltati, 4 xfail, 0 falliti. `lotto_03e.json` aggiunto a `ORDINE_LOTTI` (`test/test_applica_voci.py`): senza, la rigiocata salta L3-T-10.

**Non toccato:** la compatibilità di *Hellblaster* («Associabile a qualsiasi Veicolo dell'Oscura Legione») resta per il Lotto 5, come già annotato.

**Prossime attività, in ordine:** Lotto 5 (5a fatto il 16/12/2026, vedi sotto; restano 5b e 5c), poi 8, 6, 7, 9, 10, 11, 12 e voce 5.1.26; lotto di bilanciamento dei valori; `Creatore_Collezione.py` e `requisiti_espansione`.

## Lotto 5a (16/12/2026, notebook)

Compatibilità di Equipaggiamenti e Reliquie (K59, K80-K88, K92, K140-K142). Quattro commit, nessun push: 5a-1 (strumento), 5a-2 (codice), 5a-3 (dati), 5a-4 (spostamento del Vaso, doppione, golden, piano). Proposta completa, con le misure della fase di progetto: `~/Sviluppo/_misure_mutant/lotto_05a/PROPOSTA.md`.

**Codice**
- `applica_voci.py` legge il nome `DOOMTROOPER` (`NOMI_NOTI`, confrontato da un test con `Guerriero.DOOMTROOPER`); senza, le 7 voci su `fazioni_permesse: DOOMTROOPER` restavano saltate (D12).
- `valuta_restrizioni` (`regole_associazione.py`): un solo ramo «Solo <keyword>» con elenco chiuso `KEYWORD_DI_GRUPPO_RISERVATE` (`Mortificator`, `Tutore`, `Arcangelo`, `Membro del Clan`, al singolare), e il ramo «Assegnabile a guerrieri con V >= N» (V stampato, E7a). «Solo Mishima» e simili restano ignorate come prima (D1, D2).
- `Reliquia.from_dict`: i prefissi «Solo » e «Assegnabile a guerrieri con V » non sono più segnalati come corporazione sconosciuta (D11). `Equipaggiamento.from_dict` e il campo `compatibilita` non toccati: il modello si decide al 7c (D10).

**Dati** (`lotto_05a.json`, 49 voci applicate, 0 saltate; `lotto_05a_k88_k92.json`, 4 voci applicate, 0 saltate; *Il Vaso Di Pandora* [Mortificator] come Equipaggiamento scritta a mano, approvata)
- K59: 9 Equipaggiamenti dei Mortificator «Solo Mortificator», *Icarus* «Solo Arcangelo»; K80: *Combat Coordinator* [Inquisition] «Solo Tutore» (D4); K81: *Lanciafiamme Tormentor* «V <= 5»; K82: *Armatura Benedetta* senza fazione e «Solo Doomtrooper».
- K83: *HMG MK.XIXB Charger*, *Southpaw Imperiale*, *Il Cannone Automatico Nimrod* [Base], *Retine Cibernetiche* Generica; K84: *Fuoristrada GT B52*, *Necromower*, *Nimrod MK I* [Inquisition], *Spada E Pistola Punisher*, *Ticker* da `DOOMTROOPER` a «Solo Doomtrooper» (126 compatibili, con i 5 Cultisti ed *Erwin Stahler*); K85: *Klein Helitek Dragonfly* Bauhaus; K86: *Bauhaus Great Infurior* Generica; K87: 9 `tipo` (D7, `categoria_arma` non toccata).
- Fuori catalogo, decisione dell'utente del 16/12 (D8): *Incrociatore Leggero Lancelot* [Warzone] e *TA 6500 Cybermech* Generica (120 → 187). **Da riferire al wiki** (non sono voci del catalogo).
- K140: *Liber Ereticus* «V >= 6» e keyword «Eretico» tolta; K141: *Armatura Del Vero Assassino* «Solo Doomtrooper»; K142: `keywords_richieste` vuote in quattro Reliquie (la condizione «se sei un Famoso Collezionista» è sempre vera, vedi K111).
- K88/K92: *Il Vaso Di Pandora* spostato da Fortificazione a Equipaggiamento (Oscura Legione, `quantita` 0, potenza 2,475 provvisoria fino al Lotto 6), con l'immagine spostata in `image/Equipaggiamento/` nello stesso commit; tolto il doppione *Pistola Coagulante*, su *Pistola Coaugulante* `quantita` 0 → 6 e `valore_strategico` 1 → 4, `tipo` invariato (D5).

**Misure** (`~/Sviluppo/_misure_mutant/lotto_05a/`, prima = HEAD `8db435b`, dopo = repository reale)
- `compat` (tutte le carte × 187 guerrieri): 31 carte cambiate. I 9 Equipaggiamenti dei Mortificator 187 → 4; *Combat Coordinator* 66 → 1; *Icarus* 21 → 1; *Lanciafiamme Tormentor* 66 → 24; *Armatura Benedetta* 21 → 126; le cinque carte K84 e *Armatura Del Vero Assassino* 120 → 126; *Liber Ereticus* 10 → 11; *HMG*, *Southpaw*, *Il Cannone Automatico Nimrod*, *Retine Cibernetiche*, *Bauhaus Great Infurior*, *Lancelot*, *Cybermech* → 187; *Dragonfly* 120 → 19; *Il Vaso Di Pandora* Fortificazione 66 → Equipaggiamento 66. *Hellblaster* invariato.
- `potenze`: cambiano solo 3 righe del golden (+ *Equipaggiamento|Il Vaso Di Pandora* 2,475; − *Equipaggiamento|Pistola Coagulante* 1,3; − *Fortificazione|Il Vaso Di Pandora* 0); *Pistola Coaugulante* non cambia potenza nonostante il valore strategico 4.
- Mazzi (180: 9 scenari × 20 semi): tutti cambiati (il flusso casuale diverge), quindi si leggono le presenze: *Combat Coordinator* 180 → 12 (copie 360 → 24); *Hellblaster* 180 → 180; *Armatura Del Vero Assassino* 32 → 36 (misura del 5a-4: è la somma di due movimenti opposti, la perdita dei mazzi Doomtrooper con il ×4 e l'ingresso nei mazzi dell'Oscura Legione con un Cultista; dopo il 5a-5 vale 68, vedi «Revisione del Lotto 5a»); *Armatura Composita* 5 → 84; *Braccio Cibernetico* 26 → 140; *AC-40 Justifier* 93 → 172; *Sherman.74 Modello 13 Bolter* 0 → 24; *Arsenale Infame* 90 → 58; *Globo Dei Servi Minori* 102 → 70; *Pergamena D'Invocazione Sacrilega* 54 → 34. Scenario Eretico (40 mazzi): *Armatura Del Vero Assassino* 9 → 0 (poi riportata a 9 dal 5a-5), *Combat Coordinator* 40 → 0, *Hellblaster* 40 → 40. **Mancavano gli scenari di soli Doomtrooper**: li ha aggiunti la revisione (`mazzi_extra.py`). Il «dopo» sul repository reale coincide con quello misurato sulla copia in fase di progetto (0 mazzi diversi); *Lancelot* e *Cybermech* non compaiono in nessun mazzo, prima e dopo.
- **Suite:** 2123 passati, 3 saltati, 4 xfail, 0 falliti (prima del lotto: 2031). `validate.py`: 0 FALLITE. 16 mutazioni su 16 intercettate: 3 sullo strumento (ramo `Name` spento, lista incompleta, qualunque nome), 5 sul codice (`>=` → `>`, elenco aperto, manca «Membro del Clan», ramo keyword spento, `Reliquia.from_dict` senza i prefissi), 5 sui dati (Mortificator senza restrizione, Tormentor V <= 6, Liber V >= 5, *Lancelot* non Generica, *Jet Pack* tipo sbagliato), 3 sui dati dello spostamento (Vaso Generica, *Pistola Coaugulante* `quantita` 0, immagine del Vaso mancante).
- Aggiornati i test che fotografavano il vecchio stato: `test_lotto4b_orientamento_doomtrooper.py` (il *Cannone Nimrod* è Generica: sostituito da *AH_UH-19 Mitraglia Guardiano*), `RESTRIZIONI_IGNORATE` (tolti «Tutore» e «Arcangelo»), golden, `ORDINE_LOTTI`.

**Effetti da tenere presenti**
- D9 (**rivista il 16/12/2026, opzione B, vedi «Revisione del Lotto 5a»**): la decisione originale accettava la perdita del bonus ×4 di «Solo Doomtrooper» con `fazioni_permesse` vuota, su una misura senza scenari di soli Doomtrooper (la sola cifra citata era *Armatura Del Vero Assassino* 9 → 0 mazzi Eretico). Con quegli scenari l'effetto era molto più ampio (*Ticker* 20 → 0 mazzi DT_Capitol, *Nimrod MK I* 16 → 0, *Necromower* 2 → 0); il 5a-5 lo corregge in codice.
- D3: il legame di *Hellblaster* «serve un Veicolo dell'Oscura Legione nel mazzo» resta per il Lotto 7c, insieme al modello di `compatibilita` (14 carte con `compatibile_con`, tre significati diversi).
- K111 (chiarimento dell'utente): i giocatori sono SEMPRE abilitati a usare Reliquie e Warzone, quindi la condizione «se sei un Famoso Collezionista» del *Liber Ereticus* è sempre soddisfatta (in 5a corretta solo la soglia V, K140, e K142). Le carte *Famoso Collezionista* e *Grande Stratega* vanno escluse dalla creazione di mazzi E di collezioni: lo fa il **Lotto 5b**, non fatto qui.
- Tema a parte: tutti gli Equipaggiamenti dei set Mortificator (17) e Golgotha (5) hanno `quantita` 0 e non entrano mai nelle collezioni generate.

**Prossime attività, in ordine:** Lotto 5b (K111 compreso, *Yahoo!* K112) e 5c (le misure dei mazzi di entrambi devono includere gli scenari di soli Doomtrooper: `~/Sviluppo/_misure_mutant/revisione_lotto_05a/script/mazzi_extra.py`), poi 8, 6, 7 (7c: `compatibilita` e *Hellblaster*), 9, 10, 11, 12 e voce 5.1.26; lotto di bilanciamento dei valori; `Creatore_Collezione.py` e `requisiti_espansione`.

## Revisione del Lotto 5a (16/12/2026, notebook)

Revisione Opus dei commit `8db435b..ece1ab3` (relazione: `~/Sviluppo/_misure_mutant/revisione_lotto_05a/REVISIONE.md`). **Esito: non bloccante per codice e dati.** Le 53 voci e la carta nuova corrispondono al testo stampato, la matrice di compatibilità cambia su 31 carte tutte spiegate da una voce, il rigioco delle voci su `8db435b` dà lo stesso database (salvo il Vaso scritto a mano), la suite è verde a ogni commit. Un rilievo importante sulla misura, cinque minori; correzioni nel commit **5a-5**.

**Rilievi e cosa è stato fatto**
1. **D9 (importante).** Il lotto aveva portato a `fazioni_permesse: []` + «Solo Doomtrooper» otto Equipaggiamenti e l'*Armatura Del Vero Assassino*. La selezione (`Creatore_Mazzo.py`, `doomtrooper_dedicata` legge solo `fazioni_permesse`) non li vedeva più come carte dei Doomtrooper e toglieva loro il ×4 (×10 con l'orientamento). Misura del revisore (8 scenari × 20 semi di soli Doomtrooper e misti, presenze prima → dopo il 5a-4): *Ticker* [Base] 20 → 0 (DT_Capitol), 20 → 0 (DT_Bauhaus_Warzone), 19 → 0 (DT_Imperiale), 7 → 0 (DT_solo); *Nimrod MK I* [Inquisition] 16 → 0, 16 → 0, 7 → 0; *Necromower* [Inquisition] 2 → 0; *Armatura Del Vero Assassino* fuori dai mazzi multi-fazione (*tutte_fazioni_Mortificator* 11 → 0, *tutte_fazioni_Algeroth* 12 → 0, *tutte_Inquisition* 9 → 0, *DT_FR* 14 → 1) e dentro quelli dell'Oscura Legione con un Cultista (0 → 17, 0 → 17, 0 → 2). **Decisione dell'utente: opzione B**: nella selezione una carta con fazioni vuote e «Solo Doomtrooper» vale come una carta con le sette fazioni. **Fatto (5a-5):** una funzione unica `fazioni_per_la_selezione` in `regole_associazione.py` (con `restrizioni_della_carta` e `riservata_ai_doomtrooper`, che leggono la restrizione dove la tiene ogni tipo: `restrizioni_guerriero` per l'Equipaggiamento, `restrizioni.corporazioni_specifiche` per la Reliquia, `restrizioni` come lista per la Speciale) usata da `seleziona_carte_supporto` e da `seleziona_carte_casuali_per_tipo` (carte «orientate» delle collezioni). Non cambia le carte che hanno già fazioni (*Lancia Castigator* Generica, *Corrotto Dal Male* Oscura Legione) né «Solo Doomtrooper o Eretici». Dopo il 5a-5: *Ticker* 20/20/19/7, *Nimrod MK I* 16/16/7, *Necromower* come prima, *Armatura Del Vero Assassino* nei mazzi Doomtrooper e multi-fazione ai valori di prima (14, 9, 11, 12; scenario Eretico 9). **Resta com'è** lo spostamento dell'*Armatura* verso i mazzi dell'Oscura Legione con Cultisti (0 → 17): è l'effetto legale di K141; il peso delle 2-3 copie della stessa carta per un solo Cultista è della voce 5.1.26. Il «32 → 36» del 5a-4 era la somma delle due correnti; dopo il 5a-5 vale 68 sui 180 mazzi (36 più i 32 mazzi multi-fazione recuperati).
2. **Test del 5a-2 più deboli di quanto dichiaravano.** Rafforzati: il V stampato con un modificatore applicato (`applica_modificatore("valore", 3)`: un guerriero V 5 resta escluso da «V >= 6»), la soglia a due cifre («V >= 10», positivo e negativo), il plurale e la minuscola («Solo Tutori», «Solo tutore»…) restano ignorati come keyword di gruppo (D1: elenco chiuso, singolare), un test sulla voce a mano del Vaso (set, tipo, rarità, fazione, testo, `from_dict`). Le mutazioni A1, A2, A4, B2 del revisore ora sono intercettate.
3. ***Pistola Coaugulante* [Inquisition]**: `abilita_speciali[0].costo_attivazione` 0 → 1 («al costo di un'Azione»; il doppione tolto aveva 1), voce `lotto_05a_revisione.json` (1 applicata, 0 saltate). La potenza non cambia.
4. **Documenti.** Nota di rimando in `AUDIT_DATABASE_CARTE_CORREZIONI.md` §10 (dal 16/12/2026 si tiene *Pistola Coaugulante*, K92/D5); D9 e la riga delle misure dei mazzi corrette nella sezione Lotto 5a; le misure dei lotti 5b e 5c includono gli scenari di soli Doomtrooper.
5. **`applica_voci.py`**: il controllo «cambia solo il punto indicato» (`_radice_come_atteso`) ora legge anche i nomi di `NOMI_NOTI`, perfino dentro un dizionario o una lista (L5A-42: `restrizioni.fazioni_permesse` della Reliquia), come `_letterale_di`; prima il controllo veniva saltato. Test relativi.
6. **Piccolezze:** tolto l'import inutilizzato di `DOOMTROOPER` in `Database_Equipaggiamento.py` (resta usato nelle altre banche dati) e aggiunta la riga vuota che mancava prima di *Armatura Benedetta*.

**Non toccato (come indicato):** `livello_minimo` del *Liber Ereticus* (campo morto che ripete «V >= 6»), le due forme di «Solo Doomtrooper» (`[]` e `["Generica"]` di *Lancia Castigator*, equivalenti), i messaggi dei commit già fatti.

**Portata della regola.** Vale per ogni carta con fazioni vuote e «Solo Doomtrooper», non solo per le sei del lotto: anche *Autogyro*, *Giubbotto Antiproiettile*, *Armatura Benedetta* (Equipaggiamenti) e le Speciali *Disperso In Azione*, *Lealtà*, *Licenza Premio*, *Operatore Qualificato* (`fazioni_permesse: []`), che hanno già la forma che il K94 darà alle altre Speciali (5b). Nessuna di queste compare in un mazzo, né prima né dopo, nei 340 mazzi misurati: l'effetto non è osservabile oggi.

**Misure del 5a-5** (`~/Sviluppo/_misure_mutant/lotto_05a5/`; presenze totali prima del 5a `8db435b` → dopo 5a-4 → dopo 5a-5).
- Compatibilità (istantanea, tutte le carte × 187 guerrieri) e potenze: identiche al 5a-4 (0 carte cambiate).
- `mazzi_extra.py`, 8 scenari × 20 semi, 160 mazzi: *Ticker* 66 → 0 → 66 (copie 123 → 0 → 123); *Nimrod MK I* 39 → 0 → 39; *Necromower* 2 → 0 → 4 (rumore del generatore: 2 mazzi in più nello scenario DT_Capitol); *Armatura Del Vero Assassino* 117 → 95 → 117 (copie 293 → 247 → 293); *Combat Coordinator* 40 → 0 → 0 (effetto voluto di K80).
- `mazzi.py`, 9 scenari × 20 semi, 180 mazzi: *Armatura Del Vero Assassino* 32 → 36 → 68 (copie 45 → 88 → 133: rientra nei mazzi multi-fazione e resta nei mazzi dell'Oscura Legione con Cultisti); *Combat Coordinator* 180 → 12 → 12; le altre carte del 5a-4 non cambiano (*Braccio Cibernetico* 140, *AC-40 Justifier* 172, *Armatura Composita* 84). Scenario Eretico (40 mazzi): *Armatura Del Vero Assassino* 9 → 0 → 9, *Combat Coordinator* 40 → 0 → 0.
- **Suite:** vedi il messaggio del commit. **Mutazioni:** tutte intercettate (9 sulla regola «Solo Doomtrooper», 4 del revisore, 3 su `applica_voci.py`).

## Lotto 5b (16/12/2026, notebook)

Compatibilità di Speciali, Arti e Oscura Simmetria (K94-K100, K111-K115, K120, K125, K126, K130). Quattro commit, nessun push: **5b-1 `4ba922e`** (codice: vocabolario e Arte), **5b-2 `0f1970a`** (dati), **5b-3 `bffa85a`** (*Yahoo!*), **5b-4** (K111, piano e documenti: il commit che contiene questa sezione). Proposta con le misure della fase di progetto: `~/Sviluppo/_misure_mutant/lotto_05b/PROPOSTA.md`; misure della fase B: `~/Sviluppo/_misure_mutant/lotto_05b/B_*`.

**Decisioni dell'utente (16/12/2026, tutte le raccomandazioni della proposta)**
1. **K111**: opzione B, lista `CARTE_NON_DA_COSTRUIRE` (*Famoso Collezionista*, *Grande Stratega*) in `regole_associazione.py`, non un campo della carta. Escluse dal mazzo (`seleziona_carte_supporto`), dal pool delle collezioni (`seleziona_carte_casuali_per_tipo`) e dal calcolo dei limiti (`calcola_numero_carte_assegnabili`: le loro 21+12 copie non contano più). Collezioni già salvate non migrate (il costruttore di mazzi le ignora, il visualizzatore le mostra). `ha_grande_stratega` in `Warzone.py` non toccato.
2. **K115**: opzione (c). *Ripudio* resta «Tutte le Discipline»; cambia solo la compatibilità in `Arte.py` (la lancia chi dichiara un'abilità di Arte, 14 → 25 guerrieri). Nessun valore nuovo di `DisciplinaArte`; un test fissa che *Ripudio* è l'unica carta con quel valore.
3. **K96**: vocabolario nuovo «Non utilizzabile su membri <Fazione>», elenco chiuso (`Fazione.value` senza Generica; un refuso resta ignorato), più «Solo Doomtrooper» sulle tre carte K96; le stringhe vecchie di *Nota Efficienza* sostituite.
4. **K98 parziale**: «Solo Mortificator» su *Il Labirinto Della Morte*, *Nascosto*, *Santo Protettore*, *Senza Tregua*; *Tecnologia Scadente* [Mortificator] e *Soccorso Estremo* [Golgotha] restano senza restrizione (riguardano il guerriero avversario, 5.1.7).
5. **K100**: tolta «Solo Necromutanti» da *Frenesia Dei Necromutanti* (1 → 66 compatibili).
6. **K101** (*Maestro Corrotto*): **non toccato, rinviato al Lotto 7e con la 5.1.21.** Sonda del 5b (`probe_k101.py`, squadre OL con Eretici forzati, selezione su collezione completa): con la keyword «Abilita l'Arte» e senza Fratellanza la carta non entra; senza la keyword entrerebbe (posto 49 su 81), ma le carte Arte sono ammesse solo con la Fratellanza, quindi in un mazzo senza Fratellanza resterebbe una carta morta; con la Fratellanza entra comunque (posto 60, identico con e senza keyword). Togliere la keyword cambierebbe quindi solo il caso senza Fratellanza. Nei 340 mazzi e negli 80 da collezioni generate non compare mai (0 presenze).
7. ***Yahoo!*** senza keyword «Eretico» (K102: descriverebbe il bersaglio) e `quantita` 0; il plurale «Solo Doomtroopers» riportato al singolare sulle 5 carte (*Attestato D'Onore*, *Corrotto Dall'Oscurita*, *Empatia Cinetica*, *Guastatore*, *Truppe Speciali*): `valuta_restrizioni` lo accettava per sottostringa, `riservata_ai_doomtrooper` no, e senza il singolare esatto la carta avrebbe perso il peso ×4 dei Doomtrooper (D9 rivista).

**Codice**
- `regole_associazione.py`: `PREFISSO_NON_SU_MEMBRI`, `FAZIONI_NOMINABILI`, nuovo ramo di `valuta_restrizioni`; `CARTE_NON_DA_COSTRUIRE` e `esclusa_dalla_costruzione(carta)` (oggetto o dizionario del database, legge `nome`).
- `Oscura_Simmetria.py`: la restrizione «Non può essere concesso a un Eretico» nega il Dono ai guerrieri con la keyword «Eretico».
- `Arte.py`: ramo per «Tutte le Discipline».
- `Creatore_Mazzo.py`, `Creatore_Collezione.py`: i tre punti di K111.

**Dati** (`lotto_05b.json`, 71 voci applicate, 0 saltate; `lotto_05b_k112.json`, 1 voce applicata, 0 saltate; *Yahoo!* come Missione scritta a mano, immagine spostata con `git rm`/`git add` nello stesso commit)
- K94: «Solo Doomtrooper» con `fazioni_permesse` vuota su 17 Speciali più *Corrotto Dall'Oscurita* (120 → 126 compatibili: entrano i 5 Cultisti ed *Erwin Stahler*); *Truppe Speciali* anche «V <= 4» (K99, 120 → 57); *Nato Fortunato* 99 → 105, *Battesimo Dell'Onore* e *Nota Efficienza* 74 → 86, *Tessera Del Clan* 62 → 107 con le esclusioni stampate «su membri <Fazione>».
- K95 *Corrotto Dal Male* 6 → 126; K97 *Empatia Elementare* 21 → 126 e keyword «Abilita l'Arte» come le sorelle; K96 *Cavalierato* 18 → 108, *Ingranaggio Nella Ruota* 19 → 107, *Raccomandazione* 21 → 105 (la fazione dell'icona non limitava chi la usa: prima erano compatibili solo i guerrieri che la carta esclude); K98 le quattro carte 187 → 4; K99 *Feroce Assassino* 66 → 16; K100 *Frenesia Dei Necromutanti* 1 → 66.
- K113 *Fantasma* `tipo` «Incantesimo Personale di Combattimento» (17 → 18, entra *Nicholai*); K114 *Scacciato* `tipo` «Normale»; K120 *Esorcismo* senza keyword «Eretico» (con l'orientamento Eretico prendeva un ×2 indebito); K125 *Flusso Della Simmetria* e *Metti Giu* 58 → 45 (fuori i 13 Eretici); K126 *Plagio* «Solo Seguaci di Ilian» 9 → 11 (entrano *Billy* e *Ilian-Signora del Vuoto*); K130 keyword «Seguace di <Apostolo>» a 9 Doni (nessun effetto oggi: il codice legge `apostolo_padre`).
- K112 *Yahoo!* [Golgotha] Missione: 133 compatibili prima e dopo (stessa lista); esce `Speciale|Yahoo!` dalle potenze (2,0), nessun'altra potenza cambia.

**Misure** (prima = HEAD `eb67df8`, dopo = repository reale dopo 5b-4; il «dopo» coincide bit per bit con quello della Fase A su compatibilità, 180+160+80 mazzi e 320 collezioni)
- `compat` (671 carte × 187 guerrieri): 37 carte cambiate (elenco guerriero per guerriero in `confronta_ist.txt`); `potenze`: 1 riga tolta (*Yahoo!* Speciale). Il golden `potenze_golden.json` non contiene le Speciali (387 righe: Guerriero, Equipaggiamento, Fortificazione, Reliquia, Warzone) e non cambia.
- Mazzi (`mazzi.py` 180: 9 scenari × 20 semi; `mazzi_extra.py` 160: 8 scenari di soli Doomtrooper, Fratellanza, Eretici e OL Warzone × 20 semi; presenze, copie): *Plagio* 20 → 26 (180) e 0 → 4 (160); in cambio una copia in meno di *Cecita* (40 → 38 mazzi, copie 68 → 65; 7 → 6), *Confondere* (36 → 35; 10 → 9), *Deformazione Dimensionale* (91 → 90), *Illusione* (copie 121 → 120; 43 → 42): sono le carte che cedono il posto a *Plagio*. Tutte le altre carte toccate hanno presenze invariate: *Atto Eroico* 60 → 60 (160), *Nato Fortunato* 60 → 60 e 120 → 120, *Portale Dei Non Morti* 74 → 74 e 23 → 23; le altre sono a 0 prima e dopo. *Famoso Collezionista*, *Grande Stratega*, *Yahoo!*, *Maestro Corrotto*, *Ripudio*, *Fantasma*, *Esorcismo* non compaiono in nessuno dei 340 mazzi, prima né dopo: l'esclusione K111 si verifica con un test su collezione sintetica, non sui mazzi.
- Peso nella selezione (13 scenari di Doomtrooper, Fratellanza, Eretici e OL × 3 semi, `rank_tipi.py`, nessun mazzo estratto: rango della carta nella graduatoria): in quanti dei 39 contesti la carta è selezionabile, prima → dopo: *Corrotto Dal Male* 3 → 30, *Frenesia Dei Necromutanti* 0 → 21, *Cavalierato* 11 → 27, *Raccomandazione* 11 → 27, *Ingranaggio Nella Ruota* 13 → 27, *Tessera Del Clan* 18 → 27, le quattro carte K98 30 → 8, *Feroce Assassino* 18 → 8, *Yahoo!* 0 → 6 come Missione, *Famoso Collezionista* 39 → 0 e *Grande Stratega* 36 → 0; nessuna carta entra o esce dalla quota effettiva del mazzo (le Speciali K94 restano a 0 nei mazzi, *Nato Fortunato* 24/24). Il peso ×4 dei Doomtrooper regge: *Nato Fortunato* resta in testa (rango medio 1,2 → 6,0, sempre nella quota).
- Collezioni generate (`collezioni.py`: 2 configurazioni × 40 semi × 4 giocatori = 320; `mazzi_reali.py`: 80 mazzi dalle collezioni): *Famoso Collezionista* 1023 → 0 copie (era in 295 collezioni su 320), *Grande Stratega* 864 → 0 (288 su 320); le Speciali totali 61986 → 59929 (−2057 = −1887 più 170 di rumore del flusso casuale); il vuoto è riempito da altre Speciali (*Incantesimo Preferito* +114, *Arte Della Pace* +37, *Interferenza* +29, *Carica* +23, *Grave Trauma* +20); le altre categorie variano di poco (guerrieri +183, Reliquie +58, Fortificazioni +35, equipaggiamenti −57, Warzone −82). *Maestro Corrotto* 923 → 901 copie (rumore): non toccato. Nei 80 mazzi dalle collezioni le carte toccate sono a 0 prima e dopo (*Fantasma* 1 dopo).
- **Suite:** 2184 passati a HEAD `eb67df8`; dopo 5b-1 2247, dopo 5b-2 2313, dopo 5b-3 2316, dopo 5b-4 2325 (3 saltati, 4 xfail, 0 falliti a ogni commit, con le immagini). `validate.py`: 0 FALLITE (Missione 28 ok). Test nuovi in `test_lotto5b_compatibilita.py` (carta per carta, positivo e negativo, sui guerrieri veri; *Yahoo!*; K111 con collezione sintetica, collezioni generate e limiti), in `test_restrizioni_associazione.py` (il ramo «su membri» per 8 fazioni × 6 classi, refusi ignorati, combinazione con «Solo Doomtrooper»; il Dono «non a un Eretico») e in `test_arte.py` (*Ripudio*, *Fantasma*/*Nicholai*).
- **Test aggiornati** (atteso vecchio → nuovo): `test_arte` (il caso negativo «maestro di un'altra disciplina» non vale per *Ripudio*); `test_selezione` (carte che abilitano l'Arte 17 → 18); `test_vincoli_per_carta` (*Nato Fortunato* 99 → 105; un Eretico riceve 11 dei 13 Doni generici, gli altri due «non a un Eretico»); `test_vocabolario_restrizioni` (tolte da `RESTRIZIONI_IGNORATE` «su membri Cybertronic» e «su membri della Fratellanza», un guerriero Bauhaus nel banco); `test_testo_contro_vincoli` (`FALSI_SCOSTAMENTI`: le due voci di *Yahoo!* da Speciale a Missione, tolta quella di *Santo Protettore*); `ORDINE_LOTTI`.
- **Mutazioni (su copia): 32 su 32 intercettate** da un test specifico del lotto (rifatte le 19 sui dati escludendo `test_applica_voci`, che altrimenti le coglierebbe per prime in modo generico). Codice (13): ramo «su membri» (segno, elenco aperto, *Generica* nominabile), `esclusa_dalla_costruzione` sempre falsa, lista senza *Grande Stratega*, i tre filtri K111 (mazzo, pool, limiti), ramo `TUTTE` di `Arte.py` (spento, senza il controllo di «dichiara Arte»), ramo «non a un Eretico» (spento, esclude tutti); più l'immagine di *Yahoo!* spostata. Dati (19): *Atto Eroico* con una fazione, *Cavalierato* che esclude i Bauhaus, *Santo Protettore* «Solo Tutore», *Truppe Speciali* V <= 5, *Feroce Assassino* V <= 3, *Frenesia* «Solo Necromutanti», *Nato Fortunato* senza esclusione, *Tessera Del Clan* che esclude Mishima, *Empatia Elementare* senza keyword, *Corrotto Dall'Oscurita* al plurale, *Corrotto Dal Male* Oscura Legione, *Nota Efficienza* con la forma vecchia, *Flusso Della Simmetria* senza restrizione, *Plagio* «Solo Seguaci di Semai», *Getto Di Acido* con l'apostolo sbagliato, *Fantasma* «Normale», *Esorcismo* con «Eretico», *Yahoo!* senza «o Eretici», *Yahoo!* con keyword «Eretico». Elenco in `~/Sviluppo/_misure_mutant/lotto_05b/mut/`.
- **Golden:** invariato (non contiene le Speciali).

**Rinvii e note**
- **K101** *Maestro Corrotto* → Lotto 7e con la 5.1.21 (sonda sopra). *Tecnologia Scadente* e *Soccorso Estremo*: restano senza restrizione (5.1.7).
- **Lotto 6**: i testi di effetto di *Feroce Assassino*, *Truppe Speciali* e *Tessera Del Clan* hanno ancora differenze con la carta (il `testo_carta` è già corretto dal Lotto 1).
- **K102**: la keyword «Eretico» di *Corrotto Dall'Oscurita* e «Mercenario» di *Insubordinazione* (descrivono il bersaglio, non la carta) non sono toccate.
- **Prossima revisione**: i due Doni K125 (*Flusso Della Simmetria*, *Metti Giu*) hanno ora un'esclusione nuova («Non può essere concesso a un Eretico»: 58 → 45): vanno riletti sulla carta stampata. *Yahoo!* è in `DATABASE_MISSIONI` con `quantita` 0: non entra nelle collezioni generate, come prima.
- **Da segnalare al wiki:** i conteggi del catalogo sono superati (Fratellanza oggi 20 e non 21, Bauhaus 19 e non 18); il catalogo scrive «Corrotto dall'Oscurità», la chiave del database è *Corrotto Dall'Oscurita*; *Tecnologia Scadente* e *Soccorso Estremo* [Golgotha] non portano restrizioni per decisione dell'utente (guerriero avversario); K111 risolta con l'esclusione dei giocatori sempre abilitati a Reliquie e Warzone (*Famoso Collezionista* e *Grande Stratega* non entrano in mazzi e collezioni); *Yahoo!* è una Missione (Common, Golgotha, «Solo Doomtrooper o Eretici»).

**Prossime attività, in ordine:** Lotto 5c (le misure dei mazzi devono includere gli scenari di soli Doomtrooper: `~/Sviluppo/_misure_mutant/revisione_lotto_05a/script/mazzi_extra.py`), poi 8, 6, 7 (7c: `compatibilita` e *Hellblaster*; 7e: K101 con la 5.1.21), 9, 10, 11, 12 e voce 5.1.26; lotto di bilanciamento dei valori; `Creatore_Collezione.py` e `requisiti_espansione`. **Il Lotto 5b è fatto.**

## Chiusura della sessione del 16/12/2026

**Fatto in questa sessione (notebook):**
- controllo dei commit del 15/12 fatti su osboxes: suite e rigiocata delle voci verdi; confermata col wiki l'inesistenza delle 17 carte «Sconosciuto» (`6b78984`);
- **Lotto 3e** (`8db435b`): *Hellblaster* «Scarta Carta», *Elmetto Comando* «Incrementa Azioni»;
- **Lotto 5a** (5a-1…5a-4, `61a4104`…`ece1ab3`), **revisione Opus** (non bloccante; relazione in `~/Sviluppo/_misure_mutant/revisione_lotto_05a/REVISIONE.md`) e **correzione 5a-5** (`eb67df8`, D9 rivista: «Solo Doomtrooper» con fazioni vuote pesa come le sette fazioni nella selezione);
- **Lotto 5b** (5b-1…5b-4, `4ba922e`…`d9cd563`): **NON ancora rivisto**;
- pulizia di `~/Sviluppo/_misure_mutant` (da 23 GB a circa 0,3 GB: tolte le copie del repo, tenute relazioni, misure e script).

Suite finale: 2325 passati, 3 saltati, 4 xfail, 0 falliti; rigiocata a secco di tutti i lotti: 628 voci già applicate, 0 saltate. Fuori dai commit, di proposito, resta solo `.claude/`.

**Prossime attività, in ordine:**
1. **Revisione Opus del Lotto 5b** (rinviata dall'utente alla sessione successiva). Misure obbligatorie: 180 mazzi (`lotto_04g/mazzi.py`), 160 mazzi con scenari di soli Doomtrooper (`revisione_lotto_05a/script/mazzi_extra.py`) e collezioni generate (K111). Punti da guardare: i due Doni K125, il ramo «Non utilizzabile su membri <Fazione>», l'esclusione K111 in mazzo, pool e limiti delle collezioni, la voce Missione di *Yahoo!*.
2. Lotto 5c, poi 8, 6, 7, 9, 10, 11, 12 e le altre voci elencate nella sezione «Lotto 5b».
