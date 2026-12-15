"""Sun & Steak topic sections: hub pages + sourced articles (Dec 15, 2026).
Every factual claim links to a source that was fetched and checked at write time (see SRC).
Rules: no dosing, no where-to-buy, no vendor links, label animal/cell studies, show the other side."""
import html as _h, re as _re, json as _json

# slug, name, tagline, accent, text-on-accent, image key
SECTIONS=[
 ("seed-oils","Seed oils","The oil that took over the food supply, and what the trials really found.","#f5b700","#111","seed-oils"),
 ("red-meat","Red meat","Protein, B12, zinc, heme iron, creatine. The nutrient-dense case.","#e01e37","#fff","red-meat"),
 ("plastics","Plastics","BPA, phthalates, microplastics. What gets into you, and how to cut it.","#00b4d8","#111","plastics"),
 ("testosterone","Testosterone","What drags it down, what moves it back up, and how it's measured.","#ff6b1a","#111","testosterone"),
 ("womens-health","Women's health","Hormones, cycles, perimenopause and menopause: what the evidence says.","#c026d3","#fff","womens"),
 ("sleep","Sleep","Short sleep costs hormones, hunger control and fat loss.","#6a4cff","#fff","sleep"),
 ("lifting","Lifting","Strength is a survival stat. The data behind lifting heavy.","#1db954","#111","lifting"),
 ("sunlight-vitamin-d","Sun & vitamin D","Sunlight, vitamin D and what the pill trials actually showed.","#ffd23f","#111","sun"),
 ("lab-tests","Lab tests","The labs worth asking your doctor about, and why.","#ff2e93","#111","labs"),
 ("real-food","Real food","Ultra-processed vs real food: the trial that changed the debate.","#8ac926","#111","real-food"),
 ("peptides","Peptides","Our full peptide research library: GLP-1s, BPC-157, GHK-Cu and more.","#14b8a6","#111","peptides"),
]
SEC={s[0]:s for s in SECTIONS}
DATE="2026-12-15"; DATE_H="Dec 15, 2026"

def PM(i): return f"https://pubmed.ncbi.nlm.nih.gov/{i}/"
SRC={
 "ramsden13":("Ramsden et al., BMJ 2013 (Sydney Diet Heart Study, recovered data)",PM(23386268)),
 "ramsden16":("Ramsden et al., BMJ 2016 (Minnesota Coronary Experiment, recovered data)",PM(27071971)),
 "hooper20":("Hooper et al., Cochrane Review 2020",PM(32428300)),
 "farvid14":("Farvid et al., Circulation 2014",PM(25161045)),
 "marklund19":("Marklund et al., Circulation 2019",PM(30971107)),
 "guyenet15":("Guyenet & Carlson, Advances in Nutrition 2015",PM(26567191)),
 "blasbalg11":("Blasbalg et al., Am J Clin Nutr 2011",PM(21367944)),
 "hall19":("Hall et al., Cell Metabolism 2019",PM(31105044)),
 "lane24":("Lane et al., BMJ 2024",PM(38418082)),
 "symons09":("Symons et al., J Am Diet Assoc 2009",PM(19699838)),
 "leidy15":("Leidy et al., Am J Clin Nutr 2015",PM(25926512)),
 "ods_b12":("NIH Office of Dietary Supplements: Vitamin B12 fact sheet","https://ods.od.nih.gov/factsheets/VitaminB12-HealthProfessional/"),
 "ods_zinc":("NIH Office of Dietary Supplements: Zinc fact sheet","https://ods.od.nih.gov/factsheets/Zinc-HealthProfessional/"),
 "ods_iron":("NIH Office of Dietary Supplements: Iron fact sheet","https://ods.od.nih.gov/factsheets/Iron-HealthProfessional/"),
 "brosnan16":("Brosnan & Brosnan, Amino Acids 2016",PM(26874700)),
 "micha10":("Micha et al., Circulation 2010",PM(20479151)),
 "johnston19":("Johnston et al. (NutriRECS), Ann Intern Med 2019",PM(31569235)),
 "iarc15":("IARC press release No. 240 (2015)","https://www.iarc.who.int/wp-content/uploads/2018/07/pr240_E.pdf"),
 "calafat08":("Calafat et al., Environ Health Perspect 2008",PM(18197297)),
 "carwile11":("Carwile et al., JAMA 2011","https://pmc.ncbi.nlm.nih.gov/articles/PMC3367259/"),
 "rudel11":("Rudel et al., Environ Health Perspect 2011",PM(21450549)),
 "meeker14":("Meeker & Ferguson, J Clin Endocrinol Metab 2014",PM(25121464)),
 "marfella24":("Marfella et al., NEJM 2024",PM(38446676)),
 "qian24":("Qian et al., PNAS 2024",PM(38190543)),
 "leproult11":("Leproult & Van Cauter, JAMA 2011","https://pmc.ncbi.nlm.nih.gov/articles/PMC4445839/"),
 "travison07":("Travison et al., J Clin Endocrinol Metab 2007",PM(17062768)),
 "corona13":("Corona et al., Eur J Endocrinol 2013",PM(23482592)),
 "pilz11":("Pilz et al., Horm Metab Res 2011",PM(21154195)),
 "chen19":("Chen et al., J Clin Endocrinol Metab 2019",PM(30896763)),
 "bhasin18":("Bhasin et al. (Endocrine Society guideline), J Clin Endocrinol Metab 2018",PM(29562364)),
 "cdc_sleep":("CDC: About Sleep","https://www.cdc.gov/sleep/about/index.html"),
 "liu16":("Liu et al., MMWR 2016",PM(26890214)),
 "spiegel04":("Spiegel et al., Ann Intern Med 2004",PM(15583226)),
 "nedeltcheva10":("Nedeltcheva et al., Ann Intern Med 2010",PM(20921542)),
 "drake13":("Drake et al., J Clin Sleep Med 2013",PM(24235903)),
 "momma22":("Momma et al., Br J Sports Med 2022",PM(35228201)),
 "leong15":("Leong et al., Lancet 2015 (PURE study)",PM(25982160)),
 "morton18":("Morton et al., Br J Sports Med 2018",PM(28698222)),
 "lindqvist14":("Lindqvist et al., J Intern Med 2014",PM(24697969)),
 "liu14":("Liu et al., J Invest Dermatol 2014",PM(24445737)),
 "forrest11":("Forrest & Stuhldreher, Nutr Res 2011",PM(21310306)),
 "manson19":("Manson et al. (VITAL), NEJM 2019",PM(30415629)),
 "demay24":("Demay et al. (Endocrine Society guideline), J Clin Endocrinol Metab 2024",PM(38828931)),
 "cdc_skin":("CDC: Sun Safety Facts","https://www.cdc.gov/skin-cancer/sun-safety/index.html"),
 "sniderman19":("Sniderman et al., JAMA Cardiology 2019",PM(31642874)),
 "kronenberg22":("Kronenberg et al. (European Atherosclerosis Society), Eur Heart J 2022",PM(36036785)),
 "cdc_a1c":("CDC: The A1C Test","https://www.cdc.gov/diabetes/diabetes-testing/prediabetes-a1c-test.html"),
 "bull19":("Bull et al., npj Digital Medicine 2019",PM(31482137)),
 "acog651":("ACOG Committee Opinion No. 651, Obstet Gynecol 2015",PM(26595586)),
 "mcnulty20":("McNulty et al., Sports Medicine 2020",PM(32661839)),
 "colenso23":("Colenso-Semple et al., Front Sports Act Living 2023",PM(37033884)),
 "natalucci26":("Natalucci et al., Nutrients 2026",PM(41978194)),
 "baker04":("Baker & Driver, J Psychosom Res 2004",PM(15016584)),
 "sharkey14":("Sharkey et al., Sleep Medicine 2014",PM(24841109)),
 "pearson25":("Pearson et al., Eur J Sport Sci 2025",PM(40958133)),
 "straw12":("Harlow et al. (STRAW+10), Menopause 2012",PM(22343510)),
 "uspstf22":("US Preventive Services Task Force, JAMA 2022",PM(36318127)),
 "avis15":("Avis et al. (SWAN), JAMA Intern Med 2015",PM(25686030)),
 "acog141":("ACOG Practice Bulletin No. 141, Obstet Gynecol 2014",PM(24463691)),
 "xu14":("Xu & Lang, Menopause 2014",PM(24800878)),
 "haufe22":("Haufe et al., Sleep Med Rev 2022",PM(36356400)),
 "rossouw02":("Rossouw et al. (Women's Health Initiative), JAMA 2002",PM(12117397)),
 "manson13":("Manson et al. (Women's Health Initiative), JAMA 2013",PM(24084921)),
 "cochrane17":("Marjoribanks et al., Cochrane Review 2017",PM(28093732)),
 "hodis16":("Hodis et al. (ELITE), NEJM 2016",PM(27028912)),
 "nams22":("The Menopause Society (formerly NAMS) 2022 hormone therapy position statement, Menopause 2022",PM(35797481)),
 "gonzalez24":("González-Gálvez et al., Climacteric 2024",PM(38353251)),
 "gore15":("Gore et al. (Endocrine Society EDC-2), Endocrine Reviews 2015",PM(26544531)),
 "radke19":("Radke et al., Environ Int 2019",PM(31351310)),
 "wang16":("Wang et al., JAMA Intern Med 2016",PM(27379574)),
}
def short(k):
    lab=SRC[k][0]; return lab.split(" (")[0]
