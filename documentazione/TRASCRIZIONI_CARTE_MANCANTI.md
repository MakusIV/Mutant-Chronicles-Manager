# Trascrizioni carte mancanti — materiale grezzo per la creazione dei dizionari

Questo file contiene il testo e la categorizzazione già letti dalle immagini, PRIMA di essere
trasformati in dizionari Python. Serve a riprendere il lavoro senza dover riaprire le immagini
già viste. Vedi `documentazione/CARTE_MANCANTI_DB.md` per lo stato di avanzamento complessivo
(quali carte sono già state scritte nel DB) e per le note tecniche su schema/vocabolario
controllato/script di generazione.

## Set Base — COMPLETATO (89/89) il 2026-08-10

Tutte le carte mancanti del Set Base sono state scritte nel DB e verificate con `pytest`. Vedi
`documentazione/CARTE_MANCANTI_DB.md` per l'elenco completo (tre lotti, 40+20+29 carte) e le
note di modellazione emerse, incluse alcune correzioni retroattive a fazioni assegnate male in
base a una vecchia trascrizione mai riverificata sull'immagine.

**Lezione da applicare a Inquisition/Warzone**: un'icona ovale blu con fulmine e nastro è un
simbolo universale ("nessuna fazione"), non uno stemma di Corporazione. L'icona "roundel"
Imperiale e lo stemma Capitol (aquila) si assomigliano a un primo sguardo: controllarli con
attenzione. Non riusare mai una categorizzazione di fazione scritta in una sessione precedente
senza riaprire l'immagine per confermarla.

## Inquisition — COMPLETATO (11/11 reali) il 2026-08-09

## Warzone — COMPLETATO (14/14 reali) il 2026-08-09

Le stime iniziali di 30 e 25 erano per eccesso; il ricalcolo del gap reale (stesso metodo del
Set Base) ha trovato rispettivamente 12 e 16 immagini senza corrispondenza nel DB, di cui 3
falsi positivi (varianti di nome di carte già esistenti: "Muawijhe-Signora" vs "Signore Dei
Sogni", "Reaver Trasporta" vs "Trasporto Truppe", "Technomancer" vs "Techno-Mancer"). Dettaglio
completo, incluse le note di modellazione, in `documentazione/CARTE_MANCANTI_DB.md`.

Con questo lotto **tutte e 5 le espansioni sono complete**: 0 carte mancanti reali in Set Base,
Golgotha, Mortificator, Inquisition, Warzone.
