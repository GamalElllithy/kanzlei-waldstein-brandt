# Waldstein & Brandt — Steuerberatung Leipzig

Statische Website für eine erfundene Steuerberatungskanzlei in Leipzig. Gebaut als Arbeitsprobe für den deutschen Markt: deutsche Texte, deutsches Berufsrecht, Impressum, Datenschutzerklärung und eine Einwilligung, die wirklich sperrt, was sie zu sperren behauptet.

## Aufbau

Reines HTML, CSS und JavaScript. Kein Build-Schritt, keine Abhängigkeiten, keine externen Requests außer der Karte (und die erst nach Einwilligung).

```
index.html          Startseite
leistungen.html     Sechs Leistungen im Detail
kanzlei.html        Geschichte, Team, Arbeitsweise
mandanten.html      Zielgruppen, Onboarding, Unterlagen, FAQ
kontakt.html        Terminformular, Kontaktdaten, Karte
impressum.html      Angaben nach § 5 DDG
datenschutz.html    Datenschutzerklärung
assets/css          Stylesheet
assets/js           Navigation, Einwilligung, Karte, Formular
assets/fonts        Source Serif 4 und Inter (lokal, keine Google Fonts)
assets/img          Fotografien (Pexels)
```

## Repository

Die Seite läuft unter https://gamalelllithy.github.io/kanzlei-waldstein-brandt/. Im Wurzelverzeichnis liegt die fertige Website, so wie sie ausgeliefert wird; `source/` enthält die Skripte, mit denen die Seiten erzeugt und geprüft wurden (Python-Generatoren für die wiederkehrenden Seitengerüste, Node-Skripte für die Screenshots über das Chrome DevTools Protocol). Die Seiten selbst sind handgeschriebenes HTML, CSS und JavaScript, es wird nichts kompiliert.

## Veröffentlichen (GitHub Pages)

Alle Pfade sind relativ (`assets/...`, `leistungen.html`), es gibt keine Wurzelpfade. Das Verzeichnis kann deshalb unverändert als `/<repo-name>/` ausgeliefert werden. Pages auf „Deploy from a branch“ stellen, Branch `main`, Ordner `/ (root)`.

## Was erfunden ist

Alles Geschäftliche: Firmenname, Gesellschafter, Team, Gründungsjahr, Mandatszahl, Telefon, Fax, E-Mail-Adresse, USt-IdNr., Hausnummer. Die Straße, der Stadtteil, die Kammer und die Aufsichtsbehörde sind real, damit die Angaben plausibel bleiben. Das steht auch im Impressum.

## Rechtliche Angaben und ihre Quellen

| Angabe auf der Website | Quelle |
| --- | --- |
| Impressumspflicht, Katalog nach § 5 Abs. 1 Nr. 1–6 DDG | https://www.gesetze-im-internet.de/ddg/__5.html |
| Beschränkte Verantwortlichkeit, Verweis auf VO (EU) 2022/2065 (§ 7 DDG) | https://dejure.org/gesetze/DDG/7.html |
| Berufspflichten, Verschwiegenheit (§ 57 StBerG) | https://dejure.org/gesetze/StBerG/57.html |
| Versicherungspflicht (§ 51 DVStB), Mindestversicherungssumme 250.000 € je Versicherungsfall (§ 52 Abs. 1 DVStB) | https://www.gesetze-im-internet.de/stbdv/BJNR019220979.html |
| Fortbildungspflicht (§ 4 Abs. 3 BOStB) | https://www.bstbk.de (Berufsordnung, PDF) |
| Berufsrechtliche Regelungen: StBerG, DVStB, BOStB, StBVV | https://www.bstbk.de/de/themen/berufsrecht/steuerberatungsrecht |
| Umsatzsteuer-Identifikationsnummer, Format und Rechtsgrundlage (§ 27a UStG) | https://dejure.org/gesetze/UStG/27a.html |
| Einwilligung für Speicherung und Zugriff (§ 25 TDDDG) | https://dejure.org/gesetze/TDDDG/25.html |
| Datenschutzbeauftragte erst ab 20 Personen (§ 38 Abs. 1 BDSG) | https://dejure.org/gesetze/BDSG/38.html |
| Verbraucherstreitbeilegung (§ 36 VSBG) | https://dejure.org/gesetze/VSBG/36.html |
| Zuständige Kammer: Steuerberaterkammer des Freistaates Sachsen, Emil-Fuchs-Straße 2, 04105 Leipzig | https://www.sbk-sachsen.de/kontakt/impressum/ |
| Aufsichtsbehörde: Sächsische Datenschutz- und Transparenzbeauftragte, Maternistraße 17, 01067 Dresden | https://www.datenschutz.sachsen.de/impressum.html |
| Koordinaten der Karte (Käthe-Kollwitz-Straße 54, 04109 Leipzig) | OpenStreetMap Nominatim |

Keine Fristen, keine Beträge, keine Steuersätze und keine Aussagen zur aktuellen Rechtslage, die nicht durch die obigen Quellen gedeckt sind. Wo eine Zahl nicht belegbar war, steht ein Satz ohne Zahl.

## Einwilligung

- Gespeichert wird ausschließlich die Entscheidung selbst (`localStorage`, Schlüssel `wb_consent_v1`).
- Die OpenStreetMap-Karte wird erst nach Einwilligung als `iframe` eingefügt. Ohne Einwilligung existiert kein `iframe` im DOM und es geht keine Verbindung an Dritte.
- Widerruf über „Cookie-Einstellungen“ im Fußbereich.
- Schriften liegen lokal im Projekt; es wird keine Verbindung zu Google Fonts aufgebaut.

## Formular

Das Terminformular hat kein Backend. Beim Absenden baut JavaScript eine `mailto:`-Nachricht mit den Eingaben und öffnet das E-Mail-Programm; erst der Versand dort erreicht die Kanzlei. Das steht auch in der Datenschutzerklärung.

## Fotografien

Pexels-Lizenz, Dateien lokal eingebunden:

| Datei | Pexels-ID |
| --- | --- |
| leipzig.jpg | 18977547 |
| akten.jpg | 17018372 |
| pruefung.jpg | 8927453 |
| vollmacht.jpg | 7821671 |
| schreibtisch.jpg | 10347152 |
| team-waldstein.jpg | 12989198 |
| team-brandt.jpg | 7959820 |
| team-reuter.jpg | 4872076 |

Die Porträts sind für die Seite in Schwarzweiß mit warmem Ton umgesetzt, damit die unterschiedlichen Aufnahmesituationen als Serie wirken.
