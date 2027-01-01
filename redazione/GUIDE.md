# Istruzioni per le guide di Caffè Corretto

Le guide sono la seconda sezione del blog, accanto alle notizie del giorno. Il nome della sezione
(oggi "Caffè Lungo") sta in `src/data/sito.json` → `guide` e si cambia dal pannello: nei testi
delle guide non scriverlo mai, scrivi "le nostre guide" se serve.

Le guide sono **sempreverdi**: devono restare vere e utili per anni e portare lettori da Google
nel tempo. Le modifica solo Daniele, o Claude su sua richiesta.

**Calendario (decisione di Daniele del 26/12/2026: più qualità, meno quantità).** La redazione lavora ogni
giorno verso le 10:00, ora di Roma, ma non pubblica ogni giorno una guida nuova:

- **martedì, venerdì e domenica**: una guida **nuova** (sezioni 1–7);
- **lunedì, mercoledì, giovedì e sabato**: si **migliora una guida già pubblicata** (sezione 10). Niente guide nuove.

Questo calendario sostituisce quello di dicembre (una guida nuova al giorno).

## 1. Scegliere il tema

1. Prendi il primo argomento non ancora scritto dal **piano editoriale** (sezione 6). Controlla in
   `src/content/guide/` che non esista già una guida sullo stesso argomento.
2. Se nelle notizie della settimana (`src/content/articoli/`) c'è un tema caldo che manca nel piano
   (es. "cos'è lo spread" quando lo spread è in prima pagina), puoi anticiparlo.
