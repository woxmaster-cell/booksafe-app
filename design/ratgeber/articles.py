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
"""
import datetime

PUBLISHED = datetime.date(2026, 10, 19)

ARTICLES = [
    {
        "slug": "neuerscheinungen-nicht-verpassen",
        "title": "Neuerscheinungen nicht verpassen: Erscheinungstermine | BookSafe",
        "description": "So behältst du Erscheinungstermine im Blick: Wunschliste mit Countdown, Erinnerung am Tag und warum der genaue Tag zählt.",
        "h1": "Neuerscheinungen nicht verpassen",
        "sub": "So behältst du Erscheinungstermine im Blick, ohne ständig nachzusehen.",
        "teaser": "Wunschliste, Countdown und eine Erinnerung am Tag selbst, und warum der genaue Tag zählt.",
        "body": """
    <p class="lead">Der nächste Band ist angekündigt, aber bis er erscheint, vergehen Monate. Am Ende entdeckt man ihn zufällig in der Buchhandlung oder gar nicht. Mit ein paar Handgriffen lässt sich das vermeiden.</p>

    <h3>Woher du Termine bekommst</h3>
    <ul>
      <li><strong>Verlag und Buchhandel:</strong> Vorbestellbare Titel stehen dort meist schon Monate vorher, oft mit Datum.</li>
      <li><strong>Die Autorin oder der Autor selbst:</strong> Website, Newsletter und Social Media nennen den Tag oft früher und genauer.</li>
      <li><strong>Bibliothekskataloge:</strong> Angekündigte Bücher erscheinen dort früh, aber häufig nur mit Monat oder Jahr.</li>
    </ul>

    <h3>Eine Liste statt vieler Lesezeichen</h3>
    <p>Wichtig ist, dass alle Termine an einem Ort stehen. In BookSafe setzt du ein angekündigtes Buch auf die <strong>Wunschliste</strong>, per ISBN-Scan oder über die Titelsuche. Die Wunschliste zeigt bei jedem Buch, wie viele Tage es noch dauert, und der Erscheinungskalender zeigt die Cover an ihrem Tag. Auf iPhone und iPad zählt ein Widget auf dem Home-Bildschirm ebenfalls herunter. Auf Android gibt es keine Widgets; Countdown und Kalender stecken in der App.</p>
    {SHOT:de-wishlist|Wunschliste in BookSafe: anstehende Erscheinungen mit Countdown in Tagen|Wunschliste mit Countdown}

    <h3>Der genaue Tag macht den Unterschied</h3>
    <p>Am Erscheinungstag kommt um 9 Uhr eine Mitteilung, und beim Öffnen der App erscheint das Cover groß mit einem kleinen Feuerwerk. Beides klappt nur, wenn der <strong>genaue Tag</strong> bekannt ist. Steht im Katalog nur der Monat oder das Jahr, trägst du den Tag selbst ein: im Buch unter „Weitere Angaben“ beim Datum auf den Stift tippen.</p>

    <h3>Kurz zusammengefasst</h3>
    <ul>
      <li>Angekündigte Bücher sofort auf eine Wunschliste setzen, nicht erst kurz vorher.</li>
      <li>Den genauen Tag eintragen, sobald Verlag oder Autorin ihn nennen.</li>
      <li>Mitteilungen erlauben, sonst fällt die Erinnerung am Tag weg.</li>
    </ul>
""",
    },
    {
        "slug": "buchreihe-reihenfolge",
        "title": "Buchreihen in der richtigen Reihenfolge lesen | BookSafe",
        "description": "Welcher Band kommt als Nächstes? So findest du die Reihenfolge einer Buchreihe heraus, erkennst fehlende Bände und behältst lange Reihen im Überblick.",
        "h1": "Buchreihen in der richtigen Reihenfolge lesen",
        "sub": "Welcher Band kommt als Nächstes, und welcher fehlt noch im Regal?",
        "teaser": "Bandnummern finden, fehlende Bände erkennen und lange Reihen im Überblick behalten.",
        "body": """
    <p class="lead">Bei Reihen entscheidet die Reihenfolge, ob die Geschichte aufgeht. Gleichzeitig steht die Bandnummer oft nur klein auf dem Buchrücken oder gar nicht, und deutsche Ausgaben erscheinen manchmal in anderer Reihenfolge als die Originale.</p>

    <h3>Wo die Bandnummer steht</h3>
    <ul>
      <li><strong>Im Buch:</strong> Titelei oder Klappentext nennen oft „Band 3“ oder „Der dritte Fall“.</li>
      <li><strong>Beim Verlag:</strong> Reihenseiten listen die Bände meist vollständig und in Reihenfolge.</li>
      <li><strong>In Bibliothekskatalogen:</strong> Dort sind Reihe und Bandnummer als eigene Angabe erfasst, auch für ältere Bücher.</li>
    </ul>
    <p>Achtung bei Übersetzungen: Manchmal erscheint ein Band auf Deutsch später oder wird ganz ausgelassen. Im Zweifel gilt die Reihenfolge der deutschen Ausgabe, wenn du auf Deutsch liest.</p>

    <h3>Die Reihe auf einen Blick</h3>
    <p>BookSafe übernimmt Reihe und Band beim Erfassen aus den Bibliothekskatalogen, soweit diese sie kennen; sonst trägst du beides selbst ein. Die Reihenansicht sortiert deine Bände nach Nummer, und unter <strong>„Weitere Bände der Reihe“</strong> siehst du, welche Bände du noch nicht hast. Ein Tipp darauf öffnet „Buch hinzufügen“ mit den Angaben des Bands, dort kannst du ihn gleich auf die Wunschliste setzen.</p>
    <p>Wer viele Reihen besitzt, kann sie in der Bibliothek bündeln: Dann steht jede Reihe als ein Eintrag in der Liste statt als viele einzelne Bücher.</p>
    {SHOT:de-detail|Buchdetail in BookSafe mit Lesestatus, Bewertung und Standort|Buchdetail}

    <h3>Kurz zusammengefasst</h3>
    <ul>
      <li>Die Bandnummer gleich beim Erfassen mitspeichern, nicht später nachsuchen.</li>
      <li>Bei Übersetzungen auf die Reihenfolge der deutschen Ausgabe achten.</li>
      <li>Fehlende Bände auf die Wunschliste setzen, dann verpasst du auch neue.</li>
    </ul>
