---
titolo: "Wallet cripto: cos'è e come si custodiscono le criptovalute"
descrizione: "Wallet cripto spiegato semplice: differenza tra wallet custodial e personale, hot e cold, frase di recupero, tutele del regolamento MiCA e rischi da conoscere."
data: 2026-12-10T10:00:00+01:00
tema: cripto
livello: principiante
argomenti: ["wallet", "chiave privata", "chiavi private", "frase di recupero", "custodia", "exchange"]
fonti:
  - nome: "Regolamento (UE) 2023/1114 sui mercati delle cripto-attività (MiCA)"
    url: "https://eur-lex.europa.eu/eli/reg/2023/1114/oj/ita"
  - nome: "ESMA – MiCA, articolo 75: custodia e amministrazione delle cripto-attività per conto dei clienti"
    url: "https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-75-providing-custody-and"
  - nome: "Regolamento (UE) 2023/1113 sui dati che accompagnano i trasferimenti di fondi e di cripto-attività"
    url: "https://eur-lex.europa.eu/eli/reg/2023/1113/oj/ita"
  - nome: "Banca d'Italia – FAQ sui prestatori di servizi per le cripto-attività (CASP)"
    url: "https://www.bancaditalia.it/compiti/vigilanza/accesso-mercato/soggetti-mercato-cripto-attivita/casp/faq-casp/"
  - nome: "Consob – CASP, prestatori di servizi per le cripto-attività"
    url: "https://www.consob.it/it/web/area-pubblica/micar-casp"
  - nome: "Autorità europee di vigilanza (ESMA, EBA, EIOPA) – Scheda informativa sulle cripto-attività (ottobre 2025)"
    url: "https://www.esma.europa.eu/sites/default/files/2025-10/Updated_Joint_ESAs_Factsheet_on_crypto-assets_IT.pdf"
bozza: false
---

Hai comprato i tuoi primi euro di Bitcoin su un'app. Poi un amico ti guarda serio e chiede: "Ma le chiavi ce le hai tu?". Tu pensavi che le chiavi servissero per la macchina. Benvenuto nel mondo dei wallet: la parte meno raccontata delle cripto, ma quella che decide se i tuoi soldi restano tuoi.

> **In 30 secondi.**
> - Un wallet non contiene le criptovalute: custodisce le **chiavi** che servono per usarle.
> - Puoi lasciarle a una piattaforma (wallet custodial) o tenerle tu (wallet personale): cambia chi è responsabile.
> - In Europa le piattaforme di custodia devono essere autorizzate secondo il regolamento **MiCA** e tenere le cripto dei clienti separate dalle proprie.
> - Con un wallet personale nessuno può bloccarti, ma nessuno può nemmeno aiutarti se perdi la frase di recupero.

## Cos'è un wallet cripto, davvero

La parola inglese [wallet](/glossario/wallet/) vuol dire portafoglio, ma l'immagine inganna. Le [criptovalute](/glossario/criptovaluta/) non stanno dentro l'app o nella chiavetta. Stanno scritte sulla [blockchain](/glossario/blockchain/), il grande registro pubblico che tiene il conto di chi possiede cosa.

Il wallet custodisce un'altra cosa: le chiavi. Ce ne sono due tipi:

- la [chiave pubblica](/glossario/chiave-pubblica/), da cui nasce il tuo [indirizzo](/glossario/indirizzo-cripto/): è come un IBAN, lo puoi dare a chiunque per ricevere;
- la [chiave privata](/glossario/chiavi-private/), che serve per spendere: è come la firma su un assegno, solo che chi la copia diventa te.

Ecco la regola d'oro del settore, da tenere a mente per tutta la guida: **chi controlla la chiave privata controlla le monete**. Non conta di chi è il nome sul contratto o sulla carta d'identità.

## Wallet custodial o wallet personale

La prima scelta non è tecnica, è di fiducia: chi tiene le chiavi?

