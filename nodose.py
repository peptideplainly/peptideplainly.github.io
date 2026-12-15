"""Remove dosing from the guides (Dec 15, 2026, owner + Bean: "no dosing" is a hard rule).
apply_data(X) trims FAQ/quick data (so HTML details and JSON-LD FAQ agree); fix(path, html) trims the rendered page; fix_text() the generic wording edits."""
import re
LINE="Dosing is a decision for you and your clinician. We don't list amounts."
ONE=f'<h2 id="dosing">Dosing</h2><p>{LINE}</p>'
DOSE_Q=re.compile(r"dose schedule|\bdose\?|\bdosage\?|What dose was used|When should I take|When do you take|How often|miss|How many times|with food",re.I)
KEEP_Q=re.compile(r"What is the (BPC-157|TB-500|GHK-Cu injection|CJC|MOTS|Semax)|What's the (Epitalon|Selank|KPV|kisspeptin|BPC)|Why do BPC-157 doses",re.I)  # research-only "no established dose" answers: no amounts, keep
NUM=re.compile(r"\d+(?:\.\d+)?\s?(?:mg|mcg|µg|IU|units?)\b",re.I)
DROP_QUICK=re.compile(r"^<strong>(How it's taken|When to take it|How to take it):",re.I)
def apply_data(X):
    for k,x in X.items():
        new=[]; said=False
        for q,a in x['faq']:
            if KEEP_Q.search(q) and not NUM.search(a): new.append((q,a)); continue
            if DOSE_Q.search(q):
                if re.search(r"dose|dosage",q,re.I) and not re.search(r"miss|when|how often|how many|food",q,re.I) and not said:
                    new.append((q,LINE)); said=True
                continue
            new.append((q,a))
        x['faq']=new
        x['quick']=[q.replace("We list only what trials used.","We don't list amounts.") for q in x['quick'] if not DROP_QUICK.search(q)]
SEC=re.compile(r'<h2 id="dosing">.*?(?=<h2|</article>|<section)',re.S)
GUIDE=lambda p:(p.startswith("peptides/") and p!="peptides/index.html") or p in ("glp1-comparison.html","semaglutide-vs-tirzepatide.html","compounded-vs-brand-semaglutide-tirzepatide.html")
KEEP={ # non-dosing cautions that lived inside the removed sections; kept as separate notes so no other facts are lost
 "peptides/pt-141.html":'<p class="fine">"PT-141" vials sold for research have no label. Their content isn\'t verified.</p>',
 "peptides/collagen-peptides.html":'<p class="fine">Check with a clinician if you\'re pregnant, have kidney disease, or have allergies to the source (fish, bovine, etc.).</p>',
 "peptides/orforglipron.html":'<p class="fine">Some other medicines (strong CYP3A4 inhibitors or inducers) affect how this drug is used. Tell your prescriber everything you take.</p>',
 "peptides/retatrutide.html":'<h2>Good questions to bring to a clinician</h2><ul><li>What is actually in the product, and has it been third-party tested?</li><li>Is there any human evidence for my specific goal, or only animal studies?</li><li>Could it interact with my other medicines or conditions?</li><li>Is there an FDA-approved option for what I\'m trying to treat?</li><li>How would we know if it\'s working, or causing harm?</li></ul>',
}
def fix_text(h): return h
def fix(path,h):
    if path.startswith(("newsletter","issues")) or not path.endswith(".html"): return h
    if GUIDE(path):
        h=SEC.sub(lambda m:ONE+"\n"+KEEP.get(path,""),h)
        h=h.replace('<a href="#dosing">Dosing &amp; timing</a>','<a href="#dosing">Dosing</a>')
        if path=="glp1-comparison.html":
            h=h.replace('</tbody></table></div>','</tbody></table></div>\n<p>'+LINE+'</p>',1)
    return fix_text(h)
