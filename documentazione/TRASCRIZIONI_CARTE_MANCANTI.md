# Trascrizioni carte mancanti — materiale grezzo per la creazione dei dizionari

Questo file contiene il testo e la categorizzazione già letti dalle immagini, PRIMA di essere
trasformati in dizionari Python. Serve a riprendere il lavoro senza dover riaprire le immagini
già viste. Vedi `documentazione/CARTE_MANCANTI_DB.md` per lo stato di avanzamento complessivo
(quali carte sono già state scritte nel DB) e per le note tecniche su schema/vocabolario
controllato/script di generazione.

Sessione del 2026-08-09, interrotta su richiesta dell'utente per consumo eccessivo delle risorse
nella stessa sessione lunghissima — non un problema di questi dati, solo il momento in cui si è
deciso di fermarsi. Riprendere da qui: trasformare le carte sotto in dizionari (vedi
`strumenti/creazione_carte/gen_cards.py` e il pattern usato per Golgotha/Mortificator), poi
copiare le immagini corrispondenti da `documentazione/Immagini set/Set base/estratte/` in
`image/<sottocartella>/`.

## Set Base — 84/90 carte trascritte (mancano le ultime 6, elencate in fondo)

Formato: **Nome** — tipo suggerito, fazione/dettagli — testo_carta (dove disponibile per intero)
o riassunto (dove ho solo la categorizzazione, non la trascrizione letterale — segnalato).

**ATTENZIONE — ricontrollare prima di scrivere nel DB**: "Spada Violator" ha icona fazione
Bauhaus (ingranaggio) ma il testo dichiara "PUÒ SOLO ESSERE ASSEGNATA A UN DOOMTROOPER
IMPERIALE" — discrepanza tra icona e testo notata a memoria, non riverificata sull'immagine.
Riaprire l'immagine prima di decidere la fazione da usare (fidarsi del testo, non dell'icona, per
coerenza con l'errore fatto su "Ripudio"/"Bandito"/"Potere Del Cambiamento" in Golgotha/Mortificator).

1. **AH_UH-19 Mitraglia Guardiano** — Equipaggiamento, Veicolo/Aeronave, Capitol. (solo
   categorizzazione, testo non trascritto per esteso — riaprire immagine)
2. **Agente Infiltrato** — Speciale, bersaglio Missione. "GIOCABILE AL COSTO DI UN'AZIONE. Per
   ogni 3D spesi scarta una Missione in gioco."
3. **Alakhai Il Furbo** — Guerriero, Personalita, Oscura Legione, Nefarita e Seguace di Algeroth,
   C9 S9 A12 V12. (testo completo non trascritto — riaprire immagine)
4. **Armatura Benedetta** — Equipaggiamento, Armatura, Fratellanza. "GIOCABILE SOLO SU UN
   DOOMTROOPER. Il guerriero diventa immune agli effetti delle carte dell'Oscura Simmetria."
5. **Assassinio** — Missione, tipo Guerriero. (testo non trascritto — riaprire immagine)
6. **Bauhaus Great Infurior** — Equipaggiamento, Veicolo/Artiglieria, Bauhaus. (testo non
   trascritto)
7. **Big Bob Watts** — Guerriero, Personalita, Capitol, "Free Marine", C5 S8 A7 V7. (testo non
   trascritto per esteso)
8. **CAP 7000P** — Equipaggiamento, Veicolo/Aeronave, Cybertronic. (testo non trascritto)
9. **Caccia Al Nefarita** — Missione, tipo Guerriero. (testo non trascritto)
10. **Cairath** — Guerriero, Seguace di Demnogonis, C8 S2 A6 V6. (testo non trascritto)
11. **Cardinale Dominic** — Guerriero, Personalita, Fratellanza, C10 S7 A10 V10. (testo non
    trascritto)
12. **Carma Negativo** — Speciale, bersaglio Giocatore. (testo non trascritto)
13. **Cavalierato** — Speciale. "GIOCABILE SU OGNI DOOMTROOPER NON IMPERIALE IN OGNI MOMENTO."
    (resto del testo non trascritto)
14. **Cittadella Di Demnogonis** — Fortificazione, Cittadella Apostolo, Demnogonis. (testo non
    trascritto)
