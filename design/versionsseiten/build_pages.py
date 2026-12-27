"""Erzeugt neu-in-1-19/, en/whats-new-1-19/, neu-in-1-18/, en/whats-new-1-18/, neu-in-1-17/, en/whats-new-1-17/, neu-in-1-16/, en/whats-new-1-16/, neu-in-1-15/, en/whats-new-1-15/, neu-in-1-14/, en/whats-new-1-14/, neu-in-1-13/, en/whats-new-1-13/, neu-in-1-12/, en/whats-new-1-12/, neu-in-1-11/, en/whats-new-1-11/, neu-in-1-10/, en/whats-new-1-10/, neu-in-1-9/, en/whats-new-1-9/, neu-in-1-8/, en/whats-new-1-8/, versionen/ und en/versions/ der Landingpage.

Aufruf: python3 -I build_pages.py <landingpage-repo> <asc_notes.json>
Quelle der Detailseiten 1.2–1.11: deren eigenes <main> (Karten „Neu“/„Verbessert“/„Behoben“).
Quelle 0.4–1.1: die im App Store veröffentlichten Versionshinweise (ASC-API).
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
NOTES = json.loads(Path(sys.argv[2]).read_text())

DE_MONTHS = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
             "September", "Oktober", "November", "Dezember"]
EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
             "September", "October", "November", "December"]
# Store-live-Daten (Produktstatus.md §3)
RELEASES = {
    "1.18": (22, 12), "1.17": (13, 12), "1.16": (3, 12), "1.15": (1, 12), "1.14": (27, 11), "1.13": (22, 11), "1.12": (15, 11), "1.11": (7, 11), "1.10": (3, 11), "1.9": (28, 10), "1.8": (17, 10), "1.7": (12, 10), "1.6": (7, 10), "1.5": (27, 9), "1.4": (25, 9), "1.3": (23, 9),
    "1.2": (14, 9), "1.1": (15, 8), "1.0": (6, 8), "0.9": (28, 7), "0.8": (24, 7),
    "0.7": (16, 7), "0.6": (12, 7), "0.5": (7, 7), "0.4": (1, 7),
}
DETAIL_PAGES = ["1.17", "1.16", "1.15", "1.14", "1.13", "1.12", "1.11", "1.10", "1.9", "1.8", "1.7", "1.6", "1.5", "1.4", "1.3", "1.2"]
NOTE_ONLY = ["1.1", "1.0", "0.9", "0.8", "0.7", "0.6", "0.5", "0.4"]


def date(v, lang):
    d, m = RELEASES[v]
    return f"{d}. {DE_MONTHS[m - 1]} 2026" if lang == "de" else f"{d} {EN_MONTHS[m - 1]} 2026"


L = {
    "de": dict(
        detail=lambda v: f"neu-in-{v.replace('.', '-')}/",
        locale="de_DE", og="og-de.jpg", og_alt="BookSafe — Deine Bibliothek gehört dir.",
        badge="badge-de.svg", badge_alt="Laden im App Store", store="https://apps.apple.com/de/app/booksafe/id6779730178?pt=129030960&amp;ct=ios-web-sonst&amp;mt=8",
        home="Startseite", support="Support", contact="Kontakt", contact_href="support/#kontakt",
        other_name="English", other_lang="en",
        copyright="© 2026 Sisofa. Apple, das Apple-Logo und App Store sind Marken von Apple Inc.",
        back="← Zur Startseite", back2="← Zurück zur Startseite",
    ),
    "en": dict(
        detail=lambda v: f"whats-new-{v.replace('.', '-')}/",
        locale="en_US", og="og-en.jpg", og_alt="BookSafe — Your library belongs to you.",
        badge="badge-en.svg", badge_alt="Download on the App Store", store="https://apps.apple.com/app/booksafe/id6779730178?pt=129030960&amp;ct=ios-web-sonst-en&amp;mt=8",
        home="Home", support="Support", contact="Contact", contact_href="support/#contact",
        other_name="Deutsch", other_lang="de",
        copyright="© 2026 Sisofa. Apple, the Apple logo and App Store are trademarks of Apple Inc.",
        back="← Back to the home page", back2="← Back to the home page",
    ),
}

TEMPLATE = {"de": (ROOT / "neu-in-1-7/index.html").read_text(),
            "en": (ROOT / "en/whats-new-1-7/index.html").read_text()}


def style_block(lang):
    t = TEMPLATE[lang]
    return t[t.index("<style>"):t.index("</style>") + len("</style>")]


EXTRA_CSS = """
  /* Archiv (versionen/): Sprungleiste zu den Versionen und die tieferen Ebenen,
     die durch das Einbetten der Detailseiten entstehen (h3 -> h4). */
  .version-nav { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px; }
  .version-nav a {
    font-size: 14px; font-weight: 600; text-decoration: none;
    border: 1px solid var(--hairline); border-radius: 999px; padding: 4px 12px;
  }
  .version-nav a:hover { background: var(--hairline); }
  section.version { scroll-margin-top: 16px; }
  section.version > h2 { font-size: 24px; }
  section.version h3 { font-size: 18px; margin: 24px 0 4px; }
  section.version h4 { font-size: 16px; margin: 18px 0 4px; }
  section.version h4 .num { font-family: var(--font-display); color: var(--gold-deep); margin-right: 8px; }
  .more { margin-top: 18px; font-weight: 600; }
  .archive-link { display: inline-block; margin-top: 12px; font-weight: 600; }
  .film-figure.four { grid-template-columns: repeat(4, minmax(0, 1fr)); max-width: 720px; }
"""

# 1.10: drei Leseupdate-Designs nebeneinander (Grundraster der Vorlage, 3 Spalten) und ein einzelnes Stempel-Bild.
CSS_110 = """
  .film-figure.one { grid-template-columns: minmax(0, 1fr); max-width: 240px; }
"""


COPY_PLAY = {
    "de": "© 2026 Sisofa. Apple, das Apple-Logo und App Store sind Marken von Apple Inc. Google Play und das Google Play-Logo sind Marken von Google LLC.",
    "en": "© 2026 Sisofa. Apple, the Apple logo and App Store are trademarks of Apple Inc. Google Play and the Google Play logo are trademarks of Google LLC.",
}


# Bio-Links (?utm_medium=bio&utm_source=instagram|tiktok) reichen die Kennung an die
# Store-Buttons weiter. Ohne diese Parameter bleiben die statischen hrefs.
BIO_STORE = r"""<script>
(function () {
  var raw = location.search.charAt(0) === "?" ? location.search.slice(1) : location.search;
  if (!raw) return;
  var medium = null, source = null, mediums = 0, sources = 0;
  var bits = raw.split("&"), i, part, eq, key, val;
  for (i = 0; i < bits.length; i++) {
    part = bits[i];
    if (!part) continue;
    eq = part.indexOf("=");
    key = decodeURIComponent((eq < 0 ? part : part.slice(0, eq)).replace(/\+/g, " "));
    val = decodeURIComponent((eq < 0 ? "" : part.slice(eq + 1)).replace(/\+/g, " "));
    if (key === "utm_medium") { mediums++; medium = val; }
    else if (key === "utm_source") { sources++; source = val; }
  }
  if (mediums !== 1 || sources !== 1 || medium !== "bio") return;
  if (source !== "instagram" && source !== "tiktok") return;
  var ct = "ios-bio-" + source;
  var referrer = "utm_source%3D" + source + "%26utm_medium%3Dbio%26utm_campaign%3Dbio";
  var links = document.querySelectorAll('a[href*="apps.apple.com"], a[href*="play.google.com"]');
  for (i = 0; i < links.length; i++) rewrite(links[i]);
  function rewrite(link) {
    var href = link.getAttribute("href") || "";
    if (href.indexOf("https://apps.apple.com/") === 0) link.setAttribute("href", replaceParam(href, "ct", ct));
    else if (href.indexOf("https://play.google.com/") === 0) link.setAttribute("href", replaceParam(href, "referrer", referrer));
  }
  function replaceParam(href, name, value) {
    var hash = "", hi = href.indexOf("#");
    if (hi >= 0) { hash = href.slice(hi); href = href.slice(0, hi); }
    var qi = href.indexOf("?"), base = qi < 0 ? href : href.slice(0, qi), segs = [], rawSegs, n, found = false;
    if (qi >= 0) {
      rawSegs = href.slice(qi + 1).split("&");
      for (n = 0; n < rawSegs.length; n++) if (rawSegs[n]) segs.push(rawSegs[n]);
    }
    for (n = 0; n < segs.length; n++) {
      if (segs[n].split("=")[0] === name) { segs[n] = name + "=" + value; found = true; }
    }
    if (!found) segs.push(name + "=" + value);
    return base + "?" + segs.join("&") + hash;
  }
})();
</script>
"""


def page(lang, *, path, depth, title, description, og_title, og_desc, alternates,
         h1, sub, header_links, body, extra_css="", css_patch=None, copyright=None):
    c = L[lang]
    up = "../" * depth
    home_up = "../" * (depth - (1 if lang == "en" else 0))
    if lang == "de":
        extra_nav = (
            f'<a href="{home_up}autoren/">Autorinnen und Autoren</a>\n'
            f'    <a href="{home_up}versionen/">Versionen</a>\n    '
        )
    else:
        # Autoren-Angebot gibt es nur auf Deutsch. Der Link trägt hreflang und
        # einen Sprachhinweis, statt auf eine Seite zu zeigen, die es nicht gibt.
        extra_nav = (
            f'<a href="{up}autoren/" hreflang="de" lang="de">Authors (Deutsch)</a>\n'
            f'    <a href="{home_up}versions/">Versions</a>\n    '
        )
    css = style_block(lang)
    if css_patch:
        css = css_patch(css)
    css = css.replace("</style>", extra_css + "</style>")
    other_path = alternates[c["other_lang"]]
    alt_links = "\n".join(
        f'<link rel="alternate" hreflang="{k}" href="https://booksafe.app/{v}">' for k, v in
        [("en", alternates["en"]), ("de", alternates["de"]), ("x-default", alternates["de"])])
    rel_other = up + other_path
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#2C4B6B">
<title>{title}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
<meta property="og:title" content="{html.escape(og_title, quote=True)}">
<meta property="og:description" content="{html.escape(og_desc, quote=True)}">
<meta property="og:image" content="https://booksafe.app/assets/{c['og']}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{c['og_alt']}">
<meta property="og:url" content="https://booksafe.app/{path}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{c['locale']}">
<meta property="og:site_name" content="BookSafe">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(og_title, quote=True)}">
<meta name="twitter:description" content="{html.escape(og_desc, quote=True)}">
<meta name="twitter:image" content="https://booksafe.app/assets/{c['og']}">
<link rel="icon" href="{up}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{up}assets/favicon-32.png">
<link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
<meta name="apple-itunes-app" content="app-id=6779730178">
<link rel="canonical" href="https://booksafe.app/{path}">
{alt_links}
<link rel="stylesheet" href="{up}assets/tokens.css">
<link rel="stylesheet" href="{up}assets/fonts.css">
{css}
</head>
<body>

<header>
  <a class="lang-switch" href="{rel_other}" hreflang="{c['other_lang']}" lang="{c['other_lang']}">{c['other_name']}</a>
  <picture><source srcset="{up}assets/app-icon.webp" type="image/webp"><img class="icon" src="{up}assets/app-icon.png" alt="{'BookSafe App-Icon' if lang == 'de' else 'BookSafe app icon'}" width="72" height="72"></picture>
  <h1>{h1}</h1>
  <p class="sub">{sub}</p>
{header_links}
</header>

<main>
{body}
</main>

<footer>
  <nav>
    <a href="{home_up}">{c['home']}</a>
    <a href="{home_up}support/">{c['support']}</a>
    <a href="{home_up}{c['contact_href']}">{c['contact']}</a>
    {extra_nav}<a href="{rel_other}" hreflang="{c['other_lang']}" lang="{c['other_lang']}">{c['other_name']}</a>
  </nav>
  <p>BookSafe · Sisofa · <a href="mailto:kontakt@sisofa.de">kontakt@sisofa.de</a></p>
  <p>{copyright or c['copyright']}</p>
</footer>

{BIO_STORE}
<script data-goatcounter="https://booksafe.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
"""


def good_to_know(lang, depth):
    """Die Karte „Gut zu wissen“ wörtlich aus der 1.7-Seite."""
    t = TEMPLATE[lang]
    key = "<h2>Gut zu wissen</h2>" if lang == "de" else "<h2>Good to know</h2>"
    i = t.rindex('<section class="card">', 0, t.index(key))
    j = t.index("</section>", i) + len("</section>")
    return "  " + t[i:j].strip()


# ---------------------------------------------------------------- Neu in 1.8
def film_figure(lang, up):
    names = {"de": [("gilded", "Glanz", "goldene Ziffern auf blau-violettem Verlauf"),
                    ("clothbound", "Einband", "Karteikarte „Lesekatalog“ mit Stempel auf grünem Leinen"),
                    ("almanac", "Almanach", "Titelseite der Zeitung „The BookSafe Almanac“"),
                    ("passport", "Lesepass", "Titelseite „Ein Jahr in Büchern“ mit Ticket „42 Bücher“ und Stempel")],
             "en": [("gilded", "Gilded", "golden numbers on a blue-violet gradient"),
                    ("clothbound", "Clothbound", "“Reading catalogue” index card with a stamp on green cloth"),
                    ("almanac", "Almanac", "front page of “The BookSafe Almanac”"),
                    ("passport", "Passport", "title page “A Year in Books” with a “42 books” ticket and a stamp")]}[lang]
    pre = "Filmdesign" if lang == "de" else "film design"
    figs = []
    for key, name, alt in names:
        a = f"{pre} {name}: {alt}" if lang == "de" else f"{name} {pre}: {alt}"
        figs.append(f"""      <figure>
        <picture><source srcset="{up}assets/{lang}-film-{key}.webp" type="image/webp"><img src="{up}assets/{lang}-film-{key}.jpg" alt="{html.escape(a, quote=True)}" loading="lazy" width="720" height="1561"></picture>
        <figcaption>{name}</figcaption>
      </figure>""")
    return '    <div class="film-figure">\n' + "\n".join(figs) + "\n    </div>"


def four_films(css):
    css = css.replace("/* Filmdesigns (1.7): drei gerenderte Filmszenen nebeneinander, gleiche Groesse (720 x 1561). */",
                      "/* Filmdesigns (1.8): vier gerenderte Filmszenen nebeneinander, gleiche Groesse (720 x 1561). */")
    i = css.index(".film-figure {")
    j = css.index("}", i)
    blk = css[i:j].replace("repeat(3, minmax(0, 1fr))", "repeat(4, minmax(0, 1fr))").replace("max-width: 560px", "max-width: 720px")
    return css[:i] + blk + css[j:]


