"""Mechanische Qualitätskontrolle des Leitlinienentwurfs.

python qk_mechanisch.py <projektordner>  -> 09-veroeffentlichung/qk/qk_mechanisch.md
Prüft: Empfehlungs-IDs (definiert/referenziert), Grad-Symbol-Verb-Konsistenz,
Kapitel- und Tabellenverweise, PMIDs gegen Recherchebestand, Markdown-Links,
interne Artefakte (Pfade, Dateinamen), Abkürzungskandidaten.
"""
import json
import re
import sys
from collections import Counter, defaultdict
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
src = root / "04-leitlinie/leitlinie_entwurf.md"
txt = src.read_text(encoding="utf-8")
lines = txt.splitlines()
out = ["# QK mechanisch: Leitlinienentwurf (Fassung 1.1)", ""]


def sec(t):
    out.extend(["", f"## {t}", ""])


# 1 Empfehlungen
defs = {}
for i, l in enumerate(lines, 1):
    m = re.match(r"^> \*\*(E\d+[ab]?) ([⇑⇓⇔]+) \(([AB0])\)\*\*", l)
    if m:
        defs[m.group(1)] = (i, m.group(2), m.group(3), l)
refs = defaultdict(list)
for i, l in enumerate(lines, 1):
    for m in re.finditer(r"\bE(\d+)([ab]?)\b", l):
        refs["E" + m.group(1) + m.group(2)].append(i)
sec("1 Empfehlungs-IDs")
out.append(f"Definiert: {len(defs)} ({', '.join(sorted(defs, key=lambda x: (int(re.sub(r'\D', '', x)), x)))})")
base = {re.sub(r"[ab]$", "", k) for k in defs}
undef = sorted({k for k in refs if k not in defs and k not in base}, key=lambda x: int(re.sub(r"\D", "", x)))
out.append(f"\nReferenziert, aber nicht definiert: {undef or 'keine'}")
for k in undef:
    out.append(f"- {k}: Zeilen {refs[k][:10]}")
nums = sorted({int(re.sub(r"\D", "", k)) for k in defs})
gaps = [n for n in range(1, max(nums) + 1) if n not in nums]
out.append(f"\nLücken in der Nummerierung: {gaps or 'keine'}")
# Statement-only IDs
stmts = sorted(set(re.findall(r"Statement zu (E\d+[ab]?)", txt)))
out.append(f"Als Statement geführt: {stmts}")

sec("2 Grad, Symbol und Verb")
SOLL = {("⇑⇑", "A"): r"\bsoll(en)?\b(?! nicht)", ("⇓⇓", "A"): r"\bsoll(en)?\b.*\bnicht\b|\bsoll(en)? keine",
        ("⇑", "B"): r"\bsollte(n)?\b", ("⇓", "B"): r"\bsollte(n)?\b.*\bnicht\b|sollte(n)? kein",
        ("⇔", "0"): r"\bkann|\bkönnen"}
probl = 0
for k, (i, sym, g, l) in defs.items():
    key = (sym, g)
    if key not in SOLL:
        out.append(f"- **{k}** (Z. {i}): Symbol {sym} passt nicht zu Grad {g}")
        probl += 1
        continue
    body = re.sub(r"\*", "", l.split(")**", 1)[1])
    if not re.search(SOLL[key], body):
        out.append(f"- {k} (Z. {i}): Verb passt evtl. nicht zu {sym} ({g}): „{body[:110]}…“")
        probl += 1
out.append(f"\n{probl} Auffälligkeiten (Verbprüfung heuristisch, manuell sichten)." if probl else "Keine Auffälligkeiten.")

sec("3 Kapitel- und Tabellenverweise")
heads = set()
for l in lines:
    m = re.match(r"^#{2,3} (\d+(?:\.\d+)?)\b", l)
    if m:
        heads.add(m.group(1))
