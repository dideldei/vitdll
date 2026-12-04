# Operationalisierte Indikationsliste zur 25(OH)D-Bestimmung

Stand: 26.10.2026 · Arbeitsstand für E14/E15 des Entwurfs (`04-leitlinie/leitlinie_entwurf.md`) · Rohdaten: `suchanfragen.json`, `treffer.jsonl` (580 eindeutige PubMed-Treffer, 12 Suchanfragen, 2010–10/2026)

## 0 Kernaussagen

1. **Leitlinien nennen fast nie Testindikationen, die auf Outcome-Evidenz beruhen.** Alle konkreten Listen (ES2011, KDIGO, Bariatrie, Hypopara, NICE CKS, DVO) sind Expertenkonsens. Kein RCT vergleicht für irgendeine Gruppe „Test-and-treat“ mit „empirischer Gabe“ (ES2024, Fragen 12–14: ⊕◯◯◯).
2. Ein Test ist nur dann sinnvoll, wenn **eines von drei Kriterien** erfüllt ist:
   - **(I) Differenzialdiagnose:** Das Ergebnis klärt eine bereits vorhandene Laborauffälligkeit oder einen klinischen Befund (Hypo-/Hyperkalzämie, Hypophosphatämie, erhöhte knöcherne AP, erhöhtes PTH, Rachitis- oder Osteomalazie-Verdacht).
   - **(II) Dosissteuerung:** Eine niedrige Standarddosis reicht erwartbar nicht aus, und Unter- wie Überdosierung schaden messbar (Malabsorption, Bariatrie, CKD G3–5D, Hypoparathyreoidismus, therapeutische Hochdosis).
   - **(III) Sicherheit:** Es besteht Verdacht auf Intoxikation, oder vor einer Therapie mit relevantem Hypokalzämie-Risiko ist eine empirische Gabe nicht möglich oder nicht ausreichend.
3. Gilt keines davon, ist die **empirische Gabe der Tagesbedarfsdosis (800–1000 IE/d)** billiger und risikoärmer; vergleichende Endpunktstudien fehlen, die Gleichwertigkeit ist eine Annahme (Kategorie B). Bei unspezifischen Beschwerden ist der Test nicht indiziert (Kategorie C).
4. **Real-World-Daten:** 56–76 % aller Tests erfolgen ohne Indikation, 25–58 % sind Wiederholungstests. Nicht indizierte Tests lösen Versorgungskaskaden aus. Erstattungsbeschränkungen und Peer-Feedback senken das Testvolumen wirksam, reine Information kaum (Abschnitt 3).

## 1 Methodik

- **Inventar** (Abschnitt 2): Leitlinien und Positionspapiere aus dem Projekt (ES2024-Volltext, Entwurf v0.2 mit DVO, KVB und BfR) plus Fachwissen. **Der Wortlaut externer Leitlinien, die nicht im Projekt liegen, ist sinngemäß wiedergegeben und mit „(V)“ markiert. Vor einer Übernahme in die Leitlinie muss er am Original verifiziert werden.**
- **PubMed** über `tools/pubmed.py`, 12 Suchanfragen: T1 Test-Utilization/Low-value Care, T2 Deimplementierungs-Interventionen, T3 Müdigkeit/Schmerz/Fibromyalgie, T4 Haarausfall, T5 Bariatrie, T6 Antiresorptiva und Hypokalzämie, T7 Wiederholungstests, T8 Assay-Variabilität, T9 Rachitis/AP, T10 CKD, T11 Depression, T12 Intoxikation/Hyperkalzämie. Zeitraum 2010–10/2026, damit auch Versorgungsforschung vor dem Projektzeitraum erfasst ist.
- **Ausschluss:** Fallberichte, Editorials, Kommentare und reine Übersichten ohne Daten. Narrative Übersichten sind nur als Kontext genannt.
- **Gelesen:** 55 Abstracts mit COI-Feld und Förderangaben.
- **COI-Würdigung:** „k. A.“ heißt, dass PubMed kein COI-Feld enthält. Das ist kein Beleg für fehlende Interessenkonflikte. Herstellerförderung oder -beteiligung ist ausdrücklich vermerkt.
- **Evidenzsicherheit** (GRADE-angelehnt) bezieht sich auf die Frage, **ob das Testergebnis patientenrelevante Outcomes verbessert**, nicht auf die Prävalenz eines Mangels:
  - ⊕⊕⊕◯ moderat
  - ⊕⊕◯◯ niedrig
  - ⊕◯◯◯ sehr niedrig
  - **K** = Expertenkonsens, aber pathophysiologisch zwingend (z. B. Differenzialdiagnose der Hyperkalzämie)
- **Nicht geleistet:** Volltext-Screening und systematische Seitenrecherche zu Saisonalität. Für AGA und ECCO liegt kein Primärdokument vor (Abschnitt 7).

## 2 Inventar: Testindikationen in Leitlinien, Positionspapieren und bei Kostenträgern

