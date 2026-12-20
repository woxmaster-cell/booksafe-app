"""Inhalte der Ratgeber-Seiten. Erzeugt werden sie von build.py.

Jeder Artikel: slug, title (Browser-Tab/Suche), description (Suchergebnis),
h1, sub, teaser (Übersicht), body (HTML, mit {SHOT:name|alt|Bildunterschrift}).

Belege für die App-Aussagen (Stand 19.10.2026, App 1.8):
- Mitteilung um 9 Uhr nur bei tagesgenauem Datum: ReleaseNotificationPlan (OPT-316/317)
- Feuerwerk am Erscheinungstag: FEAT-224; Countdown-Widget: 0.3
- „Weitere Bände der Reihe“, Tipp öffnet „Buch hinzufügen“: FEAT-222/223, SeriesView
- Reihen bündeln: FEAT-245; Status „Abgebrochen“: FEAT-242; eigene Listen: FEAT-247/249
- Leih-Erinnerung 2 Tage vorher und am Tag: LoanNotifications.warnLeadDays
- Ausleihbeleg scannen: FEAT-202; Standort: FEAT-246
- ISBN-Scanner liest Barcode und gedruckte Nummer: FEAT-235
- Import aus anderen Apps: OPT-323; Export CSV/PDF; Backup-Datei: FEAT-237
- Preis: kostenlos bis 50 Bücher, Pro 3,99 € einmalig (Store, Presse-One-Pager)

Lesejahr (11.12.2026): nur index.html (Hero-Zeile, Abschnitt „Dein Lesejahr als Film“,
#filmdesigns) und die Seiten neu-in-1-*. Kein Satz zum Funktionsumfang des
Jahresrückblicks auf Android oder bei Google Play.

Die englische Fassung (12.12.2026) ist die statische Seite
en/guide/reading-year-review/index.html. Dieser Generator schreibt sie nicht.
Er setzt im deutschen Artikel nur die hreflang-Zeilen.

Die englische Fassung von „Bücher erfassen“ (20.12.2026) ist die statische
Seite en/guide/catalog-books/index.html. Dieser Generator schreibt sie nicht.
Er setzt im deutschen Artikel nur die hreflang-Zeilen.

Leseziel (13.12.2026): index.html (Heute-Tab mit Jahresziel, Spruch des Tages,
iPad-Karten, iPhone-Duo-Alt mit Lese-Challenge, Statistiken und Lesestreak,
jährliche Lese-Challenge mit eigenem Ziel, Kennzahlen des Rückblicks),
neu-in-1-2 (Abgebrochen zählt nicht für Statistik, Jahresziel, Lesestreak),
neu-in-1-6 (Heute und Statistik aufgeklappt zweispaltig), neu-in-1-10
(Meilenstein-Stempel), neu-in-1-11 (fünf Challenge-Stempel), neu-in-1-13
(erneutes Lesen zählt für Jahresziel, Jahresrückblick und Stempel),
neu-in-1-14 (Nachfrage beim erneuten Lesen, „Gelesen · 2×“, Durchgang auf Heute).
Kein Satz dazu, wie Jahresziel, Lese-Challenge oder Stempel unter Android
funktionieren. Der SuB-Artikel bleibt der Ort für den Stapel.

Bücher erfassen, Ausbau (15.12.2026): dateModified 2026-12-15, datePublished
bleibt 2026-10-19. Belege nur aus index.html, en/index.html, neu-in-1-*,
versionen/index.html, presse/index.html, support/index.html und
supportandroid/index.html. Die Website nennt 1.17 als aktuelle Version.
Keine Namen anderer Programme. Kein Satz zu Jahresrückblick, Jahresziel,
Lese-Challenge oder Stempeln.

Bücherei-Leihfristen, Ausbau (16.12.2026): dateModified 2026-12-16,
datePublished bleibt 2026-10-19. Belege nur aus index.html, en/index.html,
neu-in-1-*, versionen/index.html, presse/index.html, support/index.html und
supportandroid/index.html. Die Website nennt 1.17 als aktuelle Version.
Kein Satz zu Jahresrückblick, Jahresziel, Lese-Challenge oder Stempeln.
Auf Android nur, was supportandroid belegt. Keine Widgets: Startseite,
Support und Presse.

SuB abbauen, Ausbau (17.12.2026): dateModified 2026-12-17, datePublished
bleibt 2026-10-19. Belege nur aus index.html, neu-in-1-*, versionen/index.html,
presse/index.html, support/index.html, supportandroid/index.html und den
Ratgebern, vor allem leseziel. Die Website nennt 1.17 als aktuelle Version.
Schritte für iPhone und iPad; Live-Aktivität, Widgets und Apple Watch nur
dort, wo die Seiten sie so benennen. Auf Android nur, was supportandroid
nennt. Kein Satz, der Jahresrückblick, Jahresziel, Lese-Challenge oder
Stempel für Android behauptet. Sagt die Android-Seite dazu nichts, sagt
der Artikel das so.

Buchreihe Reihenfolge, Ausbau (18.12.2026): dateModified 2026-12-18,
datePublished bleibt 2026-10-19. Belege nur aus index.html, neu-in-1-*,
versionen/index.html, presse/index.html, support/index.html,
supportandroid/index.html und den Ratgebern. Die Website nennt 1.17 als
aktuelle Version. Schritte für iPhone und iPad; versionen/ und neu-in-*
beschreiben iPhone, iPad und Apple Watch. Auf Android nur, was
supportandroid nennt. Kein Satz, der Reihen-Spezialfunktionen,
Jahresrückblick, Jahresziel, Lese-Challenge, Stempel, Widgets oder die
Apple Watch für Android behauptet. Sagt die Android-Seite dazu nichts,
sagt der Artikel das so.

Neuerscheinungen, Ausbau (19.12.2026): dateModified 2026-12-19,
datePublished bleibt 2026-10-19. Belege nur aus index.html, neu-in-1-*,
versionen/index.html, presse/index.html, support/index.html,
supportandroid/index.html und den Ratgebern. Die Website nennt 1.17 als
aktuelle Version. Schritte für iPhone und iPad; versionen/ und neu-in-*
beschreiben iPhone, iPad und Apple Watch. Auf Android nur, was
supportandroid nennt. Kein Satz, der Widgets, Apple Watch, Feuerwerk,
„Bestellt“, Wunschliste teilen, Jahresrückblick, Jahresziel,
Lese-Challenge oder Stempel für Android behauptet. Sagt die
Android-Seite dazu nichts, sagt der Artikel das so.
"""
import datetime

PUBLISHED = datetime.date(2026, 10, 19)