3. Pensa a cosa scrive la gente su Google (metodo con Google Trends e suggerimenti di ricerca: vedi il lotto dell'08/12/2026; titolo con le parole esatte della ricerca): "cos'è…", "come funziona…", "come si compra…",
   "conviene…?" (senza mai rispondere con un consiglio).

## 2. Regole sui fatti (non si derogano)

1. Solo fatti stabili e verificabili su **fonti ufficiali** (MEF, Banca d'Italia, BCE, Consob,
   Agenzia delle Entrate, Borsa Italiana, documenti originali). Elencale in `fonti`.
2. Aliquote, soglie e regole fiscali: verifica che siano ancora in vigore cercando sul web
   notizie recenti; indica l'anno ("dal 2026…") e ricorda di controllare le regole aggiornate.
3. Niente prezzi o quotazioni del giorno: invecchiano subito. Per i dati di oggi rimanda
   alle notizie con un link a `/articoli/`.
   Eccezione (26/12/2026): le guide su libretto, Supersmart e buoni postali hanno una **tabella dei tassi con la
   data di lettura**, perché è quello che la gente cerca. Si ricontrolla almeno una volta al mese su
   `buonielibretti.poste.it` (pagine `depositi-supersmart` e `buoni-fruttiferi-postali`): si aggiornano tassi, esempi,
   data scritta nel testo, mese nella descrizione e `aggiornato`. Se Poste non è leggibile, si usano i **fogli informativi** ufficiali
   su `media.poste.it` e `cdp.it` (si aprono anche quando il sito di Poste non risponde; gli indirizzi sono in `fonti` della guida
   sui buoni) e l'avviso di Cassa Depositi e Prestiti in Gazzetta, che dice quali serie aprono e quali chiudono. Se non si legge
   nemmeno quello, si lasciano tassi e data com'erano.
4. Gli esempi numerici sono ipotetici e lo dicono ("un esempio di pura matematica, non una previsione").
5. Nessun consiglio di investimento: mai "compra", "vendi", "conviene", "il migliore ETF".
   Si spiega come funziona, non cosa fare.

## 3. Stile

Lo stesso delle notizie (vedi `ISTRUZIONI.md`, sezione 2), con più calma: è un caffè lungo.

- **Titolo** con la parola chiave all'inizio, max 65 caratteri: "Cos'è un ETF: la guida semplice per chi parte da zero".
- **Attacco** con una scena o un'immagine quotidiana, mai "In questa guida vedremo…".
- Frasi brevi, esempi con cifre tonde.
- Termini tecnici come link al glossario la prima volta, `[TER](/glossario/ter/)`: sul sito compare la spiegazione al passaggio del mouse o al tocco. Regole complete in `ISTRUZIONI.md`, sezione 2. Nelle guide se ne possono usare di più (anche 15–20).
- Lettore immaginario: un risparmiatore di 45 anni che non ha mai aperto un conto titoli.

## 4. Struttura (1.000–1.600 parole)

1. Attacco (2–4 frasi, nessun titoletto).
2. `> **In 30 secondi.**` con 3–4 punti.
3. 4–7 sezioni `##` con titoletti che rispondono a domande ("Come si compra", "Quanto costa", "Le tasse, in breve").
   Una tabella quando aiuta (sigle, confronti).
4. Una sezione sui **rischi**, sempre.
5. `**Cosa significa per te:**` 2–3 frasi concrete, senza consigli.
6. `## Domande frequenti`: 3 domande che la gente cerca davvero, risposte di 2–3 frasi.
7. Chiusura con un link interno: alle notizie (`/articoli/`) o a un'altra guida (`/guide/<nome-file>/`).

## 5. Frontmatter e file

File `src/content/guide/<parola-chiave-con-trattini>.md` (es. `cos-e-lo-spread.md`): il nome del file
diventa l'indirizzo `/guide/cos-e-lo-spread/`, quindi **non cambiarlo mai dopo la pubblicazione**.

```yaml
---
titolo: "..."              # max 65 caratteri
descrizione: "..."         # 140–160 caratteri: la meta description di Google
data: 2026-11-24T10:00:00+01:00
tema: basi                 # basi | risparmio | azioni | obbligazioni | etf-fondi | cripto | tasse
livello: principiante      # principiante | intermedio
argomenti: ["etf", "indice"]  # 2–6 parole che, se compaiono in una notizia, la collegano a questa guida
fonti:
  - nome: "Ministero dell'Economia e delle Finanze"
    url: "https://..."
bozza: false
---
```

`argomenti` (obbligatorio): le parole che la gente legge nelle notizie quando questa guida serve
(es. per la guida su Ethereum: `["ethereum", "ether", "smart contract", "criptovalut"]`). In minuscolo,
senza accenti; una parola di 6 lettere o più vale anche come inizio di parola (`"obbligazion"` trova
obbligazione e obbligazioni). Il sito le usa per mettere la guida nel riquadro "Per capire meglio" sotto
le notizie giuste e nel "Leggi anche" delle altre guide. Evita parole troppo generiche ("soldi", "euro").

Se aggiorni una guida esistente (es. cambia un'aliquota), correggi il testo e aggiungi
`aggiornato: <data>`: Google apprezza le guide tenute aggiornate.

## 6. Piano editoriale (in ordine)

Già pubblicate: Cos'è un ETF · Come si comprano i BTP · Bitcoin spiegato semplice ·
Conto deposito o BTP · Cos'è lo spread BTP-Bund · Interesse composto · PAC · Fondo d'emergenza ·
Tasse sugli investimenti (12,5%, 26%, bollo) · Regime amministrato o dichiarativo · Minusvalenze ·
ETF ad accumulazione o a distribuzione · Come leggere il KID · Fondo pensione · TFR in azienda o
nel fondo pensione · Fondo di garanzia dei depositi (100.000 euro) · Inflazione · Tassi della BCE ·
Dividendi · FTSE MIB · Stablecoin · Conto titoli · Truffe finanziarie online ·
Come funziona la Borsa · Come investire 10.000 euro · ETF monetari · Differenza tra azioni e
obbligazioni · Libretto postale · Buoni fruttiferi postali · Conto cointestato alla morte di un
intestatario (lotto "domande più cercate", 28/11/2026) · Cos'è un'obbligazione e come si legge il
rendimento (29/11/2026) · Tasse sugli ETF con esempi · BTP o conto deposito con 1.000 euro ·
Come si dichiarano le criptovalute · Mutuo e tassi BCE (richiesta di Daniele del 25/11) ·
Ethereum spiegato semplice (01/12/2026) · Oro: come si investe (02/12/2026) ·
Recessione: cos'è e come si riconosce (03/12/2026) · Warren Buffett: chi era e le sue lezioni
(richiesta di Daniele, 03/12/2026) · BOT: cosa sono e come si comprano (04/12/2026) ·
BTP Italia e titoli legati all'inflazione (05/12/2026) ·
Polizze vita di ramo I: come funzionano (06/12/2026) ·
Rating: cos'è e come si legge (07/12/2026) ·
Volatilità: cos'è e come si misura (08/12/2026) ·
ETF ed ETP su Bitcoin: come funzionano (09/12/2026) ·
Wallet cripto: come si custodiscono le criptovalute (10/12/2026) ·
Quadro RW e IVAFE: investimenti all'estero (11/12/2026) ·
IPO: cos'è e come funziona la quotazione in Borsa (12/12/2026) ·
Certificati di investimento: cosa sono e i rischi (13/12/2026) ·
Obbligazioni societarie: come funzionano e i rischi (14/12/2026) ·
Investire per i figli: libretto per minori, buoni e PAC (15/12/2026) ·
Patrimoniale: cos'è e come funziona in Italia e nel mondo (16/12/2026) ·
Come investire con pochi soldi, anche 50 euro al mese (17/12/2026) ·
Fondi comuni di investimento: come funzionano e quanto costano (18/12/2026) ·
Obbligazioni subordinate e bail-in: cosa rischi davvero (19/12/2026) ·
Nasdaq: cos'è e cosa c'è dentro l'indice tecnologico (20/12/2026) ·
Rapporto P/E: cos'è e come si legge il prezzo/utili (21/12/2026) ·
Libretto postale cointestato: prelievi e morte di un intestatario (22/12/2026) ·
Buoni postali di carta: come sapere quanto vale un vecchio buono (23/12/2026) ·
Buoni fruttiferi postali indicizzati all'inflazione: come funzionano (24/12/2026) ·
Dichiarazione di successione: quando serve e come si presenta (25/12/2026) ·
Quattordicesima della pensione: a chi spetta e quanto vale (26/12/2026) ·
Pensione di reversibilità: a chi spetta, quote e limiti di reddito (27/12/2026) ·
Detrazioni e deduzioni: la differenza con esempi (29/12/2026) ·
Pensione anticipata: requisiti 2027, finestre e Quota 64 (01/01/2027) ·
Lotto "ricerche più fatte su Google" (richiesta di Daniele, 08/12/2026, da Google Trends Italia):
BTP Valore · Oro usato al grammo · Rivalutazione pensioni 2027 · S&P 500 · Giacenza media ISEE 2027 ·
Calcolo pensione INPS · Imposta di bollo conto corrente · MSCI World · Rendimento BTP netto.
Lotto "rafforzare le ricerche dove già appariamo" (richiesta di Daniele, 17/12/2026, da Search Console:
"imposta di bollo buoni postali", "libretto postale interessi", "buoni fruttiferi"): Imposta di bollo sui buoni
postali · Buoni postali scaduti e prescrizione · Buoni postali in eredità · Offerte Supersmart del libretto ·
Conto deposito libero o vincolato · Riscatto della laurea · Contributi volontari INPS.

Prossime guide automatiche, in ordine. **Dal 17/12/2026 (richiesta di Daniele) la coda dà la precedenza ai
temi dove il sito appare già su Google**: buoni postali, libretti, conti deposito, pensioni, tasse sul risparmio.
Ogni guida di questi temi deve linkare almeno 2 guide dello stesso gruppo (per esempio
`/guide/buoni-fruttiferi-postali-come-funzionano/`, `/guide/libretto-postale-come-funziona/`,
`/guide/imposta-di-bollo-buoni-postali/`, `/guide/calcolo-pensione-inps-come-si-calcola/`) e il calcolatore
giusto (sezione 9). Quando allunghi il piano, metà dei temi nuovi deve venire da questi gruppi.

1. CCT: cosa sono i Certificati di credito del Tesoro (obbligazioni)
2. Successione: cosa succede a titoli e conto titoli (risparmio)
3. Come si legge il bilancio di un'azienda quotata (azioni)
4. Dow Jones: cos'è e perché è diverso dall'S&P 500 (azioni)
5. Vendita allo scoperto: cos'è e come funziona (azioni)
6. Opzioni call e put spiegate semplici (azioni)
7. Staking cripto: come funziona e come si tassa (cripto)
8. Asset allocation: cos'è e come si divide il portafoglio (basi)

Quando pubblichi una guida, spostala da questo elenco alla riga "Già pubblicate". Quando il lotto
straordinario è uscito, sposta anche quei titoli in "Già pubblicate".

## 7. Revisione e pubblicazione

Le guide nuove escono **martedì, venerdì e domenica** alle 10:00; gli altri giorni si migliora una guida
esistente (sezione 10). In entrambi i casi il branch è `guida-AAAA-MM-GG`.
Prima di aprire la pull request fai la rilettura severa (fatti sulle fonti ufficiali, nessun consiglio,
lunghezze di titolo e descrizione, link interni funzionanti, nessun doppione di una guida esistente) e
`npm run build` senza errori. Se resta un dubbio serio su un fatto, toglilo.
Poi apri la pull request "Guida: <titolo>" **normale (non bozza)**: il workflow GitHub **Pubblica**
rifà la build e la unisce da solo (squash). Tu non la unisci. Se la guida non regge, aprila come
**bozza** con il motivo: non viene pubblicata. Il workflow rifiuta file diversi dalla guida,
`src/data/glossario.json` e `redazione/GUIDE.md`.

Quando nel piano editoriale (sezione 6) restano meno di 7 argomenti, aggiungine altri 7 in fondo
(domande molto cercate in Italia), controllando che nessuno ripeta una guida già pubblicata.

## 8. Termini mancanti nel glossario

Ogni volta che scrivi una guida, esegui `npm run build` prima di iniziare e guarda gli avvisi
`[glossario] termine "<id>" non trovato`: sono termini usati negli articoli del mattino che mancano.
Aggiungili tu a `src/data/glossario.json` (solo aggiunte: `id` uguale a quello usato, `termine`,
`spiegazione` in 1–2 frasi, max 200 caratteri, vera per sempre) nella stessa pull request della guida.

**Pagine del glossario (dal 15/12/2026).** Ogni voce di `src/data/glossario.json` diventa da sola una pagina
`/glossario/<id>/` ("<Termine>: cos'è e cosa significa"). Google la indicizza solo se la voce ha anche il campo
`approfondimento` (almeno 400 caratteri, meglio 800–1.100): senza, la pagina esiste ma è nascosta a Google.
- Ogni termine **nuovo** che aggiungi deve avere subito anche l'`approfondimento`.
- In più, **ogni giorno** scrivi l'`approfondimento` di **8 voci che ancora non ce l'hanno**, partendo da quelle
  usate più spesso negli articoli e nelle guide (conta le occorrenze di `/glossario/<id>/` in `src/content/`).
  Quando non ne restano, migliora le voci più cercate.
- Come scriverlo: 3 paragrafi in Markdown separati da una riga vuota, in seconda persona, tono delle guide.
  1) cos'è, con parole semplici e un'immagine concreta; 2) come funziona, con un esempio in euro;
  3) un paragrafo che inizia con `**Perché ti riguarda.**` o `**Da sapere.**` (rischi, tasse, errori comuni).
  Collega 2–6 altre voci con `[parola](/glossario/<id>/)` (solo id che esistono, mai la voce stessa).
  Solo fatti veri per sempre o verificati su fonti ufficiali; niente numeri che cambiano ogni settimana
  (prezzi, tassi del giorno); niente consigli d'acquisto. Le virgolette dentro il testo JSON vanno scritte `\"`.