| Quelle | Genannte Testindikationen (Wortlaut/sinngemäß) | Evidenzbasis der Quelle | COI-Hinweis |
|---|---|---|---|
| **Endocrine Society 2024** (Demay et al., PMID 38828931; Volltext `01-endocrine-society-2024/volltext.md`) | Gegen Routinetest bei < 50 J., 50–74 J., ≥ 75 J., Schwangeren, Adipositas, dunkler Haut („suggest against routine 25(OH)D testing“, 2 ⊕◯◯◯). Nicht anwendbar bei „established indications for 25(OH)D testing (eg, hypocalcemia)“ und bei Erkrankungen, „known to negatively impact vitamin D physiology“. **Keine Positivliste.** | Systematische Reviews, GRADE; für Screening-Fragen kein RCT | COI-Management nach ES-Policy; Panel-COI im Volltext offengelegt (siehe Projekt-COI-Register) |
| **Endocrine Society 2011** (Holick et al., JCEM 2011;96:1911, PMID 21646368) | „Screening“ nur bei Risiko: Rachitis, Osteomalazie, Osteoporose, CKD, Leberinsuffizienz, Malabsorption (CF, CED, M. Crohn, bariatrische OP, Strahlenenteritis), Hyperparathyreoidismus, Medikamente (Antikonvulsiva, Glukokortikoide, HIV-Medikamente, Antimykotika, Colestyramin), Afroamerikaner/Hispanics, Schwangere/Stillende, Ältere mit Stürzen oder atraumatischen Frakturen, Adipositas (BMI > 30), granulomatöse Erkrankungen, einige Lymphome (V) | Überwiegend Expertenmeinung; „Risikogruppe = Testindikation“ ohne Outcome-Daten. Von ES2024 für Schwangere, Adipositas, dunkle Haut und Ältere **ausdrücklich zurückgenommen** | Erstautor mit umfangreichen Industrie- und Laborbeziehungen (in der Publikation offengelegt). Hohes Bias-Risiko für Testausweitung |
| **USPSTF 2021** (JAMA 2021;325:1436) | Screening asymptomatischer Erwachsener: **I-Statement** (Evidenz unzureichend) (V) | Systematischer Review, kein Nutzen- oder Schadensnachweis | gering |
| **NICE CKS „Vitamin D deficiency in adults“** (V) | Testen bei Symptomen oder Zeichen von Osteomalazie/Mangel; bei Knochenerkrankung, wenn eine Korrektur vor spezifischer Therapie nötig ist (z. B. vor Zoledronat/Denosumab); bei Erkrankungen, deren Therapie den Status braucht. **Asymptomatische Risikopersonen nicht testen, sondern supplementieren.** Kontrolle nicht routinemäßig; ggf. Calcium nach 1 Monat Aufsättigung | Konsens (NOS-Leitfaden 2013/2020) | gering |
| **DVO-Leitlinie Osteoporose 2023** (S3) | Basislabor; 25(OH)D „in ausgewählten Fällen“ (B), gezielt bei Hypo- oder Hyperkalzämie (aus Entwurf v0.2) | Konsens innerhalb der S3 | DVO-COI-Tabelle (projektintern) |
| **KDIGO CKD-MBD 2017** (Update 4.1.x) (V) | CKD G3a–G5D: 25(OH)D „might be measured“, Wiederholung nach Ausgangswert und Intervention (2C); Mangel wie in der Allgemeinbevölkerung behandeln | 2C, Surrogate (PTH) | KDIGO-COI-Policy |
| **ESE-Leitlinie Hypoparathyreoidismus** (2022, Update 2025) (V) | 25(OH)D bestimmen und > 50 nmol/L halten, Kontrolle im Verlauf (bei aktivem D-Hormon) | Konsens, sehr niedrige Evidenz | ESE-Deklaration; einzelne Autoren mit Beziehungen zu Herstellern von PTH-Analoga |
| **Bariatrie: ASMBS 2019/2020, BOMSS 2020** (V) | Präoperativ bestimmen; postoperativ nach 3, 6 und 12 Monaten, dann jährlich; Dosis nach Spiegel titrieren (3000–6000 IE/d) | Kohorten/Konsens | Fachgesellschaft; teilweise Industrieförderung der Gesellschaften |
| **Internationaler PHPT-Workshop 2022** (Bilezikian et al., JBMR 2022) (V) | Bei pHPT 25(OH)D bestimmen und auf > 50–75 nmol/L anheben (beeinflusst die Interpretation des PTH und die Indikation zur OP) | Kohorten, kleine RCTs | Autoren teils mit Industriebezug (Takeda/Ascendis) |
| **Global Consensus Nutritional Rickets 2016** (Munns et al., JCEM 2016; PMID 26745253) | Rachitis-Diagnose: Anamnese, Klinik, Ca/P/AP/PTH/25(OH)D **plus Röntgen**. Kein Screening gesunder Kinder; Prophylaxe ohne Test | Konsens, Beobachtungsstudien | mehrere Autoren mit Industriebezug (offengelegt) |
| **ESPGHAN/AGA/ECCO (CED, Zöliakie, CF)** (V) | Periodische Bestimmung bei CED mit Risikofaktoren (Steroide, Resektion), bei Zöliakie bei Diagnose, bei CF jährlich (CF Foundation/ECFS) | Konsens | nicht geprüft |
| **Choosing Wisely USA (ASCP 2013), Choosing Wisely Canada, smarter medicine CH; „Klug entscheiden“ (DGIM/DGE)** (V) | „Don’t order population-based screening for vitamin D deficiency“; Kanada: nicht bei geringem Risiko testen. „Klug entscheiden“ (Endokrinologie): keine Bestimmung bei asymptomatischen Personen ohne Risikofaktoren | Konsens, Versorgungsdaten | gering |
| **Belgian Bone Club 2024** (PMC11313844) (V, Volltext nicht geprüft) | Testen nur bei Risikopersonen, bei denen das Ergebnis die Therapie ändert (Osteoporose vor Therapie, Malabsorption, CKD, Hyperparathyreoidismus, Medikamente); ansonsten empirische Gabe bei Älteren und Pflegeheimbewohnern | Konsens + Literaturreview | Autoren mit Industriebezug (Knochenmedikamente) – zu prüfen |
| **KBV/KVB 02/2026 (GKV, EBM 32413)** | Kassenleistung **nur bei hinreichendem Verdacht** auf Mangel (Beispiel Niereninsuffizienz); chronische Erkrankung allein (z. B. Asthma) kein Grund; Patientenwunsch = IGeL (aus Entwurf v0.2) | Abrechnungsregel | – |
| **BfR-FAQ 12/2025** | Keine Routine-Bestimmung bei Gesunden; Supplement-Höchstmengen | Risikobewertung | – |