15. **Cittadella Di Ilian** — Fortificazione, Cittadella Apostolo, Ilian. (testo non trascritto)
16. **Corporativo Shenigans** — Speciale. "GIOCABILE IN OGNI MOMENTO" (resto non trascritto)
17. **Corrotto Dal Male** — Speciale. (testo non trascritto)
18. **Crenshaw Il Mortificator** — Guerriero, Personalita, Fratellanza, tipo Mortificator, C3 S7
    A8 V7. (testo non trascritto)
19. **Death-Lockdrum** — Equipaggiamento, Arma da Fuoco/Mitragliatrice Pesante. (testo non
    trascritto)
20. **Decisione Disperata** — Speciale. (testo non trascritto)
21. **Distruggi Una Squadra** — Missione, Oscura Legione. (testo non trascritto)
22. **Distruggi Uno Schieramento** — Missione, Doomtrooper. (testo non trascritto)
23. **Dono Del Destino** — Speciale. (testo non trascritto)
24. **Doomlord Imperiale** — Equipaggiamento, Veicolo/Aeronave, Imperiale. (testo non trascritto)
25. **Efficienza Incredibile** — Speciale. (testo non trascritto)
26. **Empatia Elementare** — Speciale (icona chiave). (testo non trascritto)
27. **Esplosione** — **ARTE**, disciplina Cinetica, "ARTE DELLA CINETICA. INCANTESIMO PERSONALE
    DI COMBATTIMENTO." (resto non trascritto)
28. **Essenza Di Purezza** — Speciale. (testo non trascritto)
29. **Essenza Di Virtu** — Speciale. (testo non trascritto)
30. **Ezoghoul** — Guerriero, Seguace di Algeroth, C5 S8 A7 V8. (testo non trascritto)
31. **Falce Di Semai** — Equipaggiamento, Arma da Fuoco e Corpo a Corpo, Oscura Legione. (testo
    non trascritto)
32. **Furia Immacolata** — Guerriero, Seguace di Algeroth, C5 S12 A7 V8. (testo non trascritto)
33. **Gehenna Puker** — Equipaggiamento, Arma da Fuoco/Lanciafiamme, Capitol. (testo non
    trascritto)
34. **Getto Di Acido** — Oscura_Simmetria, Dono di Algeroth. (testo non trascritto)
35. **HMG MK.XIXB Charger** — Equipaggiamento, Arma da Fuoco/Mitragliatrice Pesante, generica
    (nessuna fazione visibile). (testo non trascritto)
36. **Il Cannone Automatico Nimrod** — Equipaggiamento, Arma da Fuoco/Lancia Razzi, Capitol.
    (testo non trascritto)
37. **Il Nefarita Di Algeroth** — Guerriero, Personalita, Seguace di Algeroth, keyword Nefarita,
    C11 S5 A6 V8. (testo non trascritto)
38. **Il Nefarita Di Ilian** — Guerriero, Personalita, Seguace di Ilian, keyword Nefarita, C8 S5
    A4 V7. (testo non trascritto)
39. **Il Nefarita Di Muawijhe** — Guerriero, Personalita, Seguace di Muawijhe, keyword Nefarita,
    C6 S8 A3 V7. (testo non trascritto)
40. **Impantanato** — Speciale, Capitol. (testo non trascritto)
41. **Infiltrazione** — Missione, Capitol. (testo non trascritto)
42. **Ingranaggio Nella Ruota** — Speciale, Bauhaus. (testo non trascritto)
43. **Installazione Militare** — Fortificazione, Capitol. (testo non trascritto)
44. **Invecchiare** — Oscura_Simmetria, Dono di Demnogonis. (testo non trascritto)
45. **Invocare Dolore** — Oscura_Simmetria, Dono dell'Oscura Simmetria generico (nessun
    apostolo). (testo non trascritto)
46. **Invocare Pazzia** — Oscura_Simmetria, Dono di Algeroth. (testo non trascritto)
47. **Ispirare Le Masse** — Missione, riferita a Cardinale Dominic. (testo non trascritto)
48. **Ispirazione Divina** — Speciale, Capitol. (testo non trascritto)
49. **Kit Di Demolizione** — Equipaggiamento, Capitol. (testo non trascritto)
50. **La Furia Del Clan** — Missione, Imperiale. (testo non trascritto)
51. **La Spada Del Clan** — Equipaggiamento, Arma da Corpo a Corpo, Imperiale. (testo non
    trascritto)
