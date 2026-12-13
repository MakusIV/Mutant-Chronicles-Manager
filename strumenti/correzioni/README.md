# Correzioni puntuali ai database delle carte

`applica_voci.py` applica a `source/data_base_cards/Database_*.py` un elenco di voci
`{id, origine, modulo, chiave, campo, attuale, proposto, motivo}`, una per campo di carta,
modificando solo lo span del valore (via `ast`): il resto del file resta identico.

```bash
python3 strumenti/correzioni/applica_voci.py strumenti/correzioni/lotto_01.json --a-secco   # prova
python3 strumenti/correzioni/applica_voci.py strumenti/correzioni/lotto_01.json             # applica
```

Garanzie: una voce si applica solo se `attuale` coincide col valore del momento; dopo ogni
sostituzione il file è riletto con `ast.parse` e il valore deve essere `proposto`; i file
si scrivono solo alla fine; con `--a-secco` non si scrive nulla. Le voci saltate sono
elencate con il motivo e il codice di uscita è 1. Rieseguito dopo l'applicazione salta
tutto (`attuale` non coincide più): è normale.

Limiti: solo campi di primo livello, valori scalari, nessuna eliminazione o inserimento.
Si estende nei lotti che ne hanno bisogno.

## File di voci

| File | Contenuto |
|---|---|
| `lotto_01.json` | Lotto 1a: 326 voci del wiki (`origine: "wiki"`: `rarity`, `testo_carta`, `set_espansione`) più 19 voci `origine: "normalizzazione accenti"`, applicate subito dopo la voce del wiki sulla stessa carta (`attuale` = testo proposto dal wiki). |
| `lotto_01b.json` | Lotto 1b: le 2 voci Extra-collection (*Golgotha*, *Agente Speciale Wolfe*). Richiedono il membro `Rarity.EXTRA_COLLECTION`. |

Le voci `W<nnn>` portano l'indice nel `correzioni_db.json` del wiki (generato il 2026-12-07,
sola lettura). La `W057` (*Spada Violator*, «IMPERIALE») è scartata: superata dalla `W145`
(«BAUHAUS», decisione dell'utente). Le voci `N<nnn>` sono le normalizzazioni: accento grave
(PERSONALITÀ, PUÒ, è, potrà) al posto di acuto, apostrofo o assenza, e lo spazio tolto
prima della virgola in *SSW4200P*.

## Nota: bug di `_sostituisci_span` (editor_carte_gui.py)

`ast` dà le colonne in **byte UTF-8**, `_sostituisci_span` le usa come indici di
**carattere**: con testi accentati sulla stessa riga la sostituzione taglia nel punto
sbagliato (provato: 92 voci su 329 producevano sintassi rotta). Lo script converte gli
offset prima di chiamarla (`_sostituisci_nodo`). L'editor non è stato modificato; oggi
non è colpito perché scrive solo interi e booleani.
