"""Traffic pages (Oct 17, 2026): retatrutide side effects (JAMA Netw Open).
Every figure is copied from the source linked next to it. Checked Oct 17, 2026."""
import html,re
SUB="https://peptideplainly.beehiiv.com/subscribe"
JAMA="https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2855285"
PENN="https://www.engineering.upenn.edu/stories/penn-engineers-use-ai-reddit-to-identify-potential-side-effects-of-unapproved-new-glp-1/"
FDA_ERR="https://www.fda.gov/drugs/human-drug-compounding/fda-alerts-health-care-providers-compounders-and-patients-dosing-errors-associated-compounded"
FDA_GLP1="https://www.fda.gov/drugs/drug-alerts-and-statements/fdas-concerns-unapproved-glp-1-drugs-used-weight-loss"
BESAFE="https://www.fda.gov/consumers/consumer-updates/how-buy-medicines-safely-online-pharmacy"
ISO="https://www.iso.org/ISO-IEC-17025-testing-and-calibration-laboratories.html"
def pm(i,label): return f'<a href="https://pubmed.ncbi.nlm.nih.gov/{i}/" rel="noopener">{label}</a>, PMID {i}'
SE="peptides/retatrutide-side-effects.html"
def strip(a): return html.unescape(re.sub('<[^>]+>','',a))
def faqld(F): return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in F]}
def faqh(F): return "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in F)
def crumbs(BASE,items): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate([("Home",BASE+"/")]+items)]}
def signup(tag): return f'<div class="nl-cta"><h2>Get the next big peptide study first</h2><p>New results like this, explained plainly in five minutes, every Friday. Free.</p><p><a class="btn" href="{SUB}" data-goatcounter-click="{tag}" rel="noopener">Get the Friday email</a></p></div>'

# ---- a) Retatrutide side effects (JAMA Network Open, Oct 14 2026) ----
TOP=[("Increased appetite",1336,"17.1"),("Fatigue",1188,"15.2"),("Increased energy",970,"12.4"),("Nausea",907,"11.6"),("Food cravings",571,"7.3"),("Insomnia",475,"6.1"),("Raised heart rate",374,"4.8"),
     ("Hunger",366,"4.7"),("Constipation",354,"4.5"),("Diarrhea",345,"4.4"),("Bloating (abdominal distension)",331,"4.2"),("Malaise",318,"4.1"),("Muscle growth (muscle hypertrophy)",317,"4.1"),("Weight increased",305,"3.9"),("Anxiety",301,"3.8"),("Fast heartbeat (tachycardia)",294,"3.8")]