**Befund zum Inventar:** Die Listen haben zwei Logiken. ES2011 und Teile der Fachgesellschaften gehen nach dem Muster „Risikogruppe → testen“. NICE, ES2024, Choosing Wisely und die KVB gehen nach dem Muster „Risikogruppe → empirisch geben; testen nur, wenn das Ergebnis etwas ändert“. Die zweite Logik ist mit dem Leitprinzip (geringstes Risiko, geringster Ressourcenverbrauch) konsistent und wird hier übernommen.

## 3 Querschnittsevidenz zum Test selbst

### 3.1 Überdiagnostik und Kaskaden (Beobachtungsstudien)

| PMID | Studie | Ergebnis | COI |
|---|---|---|---|
| 40806133 | Kohorte Queensland 2025, n = 35 250 | 56 % der Ersttests ohne Indikation; 58 % mit Wiederholungstest, davon 56 % nach Normalbefund; nur 2/3 der Mangelfälle kontrolliert | NHMRC; ein Autor mit Beraterhonorar (nicht themenbezogen) |
| 39900049 | Querschnitt Argentinien 2025 | 66 % (95 % KI 60–72) ohne rechtfertigende Indikation | k. A. |
| 33246469 | Querschnitt Schweiz 2020, n = 200 000 | Testrate 14 → 20 %; ca. 90 Mio. CHF/Jahr | keine; Swiss Medical Board |
| 35998953 | Triple-Bottom-Line-Analyse Australien 2022 | 76,5 % der Tests ohne Nettonutzen; > 87 Mio. AUD, ca. 29–42 t CO₂e | keine |
| 32675268 | Kohorte USA 2020 | Nach nicht indizierten Tests 85 verschiedene Versorgungspfade, 1,6 Folgeleistungen pro Patient → **Kaskade** | keine |
| 34271597 | Irland 2021 | 25 % retestet, 12 % < 3 Monate, 57 % der Retests bei Normalbefund | k. A. |
| 37197895 | Pädiatrie Victoria 2023 | Testvolumen 30-fach gestiegen, Anteil niedriger Werte unverändert; Kontrolle bei Mangel nur in 3,9 % | keine |
| 26217398 | Primärversorgung UK 2015 | 11-facher Anstieg; Trefferquote pro Test sinkt | k. A. |
| 42145024 | Barcelona 2026, 185 604 Tests | +54 % Tests; Werte > 100 ng/mL mehr als verdoppelt; 4,3 % davon hyperkalzämisch, überwiegend unter **Calcifediol**-Kurzintervallgaben → „overdiagnosed and oversupplemented“ | keine; öffentliche Förderung |
| 40871642 / 29346630 | Korea 2025 (n = 1,2 Mio.) / USA 2018 | Werte > 100 ng/mL 0,1 %, symptomatische Toxizität selten (4 von 73 779 Patienten), meist Dosierfehler bei Tropfen | keine / k. A. |

→ Zusammengenommen belegen diese Studien mit ⊕⊕⊕◯, dass breites Testen ohne Indikation häufig ist und Folgekosten, Kaskaden und iatrogene Hochdosierung erzeugt.

### 3.2 Deimplementierung: was wirkt

| PMID | Design | Ergebnis | COI |
|---|---|---|---|
| 42640164 | **RCT** (NEJM Evid 2026), 1816 Hausärzte | Peer-Comparison-Brief: −3,7 Tests/100 Patienten (95 % KI −5,4 bis −1,9) | k. A. |
| 34407963 | **Cluster-RCT** NL 2021 | Schulung + Benchmarking: −23 %; Patienteninformation zusätzlich −10 % (OR 0,88) | k. A. |
| 36018731 | **Cluster-RCT** 2022 | Interruptive EHR-Alerts allein: kein Effekt | keine |
| 41088073 | ITS Schweiz 2025 | Choosing Wisely: −6 %; **Erstattungsbeschränkung: −58 %** | keine |
| 28401116 | Alberta 2017 | Indikationsbindung durch die Provinz: −91 %, nachhaltig | keine |
| 37131103 | Safety-Net-System USA 2023 | Pflicht-Indikation + Alert: −44/−46 %; 3-Monats-Retests −61 % | keine |
| 28339692 | CDS USA 2017 | 74 → 24 Tests/1000; Anteil angemessener Tests 56 → 70 % | k. A. |
| 40520653 / 38361736 | Labor-Demand-Management Kroatien 2024/25 | Ablehnung nicht indizierter Aufträge; Folgetestrate 15 → 5 %; **Grenzwert 50 statt 75 nmol/L** senkt „Mangel“-Diagnosen von > 70 auf < 50 % | keine |
| 41314418 | 3 sequenzielle Interventionen 2026 | Passive Information wirkungslos; Wegfall von Reflex-Tests und Entscheidungshilfe wirksam | keine |
| 33356446 | UK 2021 | Richtlinienänderung: Effekt nach 2 Jahren verpufft | k. A. |
| 42899624 | Übersicht Schweiz 2026 | Restriktion wirkt, erodiert aber; Information wirkt gering, aber dauerhaft; multimodale Ansätze brauchen Monitoring | keine |

→ ⊕⊕⊕◯ (zwei RCTs, Cluster-RCT, mehrere ITS): Eine **operationalisierte Indikationsliste** auf dem Laborauftrag, kombiniert mit Erstattungsbindung (KVB) und Peer-Feedback, ist wirksam. Ein Informationstext allein reicht nicht. Das stützt den Nutzen der Positiv-/Negativliste in Abschnitt 6.

### 3.3 Diagnostische Aussagekraft

