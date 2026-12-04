"""Bereinigt einen Leitlinien-Volltext (Markdown) und erzeugt KI-freundliche Indexdateien.

Aufruf: python build_index.py <leitlinien-ordner> <dok-kürzel>
Erwartet im Ordner: volltext_raw.md, optional refs_raw.txt
Erzeugt: volltext.md, literatur.md, index.md, chunks.jsonl
"""
import json
import re
import sys
from pathlib import Path

folder, doc = Path(sys.argv[1]), sys.argv[2]
raw = (folder / "volltext_raw.md").read_text(encoding="utf-8")

# Frontmatter abtrennen
fm, body = "", raw
if raw.startswith("---"):
    end = raw.index("\n---", 3)
    fm, body = raw[: end + 4], raw[end + 4 :]
meta = dict(re.findall(r'^(\w+): "(.*)"$', fm, re.M))

# Literaturverweise aus dem Fließtext entfernen (OUP-Linkreste) und Abschnitt ab "## References" separat führen
body = re.split(r"^## References\s*$", body, maxsplit=1, flags=re.M)
tail = body[1] if len(body) > 1 else ""
body = body[0]
author_notes = re.split(r"^## Author notes\s*$", tail, maxsplit=1, flags=re.M)
author_notes = author_notes[1].strip() if len(author_notes) > 1 else ""

# Doppelt gerenderte Tabellen entfernen (OUP liefert jede Tabelle zweimal)
blocks = re.split(r"(\n(?:\|.*\|\n)+)", body)
seen_prev, out = None, []
for b in blocks:
    if b.startswith("\n|"):
        key = re.sub(r"\s+", "", b)
        if key == seen_prev:
            continue
        seen_prev = key
    elif b.strip():
        seen_prev = None if len(b.strip()) > 400 else seen_prev
    out.append(b)
body = "".join(out)
body = re.sub(r"^#+\s*$\n?", "", body, flags=re.M)  # leere Überschriften

# Empfehlungen markieren: *Recommendation N* -> ### Empfehlungs-Anker
body = re.sub(r"^\*Recommendation (\d+)\*$", r"**[R\1] Recommendation \1**", body, flags=re.M)

# Abschnitts-IDs vergeben
lines = body.split("\n")
h2 = h3 = 0
sections = []  # (id, level, title, line_idx)
for i, l in enumerate(lines):
    m = re.match(r"^(##+) (.*)$", l)
    if not m:
        continue
    lvl, title = len(m.group(1)), m.group(2).strip()
    if lvl == 2:
        h2, h3 = h2 + 1, 0
        sid = f"S{h2:02d}"
    else:
        h3 += 1
        sid = f"S{h2:02d}.{h3:02d}"
    lines[i] = f"{m.group(1)} [{sid}] {title}"
    sections.append((sid, lvl, title, i))

clean = "\n".join(lines).strip() + "\n"
clean = re.sub(r"\n{3,}", "\n\n", clean)
(folder / "volltext.md").write_text(
    fm + "\n\n> Abschnitts-IDs `[Sxx]`/`[Sxx.yy]` und Empfehlungs-IDs `[Rn]` wurden zur eindeutigen Referenzierung ergänzt. "
    "Zahlen in Klammern (z. B. `(57-68)`) verweisen auf `literatur.md`.\n\n" + clean
    + ("\n## Author notes\n\n" + author_notes + "\n" if author_notes else ""),
    encoding="utf-8",
)

# Literatur deduplizieren
refs = {}
rr = folder / "refs_raw.txt"
if rr.exists():
    for l in rr.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(\d+)\.\s*(?:\1\s+)?(.*)$", l.strip())
        if m and m.group(1) not in refs:
            refs[m.group(1)] = re.sub(r"\s*\.\s*$", ".", m.group(2).strip())
    (folder / "literatur.md").write_text(
        f"# Literatur – {meta.get('title', doc)}\n\n" + "\n".join(f"{k}. {v}" for k, v in sorted(refs.items(), key=lambda x: int(x[0]))) + "\n",
        encoding="utf-8",
    )

