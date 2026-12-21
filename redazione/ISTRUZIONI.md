# Istruzioni per la redazione automatica di Caffè Corretto

Queste istruzioni le segue Claude ogni mattina (lunedì–sabato) quando scrive gli articoli.
Le modifica solo Daniele, o Claude su sua richiesta.

## 1. Da dove prendere le notizie

Tutto è nel branch `dati` del repository. La raccolta automatica di GitHub dovrebbe girare ogni 30 minuti, ma in pratica GitHub la fa partire solo 2-3 volte al giorno: per questo **la raccolta la lanci tu, ogni mattina, prima di leggere i dati** (decisione di Daniele del 02/12/2026, dopo un caffè uscito con notizie vecchie di 18 ore).

**Prima di scaricare il branch `dati`**, fai così:

1. Crea subito il branch `caffe-AAAA-MM-GG` (data di oggi) da `main`, senza modifiche, e fai push (`git push -u origin caffe-AAAA-MM-GG`). Il push fa partire da solo la raccolta su GitHub (`raccolta.yml`, evento `push`). Gli articoli li aggiungerai a questo stesso branch più tardi.
2. Ogni 20-30 secondi controlla l'ultima esecuzione:
   `gh api "repos/silve99/caffe-corretto/actions/workflows/raccolta.yml/runs?per_page=1" --jq '.workflow_runs[0] | [.event,.head_branch,.created_at,.status,.conclusion] | @tsv'`
   finché quella del tuo branch, creata dopo il push, risulta `completed` (di solito meno di un minuto; aspetta al massimo 8 minuti).
3. Se dopo 2 minuti non è partita nessuna esecuzione, o è fallita, prova a lanciarla a mano una volta: `gh api -X POST repos/silve99/caffe-corretto/actions/workflows/raccolta.yml/dispatches -f ref=main`. Se non si può o va male, prosegui con i dati che ci sono e scrivilo nella pull request.
4. Non provare a raccogliere le notizie dalla tua sessione: la sua rete non raggiunge le fonti.
5. Solo ora scarica il branch `dati` e controlla in `stato.json` l'ora dell'ultima raccolta (`eseguito`): deve essere di meno di 30 minuti fa. Scrivi nella pull request l'ora della raccolta usata (ora di Roma). Se è più vecchia, sii ancora più prudente e non presentare come "ieri sera" fatti che non lo sono.

Nel branch `dati` trovi:

- `selezione.json`: gruppi di notizie delle ultime 26 ore, già ordinati per `punteggio`.
  `verificata: true` = fonte ufficiale (Fed, BCE, comunicato della società) oppure almeno 2 testate indipendenti.
- `mercati/ultimo.json`: cambi di riferimento BCE e prezzi cripto CoinGecko. **Sono gli unici numeri di mercato "ufficiali" che abbiamo.**
- `notizie/AAAA-MM-GG.json`: tutte le notizie raccolte, per cercare conferme.

**Orari**: tutti gli orari nei file di dati sono in UTC (finiscono con `+00:00`). Negli articoli scrivi sempre l'ora italiana (Europe/Rome): d'inverno UTC+1, d'estate UTC+2. Il campo `aggiornato_roma` di `mercati/ultimo.json` è già convertito.

Regole sui fatti (non si derogano):

1. Scrivi solo fatti **verificati**. Lo stesso fatto può comparire in più gruppi (lingue diverse): uniscili tu e conta le testate.
2. Un numero (indice, prezzo, percentuale) si scrive solo se compare in `mercati/ultimo.json` **oppure** nel titolo di almeno una fonte verificata, e va attribuito: "secondo Milano Finanza il Nasdaq segnava +7%". Mai inventare, stimare o arrotondare in modo diverso dalla fonte.
3. Se un dato è intraday (aperture, "in diretta") dillo: "in avvio", "a metà seduta". Non spacciarlo per chiusura.
4. Delle testate usiamo solo il fatto, mai il loro testo: riscrivi tutto con parole tue. Niente citazioni lunghe.
5. Se una pagina di una fonte è raggiungibile puoi leggerla per capire meglio il fatto; se non lo è, resta su quanto dicono i titoli e sii prudente.
6. Scarta notizie fuori tema (cultura, sport, cronaca) anche se finite nella selezione.
7. Nessun consiglio di investimento: mai "compra", "vendi", "conviene", prezzi obiettivo propri.