- **Assay-Variabilität:**
  - VDSP-Ringversuch: Nur ca. 50 % der Immunoassays erfüllen das VDSP-Kriterium (≤ 5 % Bias) (34435207; Koautoren sind Herstellermitarbeiter, NIH-gefördert).
  - Drei Immunoassays gegen LC-MS/MS zeigen systematische Über- bzw. Unterschätzung und unterschiedliche Fehlklassifikation an 30/50/75 nmol/L (42796968; COI „keine“, aber **Förderung durch Beckman Coulter**).
  - 25(OH)D2 wird von einzelnen Assays nur zu 44–52 % erfasst. Das ist relevant unter Ergocalciferol-Therapie (33636826).
  - Projektintern: bis 33 % Bias (42650916).
- **Grenzwert-Abhängigkeit:** Je nach Schwelle (75 vs. 50 vs. 30 nmol/L) werden 70 %, 50 % oder 10 % als „mangelhaft“ klassifiziert (40520653). Ein Einzelwert nahe der Schwelle ist damit kaum entscheidungsrelevant.
- **Saisonalität:** Sommer- und Winterwerte unterscheiden sich in Mitteleuropa typischerweise um 20–30 nmol/L (nicht systematisch recherchiert, Evidenzlücke). Ein Spätsommerwert überschätzt den Winterstatus.
- **Vortestwahrscheinlichkeit:** Bei unselektierten Erwachsenen in Deutschland liegt ein Wert < 30 nmol/L bei ca. 15 % vor (RKI-Daten, siehe Entwurf). Der positive prädiktive Wert eines „niedrigen“ Einzelwerts für einen behandlungsbedürftigen Mangel ist gering, für Osteomalazie sehr gering. Klinisch relevante Mangelzustände (Rachitis, Osteomalazie) gehen fast immer mit Veränderungen von **AP, Ca, P und PTH** einher (42865399, 33762518, 20724326). Diese Basislaborwerte sind die besseren Filter.

**Konsequenz:** Ein Test, der nur bestätigt, dass eine Prophylaxe sinnvoll wäre, ist immer schlechter als die Prophylaxe selbst. Ein Test lohnt nur bei hoher Vortestwahrscheinlichkeit für einen schweren Mangel, bei Dosissteuerung oder bei Intoxikationsverdacht.

## 4 Evidenz je Kandidaten-Indikation (Kurzfassung)

### 4.1 Unspezifische Beschwerden

**Schmerz und Fibromyalgie**
- Metaanalyse 2025 (41156485): SMD −0,85 für Schmerz. Kleine, heterogene RCTs, breite KI. COI keine, öffentliche Förderung.
- Ältere, chronischer Schmerz, RCT (30401610): kein Effekt, **auch nicht bei Ausgangswert < 20 ng/mL**.
- Dovid-RCT Primärversorgung Frankreich (36737404, Letter): kein Nutzen. Stiftungsförderung.
- Metaanalyse 2017 zu chronischem unspezifischem Schmerz (26861032): kein konsistenter Effekt.
- → Der Ausgangswert modifiziert den Effekt nicht. Der Test ändert das Management nicht.

**Depression**
- Metaanalyse 2024 (37852593): Effekt nur bei 25(OH)D > 50 nmol/L, **nicht** bei Mangel. Ein niedriger Wert identifiziert also gerade nicht die Responder.
- FIND-RCT (41506003; Autoren mit Reisekosten von Abiogen) und VITAL-DEP (37378490): keine Prävention.
- RCT bei Mangel (32945627): keine Wirkung auf Depression.
- → C.

**Müdigkeit, ME/CFS**
- Einziger positiver RCT (41683343): Post-COVID/Post-Vakzin, offen, n = 85, japanische Fachgesellschaft für Impfkomplikationen als Förderer → hohes Bias-Risiko. Nicht generalisierbar.
- → C.

**Haarausfall**
- Nur Fall-Kontroll-Assoziationen (32772238, 29241789, 29633370): OR 4,1, I² > 80 %.
- Therapiestudien mit **topischem bzw. intraläsionalem** Vitamin D (40814988) sind spiegelunabhängig.
- → C.

**Infektanfälligkeit**
- IPD-Metaanalysen (projektintern, Evidenzsynthese): kleiner Effekt täglicher Gaben, nicht spiegelstratifiziert verwertbar.
- → C (bzw. Prophylaxe nach E-Empfehlungen, ohne Test).

### 4.2 Muskuloskelettal

**Osteoporose-Basisdiagnostik**
- DVO: „in ausgewählten Fällen“.
- Ohne Ca-, P- oder AP-Auffälligkeit und ohne Malabsorptionshinweis ändert der Wert nichts: Calcium + 800–1000 IE/d sind ohnehin Standard → **B**.
- Mit Auffälligkeit → **A**.

**Vor Antiresorptiva**
- Denosumab-Hypokalzämie in 6–7 % der Fälle, schwer in ca. 1 % (37750930, 31838550).
- Prädiktoren sind **Ausgangs-Calcium und Kreatinin/eGFR** (31838550: 25(OH)D *kein* unabhängiger Prädiktor; 37750930: Insuffizienz als Risikofaktor; Autor mit Amgen-Honoraren).
- Weitere Risikofaktoren: CKD (36970786), PPI/H2-Blocker (42419924), hoher Knochenumsatz (27980413).
- → Calcium, Kreatinin und Albumin sind Pflicht. 25(OH)D ist **A nur bei** eGFR < 30, Malabsorption, Hypokalzämie oder hohem Umsatz/Tumorpatienten. Sonst **B**: empirische Gabe von ≥ 800–1000 IE/d (bzw. Aufsättigung) ab 2 Wochen vor der Erstgabe.
- Orale Bisphosphonate → B.

**Stürze/Ältere ≥ 75 J.**
- ES2024 empfiehlt empirische Gabe → B.

