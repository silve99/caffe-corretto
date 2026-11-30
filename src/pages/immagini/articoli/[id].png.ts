import type { APIRoute } from 'astro';
import { articoliPubblicati, formatoData, etichettaTipo, type Articolo } from '../../../lib/articoli';
import { creaCopertina } from '../../../lib/immagine';

// /immagini/articoli/<id>.png: la copertina di ogni notizia, creata durante la build.
export async function getStaticPaths() {
  const tutti = await articoliPubblicati();
  return tutti.map((articolo) => ({ params: { id: articolo.id }, props: { articolo } }));
}

const NOMI: Record<string, string> = {
  azioni: 'Azioni', cripto: 'Cripto', macro: 'Economia', valute: 'Valute', 'materie-prime': 'Materie prime',
};

export const GET: APIRoute = async ({ props }) => {
  const { titolo, data, tipo, categorie } = (props.articolo as Articolo).data;
  const tema = categorie[0];
  const etichetta = tipo === 'breve' && tema ? NOMI[tema] ?? 'In breve' : etichettaTipo[tipo] ?? 'Notizie';
  const png = await creaCopertina({ titolo, etichetta, data: formatoData(data), tema });
  return new Response(png, { headers: { 'Content-Type': 'image/png' } });
};
