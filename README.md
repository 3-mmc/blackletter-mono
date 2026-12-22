# Blackletter Mono

Five fixed-width adaptations of historical blackletter, based on Dieter Steffmann’s digitizations of Deutsch-Gotisch and Rudolf Koch’s Fette deutsche Schrift.

![A terminal specimen with aligned file sizes and names, German text, code punctuation, and samples of all five blackletter faces.](docs/terminal-specimen.png)

The terminal preview uses Deutsch-Gotisch Mono for every shell character. The file sizes and names align on its 540-unit grid. The strip below compares the five faces at the same text size.

## Download and install

Sign in to GitHub and use **Code → Download ZIP** to copy the whole set, or download a face below.

| Face | Cell per 1,000 units | Font file |
| --- | ---: | --- |
| Deutsch-Gotisch Mono | 540 | [Regular](DeutschGotischmono/DeutschGotischMono.otf?raw=true) |
| Deutsch-Gotisch Mono Heavy | 540 | [Heavy](DeutschGotischmono/DeutschGotischMono-Heavy.otf?raw=true) |
| Deutsch-Gotisch Mono Outline | 540 | [Outline](DeutschGotischmono/DeutschGotischMono-Outline.otf?raw=true) |
| Deutsch-Gotisch Mono Shadow | 540 | [Shadow](DeutschGotischmono/DeutschGotischMono-Shadow.otf?raw=true) |
| Fette Deutsche Mono | 440 | [Fette Deutsche](DeutschGotischmono/FetteDeutscheMono.ttf?raw=true) |

On macOS, open the file in Font Book and choose **Install**. On Windows, right-click the file and choose **Install**. On Linux, open the file in your desktop’s font installer or run the following from the extracted repository.

```sh
mkdir -p ~/.local/share/fonts/blackletter-mono
cp DeutschGotischmono/*.otf DeutschGotischmono/*.ttf ~/.local/share/fonts/blackletter-mono/
fc-cache -f ~/.local/share/fonts/blackletter-mono
```

Choose **Deutsch-Gotisch Mono** in your terminal’s font settings. Heavy is another option for shell text. Outline and Shadow show their detail at larger sizes. Paste this into a shell to compare alignment and commonly confused characters.

```sh
printf '%-20s %6s\n' 'Datei' 'Größe' 'Märchen.txt' '1.2K' 'Schriftprobe.txt' '4.8K'
printf '%s\n' '0O  1Il  [] {}  !=  ->' 'ÄÖÜ äöü ß ſ'
```

See the [font audit](docs/font-audit.md) for the glyph coverage, small-size legibility, and spacing issues.

## Build and provenance

The five checked-in fonts are the original conversion outputs. The included FontTools builder writes fresh outputs to `mono/`. It preserves the 540- and 440-unit cells, centers narrower glyphs, and condenses glyphs whose source advance exceeds the cell width.

The build expects `FetteDeutscheSchrift.ttf` beside `build_mono.py` and the four `Deutsch-Gotisch*.otf` originals under `deutsch-gotisch/`. With those inputs and permission to adapt them, run the following from the repository root.

```sh
uv run --no-project --with fonttools==4.69.1 python build_mono.py
```

The source font metadata credits Typographer Mediengestaltung, 2002, and Dieter Steffmann for digitization and hinting. The Fette deutsche Schrift metadata also credits Rudolf Koch for the original design. All five workspace source files match the fonts in the 1001 Fonts downloads byte for byte. The accompanying FFC license permits use and requires written permission for modification and publication. This private repository is for personal device sync. [Deutsch-Gotisch source](https://www.1001fonts.com/deutsch-gotisch-font.html) · [Fette deutsche Schrift source](https://www.1001fonts.com/fette-deutsche-schrift-font.html) · [FFC terms](https://www.1001fonts.com/licenses/ffc.html)
