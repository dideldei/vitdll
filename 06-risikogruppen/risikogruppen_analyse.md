# Risikogruppen für Vitamin-D-Mangel: kritische Evidenzprüfung

*Stand: 26.10.2026 · Arbeitsdokument zur Leitlinie „Vitamin D zur Prävention“ · erstellt in einer Nebensession, ohne Änderungen an `03-evidenz/` oder `04-leitlinie/`*

## 1 Fragestellung und Methode

Der Entwurf v0.2 (E3, E5, Algorithmus) empfiehlt eine Supplementierung, die „erwogen werden kann“, wenn ein **Risikoprofil** vorliegt: dunkle Haut, verhüllende Kleidung, überwiegender Aufenthalt in Innenräumen, vegane Ernährung. Für jede Gruppe, die in Leitlinien als Risikogruppe genannt wird, prüft dieses Dokument getrennt:

- **(a)** Risiko für einen niedrigen 25(OH)D-Spiegel (Surrogat),
- **(b)** Risiko für eine tatsächliche **Mangelerkrankung** (Rachitis, Osteomalazie, Hypokalzämie/Tetanie, sekundärer Hyperparathyreoidismus mit Knochenfolgen, mangelbedingte Fraktur),
- **(c)** belegten **Endpunktnutzen** einer Supplementierung in genau dieser Gruppe.

**Quellen:** Volltext ES2024 (PMID 38828931), Global Rickets Consensus 2016 (PMID 26745253), DGE/BfR-FAQ 12/2025, DVO-S3 2023, NICE PH56/SACN 2016, IOM 2011, EFSA 2016. Dazu eine gezielte PubMed-Recherche über E-Utilities (`tools/pubmed.py`, Funktionen `esearch`/`efetch`; Abfragen und Rohtreffer liegen im Scratchpad dieser Session und werden nicht archiviert). Eingeschlossen sind nur Beobachtungsstudien oder höhere Designs. Fallberichte und narrative Reviews dienen höchstens als Hinweis auf Zitierketten. Alle PMIDs unten sind per efetch verifiziert; der COI-Eintrag stammt aus dem PubMed-Feld *CoiStatement*.

**Einstufung der Sicherheit (GRADE-orientiert):** ⊕⊕⊕⊕ hoch · ⊕⊕⊕◯ moderat · ⊕⊕◯◯ niedrig · ⊕◯◯◯ sehr niedrig.

**Herkunft der Zuschreibung:** **D** = Daten zum Endpunkt · **S** = nur Spiegeldaten · **P** = physiologische Plausibilität · **T** = Tradition bzw. Zitierkette

**Bewertung:**
- **evidenzbasiert** = (b) mindestens niedrig belegt **und** (c) oder ein etablierter Präventionseffekt
- **plausibel** = (a) belegt, (b) nur indirekt, (c) fehlt
- **nicht belegt** = auch (a) schwach, confoundet oder nur scheinbar

## 2 Kernbefunde

