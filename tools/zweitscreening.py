"""KI-Zweitsichtung (Report 5.2 Punkt 9, To-do Punkt 4). Kein menschliches Doppelscreening.

python tools/zweitscreening.py . ziehen      # Stichproben ziehen, blinde Stapel schreiben
python tools/zweitscreening.py . auswerten   # Ergebnisse der Zweitsichtung einlesen, Kappa, Abweichungen

Stichproben (fester Seed, reproduzierbar):
  F1-F4: 20 % der Datensätze, die Stufe 1 passiert haben (Stufe-2-Pool)
  F5:    20 % der Datensätze, die Stufe 1 passiert haben
  F5-U:  alle 111 Datensätze, die in Stufe 1 wegen „Design unklar“ ausgeschlossen wurden
Die Stapel enthalten keine Erstentscheidung. Die Zweitsichtung schreibt je Stapel eine Datei
ergebnis_<stapel>.json: {"<pmid>": {"e": "ein"|"aus", "g": "<Code>"}}.
"""
import gzip
import json
import random
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
root = Path(sys.argv[1]); cmd = sys.argv[2]
R = root / "02-recherche"; Z = R / "zweitscreening"; Z.mkdir(exist_ok=True)
SEED, ANTEIL, STAPEL = 20261203, 0.20, 40

def lade(f):
    return [json.loads(l) for l in gzip.open(R / f, "rt", encoding="utf-8") if l.strip()]

def pools():
    s14 = lade("screening.jsonl.gz"); s5 = lade("screening_indikationen.jsonl.gz")
    e14 = set(json.load(open(R / "screening_entscheidungen.json", encoding="utf-8"))["einschluss"])
    e5 = set(json.load(open(R / "screening_entscheidungen_indikationen.json", encoding="utf-8"))["einschluss"])
    p14 = {s["pmid"]: s for s in s14 if s["stage1"] == "in"}
    p5 = {s["pmid"]: s for s in s5 if s["stage1"] == "in"}
    p5u = {s["pmid"]: s for s in s5 if s["stage1"] == "out" and s["design"] == "unklar" and s["stage1_reason"].startswith("Design")}
    erst = {}
    for p in p14: erst[("F1-F4", p)] = "ein" if p in e14 else "aus"
    for p in p5: erst[("F5", p)] = "ein" if p in e5 else "aus"
    for p in p5u: erst[("F5-U", p)] = "aus"
    return {"F1-F4": p14, "F5": p5, "F5-U": p5u}, erst

