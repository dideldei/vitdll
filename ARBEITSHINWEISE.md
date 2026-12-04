# Arbeitshinweise – Vitamin-D-Leitlinie (Fassung 1.0)

Für die Arbeit am Projekt. Der Einstieg für Leserinnen und Leser ist die [README](README.md).

Stand 03.12.2026 (abends). **Fassung 1.0 eingefroren am 03.12.2026**; Änderungen nur noch über Rückmeldungen aus der Konsultation (Regeln in Leitlinienreport Kap. 6; abgeschlossene To-do-Liste in `_archiv/qk_1.0_arbeitsdateien.zip`).

## Aktive Dokumente

| Ordner | Inhalt | Rolle |
| --- | --- | --- |
| `04-leitlinie/` | **Leitlinie** (`leitlinie_entwurf.md`), Leitlinienreport, Literaturverzeichnis, EtD-Tabellen (Entwurf), QK-Protokoll 1.0, Versionsgeschichte, Stellungnahme zum Gutachten vom 03.12.2026 | Hauptdokumente |
| `09-veroeffentlichung/` | Kitteltasche, Patienteninformation, `pdf/` (drei PDFs), `qk/` (mechanische QK, Praxistest mit 14 Fällen) | Veröffentlichung |
| `03-evidenz/` | Evidenzsynthesen und **COI-Register** (Prävention, Indikationsgruppen, ergänzende Analysen) mit Würdigungen | Evidenzbasis |
| `06-risikogruppen/`, `07-testindikation/`, `08-referenzwerte/` | Evidenzberichte, auf die die Leitlinie verweist | Evidenzbasis |
| `01-endocrine-society-2024/` | Quelle ES2024: Volltext mit IDs, Empfehlungsliste (`index.md`), Literatur; Rohdaten für `build_index.py` | Quelle |
| `02-recherche/` | Suchstrategien, Rohtreffer, Screening-Entscheidungen, KI-Zweitsichtung (`zweitscreening/`, Bericht `zweitscreening_bericht.md`). Rohtreffer und Screening liegen als `.jsonl.gz` vor (auch `07-testindikation/treffer.jsonl.gz`); die Skripte lesen sie direkt, für `screen.py` vorher mit `gunzip -k` entpacken | Nachvollziehbarkeit |
| `10-volltexte/` | Verlags-PDFs der im Volltext geprüften Studien, Zuordnung in `INDEX.md`. **Nicht zur Weitergabe** (Urheberrecht) | Prüfunterlagen |
| `tools/` | Skripte (siehe unten) | Werkzeuge |
| `.impeccable/` | Gestaltungswerkzeug: Auftrag der Website (`surfaces/`), Design-Tokens (`design.json`), Detektor-Ausnahmen (`config.json`) | Werkzeug |
| `site/`, `site_public/` | generierte Website (intern bzw. öffentliche Auswahl); nicht von Hand bearbeiten | generiert |
| `_archiv/` | `prozess_v0.2-v0.8.zip`: Änderungsprotokolle v0.4–v0.8, vier KI-Gutachten, Suchstrategie-Entwurf Indikationen. `qk_1.0_arbeitsdateien.zip`: QK-Zwischenberichte (Widersprüche, Zahlen, Begriffe), abgeschlossene To-do-Liste bis zur Konsultation, Eingabestapel der KI-Zweitsichtung (reproduzierbar mit `tools/zweitscreening.py . ziehen`). `website_redesign_2026-12-04.zip`: Prüf-Screenshots und Arbeitsentwurf der Website-Neugestaltung. Zusammenfassung in `04-leitlinie/versionsgeschichte.md` | Archiv |

## Bauen

```bash
uv run -q --no-project --with markdown python tools/build_literatur.py .   # Literaturverzeichnis
python tools/qk_grenzwerte.py .                                            # Tab. 9.1 gegen Belegdatei prüfen, Tab. 9.1a schreiben
python tools/qk_rob.py .                                                   # AMSTAR-2/RoB 2 aus Belegdatei, Kap. 1a der EtD-Tabellen schreiben
python tools/qk_mechanisch.py .                                            # mechanische QK (prüft Tab. 9.1 und RoB-Bewertung mit)
python tools/zweitscreening.py . auswerten                                 # KI-Zweitsichtung: Kappa, Abweichungen, Klärung prüfen
uv run -q --no-project --with markdown python tools/build_site.py .        # site/
uv run -q --no-project --with markdown python tools/build_site.py . --public   # site_public/
```

PDFs: `site_public/leitlinie.html`, `kitteltasche.html`, `patienteninfo.html` mit Edge headless (`--print-to-pdf`) nach `09-veroeffentlichung/pdf/` drucken (Kitteltasche und Patienteninformation müssen je 2 Seiten bleiben), danach `build_site.py` erneut ausführen: Es kopiert die PDFs nach `site*/pdf/`.

Website: `index.html` ist die Startseite mit den vier Kerndokumenten, `methodik.html` die Übersicht über alle weiteren Unterlagen. Gestaltung (Regelwerk-Satz): `DESIGN.md`, Produktrahmen: `PRODUCT.md`.

## Recherche reproduzieren

```bash
python -I tools/pubmed.py fetch 02-recherche/suchanfragen.json 02-recherche/treffer_roh.jsonl   # neuer Abruf; der archivierte Stand liegt als .jsonl.gz vor
python -I tools/screen.py 02-recherche/treffer_roh.jsonl 02-recherche/screening.jsonl
python -I tools/coi.py 02-recherche/screening.jsonl 02-recherche/screening_entscheidungen.json 03-evidenz
```

Hinweis: `coi.py` erzeugt die COI-Register neu aus PubMed. Manuelle Würdigungen und Volltextprüfungen stehen in `coi_wuerdigung.json`; die Register-Markdowns enthalten zusätzlich händische Nachträge (Stand 03.12.2026). Vor einem Neulauf sichern.

## Repository

Das GitHub-Repository enthält den aktuellen Stand ohne Altlasten; es wird **keine Website veröffentlicht**. GitHub stellt die Markdown-Dokumente und PDFs direkt lesbar dar; Einstieg ist die [README](README.md). `tools/build_site.py` erzeugt die Website weiterhin lokal (`site/`, `site_public/`), etwa als Druckvorlage für die PDFs.

Nicht im Repository (siehe `.gitignore`):
- **Urheberrechtlich geschützt:** Verlags-PDFs (`10-volltexte/`) und der kopierte Volltext der Endocrine-Society-Leitlinie (`01-endocrine-society-2024/volltext*.md`, `chunks.jsonl`, `refs_raw.txt`).
- **Rohdaten mit PubMed-Abstracts** (`02-recherche/treffer_*`, `screening*.jsonl.gz`, `07-testindikation/treffer.jsonl.gz`): mit `tools/pubmed.py` neu abrufbar. `build_literatur.py` und `qk_mechanisch.py` brauchen sie und laufen deshalb nur in der lokalen Arbeitskopie.
- **Lokal erzeugt bzw. Werkzeug:** `site/`, `site_public/`, `_archiv/`, `PRODUCT.md`, `DESIGN.md`, `.impeccable/`.