**Kinder mit Beinfehlstellung**
- Genu varum bis ca. 2 J. und Genu valgum 3–7 J. sind physiologisch → C.
- Pathologisch (progredient, asymmetrisch, nach dem 2. Lj. persistierend, Kleinwuchs, Metaphysenauftreibung, Risiko durch fehlende Prophylaxe, vegane/Migranten-Ernährung) → **A** im Rachitis-Panel (AP, Ca, P, PTH, 25(OH)D, Röntgen).
- AP korreliert mit dem Schweregrad (33762518). AP + P als Case-Finding-Filter sind spezifisch (42865399). AP als Screening hat bei voll gestillten Kindern ohne Prophylaxe einen PPV von 40 % (20724326).
- **Isolierter 25(OH)D-Wert ohne AP/P ist nicht ausreichend:** Phosphopenische Rachitiden (XLH) haben normale Werte.

**Erhöhte AP**
- Erst Isoenzym oder GGT zur Herkunftsklärung. Knöcherne AP ohne andere Erklärung (Fraktur, Wachstum, M. Paget) → A.

### 4.3 Laborkonstellationen

- **Hypokalzämie, Hypophosphatämie, erhöhtes PTH** → A (K). ES2024 nennt Hypokalzämie explizit.
- **Hyperkalzämie** → A (K): 25(OH)D bei supprimiertem PTH; 1,25(OH)₂D bei Verdacht auf granulomatöse Erkrankung oder Lymphom; CYP24A1.
- Vitamin-D-Toxizität macht in Hyperkalzämie-Kohorten bis 20 % aus (42245902; Indien, Megadosen i. m.). In Europa ist Calcifediol der Treiber (42145024).

### 4.4 Malabsorption und Bariatrie

- Bariatrie-Kohorten zeigen hohe präoperative Mangelraten bei Untertestung (26942421).
- Postoperativ führt die Standarddosis (< 800 IE) nicht zur Korrektur (29288249).
- Präoperativer Mangel ist mit Osteopenie und Osteoporose assoziiert (41936529: OR 2,0–2,5, absolute Differenz 1 %, Frakturen nicht erhöht).
- → **A** für Dosistitration; Evidenz für Outcome-Nutzen ⊕◯◯◯.
- Analog: Zöliakie bei Diagnose, CED mit Resektion/Steroiden, exokrine Pankreasinsuffizienz, CF, Kurzdarm, cholestatische Lebererkrankung.

### 4.5 CKD

- Metaanalyse von 128 RCTs (37356648): Vitamin-D-Therapie senkt PTH/AP, **keine** Senkung der Mortalität, Frakturen unsicher.
- Nativ-D wirkt auf PTH inkonsistent (33895867).
- → Kategorie **A (Leitlinienkonsens KDIGO, GKV-Beispiel)** ab G3b bzw. bei erhöhtem PTH, da das Ergebnis Teil der PTH-Interpretation ist (sekundärer HPT: nutritiv vs. renal). Patientenrelevanter Nutzen ⊕◯◯◯.
- G1–G3a ohne PTH-Erhöhung → B.

### 4.6 Medikamente

- Enzyminduzierende Antiepileptika, Rifampicin, Langzeit-Glukokortikoide, Efavirenz, Colestyramin/Orlistat, Azole: Datenlage nur zu Spiegelsenkung.
- Standard ist die empirische Prophylaxe, ggf. höher dosiert (1000–2000 IE/d) → **B**.
- A bei Knochenschmerzen, AP-Erhöhung, Frakturen oder Hypokalzämie.

### 4.7 Kontrollen

- Unter Prophylaxedosis ≤ 2000 IE/d → **C**. 57 % der Retests erfolgen bei Normalbefund, 12 % vor 3 Monaten (34271597, 40806133). Gezielte Retest-Beschränkung reduziert solche Tests um 48–61 % (37131103).
- Nach therapeutischer Hochdosis (Osteomalazie, Malabsorption, Bariatrie, CKD, Hypoparathyreoidismus) → **A**, frühestens nach 8–12 Wochen (Steady State), mit derselben Methode.

### 4.8 Hochdosis- und Calcifediol-Selbstmedikation

- Toxizität ist selten und korreliert schlecht mit dem Spiegel (29346630).
- Erster Schritt ist **Calcium**. 25(OH)D ist A bei Hyperkalzämie, Nierenfunktionsverschlechterung oder Intoxikationssymptomen, bei Säuglingen/Kindern nach Dosierfehler sowie bei Dosen ≥ 10 000 IE/d über Wochen oder bei Calcifediol im Kurzintervall.
- Bei 4000 IE/d ohne Symptome → Dosis reduzieren statt testen (C).

### 4.9 Schwangerschaft, Kinder ohne Symptome, Adipositas, dunkle Haut, Pflegeheim

- ES2024: gegen Routinetest, empirische Prophylaxe → B bzw. C.

### 4.10 Patientenwunsch

- Kein medizinischer Grund → C. GKV: IGeL (KVB 02/2026).
- Informationsmaterial für Patienten verstärkt den Effekt der Deimplementierung (34407963). Patienten-Arzt-Beziehung bleibt erhalten (34991573, Mixed Methods).

## 5 Entscheidungstabelle

Kategorien:
- **A** – Test indiziert, das Ergebnis ändert das Management
- **B** – Test entbehrlich, empirische Gabe ist gleich gut und billiger
- **C** – Test nicht indiziert
- **D** – unklar

Evidenzsicherheit bezieht sich auf den Nutzen der testbasierten Strategie.