def build_18(lang):
    up = "../" if lang == "de" else "../../"
    if lang == "de":
        body = f"""
  <section class="card lead">
    <h2>Worum es in diesem Update geht</h2>
    <p>BookSafe 1.8 ist das Update für alle, die Comics und Reihen sammeln: Comics wie Asterix werden richtig erkannt, Cover, Band und „Bände gesamt“ trägst du schon beim Anlegen ein, und der Jahresrückblick bekommt sein viertes Filmdesign — den „Lesepass“.</p>
    <p>Diese Seite beschreibt die Änderungen ausführlicher, als es in die Versionshinweise im App Store passt.</p>
    <p class="updated">Version 1.8 · veröffentlicht am 17. Oktober 2026</p>
  </section>

  <section class="card">
    <h2>Neu</h2>

    <h3><span class="num">1</span>Ein viertes Filmdesign: der Lesepass</h3>
    <p>Neben „Glanz“, „Einband“ und „Almanach“ gibt es im Jahresrückblick jetzt den <strong>Lesepass</strong>. Er erzählt dein Lesejahr als Comic-Ausweis: zehn Seiten zum Umblättern, mit Stempeln, Ticket und eigenem Song. Der Film dauert 80 Sekunden. Du wählst ihn wie die anderen Designs über den Paletten-Knopf.</p>
{film_figure(lang, up)}

    <h3><span class="num">2</span>Den Jahresrückblick als Bild oder als Video teilen</h3>
    <p>Der Teilen-Knopf im Jahresrückblick fragt jetzt, was du teilen möchtest: <strong>„Bild teilen“</strong> für die Übersicht deines Jahres oder <strong>„Video teilen“</strong> für den Film im gewählten Design. Das Video lässt sich teilen, ohne den Film vorher anzusehen.</p>

    <h3><span class="num">3</span>Das Cover schon beim Anlegen</h3>
    <p>In „Buch hinzufügen“ wählst du das Cover gleich mit — aus der Fotobibliothek oder direkt abfotografiert. Beim Abfotografieren schneidet BookSafe das Cover automatisch zu. Im Buchdetail geht beides unter „Cover ändern“.</p>

    <h3><span class="num">4</span>Band und „Bände gesamt“ von Hand</h3>
    <p>Beim Anlegen trägst du unter „Reihe“ jetzt auch den Band und die Zahl der Bände ein. „Bände gesamt“ lässt sich außerdem im Reihen-Blatt des Buchdetails ändern. Was du selbst einträgst, überschreibt die Automatik nicht.</p>

    <h3><span class="num">5</span>Kontakt &amp; Feedback in den Einstellungen</h3>
    <p>In den Einstellungen gibt es jetzt <strong>„Kontakt &amp; Feedback“</strong>. Es öffnet eine Mail an uns, in der App-Version und Gerät schon stehen. Daten aus deiner Bibliothek gehen nicht mit.</p>
  </section>

  <section class="card">
    <h2>Verbessert</h2>
    <ul>
      <li>Comics werden richtig erkannt: der Albumtitel statt eines Reihennamens mit Nummer — etwa „Asterix und Kleopatra“ statt „Asterix 02“ —, die richtige Reihe statt eines Verlagstitels und das Genre „Comic“ statt „Roman“</li>
      <li>eine ISBN, die zu einer Sammelbox gehört, wird als Box angelegt statt als Band 1</li>
      <li>„Daten bereinigen“ in den Einstellungen korrigiert die Reihe bereits gespeicherter Bücher</li>
      <li>sauberere Reihennamen und Untertitel: ohne Katalog-Klammern und Bindestrich-Ketten, ohne Werbetext im Untertitel</li>
      <li>Spin-offs landen in ihrer eigenen Reihe</li>
    </ul>
    <p class="note">Dazu viele weitere Detailverbesserungen.</p>
  </section>

  <section class="card">
    <h2>Ältere Versionen</h2>
    <p>Was BookSafe seit Version 0.4 dazugelernt hat — vom Ausleih-Tracker über iCloud-Sync und die Apple Watch bis zu den Filmen im Jahresrückblick —, steht gesammelt im Archiv. Zusammen zeigen die Versionen, was die App heute alles kann.</p>
    <a class="archive-link" href="../versionen/">Zum Archiv der älteren Versionen →</a>
  </section>

{good_to_know(lang, 1)}
"""
        return page(lang, path="neu-in-1-8/", depth=1,
                    title="BookSafe — Neu in Version 1.8",
                    description="Was BookSafe 1.8 neu bringt: Filmdesign „Lesepass“, Teilen als Bild oder Video, Cover und Band beim Anlegen und Comics wie Asterix richtig erkannt.",
                    og_title="BookSafe — Neu in Version 1.8",
                    og_desc="Das Update für Comic- und Reihensammler: Comics richtig erkannt, Cover und Band schon beim Anlegen, dazu der Lesepass als viertes Filmdesign — im Detail.",
                    alternates={"de": "neu-in-1-8/", "en": "en/whats-new-1-8/"},
                    h1="Neu in Version 1.8", sub="Im App Store seit 17. Oktober 2026",
                    header_links='  <a class="home" href="../">← Zur Startseite</a>',
                    body=body, css_patch=four_films)
    body = f"""
  <section class="card lead">
    <h2>What this update is about</h2>
    <p>BookSafe 1.8 is the update for everyone who collects comics and series: comics like Asterix are recognised correctly, you enter the cover, the volume and “Total volumes” right when adding a book, and Year in Review gets its fourth film design — the “Passport”.</p>
    <p>This page describes the changes in more detail than fits into the App Store release notes.</p>
    <p class="updated">Version 1.8 · released 17 October 2026</p>
  </section>

  <section class="card">
    <h2>New</h2>

    <h3><span class="num">1</span>A fourth film design: the Passport</h3>
    <p>Alongside “Gilded”, “Clothbound” and “Almanac”, Year in Review now offers the <strong>Passport</strong>. It tells your reading year as a comic-style ID: ten pages to flip through, with stamps, a ticket and its own song. The film runs 80 seconds. Pick it like the other designs with the palette button.</p>
{film_figure(lang, up)}

    <h3><span class="num">2</span>Share Year in Review as an image or as a video</h3>
    <p>The share button in Year in Review now asks what you want to share: <strong>“Share image”</strong> for the overview of your year, or <strong>“Share video”</strong> for the film in the design you picked. You can share the video without watching the film first.</p>

    <h3><span class="num">3</span>The cover right when adding a book</h3>
    <p>In “Add Book” you pick the cover straight away — from your photo library or photographed on the spot. When you take a photo, BookSafe crops the cover automatically. In the book details, both work under “Change cover”.</p>

    <h3><span class="num">4</span>Volume and “Total volumes” by hand</h3>
    <p>When adding a book you can now enter the volume and the number of volumes under “Series”. “Total volumes” can also be changed in the series sheet of the book details. Automatic updates never overwrite what you entered yourself.</p>

    <h3><span class="num">5</span>Contact &amp; Feedback in Settings</h3>
    <p>Settings now have <strong>“Contact &amp; Feedback”</strong>. It opens an email to us with the app version and device already filled in. No data from your library is included.</p>
  </section>

  <section class="card">
    <h2>Improved</h2>
    <ul>
      <li>comics are recognised correctly: the album title instead of a series name with a number such as “Asterix 02”, the right series instead of a publisher’s title, and the genre “Comic” instead of “Novel”</li>
      <li>an ISBN that belongs to a box set is added as the box instead of as volume 1</li>
      <li>“Clean Up Data” in Settings fixes the series of books you have already saved</li>
      <li>cleaner series names and subtitles: no catalogue brackets or hyphen chains, no marketing copy in the subtitle</li>
      <li>spin-offs land in their own series</li>
    </ul>
    <p class="note">Plus many further refinements.</p>
  </section>

  <section class="card">
    <h2>Earlier versions</h2>
    <p>Everything BookSafe has learned since version 0.4 — from the loan tracker to iCloud sync and the Apple Watch to the Year in Review films — is collected in the archive. Together, the versions show everything the app can do today.</p>
    <a class="archive-link" href="../versions/">Go to the archive of earlier versions →</a>
  </section>

{good_to_know(lang, 2)}
"""
    return page(lang, path="en/whats-new-1-8/", depth=2,
                title="BookSafe — What’s new in version 1.8",
                description="What BookSafe 1.8 adds: the “Passport” film design, sharing as image or video, cover and volume when adding a book, and comics recognised correctly.",
                og_title="BookSafe — What’s new in version 1.8",
                og_desc="Comics recognised correctly, cover and volume when adding a book, plus the Passport as a fourth film design.",
                alternates={"de": "neu-in-1-8/", "en": "en/whats-new-1-8/"},
                h1="What’s new in version 1.8", sub="On the App Store since 17 October 2026",
                header_links='  <a class="home" href="../">← Back to the home page</a>',
                body=body, css_patch=four_films)


# ---------------------------------------------------------------- Neu in 1.9
def build_19(lang):
    if lang == "de":
        body = f"""
  <section class="card lead">
    <h2>Worum es in diesem Update geht</h2>
    <p>BookSafe 1.9 nimmt dir Handgriffe ab: Jede gebündelte Reihe bekommt auf Wunsch ihr eigenes Bild, Bücher legst du gleich mit allen Angaben an, und Lesesitzungen trägst du auch ohne Dauer nach. Außerdem sagt BookSafe jetzt Bescheid, wenn der Katalog der Deutschen Nationalbibliothek gestört ist.</p>
    <p>Diese Seite beschreibt die Änderungen ausführlicher, als es in die Versionshinweise im App Store passt.</p>
    <p class="updated">Version 1.9 · veröffentlicht am 28. Oktober 2026</p>
  </section>

  <section class="card">
    <h2>Neu</h2>

    <h3><span class="num">1</span>Ein eigenes Bild für jede Reihe</h3>
    <p>Mit „Reihen bündeln“ steht jede Reihe als eine Kachel in der Bibliothek. Statt des Farbverlaufs kann diese Kachel jetzt ein eigenes <strong>Reihenbild</strong> zeigen: Halte die Reihen-Kachel gedrückt oder öffne das Menü in der Reihe und wähle ein Foto aus deiner Fotobibliothek, fotografiere ein Bild oder nimm das Cover eines Bandes. Der Reihenname steht weiter gut lesbar darüber. Das Reihenbild gilt auf dem jeweiligen Gerät und reist im Bibliotheks-Backup mit.</p>

    <h3><span class="num">2</span>Bücher gleich mit allen Angaben anlegen</h3>
    <p>In „Buch hinzufügen“ klappst du jetzt <strong>„Weitere Angaben“</strong> auf und trägst Verlag, Erscheinungsdatum, Erstveröffentlichung, Originaltitel, Übersetzung, Sprachen und Beschreibung gleich beim Anlegen ein. Du musst das Buch danach nicht mehr heraussuchen, um den Rest zu ergänzen. Was du selbst einträgst, überschreibt die Automatik nicht.</p>

    <h3><span class="num">3</span>Lesesitzungen auch ohne Dauer nachtragen</h3>
    <p>Beim Nachtragen einer Lesesitzung reichen jetzt die gelesenen Seiten — eine Dauer musst du nicht mehr angeben. Die Seiten stellst du per Schiebebalken ein oder tippst „Seiten gelesen“ direkt ein. Die Dauer geht per Schiebebalken, als Zahl oder per Schnellwahl. Dein Lesetempo rechnet BookSafe nur aus Sitzungen mit Seiten und Dauer.</p>
  </section>

  <section class="card">
    <h2>Verbessert</h2>
    <ul>
      <li>Ist der Katalog der Deutschen Nationalbibliothek gestört, sagt BookSafe das: Titel- und Autorensuche zeigen einen Hinweis statt „Keine Treffer“ — auch dann, wenn nur englische Ausgaben gefunden wurden und deutsche fehlen können</li>
      <li>deutsche Ausgaben britischer Verlage werden per ISBN gefunden</li>
      <li>Reihenangaben aus dem Katalog wie „Robert Langdon ; 1“ werden als Reihe mit Band erkannt</li>
      <li>Gesamtausgaben werden auch erkannt, wenn die Reihe in deiner Bibliothek anders geschrieben ist</li>
      <li>Jahresrückblick und Filme zeigen große Zahlen mit Tausenderpunkt, etwa „23.382“ Seiten</li>
      <li>„Bibliothek PDF“ ist auf Englisch durchgehend englisch — Titel, Seitenzahlen und Dateiname</li>
    </ul>
    <p class="note">Dazu viele weitere Detailverbesserungen.</p>
  </section>

  <section class="card">
    <h2>Ältere Versionen</h2>
    <p>Was BookSafe seit Version 0.4 dazugelernt hat — vom Ausleih-Tracker über iCloud-Sync und die Apple Watch bis zu den Filmen im Jahresrückblick —, steht gesammelt im Archiv. Zusammen zeigen die Versionen, was die App heute alles kann.</p>
    <a class="archive-link" href="../versionen/">Zum Archiv der älteren Versionen →</a>
  </section>

{good_to_know(lang, 1)}
"""
        return page(lang, path="neu-in-1-9/", depth=1,
                    title="BookSafe — Neu in Version 1.9",
                    description="Was BookSafe 1.9 neu bringt: ein eigenes Bild je Reihe, Bücher gleich vollständig anlegen, Lesesitzungen ohne Dauer und ein Hinweis bei Katalogstörung.",
                    og_title="BookSafe — Neu in Version 1.9",
                    og_desc="Ein eigenes Bild für jede Reihe, Bücher gleich mit allen Angaben anlegen und Lesesitzungen auch ohne Dauer nachtragen — im Detail.",
                    alternates={"de": "neu-in-1-9/", "en": "en/whats-new-1-9/"},
                    h1="Neu in Version 1.9", sub="Im App Store seit 28. Oktober 2026",
                    header_links='  <a class="home" href="../">← Zur Startseite</a>',
                    body=body)
    body = f"""
  <section class="card lead">
    <h2>What this update is about</h2>
    <p>BookSafe 1.9 saves you a few steps: every grouped series can have its own image, you add books with all their details right away, and you can log reading sessions even without a duration. BookSafe also tells you when the German National Library catalogue is disrupted.</p>
    <p>This page describes the changes in more detail than fits into the App Store release notes.</p>
    <p class="updated">Version 1.9 · released 28 October 2026</p>
  </section>

  <section class="card">
    <h2>New</h2>

    <h3><span class="num">1</span>Your own image for every series</h3>
    <p>With “Group Series”, each series appears as a single tile in your library. Instead of the colour gradient, that tile can now show its own <strong>series image</strong>: long-press the series tile or open the menu in the series, then pick a photo from your library, take a picture or use the cover of one of its volumes. The series name stays readable on top. The series image applies to that device and travels with your library backup.</p>

    <h3><span class="num">2</span>Add books with all their details right away</h3>
    <p>In “Add Book” you can now expand <strong>“More Details”</strong> and enter publisher, release date, first published, original title, translation, languages and description while adding the book. No need to look the book up again afterwards to fill in the rest. Automatic updates never overwrite what you entered yourself.</p>

    <h3><span class="num">3</span>Log reading sessions even without a duration</h3>
    <p>When you log a reading session after the fact, the pages you read are now enough — a duration is no longer required. Set the pages with a slider or type in “Pages read” directly. The duration works with a slider, as a number or with a quick pick. BookSafe calculates your reading pace only from sessions that have both pages and a duration.</p>
  </section>

  <section class="card">
    <h2>Improved</h2>
    <ul>
      <li>when the German National Library catalogue is disrupted, BookSafe says so: title and author search show a notice instead of “No results” — even when only English editions were found and German ones may be missing</li>
      <li>German editions from British publishers are found by ISBN</li>
      <li>series details from the catalogue such as “Robert Langdon ; 1” are recognised as a series with its volume</li>
      <li>complete editions are detected even when the series is spelled differently in your library</li>
      <li>Year in Review and its films show large numbers with thousands separators, such as “23,382” pages</li>
      <li>“Library PDF” is fully in English when your device is set to English — title, page numbers and file name</li>
    </ul>
    <p class="note">Plus many further refinements.</p>
  </section>

  <section class="card">
    <h2>Earlier versions</h2>
    <p>Everything BookSafe has learned since version 0.4 — from the loan tracker to iCloud sync and the Apple Watch to the Year in Review films — is collected in the archive. Together, the versions show everything the app can do today.</p>
    <a class="archive-link" href="../versions/">Go to the archive of earlier versions →</a>
  </section>

{good_to_know(lang, 2)}
"""
    return page(lang, path="en/whats-new-1-9/", depth=2,
                title="BookSafe — What’s new in version 1.9",
                description="What BookSafe 1.9 adds: your own image for every series, full details when adding a book, sessions without a duration and a catalogue-outage notice.",
                og_title="BookSafe — What’s new in version 1.9",
                og_desc="Your own image for every series, add books with all their details right away and log reading sessions even without a duration — in detail.",
                alternates={"de": "neu-in-1-9/", "en": "en/whats-new-1-9/"},
                h1="What’s new in version 1.9", sub="On the App Store since 28 October 2026",
                header_links='  <a class="home" href="../">← Back to the home page</a>',
                body=body)


# ---------------------------------------------------------------- Neu in 1.10
def leseupdate_figure(lang, up):
    names = {"de": [("booksafe", "BookSafe", "Karte mit Spruch des Tages, einem Buch am Lesen und zwei beendeten Büchern"),
                    ("newspaper", "Zeitung 1900", "Zeitungsseite „The BookSafe Almanac“ mit Büchern am Lesen und Stempeln „Beendet“"),
                    ("passport", "Lesepass", "Ausweis-Seite „Leseupdate“ mit Fortschritt in Prozent und Stempeln „Beendet“")],
             "en": [("booksafe", "BookSafe", "card with the quote of the day, a book in progress and two finished books"),
                    ("newspaper", "Newspaper 1900", "“The BookSafe Almanac” front page with books in progress and “Finished” stamps"),
                    ("passport", "Passport", "passport page “Reading update” with progress in percent and “Finished” stamps")]}[lang]
    pre = "Leseupdate im Design" if lang == "de" else "Reading update in the design"
    figs = []
    for key, name, alt in names:
        a = f"{pre} {name}: {alt}"
        figs.append(f"""      <figure>
        <picture><source srcset="{up}assets/{lang}-leseupdate-{key}.webp" type="image/webp"><img src="{up}assets/{lang}-leseupdate-{key}.jpg" alt="{html.escape(a, quote=True)}" loading="lazy" width="720" height="1564"></picture>
        <figcaption>{name}</figcaption>
      </figure>""")
    return '    <div class="film-figure">\n' + "\n".join(figs) + "\n    </div>"


def milestones_figure(lang, up):
    alt, cap = {"de": ("Meilensteine mit Stempeln, darunter der neue Exzellent-Stempel „Erstes Buch“", "Meilensteine"),
                "en": ("Milestones with stamps, including the new Excellent stamp “First book”", "Milestones")}[lang]
    return f"""    <div class="film-figure one">
      <figure>
        <picture><source srcset="{up}assets/{lang}-milestones.webp" type="image/webp"><img src="{up}assets/{lang}-milestones.jpg" alt="{html.escape(alt, quote=True)}" loading="lazy" width="720" height="1564"></picture>
        <figcaption>{cap}</figcaption>
      </figure>
    </div>"""