# Chunks: je Abschnitt (H3, sonst H2), mit Pfad und zitierten Referenznummern
clines = clean.split("\n")
heads = [(i, re.match(r"^(##+) \[(S[\d.]+)\] (.*)$", l)) for i, l in enumerate(clines)]
heads = [(i, m) for i, m in heads if m]
chunks, parent = [], ""
for k, (i, m) in enumerate(heads):
    j = heads[k + 1][0] if k + 1 < len(heads) else len(clines)
    lvl, sid, title = len(m.group(1)), m.group(2), m.group(3)
    if lvl == 2:
        parent = title
    text = "\n".join(clines[i + 1 : j]).strip()
    if not text:
        continue
    cited = set()
    for grp in re.findall(r"\(((?:\d+(?:\s*[-–]\s*\d+)?,?\s*)+)\)", text):
        for part in grp.split(","):
            part = part.strip()
            if not part:
                continue
            a, _, b = part.replace("–", "-").partition("-")
            a = a.strip()
            b = b.strip() or a
            if a.isdigit() and b.isdigit() and int(b) - int(a) < 60:
                cited.update(range(int(a), int(b) + 1))
    chunks.append({
        "id": f"{doc}:{sid}",
        "doc": doc,
        "section_id": sid,
        "path": [parent] if lvl == 2 else [parent, title],
        "recommendations": re.findall(r"\[(R\d+)\]", text),
        "cited_refs": sorted(c for c in cited if str(c) in refs) if refs else sorted(cited),
        "words": len(text.split()),
        "line": i + 1,
        "text": text,
    })
# Empfehlungen extrahieren (aus der Gesamtliste)
recs = []
for m in re.finditer(r"\*\*\[(R\d+)\] Recommendation \d+\*\*\n\n(.+?)\((\d) \| ([⊕◯O]+)\)", clean, re.S):
    rid, stmt, strength, cert = m.groups()
    if rid in [r[0] for r in recs]:
        continue
    q = cert.count("⊕")
    recs.append((rid, " ".join(stmt.split()), strength, {1: "sehr niedrig", 2: "niedrig", 3: "moderat", 4: "hoch"}[q]))

# Index
flines = (folder / "volltext.md").read_text(encoding="utf-8").split("\n")
sec_line = {sid: next(n + 1 for n, l in enumerate(flines) if l.startswith("#") and f"[{sid}]" in l) for sid, *_ in sections}
off = sec_line[sections[0][0]] - next(n + 1 for n, l in enumerate(clines) if l.startswith("#"))
for c in chunks:
    c["line"] += off
words = {c["section_id"]: c["words"] for c in chunks}
idx = [f"# Index – {meta.get('title', doc)}", ""]
idx += [
    "## Metadaten", "",
    f"- **Dok-Kürzel:** `{doc}`",
    f"- **Titel:** {meta.get('title', '')}",
    f"- **Journal:** {meta.get('journal_title', '')} {meta.get('volume', '')}({meta.get('issue', '')}):{meta.get('firstpage', '')}–{meta.get('lastpage', '')}",
    f"- **Datum:** {meta.get('publication_date', '')}",
    f"- **DOI:** [{meta.get('doi', '')}](https://doi.org/{meta.get('doi', '')}) · **PMID:** {meta.get('pmid', '')}",
    f"- **Quelle:** {meta.get('source_url', '')} (abgerufen {meta.get('retrieved', '')})",
    f"- **Erstautor/in:** {re.findall(r'\"([^\"]+)\"', fm.split('authors:')[1].splitlines()[0])[0] if 'authors:' in fm else ''} et al.",
    "", "## Dateien", "",
    "| Datei | Inhalt |", "| --- | --- |",
    "| `volltext.md` | Bereinigter Volltext mit Abschnitts-IDs `[Sxx.yy]` und Empfehlungs-IDs `[Rn]` |",
    "| `chunks.jsonl` | Ein JSON-Objekt pro Abschnitt (`id`, `path`, `recommendations`, `cited_refs`, `words`, `line`, `text`) für RAG/Embedding |",
    "| `literatur.md` | Nummerierte Literaturliste (Nummern entsprechen den Klammerzitaten im Text) |",
    "| `volltext_raw.md`, `refs_raw.txt` | Unbearbeitete Rohextraktion |",
    "", "## Empfehlungen", "",
    "Stärke: 1 = stark, 2 = bedingt (conditional). Evidenz nach GRADE.", "",
    "| ID | Empfehlung | Stärke | Evidenz |", "| --- | --- | --- | --- |",
]
idx += [f"| {r} | {s} | {st} | {c} |" for r, s, st, c in recs]
idx += ["", "## Inhaltsverzeichnis", "", "Zeilennummern beziehen sich auf `volltext.md`.", ""]
for sid, lvl, title, _ in sections:
    ind = "" if lvl == 2 else "  "
    idx.append(f"{ind}- `[{sid}]` {title} — Z. {sec_line[sid]}" + (f", {words[sid]} Wörter" if sid in words else ""))
with open(folder / "chunks.jsonl", "w", encoding="utf-8") as f:
    for c in chunks:
        f.write(json.dumps(c, ensure_ascii=False) + "\n")
(folder / "index.md").write_text("\n".join(idx) + "\n", encoding="utf-8")

print(f"sections={len(sections)} chunks={len(chunks)} recs={len(recs)} refs={len(refs)}")
