// Glossario: dati, termini usati nei testi e regole delle pagine /glossario/<id>/.
// Le spiegazioni stanno in src/data/glossario.json (modificabile dal pannello).
import dati from '../data/glossario.json';

export interface Termine {
  id: string;
  termine: string;
  spiegazione: string; // 1-2 frasi: compare nel fumetto al passaggio del mouse
  approfondimento?: string; // qualche paragrafo in Markdown: compare solo nella pagina del termine
}

export const TERMINI: Termine[] = [...(dati.termini as Termine[])].sort((a, b) =>
  a.termine.localeCompare(b.termine, 'it'),
);
export const PER_ID = new Map(TERMINI.map((t) => [t.id, t]));

// Una pagina con solo la frase breve è "sottile": Google la considera di poco valore e può
// penalizzare il sito. Le pagine senza approfondimento esistono (i link non si rompono) ma
// non vengono indicizzate né messe nella mappa del sito finché la redazione non le arricchisce.
export const MIN_APPROFONDIMENTO = 400; // caratteri
export const indicizzabile = (t: Termine) => (t.approfondimento ?? '').trim().length >= MIN_APPROFONDIMENTO;

// Gli id dei termini usati in un testo Markdown, nell'ordine in cui compaiono (senza doppioni).
export function terminiUsati(testo = ''): string[] {
  const ids = [...testo.matchAll(/\]\(\/glossario\/([a-z0-9-]+)\/?\)/g)].map((m) => m[1]);
  return [...new Set(ids)].filter((id) => PER_ID.has(id));
}

// Lettera dell'indice alfabetico (senza accenti; numeri e simboli sotto "#").
export const lettera = (t: Termine) => {
  const c = t.termine.normalize('NFD').replace(/[̀-ͯ]/g, '').charAt(0).toUpperCase();
  return /[A-Z]/.test(c) ? c : '#';
};
