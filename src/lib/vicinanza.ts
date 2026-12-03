// Collegamenti interni automatici tra notizie e guide, scelti per argomento e non solo per data:
// così anche le guide più vecchie continuano a ricevere link (aiuta Google a trovarle e a capirle).
// Ogni guida ha nel frontmatter `argomenti`: le parole che, se compaiono in una notizia, la collegano.

/** Testo in minuscolo, senza accenti e senza gli indirizzi dei link Markdown. */
export const testoPiano = (t = '') =>
  t.replace(/\]\([^)]*\)/g, ']').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');

const escape = (s: string) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const cache = new Map<string, RegExp>();
/** L'argomento compare nel testo? Da 6 lettere in su vale anche come inizio di parola ("obbligazion"). */
export function contiene(testo: string, argomento: string): boolean {
  let re = cache.get(argomento);
  if (!re) {
    const a = escape(testoPiano(argomento));
    re = new RegExp(`(^|[^a-z0-9])${a}${argomento.length >= 6 ? '' : '(?![a-z0-9])'}`);
    cache.set(argomento, re);
  }
  return re.test(testo);
}

type ConArgomenti = { data: { argomenti?: string[] } };
/**
 * Punteggio "quanto questa guida spiega la notizia": ogni argomento della guida trovato nel titolo
 * o nella descrizione vale 3, trovato solo nel testo vale 1. Un argomento che hanno tante guide
 * (es. "cripto") vale meno di uno che ha una sola guida (es. "ethereum").
 */
export function punteggioArgomenti(guide: ConArgomenti[]) {
  const quante = new Map<string, number>();
  for (const g of guide) for (const a of g.data.argomenti ?? []) quante.set(a, (quante.get(a) ?? 0) + 1);
  return (g: ConArgomenti, testa: string, corpo = '') =>
    (g.data.argomenti ?? []).reduce((s, a) => {
      const base = contiene(testa, a) ? 3 : corpo && contiene(corpo, a) ? 1 : 0;
      return s + base / Math.sqrt(quante.get(a) ?? 1);
    }, 0);
}