def C(*keys):
    """Inline citation: (Author et al., Journal Year) linking to the source."""
    return "("+"; ".join(f'<a class="cite" href="{SRC[k][1]}" rel="noopener">{_h.escape(short(k))}</a>' for k in keys)+")"
def cited(body): return list(dict.fromkeys(_re.findall(r'href="([^"]+)" rel="noopener">',body)))

def img(key,root,sizes="(max-width:700px) 100vw, 640px",lazy=True,cls="",w=640,alt=""):
    s=f'{root}img/ss/{key}'
    return (f'<img class="{cls}" src="{s}-{w}.webp" srcset="{s}-400.webp 400w, {s}-640.webp 640w, {s}-1280.webp 1280w" sizes="{sizes}" '
            f'width="{w}" height="{w*9//16}" alt="{_h.escape(alt)}" decoding="async"'+(' loading="lazy"' if lazy else ' fetchpriority="high"')+'>')
def sv(slug): s=SEC[slug]; return f'--c:{s[3]};--ct:{s[4]}'
def hub_href(slug,root): return f"{root}{slug}/index.html"

def chips(root,cur=None):
    li="".join(f'<a class="chip-s{" on" if s==cur else ""}" style="{sv(s)}" href="{hub_href(s,root)}"'+(' aria-current="true"' if s==cur else '')+f'>{_h.escape(n)}</a>' for s,n,*_ in SECTIONS)
    return f'<nav class="sec-chips" aria-label="Sections">{li}</nav>'

ARTICLES={}  # path -> dict
def article(sec,slug,title,desc,h1,dek,body,related):
    ARTICLES[f"{sec}/{slug}.html"]=dict(sec=sec,slug=slug,title=title,desc=desc,h1=h1,dek=dek,body=body,related=related)

# ------------------------------------------------------------------ SEED OILS
article("seed-oils","seed-oils-heart-health-evidence","Seed oils and heart health: the evidence, both sides",
"Soybean, corn, safflower and sunflower oil went from rare to everywhere. What the buried trials found, what the big cohorts say, and our take.",
"Seed oils and your heart: the evidence, both sides",
"Seed oils went from almost nothing to a staple in a century. The trials meant to prove they protect your heart tell a messier story than you were sold.",
f"""<h2>From rare to everywhere</h2>
<p>In the US, per-capita soybean oil consumption rose more than 1,000-fold between 1909 and 1999, and linoleic acid (the main omega-6 fat in seed oils) went from about 2.8% to 7.2% of total calories {C("blasbalg11")}.</p>
<p>It shows up in your body, too. A review of US studies found the linoleic acid stored in adults' body fat rose 136% over the last half century, tracking the rise in intake {C("guyenet15")}.</p>
<h2>The trials that got buried</h2>
<p>The <strong>Sydney Diet Heart Study</strong> took 458 men aged 30 to 59 with a recent coronary event and told one group to swap saturated fat for safflower oil and safflower margarine, which are rich in linoleic acid. When researchers recovered and re-analyzed the data decades later, the seed-oil group had <strong>higher</strong> death rates: 17.6% vs 11.8% from all causes (hazard ratio 1.62), with higher cardiovascular and coronary death as well {C("ramsden13")}.</p>
<p>The <strong>Minnesota Coronary Experiment</strong> told the same kind of story. Its recovered data show the vegetable-oil diet cut cholesterol (−13.8% vs −1.0%) but brought no mortality benefit. Each 30 mg/dL drop in cholesterol went with a 22% <em>higher</em> risk of death. A meta-analysis of five similar randomized trials, 10,808 people, found no benefit on coronary or all-cause death {C("ramsden16")}.</p>
<h2>What the other side's best evidence says</h2>
<p>To be bulletproof, you have to face the strongest counter-evidence:</p>
<ul><li>A 2020 Cochrane review of 15 randomized trials (about 59,000 people) found that cutting saturated fat lowered combined cardiovascular events by 21%, rated moderate-quality evidence {C("hooper20")}.</li>
<li>Pooled cohort data on 310,602 people linked the highest linoleic acid intake with 15% fewer coronary events and 21% fewer coronary deaths {C("farvid14")}.</li>
<li>Across 30 studies, higher blood and tissue levels of linoleic acid went with lower risk of total cardiovascular disease, cardiovascular death and ischemic stroke {C("marklund19")}.</li></ul>
<p>Note what those are: the Cochrane review is about cutting saturated fat in general, and the cohort and biomarker studies are observational, so they show links, not cause and effect.</p>
<h2>Does this apply to women?</h2>
<p>Partly a gap in the trial data. The Sydney study enrolled only men {C("ramsden13")}. The Minnesota experiment included both women and men, 9,423 people aged 20 to 97 living in a nursing home and six state mental hospitals {C("ramsden16")}. In the big cohort data, which is observational, the Nurses' Health Study (83,349 women) and the Health Professionals Follow-up Study (42,884 men) were analyzed together: higher polyunsaturated fat intake went with lower total mortality (HR 0.81, extreme quintiles), and omega-6 intake, especially linoleic acid, was inversely associated with death from most major causes {C("wang16")}. Same debate for everyone: the trials and the cohorts disagree, and neither is the last word.</p>
<h2>The Sun &amp; Steak take</h2>
<p>The randomized trials that tested seed oils most directly, against hard outcomes like death, didn't deliver the promised benefit, and in Sydney the seed-oil group did worse. The observational data point the other way. That's not settled science, whatever anyone tells you.</p>
<p>One move sidesteps the fight entirely: eat less ultra-processed food. In a controlled NIH trial, people ate about 508 more calories a day on an ultra-processed diet than on an unprocessed one {C("hall19")}. More on that in <a href="../real-food/ultra-processed-food-evidence.html">our real-food breakdown</a>.</p>""",
["real-food/ultra-processed-food-evidence.html","red-meat/red-meat-benefits-evidence.html","lab-tests/labs-to-ask-your-doctor-about.html"])

