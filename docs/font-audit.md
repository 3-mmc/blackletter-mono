# Font audit

All five builds have a single advance width, preserve their source Unicode mappings, and register as monospaced in Fontconfig. Every face maps all 95 printable ASCII characters, German umlauts, lowercase `ß`, long `ſ`, and a selection of Western European accented letters. The glyph counts below are Unicode mappings and include spaces and aliases.

| Face | Mapped characters | Advance | Best use from the specimen |
| --- | ---: | ---: | --- |
| Deutsch-Gotisch Mono | 252 | 540 | Terminal prompts, headings, and short shell sessions |
| Deutsch-Gotisch Mono Heavy | 251 | 540 | A slightly denser treatment for the same grid |
| Deutsch-Gotisch Mono Outline | 251 | 540 | Large display text and overlays with Heavy |
| Deutsch-Gotisch Mono Shadow | 251 | 540 | Large display text, where the shadow stays distinct |
| Fette Deutsche Mono | 254 | 440 | Tight display settings with more ornate forms |

## Priorities for a terminal cut

1. **Keep `Q` inside the Fette cell.** Its outline reaches about unit 693 in a 440-unit cell, more than half a cell into the next column. Keep the long tail in display text and shorten it for a terminal cut. Check `QQ`, `Q_`, and highlighted selections. Heavy and Outline also have smaller overhangs on glyphs such as `F`, `7`, and `u`.
2. **Tune punctuation at 14–18 px.** The double-stroke hyphen is hard to distinguish from `=` at these sizes. Compare `0/O`, `1/I/l`, brackets, and the pipe in the same row. Strengthen strokes where counters close or fine details disappear. Outline and Shadow are especially faint at terminal sizes.
3. **Add the missing terminal characters.** Start with `€`, `ẞ`, `←↑→↓`, light box drawing `─│┌┐└┘├┤┬┴┼`, and block/shade characters `█▀▄▌▐░▒▓`. All five faces currently lack combining accents, so also check decomposed accents and attachment in the target terminal.
4. **Match Deutsch-Gotisch baselines for style swapping.** All four faces share the same horizontal advance. Heavy and Outline also share the same ascent, descent, and line gap. Regular and Shadow carry different vertical metrics, so switching styles can change row height. Measure the tall accents and descenders before choosing shared metrics. [OpenType horizontal metrics](https://learn.microsoft.com/typography/opentype/spec/hhea)

The audit used FontTools for character maps and outline bounds, Fontconfig for monospace detection, and FreeType via Pillow for visual samples from 14 to 52 px. Terminal-specific clipping and fallback depend on the terminal renderer.
