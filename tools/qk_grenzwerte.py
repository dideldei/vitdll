"""Prüft die Zahlen in Tab. 9.1 der Leitlinie gegen 08-referenzwerte/grenzwerte_tab91.json.

Aufruf:  python tools/qk_grenzwerte.py .            # prüfen und Belegtabelle 9.1a in die Leitlinie schreiben
         python tools/qk_grenzwerte.py . --nur-pruefen

Abbruch (Exit 1), wenn
- eine Zahl in Tab. 9.1 keinen Eintrag in der Belegdatei hat,
- ein Eintrag nicht mehr wörtlich in seiner Tabellenzeile steht (veralteter Beleg),
- eine PMID eines Eintrags in keinem COI-Register steht,
- eine Belegart unbekannt ist.
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

root = Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".")
NUR_PRUEFEN = "--nur-pruefen" in sys.argv
LL = root / "04-leitlinie/leitlinie_entwurf.md"
BELEG = root / "08-referenzwerte/grenzwerte_tab91.json"
REGISTER = ["03-evidenz/coi_register.jsonl", "03-evidenz/indikationen/coi_register.jsonl",
            "03-evidenz/ergaenzend/coi_register.jsonl"]
ARTEN = ["Fachinformation", "Primärstudie", "Regulatorisch", "Referenzwert", "Empfehlung", "orientierend"]
START, ENDE = "<!-- grenzwerte:start -->", "<!-- grenzwerte:ende -->"

text = LL.read_text(encoding="utf-8")
a = text.index("### 9.1 ")
b = text.index("### 9.2 ")
tab_ende = text.index(START) if START in text[a:b] else b  # eigene Tab. 9.1a nicht mitlesen
zeilen = [z for z in text[a:tab_ende].split("\n") if z.startswith("| ") and not z.startswith("| ---") and not z.startswith("| Gruppe")]
daten = json.loads(BELEG.read_text(encoding="utf-8"))
eintraege = daten["eintraege"]

pmids = set()
for r in REGISTER:
    for l in (root / r).read_text(encoding="utf-8").split("\n"):
        if l.strip():
            pmids.add(json.loads(l)["pmid"])

fehler = []
rest = {z: z for z in zeilen}
for e in eintraege:
    treffer = [z for z in zeilen if z[2:].startswith(e["zeile"])]
    if len(treffer) != 1:
        fehler.append(f"Zeile '{e['zeile']}' nicht eindeutig gefunden ({len(treffer)})")
        continue
    z = treffer[0]
    if e["muster"] not in z:
        fehler.append(f"veraltet: '{e['muster']}' steht nicht mehr in Zeile '{e['zeile']}'")
        continue
    rest[z] = rest[z].replace(e["muster"], " ", 1)
    if e["art"] not in ARTEN:
        fehler.append(f"unbekannte Belegart '{e['art']}' ({e['zeile']})")
    for p in e.get("pmids", []):
        if p not in pmids:
            fehler.append(f"PMID {p} ({e['zeile']}) in keinem COI-Register")

# Verweise sind keine Grenzwerte: (E20b), E17–E41, Tab. 7.1, Tab. 9.1
for z, r in rest.items():
    r = re.sub(r"E\d+[ab]?(?:[–-]E?\d+[ab]?)?", " ", r)
    r = re.sub(r"Tab\. \d+\.\d+[a-z]?", " ", r)
    r = re.sub(r"25\(OH\)D|1,25\(OH\)", " ", r)
    r = re.sub(r"(?<![A-Za-z])D[23](?![0-9])", " ", r)  # Vitamin D2/D3 sind Wirkstoffnamen
    rest_zahlen = re.findall(r"\d+(?:[.,]\d+)?", r)
    if rest_zahlen:
        fehler.append(f"ohne Beleg in Zeile '{z[2:40].strip()}': {', '.join(rest_zahlen)}")

if fehler:
    print("FEHLER Tab. 9.1:")
    for f in fehler:
        print(" -", f)
    sys.exit(1)

zaehl = {k: sum(1 for e in eintraege if e["art"] == k) for k in ARTEN}
print(f"Tab. 9.1: {len(eintraege)} Zahlenangaben belegt – " + ", ".join(f"{k} {v}" for k, v in zaehl.items() if v))
if NUR_PRUEFEN:
    sys.exit(0)

tab = [START,
       "",
       f"**Tabelle 9.1a – Herkunft der Zahlen in Tab. 9.1** *(erzeugt von `tools/qk_grenzwerte.py` aus `08-referenzwerte/grenzwerte_tab91.json`, Stand {daten['stand']}; nicht von Hand bearbeiten)*",
       "",
       "| Zeile | Angabe | Herkunft | Beleg |",
       "| --- | --- | --- | --- |"]
for e in eintraege:
    beleg = e["beleg"] + (" (" + ", ".join(e["pmids"]) + ")" if e.get("pmids") else "")
    tab.append(f"| {e['zeile']} | {e['muster']} | {e['art']} | {beleg} |")
tab += ["", "*Herkunft „orientierend“: Für diese Grenze gibt es im Recherchebestand keinen Primärbeleg; sie ist pragmatisch gewählt und gegen die Fachleitlinien zu prüfen. „Empfehlung“: Die Zahl gehört zu einer graduierten Empfehlung, deren Evidenz in der EtD-Tabelle steht.*", "", ENDE]
block = "\n".join(tab)
if START in text:
    s, t = text.index(START), text.index(ENDE) + len(ENDE)
    neu = text[:s] + block + text[t:]
else:
    neu = text[:b] + block + "\n\n" + text[b:]
if neu != text:
    LL.write_text(neu, encoding="utf-8")
    print("Tabelle 9.1a in die Leitlinie geschrieben.")
else:
    print("Tabelle 9.1a unverändert.")
