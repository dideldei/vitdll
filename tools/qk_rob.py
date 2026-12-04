"""Formale RoB-Bewertung (AMSTAR-2 kritische Domänen, RoB 2) aus 03-evidenz/rob_bewertung.json.

Aufruf:  python tools/qk_rob.py .                # prüfen und Tabelle in 04-leitlinie/etd_tabellen.md schreiben
         python tools/qk_rob.py . --nur-pruefen

Gesamturteile werden hier berechnet, nicht von Hand vergeben:
- AMSTAR-2 (nur kritische Domänen): 0 x 'nein' -> keine kritische Schwäche; 1 -> niedrig; >= 2 -> kritisch niedrig.
- RoB 2: eine Domäne 'hoch' -> hoch; sonst eine 'einige Bedenken' -> einige Bedenken; sonst niedrig.
Abbruch (Exit 1), wenn eine Domäne fehlt oder einen unzulässigen Wert hat, oder wenn eine PMID aus den
Evidenzprofilen der EtD-Tabellen (Kap. 1) weder bewertet noch begründet ausgenommen ist.
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
root = Path(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else ".")
NUR = "--nur-pruefen" in sys.argv
ET = root / "04-leitlinie/etd_tabellen.md"
D = json.loads((root / "03-evidenz/rob_bewertung.json").read_text(encoding="utf-8"))
AM = ["A2", "A4", "A7", "A9", "A11", "A13", "A15"]
RB = ["D1", "D2", "D3", "D4", "D5"]
START, ENDE = "<!-- rob:start -->", "<!-- rob:ende -->"

fehler = []
def gesamt_am(e):
    n = sum(1 for k in AM if e[k] == "nein")
    return "keine kritische Schwäche" if n == 0 else ("niedrig" if n == 1 else "kritisch niedrig")
def gesamt_rb(e):
    v = [e[k] for k in RB]
    return "hoch" if "hoch" in v else ("einige Bedenken" if "einige Bedenken" in v else "niedrig")

for p, e in D["amstar2"].items():
    for k in AM:
        if e.get(k) not in D["werte_amstar"]:
            fehler.append(f"AMSTAR-2 {p} {k}: '{e.get(k)}'")
for p, e in D["rob2"].items():
    for k in RB:
        if e.get(k) not in D["werte_rob2"]:
            fehler.append(f"RoB 2 {p} {k}: '{e.get(k)}'")

et = ET.read_text(encoding="utf-8")
prof = et[et.index("## 1 Evidenzprofile"):et.index("## 2 ")]
prof = prof.split(START)[0].split("### 1b")[0]
pm_prof = set(re.findall(r"^\| ([0-9, ]+)", prof, re.M))
pm_prof = {p for grp in pm_prof for p in re.findall(r"\d{8}", grp)}
bekannt = set(D["amstar2"]) | set(D["rob2"]) | set(D["nicht_bewertet"])
for p in sorted(pm_prof - bekannt):
    fehler.append(f"PMID {p} aus den Evidenzprofilen weder bewertet noch ausgenommen")

if fehler:
    print("FEHLER RoB-Bewertung:")
    for f in fehler:
        print(" -", f)
    sys.exit(1)

ga = {p: gesamt_am(e) for p, e in D["amstar2"].items()}
gr = {p: gesamt_rb(e) for p, e in D["rob2"].items()}
zA = {s: list(ga.values()).count(s) for s in ["keine kritische Schwäche", "niedrig", "kritisch niedrig"]}
zR = {s: list(gr.values()).count(s) for s in ["niedrig", "einige Bedenken", "hoch"]}
print(f"AMSTAR-2: {len(ga)} Reviews – " + ", ".join(f"{k} {v}" for k, v in zA.items()))
print(f"RoB 2: {len(gr)} RCTs – " + ", ".join(f"{k} {v}" for k, v in zR.items()))
print(f"Nicht bewertet (begründet): {len(D['nicht_bewertet'])}")
if NUR:
    sys.exit(0)

L = [START, "",
     f"### 1a Formale Bewertung (AMSTAR-2, RoB 2)",
     "",
     f"*Erzeugt von `tools/qk_rob.py` aus `03-evidenz/rob_bewertung.json`, Stand {D['stand']}; nicht von Hand bearbeiten. AMSTAR-2 nur mit den sieben kritischen Domänen; Gesamturteil: keine kritische Schwäche / niedrig (1 kritische Schwäche) / kritisch niedrig (≥ 2). Das Urteil betrifft die Durchführung des Reviews, nicht die Evidenzsicherheit; Konsequenzen siehe unten. Fundstellen per Skript aus dem Volltext extrahiert, Urteil KI-gestützt; Supplemente nicht geprüft.*",
     "",
     "| PMID | Review | 2 Protokoll | 4 Suche | 7 Ausschlussliste | 9 RoB | 11 MA-Methode | 13 RoB in Interpretation | 15 Publ.-Bias | Gesamt | Notiz |",
     "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
for p, e in D["amstar2"].items():
    L.append(f"| {p} | {e['kurz']} | " + " | ".join(e[k] for k in AM) + f" | **{ga[p]}** | {e['notiz']} |")
L += ["", "| PMID | RCT | D1 Randomisierung | D2 Abweichungen | D3 Fehlende Daten | D4 Endpunkterhebung | D5 Berichten | Gesamt | Notiz |",
      "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
for p, e in D["rob2"].items():
    L.append(f"| {p} | {e['kurz']} | " + " | ".join(e[k] for k in RB) + f" | **{gr[p]}** | {e['notiz']} |")
L += ["", "*Nicht formal bewertet:* " + "; ".join(f"{p} ({g})" for p, g in D["nicht_bewertet"].items()) + ".", "", ENDE]
block = "\n".join(L)
if START in et:
    s, t = et.index(START), et.index(ENDE) + len(ENDE)
    neu = et[:s] + block + et[t:]
else:
    i = et.index("### 1b") if "### 1b" in et else et.index("## 2 ")
    neu = et[:i] + block + "\n\n" + et[i:]
if neu != et:
    ET.write_text(neu, encoding="utf-8")
    print("Abschnitt 1a in die EtD-Tabellen geschrieben.")
else:
    print("Abschnitt 1a unverändert.")