bad = []
for i, l in enumerate(lines, 1):
    if l.startswith("#"):
        continue
    for m in re.finditer(r"\b(?:Kap\.|Kapitel|Definition)\s+(\d+(?:\.\d+)?)", l):
        if m.group(1) not in heads:
            bad.append((i, m.group(0)))
    for m in re.finditer(r"(?:→|\()\s*(\d\.\d+)\)", l):
        if m.group(1) not in heads:
            bad.append((i, m.group(0)))
out.append("Kapitel vorhanden: " + ", ".join(sorted(heads, key=lambda s: [int(x) for x in s.split('.')])))
out.append("\nVerweise ins Leere:" if bad else "\nAlle Kapitelverweise zeigen auf vorhandene Überschriften.")
for i, r in bad:
    out.append(f"- Z. {i}: `{r}`")
tabs_ref = Counter(re.findall(r"Tab\. (\d+\.\d+[a-z]?)", txt))
tabs_def = set(re.findall(r"(?m)^(?:\*\*|#{2,4} .*?)Tab(?:elle|\.) (\d+\.\d+[a-z]?)", txt))
tabs_def |= set(re.findall(r"\*\*Tab\. (\d+\.\d+[a-z]?)", txt))
out.append(f"\nTabellen referenziert: {dict(tabs_ref)}")
out.append(f"Tabellen mit Beschriftung gefunden: {sorted(tabs_def)}")
miss = [t for t in tabs_ref if t not in tabs_def]
out.append(f"Ohne erkennbare Beschriftung: {miss or 'keine'}")

sec("4 PMIDs gegen Recherchebestand")
known = {}
for f in ["02-recherche/treffer_roh.jsonl", "02-recherche/treffer_indikationen_roh.jsonl",
          "02-recherche/treffer_ergaenzend.jsonl", "07-testindikation/treffer.jsonl"]:
    p = root / f
    if True:
        for l in lies_jsonl(p).split(chr(10)):
            if l.strip():
                try:
                    d = json.loads(l)
                except json.JSONDecodeError:
                    continue
                known.setdefault(str(d.get("pmid")), f)
incl = set()
for f in ["02-recherche/screening_entscheidungen.json", "02-recherche/screening_entscheidungen_indikationen.json",
          "02-recherche/screening_entscheidungen_ergaenzend.json"]:
    p = root / f
    if p.exists():
        d = json.loads(p.read_text(encoding="utf-8"))
        for v in (d.values() if isinstance(d, dict) else [d]):
            if isinstance(v, list):
                incl |= {str(x) for x in v if str(x).isdigit()}
            elif isinstance(v, dict):
                incl |= {str(x) for x in v if str(x).isdigit()}
other_docs = "".join((root / f).read_text(encoding="utf-8") for f in [
    "06-risikogruppen/risikogruppen_analyse.md", "07-testindikation/testindikation_analyse.md",
    "08-referenzwerte/referenzwerte_analyse.md", "01-endocrine-society-2024/literatur.md",
    "03-evidenz/evidenzsynthese.md", "03-evidenz/indikationen/evidenzsynthese_indikationen.md",
    "03-evidenz/ergaenzend/coi_register.md"] if (root / f).exists())
cited = Counter(re.findall(r"(?<![\d.,])(\d{7,8})(?!\d|[.,]\d)", txt))  # Satzpunkt nach PMID zulassen, Dezimalzahlen ausschließen
nf, notincl = [], []
for p in sorted(cited):
    if p not in known and p not in other_docs:
        nf.append(p)
    elif p in known and p not in incl and p not in other_docs:
        notincl.append(p)
out.append(f"Zitierte PMIDs: {len(cited)}. Im Recherchebestand oder Analysen belegt: {len(cited) - len(nf)}.")
out.append(f"\nNicht im Bestand und in keiner Analyse erwähnt (manuell prüfen): {nf or 'keine'}")
out.append(f"Im Rohbestand, aber weder eingeschlossen noch in Synthesen/Analysen: {notincl or 'keine'}")

