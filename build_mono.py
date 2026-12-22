"""Build monospaced versions of the blackletter fonts in this folder.

Every glyph gets the same advance width (the cell). Glyphs whose original
advance is wider than the cell are condensed horizontally (vertical strokes
thin proportionally); narrower glyphs are centred in the cell. Works for both
TrueType (glyf) and OpenType/CFF sources.

Usage:
  python build_mono.py                    build every target in TARGETS
  python build_mono.py SRC OUT FAMILY CELL   build one font
"""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

HERE = Path(__file__).parent
OUT_DIR = HERE / "mono"

# All Deutsch-Gotisch styles share one cell so they can be layered and swapped
# without reflowing (Outline sits exactly on Heavy).
DG_CELL = 540
TARGETS = [
    ("FetteDeutscheSchrift.ttf", "FetteDeutscheMono.ttf", "Fette Deutsche Mono", 440),
    ("deutsch-gotisch/Deutsch-Gotisch.otf", "DeutschGotischMono.otf", "Deutsch-Gotisch Mono", DG_CELL),
    ("deutsch-gotisch/Deutsch-Gotisch-Heavy.otf", "DeutschGotischMono-Heavy.otf", "Deutsch-Gotisch Mono Heavy", DG_CELL),
    ("deutsch-gotisch/Deutsch-Gotisch-Outline.otf", "DeutschGotischMono-Outline.otf", "Deutsch-Gotisch Mono Outline", DG_CELL),
    ("deutsch-gotisch/Deutsch-Gotisch-Shadow.otf", "DeutschGotischMono-Shadow.otf", "Deutsch-Gotisch Mono Shadow", DG_CELL),
]


def build(src, out, family, cell):
    font = TTFont(src, recalcTimestamp=False)
    gs = font.getGlyphSet()
    hmtx = font["hmtx"]
    is_cff = "CFF " in font
    if is_cff:
        cff = font["CFF "].cff
        top = cff.topDictIndex[0]
        private = top.Private
        nominal = getattr(private, "nominalWidthX", 0)

    new = {}
    for name in font.getGlyphOrder():
        adv = hmtx[name][0]
        bp = BoundsPen(gs)
        gs[name].draw(bp)
        empty = bp.bounds is None or adv == 0
        sx = 1.0 if empty else min(1.0, cell / adv)
        # Centre the scaled advance box; overhangs (Q tail, long s) survive.
        dx = 0 if empty else (cell - adv * sx) / 2
        t = (sx, 0, 0, 1, dx, 0)

        nb = BoundsPen(None)
        gs[name].draw(TransformPen(nb, t)) if not empty else None
        lsb = round(nb.bounds[0]) if nb.bounds else 0

        if is_cff:
            pen = T2CharStringPen(cell - nominal, None)  # width is stored relative to nominalWidthX
            if not empty:
                gs[name].draw(TransformPen(pen, t))
            new[name] = (pen.getCharString(private=private, globalSubrs=cff.GlobalSubrs), lsb)
        else:
            pen = TTGlyphPen(None)  # decomposes composites as it draws
            if not empty:
                gs[name].draw(TransformPen(pen, t))
            new[name] = (pen.glyph(), lsb)

    for name, (g, lsb) in new.items():
        if is_cff:
            top.CharStrings[name] = g
        else:
            font["glyf"][name] = g
        hmtx[name] = (cell, lsb)

    if is_cff:
        top.isFixedPitch = 1
        top.FamilyName = top.FullName = family
        ps = family.replace(" ", "").replace("-", "") + "-Regular"
        cff.fontNames[0] = ps
    else:
        glyf = font["glyf"]
        for glyph_name, glyph in glyf.glyphs.items():
            glyph.recalcBounds(glyf)
            if glyph.numberOfContours:
                hmtx[glyph_name] = (cell, glyph.xMin)
        ps = family.replace(" ", "").replace("-", "") + "-Regular"
        # Old hinting and device tables are invalid after reshaping; drop them.
        for tag in ("fpgm", "prep", "cvt ", "hdmx", "VDMX", "LTSH", "PCLT"):
            if tag in font:
                del font[tag]
        font["maxp"].maxSizeOfInstructions = 0
        if "gasp" in font:
            font["gasp"].gaspRange = {0xFFFF: 0x000F}

    font["post"].isFixedPitch = 1
    font["OS/2"].xAvgCharWidth = cell
    font["OS/2"].panose.bProportion = 9  # monospaced
    font["hhea"].advanceWidthMax = cell

    name = font["name"]
    for rec in list(name.names):
        args = (rec.platformID, rec.platEncID, rec.langID)
        if rec.nameID in (1, 4, 16, 18):
            name.setName(family, rec.nameID, *args)
        elif rec.nameID == 3:
            name.setName(f"{ps};mono{cell}", 3, *args)
        elif rec.nameID == 6:
            name.setName(ps, 6, *args)
    name.setName(f"Monospaced derivative of {Path(src).name} ({cell}/1000 em cell). "
                 "Original digitized by Dieter Steffmann.", 10, 3, 1, 0x409)

    OUT_DIR.mkdir(exist_ok=True)
    font.save(OUT_DIR / out)
    print(f"Erstellt: mono/{out} (Zeichenbreite {cell})")


if __name__ == "__main__":
    if len(sys.argv) == 5:
        try:
            cell = int(sys.argv[4])
        except ValueError:
            sys.exit("CELL muss eine ganze Zahl zwischen 1 und 32767 sein.")
        if not 1 <= cell <= 32767:
            sys.exit("CELL muss eine ganze Zahl zwischen 1 und 32767 sein.")
        build(HERE / sys.argv[1], sys.argv[2], sys.argv[3], cell)
    elif len(sys.argv) == 1:
        missing = [src for src, *_ in TARGETS if not (HERE / src).is_file()]
        if missing:
            sys.exit("Fehlende Quelldateien:\n  " + "\n  ".join(missing))
        for src, out, family, cell in TARGETS:
            build(HERE / src, out, family, cell)
    else:
        sys.exit("Aufruf: python build_mono.py [SRC OUT FAMILY CELL]")
