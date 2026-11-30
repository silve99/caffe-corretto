#!/usr/bin/env python3
"""Testi pronti da incollare su Reddit e nei gruppi Facebook, per ogni nuova guida.

Reddit e i gruppi Facebook non si possono automatizzare senza rischiare blocchi, quindi a ogni
nuova guida il bot manda in privato a Daniele (la stessa chat del riepilogo visite) un messaggio
con tre testi già scritti: titolo per Reddit, testo per Reddit, post per Facebook. Ognuno sta in
un riquadro con il tasto "Copia" di Telegram.

I testi si scrivono da soli partendo dalla guida (titolo, attacco, punti "In 30 secondi").
Chi scrive la guida può dare testi migliori nel frontmatter: `reddit_titolo`, `reddit`, `facebook`.

Lo usa telegram/invia.py dopo aver mandato la guida sul canale. Si può anche lanciare a mano:
  python telegram/condivisione.py --stato-visite ../dati/visite/stato.json --guide ultime:3
  python telegram/condivisione.py --prova --guide come-dichiarare-criptovalute,cos-e-un-etf
Usa solo la libreria standard di Python.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import invia as base  # noqa: E402  (stessa cartella: lettura dei contenuti)

SITO_PREDEFINITO = "https://caffecorrettofinanza.com"

# Dove pubblicare su Reddit (le regole di ogni gruppo vanno sempre lette prima).
SUBREDDIT = "r/ItaliaPersonalFinance o gruppi simili"
EMOJI_TEMA = {"cripto": "🪙", "tasse": "🧾", "obbligazioni": "📜", "etf-fondi": "📊", "azioni": "📈",
              "risparmio": "🐷", "basi": "☕"}


def semplice(testo: str) -> str:
    """Markdown → testo normale (niente link, grassetti, tag)."""
    testo = re.sub(r"<[^>]+>", "", testo)
    testo = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", testo)
    testo = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", testo)
    testo = testo.replace("**", "").replace("__", "")
    testo = re.sub(r"(?<![\w*])[*_](\S.*?\S|\S)[*_](?![\w*])", r"\1", testo)
    return re.sub(r"\s+", " ", testo).strip()


def attacco(corpo: str) -> str:
    for blocco in re.split(r"\n\s*\n", corpo.strip()):
        b = blocco.strip()
        if b and not b.startswith((">", "#", "|", "-", "*", "<", "!")):
            return semplice(b)
    return ""


def punti(corpo: str) -> list[str]:
    m = re.search(r"^>\s*\*\*In 30 secondi\.?\*\*.*?\n((?:>.*\n?)+)", corpo, re.M)
    if not m:
        return []
    return [semplice(r.group(1)) for r in (re.match(r"^>\s*[-*]\s+(.*)$", x) for x in m.group(1).splitlines()) if r]


def domande(corpo: str) -> list[str]:
    """Le domande della sezione "Domande frequenti" (titoletti ### o righe in grassetto con "?")."""
    m = re.search(r"^##\s*Domande frequenti\s*\n(.*?)(?=^##\s|\Z)", corpo, re.M | re.S)
    if not m:
        return []
    trovate = re.findall(r"^(?:###\s*(.+\?)|\*\*(.+?\?)\*\*)", m.group(1), re.M)
    return [semplice(a or b) for a, b in trovate]


def testi(guida: dict, sito: str) -> dict:
    url = sito.rstrip("/") + guida["percorso"]
    titolo = semplice(guida["titolo"])
    elenco = punti(guida["corpo"])
    apertura = attacco(guida["corpo"])
    tema = guida.get("tema", "basi")

    reddit_titolo = semplice(guida.get("reddit_titolo") or "") or f"{titolo}: il riassunto in parole semplici"
    if guida.get("reddit"):
        reddit = guida["reddit"].replace("\\n", "\n").strip()
    else:
        righe = [f"Ho provato a mettere in ordine un tema che vedo chiedere spesso qui: {titolo[:1].lower() + titolo[1:]}.",
                 "Ecco il succo, senza giri di parole:", ""]
        righe += [f"- {p}" for p in elenco] or [base.taglia(apertura, 500)]
        righe += ["", "Ho scritto una guida più lunga con esempi e numeri, se a qualcuno serve:", url,
                  "(è il mio blog, nessun prodotto da vendere, solo informazione. Se ho scritto inesattezze correggetemi pure)",
                  "", "Se avete domande o esperienze dirette, scrivete pure qui sotto."]
        reddit = "\n".join(righe)

    if guida.get("facebook"):
        facebook = guida["facebook"].replace("\\n", "\n").strip()
    else:
        emoji = EMOJI_TEMA.get(tema, "☕")
        righe = [f"{emoji} {titolo}", "", base.taglia(apertura, 380), ""]
        righe += [f"✅ {p}" for p in elenco[:4]]
        righe += ["", "Ho messo tutto in una guida semplice, con esempi pratici 👇", url,
                  "", "Solo informazione, non consulenza. Se avete domande scrivetele nei commenti!"]
        facebook = "\n".join(righe)

    return {"url": url, "titolo": titolo, "reddit_titolo": reddit_titolo, "reddit": reddit,
            "facebook": facebook, "subreddit": SUBREDDIT}


def messaggio(t: dict) -> str:
    """Un messaggio Telegram con tre riquadri copiabili. Telegram accetta al massimo 4096 caratteri."""
    def riquadro(x: str) -> str:
        return f"<pre>{html.escape(x, quote=False)}</pre>"

    testa = [f"📣 <b>Testi pronti per la guida</b>", f"<a href=\"{html.escape(t['url'])}\">{html.escape(t['titolo'])}</a>", "",
             "Tieni premuto un riquadro (o tocca «Copia») e incolla."]
    corpo = ["", f"1️⃣ <b>Reddit, titolo</b> (dove: {html.escape(t['subreddit'])})", riquadro(t["reddit_titolo"]),
             "", "2️⃣ <b>Reddit, testo</b>", riquadro(t["reddit"]),
             "", "3️⃣ <b>Gruppi Facebook</b>", riquadro(t["facebook"]),
             "", "<i>Prima leggi le regole del gruppo: se i link non sono ammessi, togli la riga con l'indirizzo. "
                 "Al massimo un gruppo al giorno, e rispondi ai commenti: così non sembra pubblicità.</i>"]
    testo = "\n".join(testa + corpo)
    if len(testo) > 4000:  # troppo lungo: accorcia il testo Reddit
        t = dict(t, reddit=base.taglia(t["reddit"], len(t["reddit"]) - (len(testo) - 3950)))
        return messaggio(t)
    return testo


# ---------- destinatario e invio ----------

def pulisci_token(token: str) -> str:
    trovato = re.search(r"\d{6,}:[A-Za-z0-9_-]{30,}", token or "")
    return trovato.group(0) if trovato else (token or "").strip()


def chat_privata(file_visite: Path | None, token: str) -> str:
    """La chat di Daniele: la stessa del riepilogo visite (salvata cifrata in visite/stato.json)."""
    chat = os.environ.get("VISITE_CHAT_ID", "").strip()
    if chat or not file_visite or not file_visite.exists():
        return chat
    cifrata = json.loads(file_visite.read_text(encoding="utf-8")).get("chat")
    if not cifrata:
        return ""
    dati = bytes.fromhex(cifrata)
    chiave = hashlib.sha256(("visite:" + token).encode()).digest()
    return bytes(b ^ chiave[i % len(chiave)] for i, b in enumerate(dati)).decode()


def manda(token: str, chat: str, testo: str) -> None:
    corpo = {"chat_id": chat, "text": testo, "parse_mode": "HTML", "disable_web_page_preview": True}
    richiesta = urllib.request.Request(f"https://api.telegram.org/bot{token}/sendMessage",
                                       data=json.dumps(corpo).encode(), headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(richiesta, timeout=30) as r:
            risposta = json.load(r)
    except urllib.error.HTTPError as e:
        risposta = json.loads(e.read() or b"{}")
    if not risposta.get("ok"):
        raise RuntimeError(f"Telegram ha rifiutato i testi: {risposta.get('description', risposta)}")


def guide_tutte() -> list[dict]:
    return sorted((c for c in base.contenuti() if c["tipo"] == "guida"), key=lambda c: c["data"], reverse=True)


def scegli(richiesta: str, tutte: list[dict]) -> list[dict]:
    richiesta = (richiesta or "").strip()
    if not richiesta:
        return []
    m = re.match(r"^ultime\s*:?\s*(\d+)$", richiesta)
    if m:
        return list(reversed(tutte[: int(m.group(1))]))
    nomi = [x.strip().strip("/").rsplit("/", 1)[-1] for x in richiesta.split(",") if x.strip()]
    per_nome = {c["chiave"].split("/", 1)[1]: c for c in tutte}
    mancanti = [x for x in nomi if x not in per_nome]
    if mancanti:
        print(f"::warning::Guide non trovate: {', '.join(mancanti)}")
    return [per_nome[x] for x in nomi if x in per_nome]


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--guide", required=True, help='"ultime:3" oppure nomi dei file separati da virgola')
    p.add_argument("--stato-visite", help="visite/stato.json del branch dati (per trovare la chat)")
    p.add_argument("--prova", action="store_true", help="mostra i testi senza inviarli")
    a = p.parse_args()

    sito = os.environ.get("SITE_URL") or SITO_PREDEFINITO
    scelte = scegli(a.guide, guide_tutte())
    if not scelte:
        print("Nessuna guida scelta.")
        return 0
    token = pulisci_token(os.environ.get("TELEGRAM_BOT_TOKEN", ""))
    chat = "" if a.prova else chat_privata(Path(a.stato_visite) if a.stato_visite else None, token)
    if not a.prova and (not token or not chat):
        print('::warning::Non so a chi mandare i testi: scrivi al bot "visite" in privato.')
        return 0
    for g in scelte:
        testo = messaggio(testi(g, sito))
        if a.prova:
            print(f"----- {g['chiave']} ({len(testo)} caratteri)\n{testo}\n")
            continue
        manda(token, chat, testo)
        print(f"Testi inviati: {g['chiave']}")
        time.sleep(2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