""",
    },
    {
        "slug": "sub-abbauen",
        "title": "SuB abbauen: Tipps für den Stapel ungelesener Bücher | BookSafe",
        "description": "So baust du den SuB ab: Überblick verschaffen, auswählen, ein Leseziel setzen und ein Buch auch mal abbrechen.",
        "h1": "SuB abbauen: Tipps für den Stapel ungelesener Bücher",
        "sub": "Wenn der Stapel schneller wächst, als du liest.",
        "teaser": "Überblick verschaffen, bewusst auswählen, ein Jahresziel setzen und auch mal abbrechen.",
        "body": """
    <p class="lead">SuB steht für „Stapel ungelesener Bücher“. Fast jede Leserin und jeder Leser hat einen, und meist wächst er schneller, als er schrumpft. Das ist kein Problem, solange er Freude macht und kein schlechtes Gewissen.</p>

    <h3>1. Erst einmal zählen</h3>
    <p>Wie groß ist der Stapel wirklich? Wer alle Bücher erfasst und als „Ungelesen“ markiert, sieht es schwarz auf weiß. In BookSafe filterst du die Bibliothek nach Status und siehst die Zahl in der Statistik. Oft ist der SuB kleiner als gefühlt, manchmal größer.</p>

    <h3>2. Kleine Stapel statt eines großen</h3>
    <p>Eine Liste mit fünfzig Büchern lähmt eher. Besser sind kleine Auswahlen: „Herbstbücher“, „Für den Urlaub“, „Endlich lesen“. In BookSafe legst du dafür eigene Listen an und ziehst Bücher hinein. Die nächste Lektüre kommt dann aus einer Auswahl von fünf statt aus fünfzig.</p>

    <h3>3. Ein Ziel, das passt</h3>
    <p>Ein Jahresziel hilft, wenn es erreichbar ist. Die Lese-Challenge auf dem Heute-Bildschirm zeigt, wie viele Bücher du dieses Jahr gelesen hast und ob du im Plan liegst. Lesesitzungen mit Timer zeigen dazu, wie viel Zeit du wirklich liest.</p>
    {SHOT:de-today|Heute-Bildschirm in BookSafe mit Spruch des Tages, Lese-Challenge und aktuellem Buch|Heute mit Lese-Challenge}

    <h3>4. Abbrechen ist erlaubt</h3>
    <p>Ein Buch, das nach fünfzig Seiten nicht zündet, muss nicht zu Ende gelesen werden. Markiere es als „Abgebrochen“: Es verschwindet vom Stapel, zählt aber nicht als gelesen. So bleibt die Statistik ehrlich.</p>

    <h3>5. Neue Käufe bewusst</h3>
    <p>Wer vor dem Kauf auf die eigene Liste schaut, kauft seltener doppelt. BookSafe warnt beim Erfassen, wenn ein Buch schon in der Bibliothek steht. Und was nicht sofort sein muss, kommt erst auf die Wunschliste.</p>
