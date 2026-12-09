# Dallas – A Traveller’s Tale
*A winter chronicle of thirty years spent crafting temperature sensor strings*

> This account comes to you in an unusual guise, though it rests on careful research. May you find as much pleasure as discovery in the science of this tale.  
> *Yours, the chronicler of the Winter Archive.*

---

Some thirty winters ago, in the workshops of **GEOprecision**, our guild of temperature sensor string makers, measuring the cold was still a laborious craft. Deep in permafrost boreholes, beneath glaciers, in lakes and in dykes, we set out to coax the Earth's temperature profile from it, layer by layer [10]. For years we had worked with heavy analogue cables whose faint signals had to contend with line resistance and corroded contacts. Then one day a small, unassuming traveller in a black cloak stepped up to our winter campfire. He would be our companion for decades. As in the old legends of the borderlands, the journey would prove to be an epic with three faces: **The Good, the Bad and the Ugly** [9].

---

## The Good – The Ingenious Outsider

In the beginning there was the good, and its name was **DS1820**. This ingenious outsider came from a distant crystal forge, the house of Dallas Semiconductor, and broke the old rules with an elegance all its own [1]. Where once we had whispered analogue voltages down endless lengths of cable, the newcomer needed only a single strand for data, the 1-Wire bus. Within its own crystal heart it stamped the temperature into digital characters that held their meaning. Neither a long cable nor a weathered connector could distort its message.

For many happy winters the little DS1820 went out with us into the ice and frost, and served us splendidly. Even the learned chroniclers of faraway Siberia, researchers at TUSUR, recorded its achievements in a study lasting more than two years [6]. Throughout those months, the readings of two sensors placed close together stayed within three increments of the last digit of each other, while their systematic error held steady [6]. Our modest traveller proved its worth as a precision instrument, with a deviation of less than 0.1 °C, well inside the cautious 0.5 °C quoted by its makers [6]. A golden age seemed to have begun.

---

## The Bad – Cracks in the Crystal and a Patchwork of Parts

Every long winter march eventually reveals the failings of one's companions. Almost unnoticed, **the bad** crept into our chronicles. Individual sensors began to stray. Their accuracy came into question, and in our workshops the hunt for clues began in earnest.

Was there some hidden fire within these little fellows that led them astray? We could not put the question of **self-heating** to rest. A thought experiment gave our suspicions shape. Imagine a single, perfectly insulated cubic centimetre of water at 1 °C. Once every thirty seconds a sensor wakes for a second and gives off roughly four milliwatts, typically drawing 1 mA to 1.5 mA at 3.6 V [5]. Little by little it warms the very water whose temperature it is meant to report. Later work in the Arctic ice confirmed the clue. When queried every second, the chip warmed itself by as much as 0.06 °C. Only with ten seconds between readings did it keep a cool head again [7].

Soon we uncovered a more uncomfortable truth. The trusty companion we thought we knew was a **patchwork** of changing forms. After about a decade its siblings, the **DS18S20** and the **DS18B20**, had taken its place. They spoke the same 1-Wire tongue, yet each carried an entirely new heart [1, 2]. In a remarkably candid letter, the house of Dallas had explained why the original had to go. Mechanical stress in the silicon put its oscillators out of tune. Moisture and the heat of soldering ovens could throw off its inner compass, and a logic error could make its readings jump [1].

The successors now used a bandgap circuit and a sigma-delta converter [1, 2]. Our shelves filled with fresh scrolls and application notes. The quiet was deceptive. Application note AN247 recorded a new apparition. A revision B7 sensor could lose its calibration data at power-up and, in extreme cases, give wildly implausible readings. Only revision C4 finally broke that spell [3, 4]. Some changes found their way into the annals. Others stayed in the dark. From the autumn of 2016, the hidden Trim2 calibration values in genuine DS18B20 sensors suddenly changed, although their cases still bore the familiar rune “C4” [8].

---

## The Ugly – A Shadow Army of Doubles

As if the family were not tangled enough, shadowy figures appeared from the east: **the ugly**. The trade routes brought a flood of **clones from China** to market [8]. They wore the names of the genuine family like stolen coats of arms, though their cases often bore a plain printed label in place of fine laser lettering [8]. One persistent chronicler cracked open more than a thousand of these creatures and uncovered a hidden realm of over seven families of clones [8]. In parasite-power mode some dragged the data line down. Others littered the measurements with noise and errors [8].

By about 2017, those of us in the workshops of **GEOprecision** felt that this tale had grown too tangled to follow and the stakes too high. So many invisible revisions, so many doubles, so many secrets beneath a little black cloak with three silver legs. We looked back with gratitude on all those winters together and bid our companions farewell.

