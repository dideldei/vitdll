# Kriterien für die KI-Zweitsichtung (Stand 03.12.2026)

Grundlage: Leitlinienreport Kap. 1 (PICO) und die Legenden in `screening_entscheidungen*.json`. Für F5 hat die Erstsichtung nur Titel gesichtet und keine schriftlichen Ausschlusscodes hinterlegt; die F5-Kriterien unten sind aus Report Kap. 3a und den Suchblöcken abgeleitet. Kappa für F5 misst deshalb die Übereinstimmung mit diesen abgeleiteten Kriterien.

## Stapel F1-F4 (Prävention, Dosis, Testung, Sicherheit)

**Einschluss („ein“)**, wenn die Arbeit mindestens eine dieser Fragen für Menschen ohne etablierte Indikationserkrankung beantwortet:
- F1: Nutzen einer Vitamin-D-Gabe zur Prävention (Mortalität, Herz-Kreislauf, Frakturen/Stürze/Knochen, Atemwegsinfekte, Diabetes bei Prädiabetes, Schwangerschaft/Stillzeit, Säuglinge/Kinder/Jugendliche, Krebs, Depression/Kognition, Autoimmunerkrankungen, Risikogruppen wie dunkle Haut, Adipositas, vegane Ernährung, Pflegeheim)
- F2: Dosis, Intervall (täglich vs. Bolus), Präparat (D3, D2, Calcifediol)
- F3: 25(OH)D-Testung, Screening, Monitoring, Schwellenwerte, Test-Nutzung und -Kosten
- F4: Sicherheit (Hyperkalzämie, Nierensteine, Hochdosis-Schäden)
- Design: systematischer Review/Metaanalyse, RCT oder Sekundäranalyse eines RCT, Kohorte oder andere Beobachtungsstudie mit Bezug zur Frage, Leitlinie (Code „LL“)

**Ausschluss („aus“) mit Code:**
- E1 Population mit etablierter Erkrankung bzw. Therapieindikation (außerhalb der Präventionsfrage, z. B. Patienten mit Krebs, COVID-19, CKD, Intensivpatienten)
- E2 nur Assoziation von Serumspiegel oder Prävalenz, keine Intervention und keine Testungsfrage
- E3 nur Surrogat- oder Biomarker-Endpunkte ohne Dosisfrage
- E4 Vitamin D nicht isolierbar (Multinutrient, Kombination) oder anderes Thema
- E5 nur aktive Analoga (Calcitriol, Alfacalcidol, Doxercalciferol)
- E7 Duplikat bzw. überholt

## Stapel F5 (Indikationsgruppen, hausärztliche Versorgung)

**Einschluss („ein“)**, wenn die Arbeit für eine dieser Gruppen eine hausärztlich relevante Frage zu Vitamin D beantwortet: Mangelhäufigkeit, Nutzen oder Schaden einer Gabe, Dosis oder Präparat, Testung oder Monitoring, Sicherheit (Hyperkalzämie, Hyperkalziurie).
- I1 bariatrische OP, Malabsorption, Kurzdarm, exokrine Pankreasinsuffizienz, Mukoviszidose
- I2 CED, Zöliakie
- I3 CKD, Dialyse, Nierentransplantation, nephrotisches Syndrom (auch aktive Analoga)
- I4 Zirrhose, Cholestase
- I5 Hypo-/Hyperparathyreoidismus, Hypokalzämie, perioperativ (Thyreoidektomie, Parathyreoidektomie), Antiresorptiva
- I6 Rachitis, Osteomalazie
- I7 Sarkoidose, granulomatöse Erkrankungen
- I8 Arzneimittel: Antiepileptika, Glukokortikoide, antiretrovirale Therapie, PPI u. a.
- Design: systematischer Review/Metaanalyse, RCT, Kohorte oder andere Beobachtungsstudie, Leitlinie/Konsens

**Ausschluss („aus“) mit Code:**
- A1 kein Bezug zu einer Gruppe I1–I8
- A2 Vitamin D nur als Prognose- oder Assoziationsmarker für den Krankheitsverlauf, ohne Bezug zu Gabe, Dosis, Test, Monitoring oder Sicherheit
- A3 Vitamin D nicht isolierbar (Multinutrient, Kombination) oder Vitamin D nur Nebenaspekt
- A4 Grundlagen- oder Tierstudie, Fallbericht, narrativer Review, Editorial
- A5 Duplikat

## Stapel F5-U („Design unklar“)

Dieselben Kriterien wie F5. Zusätzlich zuerst prüfen, ob das Design mindestens eine Beobachtungsstudie ist (RCT, Kohorte, Fall-Kontrolle, Querschnitt mit Fallzahl, systematischer Review, Leitlinie). Fallbericht, narrativer Review, Editorial, Grundlagenstudie → „aus“, Code A4.

## Ausgabeformat

Je Stapel eine Datei `ergebnis_<stapel>.json`, z. B. `ergebnis_F5_01.json`:

```json
{"12345678": {"e": "ein", "g": "F1-FX"}, "23456789": {"e": "aus", "g": "E2"}}
```

`g` ist bei Einschluss die Frage (F1-…, F2-DOS, F3-TEST, F4-SAFE, LL bzw. I1-…I8), bei Ausschluss der Code.
