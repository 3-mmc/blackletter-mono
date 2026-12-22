# Blackletter Mono

Fünf gebrochene Schriften mit fester Zeichenbreite. Grundlage sind Dieter Steffmanns Digitalisierungen von Deutsch-Gotisch und Rudolf Kochs Fetter deutscher Schrift.

![Deutsch-Gotisch Terminal in einer Shell mit ausgerichteten Dateinamen, deutschen Sonderzeichen, Pfeilen und einem Rahmen aus Linienzeichen.](docs/terminal-specimen.png)

## Herunterladen und installieren

Melde dich bei GitHub an und wähle **Code → Download ZIP**, um alle Schriften zu laden. Für die Shell sind **Deutsch-Gotisch Terminal** und **Fette Deutsche Terminal** die Ausgangspunkte. Outline und Shadow kommen bei größeren Schriftgraden besser zur Geltung.

| Schnitt | Zeichenbreite je 1.000 Einheiten | Terminal | Display |
| --- | ---: | --- | --- |
| Deutsch-Gotisch | 540 | [OTF](Terminal/DeutschGotischTerminal.otf?raw=true) | [OTF](DeutschGotischmono/DeutschGotischMono.otf?raw=true) |
| Deutsch-Gotisch Heavy | 540 | [OTF](Terminal/DeutschGotischTerminal-Heavy.otf?raw=true) | [OTF](DeutschGotischmono/DeutschGotischMono-Heavy.otf?raw=true) |
| Deutsch-Gotisch Outline | 540 | [OTF](Terminal/DeutschGotischTerminal-Outline.otf?raw=true) | [OTF](DeutschGotischmono/DeutschGotischMono-Outline.otf?raw=true) |
| Deutsch-Gotisch Shadow | 540 | [OTF](Terminal/DeutschGotischTerminal-Shadow.otf?raw=true) | [OTF](DeutschGotischmono/DeutschGotischMono-Shadow.otf?raw=true) |
| Fette Deutsche | 440 | [TTF](Terminal/FetteDeutscheTerminal.ttf?raw=true) | [TTF](DeutschGotischmono/FetteDeutscheMono.ttf?raw=true) |

Öffne die Schrift unter macOS in der Schriftsammlung und wähle **Installieren**. Unter Windows findest du **Installieren** im Kontextmenü der Datei. Unter Linux kannst du die Schrift mit der Schriftverwaltung öffnen oder die Terminal-Schnitte aus dem entpackten Repository installieren.

```sh
mkdir -p ~/.local/share/fonts/blackletter-mono
cp Terminal/*.otf Terminal/*.ttf ~/.local/share/fonts/blackletter-mono/
fc-cache -f ~/.local/share/fonts/blackletter-mono
```

Wähle anschließend **Deutsch-Gotisch Terminal** in den Schrifteinstellungen deines Terminalprogramms. Mit diesem Beispiel kannst du die Zeichen direkt vergleichen.

```sh
printf '%s\n' '┌────────────────────────────┐' \
  '│  0O  1Il  [] {}  - =  ≠    │' \
  '│  ÄÖÜ äöü ß ẞ € ←↑→↓ ░▒▓█   │' \
  '└────────────────────────────┘'
printf '%s\n' $'Fette Deutsche: QQ_ | Ä A\u0308 | q\u0301'
```

## Schriftprobe im Vergleich

### Ursprüngliche Display-Schnitte

![Zeichenprobe der fünf Display-Schnitte mit Q, O und Null, I, Eins und l, Satzzeichen und gebrochenen Versalien.](docs/glyphen-vorher.png)

### Neue Terminal-Schnitte

![Vergleichsprobe der fünf Terminal-Schnitte mit kürzerem Q, gepunkteter Null, deutlicheren Satzzeichen und neuen Symbolen.](docs/glyphen-nachher.png)

Der Schweif des `Q` bleibt bei Fette Deutsche in seiner Zelle. Ein Punkt unterscheidet die Null vom `O`, der Fuß die Eins vom kleinen `l`. Der Bindestrich hat einen Strich, das Gleichheitszeichen zwei. Hinzu kommen unter anderem `€`, `ẞ`, Pfeile, Rahmen- und Blockzeichen sowie kombinierende Akzente. Die vier Deutsch-Gotisch-Schnitte teilen sich nun die vertikalen Metriken. [Zum Prüfbericht](docs/font-audit.md)

## Schriften bauen

Die Terminal-Schnitte entstehen aus den fünf mitgelieferten Display-Schnitten und werden unter `Terminal/` gespeichert.

```sh
uv run --no-project --with fonttools==4.69.1 python build_terminal.py
```

Für den ursprünglichen Monospace-Bau erwartet `build_mono.py` die Datei `FetteDeutscheSchrift.ttf` im Projektverzeichnis und die vier Dateien `Deutsch-Gotisch*.otf` unter `deutsch-gotisch/`. Mit den Quelldateien und der entsprechenden Erlaubnis erzeugt der folgende Aufruf die Display-Schnitte unter `mono/`.

```sh
uv run --no-project --with fonttools==4.69.1 python build_mono.py
```

## Herkunft und Lizenz

Die Originaldateien nennen Typographer Mediengestaltung (2002), Dieter Steffmann für Digitalisierung und Hinting sowie Rudolf Koch für den Entwurf der Fetten deutschen Schrift. Die fünf Quelldateien stimmen bytegenau mit den Downloads von 1001 Fonts überein. [Deutsch-Gotisch](https://www.1001fonts.com/deutsch-gotisch-font.html) · [Fette deutsche Schrift](https://www.1001fonts.com/fette-deutsche-schrift-font.html)

Steffmann beschreibt in seinem Profil die freie kommerzielle Nutzung seiner Schriften. Die FFC-Lizenz in den beiden Downloadarchiven verlangt für Änderungen und Veröffentlichungen eine schriftliche Erlaubnis. Dieses private Repository dient dem Abgleich zwischen eigenen Geräten. [Steffmanns Profil](https://www.1001fonts.com/users/steffmann/) · [FFC-Lizenz](https://www.1001fonts.com/licenses/ffc.html)
