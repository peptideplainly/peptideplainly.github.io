"""New guides added Oct 2026. Every number comes from an FDA label (DailyMed), a cited PubMed abstract, or a named official source."""
from extras import L, pm, PRESC, RQHTML, WHYCONF
FOU,EGW,EGS,VYL="8ac446c5-feba-474f-a103-23facb9b5c62","839334d3-8c1d-4c26-9036-2ab524a6ea75","3d783378-b02d-4f19-99dd-0fc91a042224","f1d0c1b5-2f39-4bad-a6a4-0066e3ad5dcf"
WADA='<a href="https://www.wada-ama.org/sites/default/files/2025-09/2026list_en_final_clean_september_2025.pdf" rel="noopener">2026 WADA Prohibited List</a>'
CAT2='<a href="https://www.fda.gov/drugs/human-drug-compounding/certain-bulk-drug-substances-use-compounding-may-present-significant-safety-risks" rel="noopener">FDA compounding safety-risk list</a>'
PCAC='<a href="https://www.fda.gov/media/193342/download" rel="noopener">FDA advisory committee materials</a>'
PCACTXT=f'It was on FDA\'s category 2 ("significant safety risks") compounding list until April 22, 2026. That is not an approval. In July 2026 FDA\'s compounding advisory committee narrowly voted to recommend it for the 503A bulks list, against the written advice of FDA staff ({PCAC}). The vote is non-binding. It is now named in Appendix A of the Oct 30, 2026 HHS 503A peptide policy (91 FR 68526; <a href="https://www.hhs.gov/sites/default/files/hhs-503a-peptide-enforcement-discretion-policy-appendix-b.pdf">HHS policy</a>), an interim, non-binding enforcement-discretion policy; it has not been added to the 503A bulks list.'