52. **Lane Chung** — Guerriero, Personalita, Capitol, C3 S6 A4 V4. (testo non trascritto)
53. **Maledetto** — Speciale, Capitol. Testo completo: "GIOCABILE SU OGNI GIOCATORE IN OGNI
    MOMENTO. Il giocatore perde 3D all'inizio della sua Fase \"PESCARE\" ogni Turno. Se il
    giocatore rimane con 0D all'inizio della sua Fase \"PESCARE\", questa carta è scartata."
54. **Max Steiner** — Guerriero, Personalita, Bauhaus, keyword Ranger Venusiano, C4 S7 A9 V8.
    Testo completo: "PERSONALITÀ. CONSIDERATO UN RANGER VENUSIANO. Quando Steiner è in gioco,
    tutti i Tuoi Rangers Venusiani sono immuni agli effetti delle carte dell'Oscura Simmetria."
55. **Missione Suicida** — Missione, Capitol. Testo completo: "ASSEGNABILE A OGNI GUERRIERO. Se
    questo guerriero è ucciso, la sua Missione è completata. Il possessore di questo guerriero
    guadagna un numero di Punti Promozione pari a V. Se, nello scontro finale uccide il suo
    avversario, guadagna 3 ulteriori Punti."
56. **Morti Animati** — Oscura_Simmetria, Dono di Demnogonis. Testo completo: "DONO DI
    DEMNOGONIS. Una volta per Turno, al costo di tre Azioni, è possibile animare un compagno
    morto. Togli un guerriero dal mazzo di carte scartate e mettilo nel Tuo Schieramento; ora è
    considerato uno schiavo Non Morto. I suoi Valori di combattimento sono ridotti a metà
    (arrotondare per eccesso). Se viene ucciso nuovamente, verrà tolto dal gioco. Le carte
    dell'Oscura Simmetria non possono essere assegnate a un guerriero Non Morto."
57. **Murdoch** — Guerriero, Personalita, Imperiale, keyword Golden Lion, C7 S4 A7 V7. Testo
    completo: "PERSONALITÀ. CONSIDERATO UN GOLDEN LION. Quando Murdoch è in gioco, tutti i Tuoi
    Golden Lions sono immuni agli effetti delle carte dell'Oscura Simmetria."
58. **Pam Afton** — Guerriero, Personalita, Capitol, C2 S5 A4 V4. Testo completo: "PERSONALITÀ.
    Pam Afton è la partner di Lane Chung. Se hai sia PAM AFTON che LANE CHUNG in gioco, Lane
    Chung non deve più sfidare i suoi nemici il Turno prima di attaccare."
59. **Pentimento** — Speciale, Oscura Legione. Testo completo: "GIOCABILE IN OGNI MOMENTO. Tutti
    gli Eretici in gioco sono scartati."
60. **Portale Dei Non Morti** — Oscura_Simmetria, Dono di Algeroth, restrizioni Solo Nefarita.
    Testo completo: "DONO DI ALGEROTH. Può solo essere assegnato a un Nefarita di Algeroth. I
    Doomtroopers uccisi dal Nefarita diventano Legionari Non Morti sotto il Tuo controllo. Scarta
    il guerriero, esamina la Tua Collezione e metti un Legionario Non Morto direttamente nel Tuo
    Schieramento. Se non hai nessuna carta per rappresentarlo perdi questa possibilità."
61. **Portale Della Verita** — Oscura_Simmetria, Dono di Ilian. Testo completo: "DONO DI ILIAN.
    Per ogni 10D spesi, questo guerriero può chiedere rinforzi al Tuo Schieramento. Somma le
    caratteristiche dei Tuoi guerrieri per questo combattimento. Il Tuo avversario può scegliere
    comunque quale guerriero attaccare."
62. **Possesso** — Oscura_Simmetria, Dono di Semai. Testo completo: "DONO DI SEMAI. I
    Doomtroopers uccisi da questo guerriero non sono veramente morti. Diventano, invece Eretici
    dell'Oscura Legione. Da adesso in poi non è più un Doomtrooper. Il guerriero è mosso nel Suo
    Schieramento. Le carte dell'Oscura Legione possono essere giocate sul nuovo Eretico."
