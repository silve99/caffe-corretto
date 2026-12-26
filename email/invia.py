#!/usr/bin/env python3
"""Newsletter email di Caffè Corretto, con Kit (piano gratuito, fino a 10.000 iscritti).

Gira con GitHub Actions (.github/workflows/email.yml). Quando il caffè del mattino (tipo riepilogo,
lun-ven) o la settimana in un caffè (tipo settimanale, sabato) è uscito ed è online, crea su Kit una
"broadcast" e la fa partire subito verso tutti gli iscritti confermati. L'email è un assaggio:
attacco, "In 30 secondi", tabella dei mercati, gli argomenti del giorno, le notizie brevi e le guide
uscite dall'ultimo caffè, con i bottoni per leggere tutto sul sito.

Non invia mai due volte lo stesso caffè: lo ricorda in `email/inviati.json` sul branch `dati` e,
per sicurezza, controlla anche l'elenco delle broadcast già create su Kit.
Usa solo la libreria standard di Python e riusa la lettura dei contenuti di telegram/invia.py.

Uso:
  python email/invia.py --stato ../dati/email/inviati.json                 # invia davvero
  python email/invia.py --stato /tmp/x.json --prova --html /tmp/caffe.html  # solo anteprima, non tocca Kit
  python email/invia.py --stato /tmp/x.json --bozza                         # crea su Kit una bozza, senza inviare
Variabile d'ambiente: KIT_API_KEY (chiave API v4 di Kit). Senza, non invia e non dà errore.
"""
from __future__ import annotations

import argparse
import html
import importlib.util
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("telegram_invia", RADICE / "telegram" / "invia.py")
tg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tg)

KIT = "https://api.kit.com/v4"
ROMA = tg.ROMA
# Un caffè uscito da più di così non si manda più per email (meglio saltare che arrivare il pomeriggio).
FINESTRA = timedelta(hours=8)
ATTESA_MASSIMA = timedelta(minutes=90)

# Colori del sito (src/styles/global.css), scritti nei tag perché molti programmi di posta ignorano i CSS.
TESTO, TENUE, ACCENTO, ACCENTO_TENUE, BORDO, SU, GIU = "#2b211b", "#6f6158", "#8a4b22", "#f1e4d8", "#e6dbd0", "#1f7a4d", "#b3261e"
SERIF = "Georgia, 'Times New Roman', serif"


# ---------- dal Markdown all'HTML dell'email ----------

def in_linea(testo: str, sito: str) -> str:
    """Una riga di Markdown → HTML per email: grassetto, corsivo e link (i link del sito diventano assoluti)."""
    testo = re.sub(r"<span class=\"(su|giu)\">(.*?)</span>", r"\2", testo)
    testo = re.sub(r"<[^>]+>", "", testo)
    testo = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", testo)
    link = []

    def segna(m: re.Match) -> str:
        url = m.group(2)
        if url.startswith("/"):
            url = sito.rstrip("/") + url
        link.append((m.group(1), url))
        return f"\x00{len(link) - 1}\x00"

    testo = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", segna, testo)
    testo = html.escape(testo, quote=False)
    testo = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", testo)
    testo = re.sub(r"(?<![\w*])[*_](\S.*?\S|\S)[*_](?![\w*])", r"<em>\1</em>", testo)
    for i, (parola, url) in enumerate(link):
        a = f'<a href="{html.escape(url)}" style="color:{TESTO};text-decoration:underline">{html.escape(parola, quote=False)}</a>'
        testo = testo.replace(f"\x00{i}\x00", a)
    return testo.strip()


def attacco(corpo: str, sito: str) -> str:
    for blocco in re.split(r"\n\s*\n", corpo.strip()):
        b = blocco.strip()
        if b and not b.startswith((">", "#", "|", "-", "*", "<", "!")):
            return in_linea(" ".join(b.splitlines()), sito)
    return ""


def punti_30_secondi(corpo: str, sito: str) -> list[str]:
    m = re.search(r"^>\s*\*\*In 30 secondi\.?\*\*.*?\n((?:>.*\n?)+)", corpo, re.M)
    if not m:
        return []
    return [in_linea(r.group(1), sito) for riga in m.group(1).splitlines() if (r := re.match(r"^>\s*[-*]\s+(.*)$", riga))]


