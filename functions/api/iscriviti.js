// Iscrizione alla newsletter email del caffè (Kit, piano gratuito).
// Il modulo del sito manda qui l'indirizzo; questa funzione (Cloudflare Pages Functions) lo passa a Kit
// con la chiave segreta, che così non finisce mai nel browser. Kit manda poi un'email di conferma
// (doppio consenso): finché il lettore non clicca, non riceve nulla.
//
// Configurazione in Cloudflare → Workers & Pages → caffe-corretto → Settings → Variables and Secrets:
//   KIT_API_KEY  (Secret)  la chiave API v4 di Kit (Settings → Developer → API keys)
//   KIT_FORM_ID  (facoltativa) il numero del modulo Kit; se manca si usa il primo modulo dell'account.
const KIT = 'https://api.kit.com/v4';
const EMAIL = /^[^\s@<>"',;]{1,64}@[^\s@<>"',;]{1,190}\.[a-z]{2,24}$/i;

function risposta(request, esito, messaggio, stato = 200) {
  const vuoleJson = (request.headers.get('accept') || '').includes('application/json');
  if (vuoleJson) {
    return new Response(JSON.stringify({ esito, messaggio }), {
      status: stato,
      headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
    });
  }
  // Senza JavaScript: torna alla pagina della newsletter, che mostra il risultato.
  const url = new URL('/newsletter/', request.url);
  url.searchParams.set('esito', esito);
  return Response.redirect(url.toString(), 303);
}

async function kit(env, percorso, opzioni = {}) {
  const r = await fetch(KIT + percorso, {
    ...opzioni,
    headers: {
      'X-Kit-Api-Key': env.KIT_API_KEY,
      'content-type': 'application/json',
      accept: 'application/json',
    },
  });
  const corpo = await r.json().catch(() => ({}));
  return { stato: r.status, corpo };
}

async function idModulo(env) {
  if (env.KIT_FORM_ID) return String(env.KIT_FORM_ID).trim();
  const { stato, corpo } = await kit(env, '/forms?status=active');
  if (stato !== 200 || !corpo.forms?.length) return '';
  return String(corpo.forms[0].id);
}

export async function onRequestPost({ request, env }) {
  let dati;
  try {
    dati = await request.formData();
  } catch {
    return risposta(request, 'errore', 'Richiesta non valida.', 400);
  }
  // Campo trappola: le persone non lo vedono, i programmi automatici lo riempiono.
  if (String(dati.get('sito_web') || '').trim()) {
    return risposta(request, 'ok', 'Fatto! Controlla la posta.');
  }
  const email = String(dati.get('email') || '').trim().toLowerCase();
  if (!EMAIL.test(email)) {
    return risposta(request, 'email', "L'indirizzo email non sembra giusto: controllalo e riprova.", 422);
  }
  if (!env.KIT_API_KEY) {
    return risposta(request, 'errore', 'Le iscrizioni non sono ancora aperte: riprova tra qualche giorno.', 503);
  }
  try {
    const modulo = await idModulo(env);
    if (!modulo) throw new Error('nessun modulo Kit');
    // 1) crea l'iscritto "in attesa di conferma" (se esiste già, Kit lo lascia com'è)
    const nuovo = await kit(env, '/subscribers', {
      method: 'POST',
      body: JSON.stringify({ email_address: email, state: 'inactive' }),
    });
    if (![200, 201, 202].includes(nuovo.stato)) throw new Error(`subscribers ${nuovo.stato}`);
    // 2) lo aggiunge al modulo: Kit manda l'email di conferma
    const percorso = String(dati.get('pagina') || '').slice(0, 300);
    const pagina = percorso.startsWith('/') ? new URL(percorso, request.url).toString() : '';
    const aggiunto = await kit(env, `/forms/${encodeURIComponent(modulo)}/subscribers`, {
      method: 'POST',
      body: JSON.stringify({ email_address: email, referrer: pagina || null }),
    });
    if (![200, 201].includes(aggiunto.stato)) throw new Error(`forms ${aggiunto.stato}`);
  } catch (e) {
    console.log('Iscrizione non riuscita:', e.message);
    return risposta(request, 'errore', 'Qualcosa non ha funzionato. Riprova tra poco o scrivici.', 502);
  }
  return risposta(request, 'ok', 'Ci siamo quasi! Ti abbiamo mandato una email: apri il link per confermare.');
}

export function onRequestGet({ request }) {
  return Response.redirect(new URL('/newsletter/', request.url).toString(), 302);
}