## 9. Calcolatori

Il blog ha calcolatori gratuiti in `/calcolatori/` (interesse composto, buoni postali, interessi del libretto,
imposta di bollo).
Quando una guida parla di questi argomenti, linka il calcolatore nel testo, per esempio
`[calcolatore dell'imposta di bollo](/calcolatori/imposta-di-bollo/)`. Il riquadro "Fai il conto"
in fondo alle guide compare da solo se l'indirizzo della guida contiene una parola di `argomenti`
in `src/lib/calcolatori.ts` (file che la redazione automatica non modifica). Aliquote e soglie dei
calcolatori stanno in `src/lib/calcoli.ts`: se una guida scopre che sono cambiate, lo segnala nella PR.

## 10. Giorni di miglioramento (lunedì, mercoledì, giovedì, sabato)

Una sola guida al giorno, fatta bene. L'obiettivo è che chi la legge trovi una risposta più completa, più
precisa e più aggiornata di prima, non che la pagina sembri nuova.

**Quale guida.** Prendi la prima della coda qui sotto che rispetta tutte e tre le condizioni; se la coda è
finita, prendi quella con la data più vecchia (`aggiornato`, o `data` se manca):
1. non è stata pubblicata o aggiornata negli ultimi 30 giorni;
2. nessuna pull request aperta la sta già modificando (controlla con `gh api`);
3. non è già stata migliorata in questo giro (riga "Già migliorate").