| # | Situation | Kat. | Begründung | Evidenzsicherheit | Quellen (PMID/DOI) | COI-Hinweis |
|---|---|---|---|---|---|---|
| 1 | Klinischer Verdacht auf Rachitis (Skelettdeformität, Auftreibungen, Gedeihstörung, hypokalzämische Krampfanfälle) | **A** | Differenzialdiagnose nutritiv vs. phosphopenisch vs. VDDR; Dosis und Kontrolle | K (⊕⊕◯◯ diagnostisch) | 26745253; 42865399; 33762518; 24564040 | Konsens mit Industriebezug einzelner Autoren; Studien ohne COI |
| 2 | Kind mit Beinfehlstellung, **pathologisch** (progredient, asymmetrisch, > 2 J. persistierendes Genu varum, Kleinwuchs, Risikoernährung/keine Prophylaxe) | **A** | Nur als Panel AP + Ca + P + PTH + 25(OH)D + Röntgen | ⊕⊕◯◯ | 33762518; 20724326; 42865399 | k. A. / keine |
| 3 | Kind mit **physiologischer** Beinachse (Genu varum < 2 J., Genu valgum 3–7 J., symmetrisch) | **C** | Normvariante; Prophylaxe gemäß Alter | K | 26745253 | – |
| 4 | Verdacht auf Osteomalazie (Knochenschmerz mit Druckschmerz, proximale Myopathie, Looser-Zonen, Watschelgang) | **A** | Diagnose und Dosis (Hochdosis), Verlaufskontrolle | K | 21646368; NICE CKS (V) | ES2011: Erstautor mit COI |
| 5 | Erhöhte AP (knöchern, ungeklärt) | **A** | Mangel als behandelbare Ursache; zuvor Herkunft klären (GGT/Isoenzym) | ⊕⊕◯◯ | 42865399; 20724326 | keine |
| 6 | Hypokalzämie | **A** | ES2024-Beispiel einer etablierten Indikation; Ursachenabklärung zusammen mit PTH und Mg | K | 38828931 | – |
| 7 | Hypophosphatämie oder erhöhtes PTH (sekundärer HPT) | **A** | Nutritiv vs. renal vs. FGF23; Therapiewahl | K | 26745253; 33895867 | keine |
| 8 | Primärer Hyperparathyreoidismus | **A** | Mangel verfälscht PTH und verstärkt Knochenverlust; Repletion vor OP-Entscheidung | ⊕◯◯◯ | PHPT-Workshop 2022 (V) | Workshop-Autoren teils mit Industriebezug |
| 9 | Hyperkalzämie (ungeklärt) | **A** | 25(OH)D bei supprimiertem PTH; 1,25(OH)₂D bei Granulom/Lymphom; Intoxikation erkennen | K / ⊕⊕◯◯ | 42245902; 42145024; 29346630 | keine / k. A. |
| 10 | Verdacht auf Intoxikation (≥ 10 000 IE/d über Wochen, Calcifediol im Kurzintervall, Dosierfehler bei Kindern, Symptome) | **A** | Zuerst Calcium und Kreatinin; Spiegel zur Steuerung der Karenz | ⊕⊕◯◯ | 42145024; 40871642; 29346630; 36932749 | keine |
| 11 | Selbstmedikation 1000–4000 IE/d ohne Symptome | **C** | Unterhalb UL bzw. an der UL; Beratung/Dosisreduktion statt Test | K | BfR 12/2025; 40871642 | – |
| 12 | Malabsorption: Zöliakie (bei Diagnose), CED mit Resektion/Steroiden, exokrine Pankreasinsuffizienz, CF, Kurzdarm, cholestatische Lebererkrankung | **A** | Standarddosis oft unzureichend; Titration | ⊕◯◯◯ | 21646368; CF/ECCO (V) | ES2011 COI |
| 13 | Bariatrische OP (präoperativ, postoperativ nach 3, 6, 12 Monaten, dann jährlich) | **A** | Titration nötig (< 800 IE unwirksam); Mangel mit Osteopenie assoziiert | ⊕◯◯◯ (Outcome); ⊕⊕◯◯ (Spiegel) | 29288249; 26942421; 41936529 | k. A. |
| 14 | CKD G3b–G5D oder CKD mit erhöhtem PTH | **A** | Teil der CKD-MBD-Diagnostik; GKV-Beispiel; Mortalitätsnutzen nicht belegt | ⊕◯◯◯ | KDIGO 2017 (V); 37356648; 33895867 | keine |
| 15 | CKD G1–G3a ohne PTH-Erhöhung | **B** | Prophylaxe wie Allgemeinbevölkerung | ⊕◯◯◯ | 37356648 | – |
| 16 | Hypoparathyreoidismus (Therapie mit aktivem D-Hormon) | **A** | Zielwert > 50 nmol/L; Wechselwirkung mit Calcitriol-Dosis | K | ESE 2022/2025 (V) | ESE-Autoren teils mit Industriebezug |
| 17 | Granulomatöse Erkrankung (Sarkoidose) **vor** geplanter Supplementierung | **D** | Hyperkalzämie-Risiko; Ca/Kalziurie wichtiger als 25(OH)D; 1,25(OH)₂D ggf. aussagekräftiger | ⊕◯◯◯ | 21646368 | ES2011 COI |
| 18 | Osteoporose-Basisdiagnostik **ohne** Ca-, P- oder AP-Auffälligkeit und ohne Malabsorptionshinweis | **B** | Calcium + 800–1000 IE/d sind ohnehin Standard | ⊕◯◯◯ | DVO 2023; 38828931 | – |
| 19 | Osteoporose **mit** Auffälligkeit (Hypokalzämie, AP↑, PTH↑, Frakturen trotz Therapie, Malabsorption) | **A** | Sekundäre Ursache, Osteomalazie-Ausschluss | K | DVO 2023 | – |
| 20 | Vor oralem Bisphosphonat | **B** | Empirische Co-Medikation | K | NICE CKS/NOS (V) | – |
| 21 | Vor Denosumab/Zoledronat, **ohne** Risikofaktor | **B** | Pflicht: Ca, Kreatinin, Albumin; empirische Gabe ≥ 2 Wochen vor Erstgabe; 25(OH)D nicht unabhängig prädiktiv | ⊕⊕◯◯ | 31838550; 37750930; 42419924 | 37750930: Autor mit Amgen-Honoraren |
| 22 | Vor Denosumab/Zoledronat **mit** eGFR < 30, Malabsorption, Hypokalzämie, hohem Umsatz oder Tumordosis | **A** | Schwere Hypokalzämie vermeiden; Repletion vor Erstgabe | ⊕⊕◯◯ | 36970786; 37750930; 27980413 | gemischt |
| 23 | Stürze, Gebrechlichkeit, ≥ 75 J., Pflegeheim | **B** | Empirisch 800 IE/d täglich (E7) | ⊕⊕◯◯ | 38828931 | – |
| 24 | Medikamente (enzyminduzierende Antiepileptika, Rifampicin, Langzeit-Glukokortikoide, Efavirenz, Colestyramin, Orlistat, Azole) ohne Symptome | **B** | Prophylaxe ggf. 1000–2000 IE/d | ⊕◯◯◯ | 21646368 | ES2011 COI |
| 25 | Wie 24 **mit** Knochenschmerz, Frakturen, AP↑ oder Hypokalzämie | **A** | Osteomalazie-Abklärung | K | – | – |
| 26 | Schwangerschaft/Stillzeit ohne Symptome | **C** | ES2024: gegen Routinetest; Prophylaxe (E9) | ⊕◯◯◯ | 38828931 | – |
| 27 | Säuglinge und gesunde Kinder/Jugendliche | **C** | Prophylaxe ohne Test | ⊕⊕◯◯ | 26745253; 37197895 | keine |
| 28 | Adipositas, dunkle Haut, wenig Sonne, Veganer (asymptomatisch) | **B** | Risikofaktor → empirische Prophylaxe, kein Test | ⊕◯◯◯ | 38828931 (Q13/14) | – |
| 29 | Müdigkeit/Erschöpfung, auch ME/CFS | **C** | Kein spiegelstratifizierter Nutzen; positiver RCT mit hohem Bias-Risiko | ⊕◯◯◯ | 41683343 | Förderung durch Impfkomplikations-Fachgesellschaft |
| 30 | Diffuse Schmerzen/Fibromyalgie | **C** | Ausgangswert modifiziert den Effekt nicht; Metaanalyse heterogen | ⊕◯◯◯ | 41156485; 30401610; 36737404; 26861032 | keine / k. A. |
| 31 | Depression/Angst | **C** | Effekt, wenn überhaupt, bei > 50 nmol/L; Prävention negativ | ⊕⊕◯◯ | 37852593; 41506003; 37378490; 32945627 | 41506003: Reisekosten von Abiogen |
| 32 | Infektanfälligkeit | **C** | Allenfalls Prophylaxe gemäß Altersgruppe | ⊕⊕◯◯ | Projekt-Evidenzsynthese | – |
| 33 | Haarausfall (diffus, Alopecia areata) | **C** | Nur Fall-Kontroll-Assoziation; Therapie spiegelunabhängig | ⊕◯◯◯ | 32772238; 29241789; 40814988 | k. A. / keine |
| 34 | Chronische Erkrankung ohne Bezug zum D-Stoffwechsel (Asthma, Diabetes, Hypertonie, MS, Tumor allgemein) | **C** | KVB: kein Grund; ES2024 | ⊕◯◯◯ | 38828931; KVB 02/2026 | – |
| 35 | Patientenwunsch/Check-up | **C** | IGeL; Patienteninformation hilft | ⊕⊕⊕◯ (Deimplementierung) | 34407963; 42640164; 34991573 | k. A. |
| 36 | Kontrolle unter Prophylaxedosis (≤ 2000 IE/d) | **C** | Kein Steuerungsbedarf; häufigste Überversorgung | ⊕⊕⊕◯ (Überversorgung) | 34271597; 37131103; 40806133 | keine / k. A. |
| 37 | Kontrolle nach therapeutischer Hochdosis (Indikation A) | **A** | Nach ≥ 8–12 Wochen, dieselbe Methode, Saison beachten | K | NICE CKS (V) | – |
| 38 | Wiederholung < 3 Monate nach Therapiebeginn | **C** | Kein Steady State | K | 37131103; 34271597 | – |
| 39 | Vor elektiven Operationen (Wirbelsäulen-, Fußchirurgie) | **D** | Nur Assoziationsstudien (z. B. 41066612, 41836141), kein Interventionsnachweis | ⊕◯◯◯ | 41066612; 41836141 | gemischt |
| 40 | Athleten/Rekruten (Stressfrakturen) | **D** | Assoziation ja; RCT mit Gabe ohne Spiegelsteuerung (41978289) → eher B | ⊕⊕◯◯ | 42226402; 41978289 | gemischt |