> **Here our journey with the companions from the house of Dallas came to an end. We have taken a different road, and our eyes are on a new destination: platinum.**

---

## A Glimpse of the Next Chapter – The Dawn of the Platinum Age

When the next chapter of our travels opens in the coming winter, the mist around those distant semiconductor oracles will lift to reveal the clear gleam of a noble metal. For years platinum had been a distant dream for slender temperature sensor strings. Measuring it took too much equipment and cost too much. Yet even as we were wrestling with the Dallas patchwork, high-precision analogue-to-digital converters were growing smaller. They had become tiny enough, and sensitive enough, to serve alongside genuine **Pt100 elements** at every digital measuring node in our slender **2Wire thermistor strings** [10].

With that, control of the sensor string passed back into our hands. Each measuring point holds its own calibration data. The electrical resistance of platinum follows a familiar, standardised curve as its temperature changes, and we can read that curve without having to unravel undocumented revisions to the silicon [10]. The excitation current, the measurement time and the self-heating are now ours to control. Platinum too can drift. But the physics is out in the open, clear and there for us to check whenever we choose. Just the equipment we need for our next expedition into the frost and snow.

---

## Sources and Further Reading

1. **Dallas Semiconductor (2000):** *Weather Station Posting*, 7 March 2000, pp. 1–6.  
   [https://www.digitemp.com/docs/ds1820-report.pdf](https://www.digitemp.com/docs/ds1820-report.pdf)
2. **Maxim Integrated / Analog Devices (2009):** *AN4377: Comparison of the DS18B20 and DS18S20 1-Wire Digital Thermometers*, 18 March 2009.  
   [https://www.analog.com/en/resources/design-notes/1wire-protocol-pdf-of-ds18s20-vs-ds18b20-digital-themormeters.html](https://www.analog.com/en/resources/design-notes/1wire-protocol-pdf-of-ds18s20-vs-ds18b20-digital-themormeters.html)
3. **Dallas/Maxim (2004):** *AN247: DS18x20 EEPROM Corruption Issue* (archived copy).  
   [https://www.mikrocontroller.net/attachment/597497/AN247.pdf](https://www.mikrocontroller.net/attachment/597497/AN247.pdf)
4. **Analog Devices / Maxim:** *FAQ on the EEPROM fix in revision C4*.  
   [https://ez.analog.com/dsp/otherdsp/a/documents/do19740/does-the-c4-revision-of-the-ds18b20-need-trim-calibration-as-described-in-an247](https://ez.analog.com/dsp/otherdsp/a/documents/do19740/does-the-c4-revision-of-the-ds18b20-need-trim-calibration-as-described-in-an247)
5. **Maxim Integrated / Analog Devices (2019):** *DS18B20 – Programmable Resolution 1-Wire Digital Thermometer*, data sheet, rev. 6.  
   [https://www.analog.com/media/en/technical-documentation/data-sheets/ds18b20.pdf](https://www.analog.com/media/en/technical-documentation/data-sheets/ds18b20.pdf)
6. **Suchkova, L. I., Hussein, H. M., Yakunin, M. A., & Yakunin, A. G. (2015):** *Study of long-term stability parameters of thermal sensors DS18B20*, Доклады ТУСУРа (Proceedings of TUSUR), no. 1 (35), March 2015, p. 46.
7. **Petrich, C., Sæther, I., Dang, N. P., Kleven, Ø., & O’Sadnick, M. (2020):** *A Note on Remote Temperature Measurements with DS18B20 Digital Sensors*, 25th IAHR International Symposium on Ice, Trondheim, 23–25 November 2020.  
   [https://www.sintef.no/en/publications/publication/1856736/](https://www.sintef.no/en/publications/publication/1856736/) | [https://hdl.handle.net/11250/2716073](https://hdl.handle.net/11250/2716073)
8. **Petrich, C. (2019–2024):** *counterfeit_DS18B20 – How to tell original from fake DS18B20 temperature sensors* (project report and GitHub repository).  
   [https://github.com/cpetrich/counterfeit_DS18B20](https://github.com/cpetrich/counterfeit_DS18B20)
9. **joembedded.de:** *The Good, the Bad and the Ugly* (background article).  
   [https://joembedded.de/?p=135](https://joembedded.de/?p=135)
10. **GEOprecision GmbH:** *Digital Thermistor Strings & Sensor Chains (2Wire-System, Pt100/Pt1000)*.  
    [https://thermistor-string.com/](https://thermistor-string.com/)
