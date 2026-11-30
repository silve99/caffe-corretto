import type { APIRoute } from 'astro';
import { guidePubblicate, etichettaTema, SEZIONE_GUIDE, type Guida } from '../../../lib/guide';
import { creaCopertina } from '../../../lib/immagine';

// /immagini/guide/<id>.png: la copertina di ogni guida, creata durante la build.
export async function getStaticPaths() {
  const tutte = await guidePubblicate();
  return tutte.map((guida) => ({ params: { id: guida.id }, props: { guida } }));
}

export const GET: APIRoute = async ({ props }) => {
  const { titolo, tema } = (props.guida as Guida).data;
  const etichetta = `${SEZIONE_GUIDE.nome} · ${etichettaTema[tema] ?? 'Guida'}`;
  const png = await creaCopertina({ titolo, etichetta, data: 'Spiegato semplice, senza fretta', tema });
  return new Response(png, { headers: { 'Content-Type': 'image/png' } });
};
