# Correzioni puntuali ai database delle carte

`applica_voci.py` applica a `source/data_base_cards/Database_*.py` un elenco di voci
`{id, origine, modulo, chiave, campo, attuale, proposto, motivo}`, una per campo di carta,
modificando solo lo span del valore (via `ast`): il resto del file resta identico.

```bash
python3 strumenti/correzioni/applica_voci.py strumenti/correzioni/lotto_01.json --a-secco   # prova
python3 strumenti/correzioni/applica_voci.py strumenti/correzioni/lotto_01.json             # applica
```

Garanzie: una voce si applica solo se `attuale` coincide col valore del momento (il tipo
conta: `1` non è `True`); dopo ogni sostituzione il file è riletto con `ast.parse` e il valore
deve essere `proposto`; le voci malformate (chiavi mancanti) fermano tutto prima di scrivere
qualunque file (uscita 2); i file si scrivono solo alla fine; fine riga (LF/CRLF) e BOM si
conservano; con `--a-secco` non si scrive nulla.

Tre esiti per voce: **applicata**, **già applicata** (il valore è già `proposto`, o quello di
una voce successiva sullo stesso campo) e **saltata** (discordanza vera, con il motivo). Solo
le saltate danno uscita 1. Per rieseguire sul repository già corretto si passano gli stessi
file nello stesso ordine, perché le normalizzazioni dipendono dalle voci del wiki:

```bash
python3 strumenti/correzioni/applica_voci.py strumenti/correzioni/lotto_01.json \
    strumenti/correzioni/lotto_01b.json strumenti/correzioni/lotto_01c.json   # esce 0
```

## Operazioni (dal Lotto 2)

Il campo `operazione` della voce sceglie cosa fare (`sostituisci` se manca):

| `operazione` | Campi della voce | Effetto |
|---|---|---|
| `sostituisci` | `campo`, `attuale`, `proposto` | cambia un valore, anche annidato (`abilita[1].nome`, `stats.valore`); scalare, lista o dizionario di letterali (lista resa su una riga) |
| `rimuovi_elemento` | `campo` (finisce con `[i]`), `attuale` (l'elemento atteso) | toglie l'elemento `i` della lista, con la sua virgola; se era l'unico resta `[]`; già applicata se l'elemento non c'è più |
| `rimuovi_carta` | `attuale` (il campo `nome` della carta) | toglie la carta dal database, con la riga vuota che la separava; già applicata se la carta non c'è più |
| `rinomina_chiave` | `chiave` (vecchia), `proposto` (nuova) | cambia la chiave della carta, restando al suo posto; il campo `nome` interno si cambia con una voce `sostituisci` a parte, che usa la chiave nuova; salta se la nuova esiste già |

Controlli in più: dopo ogni voce il resto del database (stesse carte, stesso ordine, stessi
campi) deve risultare identico all'albero `ast` di prima, tranne la modifica attesa; le
rimozioni non possono portare via un commento; un percorso o un'operazione non validi fermano
tutto prima di scrivere (uscita 2). Le voci che seguono una rinomina usano la chiave nuova.

Limiti: nessun inserimento di elementi, campi o carte; i valori da sostituire sono letterali.

## File di voci

| File | Contenuto |
|---|---|
| `lotto_01.json` | Lotto 1a: 326 voci del wiki (`origine: "wiki"`: `rarity`, `testo_carta`, `set_espansione`) più 19 voci `origine: "normalizzazione accenti"`, applicate subito dopo la voce del wiki sulla stessa carta (`attuale` = testo proposto dal wiki). |
| `lotto_01b.json` | Lotto 1b: le 2 voci Extra-collection (*Golgotha*, *Agente Speciale Wolfe*). Richiedono il membro `Rarity.EXTRA_COLLECTION`. |
| `lotto_01c.json` | Lotto 1c (revisione): 2 voci `normalizzazione accenti`, «E'» -> «È» nei soli testi già toccati dal Lotto 1 (*Erwin Stahler*, *Ritorsione*). Applicare dopo `lotto_01.json`. Gli altri testi con «E'» o «PERSONALITA» non toccati dal Lotto 1 sono fuori ambito. |

Le voci `W<nnn>` portano l'indice nel `correzioni_db.json` del wiki (generato il 2026-12-07,
sola lettura). La `W057` (*Spada Violator*, «IMPERIALE») è scartata: superata dalla `W145`
(«BAUHAUS», decisione dell'utente). Le voci `N<nnn>` sono le normalizzazioni: accento grave
(PERSONALITÀ, PUÒ, è, potrà) al posto di acuto, apostrofo o assenza, e lo spazio tolto
prima della virgola in *SSW4200P*.

## Nota: bug noto di `_sostituisci_span` (editor_carte_gui.py), non corretto

Due difetti della funzione, che l'editor non ha ancora perché scrive solo interi e booleani:

- `ast` dà le colonne in **byte UTF-8**, `_sostituisci_span` le usa come indici di
  **carattere**. Conta ciò che **precede il valore sulla stessa riga** (e il valore stesso se
  è su più righe), non il tipo del valore: oggi il prefisso è `        "quantita": `, tutto
  ASCII, quindi l'editor è al sicuro; basterebbe una riga con un accento prima del valore
  (un testo di carta, un nome, un commento) per farlo tagliare nel punto sbagliato. Provato:
  con testi accentati 92 voci su 329 producevano sintassi rotta.
- divide con `str.splitlines()`, che spezza anche su `\x0c`, `\x85`, U+2028/9, mentre `ast`
  conta solo `\n`: una stringa con quei caratteri sposta le righe successive.

`applica_voci.py` li aggira (`_sostituisci_nodo`: offset convertiti, divisione solo su `\n`).
L'editor non è stato modificato.