# ------------------------------------------------------------------ RED MEAT
article("red-meat","red-meat-benefits-evidence","Red meat benefits: protein, B12, zinc, iron and creatine",
"The nutrient-dense case for red meat: muscle-building protein, B12, zinc, heme iron and creatine. Plus the processed-meat fine print, sourced.",
"Red meat: the nutrient-dense case",
"Steak got blamed for everything. Look at what's actually in it, and at what the data say once you separate a ribeye from a hot dog.",
f"""<h2>Protein that builds muscle</h2>
<p>In a muscle-biopsy study, a 113 g serving of lean beef (30 g of protein) raised muscle protein synthesis by about 50% in both young and older adults. Tripling the portion to 340 g gave no further increase {C("symons09")}.</p>
<p>Higher-protein diets help on the scale, too. In tightly controlled feeding studies, higher-protein, calorie-restricted diets produced more weight loss and fat loss and better preservation of lean mass than lower-protein versions, along with a modest boost in fullness {C("leidy15")}.</p>
<h2>Nutrients that are hard to get anywhere else</h2>
<ul><li><strong>Vitamin B12.</strong> B12 is naturally present in animal foods like meat, fish, eggs and dairy. Plant foods don't naturally contain it {C("ods_b12")}.</li>
<li><strong>Zinc.</strong> Beef supplies about 20% of the zinc Americans get from food, and zinc from animal foods is more bioavailable than zinc from beans, nuts and grains {C("ods_zinc")}.</li>
<li><strong>Heme iron.</strong> Only meat, seafood and poultry contain heme iron. Iron bioavailability is about 14% to 18% from mixed diets with substantial meat, seafood and vitamin C, versus 5% to 12% from vegetarian diets {C("ods_iron")}.</li>
<li><strong>Creatine.</strong> Adults get dietary creatine only from animal foods, mainly muscle meat. An adult male needs about 2 g a day, up to half of which a typical omnivorous diet can supply; the body makes the rest. Vegans get none from food, and vegetarians tend to have somewhat lower creatine levels {C("brosnan16")}.</li></ul>
<h2>The fine print: processed vs unprocessed</h2>
<p>Lumping steak and salami together hides the real signal. A meta-analysis of 20 studies and over 1.2 million people found unprocessed red meat was <strong>not</strong> associated with coronary heart disease or diabetes. Processed meat was: each daily 50 g serving went with 42% higher coronary heart disease risk and 19% higher diabetes risk {C("micha10")}.</p>
<p>Here's the other side, straight. The WHO's cancer agency classifies processed meat as carcinogenic to humans (Group 1) and red meat as "probably carcinogenic" (Group 2A) based on limited evidence in humans, and estimates each daily 50 g portion of processed meat raises colorectal cancer risk by 18% {C("iarc15")}. An international guideline panel that reviewed the evidence rated it low-certainty and suggested adults simply continue their current red and processed meat intake (a weak recommendation) {C("johnston19")}.</p>
<h2>The Sun &amp; Steak take</h2>
<p>Unprocessed red meat is one of the most nutrient-dense foods there is, and the scariest headlines mostly come from processed meat or from low-certainty observational data. If you want to be strict, make your meat a steak, not a hot dog.</p>""",
["lifting/lifting-longevity-evidence.html","real-food/ultra-processed-food-evidence.html","testosterone/what-lowers-testosterone.html"])

# ------------------------------------------------------------------ PLASTICS
article("plastics","bpa-phthalates-microplastics","BPA, phthalates and microplastics: what's in you",
"BPA in 92.6% of Americans, phthalates linked to lower testosterone, microplastics in artery plaque. What the studies show and what you can cut.",
"BPA, phthalates and microplastics: what's in you",
"Plastic chemicals aren't a fringe worry. They show up in nearly everyone tested, and a few simple swaps measurably cut them.",
f"""<h2>BPA: in almost everyone</h2>
<p>In the first US population-wide data, bisphenol A was detected in the urine of 92.6% of people tested in the 2003–2004 national health survey {C("calafat08")}.</p>
<h2>Phthalates and testosterone</h2>
<p>In US national survey data from 2011–2012, several phthalates were linked to lower testosterone. In boys aged 6 to 12, an interquartile-range increase in metabolites of one common phthalate (DEHP) went with a 29% reduction in testosterone. In adult men, the inverse links showed up among men aged 40 to 60 {C("meeker14")}. It's cross-sectional data, so it shows a link at one point in time, not proof of cause.</p>
<h2>Microplastics in your arteries</h2>
<p>In a 2024 study of patients having carotid artery plaque removed, polyethylene was found in the plaque of 58.4% of those followed up. Over about 34 months, people with micro- and nanoplastics in their plaque had a higher risk of heart attack, stroke or death from any cause (hazard ratio 4.53) than those without {C("marfella24")}. It's observational, so it can't prove the plastics caused those events, but it's a signal nobody should ignore.</p>
<p>And it's in what you drink. A new imaging method estimated about 240,000 plastic particles per liter of bottled water, roughly 90% of them nanoplastics, far more than earlier counts {C("qian24")}.</p>
<h2>Plastics and women's hormones</h2>
<p>The Endocrine Society's 2015 scientific statement reviewed the strongest translational evidence on endocrine-disrupting chemicals, including female reproduction and hormone-sensitive cancers in females. It found the bulk of results strengthen the evidence for endocrine health effects, with causal links supported by <strong>animal models</strong> and consistent with human epidemiology, while cautioning about inferring causality in humans {C("gore15")}.</p>
<p>In humans, a systematic review of phthalate exposure and female reproductive outcomes found moderate evidence linking some phthalates (DEHP, DBP and DEP) to preterm birth. Evidence for pubertal development, time to pregnancy and spontaneous abortion was slight or indeterminate, and the authors said more research is needed {C("radke19")}. The swaps below cut exposure for everyone.</p>
<h2>What actually cuts your exposure</h2>
<ul><li><strong>Ditch the cans.</strong> In a randomized crossover trial, eating a serving of canned soup daily for five days raised urinary BPA by 1,221% compared with fresh soup {C("carwile11")}.</li>
<li><strong>Eat fresh, unpackaged food.</strong> When 20 people in five families ate food that wasn't canned or packaged in plastic for three days, their BPA levels fell 66% and DEHP metabolites fell 53% to 56% {C("rudel11")}.</li></ul>
<h2>The Sun &amp; Steak take</h2>
<p>The human evidence is mostly associations and small studies, and plenty is still unknown. But exposure is near-universal and the fixes are cheap: fewer cans, less plastic-packaged food. That's an easy win.</p>""",
["testosterone/what-lowers-testosterone.html","womens-health/menstrual-cycle-training-sleep.html","real-food/ultra-processed-food-evidence.html","sleep/short-sleep-hunger-fat-loss.html"])