1. **Erkrankungsrisiko und Spiegelrisiko fallen weit auseinander.** In Hocheinkommensländern ist nutritive Rachitis selten: UK 0,48/100.000 Kinder < 16 J. pro Jahr (1,39 bei < 5 J.) [31949032]; Norwegen 0,3/10.000 Personenjahre bei < 5 J. [28554929]; Olmsted County 24/100.000 bei < 3 J. [23374621]; Neuseeland 2,2/100.000 [26122859]; Australien 4,9/100.000, davon 75 % Geflüchtete [22509879]. Gleichzeitig haben in Deutschland **30 % der Erwachsenen** < 30 nmol/l (DEGS1, RKI) [36654825]. Ein Spiegel unter der Schwelle ist demnach kein Krankheitsbefund. Die Schwellen sind zudem assayabhängig: Nach VDSP-Standardisierung verschiebt sich die Prävalenz deutlich [29980236].
2. **Die Erkrankungsfälle konzentrieren sich in einer Schnittmenge:** junges Kind (< 3 J.), ausschließlich gestillt **ohne** die empfohlene Prophylaxe (UK 78 %, Frankreich 89 %, NZ 100 %), Migrations- oder Fluchthintergrund, dunkle Haut, oft niedrige Kalziumzufuhr [31949032; 33120384; 26122859; 22509879; 28554929]. Der vermeidbare Hauptfaktor ist die **fehlende Säuglingsprophylaxe**, nicht der Hauttyp an sich.
3. **Kalzium und Vitamin D wirken zusammen.** Bei niedriger Kalziumzufuhr steigt der 25(OH)D-Bedarf zur Rachitisprävention [33742199]. In Nigeria war Kalzium allein wirksam [22373953; 24748637]. Ein reines „Vitamin-D-Risikoprofil“ blendet diese Ursache aus.
4. **Bei Erwachsenen ohne Indikation fehlt Endpunktnutzen auch in vermuteten Risikountergruppen.** VITAL (n = 25.871, 20 % Schwarze) fand keinen Frakturnutzen und **keine Effektmodifikation** nach Ethnie, BMI oder Ausgangs-25(OH)D [35939577]. D-Health fand ebenfalls keinen Frakturnutzen [37011645]. ES2024 konnte für dunkle Haut und Adipositas keine Studie mit klinischen Endpunkten identifizieren (Q13/Q14, ⊕◯◯◯). Die Formulierung von ES2024, Betroffene könnten „rationally choose“ (dunkle Haut, „housebound“, Kleidungsstil), ist ausdrücklich ein **Plausibilitätsurteil**, keine Evidenz (ES2024 Volltext, Abschnitt Erwachsene 19–49 J.).
5. **Bei „dunkler Haut“ und „Adipositas“ gibt es starke Hinweise, dass der niedrige Gesamtspiegel den Status schlecht abbildet:**
   - *Dunkle Haut:* Schwarze Amerikaner haben niedrigeres Gesamt-25(OH)D und niedrigeres DBP, aber ähnliches bioverfügbares 25(OH)D und eine **höhere** Knochendichte [24256378]. Biopsien zeigen keine schlechtere Mineralisation [36588780]. Einschränkung: Der DBP-Befund ist assayabhängig, weil der monoklonale Assay polymorphieabhängig misst [26161453]. Die Autoren von 24256378 halten zudem ein Patent auf das Messprinzip „bioverfügbares D“ (**COI**).
   - *Adipositas:* Der niedrigere Spiegel lässt sich vollständig durch volumetrische Verdünnung erklären [22262154]. In VITAL steigen die Spiegel unter Gabe bei hohem BMI weniger an [36648947], ohne dass ein Endpunktnachteil oder ein Unterschied im Endpunktnutzen belegt wäre [35939577].
6. **Vegane Ernährung:** Spiegel moderat niedriger (EPIC-Oxford: 56 vs. 77 nmol/l; < 25 nmol/l nur 1–8 %) [20854716]. Das Hüftfrakturrisiko ist erhöht (HR 2,31; +15/1.000 in 10 J.) [33222682]. Kausal ist das **nicht** Vitamin D zuzuordnen: Kalzium, Protein, BMI und B12 sind mögliche Confounder, und der Effekt schwächt sich nach BMI-Adjustierung ab. Eine Interventionsstudie zum Frakturendpunkt fehlt. Die Zuschreibung „vegan = Vitamin-D-Risiko“ wird inzwischen auch öffentlich bestritten [41474403, Kommentar, kein Evidenzgrad].
7. **Verhüllende Kleidung / Indoor:** Auf Spiegelebene ist der Zusammenhang konsistent belegt, auch in Deutschland. Berlinerinnen türkischer Herkunft mit Verschleierung hatten im Mittel 14 nmol/l, ohne Verschleierung 25 nmol/l [30691420]. Daten zu Erkrankungen gibt es fast nur aus Fallserien bzw. Surveillance (18 % der Mädchen in der australischen Kohorte verschleiert) [22509879], zu Osteomalazie bei Erwachsenen in Europa nur Fallserien. Endpunktstudien fehlen. „Indoor“ ist bei **Pflegeheimbewohnern** endpunktbelegt (Chapuy, D+Ca, Hüftfraktur) [1331788], bei jüngeren Indoor-Erwachsenen nicht.
8. **Osteomalazie:** Die Hamburger Biopsiestudie (675 Autopsien) fand eine „unerwartet hohe“ Prävalenz von Mineralisationsdefekten [19594303]. Das ist das stärkste Argument dafür, dass ein Mangelstatus in Nordeuropa klinisch relevant sein kann. Einschränkungen: Autopsiekohorte, also selektiert; kein Interventionsnachweis; die daraus abgeleitete Schwelle von 75 nmol/l ist umstritten und wurde von ES2024 und IOM nicht übernommen.

