"""Stufe-1-Screening (Studiendesign) und Vorklassifikation (Population/Outcome) der PubMed-Treffer.

python screen.py <treffer_roh.jsonl> <screening.jsonl>
Jeder Datensatz erhält: design, stage1 (in/out), stage1_reason, pop_tags, scope_hint.
Die endgültige Relevanzentscheidung (Stufe 2) erfolgt manuell und wird in screening_entscheidungen.json festgehalten.
"""
import json
import re
import sys

EXCL_PT = {"Letter": "Brief", "Comment": "Kommentar", "Editorial": "Editorial", "Published Erratum": "Erratum",
           "Retraction Notice": "Retraktionsnotiz", "Retracted Publication": "zurückgezogen",
           "Clinical Trial Protocol": "Studienprotokoll", "Case Reports": "Fallbericht", "Preprint": "Preprint (nicht begutachtet)",
           "News": "News", "Expression of Concern": "Expression of Concern"}


def design(r):
    pt, ti, ab = set(r["pubtypes"]), r["title"].lower(), r["abstract"].lower()
    if pt & {"Practice Guideline", "Guideline", "Consensus Statement"} or re.search(r"guideline|consensus|position statement", ti):
        return "Leitlinie/Konsens"
    if "umbrella review" in ti or "umbrella review" in ab[:400]:
        return "Umbrella-Review"
    if pt & {"Meta-Analysis", "Network Meta-Analysis"} or re.search(r"meta-?analys", ti):
        return "Metaanalyse"
    if "Systematic Review" in pt or "systematic review" in ti:
        return "Systematischer Review"
    if re.search(r"post[- ]hoc|secondary analysis|ancillary|exploratory analysis", ti + ab[:600]) and (
            "Randomized Controlled Trial" in pt or "randomi" in ab):
        return "RCT-Sekundäranalyse"
    if "Randomized Controlled Trial" in pt or re.search(r"\brandomi[sz]ed\b.*\btrial\b|placebo-controlled", ti):
        return "RCT"
    if re.search(r"cost-effective|economic evaluation|cost-utility|markov", ti + ab[:800]):
        return "Gesundheitsökonomie"
    if re.search(r"mendelian randomi", ti + ab[:600]):
        return "Mendelsche Randomisierung"
    if re.search(r"cohort|prospective|longitudinal|case-control|nested|registry|population-based|cross-sectional", ti + ab):
        return "Beobachtungsstudie"
    if "Review" in pt or re.search(r"\breview\b", ti):
        return "Narrativer Review"
    return "unklar"


POP = {
    "Kinder/Jugendliche": r"child|infant|adolescen|pediatric|paediatric|school|neonat|toddler",
    "Schwangerschaft/Stillzeit": r"pregnan|gestation|prenatal|antenatal|lactat|breastfeed|maternal|preeclampsia",
    "Ältere": r"older|elderly|aged 6|aged 7|nursing home|frail|postmenopausal|sarcopeni",
    "Prädiabetes/Diabetes": r"prediabet|diabet|glyc|insulin",
    "Adipositas": r"obes|overweight|bmi",
    "Dunkle Haut/Ethnie": r"black|african|dark skin|ethnic|pigment|south asian",
    "Frakturen/Stürze/Knochen": r"fractur|fall|bone mineral|osteopor|bmd",
    "Mortalität": r"mortalit|death",
    "Krebs": r"cancer|neoplas|tumou?r|carcinom",
    "Herz-Kreislauf": r"cardiovasc|hypertens|blood pressure|stroke|myocard|heart",
    "Infektionen/Atemwege": r"respirat|infect|covid|sars-cov|tubercul|influenza",
    "Autoimmun": r"autoimmun|multiple sclerosis|rheumat|lupus|thyroid|psoria",
    "Psyche/Kognition": r"depress|cognit|dementia|mental|anxiety|autis|adhd",
    "Testung/Screening": r"screening|testing|25\(oh\)d test|test utili|low-value|overuse",
    "Dosierung/Intervall": r"daily versus|weekly|monthly|bolus|dosing|dose-response|loading dose|intermittent",
    "Sicherheit": r"hypercalc|toxicit|kidney stone|nephrolith|adverse event|safety",
}
# Klar krankheitsspezifische Therapie-Populationen (außerhalb des Leitlinienrahmens "Prävention bei Gesunden")
THERAPY = (r"patients with|in patients|critically ill|intensive care|icu\b|hemodialysis|haemodialysis|chronic kidney|ckd|"
           r"cirrhosis|hepatitis|inflammatory bowel|crohn|ulcerative colitis|cystic fibrosis|hiv|sepsis|surgery|"
           r"postoperative|knee osteoarthritis|polycystic ovary|pcos|infertil|ivf|psoriasis|atopic dermatitis|"
           r"multiple sclerosis|parkinson|heart failure|covid-19 patients|hospitali[sz]ed|tuberculosis patients|"
           r"thalassemia|sickle cell|epilepsy|schizophren|autism|endometriosis|dysmenorrh|migraine|fibromyalgia|"
           r"periodontitis|alopecia|vitiligo|acne|asthma|copd|chronic obstructive|bariatric|transplant|cancer patients|"
           r"breast cancer patients|colorectal cancer patients|type 2 diabetes patients|patients with type 2 diabetes|"
           r"diabetic foot|diabetic nephropathy|gestational diabetes mellitus women|women with gestational diabetes|nafld|mafld|fatty liver|"
           r"irritable bowel|rheumatoid arthritis patients|lupus patients|chronic pain|low back pain|athlete|"
           r"exercise training|resistance training|military|soldier|in rats|mice|murine")


def classify(r):
    pt = set(r["pubtypes"])
    for p, why in EXCL_PT.items():
        if p in pt and not (pt & {"Randomized Controlled Trial", "Systematic Review", "Meta-Analysis"} and p in {"Comment"}):
            return "out", f"Publikationstyp: {why}"
    d = design(r)
    if not r["abstract"]:
        return "out", "kein Abstract"
    if d in {"Narrativer Review", "unklar"}:
        return "out", f"Design unter Beobachtungsstudien-Niveau ({d})"
    return "in", ""


if __name__ == "__main__":
    out = []
    for l in open(sys.argv[1], encoding="utf-8"):
        r = json.loads(l)
        r["design"] = design(r)
        r["stage1"], r["stage1_reason"] = classify(r)
        blob = (r["title"] + " " + r["abstract"]).lower()
        r["pop_tags"] = [k for k, rx in POP.items() if re.search(rx, blob)]
        m = re.search(THERAPY, (r["title"] + " " + r["abstract"][:700]).lower())
        r["scope_hint"] = f"Therapie-/Krankheitspopulation? ({m.group(0)})" if m else ""
        out.append(r)
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    from collections import Counter
    print("Stufe 1:", Counter(r["stage1"] for r in out))
    print("Ausschlussgründe:", Counter(r["stage1_reason"] for r in out if r["stage1"] == "out").most_common())
    ins = [r for r in out if r["stage1"] == "in"]
    print("Designs (in):", Counter(r["design"] for r in ins).most_common())
    print("davon Therapie-Hinweis:", sum(1 for r in ins if r["scope_hint"]))
