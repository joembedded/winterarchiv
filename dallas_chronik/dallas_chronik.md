# Dallas – Eine Reisebeschreibung
*Eine winterliche Chronik aus dreißig Jahren Messketten-Schmiedekunst*

> In ungewohnter Gestalt tritt dieser Bericht vor euch, doch ruht er auf strenger Recherche. Ein besonderes wissenschaftliches Informationserlebnis wünscht euch:  
> *euer Chronist vom Winter-Archiv.*

---

Vor etwa dreißig Wintern, in den Werkstätten von **GEOprecision**, unserer Gilde der Temperaturmessketten-Schmiede, war das Messen der Kälte noch ein mühsames Handwerk. Tief in Permafrost-Bohrlöchern, unter Gletschern, in Seen und Deichen galt es, der Erde Schicht für Schicht ihre feinsten Temperaturprofile zu entreißen [10]. Lange Zeit hatten schwere analoge Leitungen das Bild bestimmt, auf denen schwache Signale gegen Leitungswiderstände und korrodierte Kontakte kämpfen mussten. Doch dann trat ein kleiner, unscheinbarer Wanderer in schwarzem Gewand an unser winterliches Lagerfeuer – ein Gefährte, der unsere Arbeit für Jahrzehnte prägen sollte. Wie in den großen Legenden der Grenzlande entpuppte sich diese Reise jedoch nicht als geradliniges Märchen, sondern als ein Epos mit drei Gesichtern: **The Good, The Bad and The Ugly** [9].

---

## The Good – Der geniale Außenseiter

Am Anfang stand das Gute, und sein Name war **DS1820**. Ein genialer Außenseiter aus einer fernen Kristallschmiede, dem Hause „Dallas Semiconductor“, der mit kühner Eleganz die alten Regeln brach [1]. Statt analoge Spannungen über endlose Kabel zu flüstern, kam er mit einem einzigen Datenfaden aus – dem 1-Wire-Bus – und prägte die Temperatur noch in seinem eigenen Kristallherzen in unverfälschbare digitale Zeichen. Keine Kabellänge und kein rauer Steckkontakt konnten seiner Botschaft mehr etwas anhaben.

Viele glückliche Winter lang begleitete uns der kleine DS1820 hinaus in Frost und Eis, und wir fuhren glänzende Erfolge mit ihm ein. Selbst die gelehrten Chronisten aus dem tiefen Sibirien – die Forscher der fernen TUSUR-Akademie – setzten dem Gefährten in einer über zweijährigen Langzeitstudie ein Denkmal [6]. Zwei dicht beieinander liegende Sensoren wichen über all die Monate hinweg nicht mehr als die letzten drei winzigen Ziffernschritte voneinander ab, während ihr systematischer Fehler unbeirrt verharrte [6]. So taugte der bescheidene Wanderer als echtes Präzisionsinstrument mit unter 0,1 °C Abweichung – weit feiner als die vorsichtigen 0,5 °C seiner Schöpfer [6]. Eine goldene Zeit schien angebrochen.

---

## The Bad – Risse im Kristall und ein Flickenteppich

Doch jeder lange Wintermarsch offenbart irgendwann die Schattenseiten der Weggefährten. Unmerklich schlich sich **The Bad** in unsere Chroniken ein. Einzelne Sensoren begannen auszureißen, ihre Genauigkeit geriet ins Zwielicht, und in unseren Werkstätten entbrannte eine fieberhafte Spurensuche.

War es ein verborgenes inneres Feuer, das die kleinen Gesellen in die Irre führte? Die Frage der **Eigenerwärmung** ließ uns nicht mehr ruhen. Ein Gedankenexperiment machte den Verdacht greifbar: In einem einzelnen, ideal isolierten Kubikzentimeter Wasser bei 1 °C erwärmt ein Sensor, der alle dreißig Sekunden für eine Sekunde erwacht und rund vier Milliwatt abgibt (bei typisch 1 mA bis 1,5 mA an 3,6 V [5]), allmählich genau jene Kälte, die er unverfälscht bezeugen sollte. Spätere Untersuchungen im arktischen Eis bestätigten die Spur: Bei rastloser Abfrage im Sekundentakt heizte sich der Chip um bis zu 0,06 °C selbst auf und bewahrte erst bei zehn Sekunden Ruhepause wieder kühlen Kopf [7].

