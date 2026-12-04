---
name: Vitamin-D-Leitlinie
description: Ein gedrucktes Regelwerk im Browser – Titelblatt, Verzeichnis, Satzspalte mit Randnummern.
colors:
  paper: "#ffffff"
  ink: "#151515"
  ink2: "#4b4b48"
  rule: "#cdcdc8"
  rule2: "#e6e6e1"
  link: "#1b3d63"
  link-h: "#0c2340"
typography:
  display:
    fontFamily: "Charter, \"Bitstream Charter\", \"Sitka Text\", Cambria, \"Iowan Old Style\", \"Noto Serif\", Georgia, serif"
    fontSize: "clamp(2.6rem, 1.6rem + 4vw, 4.4rem)"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "-0.025em"
  subtitle:
    fontFamily: "Charter, \"Bitstream Charter\", \"Sitka Text\", Cambria, \"Iowan Old Style\", \"Noto Serif\", Georgia, serif"
    fontSize: "clamp(1.2rem, 1rem + 0.8vw, 1.55rem)"
    fontWeight: 400
    lineHeight: 1.3
  headline:
    fontFamily: "Charter, \"Bitstream Charter\", \"Sitka Text\", Cambria, \"Iowan Old Style\", \"Noto Serif\", Georgia, serif"
    fontSize: "clamp(1.75rem, 1.2rem + 1.6vw, 2.35rem)"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.012em"
  section:
    fontFamily: "Charter, \"Bitstream Charter\", \"Sitka Text\", Cambria, \"Iowan Old Style\", \"Noto Serif\", Georgia, serif"
    fontSize: "1.6rem"
    fontWeight: 700
    lineHeight: 1.2
  title:
    fontFamily: "Charter, \"Bitstream Charter\", \"Sitka Text\", Cambria, \"Iowan Old Style\", \"Noto Serif\", Georgia, serif"
    fontSize: "1.4rem"
    fontWeight: 700
    lineHeight: 1.25
  subtitle-small:
    fontFamily: "Charter, \"Bitstream Charter\", \"Sitka Text\", Cambria, \"Iowan Old Style\", \"Noto Serif\", Georgia, serif"
    fontSize: "1.1rem"
    fontWeight: 700
    lineHeight: 1.3
  body:
    fontFamily: "Charter, \"Bitstream Charter\", \"Sitka Text\", Cambria, \"Iowan Old Style\", \"Noto Serif\", Georgia, serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.58
  label:
    fontFamily: "system-ui, -apple-system, \"Segoe UI\", Roboto, \"Helvetica Neue\", Arial, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 500
    lineHeight: 1.4
  margin-number:
    fontFamily: "system-ui, -apple-system, \"Segoe UI\", Roboto, \"Helvetica Neue\", Arial, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 700
    lineHeight: 1.2
    fontFeature: "tnum"
  table:
    fontFamily: "system-ui, -apple-system, \"Segoe UI\", Roboto, \"Helvetica Neue\", Arial, sans-serif"
    fontSize: "0.84rem"
    fontWeight: 400
    lineHeight: 1.42
    fontFeature: "tnum"
  mono:
    fontFamily: "ui-monospace, \"Cascadia Mono\", Consolas, monospace"
    fontSize: "0.86em"
    fontWeight: 400
    lineHeight: 1.4
  toc:
    fontFamily: "system-ui, -apple-system, \"Segoe UI\", Roboto, \"Helvetica Neue\", Arial, sans-serif"
    fontSize: "0.8125rem"
    fontWeight: 400
    lineHeight: 1.4
rounded:
  none: "0px"
spacing:
  container: "76rem"
  register: "52rem"
  measure: "40rem"
  margin-column: "4.25rem"
  toc-column: "14.5rem"
  toc-gap: "2.5rem"
  column-gap: "3.5rem"
  page-gutter: "1.25rem"
  page-top: "2.25rem"
  page-bottom: "4rem"
