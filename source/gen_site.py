#!/usr/bin/env python3
# Baut die statischen Seiten von Waldstein & Brandt aus einer gemeinsamen Hülle.
# Ergebnis: fertige HTML-Dateien im Projektordner (kein Build-Schritt für die Auslieferung).

import pathlib

ROOT = pathlib.Path("/workspace/kanzlei-waldstein-brandt")

NAV = [
    ("leistungen.html", "Leistungen"),
    ("kanzlei.html", "Kanzlei"),
    ("mandanten.html", "Mandanten"),
    ("kontakt.html", "Kontakt"),
]

NAV_IDS = {
    "leistungen.html": "leistungen",
    "kanzlei.html": "kanzlei",
    "mandanten.html": "mandanten",
    "kontakt.html": "kontakt",
    "index.html": "start",
}


def header(active):
    links = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == active else ""
        links.append(f'      <a class="nav__link" href="{href}"{cur}>{label}</a>')
    links = "\n".join(links)
    return f"""<header class="site-header">
  <div class="container header-inner">
    <a class="wordmark" href="index.html" aria-label="Waldstein und Brandt, Startseite">
      <span class="wordmark__name">Waldstein &amp; Brandt</span>
      <span class="wordmark__sub">Steuerberatung Leipzig</span>
    </a>
    <nav class="nav" aria-label="Hauptnavigation">
{links}
      <a class="nav__phone" href="tel:+493412245860">0341 224 58 60</a>
      <a class="btn nav__cta" href="kontakt.html#termin">Termin anfragen</a>
    </nav>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav">
      Menü <span class="nav-toggle__bars"><i></i><i></i></span>
    </button>
  </div>
</header>"""


def mobile_nav(active):
    links = "\n".join(
        f'    <a class="mobile-nav__link" href="{href}"'
        + (' aria-current="page"' if href == active else "")
        + f">{label}</a>"
        for href, label in NAV
    )
    return f"""<div class="mobile-nav" id="mobile-nav">
  <div class="mobile-nav__head">
    <span class="wordmark__name">Waldstein &amp; Brandt</span>
    <button class="mobile-nav__close" type="button">Schließen</button>
  </div>
  <nav class="mobile-nav__links" aria-label="Mobile Navigation">
{links}
  </nav>
  <a class="btn btn--solid" href="kontakt.html#termin" style="margin-top:28px;align-self:flex-start">Termin anfragen</a>
  <div class="mobile-nav__foot">
    Käthe-Kollwitz-Straße 54 · 04109 Leipzig<br>
    <a href="tel:+493412245860">0341 224 58 60</a><br>
    <a href="mailto:kanzlei@waldstein-brandt.de">kanzlei@waldstein-brandt.de</a>
  </div>
</div>"""


def footer():
    return """<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-col footer-brand">
        <a class="wordmark" href="index.html">
          <span class="wordmark__name">Waldstein &amp; Brandt</span>
          <span class="wordmark__sub">Steuerberatung Leipzig</span>
        </a>
        <p>Steuerberatung für kleine und mittlere Unternehmen in Leipzig und Sachsen. Seit 1998.</p>
      </div>
      <div class="footer-col">
        <h3>Leistungen</h3>
        <ul>
          <li><a href="leistungen.html#buchfuehrung">Buchführung</a></li>
          <li><a href="leistungen.html#jahresabschluss">Jahresabschluss</a></li>
          <li><a href="leistungen.html#steuererklaerungen">Steuererklärungen</a></li>
          <li><a href="leistungen.html#lohn-gehalt">Lohn und Gehalt</a></li>
          <li><a href="leistungen.html#existenzgruendung">Existenzgründung</a></li>
          <li><a href="leistungen.html#betriebspruefung">Betriebsprüfung</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h3>Kanzlei</h3>
        <ul>
          <li><a href="kanzlei.html">Über uns</a></li>
          <li><a href="kanzlei.html#team">Team</a></li>
          <li><a href="mandanten.html">Mandanten</a></li>
          <li><a href="kontakt.html">Kontakt</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h3>Kontakt</h3>
        <p>Käthe-Kollwitz-Straße 54<br>04109 Leipzig<br>
          <a href="tel:+493412245860">0341 224 58 60</a><br>
          <a href="mailto:kanzlei@waldstein-brandt.de">kanzlei@waldstein-brandt.de</a>
        </p>
        <p class="small muted" style="margin-top:14px">Mo–Do 8.30–17.00 Uhr<br>Fr 8.30–14.00 Uhr</p>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Waldstein &amp; Brandt Steuerberatung GbR</span>
      <div class="footer-legal">
        <a href="impressum.html">Impressum</a>
        <a href="datenschutz.html">Datenschutz</a>
        <a href="#" data-open-consent>Cookie-Einstellungen</a>
      </div>
      <span class="footer-credit">Umsetzung: Gamal Ellithy</span>
    </div>
  </div>
</footer>"""