def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
    pa = sum(x == "ein" for x in a) / n; pb = sum(y == "ein" for y in b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0, po

if cmd == "ziehen":
    P, _ = pools(); rnd = random.Random(SEED); plan = {}
    for name, pool in P.items():
        ids = sorted(pool)
        wahl = ids if name == "F5-U" else sorted(rnd.sample(ids, round(len(ids) * ANTEIL)))
        for i in range(0, len(wahl), STAPEL):
            key = f"{name}_{i // STAPEL + 1:02d}"
            recs = [{"pmid": p, "titel": pool[p]["title"], "jahr": pool[p]["year"], "typ": pool[p]["pubtypes"],
                     "abstract": pool[p]["abstract"][:2500]} for p in wahl[i:i + STAPEL]]
            (Z / f"stapel_{key}.json").write_text(json.dumps(recs, ensure_ascii=False, indent=0), encoding="utf-8")
            plan[key] = [r["pmid"] for r in recs]
        print(f"{name}: Pool {len(ids)}, Stichprobe {len(wahl)}")
    (Z / "plan.json").write_text(json.dumps({"seed": SEED, "anteil": ANTEIL, "stapel": plan}, indent=0), encoding="utf-8")
    print("Stapel:", len(plan))

elif cmd == "auswerten":
    _, erst = pools(); plan = json.load(open(Z / "plan.json", encoding="utf-8"))["stapel"]
    zweit, fehlt = {}, []
    for key, ids in plan.items():
        f = Z / f"ergebnis_{key}.json"
        if not f.exists(): fehlt.append(key); continue
        d = json.load(open(f, encoding="utf-8"))
        for p in ids:
            if p in d and d[p].get("e") in ("ein", "aus"): zweit[(key.rsplit("_", 1)[0], p)] = d[p]
            else: fehlt.append(f"{key}:{p}")
    if fehlt:
        print("FEHLT:", fehlt[:20], "…" if len(fehlt) > 20 else ""); sys.exit(1)
    out = ["# KI-Zweitsichtung des Screenings (Stand 03.12.2026)", "",
           "*Erzeugt von `tools/zweitscreening.py`. Zweitsichtung durch unabhängige KI-Agenten ohne Kenntnis der Erstentscheidung; **kein menschliches Doppelscreening**. Seed " + str(json.load(open(Z / 'plan.json'))['seed']) + ".*", ""]
    abw = {}
    for name in ["F1-F4", "F5"]:
        ks = [k for k in zweit if k[0] == name]
        a = [erst[k] for k in ks]; b = [zweit[k]["e"] for k in ks]
        k, po = kappa(a, b)
        ee = sum(1 for x, y in zip(a, b) if x == y == "ein"); ea = sum(1 for x, y in zip(a, b) if x == "ein" and y == "aus")
        ae = sum(1 for x, y in zip(a, b) if x == "aus" and y == "ein"); aa = sum(1 for x, y in zip(a, b) if x == y == "aus")
        out += [f"## {name}: Stichprobe {len(ks)}", "",
                "| | Zweitsichtung ein | Zweitsichtung aus |", "| --- | --- | --- |",
                f"| **Erstsichtung ein** | {ee} | {ea} |", f"| **Erstsichtung aus** | {ae} | {aa} |", "",
                f"Übereinstimmung {po:.1%}, Cohens Kappa **{k:.2f}**.", ""]
        abw[name] = [k for k in ks if erst[k] != zweit[k]["e"]]
    ku = [k for k in zweit if k[0] == "F5-U"]; zu = [k for k in ku if zweit[k]["e"] == "ein"]
    out += [f"## F5 „Design unklar“: {len(ku)} nachgesichtet", "", f"Von der Zweitsichtung als relevant eingestuft: **{len(zu)}**.", ""]
    abw["F5-U"] = zu
    json.dump({n: [{"pmid": k[1], "erst": erst[k], "zweit": zweit[k]} for k in v] for n, v in abw.items()},
              open(Z / "abweichungen.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    KF = Z / "klaerung.json"
    offen = []
    if KF.exists():
        kl = json.load(open(KF, encoding="utf-8"))["klaerung"]
        alle = [f"{n}:{k[1]}" for n, v in abw.items() for k in v]
        offen = [a for a in alle if a not in kl]
        kat = {"S": "nur Surrogat/Biomarker", "G": "außerhalb des Geltungsbereichs", "B": "bestätigt bestehende Aussage", "E": "Erstentscheidung (Einschluss) beibehalten"}
        z = {c: sum(1 for a in alle if a in kl and kl[a]["kat"] == c) for c in kat}
        auf = [a for a in alle if a in kl and kl[a]["aufnahme"]]
        out += ["## Klärung der Abweichungen (Regel 1)", "",
                f"{len(alle)} Abweichungen, je einzeln geklärt in `02-recherche/zweitscreening/klaerung.json`:", ""]
        out += [f"- {kat[c]}: {z[c]}" for c in kat]
        out += ["", f"**Neu aufgenommen: {len(auf)}**" + (" (" + ", ".join(auf) + ")" if auf else " – keine Abweichung ändert einen Grad, eine Sicherheitsaussage oder eine Zahl der Leitlinie."), ""]
    EF = Z / "einordnung.md"
    if EF.exists():
        out += ["", EF.read_text(encoding="utf-8").strip()]
    (R / "zweitscreening_bericht.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out)); print("Abweichungen:", {n: len(v) for n, v in abw.items()})
    if offen:
        print("UNGEKLÄRT:", offen); sys.exit(1)