# ------------------------------------------------------------------ TESTOSTERONE
article("testosterone","what-lowers-testosterone","What lowers testosterone: sleep, fat, plastics and more",
"What drags testosterone down: short sleep, excess body fat, plastic chemicals, low vitamin D. What the studies show and how T is properly tested.",
"What lowers testosterone (and what brings it back)",
"Testosterone in American men has been sliding for decades. Here's what the research ties to lower T, and what moves it back up.",
f"""<h2>A generation-wide slide</h2>
<p>A large study of American men found a substantial, age-independent decline in men's testosterone over time that wasn't explained by changes in smoking, obesity or other measured factors {C("travison07")}. In plain English: men today tend to have lower T than men of the same age did before.</p>
<h2>1. Short sleep</h2>
<p>When young, healthy men slept 5 hours a night for one week, their daytime testosterone fell 10% to 15%. For comparison, normal aging lowers testosterone by about 1% to 2% a year {C("leproult11")}. Small study, big effect. See <a href="../sleep/short-sleep-hunger-fat-loss.html">what else short sleep costs you</a>.</p>
<h2>2. Excess body fat</h2>
<p>A meta-analysis of 24 studies found that losing weight, by a low-calorie diet or by bariatric surgery, significantly raised total testosterone in men with obesity, with surgery producing bigger gains {C("corona13")}.</p>
<h2>3. Plastic chemicals</h2>
<p>In US national survey data, several phthalates were linked to lower testosterone, including in men aged 40 to 60 {C("meeker14")}. More in <a href="../plastics/bpa-phthalates-microplastics.html">our plastics breakdown</a>.</p>
<h2>4. Low vitamin D</h2>
<p>In a small randomized trial of overweight men with low vitamin D, a year of vitamin D raised total testosterone from 10.7 to 13.4 nmol/L, while the placebo group saw no significant change {C("pilz11")}. A genetic (Mendelian randomization) analysis also supports a causal effect of vitamin D status on total testosterone {C("chen19")}. The trial was small, so treat it as promising, not proven.</p>
<h2>Getting it measured right</h2>
<p>A single random number isn't a diagnosis. The Endocrine Society says low T should be diagnosed only with symptoms plus consistently low levels, using a fasting morning total testosterone test, repeated to confirm {C("bhasin18")}. See <a href="../lab-tests/labs-to-ask-your-doctor-about.html">labs to ask your doctor about</a>, and go over any results with your doctor.</p>
<h2>The Sun &amp; Steak take</h2>
<p>Sleep, body fat and exposures are the levers you control. Pull them first, then get properly tested.</p>""",
["sleep/short-sleep-hunger-fat-loss.html","plastics/bpa-phthalates-microplastics.html","sunlight-vitamin-d/sunlight-vitamin-d-evidence.html"])

# ------------------------------------------------------------------ SLEEP
article("sleep","short-sleep-hunger-fat-loss","Short sleep: lower T, more hunger, worse fat loss",
"Cut sleep and you cut testosterone, spike hunger hormones and lose more muscle on a diet. What the sleep studies show, sourced.",
"Short sleep: lower T, more hunger, worse fat loss",
"Grinding on five hours of sleep isn't tough. The studies say it quietly wrecks your hormones, your appetite and your diet.",
f"""<h2>Plenty of adults are short</h2>
<p>The CDC recommends 7 or more hours of sleep a night for adults aged 18 to 60 {C("cdc_sleep")}. More than a third of US adults report usually sleeping less than that {C("liu16")}.</p>
<h2>Hunger hormones flip</h2>
<p>When 12 young men had their sleep restricted, leptin (the "I'm full" hormone) fell 18%, ghrelin (the hunger hormone) rose 28%, and hunger rose 24%, with the biggest cravings for calorie-dense, high-carb foods {C("spiegel04")}.</p>
<h2>Your diet burns muscle instead of fat</h2>
<p>In a controlled trial of dieters, cutting sleep from 8.5 to 5.5 hours reduced the share of weight lost as fat by 55% (1.4 kg vs 0.6 kg of fat) and increased loss of fat-free mass by 60% {C("nedeltcheva10")}. Same diet, worse result.</p>
<h2>Testosterone drops</h2>
<p>One week of 5-hour nights cut young men's daytime testosterone by 10% to 15% {C("leproult11")}. More in <a href="../testosterone/what-lowers-testosterone.html">what lowers testosterone</a>.</p>
<h2>Watch the late coffee</h2>
<p>In a sleep-lab study, a moderate dose of caffeine taken even 6 hours before bed significantly disrupted sleep, and the authors backed avoiding substantial caffeine for at least 6 hours before bedtime {C("drake13")}.</p>
<h2>The fine print</h2>
<p>Most of these are small, short lab studies. They show what sleep loss does under controlled conditions, not exactly what happens over years.</p>
<h2>The Sun &amp; Steak take</h2>
<p>Sleep is the cheapest performance tool you have. Protect 7+ hours like it's a training session.</p>""",
["testosterone/what-lowers-testosterone.html","lifting/lifting-longevity-evidence.html","sunlight-vitamin-d/sunlight-vitamin-d-evidence.html","womens-health/menstrual-cycle-training-sleep.html"])

# ------------------------------------------------------------------ LIFTING
article("lifting","lifting-longevity-evidence","Lifting and longevity: what the data show",
"Muscle-strengthening work is linked to 10–17% lower death risk, grip strength predicts mortality, and protein boosts gains. The evidence, sourced.",
"Lifting and longevity: strength is a survival stat",
"Lifting isn't just for looks. The data tie strength training and grip strength to living longer.",
f"""<h2>Lift, live longer</h2>
<p>A 2022 meta-analysis of 16 studies found muscle-strengthening activities were associated with a 10% to 17% lower risk of all-cause death, cardiovascular disease, total cancer, diabetes and lung cancer {C("momma22")}.</p>
<p>The biggest risk reduction, about 10% to 20%, showed up at roughly 30 to 60 minutes a week of muscle-strengthening work for all-cause death, cardiovascular disease and cancer, with a J-shaped curve, meaning more wasn't always better in those data {C("momma22")}.</p>
<h2>Grip strength predicts survival</h2>
<p>In the PURE study of 139,691 adults, lower grip strength was linked to higher all-cause mortality: every 5 kg drop went with a 16% higher risk of death {C("leong15")}.</p>
<h2>Fuel the work</h2>
<p>A meta-analysis of 49 trials (1,863 people) found protein supplementation during resistance training increased gains in strength (about 2.5 kg on one-rep max) and fat-free mass. The effect was smaller in older lifters and bigger in trained ones {C("morton18")}. Whole food works too: 30 g of protein from lean beef raised muscle protein synthesis by about 50% {C("symons09")}. More in <a href="../red-meat/red-meat-benefits-evidence.html">the case for red meat</a>.</p>
<h2>The fine print</h2>
<p>The mortality data are observational: people who lift may differ in other ways. But the direction is consistent, and the training studies are randomized.</p>
<h2>The Sun &amp; Steak take</h2>
<p>Get strong, stay strong, eat your protein. It's one of the best-supported habits in this whole site.</p>""",
["red-meat/red-meat-benefits-evidence.html","sleep/short-sleep-hunger-fat-loss.html","testosterone/what-lowers-testosterone.html","womens-health/perimenopause-menopause-hrt-evidence.html"])

# ------------------------------------------------------------------ SUN & VITAMIN D
article("sunlight-vitamin-d","sunlight-vitamin-d-evidence","Sunlight vs vitamin D pills: what the trials show",
"Sun avoiders had about twice the death rate in a Swedish cohort, UVA lowered blood pressure, yet vitamin D pills disappointed in VITAL. Sourced.",
"Sunlight vs vitamin D pills: what the evidence shows",
"Sunlight does more than make vitamin D, and the pill trials help explain why the sun may matter.",
f"""<h2>The sun-avoidance signal</h2>
<p>In a Swedish study of 29,518 women followed for years, all-cause mortality among those who avoided sun exposure was about twice as high as in the group with the most sun exposure {C("lindqvist14")}. It's observational, but the authors concluded that very restrictive sun advice in low-sunlight countries might do harm.</p>
<h2>More than vitamin D</h2>
<p>In 24 healthy volunteers, shining UVA light on the skin lowered blood pressure by releasing nitric oxide stored in the skin, an effect independent of vitamin D {C("liu14")}.</p>
<h2>Low vitamin D is common</h2>
<p>In US national data, 41.6% of adults were vitamin D deficient, with the highest rates among Black (82.1%) and Hispanic (69.2%) adults {C("forrest11")}.</p>
<h2>Why the pills disappointed</h2>
<p>In VITAL, a randomized trial of 25,871 adults, vitamin D supplements did not lower the risk of cancer or major cardiovascular events over a median 5.3 years {C("manson19")}. The Endocrine Society's 2024 guideline found no clinical-trial evidence to support routine vitamin D blood testing in the general population {C("demay24")}. That gap, where sun exposure looks good but vitamin D pills underdeliver, is one reason to think sunlight's benefits may go beyond vitamin D.</p>
<h2>The other side: don't fry</h2>
<p>The CDC says most skin cancers are caused by too much exposure to ultraviolet rays {C("cdc_skin")}. The goal is regular sun, never a burn.</p>
<h2>The Sun &amp; Steak take</h2>
<p>Get outside, get regular sun, don't burn. And don't assume a pill replaces the real thing.</p>""",
["testosterone/what-lowers-testosterone.html","lab-tests/labs-to-ask-your-doctor-about.html","sleep/short-sleep-hunger-fat-loss.html"])