CONSENT = """<aside class="consent" id="consent" role="dialog" aria-label="Datenschutz-Einstellungen" hidden>
  <p class="consent__title">Datenschutz-Einstellungen</p>
  <p class="consent__text">Diese Website setzt keine Analyse- oder Marketing-Cookies. Gespeichert wird nur Ihre Auswahl. Die Karte auf der Kontaktseite laden wir erst nach Ihrer Einwilligung; dabei wird Ihre IP-Adresse an OpenStreetMap übermittelt. Mehr in der <a href="datenschutz.html">Datenschutzerklärung</a>.</p>
  <div class="consent__actions">
    <button class="btn btn--solid" type="button" data-consent="all">Alle akzeptieren</button>
    <button class="btn" type="button" data-consent="necessary">Nur notwendige</button>
    <button class="btn btn--quiet" type="button" data-consent="settings">Einstellungen</button>
  </div>
  <div class="consent__settings" id="consent-settings" hidden>
    <div class="consent-row">
      <div><strong>Notwendig</strong>Ihre Einwilligungsauswahl, lokal im Browser gespeichert.</div>
      <label class="switch"><input type="checkbox" checked disabled><span></span></label>
    </div>
    <div class="consent-row">
      <div><strong>Externe Karten</strong>OpenStreetMap auf der Kontaktseite.</div>
      <label class="switch"><input type="checkbox" id="consent-maps"><span></span></label>
    </div>
    <div class="consent__actions" style="margin-top:16px">
      <button class="btn btn--solid" type="button" data-consent="save">Auswahl speichern</button>
    </div>
  </div>
</aside>"""


def page(slug, title, description, body, active=None):
    active = active or slug
    html = f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#f7f5f0">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/SourceSerif4-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
<script src="assets/js/main.js" defer></script>
</head>
<body>
<a class="skip-link" href="#main">Zum Inhalt springen</a>

{header(active)}

<main id="main">
{body}
</main>

{footer()}

{mobile_nav(active)}

{CONSENT}

