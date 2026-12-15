#!/usr/bin/env python3
"""Render 1200x630 Sun & Steak Open Graph cards.
Inputs (written by make_site.py): og/cards.json (peptide pages) and og/topic_cards.json (topic hubs/articles).
Also renders the site default preview.png. Run: python3 scripts/og.py && python3 make_site.py   (second build wires og:image)
Needs Playwright + Chromium (system python3 on the box has them)."""
import json, html, pathlib, base64
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
def _d(p, mime): return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()  # data URIs: file:// is blocked from about:blank
ANTON = _d(ROOT / "fonts" / "anton-latin.woff2", "font/woff2"); INTER = _d(ROOT / "fonts" / "inter-latin.woff2", "font/woff2")
CSS = f"""@font-face{{font-family:A;src:url({ANTON})}}@font-face{{font-family:I;src:url({INTER});font-weight:400 700}}
*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;overflow:hidden;font-family:I,sans-serif;color:#fff;background:#111}}
.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.sh{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(8,8,10,.94) 0%,rgba(8,8,10,.78) 48%,rgba(8,8,10,.25) 100%),linear-gradient(0deg,rgba(8,8,10,.6),transparent 50%)}}
.in{{position:absolute;inset:0;padding:52px 60px;display:flex;flex-direction:column}}
.top{{display:flex;align-items:center;gap:14px;font-family:A;font-size:40px;letter-spacing:1px;text-transform:uppercase}}.top b{{color:#ffb000;font-weight:400}}
.k{{margin-top:40px;align-self:flex-start;background:var(--c);color:var(--ct);font-weight:700;font-size:24px;letter-spacing:2px;text-transform:uppercase;padding:8px 18px;border-radius:999px;border:3px solid #000}}
h1{{font-family:A;font-weight:400;text-transform:uppercase;line-height:1;margin-top:18px;max-width:900px}}
.sub{{margin-top:16px;font-size:28px;color:#eee8df;max-width:820px;line-height:1.3}}
.foot{{margin-top:auto;display:flex;align-items:center;gap:16px;font-size:24px;font-weight:700}}
.badge{{border:3px solid currentColor;border-radius:999px;padding:5px 18px;font-size:22px;background:#fff}}.url{{margin-left:auto;color:#ffb000}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:12px;background:linear-gradient(90deg,#ffb000,#ff6b1a 25%,#e01e37 50%,#ff2e93 75%,#7b61ff)}}"""
LOGO = '<svg viewBox="0 0 40 40" width="56" height="56"><circle cx="14" cy="14" r="8" fill="#ffb000"/><path d="M8 28c0-5 6-8 14-8s12 3 12 7-5 9-13 9S8 33 8 28z" fill="#e01e37"/><path d="M13 29c4 2 11 2 16 0" stroke="#ffd9c7" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'
BADGE = {"approved": ("#dcf5e3", "#14532d"), "research": ("#ece9fb", "#3b2a8f"), "supplement": ("#fdf0cf", "#7a3e05")}
def card(c):
    e = html.escape; n = len(c["title"]); size = 96 if n <= 20 else 80 if n <= 34 else 66 if n <= 50 else 56
    img = _d(ROOT / "img" / "ss" / f'{c.get("img","peptides")}-1280.webp', "image/webp")
    b = ""
    if c.get("badge"):
        bg, fg = BADGE[c["badge"]]; b = f'<span class="badge" style="background:{bg};color:{fg}">{e(c["badge_t"])}</span>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body style="--c:{c.get('c','#14b8a6')};--ct:{c.get('ct','#111')}">
<img class="bg" src="{img}"><div class="sh"></div><div class="in"><div class="top">{LOGO}<span>Sun <b>&amp; Steak</b></span></div>
<p class="k">{e(c["kicker"])}</p><h1 style="font-size:{size}px">{e(c["title"])}</h1><p class="sub">{e(c["sub"])}</p>
<div class="foot">{b}<span>Men's health, sourced. No BS.</span><span class="url">sunandsteak.com</span></div></div><div class="bar"></div></body></html>"""
jobs = []
cards = json.loads((ROOT / "og" / "cards.json").read_text())
for path, c in cards.items(): jobs.append((ROOT / "og" / f'{c["card"]}.jpg', {**c, "img": "peptides", "c": "#14b8a6", "ct": "#111"}))
tc = ROOT / "og" / "topic_cards.json"
if tc.exists():
    for path, c in json.loads(tc.read_text()).items(): jobs.append((ROOT / "og" / f'{c["card"]}.jpg', c))
jobs.append((ROOT / "preview.jpg", dict(kicker="Men's wellness, sourced", title="Eat steak. Get sun. Lift heavy.", sub="Seed oils, red meat, plastics, testosterone, sleep, lifting, labs, real food and peptides. A source on every claim.", img="home", c="#ffb000", ct="#111")))
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={"width": 1200, "height": 630})
    for out, c in jobs:
        pg.set_content(card(c), wait_until="load"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(120)
        pg.screenshot(path=str(out), type="jpeg", quality=82, clip={"x": 0, "y": 0, "width": 1200, "height": 630})
        print(out.name, out.stat().st_size // 1024, "KB")
    br.close()
# preview.png (JSON-LD org logo fallback): small palette PNG copy of preview.jpg
from PIL import Image
Image.open(ROOT / "preview.jpg").convert("RGB").resize((600, 315)).quantize(256).save(ROOT / "preview.png", optimize=True)