## 6 Formulierungsvorschlag E14/E15

> **E14 ⇓⇓ (A)** – Bei Personen ohne eine der in Tabelle 6.0 (Positivliste) genannten Indikationen **soll keine** 25(OH)D-Bestimmung erfolgen. Das gilt für das Screening, vor oder während einer präventiven Supplementierung (≤ 2000 IE/d) und für die Abklärung unspezifischer Beschwerden. Zugehörigkeit zu einer Risikogruppe (Alter, Schwangerschaft, Adipositas, dunkle Haut, geringe Sonnenexposition, Pflegeheim, vegane Ernährung) begründet eine **empirische Prophylaxe**, keine Bestimmung.
> *Evidenz:* kein RCT zeigt Nutzen einer testbasierten Strategie (ES2024, ⊕◯◯◯). 56–76 % der Bestimmungen erfolgen ohne Indikation, mit Folgekaskaden (40806133, 35998953, 32675268; ⊕⊕⊕◯). Assay- und Saisonvariabilität (34435207, 42796968). Indikationsgebundene Anforderung reduziert Überdiagnostik ohne Qualitätsverlust (42640164, 34407963, 28401116; ⊕⊕⊕◯).

> **E15 ⇑⇑ (A, Expertenkonsens)** – Eine 25(OH)D-Bestimmung **soll** erfolgen, wenn das Ergebnis die Diagnose, die Dosis oder die Sicherheit einer Behandlung ändert. Das sind ausschließlich die Situationen der Positivliste.

