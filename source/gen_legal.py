#!/usr/bin/env python3
# Rechtliche Seiten: Impressum und Datenschutzerklärung.

import pathlib
import sys

sys.path.insert(0, "/workspace/build")
from gen_site import page, CTA  # noqa: E402

IMPRESSUM = """  <section class="page-head">
    <div class="container">
      <div class="page-head__grid">
        <div class="page-head__title">
          <p class="crumbs"><a href="index.html">Start</a><span>/</span>Impressum</p>
          <h1 class="h1">Impressum</h1>
        </div>
        <div class="page-head__aside">
          <p>Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG) und den berufsrechtlichen Vorgaben für Steuerberater.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="prose">
        <h2>Anbieter</h2>
        <p>
          Waldstein &amp; Brandt Steuerberatung GbR<br>
          Käthe-Kollwitz-Straße 54<br>
          04109 Leipzig
        </p>
        <p>Vertreten durch die Gesellschafter:<br>
          Steuerberater Martin Waldstein<br>
          Steuerberaterin Kathrin Brandt</p>
        <p><strong>Hinweis:</strong> Diese Website ist ein unabhängiges Gestaltungsprojekt. Firma, Personen und Kontaktdaten sind erfunden.</p>

        <h2>Kontakt</h2>
        <p>
          Telefon: <a href="tel:+493412245860">0341 224 58 60</a><br>
          Telefax: 0341 224 58 69<br>
          E-Mail: <a href="mailto:kanzlei@waldstein-brandt.de">kanzlei@waldstein-brandt.de</a>
        </p>

        <h2>Berufsbezeichnung und Kammer</h2>
        <p>Gesetzliche Berufsbezeichnungen: Steuerberater und Steuerberaterin, verliehen in der Bundesrepublik Deutschland.</p>
        <p>Zuständige Kammer:<br>
          Steuerberaterkammer des Freistaates Sachsen<br>
          Körperschaft des öffentlichen Rechts<br>
          Emil-Fuchs-Straße 2, 04105 Leipzig</p>

        <h2>Berufsrechtliche Regelungen</h2>
        <p>Für die Berufsausübung gelten insbesondere:</p>
        <ul>
          <li>Steuerberatungsgesetz (StBerG)</li>
          <li>Verordnung zur Durchführung der Vorschriften über Steuerberater, Steuerbevollmächtigte und Berufsausübungsgesellschaften (DVStB)</li>
          <li>Berufsordnung der Bundessteuerberaterkammer (BOStB)</li>
          <li>Steuerberatervergütungsverordnung (StBVV)</li>
        </ul>
        <p>Die Regelungen sind über die Seite <a href="https://www.gesetze-im-internet.de" rel="noopener">www.gesetze-im-internet.de</a> des Bundesministeriums der Justiz sowie über die Seite der <a href="https://www.bstbk.de" rel="noopener">Bundessteuerberaterkammer</a> zugänglich.</p>

        <h2>Berufshaftpflichtversicherung</h2>
        <p>Es besteht eine Berufshaftpflichtversicherung nach § 51 DVStB. Die Mindestversicherungssumme beträgt 250.000 Euro für jeden Versicherungsfall (§ 52 Abs. 1 DVStB). Der räumliche Geltungsbereich des Versicherungsschutzes umfasst die Mitgliedstaaten der Europäischen Union.</p>

        <h2>Umsatzsteuer-Identifikationsnummer</h2>
        <p>Umsatzsteuer-Identifikationsnummer gemäß § 27a Umsatzsteuergesetz: DE 287 415 906</p>

        <h2>Verantwortlich für den Inhalt</h2>
        <p>Verantwortlich für den Inhalt nach § 18 Absatz 2 Medienstaatsvertrag: Martin Waldstein, Käthe-Kollwitz-Straße 54, 04109 Leipzig.</p>

        <h2>Verbraucherstreitbeilegung</h2>
        <p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen (§ 36 Verbraucherstreitbeilegungsgesetz – VSBG).</p>

        <h2>Haftung für Inhalte</h2>
        <p>Für eigene Inhalte auf diesen Seiten sind wir nach den allgemeinen Gesetzen verantwortlich. Für übermittelte oder gespeicherte fremde Informationen gilt die beschränkte Verantwortlichkeit nach Artikel 4 bis 8 der Verordnung (EU) 2022/2065, auf die § 7 DDG verweist. Eine Pflicht, übermittelte oder gespeicherte fremde Informationen zu überwachen oder nach Umständen zu forschen, die auf eine rechtswidrige Tätigkeit hinweisen, besteht nicht. Verpflichtungen zur Entfernung oder Sperrung der Nutzung von Informationen nach den allgemeinen Gesetzen bleiben unberührt.</p>

        <h2>Haftung für Links</h2>
        <p>Unser Angebot enthält Links zu externen Websites Dritter, auf deren Inhalte wir keinen Einfluss haben. Für diese fremden Inhalte ist der jeweilige Anbieter verantwortlich. Zum Zeitpunkt der Verlinkung waren keine Rechtsverstöße erkennbar. Bei Bekanntwerden von Rechtsverstößen entfernen wir solche Links.</p>

        <h2>Urheberrecht</h2>
        <p>Die Inhalte dieser Seiten sind urheberrechtlich geschützt. Eine Vervielfältigung oder Verwendung außerhalb der gesetzlichen Grenzen bedarf unserer schriftlichen Zustimmung.</p>

        <h2>Bildnachweis</h2>
        <p>Die Fotografien auf dieser Website stammen von Pexels und werden unter der Pexels-Lizenz verwendet. Das Kartenmaterial auf der Kontaktseite stammt von OpenStreetMap-Mitwirkenden und steht unter der Open Database License (ODbL).</p>
      </div>
    </div>
  </section>"""

