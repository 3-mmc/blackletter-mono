"""Build the terminal cuts from the five existing display fonts."""

from pathlib import Path
import unicodedata

from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.pens.boundsPen import BoundsPen, ControlBoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import flagOverlapSimple

from build_mono import TARGETS
from terminal_glyphs import combining_marks, polygon, terminal_symbols


ROOT = Path(__file__).resolve().parent
DISPLAY = ROOT / "DeutschGotischmono"
TERMINAL = ROOT / "Terminal"


def draw_bounds(outline, pen_type=BoundsPen):
    pen = pen_type(None)
    outline.replay(pen)
    return pen.bounds


def fit_in_cell(outline, bounds, cell):
    left, _, right, _ = bounds
    if 0 <= left and right <= cell:
        return outline
    scale = min(1, (cell - 16) / (right - left))
    shift = max(8 - left * scale, min(0, cell - 8 - right * scale))
    pen = DecomposingRecordingPen(None)
    outline.replay(TransformPen(pen, (scale, 0, 0, 1, shift, 0)))
    return pen


def shorten_fette_q(font, name, cell):
    glyph = font["glyf"][name]
    # The bowl ends at x=431. Compress only the part of the tail that
    # extends right of x=360 below the baseline, leaving the bowl intact.
    for i, (x, y) in enumerate(glyph.coordinates):
        if x > 360 and y < 0:
            glyph.coordinates[i] = (round(360 + (x - 360) * (cell - 8 - 360) / (693 - 360)), y)
    glyph.recalcBounds(font["glyf"])


def write_outlines(font, outlines):
    hmtx = font["hmtx"]
    if "CFF " in font:
        cff = font["CFF "].cff
        top = cff[0]
        strings = top.CharStrings
        nominal_width = getattr(top.Private, "nominalWidthX", 0)
        for name, (outline, advance) in outlines.items():
            pen = T2CharStringPen(advance - nominal_width, None)
            outline.replay(pen)
            charstring = pen.getCharString(private=top.Private, globalSubrs=cff.GlobalSubrs)
            if name in strings:
                strings[name] = charstring
            else:
                strings.charStrings[name] = len(strings.charStringsIndex)
                strings.charStringsIndex.append(charstring)
                top.charset.append(name)
            hmtx[name] = advance, round(draw_bounds(outline)[0])
    else:
        order = font.getGlyphOrder().copy()
        glyf = font["glyf"]
        for name, (outline, advance) in outlines.items():
            if name not in glyf:
                order.append(name)
            pen = TTGlyphPen(None)
            outline.replay(pen)
            glyph = pen.glyph()
            if glyph.numberOfContours > 1:
                glyph.flags[0] |= flagOverlapSimple
            glyph.recalcBounds(glyf)
            glyf[name] = glyph
            hmtx[name] = advance, glyph.xMin
        font.setGlyphOrder(order)


def mark_positioning(font, mapping, marks, ascent, descent):
    features = ["languagesystem DFLT dflt;", "languagesystem latn dflt;"]
    glyphs = font.getGlyphSet()
    for char in marks:
        mark_class = "below" if unicodedata.combining(char) == 202 else "above"
        features.append(f"markClass {mapping[ord(char)]} <anchor 0 0> @{mark_class};")
    features.append("feature mark {")
    base_names = sorted({name for codepoint, name in mapping.items()
                         if unicodedata.name(chr(codepoint), "").startswith("LATIN ")
                         and unicodedata.category(chr(codepoint)).startswith("L")})
    for name in base_names:
        bounds = BoundsPen(glyphs)
        glyphs[name].draw(bounds)
        left, bottom, right, top = bounds.bounds
        x = round((left + right) / 2)
        above = min(round(top) + 24, ascent - 136)
        below = max(round(bottom) - 12, descent + 150)
        # The ogonek and cedilla use the same below-base attachment class.
        features.append(f"pos base {name} <anchor {x} {above}> mark @above "
                        f"<anchor {x} {below}> mark @below;")
    features.append("} mark;")
    original_gdef = font["GDEF"].table if "GDEF" in font else None
    addOpenTypeFeaturesFromString(font, "\n".join(features), tables={"GDEF", "GPOS"})
    if original_gdef is not None:
        gdef = font["GDEF"].table
        gdef.LigCaretList = original_gdef.LigCaretList
        gdef.GlyphClassDef.classDefs = (original_gdef.GlyphClassDef.classDefs |
                                       gdef.GlyphClassDef.classDefs)