## 3 Inventar und Bewertung

Spalte „Quellen“: wer die Gruppe nennt. Spalte „Herkunft“: worauf die Zuschreibung beruht (D/S/P/T, siehe Abschnitt 1).

| Gruppe | Quellen der Zuschreibung | (a) niedriger Spiegel | (b) Mangelerkrankung | (c) Endpunktnutzen der Gabe | Herkunft | Bewertung | Empfehlung für den Entwurf |
|---|---|---|---|---|---|---|---|
| **Säuglinge 0–12(–18) Mon.**, v. a. gestillt | alle (DGE, BfR, DGKED, Rickets-Consensus, ES2024 verweist, NICE, EFSA) | ⊕⊕⊕◯ (Muttermilch D-arm) | ⊕⊕⊕◯ Rachitis-Surveillance, Inzidenzgipfel < 3 J., Fälle fast nur ohne Prophylaxe [31949032; 33120384; 26122859] | ⊕⊕◯◯ Prophylaxe-Programme, historisch und Beobachtung, Rachitis fast verschwunden; RCT nicht ethisch | D | **evidenzbasiert** | beibehalten (stark). Schwerpunkt auf **Umsetzungstreue** der Prophylaxe; Fortführung bis 2. Frühsommer |
| **Kinder mit Migrations-/Fluchthintergrund, dunkler Haut, ausschließlich gestillt** | Rickets-Consensus, DGKED, NICE/SACN, ES2024 (Equity) | ⊕⊕⊕◯ | ⊕⊕◯◯ Surveillance: 81–98 % der Fälle aus dieser Gruppe [31949032; 22509879; 28554929]; Norwegen 3,1/10.000 PJ vs. 0,3 gesamt | ⊕◯◯◯ direkt; indirekt über Säuglingsprophylaxe ⊕⊕◯◯; Kalzium relevant [33742199] | D (Fallregister) + P | **evidenzbasiert für Kleinkinder (< 3–5 J.)**, nur plausibel für ältere Kinder | in E3 **nach Alter präzisieren**: für Kleinkinder (bis 3 J.) „sollte“, wenn die Prophylaxe nicht fortgeführt wird; zusätzlich Kalziumzufuhr prüfen. Neutrale Formulierung „geringe UV-Eigensynthese“ statt Herkunft |
| **Dunkle Haut (Erwachsene)** | DGE, BfR, NICE/SACN, ES2024 (Q13, Plausibilität), Entwurf E3/E5 | ⊕⊕⊕◯ für **Gesamt**-25(OH)D; für bioverfügbares D unsicher [24256378; 26161453] | ⊕◯◯◯; keine Endpunktdaten zu Osteomalazie; höhere BMD, keine schlechtere Histologie [24256378; 36588780] | ⊕⊕◯◯ **kein** Nutzen in VITAL-Subgruppe, keine Interaktion [35939577]; ES2024: keine Studie | S + P + T | **nicht belegt** (Erkrankung), für Spiegel konfundiert | als **eigenständiges** Kriterium für Erwachsene **streichen** bzw. nur in Kombination mit fehlender Sonnenexposition. Ausdrücklich keine Testung (wie E14). Stigmatisierungsrisiko benennen |
| **Verhüllende Kleidung** | DGE, BfR, NICE, ES2024 („clothing style“), Entwurf | ⊕⊕◯◯ konsistent, auch DE [30691420] | ⊕◯◯◯ Fallserien, Surveillance-Anteil [22509879] | keine Daten | S + P | **plausibel** | zusammenführen mit „fehlende UV-Exposition der Haut“ (verhaltens-, nicht gruppenbezogen); „kann“ beibehalten |
| **Wenig Sonne / Indoor / immobil (< 75 J.)** | DGE (20 µg ohne Eigensynthese), BfR, NICE, IOM-Annahme minimaler Sonne | ⊕⊕◯◯ | ⊕◯◯◯ | keine Daten außerhalb von Pflegeheimen | P | **plausibel** | als **einziges** übergreifendes Kriterium behalten („dauerhaft kaum UV-Exposition der Haut“), „kann“ |
| **Pflegeheim / gebrechlich ≥ 75 J.** | DVO-S3, ES2024 (≥ 75), DGE, BfR | ⊕⊕⊕◯ | ⊕⊕◯◯ sek. HPT, Osteomalazie-Histologie [19594303] | ⊕⊕◯◯ Hüftfraktur (D + Ca) [1331788]; Cochrane: nur D + Ca, nicht D allein [24729336]; Meta-Analyse: D + Ca senkt Frakturen, D allein nicht [31860103] | D | **evidenzbasiert** (mit Kalzium bei niedriger Zufuhr) | beibehalten. Hinweis: Nutzen nur für **D + Ca** in Institutionen belegt |
| **Ältere ≥ 75 J. selbständig / im Freien aktiv** | ES2024 R6 (Mortalität) | ⊕⊕◯◯ | ⊕◯◯◯ | ⊕⊕⊕◯ kein Frakturnutzen in Bevölkerungs-RCTs [35939577; 37011645]; Mortalitätssignal unsicher | T + D (Mortalitäts-MA) | **nicht belegt** für Fitte | Entwurf folgt dem bereits (⇔). Beibehalten |
| **Vegane Ernährung** | DGE, BfR, Entwurf | ⊕⊕◯◯ moderat niedriger, schwerer Mangel selten [20854716] | ⊕◯◯◯; Frakturen erhöht, aber Kausalität für D unklar [33222682] | keine Daten | S + T | **plausibel** (Spiegel), Erkrankung **nicht belegt** | nicht als eigenständige Indikation führen. Stattdessen: Zufuhr über angereicherte Lebensmittel bzw. Referenzwert (DGE) plus Hinweis auf Kalzium und B12. „kann“ nur kombiniert mit fehlender Sonne |
| **Adipositas** | ES2024 (Q14), NICE, DGE-Hinweise, Entwurf (E14 ausgeschlossen) | ⊕⊕⊕◯ Gesamtspiegel, aber Verdünnung [22262154; 36648947] | ⊕◯◯◯ keine Hinweise auf mehr Osteomalazie | ⊕⊕◯◯ kein unterschiedlicher Nutzen in VITAL [35939577] | S + P | **nicht belegt** | **nicht** als Risikogruppe aufnehmen (Entwurf korrekt). Keine Testung, keine Dosisanpassung |
| **Schwangere** | ES2024 R3, DGE (Referenzwert), BfR, NICE | ⊕⊕◯◯ | ⊕◯◯◯ maternal; neonatale Hypokalzämie und Rachitis bei sehr niedrigem Status (Fallserien) | ⊕◯◯◯–⊕⊕◯◯; Cochrane 2024 nach Trustworthiness-Prüfung nur 10 Studien, Evidenz „very uncertain“ [39077939] | T + D (schwach) | **plausibel**, Nutzen unsicher | „sollte“ überdenken → **„kann“** bzw. Referenzzufuhr 20 µg. Abwertung der ES2024-Evidenz wegen der Cochrane-Neubewertung dokumentieren |
| **Hochrisiko-Prädiabetes** | ES2024 R10 | nicht spiegeldefiniert | entfällt | ⊕⊕◯◯ (siehe Entwurf E6) | D | eigene Endpunktfrage, **keine** Mangel-Risikogruppe | im Kapitel „Risikoprofil“ nicht mitführen (Entwurf trennt korrekt) |
| **Malabsorption / Bariatrie / CED / Zöliakie** | DVO, Fachgesellschaften, BOMSS, ES2024 (ausgeschlossen) | ⊕⊕⊕◯ | ⊕⊕◯◯ Osteomalazie, sek. HPT nach Bariatrie (Fallserien, Kohorten) | ⊕◯◯◯ Endpunkte; IBD-MA nur Spiegel bzw. Krankheitsaktivität [39742127; 36579768] | D (Pathophysiologie mit Kohorten) | **evidenzbasiert für (b)**, (c) unsicher | Indikationsgruppe (Hauptsession, `03-evidenz/indikationen/`). Kein Präventions-Risikoprofil |
| **CKD** | KDIGO, DVO | ⊕⊕⊕◯ | ⊕⊕⊕◯ sek. HPT/CKD-MBD (Krankheitsmechanismus) | ⊕◯◯◯ für natives D3 bei Frakturen; VITAL-eGFR ohne Nutzen [38265769, COI: Industrieberatung mehrerer Autoren] | D | Indikation, nicht Prävention | Indikationsgruppe (Hauptsession) |
| **Chronische Lebererkrankung** | Hepatologie-LL | ⊕⊕◯◯ | ⊕◯◯◯ hepatische Osteodystrophie (multifaktoriell) | ⊕◯◯◯ RCT-MA zu Laborparametern [40644459] | P + S | plausibel | Indikationsgruppe (Hauptsession) |
| **Antiepileptika, Glukokortikoide u. a. Medikamente** | DGKED (1.000 IE), DVO (GC) | ⊕⊕◯◯ Kinder unter Antiepileptika [32171475] | ⊕⊕◯◯ Frakturrisiko unter Antiepileptika [24780876], multifaktoriell; GC über Osteoporose | ⊕◯◯◯ | D (Assoziation) + P | plausibel; GC über DVO | Indikationsgruppe bzw. Verweis DVO |
| **Niedriger Sozialstatus** | RKI [36654825], ES2024 (Equity) | ⊕⊕◯◯ | ⊕◯◯◯ | keine Daten | S | Marker, kein Kriterium | nicht als Kriterium; Equity-Hinweis |