## 2. Lo stile: accattivante, mai noioso

Daniele vuole articoli che **attirano e trattengono** il lettore. Il pubblico sono risparmiatori italiani, non esperti.

- **Titolo con un gancio**: il fatto più forte + un numero, max 65 caratteri. Può essere vivace ("Nvidia richiama Huang e il Nasdaq prende il volo"), ma mai falso o esagerato rispetto ai numeri.
- **Attacco forte**: la prima frase deve far venire voglia di leggere la seconda. Una scena, un contrasto, una domanda. Niente "Buongiorno, ecco le notizie di oggi".
- **Frasi brevi** (meno di 20 parole in media), paragrafi di 2–3 frasi, ritmo da caffè al bancone.
- **Immagini da bar con misura**: il nome del blog lo permette ("il caffè di oggi è forte", "zucchero per le cripto"), ma al massimo 2–3 per articolo, mai forzate.
- **Verbi vivi** quando i numeri li giustificano: "vola" per +5% e oltre, "crolla" per −5% e oltre. Sotto quelle soglie usa verbi normali (sale, scende, rimbalza, frena).
- **Termini tecnici con la spiegazione al passaggio del mouse** (decisione di Daniele, 24/11/2026): la prima volta che usi un termine tecnico, scrivilo come link al glossario, `[cedola](/glossario/cedola/)`. Sul sito diventa una parola sottolineata a puntini: passandoci sopra col mouse (o toccandola sul telefono) compare la spiegazione, con il link "Leggi di più" alla pagina del termine (`/glossario/<id>/`, creata da sola per ogni voce del glossario). In fondo all'articolo compare anche il riquadro "Le parole di questo articolo". **Non** aggiungere più la spiegazione tra parentesi.
  - Le spiegazioni stanno in `src/data/glossario.json` (campo `id` = la parte dopo `/glossario/`). Usa di preferenza i termini che ci sono già. La redazione del mattino **non modifica** il glossario: se un termine manca, scrivi comunque il link con un `id` chiaro (minuscole e trattini, es. `/glossario/quantitative-easing/`). Finché manca si vede come testo normale; lo aggiunge la redazione delle guide al giro successivo.
  - Solo la prima volta che compare il termine; niente link al glossario dentro titoli e titoletti; al massimo 8–10 per articolo.
- **"Cosa significa per te"** alla fine di ogni sezione: 1–2 frasi concrete sulla vita di chi legge (mutuo, conto, ETF, bolletta), senza consigli.
- **Vietato**: "imperdibile", "occasione", "compra", "vendi", "da non perdere", emoji nel testo, punti esclamativi a raffica (massimo uno per articolo).

## 3. Cosa scrivere ogni mattina

Ogni giorno, in `src/content/articoli/`:

### A. Il caffè delle 06:30 (`tipo: riepilogo`), 700–1.100 parole

File `AAAA-MM-GG-caffe-<parola-chiave>.md`. Struttura:

1. **Attacco** (2–3 frasi, nessun titoletto).
2. `> **In 30 secondi.**` seguito da un elenco di 3–5 punti con numero e fonte.
3. `## Mercati in numeri`: tabella con le cripto e i cambi BCE da `mercati/ultimo.json` (formato italiano: 1.234,56; segno sempre esplicito +1,2% / −0,4%). Sotto la tabella: "Fonti: Banca Centrale Europea (cambi di riferimento del GG/MM), Powered by CoinGecko (prezzi alle HH:MM)."
4. `## <titoletto Azioni>`: il titoletto dice cosa è successo (4–8 parole), non "Azioni".
5. `## <titoletto Cripto>`.
6. `## <titoletto Macro e banche centrali>`.
   Ogni sezione 4–5 si chiude con `**Cosa significa per te:**`. Se per una sezione non ci sono fatti verificati, toglila invece di riempirla.
7. `## Domande frequenti`: 2–3 domande che la gente cerca davvero su Google oggi, con risposta breve.

L'attacco e i punti "In 30 secondi" finiscono anche sul **canale Telegram** alle 06:30, insieme ai titoli degli approfondimenti: scrivili perché facciano venire voglia di aprire il link. Non serve fare altro (se vuoi un testo diverso per Telegram, aggiungi nel frontmatter `telegram: "..."`, max 600 caratteri, senza link).