</body>
</html>
"""
    (ROOT / slug).write_text(html, encoding="utf-8")
    print("geschrieben:", slug, len(html), "Zeichen")


CTA = """  <section class="cta">
    <div class="container">
      <div class="cta__grid">
        <h2 class="cta__title">Sprechen wir über Ihre Zahlen.</h2>
        <div class="cta__body">
          <p>Ein Anruf genügt. Wir melden uns innerhalb eines Werktags und finden einen Termin, der in Ihren Betrieb passt.</p>
          <div class="cta__actions">
            <a class="btn btn--on-ink" href="kontakt.html#termin">Termin anfragen</a>
            <a class="btn btn--on-ink" href="tel:+493412245860">0341 224 58 60</a>
          </div>
        </div>
      </div>
    </div>
  </section>"""

# --------------------------------------------------------------------------
# Leistungen
# --------------------------------------------------------------------------

LEISTUNGEN = [
    (
        "buchfuehrung",
        "Buchführung",
        """<p>Die laufende Buchführung ist das Gedächtnis Ihres Betriebs. Wir führen sie so, dass Sie jeden Monat eine Auswertung in der Hand haben, die Sie lesen können, ohne Steuerberater zu sein.</p>
        <p>Belege kommen digital oder auf Papier. Wir prüfen sie, buchen sie und melden uns, wenn etwas fehlt. Am Monatsende erhalten Sie die Auswertung mit einem kurzen Kommentar: Umsatz, Kosten, offene Posten und was uns aufgefallen ist.</p>""",
        [
            "Laufende Buchhaltung, als Bilanz oder als Einnahmen-Überschuss-Rechnung",
            "Digitaler Belegversand über die Kanzleisoftware oder per Post",
            "Monatliche betriebswirtschaftliche Auswertung mit Kommentar",
            "Abstimmung der Konten und offenen Posten",
            "Vorbereitung der Umsatzsteuer-Voranmeldungen",
        ],
    ),
    (
        "jahresabschluss",
        "Jahresabschluss",
        """<p>Der Jahresabschluss ist mehr als eine Pflichtabgabe. Er zeigt, wo Ihr Betrieb steht, und ist die Grundlage für Bankgespräche, Bewertungen und die nächste Investition.</p>
        <p>Wir erstellen Bilanz und Gewinn- und Verlustrechnung, gehen sie mit Ihnen durch und übernehmen die Offenlegung im Bundesanzeiger, soweit Ihr Unternehmen dazu verpflichtet ist.</p>""",
        [
            "Bilanz sowie Gewinn- und Verlustrechnung",
            "Einnahmen-Überschuss-Rechnung für kleinere Betriebe",
            "Anhang und Lagebericht, soweit erforderlich",
            "Offenlegung im Bundesanzeiger",
            "Abstimmung mit Banken und Finanzamt",
        ],
    ),
    (
        "steuererklaerungen",
        "Steuererklärungen",
        """<p>Wir erstellen die Steuererklärungen für Ihr Unternehmen und für Sie persönlich, halten die Fristen ein und stimmen jede Erklärung mit Ihnen ab, bevor sie beim Finanzamt eingeht.</p>
        <p>Wenn das Finanzamt nachfragt, übernehmen wir die Antwort. Sie erhalten den Bescheid mit unserer Prüfnotiz: was anerkannt wurde, was nicht, und ob ein Einspruch sinnvoll ist.</p>""",
        [
            "Einkommensteuer, Körperschaftsteuer, Gewerbesteuer",
            "Umsatzsteuer, einschließlich Voranmeldungen",
            "Gesonderte und einheitliche Feststellung",
            "Prüfung der Bescheide und Überwachung der Fristen",
            "Einspruch, wenn ein Bescheid fehlerhaft ist",
        ],
    ),
    (
        "lohn-gehalt",
        "Lohn und Gehalt",
        """<p>Die Lohnabrechnung muss jeden Monat stimmen, auch wenn Sie gerade keine Zeit dafür haben. Wir übernehmen sie vollständig, von der Anmeldung bis zur Jahresmeldung.</p>
        <p>Neue Mitarbeitende melden Sie uns mit den üblichen Unterlagen; wir kümmern uns um die Sozialversicherung und um die Korrespondenz mit der Krankenkasse.</p>""",
        [
            "Monatliche Lohn- und Gehaltsabrechnungen",
            "An- und Abmeldungen zur Sozialversicherung",
            "Lohnsteuer-Anmeldung und Beitragsnachweise",
            "Jahresmeldungen und Lohnsteuerbescheinigungen",
            "Auskünfte für Ihre Mitarbeitenden",
        ],
    ),
    (
        "existenzgruendung",
        "Existenzgründung",
        """<p>Vor der Gründung stehen Fragen, die später teuer werden können: Rechtsform, Umsatzsteuer, Kleinunternehmerregelung, Verträge, erste Rechnungen.</p>
        <p>Wir gehen den Fragebogen zur steuerlichen Erfassung mit Ihnen durch, rechnen die ersten Monate und sagen Ihnen, welche Pflichten ab dem ersten Tag gelten.</p>""",
        [
            "Wahl der Rechtsform und Anmeldung",
            "Fragebogen zur steuerlichen Erfassung",
            "Umsatzsteuer und Kleinunternehmerregelung nach § 19 UStG",
            "Zahlen für Businessplan und Bankgespräch",
            "Begleitung der ersten zwölf Monate",
        ],
    ),
    (
        "betriebspruefung",
        "Betriebsprüfung",
        """<p>Eine Betriebsprüfung beginnt mit einem Brief und endet oft mit Fragen, die weit zurückreichen. Je früher wir die Unterlagen sichten, desto ruhiger wird der Termin.</p>
        <p>Wir bereiten die Prüfung vor, sitzen beim Termin daneben und prüfen den Bescheid, bevor Sie ihn akzeptieren.</p>""",
        [
            "Sichtung der Unterlagen und der Prüfungsschwerpunkte",
            "Begleitung des Prüfungstermins",
            "Auswertung des Prüfungsberichts",
            "Einspruch und Aussetzung der Vollziehung",
            "Nachbereitung und Anpassung der Buchführung",
        ],
    ),
]

detail_html = []
for i, (anchor, title, text, items) in enumerate(LEISTUNGEN, start=1):
    lis = "\n".join(f"            <li>{it}</li>" for it in items)
    detail_html.append(
        f"""      <section class="detail" id="{anchor}">
        <div class="detail__head">
          <span class="detail__num">{i:02d}</span>
          <h2 class="detail__title">{title}</h2>
        </div>
        <div class="detail__body">
          <div>
{text}
          </div>
          <ul class="detail-list">
{lis}
          </ul>
        </div>
      </section>"""
    )
    if anchor == "jahresabschluss":
        detail_html.append(
            """      <figure class="figure detail-figure">
        <img src="assets/img/akten.jpg" width="1600" height="1067" alt="Ablageordner mit Mandantenunterlagen" loading="lazy">
        <figcaption class="figure__caption">Unterlagen, die wir für den Abschluss brauchen, bleiben in der Kanzlei</figcaption>
      </figure>"""
        )
    if anchor == "betriebspruefung":
        detail_html.append(
            """      <figure class="figure detail-figure">
        <img src="assets/img/pruefung.jpg" width="1600" height="1067" alt="Steuerformular mit Stift auf einem Schreibtisch" loading="lazy">
        <figcaption class="figure__caption">Prüfungsunterlagen werden vor dem Termin gesichtet</figcaption>
      </figure>"""
        )

aside_items = "\n".join(
    f'          <li><a href="#{a}">{t}</a></li>' for a, t, _, _ in LEISTUNGEN
)

LEISTUNGEN_BODY = f"""  <section class="page-head">
    <div class="container">
      <div class="page-head__grid">
        <div class="page-head__title">
          <p class="crumbs"><a href="index.html">Start</a><span>/</span>Leistungen</p>
          <h1 class="h1">Leistungen</h1>
        </div>
        <div class="page-head__aside">
          <p>Sechs Leistungen, die den Alltag eines Betriebs tragen. Sie können alle buchen oder nur die, die Sie entlasten. Wir sagen Ihnen vorher, was Sie erwarten wird.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="with-aside">
        <nav class="aside-nav" aria-label="Leistungen">
          <p class="aside-nav__title">Im Überblick</p>
          <ol>
{aside_items}
          </ol>
        </nav>
        <div>
{chr(10).join(detail_html)}

          <section class="detail" id="verguetung" style="border-bottom:0">
            <div class="detail__head">
              <span class="detail__num">–</span>
              <h2 class="detail__title">Vergütung</h2>
            </div>
            <div class="detail__body">
              <div>
                <p>Die Vergütung richtet sich nach der Steuerberatervergütungsverordnung (StBVV). Bei laufender Buchführung und Lohn arbeiten wir mit einer monatlichen Pauschale, die wir vorher schriftlich vereinbaren.</p>
                <p>Was wir nicht machen: Vermögensberatung, Rechtsberatung und die Vermittlung von Anlagen. Wenn Ihr Fall eine Zulassung braucht, die wir nicht haben, sagen wir es Ihnen und nennen Ihnen jemanden, der sie hat.</p>
              </div>
              <ul class="detail-list">
                <li>Angebot mit Pauschale nach dem Erstgespräch</li>
                <li>Keine Abrechnung nach Zeit ohne vorherige Absprache</li>
                <li>Gesonderte Angebote für Jahresabschluss und Sonderfragen</li>
              </ul>
            </div>
          </section>
        </div>
      </div>
    </div>
  </section>

