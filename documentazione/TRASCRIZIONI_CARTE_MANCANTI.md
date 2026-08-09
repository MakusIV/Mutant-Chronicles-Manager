# Trascrizioni carte mancanti — materiale grezzo per la creazione dei dizionari

Questo file contiene il testo e la categorizzazione già letti dalle immagini, PRIMA di essere
trasformati in dizionari Python. Serve a riprendere il lavoro senza dover riaprire le immagini
già viste. Vedi `documentazione/CARTE_MANCANTI_DB.md` per lo stato di avanzamento complessivo
(quali carte sono già state scritte nel DB) e per le note tecniche su schema/vocabolario
controllato/script di generazione.

## Set Base — 29 carte ancora da fare (su 89 realmente mancanti)

Le altre 60 carte per cui questo file riportava già il testo (o per cui l'immagine è stata
riaperta) sono state scritte nel DB il 2026-08-09/10 — vedi `CARTE_MANCANTI_DB.md` per l'elenco
e le note di modellazione. "AH_UH-19 Mitraglia Guardiano" era un falso positivo del metodo di
confronto (esisteva già nel DB) e non è stata ricreata.

Le 29 carte sotto hanno solo la categorizzazione (tipo carta, fazione, statistiche se
Guerriero), NON il testo completo: vanno riaperte le immagini in
`documentazione/Immagini set/Set base/estratte/` prima di scrivere il dizionario.

**ATTENZIONE — non fidarsi della fazione già scritta qui sotto per Speciale/Equipaggiamento**:
nel lotto di 20 carte scritto il 2026-08-10 è emerso che l'icona a destra della carta NON è
sempre la fazione — un'icona ovale blu con fulmine e nastro è in realtà un simbolo **universale**
("nessuna fazione", stesso simbolo su Terremoto/Armeria/Agente Infiltrato, verificato
confrontando le immagini pixel per pixel), mentre 5 carte del lotto precedente (Maledetto,
Presagi Di Vittoria, Raffica Di Vento, Reputazione, Pentimento) erano state segnate "Capitol" o
"Oscura Legione" nella vecchia trascrizione senza in realtà avere quell'icona: corrette a `[]`
(nessuna fazione) il 2026-08-10. Le voci sotto marcate "Capitol" (Impantanato, Installazione
Militare, Ispirazione Divina, Kit Di Demolizione) potrebbero avere lo stesso problema: **riaprire
l'immagine e guardare l'icona/il testo, non fidarsi dell'etichetta già scritta qui**. Regola
generale: fidarsi del testo_carta (se nomina esplicitamente una fazione/Corporazione come
meccanica, es. "diventa membro della Corporazione X"), altrimenti icona, mai la vecchia nota da
sola. Vedi anche l'avviso analogo già noto su "Spada Violator" (icona Bauhaus, testo Imperiale).

1. **Doomlord Imperiale** — Equipaggiamento, Veicolo/Aeronave, Imperiale.
2. **Efficienza Incredibile** — Speciale.
3. **Empatia Elementare** — Speciale (icona chiave).
4. **Esplosione** — **ARTE**, disciplina Cinetica, "ARTE DELLA CINETICA. INCANTESIMO PERSONALE
   DI COMBATTIMENTO." (resto non trascritto)
5. **Essenza Di Purezza** — Speciale.
6. **Essenza Di Virtu** — Speciale.
7. **Ezoghoul** — Guerriero, Seguace di Algeroth, C5 S8 A7 V8.
8. **Falce Di Semai** — Equipaggiamento, Arma da Fuoco e Corpo a Corpo, Oscura Legione.
9. **Furia Immacolata** — Guerriero, Seguace di Algeroth, C5 S12 A7 V8.
10. **Gehenna Puker** — Equipaggiamento, Arma da Fuoco/Lanciafiamme, Capitol.
11. **Getto Di Acido** — Oscura_Simmetria, Dono di Algeroth.
12. **HMG MK.XIXB Charger** — Equipaggiamento, Arma da Fuoco/Mitragliatrice Pesante, generica
    (nessuna fazione visibile).
13. **Il Cannone Automatico Nimrod** — Equipaggiamento, Arma da Fuoco/Lancia Razzi, Capitol.
14. **Il Nefarita Di Algeroth** — Guerriero, Personalita, Seguace di Algeroth, keyword Nefarita,
    C11 S5 A6 V8.
15. **Il Nefarita Di Ilian** — Guerriero, Personalita, Seguace di Ilian, keyword Nefarita, C8 S5
    A4 V7.
16. **Il Nefarita Di Muawijhe** — Guerriero, Personalita, Seguace di Muawijhe, keyword Nefarita,
    C6 S8 A3 V7.
17. **Impantanato** — Speciale, Capitol (da riverificare, vedi avviso sopra).
18. **Infiltrazione** — Missione, Capitol.
19. **Ingranaggio Nella Ruota** — Speciale, Bauhaus.
20. **Installazione Militare** — Fortificazione, Capitol (da riverificare, vedi avviso sopra).
21. **Invecchiare** — Oscura_Simmetria, Dono di Demnogonis.
22. **Invocare Dolore** — Oscura_Simmetria, Dono dell'Oscura Simmetria generico (nessun
    apostolo).
23. **Invocare Pazzia** — Oscura_Simmetria, Dono di Algeroth.
24. **Ispirare Le Masse** — Missione, riferita a Cardinale Dominic (già completato come
    Guerriero il 2026-08-10).
25. **Ispirazione Divina** — Speciale, Capitol (da riverificare, vedi avviso sopra).
26. **Kit Di Demolizione** — Equipaggiamento, Capitol (da riverificare, vedi avviso sopra).
27. **La Furia Del Clan** — Missione, Imperiale.
28. **La Spada Del Clan** — Equipaggiamento, Arma da Corpo a Corpo, Imperiale.
29. **Lane Chung** — Guerriero, Personalita, Capitol, C3 S6 A4 V4.

## Inquisition — 0/30 ancora da aprire

Elenco nomi in `documentazione/CARTE_MANCANTI_DB.md`. Nessuna immagine ancora vista in questa
sessione per questo blocco.

## Warzone — 0/25 ancora da aprire

Elenco nomi in `documentazione/CARTE_MANCANTI_DB.md`. Nessuna immagine ancora vista in questa
sessione per questo blocco.
