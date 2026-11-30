// Chi apre il vecchio indirizzo caffe-corretto.pages.dev viene mandato al dominio nuovo,
// alla stessa pagina (redirect permanente 301). Così Google vede un solo sito e non una copia.
// Le anteprime delle modifiche (<codice>.caffe-corretto.pages.dev) restano visibili com'erano.
const VECCHIO = 'caffe-corretto.pages.dev';
const NUOVO = 'https://caffecorrettofinanza.com';

export async function onRequest({ request, next }) {
  const url = new URL(request.url);
  // Il file di verifica di Search Console resta raggiungibile anche sul vecchio indirizzo.
  if (url.hostname === VECCHIO && !url.pathname.startsWith('/google')) {
    return Response.redirect(NUOVO + url.pathname + url.search, 301);
  }
  return next();
}