# ------------------------------------------------------------------ LAB TESTS
article("lab-tests","labs-to-ask-your-doctor-about","Labs to ask your doctor about: T, apoB, Lp(a), A1C",
"Testosterone done right, apoB, Lp(a) and A1C: the lab tests worth asking your doctor about, what each measures and what guidelines say.",
"Labs to ask your doctor about",
"A standard checkup can miss things. These are the tests worth asking about, what they measure, and what the guidelines say. Always go over results with your doctor.",
f"""<h2>Testosterone, tested properly</h2>
<p>The Endocrine Society recommends a fasting, morning total testosterone test as the first step, repeated to confirm, and says low T should be diagnosed only alongside symptoms {C("bhasin18")}. Ask for the morning test, not a random afternoon draw.</p>
<h2>ApoB</h2>
<p>Apolipoprotein B counts the particles that drive plaque. A JAMA Cardiology review argues apoB unifies, amplifies and simplifies the information in conventional cholesterol markers about that risk {C("sniderman19")}.</p>
<h2>Lp(a)</h2>
<p>The European Atherosclerosis Society recommends measuring lipoprotein(a) at least once in adulthood and calls it a causal risk factor for cardiovascular disease {C("kronenberg22")}.</p>
<h2>A1C</h2>
<p>The A1C test shows your average blood sugar over about the past 3 months. Below 5.7% is normal, 5.7% to 6.4% is prediabetes, and 6.5% or above is diabetes {C("cdc_a1c")}.</p>
<h2>Vitamin D: ask, but know the debate</h2>
<p>Vitamin D deficiency is common in US adults {C("forrest11")}, but the Endocrine Society found no clinical-trial evidence to support routine vitamin D screening in the general population {C("demay24")}. Ask your doctor whether it makes sense for you.</p>
<h2>The Sun &amp; Steak take</h2>
<p>Know your numbers, but read them with your doctor. A lab result is a starting point for a conversation, not a diagnosis you make at home.</p>""",
["testosterone/what-lowers-testosterone.html","seed-oils/seed-oils-heart-health-evidence.html","sunlight-vitamin-d/sunlight-vitamin-d-evidence.html"])

# ------------------------------------------------------------------ REAL FOOD
article("real-food","ultra-processed-food-evidence","Ultra-processed food: the trial that changed the debate",
"In an NIH trial, people ate 508 more calories a day on ultra-processed food and gained weight. Plus the umbrella review of 45 meta-analyses.",
"Ultra-processed food: the trial that changed the debate",
"Same calories on the plate, same sugar, salt and fat. One diet made people eat 500 more calories a day.",
f"""<h2>The NIH experiment</h2>
<p>Researchers admitted 20 adults to the NIH Clinical Center and fed them an ultra-processed diet for two weeks and an unprocessed diet for two weeks. The meals were matched for presented calories, sugar, fat, sodium and fiber, and people ate as much or as little as they wanted {C("hall19")}.</p>
<p>On the ultra-processed diet they ate about 508 more calories a day and gained 0.9 kg. On the unprocessed diet they lost 0.9 kg {C("hall19")}.</p>
<h2>The big picture</h2>
<p>A 2024 umbrella review of 45 pooled analyses covering almost 9.9 million people found direct associations between ultra-processed food and 32 of them (71%), spanning death, cancer, and mental, cardiovascular, metabolic and other health outcomes {C("lane24")}.</p>
<h2>Build plates around protein</h2>
<p>Higher-protein diets help preserve lean mass and boost fat loss during calorie restriction, with a modest satiety benefit {C("leidy15")}. Nutrient-dense whole foods like unprocessed meat bring B12, zinc and heme iron with them {C("ods_b12","ods_zinc","ods_iron")}. See <a href="../red-meat/red-meat-benefits-evidence.html">the red meat case</a>.</p>
<h2>The fine print</h2>
<p>The NIH trial was small and short, and the umbrella review is built mostly on observational data. But they point the same way.</p>
<h2>The Sun &amp; Steak take</h2>
<p>Eat food your great-grandfather would recognize. Meat, eggs, fruit, vegetables, real fats. Less stuff in crinkly bags.</p>""",
["red-meat/red-meat-benefits-evidence.html","seed-oils/seed-oils-heart-health-evidence.html","plastics/bpa-phthalates-microplastics.html"])


# ------------------------------------------------------------------ WOMEN'S HEALTH
article("womens-health","menstrual-cycle-training-sleep","Your cycle, training and sleep: what the evidence says",
"Does your menstrual cycle change how you lift, run or sleep? What meta-analyses and small trials show, and what social media oversells. Sourced.",
"Your cycle, training and sleep: what the evidence says",
"Hormones swing across the month. Whether that should change how you train or sleep is far less settled than the internet makes it sound.",
f"""<h2>What a cycle really looks like</h2>
<p>In 612,613 ovulatory cycles from 124,648 users of one fertility-tracking app, the mean cycle was 29.3 days long. The mean follicular phase (before ovulation) ran 16.9 days and the mean luteal phase (after ovulation) 12.4 days, with wide ranges: 10 to 30 days and 7 to 17 days {C("bull19")}. So the textbook "28 days, ovulation on day 14" is an average that plenty of real cycles don't match.</p>
<p>Fine print: this is app-user data, and the study was funded by the app's maker. It describes cycles. It doesn't tell you what's normal for you.</p>
<p>ACOG's opinion on adolescents calls the menstrual cycle a "vital sign," a sign that clinicians should assess as part of overall health {C("acog651")}. Our read: tracking your own cycle, and mentioning big changes to your doctor, is a sensible habit at any age.</p>
<h2>Does your cycle phase change performance?</h2>
<p>A systematic review and meta-analysis of 78 studies (51 in the main pooled analysis) looked at exercise performance across cycle phases. Performance <em>might</em> be trivially lower in the early follicular phase (around the start of your period) than in other phases, with a pooled effect size of −0.06 (credible interval −0.16 to 0.04, so it could also be zero). The authors rated the evidence quality "low" and concluded that general guidelines for training across the cycle can't be formed, recommending a personalized approach instead {C("mcnulty20")}.</p>
<p>An umbrella review of the meta-analyses on resistance training found highly variable results and a pattern of poor methods, including weak verification of which phase women were actually in. Its authors called it premature to conclude that short-term hormone swings appreciably affect acute strength or the strength and muscle gains from training {C("colenso23")}.</p>
<p>A 2026 narrative review lands in the same place: performance effects across phases are generally small and inconsistent. What does seem to matter day to day is symptom burden, including pain, fatigue, sleep disturbance, gut discomfort and fluid retention {C("natalucci26")}.</p>
<h2>Sleep across the month</h2>
<ul><li><strong>Quality dips around your period.</strong> In 26 healthy young women who filled in daily sleep questionnaires for a month, sleep quality was lower in the 3 days before a period and the 4 days of menstruation than in the mid-follicular and early or mid-luteal phases. Total sleep time, time to fall asleep and number of awakenings didn't change. It's small and self-reported {C("baker04")}.</li>
<li><strong>Hormone changes can fragment sleep.</strong> In 27 women with a night of home sleep monitoring, a steeper rise in progesterone between the follicular and mid-luteal phases went with more time awake after falling asleep. It was one night per woman, so treat it as a clue {C("sharkey14")}.</li>
<li><strong>Symptoms may matter more than hormone levels.</strong> In 24 rugby league academy athletes (11 naturally cycling) tracked over a five-week camp, sleep wasn't associated with estradiol or progesterone levels. In the naturally cycling athletes, a higher number of symptoms went with a longer time to fall asleep and more light sleep. It's a tiny group {C("pearson25")}.</li></ul>
<p>Short sleep has its own costs for hormones, hunger and fat loss. See <a href="../sleep/short-sleep-hunger-fat-loss.html">our sleep breakdown</a>.</p>
<h2>The Sun &amp; Steak take</h2>
<p>Don't build a rigid "cycle-syncing" plan off a viral post. The best evidence says the effect of phase on performance is small, inconsistent and poorly studied. Do pay attention to <em>your</em> pattern: how you feel, how you sleep, which days training goes well. If your sleep or mood falls apart on a predictable schedule every month, that's worth bringing to a clinician. Everything else is detail.</p>
<p>Want the lifting side? Start with <a href="../lifting/lifting-longevity-evidence.html">lifting and longevity</a>.</p>""",
["sleep/short-sleep-hunger-fat-loss.html","lifting/lifting-longevity-evidence.html","womens-health/perimenopause-menopause-hrt-evidence.html"])

