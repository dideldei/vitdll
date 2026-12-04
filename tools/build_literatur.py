"""Erzeugt das Literaturverzeichnis aller im Leitlinienentwurf zitierten PMIDs.

python build_literatur.py <projektordner>  -> 04-leitlinie/literaturverzeichnis.md
Metadaten aus den Recherche-Dateien; fehlende PMIDs werden über PubMed (E-Utilities) nachgeladen.
Die COI-Einstufung wird aus den drei COI-Registern übernommen, damit sie im Verzeichnis sichtbar bleibt.
"""
import json
import re
import sys
from pathlib import Path


def lies_jsonl(p):
    """Liest p oder, falls komprimiert archiviert, p + '.gz'. Bricht ab, wenn beides fehlt."""
    import gzip
    if p.exists():
        return p.read_text(encoding="utf-8")
    gz = p.with_name(p.name + ".gz")
    if gz.exists():
        return gzip.open(gz, "rt", encoding="utf-8").read()
    sys.exit(f"FEHLT: {p} (auch nicht als .gz)")

root = Path(sys.argv[1])
sys.path.insert(0, str(root / "tools"))
txt = (root / "04-leitlinie/leitlinie_entwurf.md").read_text(encoding="utf-8")

# PMIDs: 7-8 Ziffern ohne Tausenderpunkt; Reihenfolge des ersten Auftretens
order = []
for m in re.finditer(r"(?<![\d.,])(\d{7,8})(?![\d.,]\d)", txt):
    p = m.group(1)
    if p not in order:
        order.append(p)

meta = {}
for f in ["02-recherche/treffer_roh.jsonl", "02-recherche/treffer_indikationen_roh.jsonl",
          "02-recherche/treffer_ergaenzend.jsonl", "07-testindikation/treffer.jsonl",
          "03-evidenz/coi_register.jsonl", "03-evidenz/indikationen/coi_register.jsonl",
          "03-evidenz/ergaenzend/coi_register.jsonl"]:
    p = root / f
    for l in lies_jsonl(p).split(chr(10)):
        try:
            d = json.loads(l)
        except json.JSONDecodeError:
            continue
        pm = str(d.get("pmid"))
        if pm in order:
            cur = meta.setdefault(pm, {})
            for k, v in d.items():
                if v and not cur.get(k):
                    cur[k] = v

missing = [p for p in order if not meta.get(p, {}).get("title")]
if missing:
    import pubmed
    for d in pubmed.efetch(missing):
        meta.setdefault(str(d["pmid"]), {}).update({k: v for k, v in d.items() if v})

coi = {}
for f in ["03-evidenz/coi_register.jsonl", "03-evidenz/indikationen/coi_register.jsonl",
          "03-evidenz/ergaenzend/coi_register.jsonl"]:
    for l in (root / f).read_text(encoding="utf-8").split(chr(10)):
        if l.strip():
            d = json.loads(l)
            coi.setdefault(str(d["pmid"]), d.get("coi_einstufung"))


def authors(a):
    a = a or []
    etal = "et al." in a or len([x for x in a if x != "et al."]) > 3
    a = [x for x in a if x != "et al."]
    if not a:
        return "o. A"
    return ", ".join(a[:3]) + (" et al" if etal else "")


out = ["# Literaturverzeichnis", "",
       "Alle im Leitlinientext zitierten Publikationen in der Reihenfolge ihres ersten Auftretens. "
       "Im Text wird mit der PubMed-ID (PMID) zitiert. Die Spalte COI nennt die Einstufung aus den "
       "COI-Registern (hoch, moderat, gering, keine, unklar); „–“ heißt: nicht im Register "
       "(z. B. Leitlinien, ältere Grundlagenarbeiten).", "",
       "| # | PMID | Quelle | COI |", "| --- | --- | --- | --- |"]
nf = []
for i, p in enumerate(order, 1):
    d = meta.get(p, {})
    if not d.get("title"):
        nf.append(p)
        out.append(f"| {i} | {p} | *Metadaten nicht abrufbar, PMID prüfen* | – |")
        continue
    t = d["title"].rstrip(".")
    doi = f" doi:{d['doi']}" if d.get("doi") else ""
    src = f"{authors(d.get('authors'))}. {t}. *{d.get('journal', '')}* {d.get('year', '')}.{doi}"
    src = src.replace("|", "/")
    out.append(f"| {i} | [{p}](https://pubmed.ncbi.nlm.nih.gov/{p}/) | {src} | {coi.get(p) or '–'} |")
out += ["", f"*{len(order)} Publikationen; automatisch erzeugt mit `tools/build_literatur.py`.*"]
(root / "04-leitlinie/literaturverzeichnis.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(order), "PMIDs; ohne Metadaten:", nf)