def build_110(lang):
    up = "../" if lang == "de" else "../../"
    if lang == "de":
        body = f"""
  <section class="card lead">
    <h2>Worum es in diesem Update geht</h2>
    <p>BookSafe 1.10 macht dein Leseupdate persönlicher: Du teilst es in fünf Designs, und es zeigt jetzt auch die Bücher, die du zuletzt beendet hast. Dazu kommen neun neue Stempel für deine Lesemeilensteine.</p>
    <p>Diese Seite beschreibt die Änderungen ausführlicher, als es in die Versionshinweise im App Store passt.</p>
    <p class="updated">Version 1.10 · veröffentlicht am 3. November 2026</p>
  </section>

  <section class="card">
    <h2>Neu</h2>

    <h3><span class="num">1</span>Leseupdate teilen mit Designwahl</h3>
    <p>Der Teilen-Knopf im Heute-Tab öffnet jetzt eine Vorschau mit fünf Designs: <strong>BookSafe, Modern, Jahrbuch, Zeitung 1900 und Lesepass</strong>. Wische durch die Karten oder tippe, um das Design zu wechseln, und teile dann dein Leseupdate. BookSafe merkt sich deine Wahl.</p>

    <h3><span class="num">2</span>Beendete Bücher im Leseupdate</h3>
    <p>Dein Leseupdate zeigt jetzt auch <strong>beendete Bücher mit ihrer Bewertung</strong> — alle seit deinem letzten geteilten Leseupdate oder, wenn das länger her ist, die letzten drei. Dazu stehen auf der Karte der Fortschritt in Prozent, das Format und das Genre.</p>
{leseupdate_figure(lang, up)}

    <h3><span class="num">3</span>Neun weitere Stempel für deine Lesemeilensteine</h3>
    <p>Neu sind <strong>Bücher-Stempel bis 200</strong>, drei <strong>Exzellent-Stempel</strong> im Look des Exzellent-Siegels für dein erstes, zehntes und 25. Buch mit sechs Sternen und zwei Stempel für <strong>10.000 und 25.000 gelesene Seiten</strong>. Wer schon so weit ist, bekommt sie sofort.</p>
{milestones_figure(lang, up)}
  </section>

  <section class="card">
    <h2>Verbessert</h2>
    <ul>
      <li>Die Filmdesigns im Jahresrückblick heißen jetzt wie die Leseupdate-Designs: Modern, Jahrbuch, Zeitung 1900 und Lesepass</li>
    </ul>
    <p class="note">Dazu viele weitere Detailverbesserungen.</p>
  </section>

  <section class="card">
    <h2>Ältere Versionen</h2>
    <p>Was BookSafe seit Version 0.4 dazugelernt hat — vom Ausleih-Tracker über iCloud-Sync und die Apple Watch bis zu den Filmen im Jahresrückblick —, steht gesammelt im Archiv. Zusammen zeigen die Versionen, was die App heute alles kann.</p>
    <a class="archive-link" href="../versionen/">Zum Archiv der älteren Versionen →</a>
  </section>

{good_to_know(lang, 1)}
"""
        return page(lang, path="neu-in-1-10/", depth=1,
                    title="BookSafe — Neu in Version 1.10",
                    description="Was BookSafe 1.10 neu bringt: das Leseupdate in fünf Designs teilen, beendete Bücher mit Bewertung und neun neue Stempel.",
                    og_title="BookSafe — Neu in Version 1.10",
                    og_desc="Dein Leseupdate in fünf Designs, mit den Büchern, die du zuletzt beendet hast, und neun neue Stempel — im Detail.",
                    alternates={"de": "neu-in-1-10/", "en": "en/whats-new-1-10/"},
                    h1="Neu in Version 1.10", sub="Im App Store seit 3. November 2026",
                    header_links='  <a class="home" href="../">← Zur Startseite</a>',
                    body=body, extra_css=CSS_110)
    body = f"""
  <section class="card lead">
    <h2>What this update is about</h2>
    <p>BookSafe 1.10 makes your reading update more personal: you share it in five designs, and it now also shows the books you’ve just finished. On top of that come nine new stamps for your reading milestones.</p>
    <p>This page describes the changes in more detail than fits into the App Store release notes.</p>
    <p class="updated">Version 1.10 · released 3 November 2026</p>
  </section>

  <section class="card">
    <h2>New</h2>

    <h3><span class="num">1</span>Share your reading update with a choice of design</h3>
    <p>The share button on the Today tab now opens a preview with five designs: <strong>BookSafe, Modern, Yearbook, Newspaper 1900 and Passport</strong>. Swipe through the cards or tap to switch the design, then share your reading update. BookSafe remembers your choice.</p>

    <h3><span class="num">2</span>Finished books in your reading update</h3>
    <p>Your reading update now also shows <strong>finished books with their rating</strong> — all since your last shared reading update or, if that was a while ago, the last three. The card also shows progress in percent, format and genre.</p>
{leseupdate_figure(lang, up)}

    <h3><span class="num">3</span>Nine more stamps for your reading milestones</h3>
    <p>New are <strong>book stamps up to 200</strong>, three <strong>Excellent stamps</strong> in the style of the Excellent seal for your first, tenth and 25th six-star book, and two stamps for <strong>10,000 and 25,000 pages read</strong>. If you’re already there, you get them right away.</p>
{milestones_figure(lang, up)}
  </section>

  <section class="card">
    <h2>Improved</h2>
    <ul>
      <li>the film designs in Year in Review now share the names of the reading update designs: Modern, Yearbook, Newspaper 1900 and Passport</li>
    </ul>
    <p class="note">Plus many further refinements.</p>
  </section>

  <section class="card">
    <h2>Earlier versions</h2>
    <p>Everything BookSafe has learned since version 0.4 — from the loan tracker to iCloud sync and the Apple Watch to the Year in Review films — is collected in the archive. Together, the versions show everything the app can do today.</p>
    <a class="archive-link" href="../versions/">Go to the archive of earlier versions →</a>
  </section>

{good_to_know(lang, 2)}
"""
    return page(lang, path="en/whats-new-1-10/", depth=2,
                title="BookSafe — What’s new in version 1.10",
                description="What BookSafe 1.10 adds: share your reading update in five designs, finished books with their rating, and nine new stamps.",
                og_title="BookSafe — What’s new in version 1.10",
                og_desc="Your reading update in five designs, with the books you’ve just finished, plus nine new stamps — in detail.",
                alternates={"de": "neu-in-1-10/", "en": "en/whats-new-1-10/"},
                h1="What’s new in version 1.10", sub="On the App Store since 3 November 2026",
                header_links='  <a class="home" href="../">← Back to the home page</a>',
                body=body, extra_css=CSS_110)


# ---------------------------------------------------------------- Neu in 1.11
def single_figure(lang, up, key, alt, cap):
    return f"""    <div class="film-figure one">
      <figure>
        <picture><source srcset="{up}assets/{lang}-{key}.webp" type="image/webp"><img src="{up}assets/{lang}-{key}.jpg" alt="{html.escape(alt, quote=True)}" loading="lazy" width="720" height="1564"></picture>
        <figcaption>{cap}</figcaption>
      </figure>
    </div>"""


def dreamy_figure(lang, up):
    names = {"de": [("01", "Titelseite „Dein Lesejahr 2026“ mit Mondsichel", "Titelseite"),
                    ("03", "42 Bücher gelesen, jeder Stern ein Buch", "Deine Bücher"),
                    ("11", "Abschlussbild „Träum weiter“ mit Vollmond", "Abschlussbild")],
             "en": [("01", "Title page “Your reading year 2026” with a crescent moon", "Title page"),
                    ("03", "42 books read, each star a book", "Your books"),
                    ("11", "Closing image “Keep dreaming” with a full moon", "Closing image")]}[lang]
    figs = []
    for key, alt, cap in names:
        figs.append(f"""      <figure>
        <picture><source srcset="{up}assets/film-dreamy/{lang}-{key}.webp" type="image/webp"><img src="{up}assets/film-dreamy/{lang}-{key}.jpg" alt="{html.escape(alt, quote=True)}" loading="lazy" width="480" height="853"></picture>
        <figcaption>{cap}</figcaption>
      </figure>""")
    return '    <div class="film-figure">\n' + "\n".join(figs) + "\n    </div>"


def build_111(lang):
    up = "../" if lang == "de" else "../../"
    if lang == "de":
        impression = single_figure(lang, up, "impression", "Blatt „Mein Eindruck“ mit Sternen, Stimmungen, der Frage „Würdest du es wieder lesen?“ und Punkten für Figuren, Handlung und Schreibstil", "Mein Eindruck")
        stamp = single_figure(lang, up, "stamp-detail", "Blatt zum Stempel „Wälzer“: Erklärung, wie du ihn bekommst, und das Buch, mit dem du ihn erreicht hast", "Stempel-Erklärung")
        body = f"""
  <section class="card lead">
    <h2>Worum es in diesem Update geht</h2>
    <p>BookSafe 1.11 fragt, wie ein Buch wirklich war: Du hältst deinen Eindruck fest, findest Bücher nach Stimmung wieder und teilst dein Lesejahr im neuen Design „Verträumt“. Dazu kommen die SuB-Leiche im Film und fünf Challenge-Stempel, die dir erklären, wie du sie bekommst.</p>
    <p>Diese Seite beschreibt die Änderungen ausführlicher, als es in die Versionshinweise im App Store passt.</p>
    <p class="updated">Version 1.11 · veröffentlicht am 7. November 2026</p>
  </section>

  <section class="card">
    <h2>Neu</h2>

    <h3><span class="num">1</span>Mein Eindruck</h3>
    <p>Sterne sagen nicht alles. Wenn du ein Buch beendest, hältst du jetzt fest, wie es war: <strong>bis zu drei Stimmungen</strong>, von spannend über gemütlich bis herzzerreißend, <strong>Punkte für Figuren, Handlung und Schreibstil</strong>, ob du es <strong>wieder lesen</strong> würdest, und eine Notiz. Dein Eindruck steht im Buchdetail, und die Bibliothek filtert nach Stimmung und „Wieder lesen“. Wenn du das Blatt nach dem Beenden nicht sehen möchtest, stellst du es in den Einstellungen ab.</p>
{impression}

    <h3><span class="num">2</span>Das Design „Verträumt“</h3>
    <p>Eine Mondnacht als <strong>fünfter Film</strong> im Jahresrückblick: Deine Bücher ruhen auf Wolken, Zahlen werden zu Sternen, und aus der Mondsichel wird ein Vollmond. Dasselbe Design gibt es als <strong>sechstes Leseupdate-Design</strong>.</p>
{dreamy_figure(lang, up)}

    <h3><span class="num">3</span>Deine SuB-Leiche</h3>
    <p>Der Film im Jahresrückblick zeigt jetzt das Buch, das <strong>am längsten ungelesen</strong> bei dir liegt. Im Buchdetail siehst du außerdem, seit wie vielen Tagen ein Buch auf dem SuB liegt. Es zählt der Tag, an dem du es in BookSafe aufgenommen hast.</p>

    <h3><span class="num">4</span>Den Film als Bilder teilen</h3>
    <p>Neben dem Video kannst du deinen Film jetzt auch als <strong>einzelne Bilder</strong> teilen, bis zu zehn Seiten auf einmal.</p>

    <h3><span class="num">5</span>Fünf Challenge-Stempel</h3>
    <p>Neu im Stempelbuch: <strong>Wälzer</strong> für ein Buch mit mindestens 1000 Seiten, <strong>Sprint</strong> für ein Buch in unter drei Stunden, gemessen mit dem Lese-Timer, <strong>SuB-Retter</strong> für ein Buch, das mindestens ein Jahr ungelesen lag, <strong>100 Seiten an einem Tag</strong> und <strong>Lesemonat</strong> für vier beendete Bücher im selben Kalendermonat. Tippe auf einen Stempel, und du siehst, wie du ihn bekommst und wie weit du bist. Das gilt für alle Stempel im Stempelbuch.</p>
{stamp}
  </section>

  <section class="card">
    <h2>Verbessert</h2>
    <ul>
      <li>Deine Bewertungen rücken nach vorn: Die Kacheln zeigen die Sterne unter dem Cover, und der neue Filter findet Bücher ab 4 oder 5 Sternen oder nur die exzellenten</li>
      <li>E-Books: Am Ende einer Lesesitzung trägst du deinen Stand direkt in Prozent ein</li>
      <li>Hörbücher stehen jetzt auf „Am Hören“ statt „Am Lesen“</li>
      <li>Der CSV-Export nimmt jetzt auch Eindruck, eigene Listen, Standort und Leihe mit, und BookSafe erkennt seinen eigenen Export beim Import wieder</li>
    </ul>
    <p class="note">Dazu viele weitere Detailverbesserungen.</p>
  </section>

  <section class="card">
    <h2>Ältere Versionen</h2>
    <p>Was BookSafe seit Version 0.4 dazugelernt hat — vom Ausleih-Tracker über iCloud-Sync und die Apple Watch bis zu den Filmen im Jahresrückblick —, steht gesammelt im Archiv. Zusammen zeigen die Versionen, was die App heute alles kann.</p>
    <a class="archive-link" href="../versionen/">Zum Archiv der älteren Versionen →</a>
  </section>

{good_to_know(lang, 1)}
"""
        return page(lang, path="neu-in-1-11/", depth=1,
                    title="BookSafe — Neu in Version 1.11",
                    description="Was BookSafe 1.11 neu bringt: dein Eindruck mit Stimmungen und Filter, das Design „Verträumt“, die SuB-Leiche im Film und fünf Challenge-Stempel.",
                    og_title="BookSafe — Neu in Version 1.11",
                    og_desc="Halte fest, wie ein Buch wirklich war, teile dein Lesejahr im Design „Verträumt“ und sammle fünf Challenge-Stempel — im Detail.",
                    alternates={"de": "neu-in-1-11/", "en": "en/whats-new-1-11/"},
                    h1="Neu in Version 1.11", sub="Im App Store seit 7. November 2026",
                    header_links='  <a class="home" href="../">← Zur Startseite</a>',
                    body=body, extra_css=CSS_110)
    impression = single_figure(lang, up, "impression", "“My Impression” sheet with stars, moods, whether you’d read it again and scores for characters, plot and writing style", "My Impression")
    stamp = single_figure(lang, up, "stamp-detail", "Sheet for the “Tome” stamp: how to earn it and how far along you are", "Stamp explanation")
    body = f"""
  <section class="card lead">
    <h2>What this update is about</h2>
    <p>BookSafe 1.11 asks how a book really was: capture your impression, find books again by mood and share your reading year in the new “Dreamy” design. On top of that come your oldest unread book in the film and five challenge stamps that explain how to earn them.</p>
    <p>This page describes the changes in more detail than fits into the App Store release notes.</p>
    <p class="updated">Version 1.11 · released 7 November 2026</p>
  </section>

  <section class="card">
    <h2>New</h2>

    <h3><span class="num">1</span>My Impression</h3>
    <p>Stars don’t say everything. When you finish a book, you can now capture how it was: <strong>up to three moods</strong>, from suspenseful and cozy to heartbreaking, <strong>scores for characters, plot and writing style</strong>, whether you’d <strong>read it again</strong>, and a note. Your impression appears in the book details, and the library filters by mood and “Read again”. If you’d rather not see the sheet after finishing a book, you can turn it off in Settings.</p>
{impression}

    <h3><span class="num">2</span>The “Dreamy” design</h3>
    <p>A moonlit night as the <strong>fifth film</strong> in Year in Review: your books rest on clouds, numbers turn into stars, and the crescent grows into a full moon. The same look is also the <strong>sixth reading update design</strong>.</p>
{dreamy_figure(lang, up)}

    <h3><span class="num">3</span>Your oldest unread book</h3>
    <p>The Year in Review film now shows the book that has been <strong>waiting longest</strong>. In the book details you can also see how many days a book has been on your TBR. The day you added it to BookSafe counts.</p>

    <h3><span class="num">4</span>Share the film as images</h3>
    <p>Besides the video, you can now also share your film as <strong>individual images</strong>, up to ten pages at once.</p>

    <h3><span class="num">5</span>Five challenge stamps</h3>
    <p>New in your stamp book: <strong>Tome</strong> for a book with at least 1000 pages, <strong>Sprint</strong> for a book in under three hours, measured with the reading timer, <strong>TBR Rescue</strong> for a book that sat unread for at least a year, <strong>100 Pages in 1 Day</strong> and <strong>Book Month</strong> for four books finished in the same calendar month. Tap a stamp to see how to earn it and how far along you are. That works for every stamp in the book.</p>
{stamp}
  </section>

  <section class="card">
    <h2>Improved</h2>
    <ul>
      <li>Your ratings move to the front: tiles show the stars below the cover, and the new filter finds books with 4 or 5 stars and up, or only the excellent ones</li>
      <li>E-books: at the end of a reading session, enter where you are directly in percent</li>
      <li>Audiobooks now show “Listening” instead of “Reading”</li>
      <li>The CSV export now also includes your impression, custom lists, location and loans, and BookSafe recognises its own export when importing</li>
    </ul>
    <p class="note">Plus many further refinements.</p>
  </section>

  <section class="card">
    <h2>Earlier versions</h2>
    <p>What BookSafe has learned since version 0.4 — from the loan tracker and iCloud sync to the Apple Watch and the Year in Review films — is collected in the archive. Together, the versions show everything the app can do today.</p>
    <a class="archive-link" href="../versions/">To the archive of earlier versions →</a>
  </section>

{good_to_know(lang, 2)}
"""
    return page(lang, path="en/whats-new-1-11/", depth=2,
                title="BookSafe — What’s new in version 1.11",
                description="What BookSafe 1.11 adds: your impression of every book, the “Dreamy” design, your oldest unread book in the film and five challenge stamps.",
                og_title="BookSafe — What’s new in version 1.11",
                og_desc="Capture how a book really was, share your reading year in the “Dreamy” design and collect five challenge stamps — in detail.",
                alternates={"de": "neu-in-1-11/", "en": "en/whats-new-1-11/"},
                h1="What’s new in version 1.11", sub="On the App Store since 7 November 2026",
                header_links='  <a class="home" href="../">← Back to the home page</a>',
                body=body, extra_css=CSS_110)


# ---------------------------------------------------------------- Neu in 1.12
def card_figure(lang, up, items):
    """Teilen-Karten im Story-Format (1080 × 1920, als 540 × 960 abgelegt), zwei nebeneinander."""
    figs = []
    for key, alt, cap in items:
        figs.append(f"""      <figure>
        <picture><source srcset="{up}assets/{lang}-{key}.webp" type="image/webp"><img src="{up}assets/{lang}-{key}.jpg" alt="{html.escape(alt, quote=True)}" loading="lazy" width="540" height="960"></picture>
        <figcaption>{cap}</figcaption>
      </figure>""")
    cls = {1: " one", 2: " two"}.get(len(figs), "")  # drei: Grundraster der Vorlage
    return f'    <div class="film-figure{cls}">\n' + "\n".join(figs) + "\n    </div>"


# 1.12: zwei Story-Karten nebeneinander.
CSS_112 = """
  .film-figure.two { grid-template-columns: repeat(2, minmax(0, 1fr)); max-width: 480px; }
"""

def play_href(bereich):
    return (
        "https://play.google.com/store/apps/details?id=de.sisofa.booksafe"
        "&amp;referrer=utm_source%3D" + bereich
        + "%26utm_medium%3Dweb%26utm_campaign%3Dwebsite"
    )
PLAY_CSS = {"de": "\n  .store img.play-badge { height: 63px; }\n",
            "en": "\n  .store img.play-badge { height: 71px; }\n"}