components:
  link:
    textColor: "{colors.link}"
  link-hover:
    textColor: "{colors.link-h}"
  nav-link:
    textColor: "{colors.ink2}"
    typography: "{typography.label}"
    padding: "0.15rem 0"
  nav-link-active:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
  register-entry:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: "1rem 0 1.05rem"
  recommendation-block:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: "0.85rem 0 0.8rem"
  margin-number:
    textColor: "{colors.ink}"
    typography: "{typography.margin-number}"
    width: "3.35rem"
  quote-block:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: "0.75rem 0 0.7rem"
  code-block:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.mono}"
    padding: "0.8rem 0"
  table-cell:
    textColor: "{colors.ink}"
    typography: "{typography.table}"
    padding: "0.42rem 0.6rem"
  toc-link:
    textColor: "{colors.ink2}"
    typography: "{typography.toc}"
    padding: "0.18rem 0 0.18rem 0.6rem"
  toc-link-active:
    textColor: "{colors.ink}"
    typography: "{typography.toc}"
  skip-link:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    padding: "0.5rem 0.9rem"
---

# Design System: Vitamin-D-Leitlinie

## Overview

**Creative North Star: "Das gedruckte Regelwerk"**

Die Website setzt die Leitlinie wie einen gedruckten Gesetzeskommentar: ein Titelblatt mit großem Titel, Untertitel und Statuszeile, ein liniertes Dokumentregister, darunter eine schmale Satzspalte mit Randnummern für die Empfehlungen. Gestaltet wird mit Satzmitteln, nicht mit Oberflächen: Schriftgrad, Schriftschnitt, Linienstärke und Weißraum tragen die gesamte Ordnung. Es gibt keinen Hero, kein Kachelraster, keine Farbflächen, keine Bilder.

Die Seite ist dicht und ruhig, für das Nachschlagen in der Praxis gebaut und für den Druck gleichwertig ausgelegt. Papierweiß und tiefschwarze Druckfarbe bestimmen jede Seite; ein einziges dunkles Tintenblau markiert ausschließlich Verweise. Eine Serifen-Satzschrift trägt Text und Überschriften, eine kleine Grotesk den Apparat am Rand: Navigation, Randnummern, Tabellen, Inhaltsverzeichnis, Statusangaben.

Alle Schriften sind bewusst Systemschriften: ein Serifen-Stack für den Text, system-ui für den Apparat, ui-monospace für Code. Selbst gehostete Webfonts hat der Nutzer am 04.12.2026 ausdrücklich abgelehnt („Nein, Systemschrift“); das ist eine Entscheidung, keine Abweichung, und wird bei späterer Arbeit nicht als Drift behandelt. Es werden keine externen Ressourcen geladen. Die zwei Kurzfassungen (Kitteltasche, Patienteninformation) setzen vollständig im Grotesk-Stack, weil sie auf je zwei Druckseiten passen müssen.

**Key Characteristics:**
- Papierweiß, Druckschwarz, ein Tintenblau nur für Verweise
- Serife für Lesetext und Überschriften, Grotesk nur für den Randapparat
- Haarlinien in abgestufter Stärke statt Kästen, Karten, Schatten oder Flächen
- Systemschriften als Entscheidung, keine Webfonts
- Empfehlungsnummern (E1, E2, E3a …) als Randnummern links der Satzspalte
- Tabellen im Regelwerk-Satz mit Tabellenziffern und schwarzen Kopf- und Fußlinien
- Druck als gleichrangiger Ausgabeweg

## Colors

Eine fast farblose Palette aus Papier, Druckfarbe und Linien, mit genau einem Akzent für Verweise. Es gibt keinen getönten Grund; jede Fläche ist Papierweiß.

### Primary
- **Tintenblau** (link): Ausschließlich für Verweise im Text, PDF-Links, den Fokusring und die Textauswahl. Nie als Fläche, nie für Überschriften oder Auszeichnung.
- **Tiefes Tintenblau** (link-h): Hover-Zustand von Verweisen, zusammen mit einer stärkeren Unterstreichung.

### Neutral
- **Papierweiß** (paper): Einziger Seitengrund, auch unter dem klebenden Kopf.
- **Druckschwarz** (ink): Lesetext, Überschriften, Randnummern und alle strukturtragenden Linien (Kopf-Unterkante, Abschnittslinien, Tabellenkopf, Registeroberkante).
- **Grauschwarz** (ink2): Sekundärtext: Navigation im Ruhezustand, Statuszeile, Beschreibungen im Register, Inhaltsverzeichnis, Fuß, Gruppentitel im Verzeichnis.
- **Linie** (rule): Trennlinien zwischen Registereinträgen und unter Empfehlungs-, Zitat- und Codeblöcken; Hover-Linie der Navigation; Scrollbalken.
- **Feine Linie** (rule2): Zeilenlinien in Tabellen und Verzeichnissen, Führungslinie des Inhaltsverzeichnisses.