{CTA}"""

page(
    "leistungen.html",
    "Leistungen – Waldstein &amp; Brandt, Steuerberatung Leipzig",
    "Buchführung, Jahresabschluss, Steuererklärungen, Lohn und Gehalt, Existenzgründung und Betriebsprüfung in Leipzig. Was wir übernehmen und wie wir abrechnen.",
    LEISTUNGEN_BODY,
)

# --------------------------------------------------------------------------
# Kanzlei
# --------------------------------------------------------------------------

TEAM = [
    (
        "team-waldstein.jpg",
        "Martin Waldstein",
        "Steuerberater · Gesellschafter",
        """<p>Hat die Kanzlei 1998 gegründet und begleitet seitdem mittelständische Betriebe durch Abschlüsse und Betriebsprüfungen. Vor der Kanzlei war er sechs Jahre in einer überörtlich tätigen Prüfungsabteilung.</p>""",
        "Jahresabschluss · Betriebsprüfung · Unternehmensteuerrecht",
    ),
    (
        "team-brandt.jpg",
        "Kathrin Brandt",
        "Steuerberaterin · Gesellschafterin",
        """<p>Seit 2014 Partnerin. Ihr Schwerpunkt liegt bei Handwerksbetrieben und bei der Lohnabrechnung: vom ersten Mitarbeitenden bis zur Lohnsteuerprüfung.</p>""",
        "Lohn und Gehalt · Existenzgründung · Handwerk",
    ),
    (
        "team-reuter.jpg",
        "Jonas Reuter",
        "Steuerberater",
        """<p>Seit 2021 im Team. Er hat die digitale Belegverarbeitung der Kanzlei aufgebaut und betreut Mandate, die ohne Papier arbeiten wollen.</p>""",
        "Buchführung · Umsatzsteuer · digitale Prozesse",
    ),
]

team_html = "\n".join(
    f"""        <article class="person">
          <div class="person__photo">
            <img src="assets/img/{img}" width="800" height="1000" alt="Porträt von {name}" loading="lazy">
          </div>
          <h3 class="person__name">{name}</h3>
          <p class="person__role">{role}</p>
          {text}
          <p class="person__meta">{focus}</p>
        </article>"""
    for img, name, role, text, focus in TEAM
)

KANZLEI_BODY = f"""  <section class="page-head">
    <div class="container">
      <div class="page-head__grid">
        <div class="page-head__title">
          <p class="crumbs"><a href="index.html">Start</a><span>/</span>Kanzlei</p>
          <h1 class="h1">Die Kanzlei</h1>
        </div>
        <div class="page-head__aside">
          <p>Vierzehn Menschen, rund 220 Mandate und eine Überzeugung: Steuerberatung ist Handwerk, kein Selbstbedienungsladen.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="split">
        <div class="split__media">
          <figure class="figure">
            <img src="assets/img/leipzig.jpg" width="1000" height="1250" alt="Gründerzeitliches Eckhaus in der Leipziger Innenstadt" loading="lazy">
            <figcaption class="figure__caption">Leipzig, Innenstadt</figcaption>
          </figure>
        </div>
        <div class="split__body">
          <p class="label"><span>01</span>Geschichte</p>
          <h2 class="h2">Seit 1998 in Leipzig</h2>
          <p class="lead" style="margin-top:22px">Martin Waldstein eröffnete die Kanzlei 1998 mit zwei Mitarbeitenden und einem Schwerpunkt: Handwerksbetriebe, die ihre Buchhaltung selbst gemacht hatten und damit nicht mehr weiterkamen.</p>
          <p>2006 zog die Kanzlei in die Käthe-Kollwitz-Straße. 2014 kam Kathrin Brandt als Partnerin dazu, 2021 Jonas Reuter als dritter Steuerberater. Gewachsen ist die Kanzlei über Empfehlungen, nicht über Anzeigen.</p>
          <dl class="address-block">
            <div>
              <dt>1998</dt>
              <dd>Gründung durch Martin Waldstein</dd>
            </div>
            <div>
              <dt>2006</dt>
              <dd>Umzug in die Käthe-Kollwitz-Straße</dd>
            </div>
            <div>
              <dt>2014</dt>
              <dd>Kathrin Brandt wird Partnerin</dd>
            </div>
            <div>
              <dt>2021</dt>
              <dd>Jonas Reuter verstärkt das Team</dd>
            </div>
          </dl>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--sand" id="team">
    <div class="container">
      <div class="section-head">
        <div class="section-head__main">
          <p class="label"><span>02</span>Team</p>
          <h2 class="h2">Drei Steuerberater, ein Team</h2>
        </div>
        <div class="section-head__aside">
          <p>Sie erreichen die Person, die Ihr Mandat bearbeitet. Bei Abwesenheit vertritt sie jemand, der Ihre Unterlagen kennt.</p>
        </div>
      </div>

      <div class="team-grid">
{team_html}
      </div>

      <div style="margin-top:56px;padding-top:34px;border-top:1px solid var(--line)">
        <p class="label label--plain"><span>Außerdem</span></p>
        <div class="grid-2" style="display:grid">
          <div>
            <p style="margin:0 0 14px"><strong style="color:var(--ink)">Susanne Krüger</strong> · Steuerfachwirtin, Büroleitung</p>
            <p style="margin:0 0 14px"><strong style="color:var(--ink)">Anja Pfeifer</strong> · Steuerfachwirtin</p>
            <p style="margin:0 0 14px"><strong style="color:var(--ink)">Tobias Lang</strong> · Steuerfachangestellter</p>
            <p style="margin:0 0 14px"><strong style="color:var(--ink)">Mirjam Seidel</strong> · Steuerfachangestellte</p>
            <p style="margin:0"><strong style="color:var(--ink)">Paul Hartmann</strong> · Steuerfachangestellter</p>
          </div>
          <div>
            <p style="margin:0 0 14px"><strong style="color:var(--ink)">Elif Yildiz</strong> · Steuerfachangestellte</p>
            <p style="margin:0 0 14px"><strong style="color:var(--ink)">Robert Kühn</strong> · Steuerfachangestellter</p>
            <p style="margin:0 0 14px"><strong style="color:var(--ink)">David Özdemir</strong> · Steuerfachangestellter</p>
            <p style="margin:0 0 14px"><strong style="color:var(--ink)">Lisa Bauer</strong> · Auszubildende</p>
            <p style="margin:0"><strong style="color:var(--ink)">Kerstin Wolf</strong> · Kauffrau für Büromanagement</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="split split--reverse">
        <div class="split__media">
          <figure class="figure">
            <img src="assets/img/schreibtisch.jpg" width="1600" height="1067" alt="Schreibtisch mit Aktenordner, Notizbuch und Kaffeetasse" loading="lazy">
            <figcaption class="figure__caption">Arbeitsplatz in der Käthe-Kollwitz-Straße</figcaption>
          </figure>
        </div>
        <div class="split__body">
          <p class="label"><span>03</span>Arbeitsweise</p>
          <h2 class="h2">Ruhig, nachvollziehbar, ohne Überraschungen</h2>
          <p class="lead" style="margin-top:22px">Wir arbeiten mit fester Zuständigkeit: Ein Mandat hat eine Bearbeiterin oder einen Bearbeiter, und die oder der kennt den Betrieb.</p>
          <p>Jede Auswertung, die das Haus verlässt, ist von einem Steuerberater geprüft. Bei Fristen melden wir uns, bevor sie knapp werden, nicht danach. Und wenn wir etwas nicht wissen, sagen wir das, statt zu raten.</p>
          <p><a class="link-arrow" href="mandanten.html">Wie die Zusammenarbeit abläuft</a></p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--sand">
    <div class="container">
      <div class="section-head">
        <div class="section-head__main">
          <p class="label"><span>04</span>Grundsätze</p>
          <h2 class="h2">Berufspflichten, die man merkt</h2>
        </div>
      </div>
      <div class="principles">
        <div class="principle">
          <h3 class="principle__title">Verschwiegenheit</h3>
          <p class="principle__text">Alles, was uns anvertraut wird, bleibt im Haus, auch nach dem Ende des Mandats. Grundlage ist <a href="https://www.gesetze-im-internet.de/stberg/__57.html" rel="noopener">§ 57 StBerG</a>.</p>
        </div>
        <div class="principle">
          <h3 class="principle__title">Unabhängigkeit</h3>
          <p class="principle__text">Keine Provisionen, keine Zuwendungen Dritter, keine Beteiligung an dem, was wir empfehlen. Die Berufsordnung verbietet es, und wir halten uns daran.</p>
        </div>
        <div class="principle">
          <h3 class="principle__title">Fortbildung</h3>
          <p class="principle__text">Steuerrecht ändert sich jedes Jahr. Fortbildung ist Berufspflicht nach § 4 Abs. 3 BOStB, und wir nehmen sie ernster als die Pflicht verlangt.</p>
        </div>
      </div>
    </div>
  </section>