def set_metadata(font, family, cap, ascent, descent, cell):
    ps_name = family.replace(" ", "").replace("-", "") + "-Regular"
    names = font["name"]
    replacements = {
        1: family, 2: "Regular", 3: f"{ps_name};1.100", 4: family,
        5: "Version 1.100", 6: ps_name, 16: family, 17: "Regular", 18: family,
    }
    for record in list(names.names):
        if record.nameID in replacements:
            names.setName(replacements[record.nameID], record.nameID,
                          record.platformID, record.platEncID, record.langID)
    description = (f"Terminal cut with a {cell}/1000 em cell. "
                   "Original digitized by Dieter Steffmann.")
    names.setName(description, 10, 3, 1, 0x409)
    font["head"].fontRevision = 1.1
    font["head"].macStyle &= ~0b11
    if "CFF " in font:
        cff = font["CFF "].cff
        top = cff[0]
        top.FamilyName = top.FullName = family
        top.version = "1.100"
        cff.fontNames[0] = ps_name

    hhea = font["hhea"]
    hhea.ascent, hhea.descent, hhea.lineGap = ascent, descent, 0

    os2 = font["OS/2"]
    os2.version = 4
    os2.fsSelection = (os2.fsSelection & ~0b111111) | 0b11000000
    os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap = ascent, descent, 0
    os2.usWinAscent, os2.usWinDescent = ascent, -descent
    os2.sxHeight = getattr(os2, "sxHeight", 497)
    os2.sCapHeight = cap
    os2.usDefaultChar = getattr(os2, "usDefaultChar", 0)
    os2.usBreakChar = 32
    os2.usMaxContext = 2
    os2.recalcUnicodeRanges(font)
    os2.recalcCodePageRanges(font)


def build_terminal(source, output, family, cell):
    with TTFont(source, recalcTimestamp=False) as font:
        cmap = font.getBestCmap().copy()
        fette = "glyf" in font
        # Per-cell drawing glyphs use these exact line boundaries.
        cap, ascent, descent = (673, 930, -225) if fette else (770, 1035, -305)
        if fette:
            shorten_fette_q(font, cmap[ord("Q")], cell)
        symbols = terminal_symbols(cell, cap, ascent, descent)
        marks = combining_marks()
        glyphs = font.getGlyphSet()
        outlines = {}
        for codepoint in range(33, 127):
            char = chr(codepoint)
            if char in symbols:
                continue
            name = cmap[codepoint]
            outline = DecomposingRecordingPen(glyphs)
            glyphs[name].draw(outline)
            bounds = draw_bounds(outline, ControlBoundsPen if fette else BoundsPen)
            if codepoint != ord("0") and 0 <= bounds[0] and bounds[2] <= cell:
                continue
            outline = fit_in_cell(outline, bounds, cell)
            if char == "0":
                left, bottom, right, top = draw_bounds(outline)
                x, y = (left + right) / 2, (bottom + top) / 2
                polygon(outline, [(x - 39, y), (x, y + 46), (x + 39, y), (x, y - 46)])
            outlines[name] = outline, cell

        for char, outline in (symbols | marks).items():
            codepoint = ord(char)
            name = cmap.setdefault(codepoint, f"uni{codepoint:04X}")
            outlines[name] = outline, 0 if char in marks else cell

        write_outlines(font, outlines)
        for subtable in font["cmap"].tables:
            if subtable.isUnicode():
                subtable.cmap.update({ord(char): cmap[ord(char)] for char in symbols | marks})
        mark_positioning(font, cmap, marks, ascent, descent)
        set_metadata(font, family, cap, ascent, descent, cell)
        font.save(output)
    print(f"Erstellt: {output.relative_to(ROOT)}")


def main():
    TERMINAL.mkdir(exist_ok=True)
    for _, filename, family, cell in TARGETS:
        build_terminal(DISPLAY / filename, TERMINAL / filename.replace("Mono", "Terminal"),
                       family.replace("Mono", "Terminal"), cell)


if __name__ == "__main__":
    main()
