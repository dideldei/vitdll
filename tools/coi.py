"""COI-Register für eingeschlossene Publikationen.

python coi.py <screening.jsonl> <screening_entscheidungen.json> <out_dir>
Erzeugt coi_register.jsonl und coi_register.md mit vollständigem Originaltext der COI-Erklärung,
Förderern und einer regelbasierten Einstufung, die manuell überprüft werden muss.

Einstufung (angelehnt an AWMF-Regel zum Umgang mit Interessenkonflikten):
  hoch    – Förderung/Honorare/Anstellung durch Hersteller von Vitamin-D-Präparaten oder 25(OH)D-Testanbietern
            (thematisch direkt relevant)
  moderat – Beziehungen zu anderer Industrie im Themenumfeld (Osteoporose-, Endokrinologie-, Nutrition-Pharma)
  gering  – nur Beziehungen ohne Themenbezug ("unrelated"), öffentliche Förderung
  keine   – explizit keine Interessenkonflikte erklärt
  unklar  – keine COI-Angabe in PubMed; Volltextprüfung erforderlich
"""
import json
import re
import sys
from pathlib import Path

VITD_INDUSTRY = (r"pharma nord|dsm|abiogen|thornton|cytoplan|hyphens|synergy biologics|betteryou|bio-tech pharmacal|"
                 r"pharmavite|syndermix|vitamax|gsk consumer|polpharma|medana|quest diagnostics|nestec|nestl[eé]|"
                 r"fischer family|aim foundation|faes|vitamin d council|merck consumer|dr\.? loges|hermes arzneimittel|"
                 r"mylan|viatris|besins|streuli|dnp\b")
OTHER_INDUSTRY = (r"amgen|ucb|lilly|pfizer|sanofi|roche|novartis|alexion|kyowa|ascendis|theramex|takeda|radius|"
                  r"novo nordisk|astrazeneca|astra zeneca|gsk|glaxo|danone|abbott|nutricia|mead johnson|celltrion|"
                  r"amolyt|blueprint|mereo|galapagos|alfasigma|medac|nordic|abbvie|expanscience|aptissen|thermofisher|"
                  r"alk|stallergenes|bracco|centro diagnostico|osteoporosis research|frax")
NONE = (r"no (known )?(competing|conflict)|declare(s|d)? no|none declared|nothing to disclose|no relevant (financial|conflict)|"
        r"^none\.?$|conflict of interest none|keine|absence of any commercial|have no conflicts|no potential conflict|"
        r"no financial relationships|there are no conflicts|report no conflict|have no relevant")


def classify(r):
    blob = (r["coi"] + " " + " ".join(r["grants"])).lower()
    hits_v = sorted(set(m.group(0) for m in re.finditer(VITD_INDUSTRY, blob)))
    hits_o = sorted(set(m.group(0) for m in re.finditer(OTHER_INDUSTRY, blob)))
    if hits_v:
        return "hoch", hits_v + hits_o
    if hits_o:
        unrelated = re.search(r"unrelated|outside (the )?(submitted|current|present) work|not related", blob)
        return ("gering" if unrelated else "moderat"), hits_o
    if not r["coi"].strip():
        return "unklar", []
    if re.search(NONE, r["coi"].lower()):
        return "keine", []
    return "gering", []


if __name__ == "__main__":
    recs = {json.loads(l)["pmid"]: json.loads(l) for l in open(sys.argv[1], encoding="utf-8")}
    dec = json.load(open(sys.argv[2], encoding="utf-8"))["einschluss"]
    out = Path(sys.argv[3])
    manual = json.load(open(out / "coi_wuerdigung.json", encoding="utf-8")) if (out / "coi_wuerdigung.json").exists() else {}
    pmc = json.load(open(out / "coi_volltext_pmc.json", encoding="utf-8")) if (out / "coi_volltext_pmc.json").exists() else {}
    rows = []
    for pmid, qs in dec.items():
        r = dict(recs[pmid])
        m = manual.get(pmid, {})
        if not r["coi"] and pmc.get(pmid, {}).get("coi_volltext"):
            r["coi"] = "[aus PMC-Volltext] " + pmc[pmid]["coi_volltext"]
        if not r["coi"] and m.get("coi_volltext"):
            r["coi"] = "[aus Verlags-Volltext] " + m["coi_volltext"]
        lvl, hits = classify(r)
        rows.append({"pmid": pmid, "fragen": qs, "design": r["design"], "year": r["year"], "journal": r["journal"],
                     "title": r["title"], "authors": r["authors"], "doi": r["doi"], "coi_einstufung_auto": lvl,
                     "coi_einstufung": m.get("final", lvl), "coi_wuerdigung": m.get("wuerdigung", ""),
                     "coi_treffer": hits, "coi_text": r["coi"], "foerderer": r["grants"]})
    order = {"hoch": 0, "moderat": 1, "unklar": 2, "gering": 3, "keine": 4}
    rows.sort(key=lambda x: (order[x["coi_einstufung"]], x["fragen"][0], x["pmid"]))
    with open(out / "coi_register.jsonl", "w", encoding="utf-8") as f:
        for x in rows:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    from collections import Counter
    c = Counter(x["coi_einstufung"] for x in rows)
    md = ["# COI-Register der eingeschlossenen Evidenz", "",
          "Erzeugt aus PubMed `CoiStatement` und `GrantList` (vollständiger Originaltext), bei fehlender Angabe ergänzt aus dem PMC-Volltext. "
          "Die automatische Einstufung wurde für alle Treffer mit Industriebezug manuell geprüft (`coi_wuerdigung.json`). "
          "**Die Leitliniengruppe muss die Einstufung bestätigen.**", "",
          "| Einstufung | Anzahl |", "| --- | --- |"] + [f"| {k} | {c.get(k, 0)} |" for k in order] + [
          "", "**Kriterien:** hoch = Beziehungen zu Herstellern von Vitamin-D-Präparaten oder 25(OH)D-Testanbietern; "
          "moderat = andere themennahe Industrie ohne Hinweis auf fehlenden Bezug; gering = nur themenfremde Beziehungen oder öffentliche Förderung; "
          "keine = ausdrücklich keine; unklar = keine Angabe in PubMed (Volltext prüfen).", ""]
    for x in rows:
        md += [f"## PMID {x['pmid']} – COI: **{x['coi_einstufung']}**"
               + (f" (automatisch: {x['coi_einstufung_auto']})" if x["coi_einstufung"] != x["coi_einstufung_auto"] else ""), "",
               f"- **Titel:** {x['title']}",
               f"- **Autoren:** {', '.join(x['authors'])} · {x['journal']} {x['year']} · DOI: {x['doi']}",
               f"- **Design / Fragen:** {x['design']} / {', '.join(x['fragen'])}",
               f"- **Treffer (Industrie):** {', '.join(x['coi_treffer']) or '–'}",
               f"- **Förderer (PubMed):** {'; '.join(x['foerderer']) or '–'}",
               f"- **Würdigung:** {x['coi_wuerdigung'] or '–'}",
               f"- **COI-Erklärung (Original):**", "",
               "> " + (x["coi_text"].replace("\n", " ") or "_keine Angabe in PubMed – Volltextprüfung erforderlich_"), ""]
    (out / "coi_register.md").write_text("\n".join(md), encoding="utf-8")
    print(c)
