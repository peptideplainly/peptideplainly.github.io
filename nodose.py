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
VSSEC=re.compile(r'<h2>Label dosing for weight management</h2>.*?(?=<div class="calc-callout">)',re.S)
GUIDE=lambda p:(p.startswith("peptides/") and p!="peptides/index.html") or p in ("glp1-comparison.html","semaglutide-vs-tirzepatide.html","compounded-vs-brand-semaglutide-tirzepatide.html")
KEEP={ # non-dosing cautions that lived inside the removed sections; kept as separate notes so no other facts are lost
 "peptides/pt-141.html":'<p class="fine">"PT-141" vials sold for research have no label. Their content isn\'t verified.</p>',
 "peptides/collagen-peptides.html":'<p class="fine">Check with a clinician if you\'re pregnant, have kidney disease, or have allergies to the source (fish, bovine, etc.).</p>',
 "peptides/orforglipron.html":'<p class="fine">Some other medicines (strong CYP3A4 inhibitors or inducers) affect how this drug is used. Tell your prescriber everything you take.</p>',
 "peptides/retatrutide.html":'<h2>Good questions to bring to a clinician</h2><ul><li>What is actually in the product, and has it been third-party tested?</li><li>Is there any human evidence for my specific goal, or only animal studies?</li><li>Could it interact with my other medicines or conditions?</li><li>Is there an FDA-approved option for what I\'m trying to treat?</li><li>How would we know if it\'s working, or causing harm?</li></ul>',
}
LAB={"4":"lowest","5":"lowest","9":"middle","10":"middle","12":"highest","15":"highest"}
def _l(n): return LAB[n]
RX=[ # (regex, replacement or fn) applied in order
 (r"tirzepatide \(10 or 15 mg\) or semaglutide \(1\.7 or 2\.4 mg\)","tirzepatide or semaglutide"),
 (r" \((?:10 or 15|1\.7 or 2\.4) mg\)"," (maximum tolerated dose)"),
 (r"on 2\.4 mg weekly","on weekly dosing"),
 (r"semaglutide 2\.4 mg weekly","weekly semaglutide"),
 (r"semaglutide 25 mg, approved","semaglutide, approved"),
 (r"cagrilintide 2\.4 mg and semaglutide 2\.4 mg","cagrilintide and semaglutide"),
 (r"semaglutide 2\.4 mg","semaglutide"),
 (r"tirzepatide (5|10|15) mg",lambda m:"tirzepatide, "+_l(m.group(1))+" dose"),
 (r"\((4|5|9|10|12|15) mg(?: arm)?\)",lambda m:"("+_l(m.group(1))+" dose)"),
 (r"\bon the (12) mg dose",lambda m:"on the highest dose"),
 (r"\bthe (12) mg group",lambda m:"the highest-dose group"),
 (r"\b(4|5|9|10|12|15) mg arm",lambda m:_l(m.group(1))+"-dose arm"),
 (r"\bon (4|5|9|10|12|15) mg\b",lambda m:"on the "+_l(m.group(1))+" dose"),
 (r"\bat (4|5|9|10|12|15) mg\b",lambda m:"at the "+_l(m.group(1))+" dose"),
 (r"Retatrutide (12) mg averaged","Retatrutide at the highest dose averaged"),
 (r"\b(12) mg: ","Highest dose: "),
 (r", 2\.4 mg weekly vs placebo",", weekly dosing vs placebo"),
 (r", 5, 10 or 15 mg weekly vs placebo",", three dose levels weekly vs placebo"),
 (r"The trial dose levels \(6, 12, 36 mg\) don't","Trial dose levels don't"),
 (r"Dosing summaries come from the FDA labels on DailyMed\. Your prescriber sets your dose\.",LINE),
 (r"Dosing summaries come from the FDA labels on DailyMed\. Your prescriber sets your dose\.",LINE),
 (r"results, label dosing, side effects and FAQs","results, side effects and FAQs"),
 (r"STEP 1, SELECT heart results, label dosing, FAQs","STEP 1, SELECT heart results, FAQs"),
 (r"SURMOUNT trials, label dosing, FAQs","SURMOUNT trials, FAQs"),
 (r" and dose schedules\.","."),
 (r"results &(amp;)? how to take (?:it|them)",lambda m:"results &"+(m.group(1) or "")+" evidence"),
 (r"Take it with or without food\. ",""),
 (r", once a day with or without food",", a daily pill"),
 (r"Daily pill, with or without food","Daily pill"),
 (r"Dose labels are the trial arm names, not dosing advice\. ",""),
 (r"Just a scoop a day\.",""),
 (r" for label dosing straight from the FDA"," for the full picture"),
 (r"results, dosing(?=[<\"\]])","results"),
 (r"FDA label dosing, ",""),
 (r"ATTAIN-1 results, label dosing, ","ATTAIN-1 results, "),
 (r" &(?:amp;)? label dosing",""),
 (r"approval, dosing &(amp;)? research",lambda m:"approval &"+(m.group(1) or "")+" research"),
 (r"FDA label use and dosing, trial results","FDA label use, trial results"),
 (r"label use, dosing, the aging-mouse","label use, the aging-mouse"),
 (r" Label dosing only\.",""),
 (r", results &(?:amp;)? how to take it"," &amp; results"),
 (r"quick facts, dosing &(?:amp;)? timing, evidence","quick facts, evidence"),
]
CRX=[(re.compile(a),b) for a,b in RX]
def fix_text(h):
    for rx,b in CRX: h=rx.sub(b,h)
    return h
GT=re.compile(r'<td>(?:Wegovy label|Zepbound label|No approved human dose\.|Foundayo label)[^<]*</td>')
def fix(path,h):
    if path.startswith(("newsletter","issues")) or not path.endswith(".html"): return h
    if GUIDE(path):
        h=SEC.sub(lambda m:ONE+"\n"+KEEP.get(path,""),h)
        h=VSSEC.sub('<h2>Dosing</h2><p>'+LINE+'</p>\n',h)
        h=h.replace('<a href="#dosing">Dosing &amp; timing</a>','<a href="#dosing">Dosing</a>')
        if path=="glp1-comparison.html":
            h=h.replace('<th scope="col">Dosing</th>','')
            h=GT.sub('',h)
            h=h.replace('</tbody></table></div>','</tbody></table></div>\n<p>'+LINE+'</p>',1)
    return fix_text(h)