Eccezione: se è cambiata una legge, un'aliquota o una soglia citata in una guida, quella guida passa davanti a
tutte, anche se è recente.

**Coda, in ordine:**

1. `fondo-garanzia-depositi-100000-euro`
2. `rivalutazione-pensioni-2027` (dal 7/1/2027)
3. `giacenza-media-isee-2027` (dal 7/1/2027)
4. `conto-titoli-cos-e-quanto-costa`
5. `cos-e-un-etf`
6. `minusvalenze-come-recuperarle`
7. `regime-amministrato-o-dichiarativo`
8. `fondo-di-emergenza-quanto-tenere`
9. `pac-piano-di-accumulo`
10. `interesse-composto-spiegato-semplice`
11. `etf-accumulazione-o-distribuzione`
12. `tassi-bce-mutuo-conto`
13. `inflazione-cos-e-come-funziona`
14. `cos-e-lo-spread-btp-bund`
15. `dividendi-come-funzionano`
16. `bitcoin-spiegato-semplice`

Già migliorate: `tasse-sugli-investimenti-italia` (28/12/2026; Tobin tax al 2027 aggiornata il 31/12) ·
`tfr-in-azienda-o-fondo-pensione` (30/12/2026; quando esce la relazione COVIP di giugno 2027, aggiornare la tabella
dei rendimenti di dieci anni) ·
`buoni-fruttiferi-postali-come-funzionano` (31/12/2026, fuori coda perché dal 29/12 sono cambiati i tassi; la tabella del
buono per i minori vale per la serie del 29/12/2026: a ogni nuova serie va rifatta).