def tabella_mercati(corpo: str) -> list[list[str]]:
    """Le righe della prima tabella sotto "Mercati in numeri" (o "La settimana in numeri")."""
    m = re.search(r"^##[^\n]*in numeri[^\n]*\n+((?:\|.*\n?)+)", corpo, re.M | re.I)
    if not m:
        return []
    righe = []
    for riga in m.group(1).strip().splitlines():
        celle = [c.strip() for c in riga.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in celle):
            continue
        righe.append(celle)
    return righe


def titoletti(corpo: str) -> list[str]:
    salta = ("in numeri", "domande frequenti", "fonti", "agenda")
    return [t.strip() for t in re.findall(r"^##\s+(.+)$", corpo, re.M) if not any(s in t.lower() for s in salta)]


def cella(testo: str, numeri: bool) -> str:
    pulito = html.escape(re.sub(r"<[^>]+>", "", testo).replace("**", ""), quote=False)
    colore = TESTO
    if numeri and re.match(r"^[+−-]\s?\d", pulito.replace("&minus;", "−")):
        colore = SU if pulito.startswith("+") else GIU
    return f'<td style="padding:6px 8px;border-bottom:1px solid {BORDO};color:{colore};{"text-align:right;white-space:nowrap;" if numeri else ""}">{pulito}</td>'


def bottone(testo: str, url: str) -> str:
    return (f'<p style="margin:24px 0;text-align:center"><a href="{html.escape(url)}" '
            f'style="display:inline-block;background:{ACCENTO};color:#ffffff;text-decoration:none;font-weight:bold;'
            f'padding:12px 26px;border-radius:999px;font-family:Arial,sans-serif">{html.escape(testo)}</a></p>')


def titolo_sezione(testo: str) -> str:
    return f'<h2 style="font-family:{SERIF};font-size:19px;color:{TESTO};margin:28px 0 10px">{testo}</h2>'