def with_android(lang, card):
    """Nur die 1.12-Karte „Gut zu wissen“: Android ehrlich dazunehmen, ohne einen Preis zu erfinden."""
    play = play_href("neu" if lang == "de" else "neu-en")
    if lang == "de":
        card = card.replace(
            "iPhone und iPad ab iOS 18, Apple Watch ab watchOS 11",
            "iPhone und iPad ab iOS 18, Apple Watch ab watchOS 11. Android bei Google Play, ohne Widgets und ohne Uhr")
        card = card.replace(
            "Kein Konto, kein Tracking. Deine Bibliothek liegt auf deinem Gerät und gleicht sich über <strong>deine private iCloud</strong> ab.",
            "Auf iPhone und iPad: kein Konto, kein Tracking, Abgleich über <strong>deine private iCloud</strong>. Auf Android liegt die Bibliothek auf dem Gerät. Pro gilt nicht plattformübergreifend.")
        card = card.replace(
            "Kostenlos bis 50 Bücher. BookSafe Pro hebt das Limit dauerhaft auf: einmalig 3,99 €, kein Abo.",
            "Kostenlos bis 50 Bücher. BookSafe Pro: einmalig 3,99 € im App Store bzw. 3,99 € bei Abrechnung über Google Play, kein Abo. Ein Kauf gilt nur für die Plattform, auf der du ihn abgeschlossen hast.")
        card = card.replace(
            "Kommt über den App Store — auf dem iPhone unter „App Store → Profil → Apps aktualisieren“.",
            "Auf dem iPhone über den App Store, auf Android über Google Play.")
        card = card.replace(
            '<img src="../assets/badge-de.svg" alt="Laden im App Store" width="144" height="48"></a>',
            '<img src="../assets/badge-de.svg" alt="Laden im App Store" width="144" height="48"></a>\n'
            f'      <a href="{play}"><img class="play-badge" src="../assets/google-play-badge-de.png" alt="Jetzt bei Google Play" width="646" height="250"></a>')
    else:
        card = card.replace(
            "iPhone and iPad on iOS 18 or later, Apple Watch on watchOS 11 or later",
            "iPhone and iPad on iOS 18 or later, Apple Watch on watchOS 11 or later. Android on Google Play, with no widgets and no watch")
        card = card.replace(
            "No account, no tracking. Your library lives on your device and syncs through <strong>your own private iCloud</strong>.",
            "On iPhone and iPad: no account, no tracking, sync through <strong>your own private iCloud</strong>. On Android the library stays on the device. Pro does not carry across platforms.")
        card = card.replace(
            "Free for up to 50 books. BookSafe Pro lifts the limit for good: €3.99 once, no subscription.",
            "Free for up to 50 books. BookSafe Pro: €3.99 one-time on the App Store or €3.99 billed via Google Play, in Germany; prices vary by country. No subscription. A purchase applies only on the platform where you bought it.")
        card = card.replace(
            "Comes through the App Store — on iPhone under “App Store → profile → update apps”.",
            "On iPhone through the App Store, on Android through Google Play.")
        card = card.replace(
            '<img src="../../assets/badge-en.svg" alt="Download on the App Store" width="144" height="48"></a>',
            '<img src="../../assets/badge-en.svg" alt="Download on the App Store" width="144" height="48"></a>\n'
            f'      <a href="{play}"><img class="play-badge" src="../../assets/google-play-badge-en.png" alt="Get it on Google Play" width="646" height="250"></a>')
    return card


def build_112(lang):
    up = "../" if lang == "de" else "../../"
    if lang == "de":
        quick = card_figure(lang, up, [
            ("kurzbewertung-citylights", "Kurzbewertung im Design Lichterstadt: Buch beendet, Sterne, Nummer im Lesejahr, Gedanken zum Buch, Stimmungen und Punkte", "Lichterstadt"),
            ("kurzbewertung-dreamy", "Kurzbewertung im Design Verträumt: „Zu Ende geträumt“ mit Sternbild, Gedanken auf einer Wolke, Stimmungen und Punkten", "Verträumt")])
        xmas = card_figure(lang, up, [
            ("leseupdate-citylights", "Leseupdate im Design Lichterstadt: Altstadt mit Lichterkugeln, Lebkuchenmann, „3. Advent“, Bücher am Lesen und beendet", "Lichterstadt")])
        body = f"""
  <section class="card lead">
    <h2>Worum es in diesem Update geht</h2>
    <p>BookSafe 1.12 bringt den Winter auf deinen Heute-Screen: Im Dezember fällt Schnee hinter deinen Karten und bleibt liegen, dazu gibt es Weihnachts-Sprüche und festliche Sondertage. Außerdem teilst du ein gelesenes Buch jetzt als Kurzbewertung, und das Leseupdate bekommt zwei Weihnachts-Designs.</p>
    <p>Dieselbe Version 1.12 liegt auch bei Google Play. Dort gibt es Bibliothek, Wunschliste, Lesetimer, Leseupdate und Kurzbewertung, und im Dezember Schnee auf dem Heute-Tab mit festlichen Sondertagen und zwei Weihnachts-Designs zum Teilen. Widgets und die Uhr gibt es auf Android nicht. BookSafe Pro kaufst du dort einmalig bei Google Play; der Kauf gilt nicht auf dem iPhone. Was unten zum iPad steht, gilt nur für iPhone und iPad.</p>
    <p>Diese Seite beschreibt die Änderungen ausführlicher, als es in die Versionshinweise im App Store passt.</p>
    <p class="updated">Version 1.12 · veröffentlicht am 15. November 2026</p>
  </section>

  <section class="card">
    <h2>Neu</h2>
    <p>Schneesturm, Spruchkarten und Sprüche in den Punkten 1 und 2 beschreiben BookSafe im App Store, auf iPhone und iPad.</p>

    <h3><span class="num">1</span>Winterzeit auf Heute</h3>
    <p>Im Dezember fällt <strong>Schnee hinter deinen Karten</strong>, an manchen Tagen dichter, am 14. und 21. Dezember als <strong>Schneesturm</strong>. Die Flocken bleiben auf den Karten liegen, und die <strong>Schneehäubchen wachsen über die Tage</strong>.</p>

    <h3><span class="num">2</span>Weihnachts-Sprüche und festliche Sondertage</h3>
    <p><strong>Acht Weihnachts-Spruchkarten</strong> und <strong>31 Sprüche nur für den Dezember</strong>. An <strong>Nikolaus, Heiligabend und Silvester</strong> wird der ganze Heute-Screen festlich, an Silvester mit deinem Lesejahr und Feuerwerk. Wer es schlicht mag, schaltet „Saisonale Designs“ in den Einstellungen aus.</p>

    <h3><span class="num">3</span>Kurzbewertung teilen</h3>
    <p>Teile ein gelesenes oder gehörtes Buch aus dem Buchdetail <strong>als Story</strong>: mit seiner <strong>Nummer im Lesejahr</strong>, deinen Sternen, deinem Eindruck und auf Wunsch deinen Gedanken zum Buch. Die Kurzbewertung gibt es in <strong>allen acht Designs</strong> des Leseupdates.</p>
{quick}

    <h3><span class="num">4</span>Zwei Weihnachts-Designs für das Leseupdate</h3>
    <p><strong>„Lichterstadt“</strong> zeigt deine Bücher mit Cover vor einer Altstadtgasse mit Lichterkugeln und einem Lebkuchenmann. In <strong>„Lichterkugeln“</strong> wird jedes laufende Buch selbst zur Lichterkugel, die so weit leuchtet, wie du gelesen hast. Im Advent steht der Adventssonntag auf der Karte.</p>
{xmas}
  </section>

  <section class="card">
    <h2>Verbessert</h2>
    <ul>
      <li>Film „Verträumt“: Bis zu 100 Bücher leuchten als eigener Stern im Sternbild, auf dem iPad hochkant bis zu 200, und am iPad nutzt der Film die ganze Breite</li>
      <li>Reihen: Die Kopfzeile trennt deinen Bestand von der Wunschliste, Wunschlisten-Bände tragen das lila „W“</li>
      <li>Pro: Wird ein Kauf nicht sofort freigeschaltet, sagt BookSafe das jetzt klar, und „Käufe wiederherstellen“ behauptet nicht mehr fälschlich, du hättest Pro noch nicht gekauft</li>
    </ul>
    <p class="note">Dazu viele weitere Detailverbesserungen.</p>
  </section>

  <section class="card">
    <h2>Ältere Versionen</h2>
    <p>Was BookSafe seit Version 0.4 dazugelernt hat — vom Ausleih-Tracker über iCloud-Sync und die Apple Watch bis zu den Filmen im Jahresrückblick —, steht gesammelt im Archiv. Zusammen zeigen die Versionen, was die App heute alles kann.</p>
    <a class="archive-link" href="../versionen/">Zum Archiv der älteren Versionen →</a>
  </section>

{with_android(lang, good_to_know(lang, 1))}
"""
        return page(lang, path="neu-in-1-12/", depth=1,
                    title="BookSafe — Neu in Version 1.12",
                    description="Was BookSafe 1.12 neu bringt: Schnee auf dem Heute-Screen, Kurzbewertung und Weihnachts-Designs. Auf Android ohne Widgets und ohne Uhr.",
                    og_title="BookSafe — Neu in Version 1.12",
                    og_desc="Winter auf dem Heute-Screen und Kurzbewertung als Story — im App Store und bei Google Play. Auf Android ohne Widgets und ohne Uhr.",
                    alternates={"de": "neu-in-1-12/", "en": "en/whats-new-1-12/"},
                    h1="Neu in Version 1.12", sub="Im App Store und bei Google Play seit 15. November 2026",
                    header_links='  <a class="home" href="../">← Zur Startseite</a>',
                    body=body, extra_css=CSS_110 + CSS_112 + PLAY_CSS["de"],
                    copyright=COPY_PLAY["de"])
    quick = card_figure(lang, up, [
        ("kurzbewertung-citylights", "Quick review in the City Lights design: book finished, stars, number in your reading year, thoughts on the book, moods and scores", "City Lights"),
        ("kurzbewertung-dreamy", "Quick review in the Dreamy design: “Dreamt to the end” with a constellation, thoughts on a cloud, moods and scores", "Dreamy")])
    xmas = card_figure(lang, up, [
        ("leseupdate-citylights", "Reading update in the City Lights design: old town with glowing spheres, a gingerbread man, Advent week 3, books in progress and finished", "City Lights")])
    body = f"""
  <section class="card lead">
    <h2>What this update is about</h2>
    <p>BookSafe 1.12 brings winter to your Today screen: in December, snow falls behind your cards and settles, plus Christmas quotes and festive special days. You can also share a finished book as a quick review, and the reading update gains two Christmas designs.</p>
    <p>The same version 1.12 is on Google Play. There you get the library, wishlist, reading timer, reading update and quick review, and in December snow on the Today tab with festive special days and two Christmas designs to share. Android has no widgets and no watch. You buy BookSafe Pro there once on Google Play; the purchase does not unlock the iPhone app. What this page says about iPad applies only to iPhone and iPad.</p>
    <p>This page describes the changes in more detail than fits into the App Store release notes.</p>
    <p class="updated">Version 1.12 · released 15 November 2026</p>
  </section>

  <section class="card">
    <h2>New</h2>
    <p>The snowstorm, quote cards and quotes in points 1 and 2 describe BookSafe on the App Store, for iPhone and iPad.</p>

    <h3><span class="num">1</span>Winter on Today</h3>
    <p>In December, <strong>snow falls behind your cards</strong> — heavier on some days, and as a <strong>snowstorm</strong> on 14 and 21 December. Flakes settle on the cards, and the <strong>snow caps grow over the days</strong>.</p>

    <h3><span class="num">2</span>Christmas quotes and festive special days</h3>
    <p><strong>Eight Christmas quote cards</strong> and <strong>31 quotes just for December</strong>. On <strong>St Nicholas’ Day, Christmas Eve and New Year’s Eve</strong> the whole Today screen turns festive — on New Year’s Eve with your reading year and fireworks. Prefer it plain? Turn off “Seasonal designs” in Settings.</p>

    <h3><span class="num">3</span>Share a quick review</h3>
    <p>Share a book you’ve read or listened to from its details <strong>as a story</strong>: with its <strong>number in your reading year</strong>, your stars, your impression and, if you like, your thoughts on the book. The quick review comes in <strong>all eight designs</strong> of the reading update.</p>
{quick}

    <h3><span class="num">4</span>Two Christmas designs for your reading update</h3>
    <p><strong>“City Lights”</strong> shows your books with their covers in front of an old-town lane with glowing spheres and a gingerbread man. In <strong>“Glow Spheres”</strong>, each book you’re reading becomes a glowing sphere that lights up as far as you’ve read. During Advent, the Advent week appears on the card.</p>
{xmas}
  </section>

  <section class="card">
    <h2>Improved</h2>
    <ul>
      <li>“Dreamy” film: up to 100 books each shine as their own star in the constellation, up to 200 on iPad in portrait, and on iPad the film uses the full width</li>
      <li>Series: the header separates the books you own from your wishlist, and wishlist volumes carry the purple “W”</li>
      <li>Pro: if a purchase isn’t unlocked right away, BookSafe now says so clearly, and “Restore purchases” no longer wrongly claims you haven’t bought Pro</li>
    </ul>
    <p class="note">Plus many further refinements.</p>
  </section>

  <section class="card">
    <h2>Earlier versions</h2>
    <p>What BookSafe has learned since version 0.4 — from the loan tracker and iCloud sync to the Apple Watch and the Year in Review films — is collected in the archive. Together, the versions show everything the app can do today.</p>
    <a class="archive-link" href="../versions/">To the archive of earlier versions →</a>
  </section>

{with_android(lang, good_to_know(lang, 2))}
"""
    return page(lang, path="en/whats-new-1-12/", depth=2,
                title="BookSafe — What’s new in version 1.12",
                description="What BookSafe 1.12 adds: snow on the Today screen, quick reviews and Christmas designs. On Android, no widgets and no watch.",
                og_title="BookSafe — What’s new in version 1.12",
                og_desc="Winter on the Today screen and quick reviews as a story — on the App Store and Google Play. On Android, no widgets and no watch.",
                alternates={"de": "neu-in-1-12/", "en": "en/whats-new-1-12/"},
                h1="What’s new in version 1.12", sub="On the App Store and Google Play since 15 November 2026",
                header_links='  <a class="home" href="../">← Back to the home page</a>',
                body=body, extra_css=CSS_110 + CSS_112 + PLAY_CSS["en"],
                copyright=COPY_PLAY["en"])


# ---------------------------------------------------------------- Neu in 1.13
def build_113(lang):
    """Texte aus AppStoreConnect.md §2/§3 (Versionshinweise 1.13) und Produktstatus.md §3.
    Kein Bild: für „Kerzenschein“ liegt keins in assets/."""
    if lang == "de":
        body = f"""
  <section class="card lead">
    <h2>Worum es in diesem Update geht</h2>
    <p>BookSafe 1.13 lässt dich ein gelesenes Buch noch einmal starten, und jeder Durchgang zählt. Dazu kommen eine Altersempfehlung, die Sortierung nach Lesedatum, das Teilen-Design „Kerzenschein“ und die Stimmung „Dark“.</p>
    <p>Dieselbe Version 1.13 liegt auch bei Google Play, seit dem 21. November 2026. Widgets und die Uhr gibt es auf Android nicht. BookSafe Pro kaufst du dort einmalig bei Google Play; der Kauf gilt nicht auf dem iPhone.</p>
    <p>Diese Seite beschreibt die Änderungen ausführlicher, als es in die Versionshinweise im App Store passt.</p>
    <p class="updated">Version 1.13 · im App Store seit 22. November 2026, bei Google Play seit 21. November 2026</p>
  </section>

  <section class="card">
    <h2>Neu</h2>

    <h3><span class="num">1</span>Wiederlesen</h3>
    <p>Starte ein gelesenes Buch über <strong>„Weitere Aktionen“</strong> noch einmal. Es steht dann auf <strong>„Am Wiederlesen“</strong>, bei Hörbüchern auf <strong>„Am Wiederhören“</strong>. Jeder Durchgang zählt für Jahresziel, Jahresrückblick und Stempel. Im Buchdetail siehst du alle Lesedurchgänge mit Datum und deinem Eindruck.</p>

    <h3><span class="num">2</span>Altersempfehlung</h3>
    <p>Wo der Verlag eine angibt, zeigt das Buchdetail sie an, etwa <strong>„ab 12 Jahren“</strong> — auch bei Büchern auf der Wunschliste. In Bibliothek und Wunschliste steht sie kurz („ab 12“), beim Teilen der Kurzbewertung ausführlich. Du kannst sie jederzeit ändern oder selbst eintragen. In Listen und beim Teilen lässt sie sich unter <strong>Einstellungen › Darstellung</strong> ausblenden.</p>

    <h3><span class="num">3</span>Sortieren nach Lesedatum</h3>
    <p>In der Bibliothek sortierst du jetzt nach dem <strong>Lesedatum</strong>.</p>

    <h3><span class="num">4</span>Teilen-Design „Kerzenschein“</h3>
    <p>Zum Advent gibt es das Teilen-Design <strong>„Kerzenschein“</strong> für Leseupdate und Kurzbewertung. Jede Kerze brennt so weit herunter, wie du gelesen hast.</p>

    <h3><span class="num">5</span>Stimmung „Dark“</h3>
    <p>Für deinen Eindruck gibt es die Stimmung <strong>„Dark“</strong>.</p>
  </section>

  <section class="card">
    <h2>Verbessert</h2>
    <ul>
      <li>Lesesitzungen zeigen jetzt auch, bis zu welcher Seite du gelesen hast</li>
      <li>Das Lesedatum lässt sich leer lassen, wenn du nicht mehr weißt, wann du ein Buch beendet hast</li>
      <li>Die Suche sagt jetzt, wenn keine Verbindung besteht, statt „Keine Treffer“ zu melden</li>
      <li>Antwortet die Deutsche Nationalbibliothek gerade nicht, sagt BookSafe das jetzt auch beim Hinzufügen per ISBN und bei „Buchdaten erneut suchen“</li>
    </ul>
    <p class="note">Dazu viele weitere Detailverbesserungen.</p>
  </section>

  <section class="card">
    <h2>Ältere Versionen</h2>
    <p>Was BookSafe seit Version 0.4 dazugelernt hat — vom Ausleih-Tracker über iCloud-Sync und die Apple Watch bis zu den Filmen im Jahresrückblick —, steht gesammelt im Archiv. Die vorige Version, 1.12, steht dort ebenfalls. Zusammen zeigen die Versionen, was die App heute alles kann.</p>
    <a class="archive-link" href="../versionen/">Zum Archiv der älteren Versionen →</a>
  </section>

{with_android(lang, good_to_know(lang, 1))}
"""
        return page(lang, path="neu-in-1-13/", depth=1,
                    title="BookSafe — Neu in Version 1.13",
                    description="Was BookSafe 1.13 neu bringt: Wiederlesen, Altersempfehlung, Sortierung nach Lesedatum, das Design „Kerzenschein“ und die Stimmung „Dark“.",
                    og_title="BookSafe — Neu in Version 1.13",
                    og_desc="Ein gelesenes Buch noch einmal starten, Altersempfehlung und das Teilen-Design „Kerzenschein“ — im App Store und bei Google Play.",
                    alternates={"de": "neu-in-1-13/", "en": "en/whats-new-1-13/"},
                    h1="Neu in Version 1.13",
                    sub="Im App Store seit 22. November 2026, bei Google Play seit 21. November 2026",
                    header_links='  <a class="home" href="../">← Zur Startseite</a>',
                    body=body, extra_css=PLAY_CSS["de"],
                    copyright=COPY_PLAY["de"])
    body = f"""
  <section class="card lead">
    <h2>What this update is about</h2>
    <p>BookSafe 1.13 lets you start a book you’ve already read once more, and every read counts. It also adds a recommended age, sorting by date read, the “Candlelight” share design and the “Dark” mood.</p>
    <p>The same version 1.13 has been on Google Play since 21 November 2026. Android has no widgets and no watch. You buy BookSafe Pro there once on Google Play; the purchase does not unlock the iPhone app.</p>
    <p>This page describes the changes in more detail than fits into the App Store release notes.</p>
    <p class="updated">Version 1.13 · on the App Store since 22 November 2026, on Google Play since 21 November 2026</p>
  </section>

  <section class="card">
    <h2>New</h2>

    <h3><span class="num">1</span>Rereading</h3>
    <p>Start a book you’ve read once more from <strong>“More actions”</strong>. It then shows as <strong>“Rereading”</strong>, and for audiobooks as <strong>“Relistening”</strong>. Every read counts towards your annual goal, Year in Review and stamps. The book’s details list every read with its date and your impression.</p>

    <h3><span class="num">2</span>Recommended age</h3>
    <p>Where the publisher provides one, the book’s details show it, for example <strong>“12+ years”</strong> — for books on your wishlist too. Library and wishlist show it in short form (“12+”), and a shared quick review shows it in full. You can change it or add your own at any time. To hide it in lists and when sharing, go to <strong>Settings › Appearance</strong>.</p>

    <h3><span class="num">3</span>Sort by date read</h3>
    <p>You can now sort your library by <strong>date read</strong>.</p>

    <h3><span class="num">4</span>“Candlelight” share design</h3>
    <p>For Advent there is the <strong>“Candlelight”</strong> share design for reading updates and quick reviews. Each candle burns down as far as you’ve read.</p>

    <h3><span class="num">5</span>“Dark” mood</h3>
    <p>Your impression gains the <strong>“Dark”</strong> mood.</p>
  </section>

  <section class="card">
    <h2>Improved</h2>
    <ul>
      <li>Reading sessions now also show the page you read up to</li>
      <li>You can leave the date read empty if you no longer remember when you finished a book</li>
      <li>Search now tells you when there’s no connection, instead of reporting “No matches found”</li>
      <li>If the German National Library isn’t responding, BookSafe now says so when you add a book by ISBN and in “Search book data again” too</li>
    </ul>
    <p class="note">Plus many further refinements.</p>
  </section>

  <section class="card">
    <h2>Earlier versions</h2>
    <p>What BookSafe has learned since version 0.4 — from the loan tracker and iCloud sync to the Apple Watch and the Year in Review films — is collected in the archive. The previous version, 1.12, is there too. Together, the versions show everything the app can do today.</p>
    <a class="archive-link" href="../versions/">To the archive of earlier versions →</a>
  </section>

{with_android(lang, good_to_know(lang, 2))}
"""
    return page(lang, path="en/whats-new-1-13/", depth=2,
                title="BookSafe — What’s new in version 1.13",
                description="What BookSafe 1.13 adds: rereading, recommended ages, sorting by date read, the “Candlelight” design and the “Dark” mood.",
                og_title="BookSafe — What’s new in version 1.13",
                og_desc="Start a finished book once more, recommended ages and the “Candlelight” share design — on the App Store and Google Play.",
                alternates={"de": "neu-in-1-13/", "en": "en/whats-new-1-13/"},
                h1="What’s new in version 1.13",
                sub="On the App Store since 22 November 2026, on Google Play since 21 November 2026",
                header_links='  <a class="home" href="../">← Back to the home page</a>',
                body=body, extra_css=PLAY_CSS["en"],
                copyright=COPY_PLAY["en"])