article("womens-health","perimenopause-menopause-hrt-evidence","Perimenopause, menopause and HRT: what the evidence says",
"How long menopause symptoms last, what the big hormone therapy trials found, and what NAMS, ACOG and the USPSTF say. Sourced, no dosing.",
"Perimenopause, menopause and HRT: what the evidence says",
"One trial that stopped early in 2002 reshaped how a generation thinks about hormone therapy. Two decades of follow-up give a more nuanced answer.",
f"""<h2>The stages, in plain English</h2>
<p>Menopause is defined in hindsight, 12 months after your final period. Perimenopause (the menopausal transition) is the few years before that, with increasingly variable cycle lengths, skipped periods and often symptoms like hot flashes {C("uspstf22")}. A 2012 expert workshop (STRAW+10) updated the standard staging system for reproductive aging and recommended using it regardless of age, ethnicity, body size or lifestyle {C("straw12")}.</p>
<h2>How common, and how long</h2>
<ul><li><strong>Common.</strong> ACOG reports that 50% to 82% of US women who go through natural menopause have hot flashes or night sweats (vasomotor symptoms), which peak about a year after the final period {C("acog141")}.</li>
<li><strong>Longer than many expect.</strong> In the SWAN study, which followed 3,302 women, frequent vasomotor symptoms lasted a median of 7.4 years in total and 4.5 years after the final period. Women who first had them while still premenopausal or early perimenopausal had the longest duration (median over 11.8 years) {C("avis15")}.</li>
<li><strong>Sleep takes a hit.</strong> A meta-analysis of 24 studies and 63,542 midlife women found sleep disturbance was more common in peri- and postmenopausal women than premenopausal women. The link was small but independent of aging {C("xu14")}. A systematic review of 86 studies concluded that the drop in estrogen and progesterone contributes to these sleep problems, and that timely hormone treatment improved sleep quality {C("haufe22")}.</li></ul>
<h2>What the big hormone therapy trials found</h2>
<p>The Women's Health Initiative (WHI) randomized 16,608 postmenopausal women aged 50 to 79 with a uterus to combined estrogen plus progestin or placebo. It was stopped after an average of 5.2 years because breast cancer risk exceeded the safety boundary and overall risks outweighed benefits. Hazard ratios were 1.29 for coronary heart disease, 1.26 for breast cancer, 1.41 for stroke and 2.13 for pulmonary embolism, with fewer colorectal cancers (0.63) and hip fractures (0.66). In absolute terms, that's 7 more heart events, 8 more strokes, 8 more clots in the lung and 8 more breast cancers per 10,000 women per year, against 6 fewer colorectal cancers and 5 fewer hip fractures {C("rossouw02")}.</p>
<p>The 2013 follow-up pooled both WHI hormone trials (27,347 women). With estrogen plus progestin, breast cancer risk stayed elevated over the long run (HR 1.28). With estrogen alone, in women without a uterus, results were more balanced, and cumulative breast cancer risk was lower than with placebo (HR 0.79). Neither regimen changed all-cause mortality. For estrogen alone, women aged 50 to 59 had more favorable results than older women. The authors concluded the therapy shouldn't be used for chronic disease prevention, though it is appropriate for symptom management in some women {C("manson13")}.</p>
<p>A Cochrane review of 22 trials (43,637 women) agrees on the headline: hormone therapy isn't indicated for preventing heart disease or dementia. For women with intolerable symptoms, the authors say to weigh symptom relief against the small absolute risk of short-term use, unless they have contraindications. Big caveat: only about 30% of participants were 50 to 59, the age group most likely to consider it, and no trial focused on perimenopausal women {C("cochrane17")}.</p>
<h2>Does timing matter?</h2>
<p>The ELITE trial randomized 643 healthy postmenopausal women to estradiol or placebo, split by time since menopause. After a median of 5 years, a carotid artery thickness measure progressed more slowly on estradiol in women within 6 years of menopause but not in those 10 or more years out. CT scans of heart arteries showed no significant difference in either group {C("hodis16")}. That's a surrogate marker, not heart attacks, so it's a hint about timing, not proof.</p>
<h2>What the guidelines say</h2>
<ul><li><strong>The Menopause Society (then called NAMS), 2022:</strong> hormone therapy remains the most effective treatment for hot flashes and genitourinary symptoms and prevents bone loss and fracture. Risks vary by type, route, duration, timing and whether a progestogen is used. For women under 60 or within 10 years of menopause with no contraindications, the benefit-risk balance is favorable for bothersome hot flashes and bone loss. Beyond that, it looks less favorable. Treatment should be individualized and reassessed periodically {C("nams22")}.</li>
<li><strong>USPSTF, 2022:</strong> recommends <em>against</em> hormone therapy for the primary prevention of chronic conditions in postmenopausal people (grade D), with moderate certainty of no net benefit. That's about prevention in people without symptoms, not treating hot flashes {C("uspstf22")}.</li></ul>
<h2>Muscle matters here, too</h2>
<p>A meta-analysis of 12 randomized trials found resistance training improved physical fitness and strength in healthy postmenopausal women. Its effect on bone density and body composition is more debated {C("gonzalez24")}. More in <a href="../lifting/lifting-longevity-evidence.html">our lifting breakdown</a>.</p>
<h2>The Sun &amp; Steak take</h2>
<p>Two things are true at once. Hormone therapy is not a longevity or prevention pill, and every major review says so. It is also the most effective treatment for hot flashes, and for many women under 60 or early in menopause the balance looks favorable. Which side you land on depends on your symptoms, age, time since menopause and personal history of clots, breast cancer and heart disease.</p>
<p>That's a conversation for you and a clinician who knows you. Useful questions to bring: how bad are my symptoms, what are my personal risks, what are my non-hormonal options, and when will we reassess? We don't list doses. Dosing is a decision for you and your clinician.</p>""",
["womens-health/menstrual-cycle-training-sleep.html","lifting/lifting-longevity-evidence.html","real-food/ultra-processed-food-evidence.html"])