PEP2={
"retatrutide":("Retatrutide","What is retatrutide? Plain-English guide to Lilly's triple-agonist weight-loss shot: Phase 3 TRIUMPH results, approval status (not approved), and why 'research' vials are a gamble.",
"Retatrutide is an experimental weekly injection from Eli Lilly. It hits three hormone receptors at once: GIP, GLP-1, and glucagon. That's one more than tirzepatide.",
'<strong>Not FDA-approved.</strong> It is investigational. Lilly reported five positive Phase 3 trials and says it plans to submit for U.S. approval in the first quarter of 2027 (<a href="https://www.prnewswire.com/news-releases/lillys-triple-agonist-retatrutide-successful-in-two-additional-phase-3-obesity-trials-delivering-significant-improvements-in-weight-and-a1c-302832674.html" rel="noopener">Lilly, July 2026</a>). Nothing sold online today is the Lilly product. "Research" vials are unregulated.',
f'''<li><strong>TRIUMPH-1</strong> ({pm(42814954,"NEJM, 2026")}): 2,339 adults with obesity, no diabetes, 80 weeks. Average weight change was −17.6% (lowest dose), −23.7% (middle dose) and −25.0% (highest dose) vs −3.9% on placebo. It also cut knee-arthritis pain and sleep-apnea events. Side effects were mostly gastrointestinal.</li>
<li><strong>Phase 2</strong> ({pm(37366315,"NEJM, 2023")}): 338 adults. At 48 weeks the highest-dose group averaged −24.2% vs −2.1% on placebo. Heart rate went up with dose, peaked at 24 weeks, then eased.</li>
<li><strong>TRIUMPH-2</strong> (<a href="https://www.thelancet.com/journals/lancet/article/PIIS0140-6736(26)01861-1/" rel="noopener">Lancet, 2026</a>): 1,152 adults with obesity and type 2 diabetes. Lilly reported up to −20.8% average weight loss at 80 weeks.</li>''',
["<strong>Myth: \"research retatrutide is the same drug.\"</strong> The trials used Lilly's product under strict quality control. Gray-market vials have no such check.","<strong>Myth: \"it's basically approved.\"</strong> Strong trial results are not approval. FDA hasn't reviewed it yet.","<strong>Myth: \"more receptors means no downsides.\"</strong> Trials saw GI effects and dose-related heart-rate increases."]),
"orforglipron":("Orforglipron (Foundayo)","What is orforglipron (Foundayo)? Plain-English guide to Lilly's daily GLP-1 weight-loss pill: trial results, and how it differs from Wegovy pills.",
"Orforglipron is a once-daily GLP-1 pill from Eli Lilly, sold as Foundayo. Strictly speaking it isn't a peptide. It's a small molecule that acts on the same GLP-1 receptor as semaglutide. We cover it because it's one of the most-asked-about weight-loss drugs of 2026.",
f'<strong>FDA-approved</strong> on April 1, 2026, for weight reduction and long-term maintenance in adults with obesity, or with overweight plus at least one weight-related condition (<a href="https://www.fda.gov/news-events/press-announcements/fda-approves-first-new-molecular-entity-under-national-priority-voucher-program" rel="noopener">FDA announcement</a>). Prescription only. The label says not to combine it with another GLP-1 drug.',
f'''<li><strong>ATTAIN-1</strong> ({pm(40960239,"NEJM, 2025")}): 3,127 adults with obesity, no diabetes, 72 weeks. Average weight change was −7.5% to −11.2% depending on dose, vs −2.1% on placebo. 5.3–10.3% stopped because of side effects (vs 2.7% on placebo). GI effects were most common.</li>
<li>Trial dose levels don't match the tablet strengths on the U.S. label. Go by the label and your prescriber, not trial numbers.</li>''',
["<strong>Myth: \"a pill works the same as the shots.\"</strong> Average weight loss in ATTAIN-1 was lower than in the big semaglutide and tirzepatide injection trials. Different trials, so not a direct comparison.","<strong>Myth: \"no food rules.\"</strong> Actually true here: the label says with or without food. That's a real difference from oral semaglutide."]),
"tesamorelin":("Tesamorelin (Egrifta)","What is tesamorelin (Egrifta)? Plain-English guide: what it's FDA-approved for (HIV belly fat), label dosing, the evidence, and why off-label fat-loss use is a different story.",
"Tesamorelin is a lab-made version of growth-hormone-releasing hormone (GHRH). It nudges your pituitary gland to release more of your own growth hormone. It's sold as Egrifta.",
'<strong>FDA-approved</strong> (first approved 2010), but only for one thing: reducing excess belly fat in adults with HIV who have lipodystrophy. The label says it is <strong>not</strong> indicated for weight-loss management and that long-term heart safety hasn\'t been established (' + L(EGW,"Egrifta WR label") + '). Using it for anything else is off-label. It is banned in sport under S2 of the ' + WADA + '.',
f'''<li><strong>Pivotal trial</strong> ({pm(18057338,"NEJM, 2007")}): 412 people with HIV and belly-fat buildup, 26 weeks. Visceral (deep belly) fat fell 15.2% on tesamorelin and rose 5.0% on placebo. Triglycerides improved. IGF-1 rose 81%. More people on tesamorelin dropped out due to side effects.</li>
<li>Follow-up work suggests it also changes fat quality and muscle fat ({pm(31237318,"2019")}, {pm(33756511,"2021")}), again in people with HIV.</li>''',
["<strong>Myth: \"it's a weight-loss drug.\"</strong> The label literally says it's weight neutral and not for weight loss. It targets deep belly fat in one approved group.","<strong>Myth: \"approved means approved for me.\"</strong> Approval covers HIV-associated lipodystrophy only."]),
"cjc-1295-ipamorelin":("CJC-1295 & ipamorelin","CJC-1295 and ipamorelin explained plainly: what the 'GH stack' is, the thin human evidence, FDA and WADA status, and why dosing numbers online conflict.",
"CJC-1295 is a long-acting version of growth-hormone-releasing hormone. Ipamorelin mimics ghrelin, a hunger hormone that also triggers growth-hormone release. Online they're usually sold and talked about as a pair.",
f'<strong>Neither is FDA-approved</strong> for any use. Both are on the {CAT2}: FDA flagged immunogenicity and impurity concerns, and says it has seen serious adverse events with CJC-1295, including increased heart rate and a whole-body flushing (vasodilatory) reaction. Unlike BPC-157, these were not among the peptides pulled off that list in April 2026. Both are banned at all times in sport under S2.2.4 of the {WADA}.',
f'''<li><strong>CJC-1295</strong> ({pm(16352683,"J Clin Endocrinol Metab, 2006")}): small placebo-controlled studies in healthy adults. One shot raised growth hormone 2–10× for 6+ days and IGF-1 1.5–3× for 9–11 days. These measured hormone levels, not muscle, fat or recovery.</li>
<li><strong>Ipamorelin</strong> ({pm(25331030,"Int J Colorectal Dis, 2014")}): a 114-patient trial after bowel surgery, given by IV in hospital. It was well tolerated but did <em>not</em> beat placebo on recovery of gut function.</li>
<li><strong>The combo:</strong> we found no published human trial of CJC-1295 plus ipamorelin together.</li>''',
["<strong>Myth: \"it's natural, it just boosts your own GH.\"</strong> Raising GH and IGF-1 is the effect, and FDA has flagged real safety signals. Natural pathway isn't the same as safe.","<strong>Myth: \"the stack is proven.\"</strong> There is no human trial of the combination."]),
"mots-c":("MOTS-c","What is MOTS-c? Plain-English guide to the 'exercise mimetic' mitochondrial peptide: what it is, zero published human treatment trials, FDA and WADA status.",
"MOTS-c is a short peptide your mitochondria make. Mitochondria are the energy factories in your cells. In mice, MOTS-c affects how the body handles sugar and fat, which is why it gets called an \"exercise in a vial.\"",
f'<strong>Not FDA-approved.</strong> {PCACTXT} It is banned at all times in sport: the {WADA} names MOTS-c under S4 (metabolic modulators).',
f'''<li><strong>No published human treatment trials</strong> that we could find in PubMed as of October 2026. A Phase 2a trial in prediabetes is registered (<a href="https://clinicaltrials.gov/study/NCT07505745" rel="noopener">NCT07505745</a>) but has no results.</li>
<li><strong>What human data exists is observational.</strong> One 2026 study found people with obesity had <em>higher</em> blood MOTS-c than lean people, and levels didn't change after bariatric surgery ({pm(41551324,"J Clin Transl Endocrinol")}). That's measuring it, not giving it.</li>
<li>Most claims come from lab and mouse studies, for example its immune effects ({pm(42611943,"eLife, 2026")}).</li>''',
["<strong>Myth: \"exercise in a vial.\"</strong> That's a mouse finding. Nobody has shown it in people.","<strong>Myth: \"the FDA panel approved it.\"</strong> An advisory panel recommended a compounding list, narrowly. That isn't drug approval, and FDA hasn't acted yet."]),
"semax":("Semax","What is Semax? Plain-English guide to the nasal 'nootropic' peptide: Russian stroke research, what the evidence really shows, and FDA status.",
"Semax is a lab-made peptide based on a piece of ACTH, a stress hormone, with three extra amino acids added for stability. It's usually used as a nasal spray and marketed online for focus and memory. Most research on it comes from Russia.",
f'<strong>Not FDA-approved.</strong> {PCACTXT}',
f'''<li><strong>Stroke rehab study</strong> ({pm(29798983,"Russian journal, 2018")}): 110 stroke patients, split by whether they got Semax. The Semax groups had higher BDNF (a brain growth factor) and better daily-function scores. It wasn't described as randomized or blinded.</li>
<li><strong>Lab and animal studies</strong> dominate, mostly on gene activity in rat brains after stroke ({pm(32580520,"2020")}, {pm(39767736,"2024")}).</li>
<li>We found no large Western randomized trials of Semax for focus or memory in healthy people.</li>''',
["<strong>Myth: \"proven nootropic.\"</strong> The human data is mainly in stroke patients, not healthy people chasing focus.","<strong>Myth: \"nasal spray means low risk.\"</strong> FDA said it has little or no safety data for the routes people use."]),
"pt-141":("PT-141 (bremelanotide, Vyleesi)","What is PT-141 (bremelanotide, Vyleesi)? Plain-English guide: FDA label use, trial results, side effects, and how 'research PT-141' differs.",
"PT-141 is the old research code for bremelanotide. It acts on melanocortin receptors in the brain, which are involved in sexual desire. The approved product is Vyleesi, an autoinjector.",
f'<strong>FDA-approved</strong> (2019) as Vyleesi, only for premenopausal women with acquired, generalized low sexual desire (HSDD) that causes distress and isn\'t due to another condition, relationship problems, or a medicine. The label says it is <strong>not</strong> for postmenopausal women, men, or to enhance sexual performance ({L(VYL,"Vyleesi label")}). "PT-141" vials sold for research are not Vyleesi.',
f'''<li><strong>RECONNECT trials</strong> ({pm(31599840,"Obstet Gynecol, 2019")}): two 24-week randomized trials, 1,267 premenopausal women. Desire and distress scores improved modestly but significantly vs placebo. Nausea, flushing and headache hit 10%+ of users.</li>
<li><strong>Long-term extension</strong> ({pm(31599847,"Obstet Gynecol, 2019")}): open-label follow-up of the same program.</li>''',
["<strong>Myth: \"it's Viagra for everyone.\"</strong> It's approved for one group: premenopausal women with HSDD. It works on desire in the brain, not blood flow.","<strong>Myth: \"research PT-141 is the same.\"</strong> Only Vyleesi is made and checked to FDA standards."]),
}
X2={
"retatrutide":dict(badge=("research","Investigational: not approved; only available in Lilly clinical trials"),
 h1="Retatrutide: Phase 3 results, approval status & what 'research' vials really are",
 quick=["<strong>What it is:</strong> an experimental weekly shot hitting GIP, GLP-1 and glucagon receptors.","<strong>Status:</strong> investigational. Not approved by any regulator and only available in Lilly clinical trials (per Lilly). Lilly plans to file in Q1 2027.","<strong>Evidence:</strong> strong trial data. TRIUMPH-1 showed about −24% to −25% average weight at 80 weeks on the top doses.","<strong>Dosage:</strong> no approved human dose exists. We list only what trials used.","<strong>Bottom line:</strong> real results, not available legitimately yet."],
 dosing='<h2 id="dosing">Dosing</h2><p>Dosing is a decision for you and your clinician. We don\'t list amounts.</p>',
 faq=[("Is retatrutide FDA-approved?","No. As of October 2026 it is investigational. Lilly says it plans to submit an application to the FDA in the first quarter of 2027."),
 ("How much weight do people lose on retatrutide?","In the TRIUMPH-1 trial, average weight change at 80 weeks was −23.7% on the middle dose and −25.0% on the highest dose, vs −3.9% on placebo."),
 ("Is retatrutide stronger than tirzepatide?","Its trial results are larger on average, but there's no published head-to-head trial, so we can't say for sure."),
 ("Can I buy real retatrutide?","Not legitimately. The only real retatrutide is Lilly's product in clinical trials. Online 'research' vials are unregulated."),
 ("What are retatrutide's side effects?","In trials, mostly gastrointestinal effects like nausea. The Phase 2 trial also saw dose-related heart-rate increases.")]),
"orforglipron":dict(badge=("approved","FDA-approved"),
 h1="Orforglipron (Foundayo): dose schedule, how to take it & trial results",
 quick=["<strong>What it is:</strong> a once-daily GLP-1 pill (small molecule, not technically a peptide).","<strong>Status:</strong> FDA-approved April 2026, prescription only, for weight management.","<strong>How it's taken:</strong> one tablet a day, with or without food, swallowed whole.","<strong>Evidence:</strong> strong. A 3,127-person Phase 3 trial.","<strong>Most common side effects:</strong> nausea, constipation, diarrhea, vomiting and other GI effects."],
 dosing='<h2 id="dosing">Dosing</h2><p>Dosing is a decision for you and your clinician. We don\'t list amounts.</p>',
 faq=[("Is orforglipron FDA-approved?","Yes. FDA approved it as Foundayo on April 1, 2026, for weight reduction and maintenance in certain adults."),
 ("Do you take Foundayo with food?","The label says with or without food, once daily, swallowed whole."),
 ("What is the Foundayo dose schedule?","Dosing is a decision for you and your clinician. We don\'t list amounts."),
 ("Is orforglipron a peptide?","No. It's a small-molecule drug that acts on the GLP-1 receptor, the same target as semaglutide."),
 ("How much weight do people lose on orforglipron?","In ATTAIN-1, average weight change at 72 weeks was −7.5% to −11.2% depending on dose, vs −2.1% on placebo.")]),
"tesamorelin":dict(badge=("approved","FDA-approved (as Egrifta)"),
 h1="Tesamorelin (Egrifta): what it's approved for, label dosing & evidence",
 quick=["<strong>What it is:</strong> a GHRH analog that raises your own growth hormone.","<strong>Status:</strong> FDA-approved for excess belly fat in adults with HIV lipodystrophy. Everything else is off-label.","<strong>How it's taken:</strong> a daily injection under the skin of the belly.","<strong>Evidence:</strong> solid in its approved group (412-person RCT). Little for other uses.","<strong>For athletes:</strong> banned by WADA."],
 dosing='<h2 id="dosing">Dosing</h2><p>Dosing is a decision for you and your clinician. We don\'t list amounts.</p>',
 faq=[("Is tesamorelin FDA-approved?","Yes, as Egrifta, but only to reduce excess abdominal fat in adults with HIV who have lipodystrophy."),
 ("Is tesamorelin for weight loss?","No. The FDA label says it isn't indicated for weight-loss management and has a weight-neutral effect."),
 ("What is the tesamorelin dose?","Dosing is a decision for you and your clinician. We don\'t list amounts."),
 ("Is tesamorelin banned in sports?","Yes. The 2026 WADA Prohibited List names tesamorelin under S2 growth hormone releasing factors.")]),
"cjc-1295-ipamorelin":dict(badge=("research","Research purposes only"),
 h1="CJC-1295 & ipamorelin: the 'GH stack', evidence & dosage questions",
 quick=["<strong>What they are:</strong> two lab-made peptides that push the body to release growth hormone.","<strong>Status:</strong> research purposes only. Not FDA-approved, on FDA's compounding safety-risk list, banned by WADA.","<strong>Human evidence:</strong> hormone-level studies for CJC-1295. A negative surgery trial for ipamorelin. None for the combo.","<strong>Dosage:</strong> no established human dose.","<strong>Bottom line:</strong> popular, thinly studied."],
 dosing='<h2 id="dosing">Dosing</h2><p>Dosing is a decision for you and your clinician. We don\'t list amounts.</p>',
 faq=[("What is the CJC-1295 ipamorelin dosage?","There is no established human dose for either, and no human trial of the combination. Talk to a licensed clinician."),
 ("Is CJC-1295 FDA-approved?","No. FDA lists it among compounding substances that may present significant safety risks, citing serious adverse events like increased heart rate."),
 ("Does ipamorelin work?","Its one larger human trial, after bowel surgery, found it well tolerated but no better than placebo on its main goal."),
 ("Are CJC-1295 and ipamorelin banned in sport?","Yes. Both are named under S2.2.4 of the 2026 WADA Prohibited List, banned at all times.")]),
"mots-c":dict(badge=("research","Research purposes only"),
 h1="MOTS-c: the mitochondrial 'exercise' peptide, evidence & dosage questions",
 quick=["<strong>What it is:</strong> a small peptide made by your mitochondria.","<strong>Status:</strong> research purposes only. Not FDA-approved. Banned by WADA.","<strong>Human evidence:</strong> no published treatment trials. One Phase 2a trial is registered.","<strong>Dosage:</strong> no established human dose.","<strong>Bottom line:</strong> early science, heavy hype."],
 dosing='<h2 id="dosing">Dosing</h2><p>Dosing is a decision for you and your clinician. We don\'t list amounts.</p>',
 faq=[("What is the MOTS-c dosage?","There's no established human dose. We found no published human treatment trials."),
 ("Is MOTS-c FDA-approved?","No. An FDA advisory panel narrowly recommended it for a compounding list in July 2026, but that's non-binding and isn't drug approval."),
 ("Is MOTS-c banned for athletes?","Yes. The 2026 WADA Prohibited List names MOTS-c under S4 metabolic modulators."),
 ("Does MOTS-c work like exercise?","That idea comes from mouse studies. It hasn't been shown in people.")]),
"semax":dict(badge=("research","Research purposes only"),
 h1="Semax: the nasal 'nootropic' peptide, evidence & dosage questions",
 quick=["<strong>What it is:</strong> a modified piece of the hormone ACTH, usually a nasal spray.","<strong>Status:</strong> research purposes only. Not FDA-approved.","<strong>Human evidence:</strong> small, mostly Russian studies in stroke patients.","<strong>Dosage:</strong> no established human dose for cognitive use.","<strong>Bottom line:</strong> not a proven brain booster."],
 dosing='<h2 id="dosing">Dosing</h2><p>Dosing is a decision for you and your clinician. We don\'t list amounts.</p>',
 faq=[("What is the Semax dosage?","There's no FDA-established human dose. The main human study gave it to stroke patients in rehab, which doesn't translate to healthy people."),
 ("Is Semax FDA-approved?","No. An FDA advisory panel narrowly recommended it for a compounding list in July 2026, but FDA hasn't acted and it isn't an approved drug."),
 ("Does Semax improve focus?","We found no large randomized trials in healthy people showing that.")]),
"pt-141":dict(badge=("approved","FDA-approved (as Vyleesi)"),
 h1="PT-141 (bremelanotide, Vyleesi): label use, dosing & evidence",
 quick=["<strong>What it is:</strong> a melanocortin-receptor drug that acts on desire in the brain.","<strong>Status:</strong> FDA-approved as Vyleesi for premenopausal women with HSDD. Not for men or postmenopausal women.","<strong>How it's taken:</strong> an as-needed autoinjector, at least 45 minutes before sex.","<strong>Evidence:</strong> two Phase 3 RCTs with 1,267 women. Modest effects.","<strong>Most common side effects:</strong> nausea, flushing, injection-site reactions, headache, vomiting."],
 dosing='<h2 id="dosing">Dosing</h2><p>Dosing is a decision for you and your clinician. We don\'t list amounts.</p>',
 faq=[("Is PT-141 FDA-approved?","Bremelanotide, the drug called PT-141 in research, is FDA-approved as Vyleesi for premenopausal women with acquired, generalized HSDD."),
 ("When do you take Vyleesi?","The label says at least 45 minutes before expected sexual activity, as needed, no more than once in 24 hours."),
 ("How many times a month can you use Vyleesi?","The label says more than 8 doses per month is not recommended."),
 ("Is PT-141 approved for men?","No. The Vyleesi label says it isn't indicated for men or to enhance sexual performance.")]),
}