**Wallet custodial.** Compri su una piattaforma, un [exchange](/glossario/exchange/) o un'app, e lasci lì le cripto. Le chiavi le gestisce lei per te. Entri con email e password, come in banca online. Se dimentichi la password, la recuperi con l'assistenza. Il rovescio della medaglia: dipendi dalla piattaforma. Se fallisce, viene attaccata dagli hacker o blocca i prelievi, tu aspetti.

**Wallet personale** (in gergo *self-custody* o non custodial). Le chiavi le hai solo tu. Nessuna piattaforma può congelare il conto o sparire con i tuoi soldi. Ma la responsabilità è tutta tua: non esiste un numero verde, né un "password dimenticata".

| | Wallet custodial | Wallet personale |
|---|---|---|
| Chi tiene le chiavi | La piattaforma | Tu |
| Se dimentichi l'accesso | Recupero con l'assistenza | Serve la frase di recupero, altrimenti è perso |
| Rischio principale | Fallimento, attacco o blocco della piattaforma | Errore tuo, furto della frase, truffa |
| Regole europee | Il prestatore è vigilato secondo MiCA | Nessun intermediario: decidi tutto tu |

Non c'è una scelta giusta per tutti. Molte persone usano entrambi: una piccola parte sull'app per muoversi in fretta, il resto altrove. È un modo di organizzarsi, non un consiglio.

## Hot wallet e cold wallet

Tra i wallet personali c'è una seconda distinzione: quanto sono collegati a internet.

- Un [hot wallet](/glossario/hot-wallet/) è un'app sul telefono o un'estensione del browser. Comodo, sempre a portata di mano, ma vive su un dispositivo connesso: se il telefono è infettato da un programma malevolo, le chiavi possono essere rubate.
- Un [cold wallet](/glossario/cold-wallet/) tiene le chiavi lontano dalla rete. Il caso più diffuso è l'[hardware wallet](/glossario/hardware-wallet/), un piccolo dispositivo simile a una chiavetta USB. Le operazioni si confermano sul dispositivo stesso, così la chiave privata non passa mai dal computer.

Una metafora da bar: l'hot wallet è il portamonete in tasca, il cold wallet è la cassaforte in cantina. Nel primo tieni gli spiccioli per il caffè, nella seconda quello che non ti serve ogni giorno.

## La frase di recupero: il vero tesoro

Quando crei un wallet personale, ti viene mostrata una sequenza di parole, di solito 12 o 24: la [frase di recupero](/glossario/frase-di-recupero/), detta anche *seed phrase*. È la chiave maestra. Con quelle parole, in ordine, chiunque può ricostruire il tuo wallet su qualsiasi dispositivo, in qualsiasi parte del mondo.

Le conseguenze sono due, e vanno lette due volte:

1. **Se la perdi** e si rompe il telefono o la chiavetta, le tue cripto restano sulla blockchain ma nessuno potrà più muoverle. Mai più.
2. **Se qualcuno la vede**, può svuotare il wallet in pochi minuti. E una transazione cripto non si annulla.

Le abitudini che si leggono più spesso nei materiali di sicurezza del settore: scriverla a mano su carta, conservarla in un luogo sicuro, non fotografarla, non salvarla in una nota sul telefono, non mandarla via email o chat. E soprattutto: **nessuna azienda seria, nessun supporto tecnico, nessun "consulente" ti chiederà mai la frase di recupero**. Chi la chiede è un truffatore, sempre.

## Le tutele di MiCA per chi lascia le cripto a una piattaforma

Dal 30 dicembre 2024 in tutta Europa valgono le regole di [MiCA](/glossario/mica/), il regolamento sulle cripto-attività, per chi offre servizi sulle cripto. Chi custodisce cripto per conto dei clienti è un [CASP](/glossario/casp/), cioè un prestatore di servizi per le cripto-attività, e deve essere autorizzato. L'articolo 75 del regolamento gli impone alcune regole precise:

- tenere le cripto dei clienti **separate** dalle proprie, anche sulla blockchain;
- proteggerle per legge dai suoi creditori: se la piattaforma fallisce, **non possono essere usate per pagarne i debiti**;
- avere una politica di custodia per ridurre i rischi di frode, attacchi informatici e negligenza;
- risponderne se le perde per un incidente a lui attribuibile, fino al valore di mercato delle cripto al momento della perdita;
- mandarti un estratto delle tue posizioni almeno una volta ogni tre mesi.