# ------------------------------------------------------------------ HUBS
HUBS={
 "seed-oils":("Seed oils: the evidence, no spin | Sun & Steak","What seed oils are, how fast they took over the US diet, and what the heart trials really found. Sourced, both sides, no spin.",
  "Seed oils went from rare to a staple of the American diet in a single century. We dig into what that did to your body and what the trials actually found, including the ones that got buried.",
  [(">1,000×","Rise in US per-capita soybean oil consumption, 1909 to 1999","blasbalg11"),("+136%","Rise in linoleic acid stored in US adults' body fat over the last half century","guyenet15"),("17.6% vs 11.8%","Death rates, seed-oil group vs control, in the recovered Sydney Diet Heart data","ramsden13")]),
 "red-meat":("Red meat: the nutrient-dense case | Sun & Steak","Why unprocessed red meat is one of the most nutrient-dense foods: protein, B12, zinc, heme iron and creatine. Sourced, with the fine print.",
  "Unprocessed red meat packs complete protein, B12, zinc, heme iron and creatine into one plate. Here's the case, and the fine print on processed meat.",
  [("~50%","Boost in muscle protein synthesis from a 113 g serving of lean beef","symons09"),("20%","Share of Americans' food zinc that comes from beef","ods_zinc"),("14–18%","Iron bioavailability from mixed diets with meat, vs 5–12% from vegetarian diets","ods_iron")]),
 "plastics":("Plastics & endocrine disruptors | Sun & Steak","BPA, phthalates and microplastics: how much gets into you, what it's linked to, and the simple swaps that cut exposure. Sourced.",
  "Plastic chemicals show up in nearly everyone tested. Here's what's linked to what, what's still unknown, and the swaps that measurably cut your exposure.",
  [("92.6%","Share of Americans with detectable BPA in national testing","calafat08"),("+1,221%","Jump in urinary BPA after five days of canned soup","carwile11"),("~240,000","Plastic particles per liter of bottled water, about 90% nanoplastics","qian24")]),
 "testosterone":("Testosterone basics: what moves it | Sun & Steak","What lowers testosterone (sleep, body fat, plastics, low vitamin D), what raises it, and how to get it tested right. Sourced, no dosing.",
  "Testosterone basics without the bro-science: what drags it down, what pushes it back up, and how it's properly measured. No dosing, no TRT sales pitch.",
  [("10–15%","Drop in daytime testosterone after one week of 5-hour nights","leproult11"),("24 studies","Weight loss raised total testosterone in men with obesity","corona13"),("2 tests","Morning fasting total T, repeated to confirm, per Endocrine Society","bhasin18")]),
 "womens-health":("Women's health: hormones, cycles, menopause | Sun & Steak","Menstrual cycles, training and sleep, plus perimenopause, menopause and what the evidence says about HRT. Sourced, with the fine print.",
  "Hormones, cycles, perimenopause and menopause, without the wellness-influencer fog. Here's what the research shows about training, sleep and hormone therapy.",
  [("78 studies","Reviewed on cycle phase and exercise performance: a trivial effect, low-quality evidence","mcnulty20"),("29.3 days","Mean length of 612,613 ovulatory cycles tracked in an app","bull19"),("7.4 years","Median total duration of frequent hot flashes and night sweats in SWAN","avis15")]),
 "sleep":("Sleep: your most underrated edge | Sun & Steak","How much sleep adults need and what short sleep costs: testosterone, hunger hormones and fat loss. The research, sourced.",
  "Sleep is free, legal and brutally effective. Skimp on it and the studies show your hormones, hunger and diet all take the hit.",
  [("7+ hours","CDC recommendation for adults 18 to 60","cdc_sleep"),("1 in 3+","US adults who usually sleep less than 7 hours","liu16"),("−55%","Smaller share of weight lost as fat when dieters slept 5.5 vs 8.5 hours","nedeltcheva10")]),
 "lifting":("Lifting: strength is a survival stat | Sun & Steak","Strength training and grip strength are linked to living longer. The research on lifting, longevity and protein, sourced.",
  "Lifting isn't vanity. Strength training and grip strength are tied to living longer, and the research on fueling it is solid.",
  [("10–17%","Lower risk of death and major diseases with muscle-strengthening activity","momma22"),("+16%","Higher death risk per 5 kg lower grip strength (PURE study)","leong15"),("49 trials","Protein boosted strength and fat-free mass gains from training","morton18")]),
 "sunlight-vitamin-d":("Sunlight & vitamin D: the real story | Sun & Steak","Sun exposure, vitamin D deficiency and what the vitamin D pill trials showed. The evidence on getting outside, sourced.",
  "The sun got a bad rap. Here's what the data say about sunlight, vitamin D and why the pills haven't lived up to the hype.",
  [("~2×","Death rate in sun avoiders vs the most sun-exposed, Swedish cohort","lindqvist14"),("41.6%","US adults deficient in vitamin D","forrest11"),("25,871","Adults in VITAL, where vitamin D pills didn't cut cancer or major heart events","manson19")]),
 "lab-tests":("Lab tests to ask your doctor about | Sun & Steak","The lab tests worth asking your doctor about: testosterone done right, apoB, Lp(a) and A1C, with what guidelines say. Sourced.",
  "Your annual checkup might be missing the tests that matter most. Here's what to ask about, and why. Always go over results with your doctor.",
  [("Once","Times to measure Lp(a) in adulthood, at minimum, per the EAS","kronenberg22"),("3 months","Average blood sugar window an A1C test captures","cdc_a1c"),("Morning","Fasting morning total testosterone is the right first test","bhasin18")]),
 "real-food":("Real food: eat like it matters | Sun & Steak","Ultra-processed food vs real food: the NIH trial, the 45-meta-analysis umbrella review and building plates around protein. Sourced.",
  "Real food beats engineered food. The best trial we have showed a 500-calorie-a-day difference, and the big reviews point the same way.",
  [("+508 kcal","Extra eaten per day on an ultra-processed diet in an NIH trial","hall19"),("32 of 45","Health outcomes directly associated with ultra-processed food","lane24"),("More fat loss","Higher-protein diets during calorie restriction preserve lean mass","leidy15")]),
}


# ------------------------------------------------------------------ RENDERING
def read_min(body): return max(2,round(len(_re.sub(r"<[^>]+>"," ",body).split())/200))
def head(sec,root,h1,dek,crumbs,meta):
    name=SEC[sec][1]
    m="".join(f"<span>{x}</span>" for x in meta)
    return (f'<header class="t-head bleed" style="{sv(sec)}">{img(SEC[sec][5],root,sizes="(max-width:700px) 360px, 1180px",lazy=False,cls="t-bg",w=1280)}'
            f'<div class="t-head-in"><p class="crumbs">{crumbs}</p><p class="t-kick">{_h.escape(name)}</p><h1>{h1}</h1><p class="t-dek">{dek}</p><p class="meta">{m}</p></div></header>')
def card(sec,href,title,blurb,root,meta="",go="Read it",cls=""):
    s=SEC[sec]
    return (f'<a class="s-card {cls}" style="{sv(sec)}" href="{href}" data-goatcounter-click="card-{sec}"><span class="s-img">{img(s[5],root,sizes="(max-width:700px) 92vw, 380px")}<span class="s-tag">{_h.escape(s[1])}</span></span>'
            f'<span class="s-body">{f"<span class=s-meta>{meta}</span>" if meta else ""}<strong>{title}</strong><span class="s-blurb">{blurb}</span><span class="s-go">{go} <span aria-hidden="true">→</span></span></span></a>')