sec("5 Markdown-Links")
for i, l in enumerate(lines, 1):
    for m in re.finditer(r"\]\(([^)#]+)(#[^)]*)?\)", l):
        t = m.group(1)
        if t.startswith("http"):
            continue
        ok = (src.parent / t).exists()
        out.append(f"- Z. {i}: `{t}` {'ok' if ok else '**fehlt**'}")

sec("6 Interne Artefakte (für Veröffentlichung entfernen/umformulieren)")
pat = re.compile(r"`?[\w./-]*\.(?:md|jsonl|json|py|txt)`?|\b0\d-[a-z-]+/|\bv0\.\d\b|Entwurf v0|Gutachten|Reviewer|Re-Review|Session|Sitzung|Agent|scratchpad", re.I)
for i, l in enumerate(lines, 1):
    hits = {m.group(0) for m in pat.finditer(l)}
    if hits:
        out.append(f"- Z. {i}: {', '.join(sorted(hits))} — „{l.strip()[:90]}…“")

sec("7 Abkürzungskandidaten")
ab = Counter(re.findall(r"\b([A-ZÄÖÜ][A-ZÄÖÜ0-9][A-Za-zÄÖÜ0-9-]{0,7})\b", re.sub(r"\(\w+\)", " ", txt)))
ab2 = Counter(re.findall(r"\b([A-ZÄÖÜ][A-Za-zÄÖÜ]*[A-ZÄÖÜ][A-Za-zÄÖÜ0-9-]*)\b", txt))
allab = {k: v for k, v in (ab + ab2).items() if not re.fullmatch(r"E\d+[ab]?|[IVX]+|[AB0]|D[23]", k)}
out.append(", ".join(f"{k} ({v})" for k, v in sorted(allab.items())))

sec("8 Formales")
out.append(f"- Zeilen: {len(lines)}, Zeichen: {len(txt)}, Wörter: {len(txt.split())}")
dbl = [i for i, l in enumerate(lines, 1) if "  " in l.strip() and not l.strip().startswith("|")]
out.append(f"- Doppelte Leerzeichen in Fließtext: Zeilen {dbl[:20]}")
units = Counter(re.findall(r"\d(?:IE|µg|nmol|mmol|ng)", txt))
out.append(f"- Zahl ohne Leerzeichen vor Einheit: {dict(units) or 'keine'}")
mixed = Counter(re.findall(r"\b\d{1,2}\.\d{3}\s?IE|\b\d{4,5}\s?IE", txt))
out.append(f"- Tausenderschreibweise IE (gemischt?): {dict(mixed)}")
stand = re.findall(r"Stand[^\n]{0,30}\d{1,2}\.\d{1,2}\.\d{4}|stand: \"[\d-]+\"", txt)
out.append(f"- Standangaben: {stand}")

sec("10 RoB-Bewertung (tools/qk_rob.py)")
import subprocess
rb = subprocess.run([sys.executable, str(root / "tools/qk_rob.py"), str(root), "--nur-pruefen"], capture_output=True, text=True, encoding="utf-8")
out.append(rb.stdout.strip() or rb.stderr.strip())
RB_FEHLER = rb.returncode != 0

sec("9 Grenzwerte Tab. 9.1 (tools/qk_grenzwerte.py)")
import subprocess
gw = subprocess.run([sys.executable, str(root / "tools/qk_grenzwerte.py"), str(root), "--nur-pruefen"],
                    capture_output=True, text=True, encoding="utf-8")
out.append(gw.stdout.strip() or gw.stderr.strip())
GW_FEHLER = gw.returncode != 0

(root / "09-veroeffentlichung/qk").mkdir(parents=True, exist_ok=True)
(root / "09-veroeffentlichung/qk/qk_mechanisch.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("FEHLER Grenzwerte Tab. 9.1" if GW_FEHLER else ("FEHLER RoB-Bewertung" if RB_FEHLER else "ok"))
sys.exit(1 if (GW_FEHLER or RB_FEHLER) else 0)