## 4 Kritische Querschnittsprüfung

**Zirkularität.** Die meisten Gruppen sind durch einen niedrigeren 25(OH)D-Spiegel definiert und werden dann mit derselben Variable als „Mangelrisiko“ begründet. Die Schwellen dahinter (30/50/75 nmol/l) stammen aus PTH-Plateau-, Kalziumabsorptions- und Histologiestudien in überwiegend weißen Kohorten. Sie sind assay- und standardisierungsabhängig [29980236], und für Kinder hängen sie von der Kalziumzufuhr ab [33742199]. Wer eine Gruppe über den Spiegel als „Risikogruppe“ bezeichnet, hat also nur gezeigt, dass ihr Spiegel niedriger ist. Belastbar wird die Zuschreibung erst über (b) und (c).

**Confounding und Messartefakte.**
- *Dunkle Haut:* Unterschiede bei DBP und bioverfügbarem D, höhere BMD, gleichzeitig Assayprobleme in beide Richtungen [24256378; 26161453; 36588780]. Die Hautpigmentierung verlangsamt die Synthese real, die Erkrankungsfolge im Erwachsenenalter ist aber nicht gezeigt.
- *Adipositas:* Verdünnung statt Mangel [22262154].
- *Vegan:* Der Frakturbefund ist konfundiert durch BMI, Kalzium und Protein [33222682].
- *Verhüllung und Migration:* Konfundiert mit Kalziumzufuhr, Stilldauer ohne Prophylaxe, Sozialstatus und Versorgungszugang.