# ---------------------------------------------------------------- Neu in 1.14
def scheme_figure(lang, up):
    """Derselbe Heute-Bildschirm je Farbschema: oben dunkel, unten hell (Grundraster, 3 Spalten)."""
    names = [("booky", "Booky"), ("nordic", "Nordic"), ("kintsugi", "Kintsugi")]
    figs = []
    for mode in ("dark", "light"):
        for key, name in names:
            if lang == "de":
                m = "dunkel" if mode == "dark" else "hell"
                alt = f"Heute-Bildschirm im Farbschema {name}, {m}"
            else:
                m = "dark" if mode == "dark" else "light"
                alt = f"Today screen in the {name} color scheme, {m}"
            figs.append(f"""      <figure>
        <picture><source srcset="{up}assets/{lang}-today-{key}-{mode}.webp" type="image/webp"><img src="{up}assets/{lang}-today-{key}-{mode}.jpg" alt="{html.escape(alt, quote=True)}" loading="lazy" width="720" height="1564"></picture>
        <figcaption>{name} · {m}</figcaption>
      </figure>""")
    return '    <div class="film-figure">\n' + "\n".join(figs) + "\n    </div>"


def build_114(lang):
    """Texte aus AppStoreConnect.md §2/§3 (Versionshinweise 1.14, freigegeben 27.11.2026) und Produktstatus.md §3.
    Android 1.14 seit 27.11.2026 bei Google Play: dort nur Booky, keine Auswahl."""
    up = "../" if lang == "de" else "../../"
    schemes = scheme_figure(lang, up)
    if lang == "de":
        body = f"""
  <section class="card lead">
    <h2>Worum es in diesem Update geht</h2>
    <p>BookSafe 1.14 bringt drei Farbschemen zur Wahl, jedes hell und dunkel, und macht das Wiederlesen vollständig: BookSafe fragt nach, bevor ein gelesenes Buch zurückgesetzt wird, und zeigt, wie oft du es gelesen hast.</p>
    <p>Dieselbe Version 1.14 liegt auch bei Google Play, seit dem 27. November 2026. Auf Android gibt es Booky als einziges Farbschema; die Auswahl zwischen Booky, Nordic und Kintsugi gibt es nur auf iPhone und iPad. Widgets und die Uhr gibt es auf Android nicht.</p>
    <p>Diese Seite beschreibt die Änderungen ausführlicher, als es in die Versionshinweise im App Store passt.</p>
    <p class="updated">Version 1.14 · im App Store und bei Google Play seit 27. November 2026</p>
  </section>

  <section class="card">
    <h2>Neu</h2>

    <h3><span class="num">1</span>Farbschemen</h3>
    <p>Wähle in den Einstellungen unter <strong>„Farbschema“</strong> zwischen <strong>Booky</strong>, <strong>Nordic</strong> und <strong>Kintsugi</strong> — jedes mit eigenem hellen und dunklen Design. Booky ist der neue Standard, mit besser lesbaren Farben bei Tag und bei Nacht. Die Farbschemen sind kostenlos.</p>
{schemes}

    <h3><span class="num">2</span>„Buch erneut lesen?“</h3>
    <p>Setzt du ein gelesenes oder gehörtes Buch wieder auf <strong>„Am Lesen“</strong> oder <strong>„Ungelesen“</strong>, fragt BookSafe jetzt, ob du es erneut liest oder hörst. Deine erste Lesung bleibt erhalten und zählt weiter. War es nur ein Versehen, bleibt alles, wie es war.</p>

    <h3><span class="num">3</span>Wie oft gelesen</h3>
    <p>Wie oft du ein Buch gelesen hast, steht jetzt in der Bibliothek und im Buchdetail (<strong>„Gelesen · 2×“</strong>). Im Buch siehst du die Sitzungen je Lesedurchgang, auf Heute steht beim laufenden Buch der Durchgang, und unter <strong>Statistiken</strong> werden deine wiedergelesenen Bücher gezählt.</p>
  </section>

  <section class="card">
    <h2>Verbessert</h2>
    <ul>
      <li>Das helle Design ist durchgehend überarbeitet, mit mehr Kontrast</li>
      <li>Im Buchdetail passt sich die Abdunklung über dem Cover dem jeweiligen Bild an, damit Text darauf lesbar bleibt</li>
    </ul>
    <p class="note">Dazu viele weitere Detailverbesserungen.</p>
  </section>

  <section class="card">
    <h2>Ältere Versionen</h2>
    <p>Was BookSafe seit Version 0.4 dazugelernt hat — vom Ausleih-Tracker über iCloud-Sync und die Apple Watch bis zu den Filmen im Jahresrückblick —, steht gesammelt im Archiv. Die vorige Version, 1.13, steht dort ebenfalls. Zusammen zeigen die Versionen, was die App heute alles kann.</p>
    <a class="archive-link" href="../versionen/">Zum Archiv der älteren Versionen →</a>
  </section>

{with_android(lang, good_to_know(lang, 1))}
"""
        return page(lang, path="neu-in-1-14/", depth=1,
                    title="BookSafe — Neu in Version 1.14",
                    description="Was BookSafe 1.14 neu bringt: drei Farbschemen (Booky, Nordic, Kintsugi) hell und dunkel, die Frage „Buch erneut lesen?“ und „Gelesen · 2×“.",
                    og_title="BookSafe — Neu in Version 1.14",
                    og_desc="Drei Farbschemen zur Wahl, jedes hell und dunkel, und Wiederlesen mit allen Durchgängen und ihren Sitzungen.",
                    alternates={"de": "neu-in-1-14/", "en": "en/whats-new-1-14/"},
                    h1="Neu in Version 1.14",
                    sub="Im App Store und bei Google Play seit 27. November 2026",
                    header_links='  <a class="home" href="../">← Zur Startseite</a>',
                    body=body, extra_css=PLAY_CSS["de"],
                    copyright=COPY_PLAY["de"])
    body = f"""
  <section class="card lead">
    <h2>What this update is about</h2>
    <p>BookSafe 1.14 lets you choose between three color schemes, each in light and dark, and completes rereading: BookSafe asks before a finished book is reset, and shows how many times you’ve read it.</p>
    <p>The same version 1.14 has been on Google Play since 27 November 2026. On Android, Booky is the only color scheme; choosing between Booky, Nordic and Kintsugi is available on iPhone and iPad only. Android has no widgets and no watch.</p>
    <p>This page describes the changes in more detail than fits into the App Store release notes.</p>
    <p class="updated">Version 1.14 · on the App Store and Google Play since 27 November 2026</p>
  </section>

  <section class="card">
    <h2>New</h2>

    <h3><span class="num">1</span>Color schemes</h3>
    <p>Choose between <strong>Booky</strong>, <strong>Nordic</strong> and <strong>Kintsugi</strong> under <strong>“Color Scheme”</strong> in Settings — each with its own light and dark design. Booky is the new default, with colors that are easier to read by day and by night. The color schemes are free.</p>
{schemes}

    <h3><span class="num">2</span>“Read this book again?”</h3>
    <p>When you move a finished or listened book back to <strong>“Reading”</strong> or <strong>“Unread”</strong>, BookSafe now asks whether you’re reading or listening to it again. Your first time is kept and still counts. If it was a slip, everything stays as it was.</p>

    <h3><span class="num">3</span>How many times read</h3>
    <p>Your library and the book’s details now show how many times you’ve read a book (<strong>“Read · 2×”</strong>). Each book lists its sessions per read, Today shows which read you’re on, and <strong>Statistics</strong> counts your reread books.</p>
  </section>

  <section class="card">
    <h2>Improved</h2>
    <ul>
      <li>The light design has been reworked throughout, with more contrast</li>
      <li>In the book’s details, the shading over the cover adapts to each image so text on it stays readable</li>
    </ul>
    <p class="note">Plus many further refinements.</p>
  </section>

  <section class="card">
    <h2>Earlier versions</h2>
    <p>What BookSafe has learned since version 0.4 — from the loan tracker and iCloud sync to the Apple Watch and the Year in Review films — is collected in the archive. The previous version, 1.13, is there too. Together, the versions show everything the app can do today.</p>
    <a class="archive-link" href="../versions/">To the archive of earlier versions →</a>
  </section>

{with_android(lang, good_to_know(lang, 2))}
"""
    return page(lang, path="en/whats-new-1-14/", depth=2,
                title="BookSafe — What’s new in version 1.14",
                description="What BookSafe 1.14 adds: three color schemes (Booky, Nordic, Kintsugi) in light and dark, the “Read this book again?” prompt and “Read · 2×”.",
                og_title="BookSafe — What’s new in version 1.14",
                og_desc="Three color schemes to choose from, each in light and dark, and rereading that keeps every pass and its sessions.",
                alternates={"de": "neu-in-1-14/", "en": "en/whats-new-1-14/"},
                h1="What’s new in version 1.14",
                sub="On the App Store and Google Play since 27 November 2026",
                header_links='  <a class="home" href="../">← Back to the home page</a>',
                body=body, extra_css=PLAY_CSS["en"],
                copyright=COPY_PLAY["en"])


# ---------------------------------------------------------------- Neu in 1.15
def build_115(lang):
    """Texte aus AppStoreConnect.md §2/§3 (Versionshinweise 1.15, freigegeben 30.11.2026) und PlayStore.md
    `changelog 25` (Android 1.15, freigegeben 30.11.2026). Android 1.15 seit 01.12.2026 bei Google Play,
    dort neu auch die Auswahl der Farbschemen."""
    if lang == "de":
        body = f"""
  <section class="card lead">
    <h2>Worum es in diesem Update geht</h2>
    <p>BookSafe 1.15 bringt den Status „Bestellt“ mit Liefertermin und macht deine Lesedurchgänge bearbeitbar. Beim Teilen zeigen exzellent bewertete Bücher jetzt fünf Sterne und das Exzellent-Siegel.</p>
    <p>Dieselbe Version 1.15 liegt auch bei Google Play, seit dem 1. Dezember 2026. Auf Android kannst du damit jetzt ebenfalls zwischen den Farbschemen Booky, Nordic und Kintsugi wählen, jeweils hell und dunkel. Widgets und die Uhr gibt es auf Android nicht.</p>
    <p>Diese Seite beschreibt die Änderungen ausführlicher, als es in die Versionshinweise im App Store passt.</p>
    <p class="updated">Version 1.15 · im App Store und bei Google Play seit 1. Dezember 2026</p>
  </section>

  <section class="card">
    <h2>Neu</h2>

    <h3><span class="num">1</span>„Bestellt“ mit Liefertermin</h3>
    <p>Hast du ein Buch von deiner Wunschliste bestellt, trägst du im Buch den Liefertermin ein. Die Wunschliste zählt bis zur Lieferung herunter, <strong>Heute</strong> und der Kalender zeigen den Termin, und am Liefertag fragt BookSafe, ob das Buch angekommen ist — mit <strong>„Ja, angekommen“</strong> wandert es in deine Bibliothek.</p>

    <h3><span class="num">2</span>Lesedurchgänge bearbeiten</h3>
    <p>Unter <strong>„Lesedurchgänge“</strong> im Buch öffnest du jeden Durchgang, änderst das Startdatum, bearbeitest seine Sitzungen oder löschst ihn — auf Wunsch mitsamt seinen Sitzungen.</p>
  </section>

  <section class="card">
    <h2>Verbessert</h2>
    <ul>
      <li>Teilen: Exzellent bewertete Bücher zeigen jetzt in allen Designs fünf Sterne und das Exzellent-Siegel. Im Leseupdate stehen immer die Sterne vor der Bewertung, auch halbe.</li>
      <li>Android: Farbschemen wählbar — Booky, Nordic und Kintsugi, jeweils hell und dunkel, in den Einstellungen</li>
    </ul>
    <p class="note">Dazu viele weitere Detailverbesserungen.</p>
  </section>

  <section class="card">
    <h2>Ältere Versionen</h2>
    <p>Was BookSafe seit Version 0.4 dazugelernt hat — vom Ausleih-Tracker über iCloud-Sync und die Apple Watch bis zu den Farbschemen —, steht gesammelt im Archiv. Die vorige Version, 1.14, steht dort ebenfalls. Zusammen zeigen die Versionen, was die App heute alles kann.</p>
    <a class="archive-link" href="../versionen/">Zum Archiv der älteren Versionen →</a>
  </section>

{with_android(lang, good_to_know(lang, 1))}
"""
        return page(lang, path="neu-in-1-15/", depth=1,
                    title="BookSafe — Neu in Version 1.15",
                    description="Was BookSafe 1.15 neu bringt: „Bestellt“ mit Liefertermin und Erinnerung am Liefertag, Lesedurchgänge bearbeiten und löschen, fünf Sterne und Siegel beim Teilen.",
                    og_title="BookSafe — Neu in Version 1.15",
                    og_desc="„Bestellt“ mit Liefertermin, Lesedurchgänge, die du nachträglich bearbeiten kannst, und fünf Sterne beim Teilen.",
                    alternates={"de": "neu-in-1-15/", "en": "en/whats-new-1-15/"},
                    h1="Neu in Version 1.15",
                    sub="Im App Store und bei Google Play seit 1. Dezember 2026",
                    header_links='  <a class="home" href="../">← Zur Startseite</a>',
                    body=body, extra_css=PLAY_CSS["de"],
                    copyright=COPY_PLAY["de"])
    body = f"""
  <section class="card lead">
    <h2>What this update is about</h2>
    <p>BookSafe 1.15 adds the “Ordered” status with a delivery date and lets you edit your reads. When you share, books rated excellent now show five stars and the Excellent seal.</p>
    <p>The same version 1.15 has been on Google Play since 1 December 2026. On Android you can now choose between the Booky, Nordic and Kintsugi color schemes too, each in light and dark. Android has no widgets and no watch.</p>
    <p>This page describes the changes in more detail than fits into the App Store release notes.</p>
    <p class="updated">Version 1.15 · on the App Store and Google Play since 1 December 2026</p>
  </section>

  <section class="card">
    <h2>New</h2>

    <h3><span class="num">1</span>“Ordered” with a delivery date</h3>
    <p>Ordered a book from your wishlist? Add the delivery date in the book. Your wishlist counts down to the delivery, <strong>Today</strong> and the calendar show the date, and on delivery day BookSafe asks whether the book has arrived — tap <strong>“Yes, it’s here”</strong> and it moves into your library.</p>

    <h3><span class="num">2</span>Edit your reads</h3>
    <p>Under <strong>“Reads &amp; listens”</strong> in a book, open any read to change its start date, edit its sessions or delete it — together with its sessions if you like.</p>
  </section>

  <section class="card">
    <h2>Improved</h2>
    <ul>
      <li>Sharing: books rated excellent now show five stars and the Excellent seal in every design. Your reading update always shows the stars before your rating, including half stars.</li>
      <li>Android: choose your color scheme — Booky, Nordic and Kintsugi, each in light and dark, in Settings</li>
    </ul>
    <p class="note">Plus many further refinements.</p>
  </section>

  <section class="card">
    <h2>Earlier versions</h2>
    <p>What BookSafe has learned since version 0.4 — from the loan tracker and iCloud sync to the Apple Watch and the color schemes — is collected in the archive. The previous version, 1.14, is there too. Together, the versions show everything the app can do today.</p>
    <a class="archive-link" href="../versions/">To the archive of earlier versions →</a>
  </section>

{with_android(lang, good_to_know(lang, 2))}
"""
    return page(lang, path="en/whats-new-1-15/", depth=2,
                title="BookSafe — What’s new in version 1.15",
                description="What BookSafe 1.15 adds: “Ordered” with a delivery date and a reminder on delivery day, editing and deleting your reads, five stars and the seal when sharing.",
                og_title="BookSafe — What’s new in version 1.15",
                og_desc="“Ordered” with a delivery date, reads you can edit afterwards, and five stars when you share.",
                alternates={"de": "neu-in-1-15/", "en": "en/whats-new-1-15/"},
                h1="What’s new in version 1.15",
                sub="On the App Store and Google Play since 1 December 2026",
                header_links='  <a class="home" href="../">← Back to the home page</a>',
                body=body, extra_css=PLAY_CSS["en"],
                copyright=COPY_PLAY["en"])