Da ricontrollare appena possibile, perché la legge di bilancio 2027 (legge 30 dicembre 2026, n. 242) è in Gazzetta:
- `rivalutazione-pensioni-2027`, **prima di tutte le altre**: il comma 234 cambia le percentuali sopra 4 volte il minimo
  (secondo la stampa 90, 60, 47, 37 e 32%), quindi vanno rifatti tabella ed esempi. Non aspettare il 7/1. Attenzione: la
  circolare INPS 134 del 30/12/2026 ha applicato a gennaio percentuali diverse (85% e 53% nelle prime due fasce sopra 4 volte
  il minimo); secondo la stampa le differenze arrivano a marzo e aprile.
- `quattordicesima-pensione-a-chi-spetta`: togliere la frase sul voto finale del Senato ancora da fare.
- `pensione-anticipata-requisiti-come-funziona`: quando l'INPS pubblica le istruzioni per Quota 64, togliere la frase che le dà
  per non ancora uscite; dopo il 30/4/2027 (termine per le domande) riscrivere titolo, riassunto e sezione su Quota 64.

**Cosa fare, in quest'ordine:**
1. **Fatti.** Ricontrolla sulle fonti ufficiali ogni regola, aliquota, soglia e data. Correggi ciò che è
   cambiato e scrivi l'anno. In `fonti` metti la pagina precisa, non la home page del sito.
2. **Domande senza risposta.** Cerca sul web l'argomento e guarda che cosa chiede la gente. Aggiungi solo
   quello che manca davvero: un caso pratico, una tabella, un esempio in euro, una domanda frequente.
3. **Chiarezza.** Togli ripetizioni e frasi vuote, accorcia i paragrafi lunghi, rendi utile l'attacco.
4. **Collegamenti.** Aggiungi i link alle guide uscite dopo e al calcolatore giusto (sezione 9). Se serve,
   aggiungi in una o due guide vicine un link verso questa: lì tocca solo quella frase, senza `aggiornato`.

**Cosa non fare:**
- Non cambiare il nome del file né `data` (cambiando `data` la guida sembrerebbe nuova).
- Non allungare per allungare: massimo circa 2.000 parole. Una guida più corta e più chiara va benissimo.
- Non cambiare il titolo, se non è sbagliato o oltre i 65 caratteri: Google lo conosce già.
- Metti `aggiornato: <oggi alle 10:00>` **solo** se hai cambiato la sostanza (fatti, sezioni, esempi, risposte),
  mai per ritocchi di forma o di link.

Se dopo il controllo la guida è già a posto, segnala "controllata, nessuna modifica" nella riga "Già migliorate"
e passa alla successiva della coda, fino a un massimo di tre guide controllate.

**Pubblicazione.** Come nella sezione 7 (rilettura severa, build, pull request non in bozza, unione affidata al
workflow Pubblica), con titolo `Guida migliorata: <titolo>`. Nella descrizione spiega cosa è cambiato e perché, con
le fonti. Togli la guida dalla coda e aggiungila a "Già migliorate" con la data. Il lavoro sul glossario della
sezione 8 vale anche in questi giorni.
