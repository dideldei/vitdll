---
version: 1
slug: "tools-build-site-py"
primary_target: "tools/build_site.py"
related_targets: []
---

# Surface: Website der Vitamin-D-Leitlinie (Startseite, Methodik-Übersicht, Dokumentseiten)

Mode: Read. Build path: code-led (Read surface).

Audience and job: Hausarztpraxen zuerst (Leitlinie, Kitteltasche nachschlagen oder drucken); Patienteninformation zur Weitergabe; Fachleute erreichen Methodik, Evidenz, COI, QK über eine eigene Übersicht. Constraints: Inhalte eingefroren, keine externen Ressourcen, Druck 2 Seiten für Kurzfassungen, WCAG 2.1 AA.

## Direction contract

THESIS: Die Website ist ein gedrucktes Regelwerk im Browser: Titelblatt, Verzeichnis, Satzspalte mit Randnummern. Sie verweigert das Portal-Muster aus Hero, Kachelraster und Farbflächen.

OWN-WORLD: Reines Papierweiß, tiefschwarze Druckfarbe, ein einziges dunkles Tintenblau nur für Verweise. Serifen-Satzschrift für Text, kleine Grotesk für Marginalien, Tabellenköpfe und Verzeichnisangaben. Haarlinien statt Kästen; Empfehlungsnummern (E1 …) stehen als Randnummern links neben dem Text; Tabellen in Regelwerk-Satz mit tabellarischen Ziffern.

STORY: Wer ankommt, sieht Titel, Status und die fünf Kernsätze und findet in einem Verzeichnis die vier Dokumente mit „lesen“ und „PDF“. Darunter führt ein zweites Verzeichnis zu Methodik und Evidenz.

FIRST VIEWPORT: Titelblatt links in der Satzspalte: Titel groß, Untertitel, Statuszeile; darunter das Dokumentverzeichnis als liniertes Register (Titel, Umfang, „Im Browser lesen“, „PDF“). Primäre Aktion: „Leitlinie lesen“ als erster Registereintrag.

FORM: Regelwerk/Gesetzeskommentar-Satz (gepinnt vom Nutzer). seed: none (pinned) „Dokumentarisch-streng: Wie ein gedrucktes Regelwerk: schmale Spalte, Randnummern, kaum Farbe.“

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
