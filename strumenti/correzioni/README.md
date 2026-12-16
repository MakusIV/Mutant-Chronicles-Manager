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
    strumenti/correzioni/lotto_01b.json strumenti/correzioni/lotto_01c.json \
    strumenti/correzioni/lotto_02a.json strumenti/correzioni/lotto_02b.json \
    strumenti/correzioni/lotto_02d.json strumenti/correzioni/lotto_02c.json \
    strumenti/correzioni/lotto_02f.json strumenti/correzioni/lotto_03.json \
    strumenti/correzioni/lotto_03_tipi.json strumenti/correzioni/lotto_03d.json \
    strumenti/correzioni/lotto_04e.json strumenti/correzioni/lotto_04f.json \
    strumenti/correzioni/lotto_speciali_mod0.json strumenti/correzioni/lotto_03e.json \
    strumenti/correzioni/lotto_05a.json strumenti/correzioni/lotto_05a_k88_k92.json \
    strumenti/correzioni/lotto_05a_revisione.json strumenti/correzioni/lotto_05b.json \
    strumenti/correzioni/lotto_05b_k112.json   # esce 0
```

L'ordine del Lotto 2 è a, b, d, c: la `d` rinomina i due Nefariti e la `c` usa i nomi nuovi. Le voci
del Lotto 1 che parlano dei Nefariti col nome vecchio (`W088`, `W089`) risultano «già applicate»
anche dopo la rinomina: se la carta non c'è più col nome vecchio ma una voce `rinomina_chiave`
dell'elenco la sposta, la voce si ricontrolla sul nome nuovo.

## Operazioni (dal Lotto 2)

Il campo `operazione` della voce sceglie cosa fare (`sostituisci` se manca):

| `operazione` | Campi della voce | Effetto |
|---|---|---|
| `sostituisci` | `campo`, `attuale`, `proposto` | cambia un valore, anche annidato (`abilita[1].nome`, `stats.valore`); scalare, lista o dizionario di letterali (lista resa su una riga) |
| `rimuovi_elemento` | `campo` (finisce con `[i]`), `attuale` (l'elemento atteso), `proposto` (la LISTA attesa dopo la rimozione) | toglie l'elemento `i` della lista, con la sua virgola; se era l'unico resta `[]`; già applicata solo se la lista è già `proposto`; saltata se `attuale` non coincide e la lista non è `proposto` |
| `inserisci_elemento` | `campo` (finisce con `[i]`: la posizione, `[N]` per accodare), `attuale` (la LISTA attesa prima), `proposto` (l'elemento da inserire) | aggiunge un elemento a una lista; una lista vuota, o con un elemento per riga, si scrive su più righe con l'indentazione del file (4 spazi o tabulazione, fine riga del file), una lista su una riga sola resta su una riga; già applicata solo se la lista è già quella attesa dopo l'inserimento (`attuale` con `proposto` in posizione `i`), o quella che danno le voci successive sulla stessa lista; saltata se la lista non è nessuna di queste |
| `rimuovi_carta` | `attuale` (il campo `nome` della carta) | toglie la carta dal database, con la riga vuota che la separava; già applicata se la chiave non c'è più E nessun'altra carta ha quel `nome` (una chiave scritta male è una discordanza) |
| `rinomina_chiave` | `chiave` (vecchia), `proposto` (nuova) | cambia la chiave della carta, restando al suo posto; il campo `nome` interno si cambia con una voce `sostituisci` a parte, che usa la chiave nuova; salta se la nuova esiste già; le catene A -> B -> C si seguono per intero (una catena circolare è una voce malformata) |

Controlli in più: dopo ogni voce il resto del database (stesse carte, stesso ordine, stessi
campi) deve risultare identico all'albero `ast` di prima, tranne la modifica attesa; le
rimozioni non possono portare via un commento; un percorso o un'operazione non validi fermano
tutto prima di scrivere (uscita 2). Le voci che seguono una rinomina usano la chiave nuova.

### Cosa si scrive quando alcune voci sono saltate

Una voce saltata non ferma le altre: si segnala (motivo compreso, anche per `rimuovi_carta` e
`rinomina_chiave`, che non hanno `campo`) e si prosegue; l'uscita è 1. Un file si scrive se almeno una
sua voce è stata applicata, e contiene SOLO le applicate; un file senza voci applicate non si tocca
(byte per byte). Solo una voce malformata ferma tutto prima di scrivere (uscita 2).

### «Già applicata»

Serve a rieseguire sul repository già corretto, e non deve coprire gli errori di scrittura. Vale solo se
lo stato lo dimostra: il valore è `proposto` (o quello di una voce successiva sullo stesso campo), la
lista è già quella attesa, la carta è assente e nessuna carta ha più quel `nome`, oppure una voce
`rinomina_chiave` / `rimuovi_carta` dell'elenco spiega l'assenza della chiave (le voci che parlano
della carta con il nome vecchio si ricontrollano sul nome nuovo, lungo tutta la catena).

Limiti noti:
- una `rinomina_chiave` con la chiave vecchia scritta male e la nuova già presente risulta «già applicata»
  (non c'è nulla nello stato che permetta di distinguerla);
- un refuso in `attuale` di una `rimuovi_elemento` a lavoro già fatto non si vede (la lista è `proposto`):
  si vede quando la rimozione è ancora da fare (voce saltata);
- il confronto «cambia solo il punto indicato» sul campo toccato (`abilita[1].nome`: nient'altro dentro
  `abilita` deve cambiare) richiede che il campo sia fatto di letterali o di nomi di `NOMI_NOTI` (`DOOMTROOPER`, dal
  Lotto 5a-5); se contiene un altro nome resta il controllo sugli altri campi della carta;
- nessun inserimento di campi o carte; i valori da sostituire sono letterali, salvo i nomi di `NOMI_NOTI` in `applica_voci.py` (oggi `DOOMTROOPER`, letto come la lista delle sette fazioni e scritto come lista letterale: dal Lotto 5a);
- «già applicata» di `inserisci_elemento`: vale se la lista è quella attesa dopo l'inserimento, oppure quella che si
  ottiene applicandole, in ordine, le voci successive sulla stessa carta che toccano quella lista o un suo elemento
  (`sostituisci`, `inserisci_elemento`, `rimuovi_elemento`: anche un `sostituisci` dell'intero campo). Non lo fa
  `sostituisci` per i campi interni (vale solo il `proposto` di una voce successiva sullo STESSO campo). Se una
  sequenza di voci riporta la lista allo stato `attuale` dell'inserimento, la voce si riapplica (stesso risultato);
- accodando a una lista su più righe, se la riga dell'ultimo elemento finisce con un commento, il nuovo elemento va
  sulla riga dopo e il commento resta all'ultimo (con la virgola aggiunta se mancava).

## File di voci

| File | Contenuto |
|---|---|
| `lotto_01.json` | Lotto 1a: 326 voci del wiki (`origine: "wiki"`: `rarity`, `testo_carta`, `set_espansione`) più 19 voci `origine: "normalizzazione accenti"`, applicate subito dopo la voce del wiki sulla stessa carta (`attuale` = testo proposto dal wiki). |
| `lotto_01b.json` | Lotto 1b: le 2 voci Extra-collection (*Golgotha*, *Agente Speciale Wolfe*). Richiedono il membro `Rarity.EXTRA_COLLECTION`. |
| `lotto_01c.json` | Lotto 1c (revisione): 2 voci `normalizzazione accenti`, «E'» -> «È» nei soli testi già toccati dal Lotto 1 (*Erwin Stahler*, *Ritorsione*). Applicare dopo `lotto_01.json`. Gli altri testi con «E'» o «PERSONALITA» non toccati dal Lotto 1 sono fuori ambito. |
| `lotto_02a.json` | Lotto 2a: 4 voci, identità (F1 *Valerie Duval* Bauhaus; K45; K46). |
| `lotto_02b.json` | Lotto 2b: 49 voci, `keywords` di gruppo (K1-K6, K11-K15, K21, K24-K29, K35-K39, K47-K52, K58, K64, K71, K77; K5 esteso a tre carte). **Senza K68** (Apostoli), rinviata al Lotto 4. |
| `lotto_02d.json` | Lotto 2d: 5 voci, i due Nefariti rinominati (K70) e la Speciale doppia *Medico Da Campo* tolta (K62). Va prima della `c`. |
| `lotto_02c.json` | Lotto 2c: 13 voci, abilità e restrizioni (K17, K22, K32-K34, K66, K69, K71, K90, K124). *Il Nefarita Di Semai* col nome nuovo. |
| `lotto_02f.json` | Lotto 2f: 3 voci, keyword di gruppo decise dall'utente con la regola K5: *Sgt McBride* («Blood Beret»), *Sentinella del Tempio* («Templare»), *Cavalleria Aerea* («Cavalleria Aerea»). Va dopo la `b` (in pratica ultima). |
| `lotto_03.json` | Lotto 3b: 25 voci, nomi e forme delle abilità dei guerrieri: K7 (*Aiuto Di Campo*), K8 (*Grizzly*), K9 (*Capitano Capitol* e, per lo stesso difetto, *Capitano Bauhaus*: nome, descrizione e bersaglio come il *Capitano Cybertronic*), K15/K16/K44 (i cinque Leader Corporativi: nome «Converte azioni in azioni d'attacco», tipo «Azioni», bersaglio per fazione; *Lord Nozaki* con l'abilità inserita da `inserisci_elemento`), K43, K49, K62. Non contiene K31 (*Wolfbane*) né i nomi «Immunita» di K51-K53 (debiti di pesatura, vedi `test_vocabolario_abilita.py`). |
| `lotto_03_tipi.json` | Lotto 3b: 24 voci, 5.1.15: `tipo_attivazione` di 23 abilità degli Equipaggiamenti e `tipo_potere` del *Falcone dei Pellegrini* (K144) portati al tipo sotto cui il vocabolario le conosce. |
| `lotto_03d.json` | Lotto 3d: 9 voci, rilievo M1: abilità di sei Equipaggiamenti. *Icarus* (nome «Scarta Carta», costo 3, tipo «Carte»), *Jet Pack* (nome «Annulla Bonus Warzone», debito di pesatura), *Furga 750* («Attacca Sempre Per Primo»), *AG-17 Panzer_Knacker* e *Il Cannone Automatico Nimrod* («Attacca Due Avversari»), *Rattlesnake* (tipo «Azione» → «Azioni»). |
| `lotto_04e.json` | Lotto 4e: 5 voci, K68: gli Apostoli (*Algeroth-Apostolo della Guerra*, *Muawijhe-Signore dei Sogni*, *Demnogonis il Corruttore*, *Ilian-Signora del Vuoto*, *Semai-Signore dell'Odio*, tutti set Inquisition) passano da «Seguace di <se stesso>» alla keyword «Apostolo». Va insieme al codice `apostolo_di` / `e_seguace_di` (`regole_associazione.py`): da solo il dato toglie gli Apostoli dai mazzi con orientamento e 41 compatibilità. |
| `lotto_04f.json` | Lotto 4f: 9 voci, 5.1.19, `valore_strategico` portato a 10 (decisione dell'utente): *Legionario Benedetto* [Base] (da 11, fuori dalla scala 0-10) e le 8 carte fondamentali con valore diverso da 10 (le Speciali *Nato Fortunato*, *Cambiamento Della Fortuna*, *Carma Positivo* [Base], *Corve*, *Ferocia*, *L'Ira Di Algeroth* [Inquisition], *Morte Istantanea* [Warzone] da 1; *Evocazione Oscura* [Inquisition] da 7). Per le 8 fondamentali il punteggio delle carte di supporto non cambia (fondamentale vale x100 al posto del fattore strategico); per *Legionario Benedetto* il fattore dei guerrieri passa da 5,4 a 5,0. |
| `lotto_speciali_mod0.json` | Speciali con modificatore 0 (15/12/2026): 4 voci. *Senza Tregua* (valore «x3», bersaglio «Qualsiasi Guerriero»), *Impalato* (valore «+X»), *Bersaglio Errato* (condizioni: arma da fuoco o fuoco/corpo a corpo). |
| `lotto_03e.json` | Lotto 3e (16/12/2026): 3 voci, dalla scansione semantica del 3d. *Hellblaster* [Inquisition]: 2ª abilità «Modifica Azione» → «Scarta Carta», tipo «Azioni» → «Carte» (come *Icarus*); *Elmetto Comando* [Warzone]: «Modifica Azione» → «Incrementa Azioni». Va dopo `lotto_03_tipi.json` (L3-T-10 porta il tipo dell'Hellblaster ad «Azioni»). |
| `lotto_05a.json` | Lotto 5a (16/12/2026): 49 voci su compatibilità di Equipaggiamenti e Reliquie (K59, K80-K87, K140-K142, più due voci fuori catalogo per decisione dell'utente). «Solo Mortificator» ai 9 Equipaggiamenti dei Mortificator, «Solo Arcangelo» a *Icarus*, «Solo Tutore» a *Combat Coordinator*, «V <= 5» al *Lanciafiamme Tormentor*, «Solo Doomtrooper» alle carte «a un Doomtrooper» (con `fazioni_permesse` vuota), `Generica` ai Veicoli e alle armi senza fazione stampata (compresi *Incrociatore Leggero Lancelot* e *TA 6500 Cybermech*), *Dragonfly* a Bauhaus, 9 `tipo` (K87), *Liber Ereticus* «V >= 6», K142 `keywords_richieste` vuote. Le 7 voci su `fazioni_permesse: DOOMTROOPER` richiedono lo strumento esteso del 5a-1. |
| `lotto_05a_k88_k92.json` | Lotto 5a (16/12/2026): 4 voci. *Il Vaso Di Pandora* tolto dalle Fortificazioni (la carta nuova tra gli Equipaggiamenti si scrive a mano, con l'immagine spostata), doppione *Pistola Coagulante* tolto, su *Pistola Coaugulante* `quantita` 0 → 6 e `valore_strategico` 1 → 4. Dopo `lotto_05a.json`. |
| `lotto_05a_revisione.json` | Revisione del Lotto 5a (16/12/2026): 1 voce. *Pistola Coaugulante* [Inquisition] `abilita_speciali[0].costo_attivazione` 0 → 1 («al costo di un'Azione», come aveva il doppione tolto). Dopo `lotto_05a_k88_k92.json`. |
| `lotto_05b.json` | Lotto 5b (16/12/2026): 71 voci su compatibilità di Speciali, Arti e Oscura Simmetria. K94: «Solo Doomtrooper» con `fazioni_permesse` vuota al posto dell'elenco delle sette fazioni (17 Speciali più *Corrotto Dall'Oscurita*; *Nato Fortunato*, *Battesimo Dell'Onore*, *Nota Efficienza*, *Tessera Del Clan* con le esclusioni stampate, 120 → 126 compatibili); il plurale «Solo Doomtroopers» riportato al singolare in 5 carte; K95 *Corrotto Dal Male* e K97 *Empatia Elementare* (con la keyword «Abilita l'Arte»); K96 *Cavalierato*, *Ingranaggio Nella Ruota*, *Raccomandazione* «Solo Doomtrooper» più «Non utilizzabile su membri <Fazione>»; K98 «Solo Mortificator» a *Il Labirinto Della Morte*, *Nascosto*, *Santo Protettore*, *Senza Tregua*; K99 «V <= 4» a *Truppe Speciali* e *Feroce Assassino*; K100 *Frenesia Dei Necromutanti* senza restrizione; K113 *Fantasma* e K114 *Scacciato* `tipo`; K120 *Esorcismo* senza keyword «Eretico»; K125 *Flusso Della Simmetria* e *Metti Giu* «Non può essere concesso a un Eretico»; K126 *Plagio* «Solo Seguaci di Ilian»; K130 keyword «Seguace di <Apostolo>» a 9 Doni. Dopo `lotto_05a_revisione.json`. |
| `lotto_05b_k112.json` | Lotto 5b (16/12/2026): 1 voce, K112. `rimuovi_carta` *Yahoo!* [Golgotha] da `Database_Speciale`: è una Missione (icona di tipo verificata sull'immagine); la voce nuova è scritta a mano in `Database_Missione` (`restrizioni` «Solo Doomtrooper o Eretici», `quantita` 0, keyword solo «Missione») e l'immagine passa da `image/Speciali/` a `image/Missioni/` nello stesso commit. Dopo `lotto_05b.json`. |

Le voci `W<nnn>` portano l'indice nel `correzioni_db.json` del wiki (generato il 2026-12-07,
sola lettura). La `W057` (*Spada Violator*, «IMPERIALE») è scartata: superata dalla `W145`
(«BAUHAUS», decisione dell'utente). Le voci `N<nnn>` sono le normalizzazioni: accento grave
(PERSONALITÀ, PUÒ, è, potrà) al posto di acuto, apostrofo o assenza, e lo spazio tolto
prima della virgola in *SSW4200P*.

## Nota: `_sostituisci_span` (editor_carte_gui.py), corretto nel Lotto E

Due difetti della funzione, che l'editor non aveva ancora emerso perché scrive solo interi e booleani, ora corretti:

- `ast` dà le colonne in **byte UTF-8** e la funzione le usava come indici di **carattere**: con un accento prima del
  valore sulla stessa riga (o dentro il valore) tagliava nel punto sbagliato, con sintassi rotta oppure, peggio, con un
  dato sbagliato e un file ancora valido (`"quantita": 3 }` -> 4 scritto come `34}`).
- divideva con `str.splitlines()`, che spezza anche su `\x0b`, `\x0c`, `\x1c`-`\x1e`, `\x85`, U+2028/9, mentre `ast`
  conta solo `\n`, `\r\n` e il solo `\r`: una stringa con quei caratteri spostava le righe successive.

La traduzione (riga, colonna in byte) -> indice di carattere è ora una sola, `PosizioniAst` in `editor_carte_gui.py`,
usata sia dall'editor sia da `applica_voci.py` (che prima aveva una classe `_Posizioni` sua, con `split("\n")`: il solo
`\r` non era contato). Il Lotto 1a era stato applicato con la conversione fatta a monte; la riesecuzione di tutti i
commit con voci sui database del commit padre dà file identici byte per byte.
