"""Retired URLs: each one is a minimal redirect stub to /peptides/ (GitHub Pages can't send real 301s).
stubs(P) writes them; check(P) fails the build if any other built page still links to a retired URL."""
import re
RETIRED=["peptide-reconstitution-calculator.html","glp1-units-calculator.html","how-to-tell-if-a-peptide-source-is-legit.html"]
STUB='<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved | Sun &amp; Steak</title><meta name="robots" content="noindex"><link rel="canonical" href="https://sunandsteak.com/peptides/"><meta http-equiv="refresh" content="0; url=/peptides/"><meta name="viewport" content="width=device-width,initial-scale=1"><script>location.replace("/peptides/")</script></head><body><p>This page has moved: <a href="/peptides/">Sun &amp; Steak peptide guides</a>.</p></body></html>\n'
def stubs(P):
    for r in RETIRED: (P/r).write_text(STUB)
def check(P):
    bad=[]
    for f in list(P.rglob("*.html"))+[P/"llms.txt",P/"sitemap.xml"]:
        rel=str(f.relative_to(P))
        if rel in RETIRED or rel.split("/")[0] in ("growth","social","drafts",".git"): continue
        s=f.read_text()
        for r in RETIRED:
            if r in s: bad.append((rel,r))
    if bad: raise SystemExit(f"links to retired pages remain: {bad[:5]}")