SE_FAQ=[("What are the most common retatrutide side effects people report online?",f'In the Penn team\'s JAMA Network Open study of Reddit posts, the most common self-reported symptoms were increased appetite (17.1% of 7,823 users), fatigue (15.2%), increased energy (12.4%), nausea (11.6%), food cravings (7.3%), insomnia (6.1%) and a raised heart rate (4.8%).'),
("Is this study a clinical trial?","No. It's a cross-sectional analysis of public Reddit posts, where people described their own experiences. Nobody's product, dose or health history could be verified. The authors call the findings hypothesis-generating."),
("How is this different from the retatrutide trials?","In the phase 2 obesity trial, gastrointestinal events (nausea, diarrhea, vomiting and constipation) were most common. In the Reddit posts, gut symptoms were common but not dominant. Appetite, energy, sleep, heart-rate and muscle-related reports stood out more."),
("Why would people report increased appetite on a weight-loss drug?","The authors call it unexpected and don't have an answer yet. They list possible explanations, including product or dose differences, stacking several peptides, how products were prepared, who posts on Reddit, or symptoms blamed on the drug that came from something else."),
("Is retatrutide FDA-approved?","No. It's investigational and in phase 3 trials. The study notes the FDA has warned that nonapproved retatrutide products are being sold directly to consumers, including ones labeled for research or not for human consumption.")]
def side_effects(BASE,ORG,DISC,NOTE,badge):
    bk,bt=badge; url=f"{BASE}/{SE}"
    rows="".join(f'<tr><th scope="row">{n}</th><td>{c:,}</td><td>{p}%</td></tr>' for n,c,p in TOP)
    cite=f'<a href="{JAMA}" rel="noopener">Sehgal et al., JAMA Network Open, Oct 14, 2026</a>'
    body=f'''<article class="guide cat-weight"><p class="crumbs"><a href="../index.html">Home</a> / <a href="index.html">Peptide guides</a> / <a href="retatrutide.html">Retatrutide</a> / Side effects</p>
<p class="kicker">New study · Oct 14, 2026</p><h1>Retatrutide side effects: what 13,589 users actually reported online</h1>
<p><span class="badge {bk}">{bt}</span> <span class="fine">Checked against the published paper Oct 17, 2026</span></p>
<p class="lead">Retatrutide is the triple-agonist shot everyone's watching, and thousands of people are already posting about it. A University of Pennsylvania team just ran those posts through AI and published the first systematic look at what users say they feel. Here's what they found.</p>
<aside class="excite" aria-label="The headline numbers"><p class="kicker">The headline numbers</p><ul>
<li><strong>148,640</strong> retatrutide posts and comments from <strong>38,936</strong> Reddit users across 27 communities were analyzed.</li>
<li><strong>13,589</strong> users described currently taking retatrutide.</li>
<li><strong>7,823</strong> of them (57.6%) reported at least one symptom, after the researchers set aside expected effects like weight loss and appetite suppression.</li>
<li>Top reports: <strong>increased appetite, fatigue, increased energy, nausea, food cravings, insomnia and a raised heart rate.</strong></li></ul></aside>
<div class="quick"><h2>The highlights</h2><ul>
<li><strong>Study:</strong> "Self-Reported Adverse Effects Among Social Media Users Taking Nonapproved Retatrutide," {cite}. A University of Pennsylvania team, with Boston Children's Hospital and Harvard Medical School.</li>
<li><strong>Type:</strong> a cross-sectional analysis of public Reddit posts. Self-reported, not a trial.</li>
<li><strong>Method:</strong> large language models flagged posts about personal use and matched each symptom to standard medical terms (MedDRA). A manual check of 100 posts showed high precision and recall.</li>
<li><strong>Window:</strong> posts from May 2021 to December 2025. Reports of current use dated March 10, 2023 to December 31, 2025.</li>
<li><strong>What the authors say:</strong> the findings are <em>hypothesis-generating</em> and flag signals worth formal drug-safety follow-up.</li></ul></div>
<h2>The most reported retatrutide side effects</h2>
<p>Share of the 7,823 users who described at least one symptom. One person can report several.</p>
<div class="table-wrap"><table class="compare"><caption class="sr">Most common self-reported retatrutide symptoms</caption><thead><tr><th scope="col">Symptom (as reported)</th><th scope="col">Users</th><th scope="col">Share</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="fine">Source: Table in {cite}. Plain-English labels; the paper uses MedDRA terms such as "Energy increased," "Food craving" and "Heart rate increased."</p>
<h2>By body system</h2><ul>
<li><strong>Gut:</strong> 32.5% of users reported a gastrointestinal symptom. Nausea led (11.6%), then constipation (4.5%), diarrhea (4.4%) and bloating (4.2%).</li>
<li><strong>Mood and sleep:</strong> 30.3% reported a psychiatric-category symptom, led by insomnia (6.1%) and anxiety (3.8%).</li>
<li><strong>Heart:</strong> "heart rate increased" came up for 4.8% of users, and 5.9% reported a cardiac-category symptom such as a fast heartbeat (3.8%) or palpitations (1.9%).</li>
<li><strong>Muscle:</strong> 14.4% reported a musculoskeletal symptom. Muscle growth (4.1%) was the most common, ahead of muscle loss (2.0%).</li></ul>
<h2>The surprise: it doesn't look like the trials</h2>
<p>In the phase 2 obesity trial, gut effects (nausea, diarrhea, vomiting and constipation) were the most common side effects. On Reddit, gut symptoms were common but not dominant. Appetite, general (fatigue, energy), muscle, sleep and heart-rate reports stood out instead. The pattern also differed from the same team's earlier Reddit study of semaglutide and tirzepatide, where reports were more concentrated in nausea, vomiting and gut-motility categories. The authors suggest the difference <em>may</em> come from retatrutide's extra target, the glucagon receptor, since it's the only triple agonist in its class. They also flag the appetite finding as unexpected, given the big weight losses in trials.</p>
<h2>Read this before you quote it</h2>
<p>These are things people wrote online about products they bought outside the trials. The researchers point out that product identity, purity, dose and medical history couldn't be verified, and that the results may reflect dose or product differences, stacking several peptides, how products were prepared, who posts on Reddit, or symptoms blamed on the drug that came from something else. So the study can't tell you how often a side effect happens, whether retatrutide caused it, or how it compares to approved GLP-1s. It's a map of what to test next, and prospective studies are the next step.</p>
<p>Want the trial data? Our <a href="retatrutide.html">retatrutide guide</a> covers the phase 3 TRIUMPH results, status and FAQs. Comparing options? See <a href="../glp1-comparison.html">all four GLP-1s side by side</a>.</p>
{signup("signup-reta-side-effects")}
<h2 id="faq">Retatrutide side effects FAQ</h2>{faqh(SE_FAQ)}
<p class="fine">Sources: {cite} (doi:10.1001/jamanetworkopen.2026.38929); <a href="{PENN}" rel="noopener">Penn Engineering news release</a>.</p>{NOTE}{DISC}</article>'''
    t="Retatrutide side effects: what 13,589 users reported (JAMA 2026)"
    d="Retatrutide side effects people report online: increased appetite, fatigue, energy, nausea, cravings, insomnia, raised heart rate. Penn's JAMA study."
    schema=[ORG,{"@type":"MedicalWebPage","name":"Retatrutide side effects: what 13,589 people said online","description":d,"url":url,"inLanguage":"en","lastReviewed":"2026-10-17","publisher":{"@id":BASE+"/#org"},"about":{"@type":"Drug","name":"Retatrutide"},
        "citation":{"@type":"ScholarlyArticle","name":"Self-Reported Adverse Effects Among Social Media Users Taking Nonapproved Retatrutide","url":JAMA,"datePublished":"2026-10-14","isPartOf":{"@type":"Periodical","name":"JAMA Network Open"},"sameAs":"https://doi.org/10.1001/jamanetworkopen.2026.38929"}},
        {"@type":"Article","headline":"Retatrutide side effects: what 13,589 people said online","description":d,"url":url,"datePublished":"2026-10-17","dateModified":"2026-10-17","author":{"@id":BASE+"/#org"},"publisher":{"@id":BASE+"/#org"}},
        faqld(SE_FAQ),crumbs(BASE,[("Peptide guides",BASE+"/peptides/"),("Retatrutide",BASE+"/peptides/retatrutide.html"),("Side effects",url)])]
    return (t,d,body,schema)