63. **Presagi Di Vittoria** — Speciale, Capitol. Testo completo: "GIOCABILE IMMEDIATAMENTE DOPO
    CHE UNO DEI TUOI GUERRIERI HA GUADAGNATO PUNTI PROMOZIONE. L'azione del Tuo guerriero
    vittorioso ispira il Tuo esercito. Per ogni Punto Promozione appena guadagnato, poni 2D nella
    Pila Destino."
64. **Raccomandazione** — Speciale, Capitol. Testo completo: "GIOCABILE SU OGNI DOOMTROOPER, NON
    CAPITOL, IN OGNI MOMENTO. Il guerriero sarà, da adesso in poi, considerato come un membro
    della Corporazione Capitol, ma rimarrà legato contemporaneamente anche alla Corporazione di
    partenza."
65. **Raffica Di Vento** — Speciale, Capitol. Testo completo: "GIOCABILE IN OGNI MOMENTO. Tutte
    le Aeronavi in gioco sono scartate."
66. **Razide** — Guerriero, Seguace di Algeroth, C9 S2 A7 V7. Testo completo: "SEGUACE DI
    ALGEROTH. Estremamente potente e imponente, questa montagna di carne e muscoli, fornisce il
    fuoco di copertura alle truppe di Algeroth."
67. **Reputazione** — Speciale, Capitol. Testo completo: "ASSEGNABILE A QUALSIASI GUERRIERO AL
    COSTO DI TRE AZIONI. Il guerriero guadagna un +3 in V. Questa carta rimane con il guerriero."
68. **Retine Cibernetiche** — Equipaggiamento, accessorio, Capitol. Testo completo: "Le
    caratteristiche C e S del guerriero guadagnano un +3 e il guerriero diventa immune alle carte
    che causano cecità."
69. **Richiamato** — Missione, Cybertronic. Testo completo: "ASSEGNABILE A OGNI DOOMTROOPER
    CYBERTRONIC. Questo guerriero deve uccidere un Doomtrooper Cybertronic per completare la
    Missione e guadagnare un numero di Punti eguali al doppio del valore V del guerriero ucciso.
    Non è ammesso attaccare un guerriero identico."
70. **Ronin Rinnegato** — Missione, Mishima. Testo completo: "ASSEGNABILE A OGNI MISHIMA
    DOOMTROOPER. Questo guerriero deve uccidere un Mishima Doomtrooper per completare la Missione
    e guadagnare un numero di Punti uguali al doppio di V del guerriero ucciso. Non si possono
    attaccare guerrieri identici per completare la Missione."
71. **Scandalo Negli Affari Interni** — Missione, Capitol. Testo completo: "ASSEGNABILE A
    QUALSIASI CAPITOL DOOMTROOPER. Questo guerriero deve uccidere un guerriero Capitol Doomtrooper
    per completare la Missione e guadagnare un numero di Punti pari al doppio di V del guerriero
    ucciso. Non è consentito attaccare un guerriero identico."
72. **Schieramento Oscuro** — Missione, Oscura Legione. Testo completo: "ASSEGNABILE A QUALSIASI
    GIOCATORE. Per completare la Missione e guadagnare 5 Punti Promozione, dovrai avere almeno un
    Seguace dei cinque Apostoli Oscuri nel Tuo Schieramento, per un Tuo Turno intero."
73. **Scudo Corruttore** — Speciale, Oscura Legione. Testo completo: "GIOCABILE SU UN GUERRIERO
    DELL'OSCURA LEGIONE IN OGNI MOMENTO. Il guerriero sarà immune agli effetti dell'Arte. Questa
    carta rimane con il guerriero."
74. **Scudo Portatile Potenziato** — Equipaggiamento, generico (icona Equipaggiamento ma testo
    "Considerato una Fortificazione"). Testo completo: "CONSIDERATO UNA FORTIFICAZIONE. Il
    guerriero guadagna un +6 in A."