**Zitierketten.** NICE/SACN, DGE, BfR und ES2024 nennen weitgehend dieselbe Liste: dunkle Haut, Kleidung, wenig Sonne, Ältere, Schwangere, Säuglinge. Die Liste lässt sich auf die Rachitis-Fallserien bei Kindern und die Physiologie der UV-Synthese zurückführen. Für Erwachsene wird sie fortgeschrieben, **ohne** eigene Endpunktdaten. ES2024 ist hier am transparentesten (⊕◯◯◯, „rationally choose“).

**Stigmatisierung und Ethnisierung.** Hautfarbe und Herkunft als Kriterien laden dazu ein, Gruppen zu markieren. Zudem verleiten sie zu Testung und Überdiagnose, die ES2024 und der Entwurf (E14) gerade vermeiden wollen. ES2024 nennt selbstidentifizierte Ethnie selbst einen „inaccurate and otherwise problematic proxy“. Empfohlen wird stattdessen eine **verhaltens- und expositionsbasierte** Formulierung: „Haut dauerhaft kaum UV-exponiert“, „Säugling ohne fortgeführte Prophylaxe“, „Zufuhr deutlich unter dem Referenzwert“.

**Übertragbarkeit auf Deutschland.**
- Für Erwachsene liegen Spiegeldaten aus DEGS1 vor [36654825], dazu kleine Migrationsstudien [30691420].
- Ein nationales Rachitis-Register (ESPED) mit veröffentlichter Inzidenz wurde in dieser Recherche **nicht gefunden**. Das ist eine Lücke für die Leitlinie, die im Konsens benannt werden sollte. Bei ähnlicher Versorgungsstruktur ist eine Größenordnung wie in UK und Norwegen (< 1/100.000 Kinder pro Jahr) plausibel. Konzentrationsfaktor: Kinder mit Fluchthintergrund.
- Die Hamburger Histologiedaten [19594303] sind die einzige deutsche Quelle zur Osteomalazie, allerdings aus einer selektierten Autopsiekohorte.