ARTICLES = [
    {
        "slug": "neuerscheinungen-nicht-verpassen",
        "title": "Neuerscheinungen nicht verpassen: Wunschliste und Erscheinungstag | BookSafe",
        "description": "Neuerscheinungen nicht verpassen: Wunschliste mit Countdown, genauer Tag, Mitteilung am Erscheinungstag und Feuerwerk. Die Schritte gelten für iPhone und iPad.",
        "h1": "Neuerscheinungen nicht verpassen",
        "sub": "So behältst du Erscheinungstermine im Blick, ohne ständig nachzusehen.",
        "teaser": "Wunschliste, Countdown und eine Erinnerung am Tag selbst, und warum der genaue Tag zählt.",
        "modified": datetime.date(2026, 12, 19),
        "body": """
    <p class="lead">Der nächste Band ist angekündigt, aber bis er erscheint, vergehen Monate. Am Ende entdeckst du ihn zufällig in der Buchhandlung oder gar nicht. Mit einer Liste an einem Ort und dem genauen Tag lässt sich das vermeiden.</p>
    <p>Die Schritte unten beschreiben die App für iPhone und iPad. Die Beschreibungen der Versionen gelten für iPhone, iPad und Apple Watch. Was <a href="/supportandroid/">BookSafe für Android</a> zur Bibliothek und zu den Erscheinungs-Erinnerungen nennt, steht im Abschnitt „Auf Android“.</p>

    <h3>Woher du Termine bekommst</h3>
    <ul>
      <li><strong>Verlag und Buchhandel:</strong> Vorbestellbare Titel stehen dort meist schon Monate vorher, oft mit Datum.</li>
      <li><strong>Die Autorin oder der Autor selbst:</strong> Website, Newsletter und Social Media nennen den Tag oft früher und genauer.</li>
      <li><strong>Bibliothekskataloge:</strong> Angekündigte Bücher erscheinen dort früh, aber häufig nur mit Monat oder Jahr.</li>
    </ul>
    <p>Setz den Titel auf die Liste, sobald du ihn siehst, nicht erst in der Woche vor dem Erscheinen. Verlag und Katalog nennen oft zuerst nur den Monat. Den Tag trägst du nach, sobald er feststeht.</p>

    <h3>Angekündigte Titel auf die Wunschliste</h3>
    <p>Wichtig ist, dass alle Termine an einem Ort stehen. In BookSafe setzt du ein angekündigtes Buch auf die <strong>Wunschliste</strong>, per ISBN-Scan oder über die Titelsuche. Was du noch nicht in der Hand hast, bleibt dort. Wie ein Buch per ISBN oder von Hand in die App kommt, steht im Ratgeber <a href="../buecher-erfassen/">Eigene Bücher erfassen</a>. Unter „Weitere Angaben“ trägst du schon beim Anlegen das Erscheinungsdatum ein. Was du selbst einträgst, überschreibt die Automatik nicht.</p>
    <p>Findet sich zu einer ISBN nichts, geht es direkt zur Titelsuche. Die Trefferliste zeigt die Ausgaben einzeln, als gebundenes Buch, Taschenbuch, E-Book oder Hörbuch. So landet die Ausgabe auf der Liste, auf die du wartest. Doppelte Bücher erkennt BookSafe, bevor sie in der Bibliothek landen.</p>
    <p>Tippst du in den Statistiken oder im Buchdetail auf einen Autornamen, stöberst du durch seine Bücher. Eigene Bücher tragen ein goldenes Siegel, fremde landen nach Rückfrage direkt auf der Wunschliste. Einen angekündigten Folgeband setzt du ebenso auf die Liste. Wie die Bände in der richtigen Reihenfolge zusammenstehen, steht im Ratgeber <a href="../buchreihe-reihenfolge/">Buchreihen in der richtigen Reihenfolge lesen</a>. In der Reihe tragen Wunschlisten-Bände das lila „W“.</p>
    <p>Unter jedem Erscheinungsdatum steht die Sprache der Ausgabe. Welcher Titel die deutsche Übersetzung ist und welcher das Original, steht damit direkt in der Zeile. Auf dem iPad zeigen Bibliothek und Wunschliste im Querformat die Liste links und das gewählte Buch rechts.</p>

    <h3>Countdown, Kalender und Heute</h3>
    <p>Die Wunschliste zeigt bei jedem Buch, wie viele Tage es noch dauert. Der Erscheinungskalender zeigt die Cover an ihrem Tag. Der Heute-Tab nennt deine nächsten Termine, darunter Erscheinungen und Leih-Rückgaben. Auf dem iPad steht das zweispaltig, mit der Karte „Was ansteht“. Auf dem iPad gibt es außerdem einen großen Kalender.</p>
    {SHOT:de-wishlist|Wunschliste in BookSafe: anstehende Erscheinungen mit Countdown in Tagen|Wunschliste mit Countdown}
    <p>Auf iPhone und iPad zählt das Countdown-Widget „Nächste Veröffentlichung“ auf Home- und Sperrbildschirm die Tage bis zum nächsten Wunschbuch. Die kleinen Widgets stellen den Countdown neben ein größeres Cover, die mittleren folgen derselben Aufteilung. Im großen Widget passen fünf Bücher je Spalte.</p>
    <p>Was du noch nicht besitzt, bleibt auf der Wunschliste und füllt den Stapel im Regal nicht nebenbei. Den Stapel behandelst du im Ratgeber <a href="../sub-abbauen/">SuB abbauen</a>. Leihst du ein Buch, statt es zu kaufen, gilt die Rückgabe, dazu <a href="../buecherei-leihfristen/">Bücherei-Bücher rechtzeitig zurückgeben</a>.</p>

    <h3>Der genaue Tag macht den Unterschied</h3>
    <p>Kennt die Deutsche Nationalbibliothek von einem kommenden Buch nur den Erscheinungsmonat, übernimmt BookSafe den Monat statt nur des Jahres. Dein Buch zeigt also „Januar 2027“ statt „2027“. Jahresgenaue Termine werden als Jahr angezeigt und lassen sich antippen und präzisieren. Sobald der Katalog den genauen Tag kennt, schärfen sich Vorbesteller-Termine von allein nach.</p>
    <p>Countdown, Feuerwerk am Erscheinungstag und das Countdown-Widget erscheinen erst, wenn der genaue Tag bekannt ist. Im Buch tippst du dafür auf <strong>„Tag eintragen, dann erinnern wir dich“</strong>. Steht ein Buch mit Erscheinungsdatum auf der Wunschliste, meldet BookSafe sich am Erscheinungstag. Das gilt auch, wenn das Buch auf einem anderen Gerät auf die Liste kam oder sein genaues Datum erst später bekannt wurde. Die App plant die Meldungen bei jedem Start aus dem aktuellen Stand der Wunschliste neu. Erscheinen mehrere Bücher am selben Tag, bekommst du eine Meldung für alle. Benachrichtigungen erscheinen auch bei geöffneter App als Banner. Die Erscheinungs-Erinnerungen werden lokal auf deinem Gerät geplant.</p>
    <p>Ist ein Wunschlisten-Buch erschienen, feiert BookSafe beim nächsten App-Start mit großem Cover und einem kurzen Feuerwerk. Das Feuerwerk lässt sich abschalten.</p>

    <h3>Bestellt, gekauft oder ausgeliehen</h3>
    <p>Hast du ein Buch von deiner Wunschliste bestellt, trägst du im Buch den Liefertermin ein. Die Wunschliste zählt bis zur Lieferung herunter, Heute und der Kalender zeigen den Termin, und am Liefertag fragt BookSafe, ob das Buch angekommen ist. Mit <strong>„Ja, angekommen“</strong> wandert es in deine Bibliothek.</p>
    <p>Wunschliste, Besitz und Ausleihe sind getrennt. Nimmst du ein Buch von der Wunschliste, wählst du „Gekauft“ oder „Ausgeliehen“. So bleibt ein vorbestellter Titel nicht in der Bibliothek, bevor du ihn hast, und ein Leihbuch landet nicht unter den eigenen. Die Rückgabe steht im Ratgeber <a href="../buecherei-leihfristen/">Bücherei-Bücher rechtzeitig zurückgeben</a>.</p>

    <h3>Die Wunschliste teilen</h3>
    <p>Ein Knopf in der Wunschliste teilt die ganze Liste, sortiert nach Priorität, praktisch für Familie und Freunde. Du teilst sie als Story-Bild mit den Covern oder als Text mit allen Büchern. Bücher, die noch erscheinen, tragen ihr Erscheinungsdatum, besonders gewünschte einen Stern. Passt die Liste nicht auf ein Bild, steht zuletzt „+ N weitere“; der Text enthält immer alle Bücher. Eine eigene Liste teilst du auf dieselbe Weise.</p>

    <h3>Auf Android</h3>
    <p>Auf Android wird die Bibliothek nur auf dem Gerät gespeichert. Dazu gehören Bücher, Bewertungen, Notizen, Lesefortschritt und Lesesitzungen. Einen laufenden Sync zwischen Android und iPhone gibt es nicht. Ein Backup vom iPhone übernimmst du im Tab „Optionen“. Ist auf dem Smartphone die Android-Sicherung eingeschaltet, ist BookSafe darin enthalten. Über „Daten-Export“ sicherst du die Bücher als CSV oder PDF. In der Detailansicht bearbeitest du Cover, Titel, Beschreibung und die weiteren Felder.</p>
    <p><a href="/supportandroid/">BookSafe für Android</a> beschreibt als Mitteilungen die Erscheinungs-Erinnerungen. Sie werden lokal auf dem Gerät geplant. Damit sie nach einem Neustart erhalten bleiben, darf die App beim Gerätestart kurz laufen. Zu Widgets, zur Apple Watch, zum Feuerwerk, zu „Bestellt“, zum Teilen der Wunschliste, zum Jahresrückblick, zum Jahresziel, zur Lese-Challenge und zu Stempeln sagt die Seite nichts.</p>

    <h3>Kurz zusammengefasst</h3>
    <ul>
      <li>Angekündigte Bücher sofort auf die Wunschliste setzen, per ISBN oder Titelsuche, nicht erst kurz vorher.</li>
      <li>Unter dem Erscheinungsdatum steht die Sprache der Ausgabe. Kennt die Deutsche Nationalbibliothek nur den Monat, zeigt BookSafe den Monat statt nur des Jahres.</li>
      <li>Den genauen Tag trägst du über „Tag eintragen, dann erinnern wir dich“ ein. Countdown, Widget und Feuerwerk brauchen diesen Tag.</li>
      <li>Am Erscheinungstag kommt eine Mitteilung, auch als Banner. Mehrere Bücher desselben Tags stehen in einer Meldung.</li>
      <li>Heute und der Kalender zeigen die Termine. Auf iPhone und iPad zählt das Countdown-Widget auf Home- und Sperrbildschirm.</li>
      <li>Nach der Bestellung trägst du den Liefertermin ein. Mit „Ja, angekommen“ wandert das Buch in die Bibliothek. Sonst wählst du „Gekauft“ oder „Ausgeliehen“.</li>
      <li>Die Wunschliste teilst du als Story-Bild oder als Text. Folgebände stehen im Ratgeber <a href="../buchreihe-reihenfolge/">Buchreihen in der richtigen Reihenfolge lesen</a>.</li>
      <li>Auf Android bleibt die Bibliothek auf dem Gerät, ohne Sync mit dem iPhone. Die Erscheinungs-Erinnerungen plant das Gerät lokal. Zu Widgets, zur Apple Watch, zum Feuerwerk, zu „Bestellt“ und zum Teilen der Wunschliste sagt <a href="/supportandroid/">BookSafe für Android</a> nichts.</li>
    </ul>
""",
    },
    {
        "slug": "buchreihe-reihenfolge",
        "title": "Buchreihen in der richtigen Reihenfolge lesen | BookSafe",
        "description": "Buchreihen in der richtigen Reihenfolge lesen: Reihe und Band aus den Katalogen oder von Hand, „Band 8,5“, fehlende Bände, seit 1.9 eigenes Bild je Reihe.",
        "h1": "Buchreihen in der richtigen Reihenfolge lesen",
        "sub": "Welcher Band kommt als Nächstes, und welcher fehlt noch im Regal?",
        "teaser": "Bandnummern finden, fehlende Bände erkennen und lange Reihen im Überblick behalten.",
        "modified": datetime.date(2026, 12, 18),
        "body": """
    <p class="lead">Bei Reihen entscheidet die Reihenfolge, ob die Geschichte aufgeht. Gleichzeitig steht die Bandnummer oft nur klein auf dem Buchrücken oder gar nicht, und deutsche Ausgaben erscheinen manchmal in anderer Reihenfolge als die Originale.</p>
    <p>Die Schritte unten beschreiben die App für iPhone und iPad. Die Beschreibungen der Versionen gelten für iPhone, iPad und Apple Watch. Was <a href="/supportandroid/">BookSafe für Android</a> zur Bibliothek und zu den Mitteilungen nennt, steht im Abschnitt „Auf Android“.</p>

    <h3>Wo die Bandnummer steht</h3>
    <ul>
      <li><strong>Im Buch:</strong> Titelei oder Klappentext nennen oft „Band 3“ oder „Der dritte Fall“.</li>
      <li><strong>Beim Verlag:</strong> Reihenseiten listen die Bände meist vollständig und in Reihenfolge.</li>
      <li><strong>In Bibliothekskatalogen:</strong> Dort sind Reihe und Bandnummer als eigene Angabe erfasst, auch für ältere Bücher.</li>
    </ul>
    <p>Achtung bei Übersetzungen: Manchmal erscheint ein Band auf Deutsch später oder wird ganz ausgelassen. Im Zweifel gilt die Reihenfolge der deutschen Ausgabe, wenn du auf Deutsch liest.</p>

    <h3>Reihe und Band beim Erfassen</h3>
    <p>BookSafe erkennt Buchreihen und Bandnummern aus mehreren Bibliothekskatalogen, darunter die Deutsche Nationalbibliothek. Wie ein Buch in die Bibliothek kommt, per ISBN oder von Hand, steht im Ratgeber <a href="../buecher-erfassen/">Eigene Bücher erfassen</a>. Suchst du in „Buch hinzufügen“ nach einem Reihennamen, findet die Titelsuche die deutschen Bände, auch wenn sie eigene Episodentitel tragen.</p>
    <p>Eine Katalogangabe wie „Robert Langdon ; 1“ wird als Reihe mit Band erkannt. Gesamtausgaben erkennt BookSafe auch dann, wenn die Reihe in deiner Bibliothek anders geschrieben ist. Trägt die gedruckte Ausgabe keine Reihen-Angabe, übernimmt BookSafe sie von der E-Book- oder Hörbuch-Ausgabe, inklusive Bandnummer.</p>
    <p>Kennst du die Nummer selbst, trägst du sie ein. Beim Anlegen stehen unter „Reihe“ der Band und „Bände gesamt“. „Bände gesamt“ änderst du auch im Reihen-Blatt des Buchdetails. Was du selbst einträgst, überschreibt die Automatik nicht. Sonderbände mit halber Bandnummer, Zwischenbände wie „Band 8,5“, werden beim Scannen erkannt, als „8,5 von 9“ angezeigt, sauber einsortiert und lassen sich von Hand eingeben.</p>
    <p>Eine Sammelbox wird als Box angelegt statt als Band 1. Spin-offs landen in ihrer eigenen Reihe. „Daten bereinigen“ in den Einstellungen korrigiert die Reihe bereits gespeicherter Bücher. Die falsche Ausgabe, etwa das E-Book statt des Taschenbuchs, tauschst du unter „Weitere Aktionen → Ausgabe wechseln“. Das geht bei Büchern einer Reihe. Was erhalten bleibt, steht im Ratgeber <a href="../buecher-erfassen/">Eigene Bücher erfassen</a>.</p>

    <h3>Die Reihe als ein Eintrag</h3>
    <p>Unter <strong>Einstellungen → Darstellung → „Reihen bündeln“</strong> steht jede Reihe ab zwei Büchern als ein Eintrag in der Bibliothek, mit Cover und der Zahl der Bücher, in der Liste und im Raster. Ein Tipp öffnet die Reihe mit allen Bänden. In der Suche siehst du weiterhin die einzelnen Bücher. Der Schalter ist zu Beginn aus und ändert an der Bibliothek selbst nichts.</p>
    <p>Ein Tipp auf „Reihe“ öffnet die Reihenansicht, auch aus „Heute“ oder der Statistik. Dort öffnet ein Tipp auf einen Band das Buch.</p>
    {SHOT:de-detail|Buchdetail in BookSafe mit Reiheninformation|Buchdetail mit Reihe und Band}

    <h3>Fehlende Bände und die Wunschliste</h3>
    <p>Unter <strong>„Weitere Bände der Reihe“</strong> siehst du, welche Bände du noch nicht hast. Die Anzeige zeigt nur Ausgaben in der Sprache deines Geräts, mit der richtigen Bandnummer und dem passenden Cover je Band. Einen fehlenden Band fügst du mit einem Tipp hinzu. Im Reihenscreen wählst du je Band die Ausgabe: gebunden, Taschenbuch, E-Book oder Hörbuch, jede mit eigenem Cover. „Weitere Bände suchen“ findet weitere Bände. Ein hinzugefügter Band verschwindet aus den Vorschlägen und übernimmt Reihe und Bandnummer.</p>
    <p>In der Reihe trennt die Kopfzeile deinen Bestand von der Wunschliste. Bände auf der Wunschliste tragen das lila „W“. Einen angekündigten Folgeband setzt du auf die Wunschliste, per ISBN-Scan oder über die Titelsuche. Was du noch nicht in der Hand hast, bleibt dort. Unter jedem Erscheinungsdatum steht die Sprache der Ausgabe, also ob es die deutsche Übersetzung oder das Original ist.</p>
    <p>Kennt die Deutsche Nationalbibliothek nur den Erscheinungsmonat, zeigt BookSafe den Monat statt nur des Jahres, etwa „Januar 2027“ statt „2027“. Countdown und das Feuerwerk am Erscheinungstag gibt es erst, wenn der genaue Tag bekannt ist. Dafür tippst du im Buch auf „Tag eintragen, dann erinnern wir dich“. Wie du den Termin auf der Wunschliste festhältst, steht im Ratgeber <a href="../neuerscheinungen-nicht-verpassen/">Neuerscheinungen nicht verpassen</a>. Nimmst du das Buch von der Wunschliste, wählst du „Gekauft“ oder „Ausgeliehen“.</p>
    <p>Hast du einen Band bestellt, trägst du im Buch den Liefertermin ein. Die Wunschliste zählt bis zur Lieferung herunter, „Heute“ und der Kalender zeigen den Termin, und am Liefertag fragt BookSafe, ob das Buch angekommen ist. Mit „Ja, angekommen“ wandert es in die Bibliothek.</p>

    <h3>Ungelesene Reihen und Leihbücher</h3>
    <p>Liegt eine Reihe ungelesen im Regal, kommt es auf die Folge. Den Band, den du gerade liest, setzt du auf „Am Lesen“, ein Hörbuch auf „Am Hören“. Die späteren Bände lässt du auf „Ungelesen“, bis du sie liest. Den Stapel behandelst du im Ratgeber <a href="../sub-abbauen/">SuB abbauen</a>.</p>
    <p>Leihst du mehrere Bände, bleiben Rückgabe und Lesefolge zwei Dinge. Den Besitz stellst du auf „Ausgeliehen“ und trägst das Rückgabedatum ein. Sortierst du nach Status, steht das ungelesene Leihbuch mit dem nächsten Rückgabedatum oben. Du liest nach der Bandnummer weiter, auch wenn ein späterer Band früher zurückmuss. Die Rückgabe steht im Ratgeber <a href="../buecherei-leihfristen/">Bücherei-Bücher rechtzeitig zurückgeben</a>.</p>

    <h3>Ein eigenes Bild je Reihe</h3>
    <p>Seit BookSafe 1.9 kann die Kachel einer gebündelten Reihe ein eigenes <strong>Reihenbild</strong> zeigen, statt des Farbverlaufs. Halte die Reihen-Kachel gedrückt oder öffne das Menü in der Reihe. Du wählst ein Foto aus deiner Fotobibliothek, fotografierst ein Bild oder nimmst das Cover eines Bandes. Der Reihenname steht weiter gut lesbar darüber. Das Reihenbild gilt auf dem jeweiligen Gerät und reist im Bibliotheks-Backup mit.</p>

    <h3>Auf Android</h3>
    <p>Auf Android wird die Bibliothek nur auf dem Gerät gespeichert. Dazu gehören Bücher, Bewertungen, Notizen, Lesefortschritt und Lesesitzungen. Einen laufenden Sync zwischen Android und iPhone gibt es nicht. Ein Backup vom iPhone übernimmst du im Tab „Optionen“. Ist auf dem Smartphone die Android-Sicherung eingeschaltet, ist BookSafe darin enthalten. Über „Daten-Export“ sicherst du die Bücher als CSV oder PDF. In der Detailansicht bearbeitest du Cover, Titel, Beschreibung und die weiteren Felder.</p>
    <p><a href="/supportandroid/">BookSafe für Android</a> beschreibt als Mitteilungen die Erscheinungs-Erinnerungen. Sie werden lokal auf dem Gerät geplant. Damit sie nach einem Neustart erhalten bleiben, darf die App beim Gerätestart kurz laufen. Zu „Reihen bündeln“, zu „Weitere Bände der Reihe“, zu Sonderbänden wie „Band 8,5“, zum Reihenbild, zu „Bestellt“ und zum Feuerwerk sagt die Seite nichts. Zu Widgets, zur Apple Watch, zum Jahresrückblick, zum Jahresziel, zur Lese-Challenge und zu Stempeln ebenfalls nicht.</p>

    <h3>Kurz zusammengefasst</h3>
    <ul>
      <li>Reihe und Band kommen aus den Katalogen oder von Hand. „Band 8,5“ wird als „8,5 von 9“ angezeigt.</li>
      <li>„Reihen bündeln“ macht aus jeder Reihe ab zwei Büchern einen Eintrag. Ein Tipp öffnet die Bände.</li>
      <li>Unter „Weitere Bände der Reihe“ siehst du die Lücken und fügst einen Band in der gewünschten Ausgabe hinzu. Wunschlisten-Bände tragen das lila „W“.</li>
      <li>Angekündigte Folgebände setzt du auf die Wunschliste. Den genauen Tag trägst du selbst ein, dazu <a href="../neuerscheinungen-nicht-verpassen/">Neuerscheinungen nicht verpassen</a>.</li>
      <li>Ungelesene Bände bleiben „Ungelesen“, dazu <a href="../sub-abbauen/">SuB abbauen</a>. Leihfristen stehen im Ratgeber <a href="../buecherei-leihfristen/">Bücherei-Bücher rechtzeitig zurückgeben</a>.</li>
      <li>Seit 1.9 hat eine gebündelte Reihe auf Wunsch ein eigenes Bild. Es gilt auf dem Gerät und reist im Bibliotheks-Backup mit.</li>
      <li>Auf Android bleibt die Bibliothek auf dem Gerät, ohne Sync mit dem iPhone. Zu den Reihen-Funktionen dieser Seite, zu Widgets, zur Apple Watch, zum Jahresrückblick, zum Jahresziel, zur Lese-Challenge und zu Stempeln sagt <a href="/supportandroid/">BookSafe für Android</a> nichts.</li>
    </ul>
""",
    },
    {
        "slug": "sub-abbauen",
        "title": "SuB abbauen: den Stapel ungelesener Bücher kleiner machen | BookSafe",
        "description": "SuB abbauen: Status „Ungelesen“ und „Am Lesen“, eigene Listen statt des Stapels, Lesesitzungen auf iPhone und iPad, „Abgebrochen“ zählt nicht als gelesen.",
        "h1": "SuB abbauen: Tipps für den Stapel ungelesener Bücher",
        "sub": "Wenn der Stapel schneller wächst, als du liest.",
        "teaser": "Überblick verschaffen, bewusst auswählen, ein Jahresziel setzen und auch mal abbrechen.",
        "modified": datetime.date(2026, 12, 17),
        "body": """
    <p class="lead">SuB steht für „Stapel ungelesener Bücher“. Fast jede Leserin und jeder Leser hat einen, und meist wächst er schneller, als er schrumpft. Das ist kein Problem, solange er Freude macht und kein schlechtes Gewissen.</p>
    <p>Die Schritte unten beschreiben die App für iPhone und iPad. Widgets für Home- und Sperrbildschirm gibt es auf iPhone und iPad. Eine laufende Lesesitzung erscheint dort als Live-Aktivität. Auf der Apple Watch startest du sie aus der Am-Lesen-Liste. Auf Android bleibt die Bibliothek auf dem Gerät. Einen laufenden Sync zwischen Android und iPhone gibt es nicht. Was die Android-Seite zu Sitzungen und Mitteilungen nennt, steht im Abschnitt „Auf Android“ und auf der Seite <a href="/supportandroid/">BookSafe für Android</a>.</p>

    <h3>Den Stapel erst sichtbar machen</h3>
    <p>Trag die Bücher ein, die ungelesen bei dir liegen, und setz den Status auf <strong>„Ungelesen“</strong>. Wie ein Buch in die Bibliothek kommt, per ISBN oder von Hand, steht im Ratgeber <a href="../buecher-erfassen/">Eigene Bücher erfassen</a>. Fängst du eines an, steht es auf <strong>„Am Lesen“</strong>. Hörbücher stehen auf <strong>„Am Hören“</strong> statt auf „Am Lesen“. Ein zu Ende gelesenes Buch ist <strong>„Gelesen“</strong>.</p>
    <p>Im Buchdetail siehst du, seit wie vielen Tagen ein Buch auf dem SuB liegt. Gezählt wird der Tag, an dem du es in BookSafe aufgenommen hast. Sortierst du die Bibliothek nach Status, stehen ungelesene Leihbücher zuerst, das mit dem nächsten Rückgabedatum ganz oben. Leihbücher gehören zum Stapel, nur mit einem Datum daran. Die Rückgabe steht im Ratgeber <a href="../buecherei-leihfristen/">Bücherei-Bücher rechtzeitig zurückgeben</a>. Filter und Sortierung von Bibliothek und Wunschliste bleiben beim Neustart erhalten.</p>

    <h3>Eine kleine Liste statt des ganzen Regals</h3>
    <p>Die nächste Lektüre kommt aus einer kurzen Auswahl, etwa „Herbstbücher“ oder „Urlaub 2027“. In BookSafe ordnest du Bücher selbst benannten Listen zu. Ein Buch darf in mehreren Listen stehen. Im Buchdetail heißt die Sektion <strong>„Standort &amp; eigene Listen“</strong>. Ein Tipp auf „Listen“ öffnet die Auswahl zum Abhaken, dort legst du auch neue Listen an. Dasselbe geht schon beim Hinzufügen eines Buchs.</p>
    <p>Unter <strong>„Sortieren &amp; Filtern“</strong> filtert der Block „Filter nach eigenen Listen“ die Bibliothek auf eine Liste, mit der Zahl der Bücher. Die Suche findet Bücher auch über ihre Listen. Neben Liste und Kacheln gibt es die Ansicht „Eigene Listen“. Sie zeigt jede Liste als Karussell mit Covern und der Zahl der Bücher. Mehrere Bücher ordnest du auf einmal einer Liste zu.</p>
    {SHOT:de-lists|Ansicht „Eigene Listen“ mit Cover-Karussells je Liste|Eigene Listen}

    <h3>Ein Buch anfangen und den Stand halten</h3>
    <p>Such dir aus der kurzen Liste ein Buch und setz es auf „Am Lesen“. Eine laufende Lesesitzung bleibt erhalten, auch wenn du die App schließt. Ein Streifen in „Heute“ und im Buchdetail bringt dich mit einem Tipp zurück.</p>
    <p>Die Sitzung läuft mit dem Lesetimer. Als Live-Aktivität steht sie auf dem Sperrbildschirm und in der Dynamic Island, mit Cover, Titel, Startseite und der laufenden Lesezeit. Pausieren und Fortsetzen geht dort, ohne die App zu öffnen. Läuft die Sitzung auch auf der Apple Watch, zieht die Uhr mit. Mit <strong>„Beenden“</strong> öffnet BookSafe nach dem Entsperren die Eingabe der Endseite. Bei einem E-Book trägst du den Stand in Prozent ein. Beim Nachtragen reichen die gelesenen Seiten, eine Dauer musst du nicht angeben.</p>
    <p>Im Buchdetail siehst du, bis zu welcher Seite eine Sitzung ging. Änderst du die Seitenzahl nach, verschiebt sich der Lesestand um die Differenz.</p>
    <p>Auf der Apple Watch tippst du ein Buch in der Am-Lesen-Liste an, und die Lesesitzung läuft, auch ohne iPhone in Reichweite. Die Uhr gleicht die Sitzung später mit dem iPhone ab. Die Endseite stellst du über die Krone ein. Fortschritt und Lesezeit landen in der Statistik.</p>

    <h3>Das Leseziel ist eine andere Zahl</h3>
    <p>Die Lese-Challenge auf dem Heute-Bildschirm ist jährlich und hat ein eigenes Ziel. Du setzt dir die Zahl selbst. Maßstab sind die Bücher, die du zu Ende liest. Sie zeigt, wie viele Bücher du dieses Jahr gelesen hast und ob du im Plan liegst. Der Stapel, der noch wartet, ist eine andere Zahl. Was für das Ziel zählt und welche Stempel dazugehören, steht im Ratgeber <a href="../leseziel/">Leseziel fürs neue Jahr</a>. Dort ist auch der SuB-Retter erklärt, für ein Buch, das mindestens ein Jahr ungelesen lag.</p>

    <h3>Abbrechen und den nächsten Griff wählen</h3>
    <p>Ein Buch, das nicht zündet, muss nicht zu Ende gelesen werden. Markiere es als <strong>„Abgebrochen“</strong>. Es verschwindet aus „Am Lesen“ und zählt nicht als gelesen: nicht in der Statistik, nicht im Jahresziel und nicht im Lesestreak. In der Übersicht der Statistiken bekommt es eine eigene Zeile, getrennt von „Gelesen“.</p>
    <p>Beendest du ein Buch, hältst du den Eindruck fest: bis zu drei Stimmungen, von spannend über gemütlich bis herzzerreißend, Punkte für Figuren, Handlung und Schreibstil, und ob du es wieder lesen würdest. Der Eindruck steht im Buchdetail. Die Bibliothek filtert nach Stimmung und nach „Wieder lesen“. Daran siehst du, wonach du als Nächstes aus dem Stapel greifen magst.</p>
    <p>Setzt du ein gelesenes oder gehörtes Buch wieder auf „Am Lesen“ oder „Ungelesen“, fragt BookSafe, ob du es erneut liest oder hörst. Die erste Lesung bleibt erhalten und zählt weiter.</p>

    <h3>Den Stapel nicht nebenbei auffüllen</h3>
    <p>Was du noch nicht in der Hand hast, bleibt auf der Wunschliste. Doppelte Bücher erkennt BookSafe, bevor sie in der Bibliothek landen. Wie du angekündigte Titel dort sammelst, steht im Ratgeber <a href="../neuerscheinungen-nicht-verpassen/">Neuerscheinungen nicht verpassen</a>.</p>
    <p>Liegt eine Reihe ungelesen im Regal, kommt es auf die Folge an. Unter „Weitere Bände der Reihe“ siehst du, welche Bände du noch nicht hast. Band und Reihenfolge stehen im Ratgeber <a href="../buchreihe-reihenfolge/">Buchreihen in der richtigen Reihenfolge lesen</a>. Das Buch, das am längsten ungelesen liegt, zeigt der Film im Jahresrückblick. Wie der Rückblick aufgebaut ist, steht im Ratgeber <a href="../lesejahr-rueckblick/">Dein Lesejahr zurückblicken</a>.</p>

    <h3>Auf Android</h3>
    <p>Auf Android wird die Bibliothek nur auf dem Gerät gespeichert. Dazu gehören Bücher, Bewertungen, Notizen, Lesefortschritt und Lesesitzungen. Einen laufenden Sync zwischen Android und iPhone gibt es nicht. Ein Backup vom iPhone übernimmst du im Tab „Optionen“. Ist auf dem Smartphone die Android-Sicherung eingeschaltet, ist BookSafe darin enthalten. Über „Daten-Export“ sicherst du die Bücher als CSV oder PDF. In der Detailansicht bearbeitest du Cover, Titel, Beschreibung und die weiteren Felder.</p>
    <p><a href="/supportandroid/">BookSafe für Android</a> beschreibt als Mitteilungen die Erscheinungs-Erinnerungen. Sie werden lokal auf dem Gerät geplant. Damit sie nach einem Neustart erhalten bleiben, darf die App beim Gerätestart kurz laufen. Zu Widgets, zur Apple Watch und zu einer laufenden Lesesitzung in der Benachrichtigungsleiste sagt die Seite nichts. Zur Lese-Challenge, zum Jahresziel und zu Stempeln ebenfalls nicht.</p>

    <h3>Kurz zusammengefasst</h3>
    <ul>
      <li>Status „Ungelesen“ für den Stapel, „Am Lesen“, wenn du anfängst. Im Buchdetail siehst du, seit wie vielen Tagen ein Buch auf dem SuB liegt.</li>
      <li>Eine eigene Liste wie „Herbstbücher“ oder „Urlaub 2027“ ist die Auswahl. „Filter nach eigenen Listen“ zeigt die Zahl der Bücher.</li>
      <li>Die Lesesitzung bleibt, wenn du die App schließt. Als Live-Aktivität steht sie auf dem Sperrbildschirm, auf der Apple Watch startet sie aus der Am-Lesen-Liste.</li>
      <li>Die Lese-Challenge zählt beendete Bücher. Einzelheiten stehen im Ratgeber <a href="../leseziel/">Leseziel fürs neue Jahr</a>.</li>
      <li>„Abgebrochen“ nimmt das Buch aus „Am Lesen“ und zählt es nicht als gelesen.</li>
      <li>Was du noch nicht hast, bleibt auf der Wunschliste. Doppelte Bücher erkennt BookSafe, bevor sie in der Bibliothek landen.</li>
      <li>Auf Android bleibt die Bibliothek auf dem Gerät, ohne Sync mit dem iPhone. Zu Widgets, zur Apple Watch, zu einer Sitzung in der Benachrichtigungsleiste, zur Lese-Challenge, zum Jahresziel und zu Stempeln sagt <a href="/supportandroid/">BookSafe für Android</a> nichts.</li>
    </ul>
""",
    },
    {
        "slug": "buecherei-leihfristen",
        "title": "Bücherei-Leihfrist: Erinnerung vor der Rückgabe | BookSafe",
        "description": "Bücherei-Leihfrist im Blick: Besitz „Ausgeliehen“, Rückgabedatum, Hinweis in der Bibliothek, Mitteilung zwei Tage vorher und am Tag, Scan des Ausleihbelegs.",
        "h1": "Bücherei-Bücher rechtzeitig zurückgeben",
        "sub": "Leihfristen im Blick, ohne Mahngebühren.",
        "teaser": "Rückgabetage festhalten, rechtzeitig erinnert werden und den Ausleihbeleg als Abkürzung nutzen.",
        "modified": datetime.date(2026, 12, 16),
        "body": """
    <p class="lead">Die Bücherei ist die günstigste Art, viel zu lesen. Nur die Rückgabetage gehen im Alltag leicht unter, besonders wenn mehrere Bücher mit verschiedenen Fristen zu Hause liegen.</p>
    <p>Die Schritte unten beschreiben die App für iPhone und iPad. Auf Android bleibt die Bibliothek auf dem Gerät, ohne laufenden Abgleich mit dem iPhone. Was dort zu Mitteilungen und Scanner gilt, steht im Abschnitt „Auf Android“ und auf der Seite <a href="/supportandroid/">BookSafe für Android</a>.</p>

    <h3>Was hilft</h3>
    <ul>
      <li><strong>Den Ausleihbeleg aufheben:</strong> Er nennt alle Bücher mit ihren Fristen.</li>
      <li><strong>Das Online-Konto der Bücherei:</strong> Dort lässt sich meist auch verlängern, wenn das Buch nicht vorgemerkt ist.</li>
      <li><strong>Eine Erinnerung vor dem Tag,</strong> nicht erst am Tag selbst. Dann bleibt Zeit zum Verlängern oder Zurückbringen.</li>
    </ul>

    <h3>Leihen in BookSafe</h3>
    <p>In BookSafe stellst du bei einem Buch den Besitz auf „Ausgeliehen“, trägst ein, von wo es kommt, zum Beispiel „Stadtbücherei“, und gibst das Rückgabedatum an. Die Bibliothek zeigt dann bei jedem Buch, wie viele Tage bis zur Rückgabe bleiben, und markiert überfällige Bücher.</p>
    <p>Büchereibücher lassen sich als ausgeliehen markieren, und ein Countdown erinnert rechtzeitig an die Rückgabe. Das Buch muss dafür in der Bibliothek stehen. Wie es hineinkommt, per ISBN oder von Hand, steht im Ratgeber <a href="../buecher-erfassen/">Eigene Bücher erfassen</a>.</p>
    <p>In der Bibliothek schaltet der Besitz-Chip mit einem Tipp zwischen Alle, Eigentum und Ausgeliehen. Steht er auf Ausgeliehen, siehst du nur die Bücher, die zurückmüssen, nicht das eigene Regal dazwischen.</p>
    <p>Wunschliste, Besitz und Ausleihe sind getrennt. Nimmst du ein Buch von der Wunschliste, wählst du „Gekauft“ oder „Ausgeliehen“. Was du noch nicht in der Hand hast, bleibt auf der Wunschliste. Wie du angekündigte Titel dort sammelst, steht im Ratgeber <a href="../neuerscheinungen-nicht-verpassen/">Neuerscheinungen nicht verpassen</a>.</p>
    <p>Sortierst du die Bibliothek nach Status, stehen ungelesene Leihbücher zuerst, das mit dem nächsten Rückgabedatum ganz oben. Die Leihliste zeigt den Lesestatus direkt in der Zeile und ordnet gleiche Status nach Fälligkeit. So liegt das Buch, das als Nächstes zurückmuss, nicht unter den eigenen.</p>
    <p>Der Heute-Tab zeigt deine nächsten Termine, darunter Erscheinungen und Leih-Rückgaben. Auf dem iPad steht das zweispaltig, mit der Karte „Was ansteht“.</p>
    <p>Ungelesene Leihbücher gehören zum Stapel, nur mit einem Datum daran. Den übrigen Stapel behandelst du im Ratgeber <a href="../sub-abbauen/">SuB abbauen</a>. Leihst du mehrere Bände einer Reihe, kommt es auf die Folge an, dazu <a href="../buchreihe-reihenfolge/">Buchreihen in der richtigen Reihenfolge lesen</a>.</p>
    <p>Auf iPhone und iPad gibt es ein Ausleih-Widget. Es trägt die Farbwelt des Covers. Das extragroße iPad-Widget zeigt 8 Bücher.</p>
    <p>Zwei Tage vor der Rückgabe und am Rückgabetag selbst kommt eine Mitteilung. Sind mehrere Bücher am selben Tag fällig, fasst BookSafe sie in einer Mitteilung zusammen. Benachrichtigungen erscheinen auch bei geöffneter App als Banner.</p>
    {SHOT:de-library|Bibliothek in BookSafe mit Leih-Hinweisen wie „Rückgabe in 5 Tagen“ und „2 Tage überfällig“|Leihfristen in der Bibliothek}

    <h3>Die Abkürzung: den Beleg scannen</h3>
    <p>Statt jede Frist einzutippen, scannst du den gedruckten Ausleihbeleg. Du fotografierst ihn, und BookSafe markiert die Bücher als ausgeliehen samt Rückgabefrist. BookSafe liest die Titel und Fristen, ordnet sie deinen Büchern zu und fragt nach, wo es unsicher ist. Nach einer Verlängerung reicht ein neuer Scan des neuen Belegs.</p>
    <p>Der Beleg bleibt die Quelle, auch nachdem die Daten in der App stehen. Hat die Bücherei verlängert, trägt der neue Zettel das neue Datum. Ein Scan dieses Zettels übernimmt die neue Frist. Wo es unsicher ist, fragt BookSafe nach.</p>

    <h3>Die Frist mitnehmen</h3>
    <p>Auf iPhone und iPad gleicht sich die Bibliothek über deine private iCloud ab, wenn du auf beiden Geräten mit derselben Apple-ID angemeldet bist und iCloud für BookSafe aktiviert ist. Die Bücher, die du als ausgeliehen markiert hast, gehen dabei mit. Den Status siehst du in den Einstellungen der App. Abschalten kannst du den Abgleich in den iOS-Einstellungen. Die App funktioniert auch ohne iCloud und offline. iCloud gibt es nur auf iPhone und iPad. Das Nähere steht unter <a href="/support/">Support</a>.</p>
    <p>Auf iPhone und iPad übernimmt eine CSV beim Import je Buch auch die Leihe. Der CSV-Export nimmt die Leihe mit, zusammen mit Eindruck, eigenen Listen und Standort. Wie Import und Export gehen, steht im Ratgeber <a href="../buecher-erfassen/">Eigene Bücher erfassen</a>.</p>

    <h3>Auf Android</h3>
    <p>Auf Android gibt es keine Widgets und keine Uhr, und die Bibliothek bleibt auf dem Gerät. Einen laufenden Sync mit dem iPhone gibt es nicht. Ein Backup vom iPhone übernimmst du im Tab „Optionen“. Ist auf dem Smartphone die Android-Sicherung eingeschaltet, ist BookSafe darin enthalten. Über „Daten-Export“ sicherst du die Bücher als CSV oder PDF.</p>
    <p><a href="/supportandroid/">BookSafe für Android</a> beschreibt als Mitteilungen die Erscheinungs-Erinnerungen. Sie werden lokal auf dem Gerät geplant. Damit sie nach einem Neustart erhalten bleiben, darf die App beim Gerätestart kurz laufen. Zur Mitteilung zwei Tage vor der Rückgabe oder am Rückgabetag sagt die Seite nichts, zum Scan des Ausleihbelegs auch nicht.</p>

    <h3>Kurz zusammengefasst</h3>
    <ul>
      <li>Heb den Ausleihbeleg auf und schau ins Online-Konto, wenn du verlängern willst und das Buch nicht vorgemerkt ist.</li>
      <li>Stell den Besitz auf „Ausgeliehen“, trag die Bücherei und das Rückgabedatum ein. Der Besitz-Chip filtert auf Ausgeliehen.</li>
      <li>Die Bibliothek zeigt die restlichen Tage und markiert Überfälliges. Nach Status sortiert steht das nächste ungelesene Leihbuch oben.</li>
      <li>Zwei Tage vorher und am Tag kommt eine Mitteilung, mehrere Bücher desselben Tags in einer. Heute zeigt die Leih-Rückgabe unter den nächsten Terminen.</li>
      <li>Das Ausleih-Widget gibt es auf iPhone und iPad. Das extragroße iPad-Widget zeigt 8 Bücher.</li>
      <li>Den gedruckten Beleg fotografierst du, statt jede Frist zu tippen. Nach dem Verlängern scannst du den neuen Beleg.</li>
      <li>Auf Android bleibt die Bibliothek auf dem Gerät, ohne Sync mit dem iPhone. <a href="/supportandroid/">BookSafe für Android</a> beschreibt als Mitteilungen die Erscheinungs-Erinnerungen. Zur Mitteilung vor der Rückgabe und zum Scan des Ausleihbelegs sagt die Seite nichts.</li>
    </ul>
""",
    },
    {
        "slug": "buecher-erfassen",
        "title": "Bücher per ISBN scannen: die eigene Bibliothek erfassen | BookSafe",
        "description": "Bücher per ISBN scannen: Barcode oder gedruckte Nummer, Titelsuche, Standort im Regal, CSV-Import mit Bewertung und Notizen, Export als CSV oder PDF.",
        "h1": "Eigene Bücher erfassen: die Bibliothek per ISBN-Scan",
        "sub": "Vom Regal in die App, ein Buch nach dem anderen oder alle auf einmal.",
        "teaser": "ISBN scannen, Standort festhalten, bestehende Listen übernehmen und die Daten sichern.",
        "modified": datetime.date(2026, 12, 15),
        "body": """
    <p class="lead">Eine eigene Bücherliste lohnt sich: Du kaufst nichts doppelt, findest Bücher im Regal wieder, und sie erinnert dich, welche Bücher aus der Bücherei zurückmüssen.</p>
    <p>Die Schritte unten beschreiben die App für iPhone und iPad. Auf Android tippst du auf das „+“ und scannst den ISBN-Barcode — Titel, Autor, Cover und Beschreibung werden geladen — oder du legst das Buch von Hand an. Cover, Titel, Beschreibung und alle weiteren Felder bearbeitest du in der Detailansicht. Was dort anders ist, steht im Abschnitt „Die eigenen Daten sichern“ und auf der Seite <a href="/supportandroid/">BookSafe für Android</a>.</p>

    <h3>Die ISBN ist der Schlüssel</h3>
    <p>Die ISBN steht als Strichcode auf der Rückseite. In „Buch hinzufügen“ stehen die ISBN-Eingabe und der Scanner ganz oben, der Rest füllt sich automatisch. Du tippst auf das „+“ und hältst die Kamera auf den Code. Titel, Autor, Cover und Beschreibung werden automatisch geladen. Verlag, Genre und Erscheinungsdatum kommen aus mehreren Buchdatenbanken dazu.</p>
    <p>Ist der Strichcode beschädigt, überklebt oder gar nicht vorhanden, liest der Scanner in demselben Durchgang die gedruckte ISBN auf dem Umschlag oder im Impressum. Eine erkannte Zahl wird nur übernommen, wenn ihre Prüfziffer stimmt. Stehen mehrere mögliche Nummern auf der Seite, fragt der Scanner nach, statt zu raten.</p>
    <p>Doppelte Bücher erkennt BookSafe, bevor sie in der Bibliothek landen. Findet sich zu einer ISBN nichts, geht es direkt zur Titelsuche. Englischsprachige ISBNs sucht die App in weiteren Katalogen.</p>
    <p>Die Deutsche Nationalbibliothek gehört zu diesen Katalogen. Ist ihr Katalog gestört, weicht BookSafe auf ein zweites Datenformat aus. Antwortet die Bibliothek gar nicht, sagt die App das, statt zu melden, das Buch stehe in keinem Katalog. Beim Hinzufügen per ISBN und bei „Buchdaten erneut suchen“ sagt sie ebenfalls Bescheid, wenn gerade keine Antwort kommt. Die Titel- und Autorensuche zeigt einen Hinweis statt „Keine Treffer“, auch wenn nur englische Ausgaben gefunden wurden und deutsche fehlen können. Deutsche Ausgaben britischer Verlage werden per ISBN gefunden.</p>
    {SHOT:de-library|Bibliothek in BookSafe mit Covern, Autoren und Lesestatus|Die Bibliothek}

    <h3>Wenn die Nummer nicht reicht</h3>
    <p>Ältere Bücher ohne ISBN findest du über die Titelsuche. In „Buch hinzufügen“ tippst du auf die Lupe. Die Trefferliste zeigt die Ausgaben einzeln, als gebundenes Buch, Taschenbuch, E-Book oder Hörbuch, mit Jahr und Ausführung. Die Lupe neben dem Autor-Feld findet die Bücher dieses Autors und übernimmt den gewählten Treffer mit allen Daten. Suchst du nach einem Reihennamen, findet BookSafe die deutschen Bände, auch wenn sie eigene Episodentitel tragen.</p>
    <p>Du kannst ein Buch auch von Hand anlegen. Fehlt zum Speichern noch der Titel oder der Autor, sagt „Buch hinzufügen“, was fehlt. Nicht jedes Buch steht in allen Datenbanken. Cover, Titel, Beschreibung und die übrigen Felder bearbeitest du in der Detailansicht. Bei Sammelbänden und Anthologien ohne Autor im Katalog übernimmt BookSafe den Herausgeber als Autor.</p>
    <p>Unter „Weitere Angaben“ trägst du schon beim Anlegen Verlag, Erscheinungsdatum, Erstveröffentlichung, Originaltitel, Übersetzung, Sprachen und Beschreibung ein. Was du selbst einträgst oder von Hand änderst, überschreibt die Automatik nicht.</p>
    <p>Das Cover wählst du in „Buch hinzufügen“ gleich mit, aus der Fotobibliothek oder direkt abfotografiert. Beim Abfotografieren schneidet BookSafe das Cover zu. Im Buchdetail geht beides unter „Cover ändern“. Ein Cover, das du selbst ausgewählt hast, bleibt deine Wahl.</p>

    <h3>Den Standort gleich mitspeichern</h3>
    <p>Im Buchdetail und beim Hinzufügen hältst du fest, wo ein gedrucktes Buch steht: ein selbst benannter Ort wie „Regal Wohnzimmer“ und, wenn du magst, ein Fach. Orte und Fächer, die du schon vergeben hast, stehen zur Auswahl. Die Bibliothekssuche findet Bücher auch über den Standort. Stehen Standortangaben in einer importierten Datei, übernimmt BookSafe sie.</p>
    <p>In der Sektion „Standort &amp; eigene Listen“ ordnest du das Buch einer selbst benannten Liste zu, etwa „Herbstbücher“ oder „Urlaub 2027“. Das geht im Buchdetail und schon beim Hinzufügen. Ein Buch darf in mehreren Listen stehen.</p>

    <h3>Schon eine Liste woanders?</h3>
    <p>Hast du deine Bücher bisher in einer anderen Buch-App geführt, exportierst du dort eine CSV-Datei und importierst sie in BookSafe. Der Import übernimmt je Buch Bewertung, Lesestatus, Lesedaten, Regale bzw. Tags, Rezension und Notizen, Reihe und Band, Format und Leihe. Eine reine ISBN-Liste funktioniert ebenfalls: Steht in der Datei nur die ISBN, ergänzt die Online-Suche Titel, Cover und die übrigen Buchdaten. Bücher ohne ISBN kommen mit.</p>
    <p>Was BookSafe selbst nicht kennt, etwa Kaufangaben, landet als eigener Block in der Notiz des Buchs. Eine Bewertung auf einer Zehnerskala wird auf fünf Sterne umgerechnet. Führende Nullen, die beim Bearbeiten der Datei verloren gegangen sind, repariert BookSafe. Der Import erkennt ein weiteres Dateiformat, liest mehr Datumsangaben und übernimmt den Lagerort als Standort.</p>
    <p>In den Einstellungen unter „Daten-Import“ erkennt BookSafe auch CSV-Kataloge einer E-Book-Verwaltung, einschließlich Büchern ohne ISBN. Titel und Autor bleiben so, wie du sie dort gepflegt hast.</p>
    <p>Den Stapel behandelst du im Ratgeber <a href="../sub-abbauen/">SuB abbauen</a>, die Rückgabe im Ratgeber <a href="../buecherei-leihfristen/">Bücherei-Bücher rechtzeitig zurückgeben</a>.</p>

    <h3>Reihe und Ausgabe beim Erfassen</h3>
    <p>BookSafe erkennt Buchreihen und Bandnummern aus mehreren Bibliothekskatalogen, darunter die Deutsche Nationalbibliothek. Sonderbände wie „Band 8,5“ werden beim Scannen erkannt, etwa als „8,5 von 9“ angezeigt, und lassen sich von Hand eingeben. Unter „Reihe“ trägst du beim Anlegen den Band und „Bände gesamt“ ein. Was du selbst einträgst, überschreibt die Automatik nicht. Eine ISBN, die zu einer Sammelbox gehört, wird als Box angelegt statt als Band 1.</p>
    <p>Die falsche Ausgabe, etwa das E-Book statt des Taschenbuchs, tauschst du im Buchdetail unter „Weitere Aktionen → Ausgabe wechseln“. Eine Vorschau zeigt vorher, was sich ändert. Lesestatus, Bewertung, Notizen, Lesesitzungen, Standort und eigene Listen bleiben erhalten, ein eigenes Cover-Foto ebenfalls, solange du nicht das neue Cover wählst. Die Funktion steht für Bücher einer Reihe zur Verfügung. Wie die Bände in der richtigen Reihenfolge zusammenstehen, steht im Ratgeber <a href="../buchreihe-reihenfolge/">Buchreihen in der richtigen Reihenfolge lesen</a>.</p>

    <h3>Die eigenen Daten sichern</h3>
    <p>BookSafe braucht kein Konto. Deine Bibliothek liegt auf dem Gerät. Auf iPhone und iPad gleicht sie sich über deine private iCloud ab, über Apples CloudKit, wenn du auf beiden Geräten mit derselben Apple-ID angemeldet bist und iCloud für BookSafe aktiviert ist. Den Status siehst du in den Einstellungen der App. Abschalten kannst du den Abgleich in den iOS-Einstellungen. Die App funktioniert auch ohne iCloud und offline. Auf dem iPhone ist die Bibliothek außerdem im iPhone-Backup enthalten. iCloud gibt es nur auf iPhone und iPad.</p>
    <p>Auf Android bleibt die Bibliothek auf dem Gerät. Einen laufenden Sync zwischen Android und iPhone gibt es nicht. Ein Backup vom iPhone übernimmst du im Tab „Optionen“. Ist auf dem Smartphone die Android-Sicherung eingeschaltet, ist BookSafe darin enthalten. Export als CSV oder PDF geht auf beiden: auf dem iPhone über „Einstellungen → Daten-Export“, auf Android über „Daten-Export“.</p>
    <p>Der CSV-Export nimmt Eindruck, eigene Listen, Standort und Leihe mit. BookSafe erkennt seine eigene Exportdatei beim erneuten Import. Der PDF-Export nimmt die Cover aus den auf dem Gerät gespeicherten Miniaturen, auch ohne Netz.</p>
    <p>Die Bibliothek lässt sich als eine Datei sichern: alle Bücher mit ihren Daten, die Lesesitzungen und die Cover, die du selbst aus der Fotomediathek gewählt hast. Auf einem neuen Gerät wählst du die Datei, siehst eine Vorschau und bestätigst. Die Wiederherstellung füllt nur Lücken und überschreibt nichts. Lesefortschritt und Lesestatus werden dabei nie zurückgesetzt.</p>
    <p>Kamerabilder vom Scan werden nicht gespeichert und nicht übertragen. Auf Android nutzt der Scanner Google ML Kit für den ISBN-Scan, die Texterkennung und den Cover-Scanner und sendet Diagnosedaten an Google. Was dabei an Google geht, steht auf der Seite <a href="/supportandroid/">BookSafe für Android</a>. Zum Abgleich über iCloud steht das Nähere unter <a href="/support/">Support</a>.</p>

    <h3>Kurz zusammengefasst</h3>
    <ul>
      <li>Scanne den Barcode oder die gedruckte ISBN. Titel, Autor, Cover und die übrigen Angaben kommen aus den Katalogen.</li>
      <li>Ohne Treffer suchst du per Titel oder Autor, oder du legst das Buch von Hand an und ergänzt „Weitere Angaben“.</li>
      <li>Trag Ort und Fach gleich mit ein. Die Suche findet das Buch danach auch über den Standort.</li>
      <li>Eine CSV übernimmt Bewertung, Lesedaten und Notizen. Eine Datei nur mit ISBN reicht ebenfalls.</li>
      <li>iCloud gibt es nur auf iPhone und iPad. Auf Android bleibt die Bibliothek auf dem Gerät; ein Backup vom iPhone kommt als Datei im Tab „Optionen“.</li>
      <li>Export als CSV oder PDF geht auf beiden. Auf Android nutzt der Scanner Google ML Kit, dazu <a href="/supportandroid/">BookSafe für Android</a>.</li>
    </ul>
""",
    },
    {
        "slug": "lesejahr-rueckblick",
        "title": "Lesejahr zurückblicken: Kennzahlen, Top 3 und Film | BookSafe",
        "description": "So blickst du auf dein Lesejahr zurück: Kennzahlen, Top 3 mit Medaillen und dein Jahr als Film zum Teilen, in fünf Designs.",
        "h1": "Dein Lesejahr zurückblicken",
        "sub": "Kennzahlen, die Top 3 mit Medaillen und dein Jahr als Film.",
        "teaser": "Was der Jahresrückblick zählt, wie du drei Bücher krönst und den Film in fünf Designs teilst.",
        "published": datetime.date(2026, 12, 11),
        "body": """
    <p class="lead">Ein Lesejahr ist schnell vorbei. Im Januar bleibt oft nur das letzte Buch hängen. Ein Rückblick holt den Rest zurück: die Kennzahlen des Jahres, drei Bücher, die bleiben sollen, und ein Film, den du teilen kannst, ohne eine Liste abzutippen.</p>

    <h3>Worauf ein Rückblick schaut</h3>
    <p>Sieh auf das, was du zu Ende gelesen hast. Der Stapel im Regal und die Bücher, die du wirklich gelesen hast, sind zwei verschiedene Jahre. Drei Titel, die du noch im Kopf hast, zeichnen das Jahr klarer als eine Rangliste von allem.</p>
    <p>Neben der Summe lohnt der Verlauf. In welchen Monaten du gelesen hast, welches Genre sich durchgezogen hat und welches Buch das längste war, sagt mehr als eine einzelne Zahl. Für dich selbst gehören auch die abgebrochenen Bücher in dieses Bild: was nicht gezündet hat, gehört zur Bilanz, die du dir machst.</p>
    <p>Drei Fragen reichen für die eigene Auswahl. Welches Buch denkst du noch, ohne es aufzuschlagen? Welches hat dich überrascht? Welches würdest du jemandem in die Hand geben? Ein Punktesystem brauchst du dafür nicht.</p>

    <h3>Während des Jahres festhalten</h3>
    <p>Trag ein Buch ein, wenn du es ausliest, noch im laufenden Jahr. Was im März zu Ende war und nie festgehalten wurde, fehlt später in jeder Bilanz. Seiten, das Datum und ein kurzer Eindruck reichen als Notiz. Wie die Bücher in die Bibliothek kommen, steht im Ratgeber <a href="../buecher-erfassen/">Eigene Bücher erfassen</a>.</p>
    <p>Was lange ungelesen gewartet hat, gehört zum Jahr dazu. Wie du den Stapel kleiner machst, steht unter <a href="../sub-abbauen/">SuB abbauen</a>. Eine Reihe, die du im neuen Jahr weiterlesen willst, sortierst du am besten jetzt: Band und Reihenfolge stehen im Ratgeber <a href="../buchreihe-reihenfolge/">Buchreihen in der richtigen Reihenfolge lesen</a>. Was erst erscheinen soll, merkst du dir an einem Ort, dazu <a href="../neuerscheinungen-nicht-verpassen/">Neuerscheinungen nicht verpassen</a>.</p>

    <h3>Die Kennzahlen im Jahresrückblick</h3>
    <p>Am Jahresende macht BookSafe aus deinen gelesenen Büchern einen Rückblick: Bücher, Seiten, Top-Genre, produktivster Monat und längstes Buch. Für 2026 heißt das: deine Kennzahlen, die Top 3 mit Medaillen – und dein Lesejahr als Film zum Teilen, in fünf Designs.</p>
    <p>Große Zahlen stehen mit Tausenderpunkt, etwa 23.382 Seiten.</p>
    <p>Ein weiteres Mal gelesen zählt als eigener Durchgang. Über „Weitere Aktionen“ startest du ein gelesenes Buch noch einmal. Es steht dann auf „Am Wiederlesen“, bei Hörbüchern auf „Am Wiederhören“. Jeder Durchgang zählt für Jahresziel, Jahresrückblick und Stempel. Im Buchdetail siehst du alle Lesedurchgänge mit Datum und deinem Eindruck.</p>
    {SHOT:de-yearinreview|Jahresrückblick mit Kennzahlen und Top-3-Podest|Jahresrückblick mit Kennzahlen und Top-3-Podest}

    <h3>Die Top 3 auf dem Podest</h3>
    <p>Du krönst drei Lieblingsbücher aufs Top-3-Podest: Gold, Silber und Bronze. Die bestbewerteten Bücher schlägt BookSafe dir vor. Der Vorschlag ist ein Anfang. Die drei, die du weitergeben würdest, können andere sein als die mit den meisten Sternen.</p>
    <p>Am Podest liest VoiceOver „Buch des Jahres – Platz 1“ samt Titel und Autor vor. So ist der erste Platz auch in der Sprachausgabe benannt.</p>

    <h3>Fünf Filme, ein Lesejahr</h3>
    <p>Auf Wunsch wird aus dem Rückblick ein animierter Film zum Anschauen und Teilen, in fünf Designs. Im Jahresrückblick wählst du über den Paletten-Knopf, wie der Film aussieht. Jedes Design hat seine eigene Musik. Teilen kannst du ihn als Video oder als Bilder. Länge und Look der fünf Filme stehen auf der Startseite bei den <a href="/#filmdesigns">Filmdesigns</a>.</p>
    <ul>
      <li><strong>Modern.</strong> Goldene Zahlen auf leuchtendem Verlauf, der Klassiker. 40 Sekunden.</li>
      <li><strong>Jahrbuch.</strong> Dein Jahr als gebundenes Buch in drei Bänden: Regal, Papierstapel, Katalogkarte. Der Leineneinband klappt auf, die Seiten blättern um. Eine Minute.</li>
      <li><strong>Zeitung 1900.</strong> Eine historische Zeitung mit Druckwalze, Stempel und Sepia-Stichen. Das Buch des Jahres steht als freigestelltes Buch auf dem Podest. Eine Minute.</li>
      <li><strong>Lesepass.</strong> Dein Lesejahr als Comic-Lesepass: zehn Seiten zum Umblättern, mit Stempeln, Ticket und eigenem Song. 80 Sekunden.</li>
      <li><strong>Verträumt.</strong> Eine Mondnacht. Die Bücher ruhen auf Wolken, Zahlen werden zu Sternen, aus der Mondsichel wird ein Vollmond. Gut eine Minute.</li>
    </ul>
    <p>Bei „Verträumt“ leuchten bis zu 100 Bücher als eigener Stern im Sternbild, auf dem iPad hochkant bis zu 200. Am iPad nutzt der Film die ganze Breite.</p>
    <p>Der Film zeigt auch das Buch, das am längsten ungelesen bei dir liegt. Im Buchdetail siehst du dazu, seit wie vielen Tagen ein Buch auf dem SuB liegt. Gezählt wird der Tag, an dem du es in BookSafe aufgenommen hast.</p>
    <p>Auf der Startseite liegt der Bildsatz von „Verträumt“: zehn Seiten und das Abschlussbild. Die Bilder zeigen die Titelseite „Dein Lesejahr 2026“, das erste Buch auf einer Wolke, die gelesenen Bücher als Sterne, die Seitenzahl, den Lesekalender Monat für Monat, die Bewertung in Sternen, das Genre des Jahres, den dicksten Brocken, die SuB-Leiche, die Bücher des Jahres und das Abschlussbild „Träum weiter“.</p>

    <h3>Teilen: Übersicht, Video oder einzelne Bilder</h3>
    <p>Der Teilen-Knopf im Jahresrückblick fragt, was du schicken möchtest. „Bild teilen“ ist die Übersicht deines Jahres. „Video teilen“ ist der Film im gewählten Design. Das Video lässt sich teilen, ohne dass du den Film vorher ansiehst.</p>
    <p>Neben dem Video gehen einzelne Bilder, bis zu zehn Seiten auf einmal. Ein Design genügt. Such dir das aus, das du selbst noch einmal ansehen magst. Jahr und Bücher stehen auf den Seiten schon drauf, eine lange Bildunterschrift brauchst du dazu nicht.</p>
    <p>Ein einzelnes gelesenes oder gehörtes Buch teilst du getrennt davon. Aus dem Buchdetail geht es als Story hinaus: mit seiner Nummer im Lesejahr, deinen Sternen, deinem Eindruck und auf Wunsch deinen Gedanken zum Buch. Diese Kurzbewertung gibt es in allen acht Designs des Leseupdates. Sie zeigt ein Buch. Der Film zeigt das Jahr.</p>

    <h3>Kurz zusammengefasst</h3>
    <ul>
      <li>Festgehalten wird, was du gelesen hast. Eintragen, solange das Jahr läuft.</li>
      <li>Der Jahresrückblick nennt Bücher, Seiten, Top-Genre, den produktivsten Monat und das längste Buch.</li>
      <li>Drei Lieblingsbücher kommen aufs Podest: Gold, Silber und Bronze. Die Bestbewerteten sind der Vorschlag.</li>
      <li>Der Film hat fünf Designs, jedes mit eigener Musik. Teilen geht als Übersicht, als Video oder als einzelne Bilder, bis zu zehn Seiten auf einmal.</li>
      <li>Die Designs siehst du auf der Startseite unter <a href="/#filmdesigns">Filmdesigns</a>.</li>
    </ul>
""",
    },
    {
        "slug": "leseziel",
        "title": "Leseziel fürs neue Jahr: die Challenge auf dem Heute-Bildschirm | BookSafe",
        "description": "Leseziel fürs neue Jahr: Die Lese-Challenge auf dem Heute-Bildschirm zeigt dir, wie viele Bücher du gelesen hast, ob du im Plan liegst und was nicht zählt.",
        "h1": "Leseziel fürs neue Jahr",
        "sub": "Die Lese-Challenge auf dem Heute-Bildschirm, und was dafür zählt.",
        "teaser": "Was die Challenge auf Heute zeigt, welche Bücher zählen und welche Stempel dazugehören.",
        "published": datetime.date(2026, 12, 13),
        "body": """
    <p class="lead">Ein neues Jahr fängt oft mit einem Vorsatz an, und der Stapel im Regal ist schon da. Ein Leseziel hilft, wenn es erreichbar ist. Wähl eine Zahl, die du für dieses Jahr halten kannst. In BookSafe liegt das Ziel auf dem Heute-Bildschirm. Die Lese-Challenge dort zeigt, wie viele Bücher du dieses Jahr gelesen hast und ob du im Plan liegst.</p>

    <h3>Was das Ziel tragen soll</h3>
    <p>Die Lese-Challenge ist jährlich und hat ein eigenes Ziel. Du setzt dir die Zahl selbst. Maßstab sind die Bücher, die du zu Ende liest. Der Stapel, der noch wartet, ist eine andere Zahl. Wie du ihn kleiner machst, steht im Ratgeber <a href="../sub-abbauen/">SuB abbauen</a>.</p>
    <p>Die gelesenen Bücher aus dem Jahresrückblick sind ein ruhiger Maßstab, wenn du die Zahl kennst. Der Rückblick nennt Bücher, Seiten, Top-Genre, den produktivsten Monat und das längste Buch. Wie du daraus drei Bücher aufs Podest setzt und das Jahr teilst, steht im Ratgeber <a href="../lesejahr-rueckblick/">Dein Lesejahr zurückblicken</a>. Für den Vorsatz reicht eine Frage: welche Zahl würdest du im Dezember noch unterschreiben?</p>
    <p>Auf dem Heute-Bildschirm siehst du über das Jahr, ob du im Plan liegst. Im Frühjahr zeigt dir die Challenge, ob der Januar-Vorsatz noch zu deinem Tempo passt.</p>

    <h3>Die Lese-Challenge auf dem Heute-Bildschirm</h3>
    <p>Der Heute-Tab begrüßt dich mit einem Tagesblatt. Darauf stehen dein Jahresziel, das Buch, das du gerade liest, und deine nächsten Termine. Jeden Tag gibt es einen neuen, kuratierten Spruch des Tages, in täglich wechselnder Kartengestaltung.</p>
    {SHOT:de-today|Heute-Bildschirm in BookSafe mit Spruch des Tages, Lese-Challenge und aktuellem Buch|Heute mit Lese-Challenge}
    <p>Auf dem iPad ist Heute zweispaltig, mit den Karten „Was ansteht“ und „Zuletzt beendet“. Auf dem iPhone Duo ist der Heute-Tab aufgeklappt zweispaltig, mit der Lese-Challenge und der Am-Lesen-Liste. Aufgeklappt nutzen „Heute“ und die Statistik die Breite zweispaltig.</p>
    <p>BookSafe führt dazu Statistiken und einen Lesestreak. Die Lese-Challenge ist die jährliche Zahl mit eigenem Ziel.</p>

    <h3>Was für das Jahresziel zählt</h3>
    <p>Die Challenge zählt die Bücher, die du in diesem Jahr gelesen hast. Ein Buch, das du als „Abgebrochen“ markierst, verschwindet aus „Am Lesen“ und zählt nicht als gelesen: nicht in der Statistik, nicht im Jahresziel und nicht im Lesestreak. In der Übersicht der Statistiken bekommt es eine eigene Zeile, getrennt von „Gelesen“. Der Stapel wird damit kleiner, und die Zahl im Jahresziel bleibt bei den Büchern, die du gelesen hast. Den Umgang mit dem Stapel beschreibt der Ratgeber <a href="../sub-abbauen/">SuB abbauen</a>.</p>
    <p>Liest du ein Buch noch einmal, zählt der neue Durchgang für sich. Über „Weitere Aktionen“ startest du ein gelesenes Buch erneut. Es steht dann auf „Am Wiederlesen“, bei Hörbüchern auf „Am Wiederhören“. Jeder Durchgang zählt für Jahresziel, Jahresrückblick und Stempel. Im Buchdetail siehst du alle Lesedurchgänge mit Datum und deinem Eindruck.</p>
    <p>Setzt du ein gelesenes oder gehörtes Buch wieder auf „Am Lesen“ oder „Ungelesen“, fragt BookSafe, ob du es erneut liest oder hörst. Deine erste Lesung bleibt erhalten und zählt weiter. War es nur ein Versehen, bleibt alles, wie es war.</p>
    <p>Wie oft du ein Buch gelesen hast, steht in der Bibliothek und im Buchdetail als „Gelesen · 2×“. Im Buch siehst du die Sitzungen je Lesedurchgang. Auf Heute steht beim laufenden Buch der Durchgang. Unter Statistiken werden die wiedergelesenen Bücher gezählt.</p>

    <h3>Stempel zur Challenge</h3>
    <p>Im Stempelbuch tippst du einen Stempel an und siehst, wie du ihn bekommst und wie weit du bist. Das gilt für alle Stempel im Stempelbuch.</p>
    <ul>
      <li><strong>Wälzer</strong> für ein Buch mit mindestens 1000 Seiten.</li>
      <li><strong>Sprint</strong> für ein Buch in unter drei Stunden, gemessen mit dem Lese-Timer.</li>
      <li><strong>SuB-Retter</strong> für ein Buch, das mindestens ein Jahr ungelesen lag.</li>
      <li><strong>100 Seiten an einem Tag.</strong></li>
      <li><strong>Lesemonat</strong> für vier beendete Bücher im selben Kalendermonat.</li>
    </ul>
    <p>Die Schwellen gehören zu diesen Stempeln. Dein Jahresziel bleibt die eigene Zahl der Lese-Challenge.</p>
    <p>Dazu kommen Stempel für Lesemeilensteine: Bücher-Stempel bis 200, drei Exzellent-Stempel im Look des Exzellent-Siegels für dein erstes, zehntes und 25. Buch mit sechs Sternen, und zwei Stempel für 10.000 und 25.000 gelesene Seiten. Wer schon so weit ist, bekommt sie sofort. Weitere Stempel liegen im selben Buch. Auch bei ihnen zeigt ein Tipp, wie du sie bekommst und wie weit du bist.</p>

    <h3>Vom laufenden Jahr zum Rückblick</h3>
    <p>Auf Heute begleitet dich das Jahresziel durch das Jahr. Am Jahresende macht BookSafe aus deinen gelesenen Büchern einen Rückblick: Bücher, Seiten, Top-Genre, produktivster Monat und längstes Buch. Die Top 3 mit Medaillen und der Film in fünf Designs stehen im Ratgeber <a href="../lesejahr-rueckblick/">Dein Lesejahr zurückblicken</a>. Ein weiterer Lesedurchgang zählt für diesen Rückblick mit, ebenso fürs Jahresziel und für die Stempel.</p>
    <p>Trag das Buch ein, wenn du es ausliest, solange das Jahr läuft. So bleibt es in der Challenge und in der Bilanz. Wie die Bücher in die Bibliothek kommen, steht im Ratgeber <a href="../buecher-erfassen/">Eigene Bücher erfassen</a>.</p>

    <h3>Kurz zusammengefasst</h3>
    <ul>
      <li>Wähl ein Jahresziel, das du halten kannst. Die Lese-Challenge hat ein eigenes Ziel.</li>
      <li>Auf dem Heute-Bildschirm siehst du, wie viele Bücher du dieses Jahr gelesen hast und ob du im Plan liegst.</li>
      <li>„Abgebrochen“ zählt nicht für Statistik, Jahresziel und Lesestreak. Ein erneuter Durchgang zählt für Jahresziel, Jahresrückblick und Stempel.</li>
      <li>Im Stempelbuch siehst du zu jedem Stempel, wie du ihn bekommst. Fünf Challenge-Stempel haben feste Schwellen, vom Wälzer bis zum Lesemonat.</li>
      <li>Den Stapel behandelst du im Ratgeber <a href="../sub-abbauen/">SuB abbauen</a>. Die Bilanz am Jahresende steht im Ratgeber <a href="../lesejahr-rueckblick/">Dein Lesejahr zurückblicken</a>.</li>
    </ul>
""",
    },
]