def add(pages,BASE,ORG,DISC,NOTE,X):
    pages[SE]=side_effects(BASE,ORG,DISC,NOTE,X["retatrutide"]["badge"])
LLMS=[("Retatrutide side effects: what 13,589 users reported online",SE,"Penn's JAMA Network Open study (Oct 14, 2026) of self-reported symptoms in Reddit posts. Research purposes only.")]
TILES=f'<section class="wide two" aria-label="More guides"><a class="tile" href="{{R}}{SE}"><h3>🔥 Retatrutide side effects</h3><p>What 13,589 users reported online, from the new JAMA study.</p></a></section>'
def link_in(pages):
    def sub(k,a,b):
        v=list(pages[k]); assert a in v[2],(k,a); v[2]=v[2].replace(a,b,1); pages[k]=tuple(v)
    sub("peptides/index.html",'<section class="wide">\n<div class="chips"','<section class="wide"><h2>Latest guides</h2></section>'+TILES.replace("{R}","../").replace(f'../{SE}',SE.split("/")[1])+'<section class="wide">\n<div class="chips"')
    sub("index.html",'<section id="this-week">','<section class="wide"><div class="sec-head"><h2>Trending guides</h2></div></section>'+TILES.replace("{R}","")+'<section id="this-week">')
CARDS={SE:dict(card="retatrutide-side-effects",kicker="New JAMA study · Oct 2026",title="Retatrutide side effects: what 13,589 users reported",sub="Appetite, fatigue, energy, nausea, insomnia, heart rate.",badge="research",badge_t="Investigational · not approved",hot=True)}
def next_links(slug):
    L=[]
    if slug in ("semaglutide","tirzepatide","retatrutide","orforglipron"): L.append((SE,"Retatrutide side effects","What 13,589 users reported online, from the new JAMA study.","reta-se"))
    li="".join(f'<li><a href="{"" if u.startswith("peptides/") else "../"}{u.split("/")[-1] if u.startswith("peptides/") else u}" data-goatcounter-click="next-{slug}-{tag}"><strong>{t}</strong><span>{d}</span></a></li>' for u,t,d,tag in L)
    return f'<nav class="next-up" aria-label="Keep going"><h2>Keep going</h2><ul>{li}<li><a href="{SUB}" data-goatcounter-click="next-{slug}-signup" rel="noopener"><strong>Get the Friday email</strong><span>Wellness research for everyone, sourced, free, in five minutes.</span></a></li></ul></nav>'
def link_guides(pages,slugs):
    for s in slugs:
        k=f"peptides/{s}.html"; v=list(pages[k]); a='<h2 id="faq">'; assert a in v[2]; v[2]=v[2].replace(a,next_links(s)+a,1); pages[k]=tuple(v)