# ---------------------------------------------------------------- Neu in 1.16
def build_116(lang):
    """Texte aus AppStoreConnect.md §2/§3 (Versionshinweise 1.16, freigegeben 03.12.2026) und PlayStore.md
    `changelog 26` (Android 1.16, freigegeben 03.12.2026). iOS und Android 1.16 seit 03.12.2026 live;
    Android zusätzlich: Teilen-Ansicht des Leseupdates schneller (AND-OPT-043), kein Widget."""
    if lang == "de":
        body = f"""
  <section class="card lead">
    <h2>Worum es in diesem Update geht</h2>
    <p>BookSafe 1.16 bringt pünktlich zum Nikolaustag ein neues Teilen-Design: Bischof Nikolaus im Glitzerschnee. Vorbestellungen kennen jetzt den Erscheinungsmonat, und im hellen Design sind die Statusfarben kräftiger.</p>
    <p>Dieselbe Version 1.16 liegt auch bei Google Play, seit dem 3. Dezember 2026. Auf Android erscheint dazu die Teilen-Ansicht des Leseupdates deutlich schneller. Widgets und die Uhr gibt es auf Android nicht.</p>
    <p>Diese Seite beschreibt die Änderungen ausführlicher, als es in die Versionshinweise im App Store passt.</p>
    <p class="updated">Version 1.16 · im App Store und bei Google Play seit 3. Dezember 2026</p>
  </section>

  <section class="card">
    <h2>Neu</h2>

    <h3><span class="num">1</span>Teilen-Design „Nikolaus“</h3>
    <p>Dein Leseupdate und deine Kurzbewertung gibt es jetzt auch mit Bischof Nikolaus im Glitzerschnee. Du findest das Design beim Teilen unter den übrigen Designs: auf <strong>Heute</strong> über <strong>„Leseupdate teilen“</strong>, bei einem beendeten Buch über die Kurzbewertung. Am 6. Dezember steht <strong>„Nikolaustag“</strong> obendrauf.</p>

    <h3><span class="num">2</span>Vorbestellungen mit Erscheinungsmonat</h3>
    <p>Kennt die Deutsche Nationalbibliothek von einem kommenden Buch nur den Erscheinungsmonat, übernimmt BookSafe jetzt den Monat statt nur des Jahres — dein Buch zeigt also „Januar 2027“ statt „2027“. Countdown, Feuerwerk am Erscheinungstag und das Countdown-Widget erscheinen erst, wenn der genaue Tag bekannt ist. Im Buch tippst du dafür auf <strong>„Tag eintragen, dann erinnern wir dich“</strong>.</p>
  </section>

  <section class="card">
    <h2>Verbessert</h2>
    <ul>
      <li>Helles Design: Status- und Besitzfarben wie „Gelesen“ oder „Eigentum“ und die Farben für bald erscheinende Bücher sind in Booky und Nordic kräftiger und dadurch besser zu erkennen.</li>
      <li>Android: Die Teilen-Ansicht des Leseupdates erscheint schneller — das gewählte Design zuerst, die übrigen folgen.</li>
    </ul>
    <p class="note">Dazu viele weitere Detailverbesserungen.</p>
  </section>

  <section class="card">
    <h2>Ältere Versionen</h2>
    <p>Was BookSafe seit Version 0.4 dazugelernt hat — vom Ausleih-Tracker über iCloud-Sync und die Apple Watch bis zu den Farbschemen —, steht gesammelt im Archiv. Die vorige Version, 1.15, steht dort ebenfalls. Zusammen zeigen die Versionen, was die App heute alles kann.</p>
    <a class="archive-link" href="../versionen/">Zum Archiv der älteren Versionen →</a>
  </section>

{with_android(lang, good_to_know(lang, 1))}
"""
        return page(lang, path="neu-in-1-16/", depth=1,
                    title="BookSafe — Neu in Version 1.16",
                    description="Was BookSafe 1.16 neu bringt: das Teilen-Design „Nikolaus“, Erscheinungsmonate für Vorbestellungen und kräftigere Statusfarben im hellen Design.",
                    og_title="BookSafe — Neu in Version 1.16",
                    og_desc="Nikolaus im Glitzerschnee für dein Leseupdate, Vorbestellungen mit Erscheinungsmonat und kräftigere Farben im hellen Design.",
                    alternates={"de": "neu-in-1-16/", "en": "en/whats-new-1-16/"},
                    h1="Neu in Version 1.16",
                    sub="Im App Store und bei Google Play seit 3. Dezember 2026",
                    header_links='  <a class="home" href="../">← Zur Startseite</a>',
                    body=body, extra_css=PLAY_CSS["de"],
                    copyright=COPY_PLAY["de"])
    body = f"""
  <section class="card lead">
    <h2>What this update is about</h2>
    <p>Just in time for St. Nicholas Day, BookSafe 1.16 brings a new sharing design: Saint Nicholas in glittering snow. Pre-orders now know their release month, and status colors are stronger in light mode.</p>
    <p>The same version 1.16 has been on Google Play since 3 December 2026. On Android, the reading update’s share screen also appears much faster. Android has no widgets and no watch.</p>
    <p>This page describes the changes in more detail than fits into the App Store release notes.</p>
    <p class="updated">Version 1.16 · on the App Store and Google Play since 3 December 2026</p>
  </section>

  <section class="card">
    <h2>New</h2>

    <h3><span class="num">1</span>“St. Nicholas” sharing design</h3>
    <p>Share your reading update and your quick review with Saint Nicholas in glittering snow. You’ll find the design among the others when you share: on <strong>Today</strong> via <strong>“Share reading update”</strong>, and on a finished book via <strong>“Share a quick review”</strong>. On December 6 the card carries <strong>“St. Nicholas Day”</strong> on top.</p>

    <h3><span class="num">2</span>Pre-orders with a release month</h3>
    <p>When the German National Library only knows the release month of an upcoming book, BookSafe now takes the month instead of just the year — your book shows “January 2027” rather than “2027”. Countdown, release-day fireworks and the countdown widget appear once the exact day is known. To add it, tap <strong>“Add the day and we’ll remind you”</strong> in the book.</p>
  </section>

  <section class="card">
    <h2>Improved</h2>
    <ul>
      <li>Light mode: status and ownership colors such as “Read” or “Owned” and the colors for upcoming releases are deeper in Booky and Nordic, so they’re easier to see.</li>
      <li>Android: the reading update’s share screen appears faster — your chosen design first, the others follow.</li>
    </ul>
    <p class="note">Plus many further refinements.</p>
  </section>

  <section class="card">
    <h2>Earlier versions</h2>
    <p>What BookSafe has learned since version 0.4 — from the loan tracker and iCloud sync to the Apple Watch and the color schemes — is collected in the archive. The previous version, 1.15, is there too. Together, the versions show everything the app can do today.</p>
    <a class="archive-link" href="../versions/">To the archive of earlier versions →</a>
  </section>

{with_android(lang, good_to_know(lang, 2))}
"""
    return page(lang, path="en/whats-new-1-16/", depth=2,
                title="BookSafe — What’s new in version 1.16",
                description="What BookSafe 1.16 adds: the “St. Nicholas” sharing design, release months for pre-orders and stronger status colors in light mode.",
                og_title="BookSafe — What’s new in version 1.16",
                og_desc="Saint Nicholas in glittering snow for your reading update, pre-orders with a release month and stronger colors in light mode.",
                alternates={"de": "neu-in-1-16/", "en": "en/whats-new-1-16/"},
                h1="What’s new in version 1.16",
                sub="On the App Store and Google Play since 3 December 2026",
                header_links='  <a class="home" href="../">← Back to the home page</a>',
                body=body, extra_css=PLAY_CSS["en"],
                copyright=COPY_PLAY["en"])


# ---------------------------------------------------------------- Neu in 1.17
def build_117(lang):
    """Texte aus AppStoreConnect.md §2/§3 (Versionshinweise 1.17, freigegeben 13.12.2026) und PlayStore.md
    `changelog 27` (Android 1.17, freigegeben 13.12.2026). iOS und Android 1.17 seit 13.12.2026 live.
    Android: Laufzeit im Blatt „Buchdaten bearbeiten“ (AND-FEAT-064), keine Uhr."""
    if lang == "de":
        body = f"""
  <section class="card lead">
    <h2>Worum es in diesem Update geht</h2>
    <p>BookSafe 1.17 rechnet Hörbücher in Zeit statt in Seiten: mit Laufzeit, Hörfortschritt und gehörten Stunden. Dazu teilst du dein Buch des Jahres als eigene Karte, und es gibt das neue Teilen-Design „Goldenes Buch“.</p>
    <p>Dieselbe Version 1.17 liegt auch bei Google Play, seit dem 13. Dezember 2026. Widgets und die Uhr gibt es auf Android nicht.</p>
    <p>Diese Seite beschreibt die Änderungen ausführlicher, als es in die Versionshinweise im App Store passt.</p>
    <p class="updated">Version 1.17 · im App Store und bei Google Play seit 13. Dezember 2026</p>
  </section>

  <section class="card">
    <h2>Neu</h2>

    <h3><span class="num">1</span>Hörbücher in Zeit statt in Seiten</h3>
    <p>Trag bei einem Hörbuch die <strong>Laufzeit</strong> ein und halte deinen Hörstand in Stunden und Minuten oder in Prozent fest. Mit <strong>„Hörsitzung starten“</strong> zählt BookSafe gehörte Minuten statt Seiten, auch auf der Apple Watch. Deine <strong>gehörten Stunden</strong> siehst du in den Statistiken und im Jahresrückblick. Auf Android trägst du die Laufzeit unter „Buchdaten bearbeiten“ ein.</p>
    <p class="note">Gut zu wissen: Bei den Seiten zählen jetzt nur noch gelesene Bücher, gehörte zählen in Stunden. Wenn du viel hörst, sinkt deine Seitenzahl, und ein Seiten-Stempel kann wieder verschwinden.</p>

    <h3><span class="num">2</span>Buch des Jahres teilen</h3>
    <p>Im Jahresrückblick bekommt jeder Platz unter <strong>„Deine Top 3“</strong> eine eigene Karte zum Teilen — mit Cover, Bewertung und deinen Kennzahlen, in allen Teilen-Designs. Tippe dafür auf den Teilen-Knopf neben dem Buch.</p>

    <h3><span class="num">3</span>Teilen-Design „Goldenes Buch“</h3>
    <p>Leseupdate, Kurzbewertung und Buch des Jahres gibt es jetzt auch auf Pergament im Goldrahmen, mit roten Wachssiegeln. Du findest das Design beim Teilen unter den übrigen Designs.</p>

    <h3><span class="num">4</span>Import aus Calibre</h3>
    <p>BookSafe erkennt jetzt CSV-Kataloge aus der E-Book-Verwaltung Calibre, auch mit Büchern ohne ISBN. Titel und Autor bleiben so, wie du sie dort gepflegt hast. Den Import findest du in den Einstellungen unter <strong>„Daten-Import“</strong>.</p>
    <p class="note">Dazu viele weitere Detailverbesserungen.</p>
  </section>

  <section class="card">
    <h2>Ältere Versionen</h2>
    <p>Was BookSafe seit Version 0.4 dazugelernt hat — vom Ausleih-Tracker über iCloud-Sync und die Apple Watch bis zu den Farbschemen —, steht gesammelt im Archiv. Die vorige Version, 1.16, steht dort ebenfalls. Zusammen zeigen die Versionen, was die App heute alles kann.</p>
    <a class="archive-link" href="../versionen/">Zum Archiv der älteren Versionen →</a>
  </section>

{with_android(lang, good_to_know(lang, 1))}
"""
        return page(lang, path="neu-in-1-17/", depth=1,
                    title="BookSafe — Neu in Version 1.17",
                    description="Was BookSafe 1.17 neu bringt: Hörbücher mit Laufzeit und gehörten Stunden, dein Buch des Jahres als Karte, das Design „Goldenes Buch“ und Calibre-Import.",
                    og_title="BookSafe — Neu in Version 1.17",
                    og_desc="Hörbücher in Zeit statt in Seiten, dein Buch des Jahres als Karte zum Teilen und das Design „Goldenes Buch“.",
                    alternates={"de": "neu-in-1-17/", "en": "en/whats-new-1-17/"},
                    h1="Neu in Version 1.17",
                    sub="Im App Store und bei Google Play seit 13. Dezember 2026",
                    header_links='  <a class="home" href="../">← Zur Startseite</a>',
                    body=body, extra_css=PLAY_CSS["de"],
                    copyright=COPY_PLAY["de"])
    body = f"""
  <section class="card lead">
    <h2>What this update is about</h2>
    <p>BookSafe 1.17 measures audiobooks in time instead of pages: with length, listening progress and hours listened. You can also share your Book of the Year as its own card, and there’s a new “Golden Book” sharing design.</p>
    <p>The same version 1.17 has been on Google Play since 13 December 2026. Android has no widgets and no watch.</p>
    <p>This page describes the changes in more detail than fits into the App Store release notes.</p>
    <p class="updated">Version 1.17 · on the App Store and Google Play since 13 December 2026</p>
  </section>

  <section class="card">
    <h2>New</h2>

    <h3><span class="num">1</span>Audiobooks in time instead of pages</h3>
    <p>Enter the <strong>length</strong> of an audiobook and track your position in hours and minutes or in percent. With <strong>“Start Listening Session”</strong>, BookSafe counts minutes listened instead of pages, on Apple Watch too. You’ll find your <strong>hours listened</strong> in Statistics and in the Year in Review. On Android, you enter the length when you edit the book’s data.</p>
    <p class="note">Good to know: Pages now only count books you’ve read; books you’ve listened to count in hours. If you listen a lot, your page count goes down, and a page stamp may disappear again.</p>

    <h3><span class="num">2</span>Share your Book of the Year</h3>
    <p>In the Year in Review, each book under <strong>“Your Top 3”</strong> gets its own card to share — with cover, rating and your key figures, in all sharing designs. Just tap the share button next to the book.</p>

    <h3><span class="num">3</span>“Golden Book” sharing design</h3>
    <p>Reading update, quick review and Book of the Year now also come on parchment in a golden frame, with red wax seals. You’ll find the design among the others when you share.</p>

    <h3><span class="num">4</span>Import from Calibre</h3>
    <p>BookSafe now recognizes CSV catalogs from the e-book library software Calibre, including books without an ISBN. Title and author stay the way you keep them there. You’ll find the import in Settings under <strong>“Data Import”</strong>.</p>
    <p class="note">Plus many further refinements.</p>
  </section>

  <section class="card">
    <h2>Earlier versions</h2>
    <p>What BookSafe has learned since version 0.4 — from the loan tracker and iCloud sync to the Apple Watch and the color schemes — is collected in the archive. The previous version, 1.16, is there too. Together, the versions show everything the app can do today.</p>
    <a class="archive-link" href="../versions/">To the archive of earlier versions →</a>
  </section>

{with_android(lang, good_to_know(lang, 2))}
"""
    return page(lang, path="en/whats-new-1-17/", depth=2,
                title="BookSafe — What’s new in version 1.17",
                description="What BookSafe 1.17 adds: audiobooks with length and hours listened, your Book of the Year as a card, the “Golden Book” design and Calibre import.",
                og_title="BookSafe — What’s new in version 1.17",
                og_desc="Audiobooks in time instead of pages, your Book of the Year as a card to share and the “Golden Book” design.",
                alternates={"de": "neu-in-1-17/", "en": "en/whats-new-1-17/"},
                h1="What’s new in version 1.17",
                sub="On the App Store and Google Play since 13 December 2026",
                header_links='  <a class="home" href="../">← Back to the home page</a>',
                body=body, extra_css=PLAY_CSS["en"],
                copyright=COPY_PLAY["en"])