""",
    },
    {
        "slug": "buecherei-leihfristen",
        "title": "Bücherei-Bücher rechtzeitig zurückgeben: Leihfristen | BookSafe",
        "description": "So behältst du Leihfristen im Blick: Erinnerung vor dem Rückgabetag und der Ausleihbeleg als Abkürzung gegen Mahngebühren.",
        "h1": "Bücherei-Bücher rechtzeitig zurückgeben",
        "sub": "Leihfristen im Blick, ohne Mahngebühren.",
        "teaser": "Rückgabetage festhalten, rechtzeitig erinnert werden und den Ausleihbeleg als Abkürzung nutzen.",
        "body": """
    <p class="lead">Die Bücherei ist die günstigste Art, viel zu lesen. Nur die Rückgabetage gehen im Alltag leicht unter, besonders wenn mehrere Bücher mit verschiedenen Fristen zu Hause liegen.</p>

    <h3>Was hilft</h3>
    <ul>
      <li><strong>Den Ausleihbeleg aufheben:</strong> Er nennt alle Bücher mit ihren Fristen.</li>
      <li><strong>Das Online-Konto der Bücherei:</strong> Dort lässt sich meist auch verlängern, wenn das Buch nicht vorgemerkt ist.</li>
      <li><strong>Eine Erinnerung vor dem Tag,</strong> nicht erst am Tag selbst. Dann bleibt Zeit zum Verlängern oder Zurückbringen.</li>
    </ul>

    <h3>Leihen in BookSafe</h3>
    <p>In BookSafe stellst du bei einem Buch den Besitz auf „Ausgeliehen“, trägst ein, von wo es kommt, zum Beispiel „Stadtbücherei“, und gibst das Rückgabedatum an. Die Bibliothek zeigt dann bei jedem Buch, wie viele Tage bis zur Rückgabe bleiben, und markiert überfällige Bücher.</p>
    <p>Zwei Tage vor der Rückgabe und am Rückgabetag selbst kommt eine Mitteilung. Sind mehrere Bücher am selben Tag fällig, fasst BookSafe sie in einer Mitteilung zusammen.</p>
    {SHOT:de-library|Bibliothek in BookSafe mit Leih-Hinweisen wie „Rückgabe in 5 Tagen“ und „2 Tage überfällig“|Leihfristen in der Bibliothek}

    <h3>Die Abkürzung: den Beleg scannen</h3>
    <p>Statt jede Frist einzutippen, scannst du den gedruckten Ausleihbeleg. BookSafe liest die Titel und Fristen, ordnet sie deinen Büchern zu und fragt nach, wo es unsicher ist. Nach einer Verlängerung reicht ein neuer Scan des neuen Belegs.</p>
""",
    },
    {
        "slug": "buecher-erfassen",
        "title": "Eigene Bücher erfassen: die Bibliothek per ISBN-Scan | BookSafe",
        "description": "So erfasst du Bücher schnell: ISBN scannen, Daten aus Katalogen, Standort im Regal und Listen aus anderen Apps übernehmen.",
        "h1": "Eigene Bücher erfassen: die Bibliothek per ISBN-Scan",
        "sub": "Vom Regal in die App, ein Buch nach dem anderen oder alle auf einmal.",
        "teaser": "ISBN scannen, Standort festhalten, bestehende Listen übernehmen und die Daten sichern.",
        "body": """
    <p class="lead">Eine eigene Bücherliste lohnt sich: Du kaufst nichts doppelt, findest Bücher im Regal wieder, und sie erinnert dich, welche Bücher aus der Bücherei zurückmüssen. Der Aufwand ist kleiner, als er aussieht.</p>

    <h3>Die ISBN ist der Schlüssel</h3>
    <p>Fast jedes Buch trägt eine ISBN, meist als Strichcode auf der Rückseite. In BookSafe hältst du die Kamera darauf, und Titel, Autor, Cover, Verlag und Erscheinungsdatum kommen aus Bibliothekskatalogen. Ist der Strichcode beschädigt oder überklebt, liest der Scanner auch die gedruckte Nummer darüber. Ältere Bücher ohne ISBN findest du über die Titelsuche oder trägst sie von Hand ein.</p>
    {SHOT:de-library|Bibliothek in BookSafe mit Covern, Autoren und Lesestatus|Die Bibliothek}

    <h3>Den Standort gleich mitspeichern</h3>
    <p>Wer mehrere Regale hat, trägt beim Erfassen den Ort und das Fach ein, etwa „Wohnzimmer, Fach 2“. Die Suche findet Bücher dann auch über den Standort.</p>

    <h3>Schon eine Liste woanders?</h3>
    <p>Wer seine Bücher bisher in einer anderen Buch-App geführt hat, exportiert dort eine CSV-Datei und importiert sie in BookSafe. Bei den Exporten gängiger Buch-Apps kommen Bewertungen, Lesestatus, Lesedaten und Notizen mit. Eine reine ISBN-Liste funktioniert ebenfalls.</p>

    <h3>Die eigenen Daten sichern</h3>
    <p>BookSafe braucht kein Konto. Auf iPhone und iPad gleicht sich die Bibliothek über deine private iCloud ab. Auf Android bleibt sie auf dem Gerät; ein Backup vom iPhone übernimmst du als Datei im Tab „Optionen“. Export als CSV oder PDF geht auf beiden.</p>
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