**Tabelle 6.0 – Positivliste (Bestimmung indiziert)**

1. **Klinischer Verdacht auf Rachitis oder Osteomalazie:** Skelettdeformität, pathologische Beinachse, Knochenschmerz, proximale Myopathie, hypokalzämischer Krampfanfall. Immer zusammen mit Ca, P, AP und PTH.
2. **Laborauffälligkeit:** Hypokalzämie, Hypophosphatämie, ungeklärt erhöhte (knöcherne) AP, erhöhtes PTH, primärer Hyperparathyreoidismus.
3. **Ungeklärte Hyperkalzämie oder Verdacht auf Vitamin-D-Intoxikation:** Dosierfehler, ≥ 10 000 IE/d über Wochen, Calcifediol in kurzen Intervallen, Hyperkalzämie-Symptome. Zuerst Calcium und Kreatinin.
4. **Malabsorption und bariatrische Operation:** Zöliakie bei Diagnose, CED mit Resektion oder Steroidtherapie, exokrine Pankreasinsuffizienz, CF, Kurzdarm, cholestatische Lebererkrankung; vor und nach bariatrischer OP (3, 6, 12 Monate, dann jährlich).
5. **CKD G3b–G5D oder CKD mit erhöhtem PTH;** Hypoparathyreoidismus unter aktivem Vitamin D.
6. **Vor Denosumab oder Zoledronat bei erhöhtem Hypokalzämie-Risiko:** eGFR < 30, Malabsorption, Ausgangs-Hypokalzämie, hoher Knochenumsatz, onkologische Dosierung.
7. **Osteoporose oder Medikation mit Wirkung auf den D-Stoffwechsel *mit* Zusatzbefund** (Hypokalzämie, AP↑, PTH↑, Frakturen unter Therapie).
8. **Verlaufskontrolle nur nach therapeutischer Hochdosis** in einer der Situationen 1–7: frühestens nach 8–12 Wochen, mit derselben Methode und unter Berücksichtigung der Jahreszeit.

**Tabelle 6.0b – Negativliste (keine Bestimmung)**

- **Empirische Prophylaxe statt Test** (Kategorie B):
  - Ältere ≥ 75 J., Stürze, Pflegeheim
  - Schwangere und Stillende
  - Säuglinge, Kinder und Jugendliche
  - Adipositas, dunkle Haut, geringe Sonnenexposition, vegane Ernährung
  - Osteoporose-Basisdiagnostik ohne Zusatzbefund
  - Vor oralen Bisphosphonaten
  - Vor Denosumab/Zoledronat ohne Risikofaktor: hier aber Calcium und Kreatinin bestimmen
  - Medikamente, die den D-Stoffwechsel beeinflussen, ohne klinische Zeichen
  - CKD G1–G3a ohne PTH-Erhöhung
- **Nicht indiziert** (Kategorie C):
  - Müdigkeit/Erschöpfung, diffuse Schmerzen/Fibromyalgie, Depression/Angst, Infektanfälligkeit, Haarausfall
  - Chronische Erkrankungen ohne Bezug zum Vitamin-D-Stoffwechsel (z. B. Asthma, Diabetes, Hypertonie)
  - Check-up oder Patientenwunsch (IGeL)
  - Kontrollen unter Prophylaxedosis bis 2000 IE/d
  - Wiederholung innerhalb von 3 Monaten
  - Asymptomatische Selbstmedikation bis 4000 IE/d (Beratung statt Test)
- **Unklar, Einzelfallentscheidung** (Kategorie D): Sarkoidose vor Supplementierung, präoperativ vor elektiven Knochen-OPs, Leistungssportler.

> **E15a ⇑ (B)** – Bei Anforderung **sollte** die Indikation aus der Positivliste auf dem Laborauftrag angegeben werden. Labore und Praxisverwaltungssysteme **sollten** eine indikationsgebundene Anforderung (Auswahlliste statt Freitext, kein Reflex- oder Profiltest) und eine Sperre für Wiederholungen < 3 Monate umsetzen. *Evidenz:* 37131103, 28339692, 41314418, 40520653 (⊕⊕◯◯–⊕⊕⊕◯). Information allein ist unwirksam (36018731, 33356446).

**Hinweis zur Konsistenz:** Diese Fassung ersetzt den bisherigen E15-Spiegelpunkt „Osteoporose-Basisdiagnostik in ausgewählten Fällen“ durch die operationalisierten Punkte 6 und 7. Das DVO-Kriterium „ausgewählte Fälle“ wird so konkretisiert. Positivliste Punkt 5 ist mit dem GKV-Beispiel „Niereninsuffizienz“ (KVB) vereinbar.

## 7 Limitationen und offene Punkte

- Mit „(V)“ markierte Leitlinienpassagen (NICE CKS, KDIGO, ESE, ASMBS/BOMSS, PHPT-Workshop, Belgian Bone Club, Choosing Wisely, „Klug entscheiden“, AGA/ECCO/CF) sind sinngemäß wiedergegeben. Wortlaut, Jahr und Empfehlungsgrad müssen vor der Konsentierung am Original geprüft werden. Die Zuordnung von „Klug entscheiden“ zur DGIM-Endokrinologie ist besonders unsicher.
- Für keine A-Indikation gibt es Outcome-RCTs („test vs. no test“). Die A-Kategorie beruht auf diagnostischer Logik (K) und Surrogaten.
- Saisonalität wurde nicht systematisch recherchiert. Schwellenwerte bei Antiresorptiva sind nicht validiert.
- COI-Angaben stammen nur aus PubMed. Ein Volltext-Abgleich (wie im Projekt-COI-Register) steht für die neuen PMIDs aus.
- Die Grenze „≥ 10 000 IE/d“ für Intoxikationsverdacht ist eine pragmatische Konsensschwelle (10-fache Tagesbedarfsdosis, 2,5-fache UL), keine evidenzbasierte.
