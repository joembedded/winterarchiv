# Winterarchiv

![Der Nordturm aus dem Winterarchiv](assets/nordturm.webp)

Die statische GEOprecision-Chronik ist auf [Deutsch](index.html) und [Englisch](en.html) verfügbar. Jede Fassung hat eine eigene Lesung und verweist im Seitenkopf auf die andere Sprache. Die Manuskripte liegen unter [Deutsch](dallas_chronik/dallas_chronik.md) und [Englisch](dallas_chronik/dallas_chronicle.en.md).

## Online lesen und hören

Die [deutsche Fassung](https://flexgate.org/winterarchiv/) und die [englische Fassung](https://flexgate.org/winterarchiv/en.html) enthalten das lauffähige Hörbuch. Das [DS18B20-Datenblatt (PDF)](https://www.analog.com/media/en/technical-documentation/data-sheets/ds18b20.pdf) ist ebenfalls verfügbar.

## Öffnen und veröffentlichen

Die Seiten lassen sich direkt als Dateien oder über XAMPP öffnen ([deutsche Fassung](http://localhost/wrk/winterarchiv/), [englische Fassung](http://localhost/wrk/winterarchiv/en.html)). Zur Veröffentlichung `index.html`, `en.html`, `sitemap.xml` und den Ordner `assets/` nach `https://flexgate.org/winterarchiv/` kopieren. Beide MP3s werden vorproduziert und vom Webserver ausgeliefert.

Die Datei [deploy/robots.txt](deploy/robots.txt) gehört ins Stammverzeichnis von `flexgate.org`. Sie gibt das Winterarchiv für Crawler frei und verweist auf die Sitemap. Bei einem Umzug die absoluten URLs in beiden HTML-Köpfen, der Sitemap und der robots.txt anpassen.

## Hörfassung

Die Lesung umfasst Titel, Vorwort und die Geschichte bis zum Ausblick auf Platin. Jeder Absatz wird in einem Stück mit GPT-Live-1.1 gesprochen. Deutsch liest Flitz, britisches Englisch liest Vesper. Die vier Kapitel und der Text nach dem Vorwort beginnen nach 2,2 Sekunden Pause. Zwischen den übrigen Abschnitten liegen 1,15 Sekunden.

## Lesung neu rendern

Die Sprecherregie bestimmt die Erzählweise jeder Fassung ([Deutsch](renderer/anweisung.md), [Englisch](renderer/en/anweisung.md)). Das Manuskript liefert den Wortlaut. Der Renderer verbindet Zeilen eines Absatzes, behält die Satzzeichen bei, entfernt Markdown-Auszeichnungen und Quellenziffern und schreibt technische Maße für die Aussprache aus.

Benötigt werden Python ab 3.10, Pandoc, PHP-CLI und für neue Aufnahmen der lokale Schlüssel in `secret/keys.inc.php`. Git ignoriert die Schlüsseldatei. Im Projektverzeichnis ausführen:

```powershell
python -m pip install beautifulsoup4 websocket-client imageio-ffmpeg numpy pyloudnorm
python renderer/rendern.py --lang de
python renderer/rendern.py --lang en
```

Die deutschen MP3-Schnipsel liegen in `renderer/`, die englischen in `renderer/en/`. Ihre Namen beginnen mit der Reihenfolge und den ersten Wörtern. Eine Kennung aus Sprechtext, Regie, Stimme und Modell erlaubt es, passende Aufnahmen wiederzuverwenden. Der jeweilige Sprechplan ([Deutsch](renderer/sprechplan.json), [Englisch](renderer/en/sprechplan.json)) enthält für jeden Schnipsel den übergebenen Text, die Pause davor sowie Startzeit und Dauer. Der Renderer setzt die MP3s in dieser Reihenfolge zusammen und aktualisiert die Spielzeit und die Kapitelmarken auf der zugehörigen Seite.

Die Schriftlizenzen für Cinzel und Crimson Pro liegen in `assets/schrift/`.
