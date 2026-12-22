# Prüfbericht zu Blackletter Mono

Alle zehn Schriftdateien decken die 95 druckbaren ASCII-Zeichen sowie deutsche Umlaute, `ß` und das lange `ſ` ab. Die Terminal-Schnitte übernehmen alle Zeichenzuordnungen ihrer jeweiligen Grundlage. Sie ergänzen je 73 oder 74 Unicode-Zeichen. Die Anzahl zählt Unicode-Zuordnungen einschließlich Leerzeichen und Aliasen.

| Schnitt | Zeichenbreite | Display | Terminal |
| --- | ---: | ---: | ---: |
| Deutsch-Gotisch | 540 | 252 | 326 |
| Deutsch-Gotisch Heavy | 540 | 251 | 325 |
| Deutsch-Gotisch Outline | 540 | 251 | 325 |
| Deutsch-Gotisch Shadow | 540 | 251 | 325 |
| Fette Deutsche | 440 | 254 | 327 |

## Anpassungen für das Terminal

- **Zellgrenzen.** Beim ursprünglichen Fette-`Q` reicht der Schweif bis ungefähr Einheit 693. In der Terminal-Fassung endet er bei 432 und damit vor der Zellgrenze bei 440. Kleine Überhänge anderer druckbarer ASCII-Zeichen wurden ebenfalls eingepasst.
- **Lesbarkeit.** Der Bindestrich besteht aus einem Balken. Gleichheitszeichen, Minuszeichen, spitze und eckige Klammern sowie der senkrechte Strich haben kräftigere Konturen. Null und Eins sind durch Punkt und Fuß leichter zu unterscheiden. Die neu gezeichneten Nutzzeichen sind auch in Outline und Shadow gefüllt.
- **Zeichensatz.** Die Terminal-Schnitte enthalten `€`, `ẞ`, `≠`, die vier Richtungspfeile, je elf einfache leichte und kräftige Rahmenzeichen sowie alle 32 Block- und Schattierungszeichen. Weitere Rahmenformen wie Doppellinien hängen vom Ersatzfont oder vom Terminalprogramm ab.
- **Akzente.** 13 häufige kombinierende Akzente haben Nullbreite und Anker für lateinische Buchstaben. Das erlaubt sowohl vorkomponierte Zeichen wie `ä` als auch Folgen wie `q́`.
- **Zeilenhöhe.** Die vier Deutsch-Gotisch-Terminal-Schnitte verwenden dieselbe Grundlinie und Zeilenhöhe. Die größere Zeilenhöhe gibt hohen Akzenten und Unterlängen Platz. Fette Deutsche hat eigene vertikale Metriken für seine kompakteren Formen. Die Rahmen- und Blockzeichen reichen bis zu den jeweiligen Zellgrenzen. [OpenType-Metriken](https://learn.microsoft.com/typography/opentype/spec/hhea)

## Prüfungen

Der Zeichensatz, die Konturgrenzen und die Metriken wurden mit FontTools geprüft. Fontconfig erkennt alle fünf Terminal-Schnitte als dicktengleich. Die Sichtprüfung bei kleinen Schriftgraden verwendet FreeType. Die Akzentpositionierung wurde mit HarfBuzz geprüft. Ob Rahmen pixelgenau anschließen und wie kräftig dünne Striche erscheinen, hängt auch von Schriftgröße, Skalierung und Terminalprogramm ab. Outline und Shadow eignen sich weiterhin besonders für größere Schriftgrade.