## 5 Empfehlungen für den Leitlinienentwurf (Vorschlag, nicht umgesetzt)

1. **E3 (Kinder) aufteilen:**
   - *Neu, „sollte“, B:* Kleinkinder bis 3 J. mit sehr geringer UV-Exposition der Haut (z. B. dunkle Haut in Kombination mit überwiegendem Innenaufenthalt oder Verhüllung) oder mit langer Stillzeit ohne fortgeführte Prophylaxe sollen über das 1. Lebensjahr hinaus bis zum 2. bzw. 3. Frühsommer 400–600 IE/d erhalten. Dazu gehört die Prüfung der Kalziumzufuhr.
   - Für ältere Kinder bleibt es bei „kann“ (⊕◯◯◯).
2. **E5 (Erwachsene) umformulieren:** Das einzige Kriterium ist eine **dauerhaft fehlende UV-Exposition der Haut**, z. B. durch Immobilität, Verhüllung oder Innenaufenthalt, ggf. zusammen mit einer Zufuhr unter dem Referenzwert. „Dunkle Haut“ und „vegan“ fallen als **eigenständige** Kriterien weg. Diese Gruppen werden stattdessen im Hintergrundtext genannt: „Spiegel im Mittel niedriger; erhöhtes Erkrankungsrisiko bei Erwachsenen nicht belegt; Nutzen der Gabe nicht belegt.“
3. **Vegan:** Verweis auf den DGE-Referenzwert und angereicherte Lebensmittel; Hinweis auf Kalzium und B12 als die plausibleren Frakturfaktoren.
4. **Schwangere:** Den Empfehlungsgrad mit der Cochrane-Neubewertung 2024 [39077939] abgleichen, wahrscheinlich Abwertung.
5. **Pflegeheim:** Klarstellen, dass der Frakturnutzen für **D + Ca** belegt ist [1331788; 24729336; 31860103].
6. **Evidenzlücke ausdrücklich benennen:** fehlende deutsche Rachitis- und Osteomalazie-Inzidenzdaten; Empfehlung, sie über ESPED zu erheben.
7. **Diskriminierungsfreie Sprache:** Kriterien über Exposition und Verhalten formulieren statt über Ethnie. Dazu ein Satz zum Equity-Ziel: aufsuchende Prophylaxe für Familien mit Flucht- oder Migrationshintergrund.