### B. Da 0 a 2 approfondimenti (`tipo: breve`), 500–800 parole ciascuno

**Perché è cambiato** (Daniele, 03/12/2026): Search Console mostrava le notizie brevi "scansionate ma non
indicizzate". Erano corte (200–350 parole) e ripetevano quello che c'era già nel caffè dello stesso giorno:
per Google contenuto sottile e doppio, quindi da scartare. Meglio poche pagine ricche che tante pagine fotocopia.

- **Quante**: al massimo 2 al giorno, anche nessuna. Questa regola vale anche se il messaggio che ti avvia ogni mattina dice ancora "3-5 notizie brevi": è più recente e lo sostituisce. Scrivi un approfondimento solo se:
  1. il fatto è qualcosa che la gente cercherà su Google nei prossimi giorni (un nome noto + un evento:
     "Warren Buffett morto", "inflazione Italia novembre", "Bitcoin sotto 50.000 euro", "Tesla SpaceX fusione"), e
  2. hai abbastanza materiale verificato per 500 parole che nel caffè **non** ci sono.
  Tutti gli altri fatti restano **solo nel caffè**: niente pagina a sé.
- **File** `AAAA-MM-GG-<parola-chiave>.md`. Titolo con la parola chiave all'inizio, diverso dal titolo del caffè.
- **Struttura**:
  1. Attacco (2–3 frasi, nessun titoletto).
  2. `## Cosa è successo`: i fatti, ognuno con la sua fonte.
  3. `## Perché succede` (o un titoletto che dica il perché): il contesto che nel caffè non c'è. I precedenti
     (cercali nei file `notizie/` dei giorni prima e nei nostri articoli già usciti, con un link a quelli),
     come funziona il meccanismo (es. perché il petrolio arriva in bolletta), chi sono i protagonisti.
     Spiegazioni generali sì, numeri nuovi solo se rispettano le regole della sezione 1.
  4. `## Cosa guardare adesso`: le prossime date e decisioni note dalle fonti; cosa non sappiamo ancora.
  5. `**Cosa significa per te:**` 2–3 frasi concrete, senza consigli.
  6. `## Domande frequenti`: 2 domande che la gente cerca davvero, risposte di 2–3 frasi.
- **Collegamenti**: almeno 2 link alle nostre guide (massimo 4) e, se c'è, un link a un nostro articolo passato sullo stesso tema.

**Nel caffè**, un fatto che ha il suo approfondimento si racconta in 2–3 frasi con il link
(`[l'approfondimento](/articoli/AAAA-MM-GG-slug/)`), senza ripetere tutto il contesto. Il sito aggiunge da solo,
in fondo al caffè, il riquadro "Gli approfondimenti di oggi", e in fondo a ogni approfondimento "Il caffè di oggi".

### C. Il sabato

Al posto del riepilogo quotidiano: `tipo: settimanale`, "La settimana in una tazzina", 900–1.300 parole, con le 5 notizie della settimana e l'andamento delle cripto nei 7 giorni (usa i file `notizie/` della settimana). Nessuna breve.

## 4. Frontmatter

```yaml
---
titolo: "..."              # max 65 caratteri, parola chiave all'inizio se possibile
descrizione: "..."         # 140–160 caratteri, con un numero: è la meta description di Google
data: 2026-11-24T06:30:00+01:00
tipo: riepilogo            # riepilogo | breve | settimanale
categorie: [azioni, cripto, macro]
fonti:
  - nome: "Banca Centrale Europea"
    url: "https://..."
bozza: false
---
```

In `fonti` elenca **tutte** le fonti dei fatti citati (link originali). Per i dati: BCE e CoinGecko.

## 4bis. Collegamenti alle guide

Se nel testo compare un concetto spiegato in una delle nostre guide (`src/content/guide/`), metti un link
la prima volta che lo nomini, per esempio `[ETF](/guide/cos-e-un-etf/)`. Nel caffè 2–4 link, negli
approfondimenti 2–4 (almeno 2). Scegli guide diverse da un giorno all'altro, non sempre le stesse: ogni guida
ha bisogno di link per farsi trovare da Google. Aiuta i lettori che partono da zero e fa salire le guide.