# ---------------------------------------------------------------- Neu in 1.18
def build_118(lang):
    """Texte aus AppStoreConnect.md §2/§3 (Versionshinweise 1.18, freigegeben 21.12.2026) und PlayStore.md
    `changelog 28` (Android 1.18, freigegeben 21.12.2026). iOS und Android 1.18 seit 22.12.2026 live.
    Ergänzt: Bedienhinweise und die neuen Tropes (OPT-391/392, AND-OPT-048/049), die in den Store-Texten fehlen.
    Android (AND-FEAT-067): kein iCloud-Abgleich, kein kleineres Cover, dafür Pfeile zum Verschieben."""
    if lang == "de":
        body = f"""
  <section class="card lead">
    <h2>Worum es in diesem Update geht</h2>
    <p>Mit BookSafe 1.18 stellst du dir das Buchdetail selbst zusammen: Du ordnest Abschnitte, blendest aus, was du nicht brauchst, und gibst Büchern, die du gerade liest, eine eigene Reihenfolge.</p>
    <p>Dieselbe Version 1.18 liegt auch bei Google Play, seit dem 22. Dezember 2026. Widgets und die Uhr gibt es auf Android nicht.</p>
    <p>Diese Seite beschreibt die Änderungen ausführlicher, als es in die Versionshinweise im App Store passt.</p>
    <p class="updated">Version 1.18 · im App Store und bei Google Play seit 22. Dezember 2026</p>
  </section>

  <section class="card">
    <h2>Neu</h2>

    <h3><span class="num">1</span>Buchdetail anpassen</h3>
    <p>In den Einstellungen unter „Darstellung“ findest du die neue Seite <strong>„Buchdetail anpassen“</strong>. Dort legst du fest, welche Abschnitte ein Buch zeigt und in welcher Reihenfolge. Einzelne Zeilen unter „Details“, etwa Verlag oder Originaltitel, kannst du ebenfalls ausblenden. Cover, Titel und Autor bleiben immer oben. Auf Android verschiebst du die Abschnitte durch Ziehen oder mit den Pfeilen.</p>
    <p class="note">Gut zu wissen: Auf iPhone und iPad bleibt ohne eigene Einstellung alles wie bisher, und deine Auswahl gleicht sich über iCloud zwischen deinen Geräten ab. Im Backup ist sie auf allen Plattformen enthalten.</p>

    <h3><span class="num">2</span>Eigene Reihenfolge bei „Am Lesen“</h3>
    <p>Für Bücher, die du gerade liest oder hörst, kannst du eine eigene Reihenfolge einschalten. Lesesitzungen und Lesefortschritt stehen dann oben, und <strong>„Sitzung eintragen“</strong> rückt nach oben. So kommst du schneller zu deinen Seiten. Auf kleinen iPhones wird das Cover dabei kleiner.</p>

    <h3><span class="num">3</span>Nichts geht verloren</h3>
    <p>Ausblenden löscht nichts. Am Ende des Buchdetails holt <strong>„Alle Felder zeigen“</strong> alles zurück, was du ausgeblendet hast. Beim nächsten Öffnen gilt wieder deine Auswahl.</p>

    <h3><span class="num">4</span>Neun neue Tropes</h3>
    <p>Neu zur Auswahl stehen Touch Her and Die, Broken Hero/Heroine, Only Soft for Her, Healing Wounds, Haters to Lovers, He Falls First and Harder, Small Town Romance, Strangers to Lovers und Strong FMC.</p>
  </section>

  <section class="card">
    <h2>Verbessert und behoben</h2>
    <ul>
      <li>„Fated Soulmates“ und „Grumpy vs Sunshine“ erkennt BookSafe jetzt als Schreibweisen bekannter Tropes.</li>
      <li>Android: Die englische App zeigt beim Spruch des Tages englische Anführungszeichen.</li>
    </ul>
    <p class="note">Dazu viele weitere Detailverbesserungen.</p>
  </section>

  <section class="card">
    <h2>Ältere Versionen</h2>
    <p>Was BookSafe seit Version 0.4 dazugelernt hat — vom Ausleih-Tracker über iCloud-Sync und die Apple Watch bis zu den Farbschemen —, steht gesammelt im Archiv. Die vorige Version, 1.17, steht dort ebenfalls. Zusammen zeigen die Versionen, was die App heute alles kann.</p>
    <a class="archive-link" href="../versionen/">Zum Archiv der älteren Versionen →</a>
  </section>

{with_android(lang, good_to_know(lang, 1))}
"""
        return page(lang, path="neu-in-1-18/", depth=1,
                    title="BookSafe — Neu in Version 1.18",
                    description="Was BookSafe 1.18 neu bringt: Buchdetail anpassen, Abschnitte ordnen und ausblenden, eigene Reihenfolge für Bücher, die du gerade liest, und neue Tropes.",
                    og_title="BookSafe — Neu in Version 1.18",
                    og_desc="Stell dein Buchdetail selbst zusammen: Abschnitte ordnen und ausblenden, mit eigener Reihenfolge bei „Am Lesen“.",
                    alternates={"de": "neu-in-1-18/", "en": "en/whats-new-1-18/"},
                    h1="Neu in Version 1.18",
                    sub="Im App Store und bei Google Play seit 22. Dezember 2026",
                    header_links='  <a class="home" href="../">← Zur Startseite</a>',
                    body=body, extra_css=PLAY_CSS["de"],
                    copyright=COPY_PLAY["de"])
    body = f"""
  <section class="card lead">
    <h2>What this update is about</h2>
    <p>With BookSafe 1.18, you build your own book details: reorder sections, hide what you don’t need and give the books you’re currently reading an order of their own.</p>
    <p>The same version 1.18 has been on Google Play since 22 December 2026. Android has no widgets and no watch.</p>
    <p>This page describes the changes in more detail than fits into the App Store release notes.</p>
    <p class="updated">Version 1.18 · on the App Store and Google Play since 22 December 2026</p>
  </section>

  <section class="card">
    <h2>New</h2>

    <h3><span class="num">1</span>Customize book details</h3>
    <p>In Settings under “Appearance”, you’ll find the new page <strong>“Customize book details”</strong>. Choose which sections a book shows and in what order. You can also hide individual rows in “Details”, such as publisher or original title. Cover, title and author always stay at the top. On Android, you move sections by dragging them or with the arrows.</p>
    <p class="note">Good to know: On iPhone and iPad, everything stays as before without your own settings, and your choice syncs between your devices via iCloud. It’s included in backups on every platform.</p>

    <h3><span class="num">2</span>Separate order for “Reading”</h3>
    <p>You can turn on a separate order for books you’re currently reading or listening to. Reading sessions and reading progress then come first, and <strong>“Log Session”</strong> moves up, so you get to your pages faster. On small iPhones, the cover gets smaller to make room.</p>

    <h3><span class="num">3</span>Nothing gets lost</h3>
    <p>Hiding doesn’t delete anything. At the end of the book details, <strong>“Show all fields”</strong> brings back everything you’ve hidden. The next time you open the book, your selection applies again.</p>

    <h3><span class="num">4</span>Nine new tropes</h3>
    <p>You can now choose Touch Her and Die, Broken Hero/Heroine, Only Soft for Her, Healing Wounds, Haters to Lovers, He Falls First and Harder, Small Town Romance, Strangers to Lovers and Strong FMC.</p>
  </section>

  <section class="card">
    <h2>Improved and fixed</h2>
    <ul>
      <li>BookSafe now recognizes “Fated Soulmates” and “Grumpy vs Sunshine” as spellings of tropes it already knows.</li>
      <li>Android: the English app shows English quotation marks in the quote of the day.</li>
    </ul>
    <p class="note">Plus many further refinements.</p>
  </section>

  <section class="card">
    <h2>Earlier versions</h2>
    <p>What BookSafe has learned since version 0.4 — from the loan tracker and iCloud sync to the Apple Watch and the color schemes — is collected in the archive. The previous version, 1.17, is there too. Together, the versions show everything the app can do today.</p>
    <a class="archive-link" href="../versions/">To the archive of earlier versions →</a>
  </section>

{with_android(lang, good_to_know(lang, 2))}
"""
    return page(lang, path="en/whats-new-1-18/", depth=2,
                title="BookSafe — What’s new in version 1.18",
                description="What BookSafe 1.18 adds: customize book details, reorder and hide sections, a separate order for books you’re currently reading, and new tropes.",
                og_title="BookSafe — What’s new in version 1.18",
                og_desc="Build your own book details: reorder and hide sections, with a separate order for the books you’re currently reading.",
                alternates={"de": "neu-in-1-18/", "en": "en/whats-new-1-18/"},
                h1="What’s new in version 1.18",
                sub="On the App Store and Google Play since 22 December 2026",
                header_links='  <a class="home" href="../">← Back to the home page</a>',
                body=body, extra_css=PLAY_CSS["en"],
                copyright=COPY_PLAY["en"])


# ---------------------------------------------------------------- Neu in 1.19
# ENTWURF: Datum erst eintragen, wenn 1.19 in beiden Stores live ist (dann auch RELEASES, Archiv, Startseite,
# Presse, One-Pager, llms.txt und Sitemap auf 1.19 ziehen).
DATE_119 = {"de": "[Datum folgt]", "en": "[date to follow]"}


def build_119(lang):
    """Texte aus AppStoreConnect.md §2/§3 (Versionshinweise 1.19, freigegeben 27.12.2026) und PlayStore.md
    `changelog 29` (Android 1.19, freigegeben 27.12.2026). Backup zusammenführen ist nur auf Android neu
    (AND-FEAT-068, auf iOS seit FEAT-237 vorhanden). Karten direkt aus der App gerendert."""
    up = "../" if lang == "de" else "../../"
    d = DATE_119[lang]
    if lang == "de":
        wonder = card_figure(lang, up, [
            ("leseupdate-wonderland", "Leseupdate im Design Wunderland: Grinsekatze über einem Herz-Ass „Tief im Kaninchenbau“, Fortschritt als rot gemalte Rosen, Bewertungen als Herzen", "Leseupdate"),
            ("kurzbewertung-wonderland", "Kurzbewertung im Design Wunderland: „Das Urteil der Königin“ mit Herzen statt Sternen, Gedanken zum Buch und Stimmungen", "Kurzbewertung"),
            ("buchdesjahres-wonderland", "Buch des Jahres im Design Wunderland: Karte mit rotem Streifen, Herzen und Platz 1", "Buch des Jahres")])
        mail = card_figure(lang, up, [
            ("leseupdate-nightmail", "Leseupdate im Design Nachtpost: Schneeeule mit Brief vor dem Mond, kleine Eulen fliegen je nach Fortschritt zum Turm, Bewertungen als Wachssiegel", "Leseupdate"),
            ("kurzbewertung-nightmail", "Kurzbewertung im Design Nachtpost: „Brief und Siegel“ mit Wachssiegeln statt Sternen, Gedanken zum Buch und Stimmungen", "Kurzbewertung"),
            ("buchdesjahres-nightmail", "Buch des Jahres im Design Nachtpost: Briefbogen mit grünem Streifen, Wachssiegeln und Platz 1", "Buch des Jahres")])
        body = f"""
  <section class="card lead">
    <h2>Worum es in diesem Update geht</h2>
    <p>BookSafe 1.19 bringt zwei neue Designs zum Teilen: „Wunderland“ mit der Grinsekatze und „Nachtpost“ mit einer Schneeeule. Dazu trägt die App im Winter ein neues Icon, und auf Android führst du ein Backup jetzt mit deiner vorhandenen Bibliothek zusammen.</p>
    <p>Dieselbe Version 1.19 liegt auch bei Google Play. Widgets und die Uhr gibt es auf Android nicht.</p>
    <p>Diese Seite beschreibt die Änderungen ausführlicher, als es in die Versionshinweise im App Store passt.</p>
    <p class="updated">Version 1.19 · im App Store und bei Google Play seit {d}</p>
  </section>

  <section class="card">
    <h2>Neu</h2>

    <h3><span class="num">1</span>Teilen-Design „Wunderland“</h3>
    <p>Ein Herz-Ass, über das die Grinsekatze schaut. Beim Leseupdate zeigen <strong>rot gemalte Rosen</strong>, wie weit du bist. Deine Bewertungen erscheinen als <strong>Herzen</strong>.</p>
{wonder}

    <h3><span class="num">2</span>Teilen-Design „Nachtpost“</h3>
    <p>Eine Schneeeule bringt deinen Brief durch die Nacht. Je weiter du liest, desto näher fliegt im Leseupdate eine kleine Eule <strong>an den Turm</strong>. Deine Bewertungen erscheinen als <strong>Wachssiegel</strong>.</p>
{mail}
    <p class="note">Beide Designs gibt es auf iPhone, iPad und Android für Leseupdate, Kurzbewertung und Buch des Jahres. Du findest sie beim Teilen, wenn du durch die Designs wischst.</p>

    <h3><span class="num">3</span>App-Icon für den Winter</h3>
    <p>Silbern auf Nachtblau, mit Eisblumen am Rand. Das neue Icon löst das Weihnachts-Icon ab. Auf iPhone und iPad gibt es eine helle und eine dunkle Fassung.</p>

    <h3><span class="num">4</span>Android: Backup zusammenführen</h3>
    <p>Auf Android kannst du ein Backup jetzt auch einspielen, wenn schon Bücher in der App sind. Fehlende Bücher und Angaben kommen dazu, <strong>deine vorhandenen Einträge bleiben</strong>. Eine Vorschau zeigt dir vorher, was passiert. Du findest das in den Einstellungen unter „Backup wiederherstellen“.</p>
    <p class="note">Gut zu wissen: Auf iPhone und iPad geht das schon länger. Dazu viele weitere Detailverbesserungen.</p>
  </section>

  <section class="card">
    <h2>Ältere Versionen</h2>
    <p>Was BookSafe seit Version 0.4 dazugelernt hat — vom Ausleih-Tracker über iCloud-Sync und die Apple Watch bis zu den Farbschemen —, steht gesammelt im Archiv. Die vorige Version, 1.18, steht dort ebenfalls. Zusammen zeigen die Versionen, was die App heute alles kann.</p>
    <a class="archive-link" href="../versionen/">Zum Archiv der älteren Versionen →</a>
  </section>

{with_android(lang, good_to_know(lang, 1))}
"""
        return page(lang, path="neu-in-1-19/", depth=1,
                    title="BookSafe — Neu in Version 1.19",
                    description="Was BookSafe 1.19 neu bringt: die Teilen-Designs „Wunderland“ und „Nachtpost“, ein App-Icon für den Winter und auf Android das Zusammenführen von Backups.",
                    og_title="BookSafe — Neu in Version 1.19",
                    og_desc="Zwei neue Teilen-Designs: „Wunderland“ mit Grinsekatze und „Nachtpost“ mit Schneeeule. Dazu ein App-Icon für den Winter.",
                    alternates={"de": "neu-in-1-19/", "en": "en/whats-new-1-19/"},
                    h1="Neu in Version 1.19",
                    sub=f"Im App Store und bei Google Play seit {d}",
                    header_links='  <a class="home" href="../">← Zur Startseite</a>',
                    body=body, extra_css=CSS_110 + CSS_112 + PLAY_CSS["de"],
                    copyright=COPY_PLAY["de"])
    wonder = card_figure(lang, up, [
        ("leseupdate-wonderland", "Reading update in the Wonderland design: the Cheshire Cat above an ace of hearts titled “Down the Rabbit Hole”, progress as roses painted red, ratings as hearts", "Reading update"),
        ("kurzbewertung-wonderland", "Quick review in the Wonderland design: “The Queen’s Verdict” with hearts instead of stars, thoughts on the book and moods", "Quick review"),
        ("buchdesjahres-wonderland", "Book of the Year in the Wonderland design: card with a red stripe, hearts and rank 1", "Book of the Year")])
    mail = card_figure(lang, up, [
        ("leseupdate-nightmail", "Reading update in the Night Mail design: a snowy owl with a letter in front of the moon, small owls flying towards a tower as you progress, ratings as wax seals", "Reading update"),
        ("kurzbewertung-nightmail", "Quick review in the Night Mail design: “Signed and Sealed” with wax seals instead of stars, thoughts on the book and moods", "Quick review"),
        ("buchdesjahres-nightmail", "Book of the Year in the Night Mail design: letter with a green stripe, wax seals and rank 1", "Book of the Year")])
    body = f"""
  <section class="card lead">
    <h2>What this update is about</h2>
    <p>BookSafe 1.19 adds two new sharing designs: “Wonderland” with the Cheshire Cat and “Night Mail” with a snowy owl. The app also wears a new icon for winter, and on Android you can now merge a backup with your existing library.</p>
    <p>The same version 1.19 is on Google Play. Android has no widgets and no watch.</p>
    <p>This page describes the changes in more detail than fits into the App Store release notes.</p>
    <p class="updated">Version 1.19 · on the App Store and Google Play since {d}</p>
  </section>

  <section class="card">
    <h2>New</h2>

    <h3><span class="num">1</span>“Wonderland” sharing design</h3>
    <p>An ace of hearts with the Cheshire Cat peeking over it. In your reading update, <strong>roses painted red</strong> show how far you’ve come. Your ratings appear as <strong>hearts</strong>.</p>
{wonder}

    <h3><span class="num">2</span>“Night Mail” sharing design</h3>
    <p>A snowy owl carries your letter through the night. The further you read, the closer a small owl flies <strong>to the tower</strong> in your reading update. Your ratings appear as <strong>wax seals</strong>.</p>
{mail}
    <p class="note">Both designs are available on iPhone, iPad and Android for reading updates, quick reviews and your Book of the Year. You’ll find them when you swipe through the designs while sharing.</p>

    <h3><span class="num">3</span>An app icon for winter</h3>
    <p>Silver on midnight blue, with frost flowers around the edge. The new icon replaces the Christmas icon. On iPhone and iPad, there is a light and a dark version.</p>

    <h3><span class="num">4</span>Android: merge backups</h3>
    <p>On Android, you can now restore a backup even if the app already contains books. Missing books and details are added, and <strong>your existing entries stay</strong>. A preview shows what will happen first. You’ll find it in Settings under “Restore Backup”.</p>
    <p class="note">Good to know: iPhone and iPad have been able to do this for a while. Plus many further refinements.</p>
  </section>

  <section class="card">
    <h2>Earlier versions</h2>
    <p>What BookSafe has learned since version 0.4 — from the loan tracker and iCloud sync to the Apple Watch and the color schemes — is collected in the archive. The previous version, 1.18, is there too. Together, the versions show everything the app can do today.</p>
    <a class="archive-link" href="../versions/">To the archive of earlier versions →</a>
  </section>

{with_android(lang, good_to_know(lang, 2))}
"""
    return page(lang, path="en/whats-new-1-19/", depth=2,
                title="BookSafe — What’s new in version 1.19",
                description="What BookSafe 1.19 adds: the “Wonderland” and “Night Mail” sharing designs, an app icon for winter and, on Android, merging backups.",
                og_title="BookSafe — What’s new in version 1.19",
                og_desc="Two new sharing designs: “Wonderland” with the Cheshire Cat and “Night Mail” with a snowy owl. Plus an app icon for winter.",
                alternates={"de": "neu-in-1-19/", "en": "en/whats-new-1-19/"},
                h1="What’s new in version 1.19",
                sub=f"On the App Store and Google Play since {d}",
                header_links='  <a class="home" href="../">← Back to the home page</a>',
                body=body, extra_css=CSS_110 + CSS_112 + PLAY_CSS["en"],
                copyright=COPY_PLAY["en"])


