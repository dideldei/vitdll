# KI-Zweitsichtung des Screenings (Stand 03.12.2026)

*Erzeugt von `tools/zweitscreening.py`. Zweitsichtung durch unabhängige KI-Agenten ohne Kenntnis der Erstentscheidung; **kein menschliches Doppelscreening**. Seed 20261203.*

## F1-F4: Stichprobe 254

| | Zweitsichtung ein | Zweitsichtung aus |
| --- | --- | --- |
| **Erstsichtung ein** | 15 | 6 |
| **Erstsichtung aus** | 32 | 201 |

Übereinstimmung 85.0%, Cohens Kappa **0.37**.

## F5: Stichprobe 120

| | Zweitsichtung ein | Zweitsichtung aus |
| --- | --- | --- |
| **Erstsichtung ein** | 20 | 4 |
| **Erstsichtung aus** | 16 | 80 |

Übereinstimmung 83.3%, Cohens Kappa **0.56**.

## F5 „Design unklar“: 111 nachgesichtet

Von der Zweitsichtung als relevant eingestuft: **16**.

## Klärung der Abweichungen (Regel 1)

74 Abweichungen, je einzeln geklärt in `02-recherche/zweitscreening/klaerung.json`:

- nur Surrogat/Biomarker: 37
- außerhalb des Geltungsbereichs: 11
- bestätigt bestehende Aussage: 17
- Erstentscheidung (Einschluss) beibehalten: 9

**Neu aufgenommen: 0** – keine Abweichung ändert einen Grad, eine Sicherheitsaussage oder eine Zahl der Leitlinie.


## Einordnung

- **Kappa F1–F4 0,37 (mäßig), F5 0,56 (moderat).** Die Abweichungen gehen fast nur in eine Richtung: Die Zweitsichtung hat 48 Arbeiten in den beiden Stichproben eingeschlossen, die die Erstsichtung ausgeschlossen hatte, umgekehrt nur 10. Hauptursache ist der Ausschlussgrund E3 („nur Surrogat ohne Dosisfrage“): Die Zweitsichtung hat Dosisstudien mit 25(OH)D als einzigem Endpunkt als Dosisfrage (F2-DOS) gewertet. Für die Leitlinie ist das ohne Folge, weil 25(OH)D als Surrogat nicht entscheidungstragend ist (Report Kap. 1).
- **F5:** Die Erstsichtung hat nur Titel gesichtet; die Kriterien der Zweitsichtung sind nachträglich formuliert (`zweitscreening/kriterien.md`). Kappa misst hier die Übereinstimmung mit diesen Kriterien.
- **„Design unklar“ (F5):** 16 von 111 wären nach Titel und Abstract relevant gewesen; keine davon ändert eine Empfehlung (überwiegend Thyreoidektomie-Protokolle und Mangelhäufigkeit, die bestehende Aussagen stützen).
- **Grenzen:** KI gegen KI-gestützte Erstsichtung, kein menschliches Doppelscreening. Die Zweitsichtung erfolgte durch fünf Agenten (Claude Sonnet) ohne Zugriff auf die Erstentscheidungen; ein Agent hatte vier Datensätze zunächst ausgelassen und nachgetragen.
