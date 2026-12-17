import type { APIContext } from 'astro';
import { articoliPubblicati } from '../lib/articoli';
import { SITO } from '../config';

// Mappa del sito per Google News: solo le notizie degli ultimi 2 giorni, come chiede Google.
// Il sito si ricostruisce a ogni pubblicazione (caffè delle 06:30, approfondimenti), quindi resta aggiornata.
// Indicata in robots.txt e da inviare anche in Search Console > Sitemap.
const DUE_GIORNI = 2 * 24 * 60 * 60 * 1000;
const xml = (t: string) =>
  t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&apos;');

export async function GET(context: APIContext) {
  const adesso = Date.now();
  const recenti = (await articoliPubblicati()).filter((a) => adesso - a.data.data.getTime() <= DUE_GIORNI);
  const voci = recenti
    .map((a) => {
      const url = new URL(`/articoli/${a.id}/`, context.site).toString();
      return `  <url>
    <loc>${xml(url)}</loc>
    <news:news>
      <news:publication>
        <news:name>${xml(SITO.nome)}</news:name>
        <news:language>it</news:language>
      </news:publication>
      <news:publication_date>${a.data.data.toISOString()}</news:publication_date>
      <news:title>${xml(a.data.titolo)}</news:title>
    </news:news>
    <image:image><image:loc>${xml(new URL(`/immagini/articoli/${a.id}.png`, context.site).toString())}</image:loc></image:image>
  </url>`;
    })
    .join('\n');
  const corpo = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">
${voci}
</urlset>
`;
  return new Response(corpo, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
}