### Named Rules
**The One Ink Rule.** Tintenblau bedeutet „Verweis“ und nichts sonst. Wer eine Hervorhebung, einen Status oder eine Rubrik einfärben will, nimmt stattdessen Schnitt, Grad oder Linie.

**The No Surface Rule.** Keine Farbflächen, keine getönten Gründe, keine Banner, keine farbigen Kästen. Zitate, Code und Empfehlungen stehen auf Papierweiß und werden nur durch Linien abgesetzt.

## Typography

**Display Font:** Charter (mit Bitstream Charter, Sitka Text, Cambria, Iowan Old Style, Noto Serif, Georgia, serif)
**Body Font:** derselbe Serifen-Stack
**Label Font:** system-ui-Grotesk (mit -apple-system, Segoe UI, Roboto, Helvetica Neue, Arial)
**Mono Font:** ui-monospace (mit Cascadia Mono, Consolas, monospace)

**Character:** Eine kräftige Buchschrift aus dem System, die wie Werksatz wirkt, begleitet von einer kleinen, sachlichen Grotesk für alles, was am Rand steht oder gezählt wird. Alle drei Rollen sind System-Stacks; das ist die Entscheidung des Nutzers vom 04.12.2026 gegen selbst gehostete Webfonts.

### Hierarchy
- **Display** (700, fluid 2,6–4,4rem, 1): Nur der Titel „Vitamin D“ auf dem Titelblatt der Startseite.
- **Subtitle** (400, fluid 1,2–1,55rem, 1,3): Untertitel auf dem Titelblatt, höchstens 34ch, ausgeglichen umbrochen.
- **Headline** (700, fluid 1,75–2,35rem, 1,15): Dokumenttitel (h1) einer Dokumentseite. Weitere h1 im selben Dokument (Teil A, Teil B) erscheinen bei 1,6rem mit doppelter Linie darüber.
- **Section** (700, 1,6rem, 1,2): Abschnittstitel auf Start- und Übersichtsseite, mit Linie darüber.
- **Title** (700, 1,4rem, 1,25): h2 in Dokumenten, stets mit schwarzer Haarlinie darüber. h3 bei 1,1rem, Registertitel bei 1,2rem.
- **Body** (400, 1,0625rem, 1,58): Lesetext in einer Satzspalte von 40rem (etwa 70–75 Zeichen). Ab 44rem Viewport-Breite abwärts 1rem.
- **Label** (500, 0,875rem, 1,4): Hauptnavigation, Statuszeile, PDF-Hinweis, Lesewege im Register (600). h4 als Grotesk 600 bei 0,95rem.
- **Margin number** (700, 0,875rem, Tabellenziffern): Randnummern der Empfehlungen.
- **Table** (400, 0,84rem, 1,42, Tabellenziffern): Alle Tabellen; Kopf in 600.
- **Mono** (400, 0,86em relativ zum umgebenden Text, 1,4): Code im Text und das vorformatierte Algorithmus-Schema (pre bei 0,82rem, im Druck 7,5pt).
- **Toc** (400, 0,8125rem, 1,4): Inhaltsverzeichnis am Rand; aktiver Eintrag 600. Der Fuß verwendet denselben Grad bei 1,55 Zeilenabstand.

### Named Rules
**The Serif Carries the Text Rule.** Lesetext und Überschriften stehen in der Serife; die Grotesk ist dem Apparat vorbehalten (Navigation, Randnummern, Tabellen, Verzeichnisangaben, Status, Fuß). Einzige Ausnahme sind die Kurzfassungen Kitteltasche und Patienteninformation, die ganz in der Grotesk gesetzt werden.

**The System Type Rule.** Text und Oberfläche verwenden ausschließlich die System-Stacks (Serife, system-ui, ui-monospace). Keine Webfonts, auch keine selbst gehosteten: vom Nutzer am 04.12.2026 so entschieden.

**The Tabular Figures Rule.** Wo Zahlen untereinander oder nebeneinander verglichen werden (Tabellen, Randnummern), stehen Tabellenziffern.

## Layout

Ein zentrierter Satzspiegel von höchstens 76rem mit 1,25rem Seitenrand. Dokumentseiten mit mindestens vier Abschnitten erhalten links ein klebendes Inhaltsverzeichnis (14,5rem) mit 2,5rem Abstand; daneben steht der Text in einem Dreispaltenraster: Randspalte (4,25rem) für Randnummern, Satzspalte (höchstens 40rem), Restspalte. Breite Tabellen und Code dürfen aus der Satzspalte in die Restspalte laufen und scrollen dort waagerecht.