Aber bald erkannten wir eine noch unbequemere Wahrheit: Unser treuer Begleiter war in Wirklichkeit kein einzelner Gefährte, sondern ein **Flickenteppich** aus wandelnden Gestalten. Und nach rund einem Jahrzehnt hatten seine Geschwister **DS18S20** und **DS18B20** seinen Platz eingenommen – sie sprachen zwar dieselbe 1-Wire-Zunge, trugen aber ein völlig neues Herz in sich [1, 2]. In einem ungewöhnlich offenen Sendschreiben hatte das Haus Dallas enthüllt, weshalb der Urvater weichen musste: Mechanische Spannungen im Silizium verzerrten seine Oszillatoren; Feuchtigkeit und die Hitze der Lötöfen konnten seinen inneren Kompass verstellen, ein Logikfehler ermöglichte plötzliche Sprünge [1].

Fortan arbeiteten die Nachfolger mit einer Bandabstands-Schaltung und einem Sigma-Delta-Wandler [1, 2]. Immer mehr Pergamente und Applikationsschriften füllten unsere Regale – doch die Ruhe trügte. Die Schrift AN247 verzeichnete einen neuen Spuk: In der Revision B7 konnte der Sensor beim Einschalten seine Kalibrierdaten verlieren und im Extremfall irre Werte verkünden – ein Fluch, der erst mit Revision C4 gebannt wurde [3, 4]. Und während manches offen in die Annalen einging, blieb anderes im Dunkeln: Ab dem Herbst 2016 veränderten sich bei originalen DS18B20 plötzlich die verborgenen Trim2-Abgleichwerte, obwohl außen noch immer dieselbe vertraute Rune „C4“ prangte [8].

---

## The Ugly – Die Schattenarmee der Doppelgänger

Als wäre die Sippe nicht längst verworren genug gewesen, tauchten schließlich dunkle Gestalten aus dem Osten auf – **The Ugly**. Über die Handelswege strömte eine Flut von **Klonen aus dem Reich der Mitte** auf den Markt [8]. Sie trugen die Namen der echten Sippe wie geraubte Wappen, doch oft nur bloßer Aufdruck statt feiner Laser-Inschrift zierte ihre Hüllen [8]. Ein beharrlicher Chronist brach über tausend dieser Wesen auf und legte ein Schattenreich aus über sieben Klon-Familien frei [8]. Manche zogen im parasitären Betrieb die Datenleitung in den Abgrund, andere übersäten Messreihen mit Rauschen und Fehlern [8].

Um das Jahr 2017 befanden die Werkstätten von **GEOprecision** diese Geschichte endgültig zu unübersichtlich, zu verworren und zu kritisch geworden. Zu viele unsichtbare Revisionen, zu viele Doppelgänger, zu viele Geheimnisse unter einem kleinen schwarzen Mäntelchen mit 3 silbernen Beinchen. Wir blickten ein letztes Mal dankbar auf die vielen Winter zurück – und verabschiedeten uns von den Gefährten.

> **Und hier endete unsere gemeinsame Reise mit den Gefährten aus dem Hause Dallas. Und wir sind nun umgestiegen und blicken auf zu neuen Zielen, zu Platin.**

---

## Ausblick auf das nächste Kapitel – Der Aufbruch ins Platin-Zeitalter

Wenn sich im kommenden Winter das nächste Kapitel unserer Reisebeschreibung öffnet, weicht der Nebel fremder Halbleiter-Orakel dem klaren Glanz eines edlen Metalls. Lange Zeit war Platin für schlanke Temperaturmessketten ein ferner Traum geblieben. Zu groß und zu teuer war der Aufwand für deren Messung. Und doch, während wir noch mit dem Flickenteppich aus Dallas rangen, schrumpften hochpräzise Analog-Digital-Wandler auf winzige Maße zusammen – feinfühlig genug, um direkt in jedem digitalen Messknoten unserer schlanken **2Wire-Thermistor-Strings** an der Seite von echten **Pt100-Elementen** ihren Dienst anzutreten [10].