{CTA}"""

page(
    "kanzlei.html",
    "Die Kanzlei – Waldstein &amp; Brandt, Steuerberatung Leipzig",
    "Seit 1998 in Leipzig: Geschichte, Team und Arbeitsweise der Steuerberatungskanzlei Waldstein & Brandt.",
    KANZLEI_BODY,
)

# --------------------------------------------------------------------------
# Mandanten
# --------------------------------------------------------------------------

MANDANTEN_BODY = f"""  <section class="page-head">
    <div class="container">
      <div class="page-head__grid">
        <div class="page-head__title">
          <p class="crumbs"><a href="index.html">Start</a><span>/</span>Mandanten</p>
          <h1 class="h1">Mandanten</h1>
        </div>
        <div class="page-head__aside">
          <p>Wer zu uns kommt, bringt einen Betrieb mit. Was wir brauchen, um ihn zu betreuen, steht hier – damit der erste Termin kein Fragebogen ist.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <div class="section-head__main">
          <p class="label"><span>01</span>Mandate</p>
          <h2 class="h2">Für wen wir arbeiten</h2>
        </div>
        <div class="section-head__aside">
          <p>Rund 220 Mandate, überwiegend aus Leipzig und dem Umland. Die meisten kommen über Empfehlungen und bleiben länger als zehn Jahre.</p>
        </div>
      </div>
      <div class="principles grid-2" style="border-top:1px solid var(--line)">
        <div class="principle">
          <h3 class="principle__title">Handwerk</h3>
          <p class="principle__text">Vom Ein-Mann-Betrieb bis zum Betrieb mit zwanzig Mitarbeitenden: Buchführung, Lohn und die Zahlen für den nächsten Kredit.</p>
        </div>
        <div class="principle">
          <h3 class="principle__title">Handel und E-Commerce</h3>
          <p class="principle__text">Umsatzsteuer im In- und Ausland, Lagerbewertung, Plattformabrechnungen und die Frage, wann ein Geschäft wirklich Geld verdient.</p>
        </div>
        <div class="principle">
          <h3 class="principle__title">Freie Berufe</h3>
          <p class="principle__text">Ärztinnen, Architekten, Ingenieure und Berater: EÜR, Umsatzsteuer, Praxisabgabe und die Trennung von Beruf und Privatvermögen.</p>
        </div>
        <div class="principle">
          <h3 class="principle__title">Gastronomie</h3>
          <p class="principle__text">Tageskasse, Lohn, Umsatzsteuer und die Frage, warum der Umsatz steigt und der Gewinn nicht.</p>
        </div>
        <div class="principle">
          <h3 class="principle__title">Vereine und gemeinnützige Organisationen</h3>
          <p class="principle__text">Steuerbefreiung, Spendenbescheinigungen, wirtschaftliche Geschäftsbetriebe und die Abgrenzung zum Verein ohne Gemeinnützigkeit.</p>
        </div>
        <div class="principle">
          <h3 class="principle__title">Existenzgründer</h3>
          <p class="principle__text">Vor der Anmeldung: Rechtsform, Umsatzsteuer, erste Rechnungen und ein Plan, der auch dem Bankgespräch standhält.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--sand">
    <div class="container">
      <div class="section-head">
        <div class="section-head__main">
          <p class="label"><span>02</span>Onboarding</p>
          <h2 class="h2">Von der Anfrage zum Mandat</h2>
        </div>
        <div class="section-head__aside">
          <p>Ein Kanzleiwechsel dauert bei uns in der Regel zwei bis drei Wochen. Der größte Teil davon ist Papier, nicht Arbeit.</p>
        </div>
      </div>

      <div class="steps grid-2">
        <div class="step">
          <span class="step__num">01</span>
          <h3 class="step__title">Erstgespräch</h3>
          <p class="step__text">Dreißig Minuten in der Kanzlei, am Telefon oder per Video. Wir klären, was Sie brauchen, wie viel Aufwand es ist und ob wir die Richtigen sind. Kostenfrei und ohne Verpflichtung.</p>
        </div>
        <div class="step">
          <span class="step__num">02</span>
          <h3 class="step__title">Vollmacht und Datenaufnahme</h3>
          <p class="step__text">Sie unterschreiben die Vollmacht, wir nehmen Ihre Daten auf: Rechtsform, Steuernummer, Finanzamt, laufende Fristen. Das dauert eine halbe Stunde.</p>
        </div>
        <div class="step">
          <span class="step__num">03</span>
          <h3 class="step__title">Bestandsaufnahme</h3>
          <p class="step__text">Wir sichten die letzten Abschlüsse und Bescheide, prüfen offene Erklärungen und sagen Ihnen, was liegen geblieben ist. Danach erhalten Sie ein Angebot mit Pauschale.</p>
        </div>
        <div class="step">
          <span class="step__num">04</span>
          <h3 class="step__title">Laufende Betreuung</h3>
          <p class="step__text">Fester Ansprechpartner, monatliche Auswertung, Jahresgespräch. Unterlagen schicken Sie digital oder geben sie am Empfang ab.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="split">
        <div class="split__media">
          <figure class="figure">
            <img src="assets/img/vollmacht.jpg" width="1600" height="1067" alt="Zwei Personen besprechen Unterlagen an einem Tisch" loading="lazy">
            <figcaption class="figure__caption">Vollmacht und Unterlagen, beim ersten Termin</figcaption>
          </figure>
        </div>
        <div class="split__body">
          <p class="label"><span>03</span>Unterlagen</p>
          <h2 class="h2">Was wir zum Start brauchen</h2>
          <p style="margin-top:22px">Nicht alles auf einmal, aber diese Punkte sollten da sein, bevor wir übernehmen:</p>
          <ul class="detail-list" style="margin-top:20px">
            <li>Vollmacht, unterschrieben</li>
            <li>Fragebogen zur steuerlichen Erfassung oder die letzten Steuerbescheide</li>
            <li>Jahresabschlüsse oder EÜR-Rechnungen der letzten zwei Jahre</li>
            <li>Liste offener Rechnungen und Forderungen</li>
            <li>Lohnunterlagen Ihrer Mitarbeitenden, falls wir den Lohn übernehmen</li>
            <li>Bei Gesellschaften: Gesellschaftsvertrag und aktuelle Gesellschafterliste</li>
          </ul>
          <p style="margin-top:22px" class="small muted">Fehlt etwas, sagen Sie es im Erstgespräch. Meist lässt sich das gemeinsam beschaffen.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--sand">
    <div class="container">
      <div class="section-head">
        <div class="section-head__main">
          <p class="label"><span>04</span>Fragen</p>
          <h2 class="h2">Häufig gefragt</h2>
        </div>
      </div>

      <div class="faq">
        <details class="faq__item">
          <summary class="faq__q">Was kostet die laufende Buchführung?<span class="faq__icon" aria-hidden="true"></span></summary>
          <div class="faq__a">Das hängt von der Zahl der Belege, der Rechtsform und dem Umfang ab. Nach dem Erstgespräch erhalten Sie ein schriftliches Angebot mit einer monatlichen Pauschale. Die Vergütung orientiert sich an der Steuerberatervergütungsverordnung (StBVV); eine Pauschale vereinbaren wir vorher und schriftlich.</div>
        </details>
        <details class="faq__item">
          <summary class="faq__q">Können wir vollständig digital zusammenarbeiten?<span class="faq__icon" aria-hidden="true"></span></summary>
          <div class="faq__a">Ja. Belege laden Sie in unser Kanzleiportal oder schicken sie per E-Mail, Termine finden auch per Video statt. Vollmachten nehmen wir digital oder im Original entgegen. Wer lieber Papier abgibt, kann das weiterhin tun.</div>
        </details>
        <details class="faq__item">
          <summary class="faq__q">Übernehmen Sie die Vertretung gegenüber dem Finanzamt?<span class="faq__icon" aria-hidden="true"></span></summary>
          <div class="faq__a">Ja, mit einer Vollmacht. Wir reichen sie beim Finanzamt ein und sind dann Ihre Vertretung in steuerlichen Angelegenheiten. Schreiben des Finanzamts kommen in dem Fall an uns; wir informieren Sie über alles, was entschieden wird.</div>
        </details>
        <details class="faq__item">
          <summary class="faq__q">Was passiert bei einer Betriebsprüfung?<span class="faq__icon" aria-hidden="true"></span></summary>
          <div class="faq__a">Wir sichten vorab die Unterlagen, bereiten die Fragen des Prüfers vor und sind beim Termin dabei. Den Prüfungsbericht prüfen wir, bevor Sie ihn akzeptieren. Wenn Positionen strittig sind, legen wir Einspruch ein und begründen ihn.</div>
        </details>
        <details class="faq__item">
          <summary class="faq__q">Wir wollen die Kanzlei wechseln. Wie läuft das ab?<span class="faq__icon" aria-hidden="true"></span></summary>
          <div class="faq__a">Sie kündigen den bestehenden Auftrag, wir fordern die Unterlagen an und prüfen, was fehlt. Den Wechsel selbst übernehmen wir; Sie unterschreiben die Vollmacht und geben die Unterlagen frei. In der Regel ist das in zwei bis drei Wochen erledigt.</div>
        </details>
        <details class="faq__item">
          <summary class="faq__q">Wie schnell bekommen wir eine Antwort?<span class="faq__icon" aria-hidden="true"></span></summary>
          <div class="faq__a">In der Regel am selben Werktag, spätestens am nächsten. In der Zeit vor Abgabefristen kann es einen Tag länger dauern; dann sagen wir es Ihnen vorher.</div>
        </details>
      </div>
    </div>
  </section>