Die Startseite folgt dem Titelblatt-Prinzip: Titelblatt, abgeschlossen von einer doppelten Linie; darunter das Dokumentregister (höchstens 52rem breit) als linierte Liste mit Titel, Beschreibung und den Lesewegen „Im Browser lesen“ und „PDF“ rechts; darunter zweispaltig die fünf Kernsätze (Satzspalte) und das Verzeichnis „Methodik und Evidenz“ mit 3,5rem Spaltenabstand.

Der Kopf klebt oben, getrennt durch eine schwarze Linie. Unter 68rem verschwindet das Randverzeichnis zugunsten eines aufklappbaren „Inhalt dieser Seite“ über dem Text (mit gezeichnetem Winkel, siehe Navigation), und die Startseite wird einspaltig. Unter 44rem klebt der Kopf nicht mehr, die Randspalte entfällt, Randnummern stehen als umrandete Marke vor dem Empfehlungstext, und die Lesewege im Register rutschen unter die Beschreibung.

Im Druck entfallen Kopf, Fuß, Inhaltsverzeichnisse und PDF-Hinweis; der Text läuft über die volle Breite, Verweise werden schwarz und ohne Unterstreichung gedruckt, Seitenrand 11mm. Die Kurzfassungen haben eigene, verdichtete Druckgrade, damit sie auf je zwei Seiten passen.