Damit kehrte die Herrschaft über die Messkette endlich in unsere eigenen Hände zurück. Die Kalibrierung bleibt direkt am einzelnen Messpunkt gespeichert, und der temperaturabhängige Widerstand von Platin folgt einer wohlbekannten, normierten Kennlinie statt undokumentierten Silizium-Revisionen [10]. Anregungsstrom, Messdauer und Eigenerwärmung liegen nicht mehr in einer fremden Blackbox, sondern in unserer Kontrolle. Zwar ist auch Platin nicht gänzlich frei von Drift, doch die physikalischen Zusammenhänge sind offen, glasklar und jederzeit überprüfbar – genau das rechte Rüstzeug für unsere nächste Expedition hinaus in Frost und Schnee.

---

## Quellen und Literatur

1. **Dallas Semiconductor (2000):** *Weather Station Posting*, 07.03.2000, S. 1–6.  
   [https://www.digitemp.com/docs/ds1820-report.pdf](https://www.digitemp.com/docs/ds1820-report.pdf)
2. **Maxim Integrated / Analog Devices (2009):** *AN4377: Comparison of the DS18B20 and DS18S20 1-Wire Digital Thermometers*, 18.03.2009.  
   [https://www.analog.com/en/resources/design-notes/1wire-protocol-pdf-of-ds18s20-vs-ds18b20-digital-themormeters.html](https://www.analog.com/en/resources/design-notes/1wire-protocol-pdf-of-ds18s20-vs-ds18b20-digital-themormeters.html)
3. **Dallas/Maxim (2004):** *AN247: DS18x20 EEPROM Corruption Issue* (Archivkopie).  
   [https://www.mikrocontroller.net/attachment/597497/AN247.pdf](https://www.mikrocontroller.net/attachment/597497/AN247.pdf)
4. **Analog Devices / Maxim:** *FAQ zur Korrektur des EEPROM-Fehlers in Revision C4*.  
   [https://ez.analog.com/dsp/otherdsp/a/documents/do19740/does-the-c4-revision-of-the-ds18b20-need-trim-calibration-as-described-in-an247](https://ez.analog.com/dsp/otherdsp/a/documents/do19740/does-the-c4-revision-of-the-ds18b20-need-trim-calibration-as-described-in-an247)
5. **Maxim Integrated / Analog Devices (2019):** *DS18B20 – Programmable Resolution 1-Wire Digital Thermometer*, Datenblatt Rev. 6.  
   [https://www.analog.com/media/en/technical-documentation/data-sheets/ds18b20.pdf](https://www.analog.com/media/en/technical-documentation/data-sheets/ds18b20.pdf)
6. **Suchkova, L. I., Hussein, H. M., Yakunin, M. A., & Yakunin, A. G. (2015):** *Study of long-term stability parameters of thermal sensors DS18B20*, Доклады ТУСУРа (Proceedings of TUSUR), Nr. 1 (35), März 2015, S. 46.
7. **Petrich, C., Sæther, I., Dang, N. P., Kleven, Ø., & O’Sadnick, M. (2020):** *A Note on Remote Temperature Measurements with DS18B20 Digital Sensors*, 25th IAHR International Symposium on Ice, Trondheim, 23.–25. November 2020.  
   [https://www.sintef.no/en/publications/publication/1856736/](https://www.sintef.no/en/publications/publication/1856736/) | [https://hdl.handle.net/11250/2716073](https://hdl.handle.net/11250/2716073)
8. **Petrich, C. (2019–2024):** *counterfeit_DS18B20 – How to tell original from fake DS18B20 temperature sensors* (Projektbericht / GitHub-Repository).  
   [https://github.com/cpetrich/counterfeit_DS18B20](https://github.com/cpetrich/counterfeit_DS18B20)
9. **joembedded.de:** *The Good, the Bad and the Ugly* (Hintergrundartikel).  
   [https://joembedded.de/?p=135](https://joembedded.de/?p=135)
10. **GEOprecision GmbH:** *Digital Thermistor Strings & Sensor Chains (2Wire-System, Pt100/Pt1000)*.  
    [https://thermistor-string.com/](https://thermistor-string.com/)