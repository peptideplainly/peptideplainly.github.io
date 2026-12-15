"""Retire the reconstitution calculator + source-legit pages (Dec 15, 2026, Bean approved).
prune(pages) drops the pages from the build (and so the sitemap); stubs() writes the redirect stubs; fix(path, html) strips every promo link/CTA to them."""
import re
RETIRED=["peptide-reconstitution-calculator.html","glp1-units-calculator.html","how-to-tell-if-a-peptide-source-is-legit.html"]
CARD_KEYS=["peptide-calculator","legit-source"]
STUB='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved | Sun &amp; Steak</title><meta name="robots" content="noindex"><link rel="canonical" href="https://sunandsteak.com/peptides/"><meta http-equiv="refresh" content="0; url=/peptides/"><meta name="viewport" content="width=device-width,initial-scale=1"><script>location.replace("/peptides/")</script></head><body><p>This page has moved: <a href="/peptides/">Sun &amp; Steak peptide guides</a>.</p></body></html>\n'
def prune(pages):
    for r in RETIRED: pages.pop(r,None)
def prune_cards(cards):
    for k in list(cards):
        if k in RETIRED or cards[k].get("card") in CARD_KEYS: cards.pop(k)
def stubs(P):
    for r in RETIRED: (P/r).write_text(STUB)
HREF=r'href="[^"]*(?:peptide-reconstitution-calculator|glp1-units-calculator|how-to-tell-if-a-peptide-source-is-legit)\.html[^"]*"'
LI=re.compile(r'<li>(?:(?!</li>).)*?'+HREF+r'.*?</li>',re.S)
TILE=re.compile(r'<a class="tile" '+HREF+r'[^>]*>.*?</a>',re.S)
BOX=re.compile(r'<(div|p) class="calc-callout">(?:(?!</\1>).)*?(?:'+HREF+r'|calculator|reconstitution).*?</\1>',re.S)
SHARE=re.compile(r'<section class="share" aria-label="Share this calculator">.*?</section>',re.S)
TRAIL=re.compile(r' <a '+HREF+r'[^>]*>How to check a lab report\.</a>')
ANCH=re.compile(r'<a '+HREF+r'[^>]*>.*?</a>',re.S)
def fix(path,h):
    if path in RETIRED: return STUB
    h=LI.sub("",h); h=TILE.sub("",h); h=BOX.sub("",h); h=SHARE.sub("",h); h=TRAIL.sub("",h); h=ANCH.sub("",h)
    h=h.replace('aria-label="Tools and buyer guides"','aria-label="More guides"').replace('<h2>Tools &amp; buyer guides</h2>','<h2>Latest guides</h2>').replace('Trending tools &amp; guides','Trending guides')
    return h
def fix_text(t):
    out=[]
    for ln in t.split("\n"):
        if any(r in ln for r in RETIRED): continue
        out.append(ln)
    return "\n".join(out)