def corpo_email(sito: str, caffe: dict, brevi: list[dict], guide: list[dict], nome_guide: str) -> str:
    settimanale = caffe["tipo"] == "settimanale"
    url = tg.link(sito, caffe)
    testa = "📅 La settimana in un caffè" if settimanale else "☕ Il caffè delle 06:30"
    parti = [
        f'<p style="margin:0 0 6px;color:{TENUE};font-size:14px">{testa} · {html.escape(tg.giorno_esteso(caffe["data"]))}</p>',
        f'<h1 style="font-family:{SERIF};font-size:26px;line-height:1.25;margin:0 0 16px;color:{TESTO}">'
        f'<a href="{html.escape(url)}" style="color:{TESTO};text-decoration:none">{html.escape(caffe["titolo"], quote=False)}</a></h1>',
    ]
    apertura = attacco(caffe["corpo"], sito)
    if apertura:
        parti.append(f'<p style="font-size:17px;line-height:1.55;margin:0 0 16px">{apertura}</p>')
    punti = punti_30_secondi(caffe["corpo"], sito)
    if punti:
        voci = "".join(f'<li style="margin:0 0 8px">{p}</li>' for p in punti)
        parti.append(
            f'<div style="background:{ACCENTO_TENUE};border-left:4px solid {ACCENTO};border-radius:8px;padding:14px 18px;margin:0 0 8px">'
            f'<p style="margin:0 0 8px;font-weight:bold">⏱ In 30 secondi</p>'
            f'<ul style="margin:0;padding-left:20px;line-height:1.5">{voci}</ul></div>')
    righe = tabella_mercati(caffe["corpo"])
    if len(righe) > 1:
        intestazione = "".join(
            f'<th style="text-align:{"left" if i == 0 else "right"};padding:6px 8px;border-bottom:2px solid {ACCENTO};font-size:13px;color:{TENUE}">'
            f'{html.escape(c, quote=False)}</th>' for i, c in enumerate(righe[0]))
        corpo_tab = "".join("<tr>" + "".join(cella(c, i > 0) for i, c in enumerate(r)) + "</tr>" for r in righe[1:13])
        parti.append(titolo_sezione("📊 Mercati in numeri"))
        parti.append(f'<table role="presentation" width="100%" cellspacing="0" cellpadding="0" style="border-collapse:collapse;font-size:15px">'
                     f'<tr>{intestazione}</tr>{corpo_tab}</table>')
    temi = titoletti(caffe["corpo"])
    if temi:
        parti.append(titolo_sezione("Nel caffè di oggi" if not settimanale else "Nella settimana"))
        parti.append('<ul style="margin:0;padding-left:20px;line-height:1.6">'
                     + "".join(f"<li>{html.escape(t, quote=False)}</li>" for t in temi[:6]) + "</ul>")
    parti.append(bottone("📅 Leggi la settimana completa" if settimanale else "☕ Leggi il caffè completo", url))
    if brevi:
        parti.append(titolo_sezione("📌 Anche oggi"))
        parti.append('<ul style="margin:0;padding-left:20px;line-height:1.6">' + "".join(
            f'<li><a href="{html.escape(tg.link(sito, b))}" style="color:{TESTO}">{html.escape(b["titolo"], quote=False)}</a></li>'
            for b in brevi[:6]) + "</ul>")
    if guide:
        parti.append(titolo_sezione(f"📘 Da leggere con calma · {html.escape(nome_guide)}"))
        parti.append('<ul style="margin:0;padding-left:20px;line-height:1.6">' + "".join(
            f'<li><a href="{html.escape(tg.link(sito, g))}" style="color:{TESTO}">{html.escape(g["titolo"], quote=False)}</a></li>'
            for g in guide[:4]) + "</ul>")
    parti.append(f'<p style="margin:28px 0 0;font-size:13px;color:{TENUE}">Caffè Corretto fa informazione, non consulenza finanziaria: '
                 f'niente di quello che leggi è un invito a comprare o vendere. Ti è stata inoltrata? '
                 f'<a href="{html.escape(sito.rstrip("/") + "/newsletter/")}" style="color:{TENUE}">Iscriviti gratis qui</a>.</p>')
    canale = str((json.loads((RADICE / "src/data/sito.json").read_text(encoding="utf-8")).get("social") or {}).get("telegram") or "")
    seguici = f' Ci trovi anche <a href="{html.escape(canale)}" style="color:{TENUE}">su Telegram</a>.' if canale else ""
    parti.append(f'<p style="margin:12px 0 0;font-size:13px;color:{TENUE}">☕ Ti è utile? Inoltra questa email a un amico.{seguici}</p>')
    return (f'<div style="font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.5;color:{TESTO};max-width:600px">'
            + "\n".join(parti) + "</div>")


# ---------- Kit ----------

def kit(chiave: str, metodo: str, percorso: str, corpo: dict | None = None) -> tuple[int, dict]:
    richiesta = urllib.request.Request(
        KIT + percorso, method=metodo,
        data=json.dumps(corpo).encode() if corpo is not None else None,
        headers={"X-Kit-Api-Key": chiave, "Content-Type": "application/json", "Accept": "application/json",
                 "User-Agent": "caffe-corretto-email/1.0"},
    )
    try:
        with urllib.request.urlopen(richiesta, timeout=30) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read() or b"{}")
        except json.JSONDecodeError:
            return e.code, {}


def gia_su_kit(chiave: str, descrizione: str) -> bool:
    stato, dati = kit(chiave, "GET", "/broadcasts?per_page=50")
    if stato != 200:
        print(f"::warning::Non riesco a leggere le broadcast di Kit ({stato}): {dati}")
        return False
    return any((b.get("description") or "") == descrizione for b in dati.get("broadcasts", []))


def modello(chiave: str) -> int | None:
    """Il modello email predefinito, se si può usare con l'API (i "Starting point" di solito no)."""
    stato, dati = kit(chiave, "GET", "/email_templates")
    if stato != 200:
        return None
    modelli = dati.get("email_templates", [])
    buoni = [m for m in modelli if (m.get("category") or "").lower() != "starting point"]
    predefinito = next((m for m in buoni if m.get("is_default")), None) or (buoni[0] if buoni else None)
    return predefinito.get("id") if predefinito else None