### Named Rules
**The Margin Number Rule.** Empfehlungsnummern stehen in der Randspalte, rechtsbündig, links neben dem ersten Satz der Empfehlung, und sind Sprungmarken (#E1). Sie wandern nie in eine Überschrift oder ein Etikett über dem Text.

## Elevation & Depth

Das System ist vollständig flach. Es gibt keine Schatten, keine Ebenen, keine Transparenzen und keine getönten Flächen; Tiefe und Gliederung entstehen allein aus Linien und Weißraum. Die Linien bilden eine Gewichtsskala: feine Linie (1px, rule2) für Tabellen- und Verzeichniszeilen, Linie (1px, rule) zwischen Registereinträgen und unter Empfehlungen, Druckschwarz (1px) über Abschnitten, Registern, Empfehlungen und unter dem Kopf, Druckschwarz 1,5px über und unter Tabellenköpfen, Druckschwarz 2px über Zitatblöcken, doppelte Linie (3px double) als Abschluss des Titelblatts und beim Wechsel der Teile eines Dokuments.

### Named Rules
**The Hairline Rule.** Gliederung entsteht durch Linien, deren Stärke die Ebene anzeigt, nie durch Kästen, Karten oder Schatten. Je höher die Ebene, desto schwärzer oder doppelter die Linie.

## Shapes

Rechtwinklig. Es gibt keine Rundungen (0px); einzig der Fokusring trägt eine kaum sichtbare 1px-Abrundung. Rahmen kommen nur an einer Stelle vor: die Randnummer wird auf schmalen Bildschirmen zur umrandeten Marke (1px Druckschwarz), weil die Randspalte dort fehlt.

## Components

### Buttons
Das System hat keine Buttons. Handlungen sind Verweise in Grotesk: „Im Browser lesen“ und „PDF“ (mit Dateigröße in kleinerem, grauem Schnitt) im Register, „Als PDF herunterladen“ unter dem Dokumenttitel. Jeder Leseweg hat 0,45rem senkrechten Innenabstand als Trefferfläche.

### Links
- **Style:** Tintenblau, dünne Unterstreichung (0,06em) mit 0,18em Abstand.
- **Hover:** Tiefes Tintenblau, Unterstreichung 0,1em.
- **Focus:** 2px-Umriss in Tintenblau mit 3px Abstand, für alle fokussierbaren Elemente.

### Navigation
- **Kopf:** Wortmarke „Vitamin D“ in der Serife (700), daneben in kleiner Grotesk „Leitlinie · Fassung 1.0“. Rechts die Hauptnavigation in Grotesk 500, Grauschwarz.
- **Zustände:** Hover dunkelt den Text und zeigt eine 2px-Linie in Linie-Grau darunter; die aktuelle Seite steht in Druckschwarz mit schwarzer 2px-Linie.
- **Inhaltsverzeichnis:** Grotesk 0,8125rem, Einträge an einer feinen Führungslinie links; Hover dunkelt die Linie, der aktuell gelesene Abschnitt (per Scroll-Beobachtung gesetzt) wird 600 mit 2px-Linie in Druckschwarz.
- **Mobil:** aufklappbares Verzeichnis zwischen schwarzer Ober- und grauer Unterlinie. Statt des Standardmarkers steht ein per CSS gezeichneter Winkel in Druckschwarz (0,45rem, 1,5px Strich), der beim Öffnen von rechts nach unten dreht (transform, 0,15s ease-out). Das ist die einzige Bewegung im System; unter prefers-reduced-motion entfällt sie.
- **Sprunglink:** „Zum Inhalt springen“ erscheint beim Fokus als schwarzes Feld mit weißer Schrift oben links.

### Register (Signature Component)
Die Dokumentliste der Startseite: schwarze Linie oben, je Eintrag Titel (Serife 1,2rem, 700, schwarz, unterstrichen erst beim Hover) und Beschreibung (Grauschwarz), rechts die Lesewege in Grotesk 600, Einträge getrennt durch graue Linien. Der erste Eintrag ist immer die Leitlinie.

### Empfehlungsblock (Signature Component)
Empfehlungen stehen in einem Block auf weißem Grund zwischen schwarzer Oberlinie und grauer Unterlinie, ohne seitlichen Einzug. Die Randnummer (E1 …) steht links außerhalb der Satzspalte auf Höhe der ersten Zeile. Aufeinanderfolgende Empfehlungen teilen sich die Linien; mehrere Empfehlungen in einem Block werden durch eine graue Linie getrennt.

### Tabellen
Volle Satzbreite, Grotesk 0,84rem, Tabellenziffern, linksbündig, oben ausgerichtet. Kopf zwischen zwei 1,5px-Linien in Druckschwarz, Zeilen mit feiner Linie, Abschluss mit schwarzer Linie. Kein Hintergrund im Kopf, keine Zebrastreifen. Breite Tabellen scrollen in einem tastaturerreichbaren Bereich.

### Verzeichnis
Methodik- und Evidenzunterlagen, gruppiert unter kursiven Gruppentiteln (Serife 400, Grauschwarz). Jeder Eintrag: fetter Verweis, darunter die Beschreibung in Grauschwarz, getrennt durch feine Linien.

### Zitatblock
Gewöhnliche Zitate stehen auf Papierweiß zwischen einer 2px-Linie in Druckschwarz oben und einer grauen 1px-Linie unten, ohne seitlichen Einzug und ohne Füllung, am Bildschirm wie im Druck.

### Code und Schema
Code im Text steht in der Mono-Rolle ohne Hintergrund. Vorformatierter Text (das Algorithmus-Schema) steht zwischen schwarzer 1px-Oberlinie und grauer 1px-Unterlinie, ohne Füllung, und scrollt bei Bedarf waagerecht.

## Do's and Don'ts

### Do:
- **Do** gliedere mit der Linienskala: feine Linie für Zeilen, schwarze Linie für Abschnitte, doppelte Linie für Titelblatt und Teilwechsel.
- **Do** setze Lesetext in der Serife auf 40rem Satzbreite und alles Gezählte oder Randständige in der kleinen Grotesk.
- **Do** stelle Empfehlungsnummern als Randnummern in die 4,25rem-Randspalte und mache sie zu Sprungmarken.
- **Do** setze Tabellen mit Tabellenziffern und schwarzer Kopf- und Abschlusslinie.
- **Do** zeige den Status (Fassung 1.0, nicht verabschiedet) im Kopf und im Fuß jeder Seite.
- **Do** prüfe jede neue Seite im Druck; die Kurzfassungen müssen bei je zwei Seiten bleiben.

### Don't:
- **Don't** verwende Tintenblau für etwas anderes als Verweise, Fokus und Auswahl.
- **Don't** baue Hero-Bereiche, Kachelraster, Karten oder Farbflächen; die Startseite ist ein Titelblatt mit Register.
- **Don't** setze Schatten, Rundungen oder Verläufe, und keine Bewegung außer dem Winkel des mobilen Inhaltsverzeichnisses.
- **Don't** lade Schriften, Skripte oder Bilder von fremden Servern, und führe keine selbst gehosteten Webfonts ein (Nutzerentscheidung vom 04.12.2026).
- **Don't** unterlege Zitate, Code oder Hinweise mit getöntem Grund; abgesetzt wird mit Linien.
- **Don't** setze Lesetext der Langfassung in der Grotesk; serifenlos sind nur die Kurzfassungen.
