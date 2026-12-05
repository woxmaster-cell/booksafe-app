# Presse-Onepager (A4)

Einseitige Presse-Information zu BookSafe 1.16, deutsch und englisch, verdichtet
aus `presse/index.html` bzw. `en/press/index.html`.

| Datei | Zweck |
|---|---|
| `BookSafe-Presse-Onepager.pdf` / `.png` | deutsche Fassung |
| `BookSafe-Press-Onepager.pdf` / `.png` | englische Fassung |
| `onepager.tmpl.html` / `onepager-en.tmpl.html` | Quellen, mit Platzhaltern für die Schriften |
| `build.py` | ersetzt die Platzhalter durch base64 → `onepager.html`, `onepager-en.html` |
| `render.mjs` | rendert beide Fassungen als PDF und PNG |

Die vier Ausgabedateien liegen zusätzlich in `assets/` — von dort verlinken die
beiden Presse-Seiten sie zum Download. Nach jeder Änderung also mitkopieren:

    python3 build.py && node render.mjs
    cp BookSafe-*-Onepager.pdf BookSafe-*-Onepager.png ../../assets/

`render.mjs` hat die Pfade der Web-Session fest eingetragen (`/opt/node22`, `/home/user`). Am Mac
(19.10.2026) lief er als Kopie mit drei ersetzten Stellen: Playwright aus einem `npm i playwright`
im Scratch-Ordner, `B` auf diesen Ordner, `chromium.launch({ channel: 'chrome' })` (installiertes
Chrome). Die Pixel weichen dadurch überall leicht ab (Kantenglättung), Layout und Reserve nicht.

`render.mjs` prüft dabei, ob der Inhalt noch aufs Blatt passt, ob das PDF
einseitig bleibt und ob beide Schriften geladen sind — es endet mit
Exit-Code 1, wenn eine Fassung durchfällt. Das Blatt schneidet sonst
stillschweigend ab.

**Reserve über dem Fuß: deutsch 15 px, englisch 10 px (Android-Fassung, Stand 1.16).**
Davor, ohne Android, 34 px in beiden Fassungen (1.4–1.16; 1.2/1.3: 15 px, davor ~70/50 px).
Das Blatt ist damit voll. Wer etwas ergänzt, muss an anderer Stelle kürzen — und
sieht am Exit-Code, ob es gereicht hat. Drei Erfahrungswerte aus dem 1.2-Umbau:

* Ein zusätzlicher Aufzählungspunkt in der halbbreiten Funktionsspalte kostet rund
  **85 px**; dieselbe Aussage im vollbreiten Hinweiskasten nur rund **40 px**.
  Deshalb steht der Neu-in-1.2-Absatz dort und nicht als sechster Punkt.
* Eine Zeile der Funktionsspalte fasst etwa **90 Zeichen**. Wer darüber kommt,
  zahlt eine weitere Zeile, also 21 px.
* Die **linke Spalte ist der Treiber** (gemessen 416 gegen 347 px Inhalt) — Kürzen
  in der Datenschutz-Spalte bringt nichts, solange links mehr steht.

## Schriften

Beide Schriften stecken als base64 im HTML, damit PDF und PNG überall gleich
aussehen und die Datei ohne Netz funktioniert.

- **Saira** (Schnitt 800) für Auszeichnungen — dieselbe Datei wie auf der Website
- **Source Sans 3** für den Fließtext — Ersatz für die Systemschrift der Website:
  Apples SF Pro darf nicht in ein PDF eingebettet werden

Beide unter SIL Open Font License 1.1 (`../../assets/fonts/OFL.txt` bzw.
`SOURCE-SANS-OFL.txt`).

## Abweichungen zur Presse-Seite

Der One-Pager ist eine Verdichtung, keine Kopie:

- Er führt **fünf** Kernfunktionen, die Presse-Seite **sechs**. Auf dem Blatt
  entfällt „Deine Bibliothek gehört dir“, weil das dort der Claim in der
  Kopfzeile ist und die Datenschutz-Spalte direkt daneben steht.
- Reihenfolge auf dem Blatt: Erfassen, Lesejahr, Wunschliste, Apple Watch,
  Reihen. Die Presse-Seite behält ihre gewachsene Reihenfolge.
- Der Pressekontakt nennt nur „Sisofa“, keinen Klarnamen. In
  `support/index.html` steht der Name weiterhin — dort ist er als
  Verantwortlicher für die Datenverarbeitung rechtlich nötig.
- Android und Google Play stehen auf dem Blatt, verdichtet aus der
  Presse-Seite: Plattformzeile, beide Stores, Datenschutz getrennt für
  Apple-Geräte und Android. Der Satz „Ein Kauf gilt nur für die Plattform,
  auf der du ihn abgeschlossen hast“ steht auf der Presse-Seite; auf dem
  Blatt hat er keinen Platz. Die englische Pro-Zeile nennt den Landespreis
  („In Germany; prices vary by country“), wie die Presse-Seite.
