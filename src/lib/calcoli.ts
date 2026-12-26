// Conti dei calcolatori (/calcolatori/). Funzioni pure, usate dal codice che gira nel browser.
// Le regole fiscali stanno tutte qui, in un posto solo: se cambiano, si aggiorna questo file
// (e la data in REGOLE.aggiornate, che compare sotto ogni calcolatore).

export const REGOLE = {
  aggiornate: 'dicembre 2026',
  tasseTitoliStato: 0.125, // interessi di buoni postali e titoli di Stato
  tasseDepositi: 0.26, // interessi di libretti, conti correnti e conti deposito
  bolloProporzionale: 0.002, // 0,2% l'anno su buoni, conti deposito, titoli
  bolloFisso: 34.2, // euro l'anno per conto corrente o libretto (persone fisiche)
  sogliaEsenzione: 5000, // sotto questa cifra niente bollo (buoni: valore di rimborso al netto delle tasse; conti e libretti: giacenza media)
};

/** Legge un numero scritto all'italiana: "10.000", "10000", "2,5", "1.250,50", "3.5". */
export function leggiNumero(testo: string): number {
  let s = String(testo ?? '').trim().replace(/[\s€%]/g, '');
  if (!s) return NaN;
  if (s.includes(',')) s = s.replace(/\./g, '').replace(',', '.');
  else if (/^\d{1,3}(\.\d{3})+$/.test(s)) s = s.replace(/\./g, '');
  const n = Number(s);
  return Number.isFinite(n) ? n : NaN;
}

/** Numero all'italiana con il punto anche per le migliaia a 4 cifre (Intl in italiano scrive "3329,46"). */
export function numero(n: number, cifre = 2): string {
  const [intera, decimali] = Math.abs(n).toFixed(cifre).split('.');
  const conPunti = intera.replace(/\B(?=(\d{3})+(?!\d))/g, '.');
  const segno = n < 0 && Number(Math.abs(n).toFixed(cifre)) !== 0 ? '−' : '';
  return segno + conPunti + (decimali ? ',' + decimali : '');
}
export const euro = (n: number) => numero(n) + ' €';
export const percento = (n: number, cifre = 2) => numero(n * 100, cifre) + '%';

// ---------- Buoni fruttiferi postali ----------

export interface AnnoBuono { anno: number; valore: number; bollo: number }
export interface RisultatoBuono {
  valoreLordo: number;
  interessiLordi: number;
  tasse: number;
  bollo: number;
  netto: number;
  guadagnoNetto: number;
  rendimentoNettoAnnuo: number;
  anni: AnnoBuono[];
}

/**
 * Stima quanto rende un buono tenuto `anni` anni a un rendimento lordo annuo composto `tasso` (0,03 = 3%).
 * Il bollo (0,2%) si calcola ogni 31 dicembre sul valore nominale (quanto versato), solo se il valore di
 * rimborso al netto delle tasse, sommato agli altri buoni della stessa persona, supera 5.000 euro; Poste lo
 * trattiene al rimborso. Fonte: FAQ Imposta di bollo di Cassa Depositi e Prestiti.
 * Semplificazione: un 31 dicembre per ogni anno di possesso, valore a fine anno.
 */
export function simulaBuono(importo: number, tasso: number, anni: number, altriBuoni = 0): RisultatoBuono {
  const righe: AnnoBuono[] = [];
  let bollo = 0;
  for (let k = 1; k <= anni; k++) {
    const valore = importo * Math.pow(1 + tasso, k);
    const valoreNetto = valore - Math.max(0, valore - importo) * REGOLE.tasseTitoliStato;
    const b = bolloBuoni(importo, valoreNetto + altriBuoni);
    bollo += b;
    righe.push({ anno: k, valore, bollo: b });
  }
  const valoreLordo = importo * Math.pow(1 + tasso, anni);
  const interessiLordi = valoreLordo - importo;
  const tasse = Math.max(0, interessiLordi) * REGOLE.tasseTitoliStato;
  const netto = valoreLordo - tasse - bollo;
  return {
    valoreLordo,
    interessiLordi,
    tasse,
    bollo,
    netto,
    guadagnoNetto: netto - importo,
    rendimentoNettoAnnuo: anni > 0 && importo > 0 && netto > 0 ? Math.pow(netto / importo, 1 / anni) - 1 : 0,
    anni: righe,
  };
}

// ---------- Interesse composto ----------

export interface AnnoComposto { anno: number; versato: number; valore: number }
export interface RisultatoComposto {
  finale: number;
  versato: number;
  interessi: number;
  interessiSuInteressi: number;
  tasse: number;
  netto: number;
  anni: AnnoComposto[];
}