def controllo(chiave: str) -> int:
    """Verifica che iscrizione e invii funzionino, senza scrivere indirizzi né numeri (i log sono pubblici)."""
    problemi = 0

    def riga(ok: bool, testo: str) -> None:
        nonlocal problemi
        problemi += not ok
        print(("OK  " if ok else "NO  ") + testo)

    stato, dati = kit(chiave, "GET", "/forms?status=active")
    moduli = dati.get("forms", [])
    riga(stato == 200 and bool(moduli), f"modulo di iscrizione attivo su Kit (risposta {stato})")
    if moduli:
        stato, dati = kit(chiave, "GET", f"/forms/{moduli[0]['id']}/subscribers?status=active&per_page=100")
        dal_sito = [s for s in dati.get("subscribers", []) if tg.SITO_PREDEFINITO.split("//")[1] in str(s.get("referrer") or "")]
        riga(bool(dati.get("subscribers")), f"almeno una persona iscritta dal modulo e confermata (risposta {stato})")
        riga(bool(dal_sito), "almeno una di queste arriva dal modulo sul sito")
    stato, dati = kit(chiave, "GET", "/broadcasts?per_page=10")
    inviate = [b for b in dati.get("broadcasts", []) if str(b.get("description") or "").startswith("articoli/") and b.get("send_at")]
    riga(bool(inviate), f"newsletter create su Kit (risposta {stato})")
    for b in inviate[:7]:
        stato, d = kit(chiave, "GET", f"/broadcasts/{b['id']}/stats")
        s = (d.get("broadcast") or {}).get("stats") or {}
        print(f"    {b['description']}: stato {s.get('status', '?')}, arrivata a qualcuno: {'sì' if s.get('recipients') else 'no'}"
              f", aperta: {'sì' if s.get('emails_opened') else 'no'} (risposta {stato})")
    return 1 if problemi else 0


def crea_broadcast(chiave: str, caffe: dict, contenuto: str, bozza: bool) -> dict:
    adesso = datetime.now(timezone.utc).replace(microsecond=0)
    oggetto = ("📅 " if caffe["tipo"] == "settimanale" else "☕ ") + caffe["titolo"]
    corpo = {
        "subject": oggetto[:150],
        "preview_text": tg.taglia(caffe["descrizione"], 140),
        "description": caffe["chiave"],
        "content": contenuto,
        "public": False,
        "published_at": adesso.isoformat(),
        "send_at": None if bozza else (adesso + timedelta(minutes=1)).isoformat(),
    }
    id_modello = modello(chiave)
    if id_modello:
        corpo["email_template_id"] = id_modello
    stato, dati = kit(chiave, "POST", "/broadcasts", corpo)
    if stato not in (200, 201):
        raise RuntimeError(f"Kit ha rifiutato la broadcast ({stato}): {dati}")
    return dati.get("broadcast", dati)