DATENSCHUTZ = """  <section class="page-head">
    <div class="container">
      <div class="page-head__grid">
        <div class="page-head__title">
          <p class="crumbs"><a href="index.html">Start</a><span>/</span>Datenschutz</p>
          <h1 class="h1">Datenschutzerklärung</h1>
        </div>
        <div class="page-head__aside">
          <p>Was wir verarbeiten, warum, und welche Rechte Sie haben. Stand: Dezember 2026.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="prose">
        <h2>1. Verantwortlicher</h2>
        <p>
          Waldstein &amp; Brandt Steuerberatung GbR<br>
          Käthe-Kollwitz-Straße 54, 04109 Leipzig<br>
          Telefon: <a href="tel:+493412245860">0341 224 58 60</a><br>
          E-Mail: <a href="mailto:kanzlei@waldstein-brandt.de">kanzlei@waldstein-brandt.de</a>
        </p>
        <p>Verantwortlich im Sinne von Artikel 4 Nummer 7 der Datenschutz-Grundverordnung (DSGVO) ist die oben genannte Gesellschaft, vertreten durch ihre Gesellschafter Martin Waldstein und Kathrin Brandt.</p>

        <h2>2. Datenschutzbeauftragte</h2>
        <p>Wir beschäftigen in der Regel weniger als 20 Personen ständig mit der automatisierten Verarbeitung personenbezogener Daten. Die Voraussetzungen des § 38 Abs. 1 BDSG für die Benennung einer Datenschutzbeauftragten oder eines Datenschutzbeauftragten liegen daher nicht vor. Fragen zum Datenschutz beantwortet die Kanzleileitung unter der oben genannten Adresse.</p>

        <h2>3. Aufruf der Website und Server-Logfiles</h2>
        <p>Beim Aufruf unserer Seiten verarbeitet der von uns beauftragte Hosting-Anbieter technisch notwendige Verbindungsdaten: die IP-Adresse, Datum und Uhrzeit des Zugriffs, die abgerufene Datei, die übertragene Datenmenge, den Browsertyp und das Betriebssystem sowie gegebenenfalls die zuvor besuchte Seite.</p>
        <p>Diese Daten sind für den Betrieb und die Sicherheit der Website erforderlich. Rechtsgrundlage ist unser berechtigtes Interesse an einem sicheren und stabilen Betrieb nach Artikel 6 Absatz 1 Buchstabe f DSGVO. Die Logdaten werden nach kurzer Zeit gelöscht, sofern sie nicht zur Aufklärung eines konkreten Sicherheitsvorfalls benötigt werden.</p>

        <h2>4. Cookies und lokale Speicherung</h2>
        <p>Diese Website setzt keine Analyse-, Tracking- oder Marketing-Cookies ein.</p>
        <p>Gespeichert wird ausschließlich Ihre Entscheidung über die Datenschutz-Einstellungen. Diese Information liegt im lokalen Speicher Ihres Browsers (Schlüssel <em>wb_consent_v1</em>) und verlässt Ihr Gerät nicht. Sie bleibt gespeichert, bis Sie sie löschen oder Ihre Auswahl ändern. Diese Speicherung ist unbedingt erforderlich, um Ihre Entscheidung zu respektieren; sie ist nach § 25 Absatz 2 Nummer 2 TDDDG einwilligungsfrei.</p>
        <p>Die verwendeten Schriften werden von unserem eigenen Server geladen. Es wird dabei keine Verbindung zu Google Fonts oder anderen Schriftanbietern aufgebaut.</p>

        <h2>5. Kartenmaterial von OpenStreetMap</h2>
        <p>Auf der Kontaktseite können Sie eine Karte einblenden. Die Karte wird erst geladen, nachdem Sie ausdrücklich eingewilligt haben. Ohne Einwilligung wird keine Verbindung zu einem Kartendienst aufgebaut.</p>
        <p>Wenn Sie die Karte freigeben, wird ein Kartenausschnitt von der OpenStreetMap Foundation (OSMF), Vereinigtes Königreich, geladen. Dabei wird Ihre IP-Adresse an die OSMF übermittelt; weitere Daten wie Ihr Browserkennung können übertragen werden. Für das Vereinigte Königreich liegt ein Angemessenheitsbeschluss der Europäischen Kommission vor.</p>
        <p>Rechtsgrundlage ist Ihre Einwilligung nach Artikel 6 Absatz 1 Buchstabe a DSGVO und § 25 Absatz 1 TDDDG. Sie können die Einwilligung jederzeit über den Link „Cookie-Einstellungen“ im Fußbereich der Website widerrufen. Die Rechtmäßigkeit der bis dahin erfolgten Verarbeitung bleibt unberührt.</p>

        <h2>6. Kontaktformular</h2>
        <p>Das Formular auf der Seite „Kontakt“ versendet keine Daten an unseren Server. Beim Absenden öffnet sich Ihr E-Mail-Programm mit den von Ihnen eingegebenen Angaben; erst wenn Sie die Nachricht dort absenden, erreicht sie uns. Bis dahin bleiben die Angaben auf Ihrem Gerät.</p>
        <p>Wenn Sie uns die E-Mail senden, verarbeiten wir Ihren Namen, Ihre Kontaktdaten und Ihr Anliegen, um die Anfrage zu bearbeiten. Rechtsgrundlage ist Artikel 6 Absatz 1 Buchstabe b DSGVO bei vorvertraglichen Anfragen, sonst Artikel 6 Absatz 1 Buchstabe f DSGVO. Die Daten löschen wir, wenn die Anfrage erledigt ist und keine Aufbewahrungspflichten entgegenstehen.</p>

        <h2>7. Kontakt per E-Mail und Telefon</h2>
        <p>Wenn Sie uns anrufen oder schreiben, verarbeiten wir die dabei anfallenden Daten zur Bearbeitung Ihres Anliegens. Bitte beachten Sie, dass E-Mail keine verschlüsselte Kommunikation ist; für vertrauliche Unterlagen nutzen Sie bitte unser Kanzleiportal oder die Post.</p>

        <h2>8. Mandatsverhältnisse</h2>
        <p>Für die Betreuung von Mandaten verarbeiten wir die Daten, die zur Erfüllung des Auftrags erforderlich sind, insbesondere Unternehmens-, Finanz- und Beschäftigtendaten. Rechtsgrundlage ist Artikel 6 Absatz 1 Buchstabe b DSGVO sowie die Erfüllung gesetzlicher Pflichten nach Artikel 6 Absatz 1 Buchstabe c DSGVO, etwa aus der Abgabenordnung und dem Handelsgesetzbuch.</p>
        <p>Für Mandatsdaten gilt zusätzlich die Verschwiegenheitspflicht nach § 57 StBerG. Zugriff haben nur die Personen, die das Mandat bearbeiten.</p>

        <h2>9. Empfänger und Auftragsverarbeitung</h2>
        <p>Wir setzen Dienstleister für Hosting und für die Kanzleisoftware ein. Soweit diese personenbezogene Daten in unserem Auftrag verarbeiten, geschieht das auf Grundlage eines Vertrags nach Artikel 28 DSGVO. Eine Weitergabe an Dritte erfolgt im Übrigen nur, wenn sie gesetzlich vorgeschrieben ist oder Sie eingewilligt haben.</p>

        <h2>10. Speicherdauer</h2>
        <p>Wir speichern personenbezogene Daten so lange, wie es für den jeweiligen Zweck erforderlich ist. Für Mandatsunterlagen gelten die gesetzlichen Aufbewahrungsfristen, insbesondere nach § 147 der Abgabenordnung und § 257 des Handelsgesetzbuchs.</p>

        <h2>11. Ihre Rechte</h2>
        <p>Sie haben nach der DSGVO das Recht auf Auskunft (Artikel 15), Berichtigung (Artikel 16), Löschung (Artikel 17), Einschränkung der Verarbeitung (Artikel 18), Datenübertragbarkeit (Artikel 20) und Widerspruch gegen die Verarbeitung (Artikel 21). Eine erteilte Einwilligung können Sie jederzeit mit Wirkung für die Zukunft widerrufen (Artikel 7 Absatz 3).</p>
        <p>Für alle diese Anliegen genügt eine Nachricht an <a href="mailto:kanzlei@waldstein-brandt.de">kanzlei@waldstein-brandt.de</a>.</p>

        <h2>12. Beschwerderecht</h2>
        <p>Sie haben das Recht, sich bei einer Datenschutz-Aufsichtsbehörde zu beschweren (Artikel 77 DSGVO). Für uns zuständig ist:</p>
        <p>
          Sächsische Datenschutz- und Transparenzbeauftragte<br>
          Maternistraße 17, 01067 Dresden<br>
          Telefon: 0351 85471-101<br>
          E-Mail: post@sdtb.sachsen.de
        </p>

        <h2>13. Verschlüsselung</h2>
        <p>Diese Website wird über eine verschlüsselte Verbindung (TLS) ausgeliefert. Ob eine Seite verschlüsselt übertragen wird, erkennen Sie an der Adresszeile Ihres Browsers.</p>

        <h2>14. Änderungen</h2>
        <p>Wir passen diese Erklärung an, wenn sich die Verarbeitung oder die rechtlichen Rahmenbedingungen ändern. Es gilt die jeweils auf dieser Seite veröffentlichte Fassung.</p>
      </div>
    </div>
  </section>"""

page(
    "impressum.html",
    "Impressum – Waldstein &amp; Brandt, Steuerberatung Leipzig",
    "Impressum und berufsrechtliche Angaben der Steuerberatungskanzlei Waldstein & Brandt in Leipzig.",
    IMPRESSUM,
)

page(
    "datenschutz.html",
    "Datenschutzerklärung – Waldstein &amp; Brandt, Steuerberatung Leipzig",
    "Datenschutzerklärung der Steuerberatungskanzlei Waldstein & Brandt: Server-Logfiles, Einwilligung, Kartenmaterial, Kontaktaufnahme und Ihre Rechte.",
    DATENSCHUTZ,
)