{CTA}"""

page(
    "mandanten.html",
    "Mandanten – Waldstein &amp; Brandt, Steuerberatung Leipzig",
    "Für wen wir arbeiten, wie das Onboarding abläuft, welche Unterlagen wir zum Start brauchen und Antworten auf häufige Fragen.",
    MANDANTEN_BODY,
)

# --------------------------------------------------------------------------
# Kontakt
# --------------------------------------------------------------------------

KONTAKT_BODY = """  <section class="page-head">
    <div class="container">
      <div class="page-head__grid">
        <div class="page-head__title">
          <p class="crumbs"><a href="index.html">Start</a><span>/</span>Kontakt</p>
          <h1 class="h1">Kontakt</h1>
        </div>
        <div class="page-head__aside">
          <p>Am schnellsten geht ein Anruf. Wenn Sie schreiben möchten, nutzen Sie das Formular oder die E-Mail-Adresse unten.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="termin">
    <div class="container">
      <div class="split" style="align-items:start">
        <div class="split__body contact-form">
          <p class="label"><span>01</span>Terminanfrage</p>
          <h2 class="h2" style="margin-bottom:26px">Erstgespräch vereinbaren</h2>
          <form id="terminform" novalidate>
            <div class="form-grid">
              <div class="field">
                <label for="f-name">Name</label>
                <input id="f-name" name="name" type="text" autocomplete="name" required>
              </div>
              <div class="field">
                <label for="f-unternehmen">Unternehmen</label>
                <input id="f-unternehmen" name="unternehmen" type="text" autocomplete="organization">
              </div>
              <div class="field">
                <label for="f-email">E-Mail</label>
                <input id="f-email" name="email" type="email" autocomplete="email" required>
              </div>
              <div class="field">
                <label for="f-telefon">Telefon</label>
                <input id="f-telefon" name="telefon" type="tel" autocomplete="tel">
              </div>
              <div class="field field--full">
                <label for="f-thema">Anliegen</label>
                <select id="f-thema" name="thema" required>
                  <option value="">Bitte wählen</option>
                  <option>Laufende Buchführung</option>
                  <option>Jahresabschluss</option>
                  <option>Steuererklärungen</option>
                  <option>Lohn und Gehalt</option>
                  <option>Existenzgründung</option>
                  <option>Betriebsprüfung</option>
                  <option>Kanzleiwechsel</option>
                  <option>Sonstiges</option>
                </select>
              </div>
              <div class="field field--full">
                <label for="f-nachricht">Nachricht</label>
                <textarea id="f-nachricht" name="nachricht" required placeholder="Worum geht es? Ein paar Sätze genügen."></textarea>
              </div>
              <div class="field field--full">
                <label class="check" for="f-datenschutz">
                  <input id="f-datenschutz" name="datenschutz" type="checkbox" required>
                  <span>Ich habe die <a href="datenschutz.html">Datenschutzerklärung</a> gelesen und bin damit einverstanden, dass meine Angaben zur Bearbeitung der Anfrage verwendet werden.</span>
                </label>
              </div>
            </div>
            <div style="display:flex;flex-wrap:wrap;gap:16px;align-items:center;margin-top:26px">
              <button class="btn btn--solid" type="submit">Anfrage vorbereiten</button>
              <span class="small muted">Öffnet Ihr E-Mail-Programm mit den Angaben.</span>
            </div>
            <p class="form-note" id="form-note" tabindex="-1" hidden>Ihr E-Mail-Programm sollte sich geöffnet haben. Bitte senden Sie die Nachricht dort ab – erst dann erreicht sie uns.</p>
          </form>
        </div>

        <div class="split__body contact-direct">
          <p class="label"><span>02</span>Direkt</p>
          <dl class="address-block" style="margin-top:0;padding-top:0;border-top:0;grid-template-columns:1fr">
            <div>
              <dt>Adresse</dt>
              <dd>Waldstein &amp; Brandt<br>Käthe-Kollwitz-Straße 54<br>04109 Leipzig</dd>
            </div>
            <div>
              <dt>Telefon</dt>
              <dd><a href="tel:+493412245860">0341 224 58 60</a></dd>
            </div>
            <div>
              <dt>Fax</dt>
              <dd>0341 224 58 69</dd>
            </div>
            <div>
              <dt>E-Mail</dt>
              <dd><a href="mailto:kanzlei@waldstein-brandt.de">kanzlei@waldstein-brandt.de</a></dd>
            </div>
            <div>
              <dt>Öffnungszeiten</dt>
              <dd>Mo–Do 8.30–17.00 Uhr<br>Fr 8.30–14.00 Uhr<br>Termine auch abends nach Absprache</dd>
            </div>
          </dl>
        </div>
      </div>

      <div class="map" data-map data-src="https://www.openstreetmap.org/export/embed.html?bbox=12.35180%2C51.33410%2C12.36480%2C51.34010&amp;layer=mapnik&amp;marker=51.3370857%2C12.3583411">
        <div class="map__placeholder">
          <p class="label label--plain"><span>Karte</span></p>
          <p>Der Kartenausschnitt wird von OpenStreetMap geladen. Dabei wird Ihre IP-Adresse an die OpenStreetMap Foundation übermittelt. Ohne Ihre Einwilligung laden wir die Karte nicht.</p>
          <button class="btn btn--quiet" type="button" data-load-map>Karte laden</button>
        </div>
      </div>
      <p class="small muted" style="margin-top:14px">Kartendaten © OpenStreetMap-Mitwirkende, veröffentlicht unter der Open Database License.</p>
    </div>
  </section>

  <section class="section section--sand">
    <div class="container">
      <div class="section-head">
        <div class="section-head__main">
          <p class="label"><span>03</span>Anfahrt</p>
          <h2 class="h2">So kommen Sie zu uns</h2>
        </div>
        <div class="section-head__aside">
          <p>Die Kanzlei liegt in der Käthe-Kollwitz-Straße, zwischen Innenstadt und Bachviertel. Der Eingang ist ebenerdig, die Räume im ersten Obergeschoss sind mit dem Aufzug erreichbar.</p>
        </div>
      </div>
      <div class="principles">
        <div class="principle">
          <h3 class="principle__title">Mit der Straßenbahn</h3>
          <p class="principle__text">Vom Hauptbahnhof in etwa zehn Minuten. Die Haltestellen rund um die Käthe-Kollwitz-Straße liegen wenige Minuten zu Fuß entfernt.</p>
        </div>
        <div class="principle">
          <h3 class="principle__title">Mit dem Auto</h3>
          <p class="principle__text">Über den Innenstadtring, Abfahrt Richtung Zentrum-West. Parkplätze finden sich in den umliegenden Straßen und in den Parkhäusern am Ring.</p>
        </div>
        <div class="principle">
          <h3 class="principle__title">Zu Fuß</h3>
          <p class="principle__text">Vom Markt sind es etwa fünfzehn Minuten. Wer aus dem Bachviertel kommt, ist in fünf Minuten da.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="cta">
    <div class="container">
      <div class="cta__grid">
        <h2 class="cta__title">Lieber direkt sprechen?</h2>
        <div class="cta__body">
          <p>Wir sind montags bis freitags erreichbar. In dringenden Fristenangelegenheiten rufen Sie an; dann kümmern wir uns zuerst darum.</p>
          <div class="cta__actions">
            <a class="btn btn--on-ink" href="tel:+493412245860">0341 224 58 60</a>
            <a class="btn btn--on-ink" href="mailto:kanzlei@waldstein-brandt.de">E-Mail schreiben</a>
          </div>
        </div>
      </div>
    </div>
  </section>"""

page(
    "kontakt.html",
    "Kontakt – Waldstein &amp; Brandt, Steuerberatung Leipzig",
    "Terminanfrage, Adresse, Telefon und Öffnungszeiten der Steuerberatungskanzlei Waldstein & Brandt in Leipzig.",
    KONTAKT_BODY,
)