# ---------- programma ----------

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--stato", required=True, help="file JSON con i caffè già inviati")
    p.add_argument("--prova", action="store_true", help="anteprima senza toccare Kit")
    p.add_argument("--bozza", action="store_true", help="crea su Kit una bozza senza inviarla (e senza segnarla come inviata)")
    p.add_argument("--html", help="con --prova: scrive qui l'anteprima HTML")
    p.add_argument("--adesso", help="finge che sia quest'ora (ISO), per le prove")
    p.add_argument("--ultimo", action="store_true", help="con --prova o --bozza: usa l'ultimo caffè uscito, anche se vecchio")
    p.add_argument("--controllo", action="store_true", help="controlla modulo, iscritti e ultimi invii su Kit, senza inviare")
    a = p.parse_args()

    if a.ultimo and not (a.prova or a.bozza):
        p.error("--ultimo si usa solo con --prova o --bozza")
    dati_sito = json.loads((RADICE / "src/data/sito.json").read_text(encoding="utf-8"))
    nome_guide = (dati_sito.get("guide") or {}).get("nome", "Guide")
    sito = os.environ.get("SITE_URL") or tg.SITO_PREDEFINITO
    chiave = os.environ.get("KIT_API_KEY", "").strip()
    if not a.prova and not chiave:
        print("::notice::Newsletter email non ancora configurata: manca il secret KIT_API_KEY. Non invio nulla.")
        return 0

    if a.controllo:
        return controllo(chiave)

    file_stato = Path(a.stato)
    stato = json.loads(file_stato.read_text(encoding="utf-8")) if file_stato.exists() else {}
    inviati: dict = stato.get("inviati", {})
    adesso = tg.data_di(a.adesso) if a.adesso else datetime.now(timezone.utc)

    tutti = tg.contenuti()
    caffe_tutti = sorted((c for c in tutti if c["tipo"] in ("riepilogo", "settimanale")), key=lambda c: c["data"])
    if a.ultimo:
        usciti = [c for c in caffe_tutti if c["data"] <= adesso]
        da_fare = usciti[-1:]
    else:
        da_fare = [c for c in caffe_tutti if c["chiave"] not in inviati and timedelta(0) <= adesso - c["data"] <= FINESTRA
                   or c["chiave"] not in inviati and timedelta(0) < c["data"] - adesso <= ATTESA_MASSIMA]
    if not da_fare:
        print("Nessun caffè nuovo da inviare per email.")
        return 0

    errori = 0
    for caffe in da_fare:
        if caffe["data"] > adesso and not a.prova:
            attesa = (caffe["data"] - adesso).total_seconds() + 20
            print(f"Aspetto {round(attesa / 60)} minuti: il caffè esce alle {caffe['data'].astimezone(ROMA):%H:%M}.")
            time.sleep(attesa)
            adesso = datetime.now(timezone.utc)
        giorno = caffe["data"].astimezone(ROMA).date()
        brevi = [c for c in tutti if c["tipo"] == "breve" and c["data"].astimezone(ROMA).date() == giorno and c["data"] <= adesso]
        precedenti = [c for c in caffe_tutti if c["data"] < caffe["data"]]
        da_quando = precedenti[-1]["data"] if precedenti else caffe["data"] - timedelta(days=1)
        guide = sorted((c for c in tutti if c["tipo"] == "guida" and da_quando < c["data"] <= adesso), key=lambda c: c["data"])
        contenuto = corpo_email(sito, caffe, brevi, guide, nome_guide)

        if a.prova:
            print(f"----- {caffe['chiave']}: {caffe['titolo']} ({len(brevi)} brevi, {len(guide)} guide)")
            if a.html:
                Path(a.html).write_text(f"<!doctype html><meta charset='utf-8'><body style='background:#faf6f1;padding:20px'>{contenuto}</body>",
                                        encoding="utf-8")
                print(f"Anteprima scritta in {a.html}")
            continue
        if not tg.e_online(tg.link(sito, caffe)):
            print(f"::warning::{tg.link(sito, caffe)} non è ancora online: riprovo al prossimo giro.")
            continue
        try:
            if not a.bozza and gia_su_kit(chiave, caffe["chiave"]):
                print(f"Già creato su Kit: {caffe['chiave']} (lo segno come inviato).")
            else:
                b = crea_broadcast(chiave, caffe, contenuto, a.bozza)
                print(("Bozza creata su Kit" if a.bozza else "Email in partenza") + f": {caffe['titolo']} (broadcast {b.get('id')})")
        except Exception as e:  # noqa: BLE001
            print(f"::error::{e}")
            errori += 1
            continue
        if not a.bozza:
            inviati[caffe["chiave"]] = datetime.now(timezone.utc).isoformat(timespec="seconds")

    if not a.prova and not a.bozza:
        limite = (datetime.now(timezone.utc) - timedelta(days=60)).isoformat()
        stato["inviati"] = {k: v for k, v in sorted(inviati.items()) if v >= limite}
        file_stato.parent.mkdir(parents=True, exist_ok=True)
        file_stato.write_text(json.dumps(stato, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 1 if errori else 0


if __name__ == "__main__":
    sys.exit(main())