# ---------------------------------------------------------------- Archiv
def detail_content(lang, v):
    """Lead-Absatz + alle Inhaltskarten außer Lead und „Gut zu wissen“, eine Ebene tiefer."""
    rel = L[lang]["detail"](v)
    src = ROOT / ("" if lang == "de" else "en") / rel / "index.html"
    t = src.read_text()
    main = t[t.index("<main>") + 6:t.index("</main>")]
    cards = re.findall(r'<section class="card( lead)?">(.*?)</section>', main, re.S)
    lead_p, parts = "", []
    stop = "<h2>Gut zu wissen</h2>" if lang == "de" else "<h2>Good to know</h2>"
    for is_lead, inner in cards:
        if is_lead:
            lead_p = re.search(r"<p>(.*?)</p>", inner, re.S).group(1)
            continue
        if stop in inner or 'class="archive-link"' in inner:
            continue
        if inner.count("<figure>") == 4 and "film-figure one" not in inner:
            inner = inner.replace('<div class="film-figure">', '<div class="film-figure four">')
        inner = re.sub(r"<(/?)h3>", r"<\1h4>", inner)
        inner = re.sub(r"<(/?)h2>", r"<\1h3>", inner)
        inner = re.sub(r" (Was Version|What version) [0-9.]+ (gebracht hat|brought)[^<]*<a [^>]*>[^<]*</a>\.", "", inner)
        parts.append(inner.strip("\n"))
    sub = re.search(r'<p class="sub">(.*?)</p>', t).group(1)
    return lead_p, sub, "\n".join(parts)


PREFIX = {"neu": ("NEU", "NEW"), "verbessert": ("Verbessert", "Improved", "iPad"), "behoben": ("Behoben", "Fixed")}
GROUP_TITLE = {"de": {"neu": "Neu", "verbessert": "Verbessert", "behoben": "Behoben"},
               "en": {"neu": "New", "verbessert": "Improved", "behoben": "Fixed"}}


def clean_tests(line):
    # Dauerregel (AppStoreConnect.md §2): keine Testanzahlen in Marketing-Texten.
    line = re.sub(r" und (über|mehr als) \d+ neue automatische Tests( für Stabilität im Alltag)?", r" und mehr Stabilität im Alltag", line)
    line = re.sub(r" and (more than|over) \d+ new automated tests( for everyday stability)?", r" and more everyday stability", line)
    return line


def notes_content(lang, v):
    loc = "de-DE" if lang == "de" else "en-US"
    groups = {"neu": [], "verbessert": [], "behoben": []}
    tail = []
    for raw in NOTES[v]["notes"][loc].splitlines():
        line = raw.strip().lstrip("•").strip()
        if not line:
            continue
        line = clean_tests(line)
        m = re.match(r"([A-Za-zäöü]+):\s*(.*)", line)
        key = None
        if m:
            for k, prefixes in PREFIX.items():
                if m.group(1) in prefixes:
                    key = k
        if key:
            text = m.group(2) if m.group(1) != "iPad" else line
            groups[key].append(text[0].upper() + text[1:])
        elif re.match(r"(Viele|Many)\b", line):
            tail.append(line)
        else:
            groups["neu"].append(line)
    out = []
    for k in ("neu", "verbessert", "behoben"):
        if groups[k]:
            items = "\n".join(f"      <li>{html.escape(x, quote=False)}</li>" for x in groups[k])
            out.append(f"    <h3>{GROUP_TITLE[lang][k]}</h3>\n    <ul>\n{items}\n    </ul>")
    for x in tail:
        out.append(f'    <p class="note">{html.escape(x, quote=False)}</p>')
    return "\n".join(out)


def build_archive(lang):
    de = lang == "de"
    up = "../" if de else "../../"
    versions = DETAIL_PAGES + NOTE_ONLY
    nav = "\n".join(f'      <a href="#v{v.replace(".", "-")}">{v}</a>' for v in versions)
    cards = []
    for v in versions:
        vid = "v" + v.replace(".", "-")
        if v in DETAIL_PAGES:
            lead_p, sub, content = detail_content(lang, v)
            more = (f'    <p class="more"><a href="../{L[lang]["detail"](v)}">Ausführliche Seite zu Version {v} →</a></p>' if de
                    else f'    <p class="more"><a href="../{L[lang]["detail"](v)}">Full page for version {v} →</a></p>')
            cards.append(f"""  <section class="card version" id="{vid}">
    <h2>Version {v}</h2>
    <p class="updated">{sub}</p>
    <p>{lead_p}</p>
{content}
{more}
  </section>""")
        else:
            sub = (f"Im App Store seit {date(v, lang)}" if de else f"On the App Store since {date(v, lang)}")
            extra = ""
            if v == "0.4":
                extra = ('\n    <p>Die erste Version im deutschen und englischen App Store, mit den Inhalten von 0.3.</p>' if de
                         else '\n    <p>The first version on the German and English App Store, including what 0.3 brought.</p>')
            cards.append(f"""  <section class="card version" id="{vid}">
    <h2>Version {v}</h2>
    <p class="updated">{sub}</p>{extra}
{notes_content(lang, v)}
  </section>""")
    if de:
        lead = f"""  <section class="card lead">
    <h2>Was BookSafe alles kann</h2>
    <p>Hier stehen die Neuerungen aller früheren Versionen, von der neuesten zur ältesten. Zusammen zeigen sie, was in BookSafe steckt — vom Scannen und den Reihen über Ausleihen, Wunschliste und Statistik bis zu iCloud-Sync, Apple Watch und den Filmen im Jahresrückblick.</p>
    <p>Jede Beschreibung gibt den Stand ihrer Version wieder; manches wurde seither weiter ausgebaut. Was die aktuelle Version bringt, steht auf der <a href="../neu-in-1-18/">Seite zu Version 1.18</a>. BookSafe für Android gibt es seit Version 1.12 bei Google Play; Android ist inzwischen ebenfalls bei Version 1.18. Dieses Archiv beschreibt die Versionen für iPhone, iPad und Apple Watch.</p>
    <nav class="version-nav" aria-label="Versionen">
{nav}
    </nav>
  </section>"""
    else:
        lead = f"""  <section class="card lead">
    <h2>Everything BookSafe can do</h2>
    <p>Here are the new features of every earlier version, newest first. Together they show what BookSafe has to offer — from scanning and series to loans, wishlist and statistics, all the way to iCloud sync, Apple Watch and the Year in Review films.</p>
    <p>Each description reflects the state of its version; some things have been developed further since. What the current version brings is on the <a href="../whats-new-1-18/">version 1.18 page</a>. BookSafe for Android has been on Google Play since version 1.12; Android is on version 1.18 as well. This archive describes the versions for iPhone, iPad and Apple Watch.</p>
    <nav class="version-nav" aria-label="Versions">
{nav}
    </nav>
  </section>"""
    play_img = "google-play-badge-de.png" if de else "google-play-badge-en.png"
    play_alt = "Jetzt bei Google Play" if de else "Get it on Google Play"
    store = (f"""  <section class="card">
    <div class="store">
      <a href="{L[lang]['store']}"><img src="{up}assets/{L[lang]['badge']}" alt="{L[lang]['badge_alt']}" width="144" height="48"></a>
      <a href="{play_href('sonst' if de else 'sonst-en')}"><img class="play-badge" src="{up}assets/{play_img}" alt="{play_alt}" width="646" height="250"></a>
      <a href="../">{L[lang]['back2']}</a>
    </div>
  </section>""")
    body = "\n" + lead + "\n\n" + "\n\n".join(cards) + "\n\n" + store + "\n"
    if de:
        return page(lang, path="versionen/", depth=1, title="BookSafe — Ältere Versionen",
                    description="Archiv aller früheren BookSafe-Versionen von 0.4 bis 1.17: was jede Version neu gebracht hat — und damit alles, was die App kann.",
                    og_title="BookSafe — Ältere Versionen",
                    og_desc="Alle früheren Versionen im Überblick: Neuerungen, Verbesserungen und Fehlerbehebungen von 0.4 bis 1.17.",
                    alternates={"de": "versionen/", "en": "en/versions/"},
                    h1="Ältere Versionen", sub="Alles, was BookSafe von Version 0.4 bis 1.17 dazugelernt hat",
                    header_links='  <a class="home" href="../neu-in-1-18/">← Neu in Version 1.18</a>',
                    body=body, extra_css=EXTRA_CSS + CSS_110 + CSS_112 + PLAY_CSS["de"],
                    copyright=COPY_PLAY["de"])
    return page(lang, path="en/versions/", depth=2, title="BookSafe — Earlier versions",
                description="Archive of every earlier BookSafe version from 0.4 to 1.17: what each version added — and with it, everything the app can do.",
                og_title="BookSafe — Earlier versions",
                og_desc="All earlier versions at a glance: new features, improvements and fixes from 0.4 to 1.17.",
                alternates={"de": "versionen/", "en": "en/versions/"},
                h1="Earlier versions", sub="Everything BookSafe learned from version 0.4 to 1.17",
                header_links='  <a class="home" href="../whats-new-1-18/">← What’s new in version 1.18</a>',
                body=body, extra_css=EXTRA_CSS + CSS_110 + CSS_112 + PLAY_CSS["en"],
                copyright=COPY_PLAY["en"])


OUT = {
    "neu-in-1-19/index.html": build_119("de"),
    "en/whats-new-1-19/index.html": build_119("en"),
    "neu-in-1-18/index.html": build_118("de"),
    "en/whats-new-1-18/index.html": build_118("en"),
    "neu-in-1-17/index.html": build_117("de"),
    "en/whats-new-1-17/index.html": build_117("en"),
    "neu-in-1-16/index.html": build_116("de"),
    "en/whats-new-1-16/index.html": build_116("en"),
    "neu-in-1-15/index.html": build_115("de"),
    "en/whats-new-1-15/index.html": build_115("en"),
    "neu-in-1-14/index.html": build_114("de"),
    "en/whats-new-1-14/index.html": build_114("en"),
    "neu-in-1-13/index.html": build_113("de"),
    "en/whats-new-1-13/index.html": build_113("en"),
    "neu-in-1-12/index.html": build_112("de"),
    "en/whats-new-1-12/index.html": build_112("en"),
    "neu-in-1-11/index.html": build_111("de"),
    "en/whats-new-1-11/index.html": build_111("en"),
    "neu-in-1-10/index.html": build_110("de"),
    "en/whats-new-1-10/index.html": build_110("en"),
    "neu-in-1-9/index.html": build_19("de"),
    "en/whats-new-1-9/index.html": build_19("en"),
    "neu-in-1-8/index.html": build_18("de"),
    "en/whats-new-1-8/index.html": build_18("en"),
    "versionen/index.html": build_archive("de"),
    "en/versions/index.html": build_archive("en"),
}
for rel, text in OUT.items():
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    print(rel, len(text))


# Seiten 1.2–1.7 erzeugt page() nicht neu: ihr <main> ist die Quelle des Archivs.
# Description, Open Graph, Twitter-Card und der englische Autoren-Link stehen
# trotzdem hier, damit ein Lauf des Generators die Hülle nachzieht und niemand
# die fertigen HTML-Dateien von Hand anfassen muss.
LEGACY_COPY = {
    "neu-in-1-2/index.html": {
        "description": "Was BookSafe 1.2 kann: Backup in einer Datei, Scanner für die gedruckte ISBN, Status „Abgebrochen“, Leseupdate als Story und Cover auch offline.",
    },
    "en/whats-new-1-2/index.html": {
        "description": "What BookSafe 1.2 adds: back up your library as one file, scan the printed ISBN, “Abandoned” status, a story image and covers that work offline.",
    },
    "neu-in-1-3/index.html": {
        "description": "Was BookSafe 1.3 verbessert: zuverlässige Erscheinungs-Meldungen, größere Widget-Cover, schnellere Tabs und ein Leseupdate mit bis zu vier Büchern.",
        "og_description": "Zuverlässigere Erscheinungs-Meldungen, Widgets, die ihre Fläche nutzen, und eine schnellere App — ausführlicher als die Versionshinweise.",
    },
    "en/whats-new-1-3/index.html": {
        "description": "What BookSafe 1.3 improves: reliable bundled release reminders, larger widget covers, faster tabs and a reading update with up to four books.",
    },
    "neu-in-1-4/index.html": {
        "description": "Was BookSafe 1.4 neu bringt: Umzug aus anderen Buch-Apps, Reihen als ein Eintrag, ein Standort für gedruckte Bücher und Sortierung nach Nachnamen.",
        "og_description": "Umzug mit allen Angaben, Reihen bündeln, ein Standort und die Sortierung nach Nachnamen — ausführlicher als die Versionshinweise.",
    },
    "en/whats-new-1-4/index.html": {
        "description": "What BookSafe 1.4 adds: moving from other book apps with your data, series as one entry, a shelf location and sorting by last name.",
        "og_description": "Moving with everything included, grouped series, a location for your books and sorting by last name.",
    },
    "neu-in-1-5/index.html": {
        "description": "Was BookSafe 1.5 neu bringt: eigene Listen, Listen und Wunschliste teilen, die Lesesitzung auf dem Sperrbildschirm und die Ausgabe wechseln.",
        "og_description": "Eigene Listen, Teilen als Bild oder Text, Live-Aktivität für die Lesesitzung und die Ausgabe wechseln.",
    },
    "en/whats-new-1-5/index.html": {
        "description": "What BookSafe 1.5 adds: your own lists, sharing lists and the wishlist, the reading session on the Lock Screen and changing the edition.",
        "og_description": "Your own lists, sharing as an image or text, a Live Activity for the reading session and changing the edition.",
    },
    "neu-in-1-6/index.html": {
        "description": "Was BookSafe 1.6 neu bringt: bereit für das iPhone Duo, auf dem iPad Liste und Buch nebeneinander und Lesesitzungen beenden oder nachtragen.",
        "og_description": "iPhone Duo mit Außen- und Innendisplay, iPad quer zweispaltig, Beenden aus der Live-Aktivität und Sitzungen bearbeiten.",
    },
    "en/whats-new-1-6/index.html": {
        "description": "What BookSafe 1.6 adds: ready for iPhone Duo, list and book side by side on iPad, and ending or editing a reading session.",
        "og_description": "iPhone Duo with outer and inner display, two columns on iPad, ending from the Live Activity and editing sessions.",
    },
    "neu-in-1-7/index.html": {
        "description": "Was BookSafe 1.7 neu bringt: Filmdesigns „Einband“ und „Almanach“, Tropes vom Verlag, ungelesene Leihen zuerst und Buchdaten auch bei einer Katalogstörung.",
        "og_description": "Dein Lesejahr als Film in drei Designs, dazu Tropes direkt vom Verlag — ausführlicher als die Versionshinweise.",
    },
    "en/whats-new-1-7/index.html": {
        "description": "What BookSafe 1.7 adds: “Clothbound” and “Almanac” film designs, tropes from the publisher, unread loans first and book data during a catalogue outage.",
        "og_description": "Your reading year as a film in three designs, plus tropes straight from the publisher.",
    },
}


def ensure_social(text):
    """og:site_name und eine vollständige Twitter-Card, ohne vorhandene Tags zu doppeln."""
    if 'property="og:site_name"' not in text:
        if re.search(r'name="twitter:card"[\s\S]{0,500}property="og:type"', text):
            text = text.replace(
                '<meta property="og:type" content="website">',
                '<meta property="og:type" content="website">\n<meta property="og:site_name" content="BookSafe">',
                1)
        else:
            text = text.replace(
                '<meta name="twitter:card" content="summary_large_image">',
                '<meta property="og:site_name" content="BookSafe">\n<meta name="twitter:card" content="summary_large_image">',
                1)
    if 'name="twitter:title"' not in text:
        old = '<meta name="twitter:card" content="summary_large_image">'
        text = text.replace(old, old + "\n<meta name=\"twitter:title\" content=\"\">\n"
                             "<meta name=\"twitter:description\" content=\"\">\n"
                             "<meta name=\"twitter:image\" content=\"\">", 1)
    title = re.search(r'<meta property="og:title" content="([^"]*)"', text).group(1)
    desc = re.search(r'<meta property="og:description" content="([^"]*)"', text).group(1)
    image = re.search(r'<meta property="og:image" content="([^"]*)"', text).group(1)
    text = re.sub(r'<meta name="twitter:title" content="[^"]*">',
                  f'<meta name="twitter:title" content="{title}">', text, count=1)
    text = re.sub(r'<meta name="twitter:description" content="[^"]*">',
                  f'<meta name="twitter:description" content="{desc}">', text, count=1)
    text = re.sub(r'<meta name="twitter:image" content="[^"]*">',
                  f'<meta name="twitter:image" content="{image}">', text, count=1)
    return text


def patch_legacy(rel, spec):
    path = ROOT / rel
    text = path.read_text()
    desc = html.escape(spec["description"], quote=True)
    text = re.sub(r'<meta name="description" content="[^"]*">',
                  f'<meta name="description" content="{desc}">', text, count=1)
    if "og_description" in spec:
        og = html.escape(spec["og_description"], quote=True)
        text = re.sub(r'<meta property="og:description" content="[^"]*">',
                      f'<meta property="og:description" content="{og}">', text, count=1)
    text = ensure_social(text)
    author = '<a href="../../autoren/" hreflang="de" lang="de">Authors (Deutsch)</a>'
    if rel.startswith("en/") and author not in text:
        needle = '    <a href="../versions/">Versions</a>\n'
        if needle not in text:
            raise SystemExit(f"{rel}: Versions-Link im Footer nicht gefunden")
        text = text.replace(needle, f"    {author}\n{needle}", 1)
    path.write_text(text)
    print("legacy", rel)


for rel, spec in LEGACY_COPY.items():
    patch_legacy(rel, spec)