def art_card(p,root,cls=""):
    a=ARTICLES[p]; return card(a["sec"],root+p,a["h1"],a["desc"],root,f'{read_min(a["body"])} min read · {len(cited(a["body"]))} sources',"Read it",cls)
def section_cards(root,pep_count):
    out=[]
    for s,n,tag,*_ in SECTIONS:
        if s=="peptides": out.append(card(s,root+"peptides/index.html",n,tag,root,f"{pep_count} guides","Explore"))
        else:
            k=len([p for p in ARTICLES if p.startswith(s+"/")]); out.append(card(s,hub_href(s,root),n,tag,root,"Live now · "+(f"{k} deep dive" if k==1 else f"{k} deep dives"),"Explore"))
    return "".join(out)
def reads(root,extra=""):
    return "".join(art_card(p,root) for p in ARTICLES)+extra
def facts_html(facts):
    return '<div class="facts">'+"".join(f'<div class="fact"><b>{_h.escape(n)}</b><p>{_h.escape(t)}</p><a href="{SRC[k][1]}" rel="noopener">{_h.escape(short(k))}</a></div>' for n,t,k in facts)+'</div>'

def hub_extra(sec):
    """Extra cross-links under a hub's own articles (Women's health points to existing guides framed for everyone)."""
    if sec!="womens-health": return ""
    cards=(card("peptides","../peptides/semaglutide.html","Semaglutide: the GLP-1 guide","FDA-approved GLP-1 medicine for type 2 diabetes and weight management: trial results, side effects and label facts, sourced.","../",meta="Peptide guide · GLP-1")
      +card("peptides","../peptides/tirzepatide.html","Tirzepatide: the GLP-1/GIP guide","FDA-approved weekly injection for type 2 diabetes and weight management: how it compares and what the trials showed.","../",meta="Peptide guide · GLP-1")
      +card("peptides","../glp1-comparison.html","GLP-1 comparison: semaglutide, tirzepatide and more","Side-by-side trial results, side effects and approval status for the GLP-1 drugs, from the sources.","../",meta="Comparison")
      +art_card("seed-oils/seed-oils-heart-health-evidence.html","../")+art_card("plastics/bpa-phthalates-microplastics.html","../"))
    return ('<div class="t-body"><h2>More for women, across the site</h2><p>These guides apply to everyone. We point out where the evidence covers women: GLP-1 medicines, seed oils and plastics, with the fine print.</p></div>'
            '<div class="bleed reveal"><div class="sec-grid reads">'+cards+'</div></div>')

NUMW={9:"Nine",10:"Ten",11:"Eleven",12:"Twelve"}
LLMS=[]; COUNTS={}; OGC={}
def add(pages,BASE,ORG,DISC):
    org={"@id":BASE+"/#org"}
    for sec,(title,desc,lead,facts) in HUBS.items():
        name=SEC[sec][1]; path=f"{sec}/index.html"; url=f"{BASE}/{sec}/"
        arts=[p for p in ARTICLES if p.startswith(sec+"/")]
        others="".join(card(s,(f"../{s}/index.html" if s!="peptides" else "../peptides/index.html"),n,tag,"../",go="Explore") for s,n,tag,*_ in SECTIONS if s!=sec)
        body=(head(sec,"../",_h.escape(name),_h.escape(lead),'<a href="../index.html">Home</a> / '+_h.escape(name),[f"{len(arts)} deep dive","Every claim sourced",f"Updated {DATE_H}"])
              +'<div class="bleed">'+chips("../",sec)+'</div>'
              +f'<div class="t-body"><h2>The fast facts</h2>{facts_html(facts)}<h2>Start here</h2></div>'
              +'<div class="bleed reveal"><div class="sec-grid reads">'+"".join(art_card(p,"../") for p in arts)+'</div></div>'+hub_extra(sec)
              +f'<div class="t-body">{DISC}</div>'
              +'<div class="bleed reveal"><div class="sec-head"><h2>Explore every section</h2></div><div class="sec-grid">'+others+'</div></div>')
        srcs=len({k for *_,k in facts})
        COUNTS[path]=srcs
        schema=[ORG,{"@type":"CollectionPage","name":title.split(" | ")[0],"description":desc,"url":url,"inLanguage":"en","image":f"{BASE}/img/ss/{SEC[sec][5]}-1280.webp","publisher":org,"hasPart":[{"@type":"Article","headline":ARTICLES[p]["h1"],"url":f"{BASE}/{p}"} for p in arts]},
                {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":name,"item":url}]}]
        assert len(title)<=60 and len(desc)<=155,(path,len(title),len(desc))
        pages[path]=(title,desc,body,schema); LLMS.append((title.split(" | ")[0],f"{sec}/index.html",desc))
        OGC[path]=dict(card=f"ss-{sec}",kicker=name,title=title.split(" | ")[0],sub=lead[:110].rsplit(" ",1)[0]+"…" if len(lead)>110 else lead,img=SEC[sec][5],c=SEC[sec][3],ct=SEC[sec][4])
    for p,a in ARTICLES.items():
        sec=a["sec"]; name=SEC[sec][1]; url=f"{BASE}/{p}"; srcs=cited(a["body"]); COUNTS[p]=len(srcs)
        refs="".join(f'<li><a href="{u}" rel="noopener">{_h.escape(next(v[0] for v in SRC.values() if v[1]==u))}</a></li>' for u in srcs)
        rel="".join(art_card(r,"../") for r in a["related"])
        body=(head(sec,"../",_h.escape(a["h1"]),_h.escape(a["dek"]),f'<a href="../index.html">Home</a> / <a href="index.html">{_h.escape(name)}</a>',[f"{read_min(a['body'])} min read",f"{len(srcs)} sources",f"Updated {DATE_H}"])
              +'<div class="bleed">'+chips("../",sec)+'</div>'
              +f'<article class="t-body prose">{a["body"]}<h2 id="sources">Sources</h2><ol class="src-list">{refs}</ol>{DISC}</article>'
              +f'<div class="bleed reveal related-reads"><div class="sec-head"><h2>Related reads</h2><a href="index.html">More {_h.escape(name)} →</a></div><div class="sec-grid reads">{rel}</div></div>')
        schema=[ORG,{"@type":"Article","headline":a["h1"],"description":a["desc"],"url":url,"mainEntityOfPage":url,"inLanguage":"en","image":f"{BASE}/img/ss/{SEC[sec][5]}-1280.webp","datePublished":DATE,"dateModified":DATE,"author":org,"publisher":org,"citation":srcs},
                {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":name,"item":f"{BASE}/{sec}/"},{"@type":"ListItem","position":3,"name":a["h1"],"item":url}]}]
        assert len(a["title"])<=60 and len(a["desc"])<=155,(p,len(a["title"]),len(a["desc"]))
        pages[p]=(a["title"],a["desc"],body,schema); LLMS.append((a["h1"],p,a["desc"]))
        OGC[p]=dict(card=f"ss-{sec}-{a['slug']}",kicker=name,title=a["h1"],sub=f"{read_min(a['body'])} min read · {len(srcs)} sources",img=SEC[sec][5],c=SEC[sec][3],ct=SEC[sec][4])

def write_og(P,OG_IMG):
    import json as _j
    (P/"og").mkdir(exist_ok=True); (P/"og"/"topic_cards.json").write_text(_j.dumps(OGC,ensure_ascii=False,indent=1))
    for p,c in OGC.items():
        if (P/"og"/f"{c['card']}.jpg").exists(): OG_IMG[p]=f"og/{c['card']}.jpg"