/**
 * Capitale iniziale più un versamento alla fine di ogni mese, a un rendimento annuo effettivo `tasso` (0,05 = 5%)
 * da cui si toglie il costo annuo `costi`, come negli esempi delle guide. Tasso mensile equivalente: (1 + annuo)^(1/12) − 1.
 * `interessiSuInteressi`: la parte in più rispetto all'interesse semplice sugli stessi versamenti.
 * Tasse: 26% sul guadagno, pagate tutte alla fine.
 */
export function simulaComposto(iniziale: number, mensile: number, tasso: number, anni: number, costi = 0): RisultatoComposto {
  const annuo = tasso - costi;
  const mese = Math.pow(1 + annuo, 1 / 12) - 1;
  const righe: AnnoComposto[] = [];
  let valore = iniziale;
  let versato = iniziale;
  let semplice = 0;
  for (let m = 1; m <= anni * 12; m++) {
    semplice += (versato * annuo) / 12;
    valore = valore * (1 + mese) + mensile;
    versato += mensile;
    if (m % 12 === 0) righe.push({ anno: m / 12, versato, valore });
  }
  const interessi = valore - versato;
  const tasse = Math.max(0, interessi) * REGOLE.tasseDepositi;
  return { finale: valore, versato, interessi, interessiSuInteressi: Math.max(0, interessi - semplice), tasse, netto: valore - tasse, anni: righe };
}

// ---------- Interessi del libretto postale ----------

export interface RisultatoLibretto {
  interessiLordi: number;
  tasse: number;
  bollo: number;
  saldoFinale: number;
  guadagnoNetto: number;
}

/**
 * Interessi di un libretto con `saldo` fermo per `giorni` giorni al tasso lordo `tasso` (0,01 = 1%).
 * Interessi giorno per giorno (saldo × tasso × giorni / 365), sommati al libretto ogni 31 dicembre
 * già al netto del 26%. Bollo 34,20 € l'anno (in proporzione ai giorni) se la giacenza media di
 * tutti i libretti della persona supera 5.000 €; con più libretti si paga su ciascuno.
 * Semplificazione: si parte il 1° gennaio, il saldo non cambia, tasso costante.
 */
export function simulaLibretto(saldo: number, tasso: number, giorni: number, altriLibretti = 0): RisultatoLibretto {
  let corrente = saldo;
  let interessiLordi = 0;
  let tasse = 0;
  let bollo = 0;
  let restanti = giorni;
  while (restanti > 0) {
    const g = Math.min(365, restanti);
    const lordi = (corrente * tasso * g) / 365;
    const t = lordi * REGOLE.tasseDepositi;
    const b = corrente + altriLibretti > REGOLE.sogliaEsenzione ? (REGOLE.bolloFisso * g) / 365 : 0;
    interessiLordi += lordi;
    tasse += t;
    bollo += b;
    corrente += lordi - t - b;
    restanti -= g;
  }
  return { interessiLordi, tasse, bollo, saldoFinale: corrente, guadagnoNetto: corrente - saldo };
}

/**
 * Somme accantonate in un Deposito Supersmart (offerta vincolata del Libretto Smart): interessi semplici
 * pagati alla scadenza, 26% di tasse, bollo proporzionale 0,2% l'anno (minimo 1 euro) al posto dei 34,20 €.
 */
export function simulaSupersmart(somma: number, tasso: number, giorni: number): RisultatoLibretto {
  const interessiLordi = (somma * tasso * giorni) / 365;
  const tasse = interessiLordi * REGOLE.tasseDepositi;
  const bollo = somma > 0 ? Math.max(1, bolloProporzionale(somma, giorni)) : 0;
  const saldoFinale = somma + interessiLordi - tasse - bollo;
  return { interessiLordi, tasse, bollo, saldoFinale, guadagnoNetto: saldoFinale - somma };
}

// ---------- Imposta di bollo ----------

/**
 * Buoni postali (digitali, o di carta dal 2009): 0,2% del valore nominale, cioè di quanto versato, solo se il
 * valore di rimborso di tutti i buoni al 31/12, al netto delle tasse, supera 5.000 €.
 */
export function bolloBuoni(versato: number, valoreRimborso = versato): number {
  return valoreRimborso > REGOLE.sogliaEsenzione ? versato * REGOLE.bolloProporzionale : 0;
}

/** Conti correnti e libretti (persone fisiche): 34,20 € l'anno ciascuno se la giacenza media complessiva supera 5.000 €. */
export function bolloFisso(giacenzaMedia: number, quanti = 1, giorni = 365): number {
  return giacenzaMedia > REGOLE.sogliaEsenzione ? (REGOLE.bolloFisso * quanti * giorni) / 365 : 0;
}

/** Conti deposito e investimenti: 0,2% l'anno del valore, nessuna soglia, in proporzione ai giorni. */
export function bolloProporzionale(valore: number, giorni = 365): number {
  return (valore * REGOLE.bolloProporzionale * giorni) / 365;
}