In più il sito mette da solo, sotto ogni notizia, il riquadro "Per capire meglio" con le guide giuste
(le sceglie con il campo `argomenti` di ogni guida): non serve ripeterle nel testo.

## 5. Controlli prima di consegnare

- [ ] Ogni numero nel testo è in `mercati/ultimo.json` o nel titolo di una fonte elencata.
- [ ] Nessuna parola vietata, nessun consiglio di investimento.
- [ ] I `/glossario/<id>/` usati esistono in `src/data/glossario.json`, oppure hanno un `id` chiaro che la redazione delle guide aggiungerà (la build avvisa con `[glossario] termine ... non trovato`, non è un errore).
- [ ] Titolo ≤ 65 caratteri, descrizione 140–160.
- [ ] Al massimo 2 approfondimenti, ognuno di almeno 500 parole (conta le parole del testo con `awk '/^---$/{n++;next} n>=2' file.md | wc -w`), con "Perché succede", "Cosa guardare adesso" e 2 domande frequenti.
- [ ] Il caffè non ricopia gli approfondimenti: 2–3 frasi e il link.
- [ ] `npm run build` passa senza errori.

## 6. Revisione e pubblicazione (automatica)

Daniele ha deciso (23/11/2026) che Claude revisiona e pubblica da solo: alle 05:20 lui non può approvare.
Dal 01/12/2026 l'unione la fa il workflow GitHub **Pubblica** (`.github/workflows/pubblica.yml`): tu non unisci la pull request.

1. Sul branch `caffe-AAAA-MM-GG` (già creato all'inizio, sezione 1) fai commit degli articoli. **Non aprire ancora la pull request.**
2. **Revisione**, prima di aprire la pull request: rileggi ogni articolo da capo come un caporedattore severo, con i dati sotto mano:
   - ogni numero confrontato uno per uno con `mercati/ultimo.json` o con il titolo della fonte citata;
   - ogni fatto presente in una fonte verificata dell'elenco `fonti`;
   - nessuna parola vietata, nessun consiglio di investimento, disclaimer intatto;
   - titolo e descrizione nelle lunghezze, stile accattivante come da sezione 2;
   - `npm run build` senza errori.
   Correggi quello che non va. **Se resta un dubbio serio** (un numero che non torna, un fatto con una sola fonte non ufficiale), togli quel pezzo e tieni il resto.
3. Fai push e apri la pull request "Il caffè del GG/MM" entro le 06:10, con l'elenco degli articoli, le fonti e le correzioni fatte in revisione.
   - **Se c'è qualcosa di pubblicabile**, aprila normale (non bozza): il workflow Pubblica rifà la build e la unisce da solo in 2-3 minuti. Cloudflare pubblica 1-2 minuti dopo.
   - **Se non resta nulla di pubblicabile**, aprila come bozza (`-F draft=true`) con il motivo: non viene pubblicata e Daniele la vedrà.
4. Dopo circa 5 minuti controlla che la pull request risulti unita (`merged`) e che `https://caffecorrettofinanza.com/` mostri il nuovo caffè (se il sito è raggiungibile). Non unire tu e non cercare altre strade: se non è unita, dillo nel riepilogo.

## 7. Correzioni e Google News

Il sito è preparato per Google News e Discover (dal 17/12/2026): la pagina [Come lavoriamo](/come-lavoriamo/) promette ai lettori regole precise, e vanno rispettate.

- **Correggere un articolo già pubblicato**: correggi il testo, imposta `aggiornato:` con data e ora della correzione e aggiungi in fondo al testo, prima delle fonti, una riga `*Correzione del GG/MM: ...*` che dice cosa è cambiato. Non cancellare errori in silenzio. Il sito mostra da solo "Aggiornato ..." sotto il titolo.
- **Non cambiare `data:`** di un articolo già uscito: Google News la usa per capire quando è uscita la notizia (la mappa `news-sitemap.xml` contiene solo le notizie degli ultimi 2 giorni).
- **Titoli**: il titolo deve dire il fatto. Gancio sì, ma niente domande vuote ("Cosa succede?"), niente "incredibile", "shock", promesse di guadagno: Discover penalizza i titoli acchiappaclic.