75. **Shroud** — Oscura_Simmetria, Dono di Semai. Testo completo: "DONO DI SEMAI. Al costo di
    un'Azione, questo guerriero può evocare una Nebbia Fitta sul campo di battaglia. Nessun
    combattimento può avere luogo fino all'inizio del prossimo Turno."
76. **Smascherare Il Codardo** — Missione, Capitol. Testo completo: "ASSEGNABILE A QUALSIASI
    GUERRIERO. È necessario uccidere un guerriero in copertura per completare la Missione e
    guadagnare un numero di Punti eguali al doppio del Valore del guerriero ucciso."
77. **Southpaw Imperiale** — Equipaggiamento, Arma da Fuoco/Artiglieria, Imperiale. Testo
    completo: "ARTIGLIERIA. ARMA DA FUOCO. Il guerriero guadagna un +4 in S. Se l'avversario è
    un'Aeronave, o è associato con un'Aeronave, questo guerriero guadagna un ulteriore +2 in S."
78. **Spada Dell'Onore Capitol** — Equipaggiamento, Arma da Corpo a Corpo, Capitol. Testo
    completo: "PUÒ ESSERE ASSEGNATA SOLO A UN DOOMTROOPER CAPITOL. ARMA DA CORPO A CORPO. Il
    guerriero guadagna un +1 in C."
79. **Spada Violator** — Equipaggiamento, Arma da Corpo a Corpo. Icona fazione vista: Bauhaus
    (ingranaggio) — **ma il testo dichiara Imperiale, vedi ATTENZIONE in cima al file**. Testo
    completo: "PUÒ SOLO ESSERE ASSEGNATA A UN DOOMTROOPER IMPERIALE. ARMA DA CORPO A CORPO. Il
    guerriero guadagna un +2 in C."
80. **Squadra Ben Addestrata** — Missione, Capitol. Testo completo: "ASSEGNABILE A OGNI
    GIOCATORE. Se possiedi, per un Turno intero, un guerriero di ciascuna Corporazione e uno
    della Fratellanza, completi la Missione e guadagni 5 Punti Promozione."
81. **Stabilire Un Perimetro Difensivo** — Missione, Capitol. Testo completo: "ASSEGNABILE A
    QUALSIASI GIOCATORE. Per ogni carta Fortificazione che introduci in gioco, guadagni un Punto
    Promozione. Questa Missione non è mai completata, ma non è ammesso guadagnare Punti
    Promozione introducendo la stessa Fortificazione più volte."
82. **Suggestione** — **ARTE**, disciplina Manipolazione. Testo completo: "ARTE DELLA
    MANIPOLAZIONE. GIOCABILE DURANTE UN'AZIONE D'ATTACCO NEMICO, PRIMA CHE SIA ANNUNCIATO IL
    GUERRIERO ATTACCANTE. Potrai imporre al Tuo avversario di attaccare con un determinato
    guerriero, mentre Tu sarai libero di scegliere il difensore."
83. **Sussurri Di Eresia** — Missione, Oscura Legione. Testo completo: "ASSEGNABILE A OGNI
    MEMBRO DELLA FRATELLANZA. Questo guerriero deve uccidere un membro della Fratellanza per
    completare la Missione e guadagnare il doppio dei Punti V del guerriero ucciso. Non è
    possibile attaccare un guerriero identico."
84. **T-32 Wolfclaw** — Equipaggiamento, Veicolo/Carro Armato, Bauhaus. Testo completo: "PUÒ
    ESSERE ASSEGNATO A OGNI DOOMTROOPER BAUHAUS. Carro Armato. Un guerriero non può essere
    equipaggiato con più di un Carro Armato. I valori C, S, A sono raddoppiati. Non può essere
    assegnata nessun'altra Arma."

### Ancora da aprire (6 carte, Set Base)
- Telepatia Maggiore
- Tempo Morto
- Terremoto
- Traditore Scoperto
- Valerie Duval
- Yojimbo

## Inquisition — 0/30 ancora da aprire

Elenco nomi in `documentazione/CARTE_MANCANTI_DB.md`. Nessuna immagine ancora vista in questa
sessione per questo blocco.

## Warzone — 0/25 ancora da aprire

Elenco nomi in `documentazione/CARTE_MANCANTI_DB.md`. Nessuna immagine ancora vista in questa
sessione per questo blocco.