In Italia il periodo di passaggio per i vecchi operatori iscritti all'OAM è finito il 30 dicembre 2025. Chi aveva chiesto l'autorizzazione entro quella data ha potuto continuare al massimo fino al 30 giugno 2026. Oggi, quindi, offre servizi in Italia solo chi ha l'autorizzazione MiCA, rilasciata in Italia o in un altro Paese dell'Unione. Lo verifichi nel registro dell'[ESMA](/glossario/esma/), come raccomandano le autorità europee, e sul sito della [Consob](/glossario/consob/).

Attenzione però a cosa MiCA non fa: **non ti protegge dal calo dei prezzi**. E le cripto non sono depositi bancari, quindi il [Fondo di garanzia dei depositi](/guide/fondo-garanzia-depositi-100000-euro/) non le copre.

## Spostare le cripto verso il tuo wallet

Quando trasferisci cripto da una piattaforma a un wallet personale, entrano in gioco le regole europee sui trasferimenti (Regolamento UE 2023/1113). Se l'importo supera i **1.000 euro**, la piattaforma deve prendere misure adeguate per valutare se quell'indirizzo è davvero tuo o controllato da te. Lo stesso vale nel verso opposto. Non stupirti quindi se ti chiede una prova: è un controllo antiriciclaggio, non un sospetto su di te.

Prima di un trasferimento importante, molti fanno una prova con una cifra piccola. Un indirizzo sbagliato, o una rete diversa da quella giusta, può far sparire i fondi per sempre.

## I rischi, in breve

- **Perdita delle chiavi**: con un wallet personale, niente frase di recupero vuol dire niente soldi.
- **[Phishing](/glossario/phishing/)**: email, SMS o siti falsi che imitano piattaforme e wallet per rubarti accessi o frase di recupero. Proteggi gli account custodial con l'[autenticazione a due fattori](/glossario/autenticazione-a-due-fattori/).
- **Piattaforme non autorizzate**: le autorità europee avvertono che con operatori fuori dalle regole potresti subire perdite con poche o nessuna possibilità di recupero.
- **Errori irreversibili**: una transazione sulla blockchain non si annulla, né c'è una banca a cui chiedere lo storno.
- **Il prezzo**: il wallet più sicuro del mondo non impedisce a una criptovaluta di perdere gran parte del suo valore.

**Cosa significa per te:** prima di scegliere dove tenere le cripto, chiediti chi tiene le chiavi e chi risponde se qualcosa va storto. Se le lasci su una piattaforma, controlla che sia autorizzata MiCA. Se le tieni tu, la frase di recupero vale quanto tutto il contenuto del wallet.

## Domande frequenti

**Il wallet va dichiarato nella dichiarazione dei redditi?**
Vanno dichiarate le cripto, ovunque siano: su un exchange, su un'app o su un wallet personale. Si indicano ogni anno nel quadro RW e si paga un'imposta sul valore. Trovi tutto nella guida su [come si dichiarano le criptovalute](/guide/come-dichiarare-criptovalute/).

**Cosa succede alle mie cripto se la piattaforma fallisce?**
Con MiCA, le cripto dei clienti devono essere separate per legge da quelle della piattaforma e i suoi creditori non possono toccarle. Restano però tempi e procedure da affrontare, e la tutela vale solo con un operatore autorizzato.

**Esiste un modo per comprare Bitcoin senza wallet?**
Sì: gli ETP quotati in Borsa seguono il prezzo di Bitcoin e si comprano con un normale conto titoli, senza chiavi da custodire. Hanno però costi e rischi propri, spiegati nella guida sugli [ETF su Bitcoin ed ETP](/guide/etf-bitcoin-etp-come-funzionano/).

Vuoi ripartire dalle basi? Leggi [Bitcoin spiegato semplice](/guide/bitcoin-spiegato-semplice/), e per le notizie di oggi sui mercati c'è il nostro [caffè del mattino](/articoli/).
