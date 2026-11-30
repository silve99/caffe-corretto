// Immagine di copertina propria per ogni notizia e guida (1200×675, formato 16:9).
// Viene creata da sola quando si costruisce il sito: nessun servizio esterno, nessun costo.
// Serve a Google Discover e alle anteprime dei link (Telegram, WhatsApp, Facebook...),
// che premiano un'immagine grande e diversa per ogni articolo.
import satori from 'satori';
import { Resvg } from '@resvg/resvg-js';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { join } from 'node:path';

const require = createRequire(join(process.cwd(), 'package.json'));
const font = (pacchetto: string) => readFileSync(require.resolve(pacchetto));

const FONT = [
  { name: 'Lora', data: font('@fontsource/lora/files/lora-latin-700-normal.woff'), weight: 700 as const, style: 'normal' as const },
  { name: 'Inter', data: font('@fontsource/inter/files/inter-latin-400-normal.woff'), weight: 400 as const, style: 'normal' as const },
  { name: 'Inter', data: font('@fontsource/inter/files/inter-latin-600-normal.woff'), weight: 600 as const, style: 'normal' as const },
];
const LOGO = `data:image/png;base64,${readFileSync(join(process.cwd(), 'public/immagini/logo.png')).toString('base64')}`;

export const LARGHEZZA = 1200;
export const ALTEZZA = 675;

// Un colore per tema, così le copertine si distinguono a colpo d'occhio.
const COLORI: Record<string, string> = {
  azioni: '#3fae7a',
  cripto: '#f0a23b',
  macro: '#e0a274',
  valute: '#6aa9e9',
  'materie-prime': '#d9b44a',
  obbligazioni: '#6aa9e9',
  risparmio: '#3fae7a',
  'etf-fondi': '#3fae7a',
  tasse: '#d98a8a',
  basi: '#e0a274',
};

interface Copertina {
  titolo: string;
  etichetta: string; // es. "Il caffè delle 06:30 · Azioni"
  data: string; // già scritta in italiano
  tema?: string;
}

type Nodo = { type: string; props: Record<string, unknown> };
const h = (type: string, style: Record<string, unknown>, ...children: unknown[]): Nodo => ({
  type,
  props: { style: { display: 'flex', ...style }, children: children.length === 1 ? children[0] : children },
});

export async function creaCopertina({ titolo, etichetta, data, tema }: Copertina): Promise<Buffer> {
  const accento = COLORI[tema ?? ''] ?? '#e0a274';
  // Titoli lunghi → carattere più piccolo, così stanno sempre in 3-4 righe.
  const n = titolo.length;
  const corpo = n <= 45 ? 76 : n <= 70 ? 64 : n <= 95 ? 54 : 46;
  const albero = h(
    'div',
    { width: LARGHEZZA, height: ALTEZZA, flexDirection: 'column', background: '#2b211b', color: '#faf6f1', fontFamily: 'Inter' },
    h('div', { width: '100%', height: 14, background: accento }),
    h(
      'div',
      { flex: 1, flexDirection: 'column', justifyContent: 'space-between', padding: '48px 72px 52px' },
      h(
        'div',
        { alignItems: 'center', gap: 20 },
        { type: 'img', props: { src: LOGO, width: 64, height: 64, style: { borderRadius: 14 } } },
        h('div', { fontSize: 30, fontWeight: 600 }, 'Caffè Corretto'),
        h('div', { marginLeft: 'auto', fontSize: 24, fontWeight: 600, color: '#2b211b', background: accento, padding: '8px 20px', borderRadius: 999 }, etichetta),
      ),
      h('div', { fontFamily: 'Lora', fontWeight: 700, fontSize: corpo, lineHeight: 1.18, letterSpacing: -0.5 }, titolo),
      h(
        'div',
        { justifyContent: 'space-between', fontSize: 26, color: '#c9b9ac' },
        h('div', {}, data),
        h('div', { color: accento, fontWeight: 600 }, 'caffecorrettofinanza.com'),
      ),
    ),
  );
  const svg = await satori(albero as never, { width: LARGHEZZA, height: ALTEZZA, fonts: FONT });
  return new Resvg(svg, { fitTo: { mode: 'width', value: LARGHEZZA } }).render().asPng();
}
