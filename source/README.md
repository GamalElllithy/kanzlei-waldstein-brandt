# source

Hilfsskripte für dieses Projekt. Auf der Website selbst läuft nichts davon.

| Datei | Zweck |
| --- | --- |
| `gen_site.py` | erzeugt `leistungen.html`, `kanzlei.html`, `mandanten.html`, `kontakt.html` aus einem gemeinsamen Seitengerüst (Kopf, Navigation, Fuß, Einwilligungsdialog) |
| `gen_legal.py` | erzeugt `impressum.html` und `datenschutz.html`, importiert das Gerüst aus `gen_site.py` |
| `shot.mjs` | Screenshots in Desktop- und Mobilbreite über das Chrome DevTools Protocol |
| `probe.mjs` | prüft im geladenen Dokument Dinge, die man nur im Browser sieht: Einwilligung, Karten-Einbindung, Überlauf, geladene Schriften |

`index.html` ist von Hand geschrieben, nicht generiert. Nach Änderungen am Gerüst werden die vier Unterseiten und die beiden Rechtstexte neu erzeugt; die Ausgabe landet direkt im Wurzelverzeichnis.