## 6 Zitierte Quellen mit COI-Hinweisen

| PMID | DOI | Kurzbeleg | Design | COI (PubMed) |
|---|---|---|---|---|
| 31949032 | 10.1136/archdischild-2019-317934 | UK-Rachitis-Surveillance < 16 J. (2020) | Surveillance | 1 Autor Honorare Internis Pharmaceuticals (Vitamin-D-Hersteller) |
| 28554929 | 10.1136/bmjopen-2016-015289 | Rachitis Norwegen, Register (2017) | Registerkohorte | keine |
| 33120384 | 10.1159/000511419 | Französische Rachitis-Serie (2020) | Fallserie | nicht angegeben |
| 23374621 | 10.1016/j.mayocp.2012.10.018 | Olmsted County, Inzidenztrend (2013) | populationsbasiert | nicht angegeben (NIA-gefördert) |
| 26122859 | 10.1111/1753-6405.12390 | NZ-Surveillance (2015) | Surveillance | nicht angegeben |
| 22509879 | 10.5694/mja11.10662 | Australien-Surveillance (2012) | Surveillance | nicht angegeben |
| 33742199 | 10.1093/ajcn/nqab048 | 25(OH)D × Kalzium, Nigeria (2021) | Fall-Kontroll-Reanalyse | nicht angegeben |
| 22373953 | 10.1016/j.bone.2012.02.010 | Kalzium-Prävention, Nigeria (2012) | kontrollierte Interventionsstudie | nicht angegeben |
| 24748637 | 10.1136/archdischild-2013-305275 | Ca ± D bei Kalziummangelrachitis (2014) | RCT | nicht angegeben |
| 19594303 | 10.1359/jbmr.090728 | Histomorphometrie, 675 Biopsien, Hamburg (2010) | Querschnitt (Autopsie) | nicht angegeben |
| 36654825 | 10.17886/RKI-GBE-2016-042 | DEGS1 Vitamin-D-Status (RKI, 2016) | Survey | keine |
| 29980236 | – | VDSP-Standardisierung, deutsche Surveys (2018) | Survey-Reanalyse | Feld enthält nur Ethik-Hinweis |
| 30691420 | 10.1186/s12889-019-6446-5 | Berliner türkischer Herkunft, Verschleierung (2019) | Querschnitt | BMBF-gefördert; COI-Feld unvollständig |
| 24256378 | 10.1056/NEJMoa1306357 | DBP und bioverfügbares D, Schwarze/Weiße (2013) | Kohorte (HANDLS) | **Patent auf bioverfügbares D (4 Autoren)** |
| 26161453 | 10.1210/JC.2015-2066 | DBP-Assay-Diskordanz (2015) | Methodenvergleich | nicht angegeben |
| 36588780 | 10.1016/j.bonr.2022.101650 | Histomorphometrie Schwarze/Weiße Frauen (2023) | Querschnitt | keine |
| 22262154 | 10.1038/oby.2011.404 | Volumetrische Verdünnung bei Adipositas (2012) | Querschnitt | nicht angegeben |
| 36648947 | 10.1001/jamanetworkopen.2022.50681 | VITAL: BMI und Ansprechen (2023) | RCT-Sekundäranalyse | NIH; nichtfinanzielle Unterstützung Quest Diagnostics (Labor) |
| 35939577 | 10.1056/NEJMoa2202106 | VITAL Frakturen (2022) | RCT | nicht im Feld (NEJM-Formular extern; Pharmavite lieferte Präparate) |
| 37011645 | 10.1016/S2213-8587(23)00063-3 | D-Health Frakturen (2023) | RCT | einzelne Autoren: Amgen, Sanofi u. a. (nicht zum Präparat) |
| 38265769 | 10.2215/CJN.0000000000000434 | VITAL Frakturen nach eGFR (2024) | RCT-Subgruppe | Beratung für mehrere Pharmafirmen |
| 1331788 | – | Chapuy, D3 + Ca im Pflegeheim (1992) | RCT | nicht angegeben (historisch) |
| 24729336 | – | Cochrane Frakturen (Avenell 2014) | SR/MA | Autorin war Prüfärztin eingeschlossener Studien (intellektueller COI) |
| 31860103 | 10.1001/jamanetworkopen.2019.17789 | Yao, D ± Ca und Frakturen (2019) | SR/MA | MRC-Förderung, sonst keine |
| 20854716 | 10.1017/S1368980010002454 | EPIC-Oxford 25(OH)D nach Ernährungsform (2011) | Kohorte (Querschnitt) | nicht angegeben |
| 33222682 | 10.1186/s12916-020-01815-3 | EPIC-Oxford Frakturen vegan (2020) | prospektive Kohorte | keine |
| 41474403 | 10.1016/j.jand.2025.156224 | Kommentar zu vegan und Vitamin-D-Mangel (2026) | Kommentar, nur Kontext | nicht angegeben |
| 39077939 | 10.1002/14651858.CD008873.pub5 | Cochrane Schwangerschaft (2024) | SR/MA | keine relevanten |
| 39742127, 36579768 | – | IBD-Meta-Analysen (Spiegel bzw. Verlauf) | SR/MA | keine / nicht angegeben |
| 40644459 | – | Chronische Lebererkrankung, RCT-MA (2025) | SR/MA | keine |
| 32171475 | – | Antiepileptika und Mangel bei Kindern (2020) | SR/MA | nicht angegeben |
| 24780876 | – | Antiepileptika und Fraktur (2014) | SR/MA | nicht angegeben |
| 38828931 | – | ES2024-Leitlinie (Volltext lokal) | Leitlinie | COI im Volltext dokumentiert |
| 26745253 | – | Global Rickets Consensus (2016) | Konsens | nicht im Feld; Konsens mit Industrieförderung prüfen |

**COI-Würdigung:** Die Kernaussagen zu Erkrankungsraten stammen überwiegend aus öffentlich finanzierter Surveillance ohne relevanten COI. Die Hauptquelle zum Argument „dunkle Haut = Messartefakt“ [24256378] hat einen direkten Patent-COI zugunsten der Alternativmessung. Sie wird deshalb nur zusammen mit der unabhängigen Histologie [36588780] und der Assaykritik [26161453] verwendet. Leeres PubMed-Feld heißt nicht „kein COI“, besonders bei älteren Arbeiten und bei NEJM. Vor der Konsensuskonferenz sind die Volltexte zu prüfen (offen: 35939577, 26745253, 33120384).

## 7 Grenzen dieses Berichts

- Gezielte, keine systematische Suche: keine Duplikatprüfung, keine zweite Person beim Screening.
- DGE-, BfR-, NICE- und EFSA-Positionen sind aus dem Entwurf und dem ES2024-Volltext übernommen, nicht neu gegengelesen.
- Für die Indikationsgruppen (Bariatrie, CED, CKD, Leber, Medikamente) gilt die Evidenzsynthese der Hauptsession (`03-evidenz/indikationen/`). Dieser Bericht ordnet sie nur ein.
