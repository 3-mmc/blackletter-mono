"""Original outlines for the terminal punctuation, symbols, and marks."""

from fontTools.pens.recordingPen import RecordingPen


BOX_DIRECTIONS = ("LR", "UD", "DR", "DL", "UR", "UL", "UDR", "UDL", "DLR", "ULR", "UDLR")
LIGHT_BOX = "─│┌┐└┘├┤┬┴┼"
HEAVY_BOX = "━┃┏┓┗┛┣┫┳┻╋"


def polygon(pen, points, *, hole=False):
    area = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in
               zip(points, points[1:] + points[:1], strict=True))
    if (area > 0) != hole:
        points = points[::-1]
    pen.moveTo(points[0])
    for point in points[1:]:
        pen.lineTo(point)
    pen.closePath()


def rectangle(pen, left, bottom, right, top):
    polygon(pen, [(left, bottom), (left, top), (right, top), (right, bottom)])


def terminal_symbols(cell, cap, ascent, descent):
    """Return pen recordings at the face's cell width and baseline."""
    symbols = {}

    def pen(char):
        symbols[char] = RecordingPen()
        return symbols[char]

    def centered_bar(outline, width, y, thickness=78):
        rectangle(outline, (cell - width) / 2, y - thickness / 2,
                  (cell + width) / 2, y + thickness / 2)

    center = 320
    centered_bar(pen("-"), cell * 0.58, center)
    centered_bar(pen("−"), cell * 0.78, center)
    for char in "=≠":
        outline = pen(char)
        for y in (center - 88, center + 88):
            centered_bar(outline, cell * 0.72, y)
        if char == "≠":
            x = cell / 2
            polygon(outline, [(x - 145, center - 209), (x - 67, center - 209),
                              (x + 145, center + 209), (x + 67, center + 209)])

    x = cell / 2
    rectangle(pen("|"), x - 46, -125, x + 46, cap + 33)
    polygon(pen("1"), [(x - 150, 0), (x - 150, 80), (x - 48, 80),
                       (x - 48, cap - 235), (x - 150, cap - 288),
                       (x - 150, cap - 194), (x + 30, cap - 95),
                       (x + 53, cap - 95), (x + 53, 80),
                       (x + 144, 80), (x + 144, 0)])

    # Keep the mirrored brackets on the same center and stem width.
    for index, char in enumerate("[]"):
        bottom, top = -160, cap + 32
        points = [(x - 103, bottom), (x - 103, top), (x + 103, top),
                  (x + 103, top - 77), (x - 16, top - 77), (x - 16, bottom + 77),
                  (x + 103, bottom + 77), (x + 103, bottom)]
        if index:
            points = [(cell - px, py) for px, py in reversed(points)]
        polygon(pen(char), points)

    for index, char in enumerate("><"):
        points = [(x - 144, center + 202), (x + 144, center + 43),
                  (x + 144, center - 43), (x - 144, center - 202),
                  (x - 144, center - 101), (x + 73, center),
                  (x - 144, center + 101)]
        if index:
            points = [(cell - px, py) for px, py in reversed(points)]
        polygon(pen(char), points)

    # Angular shoulders carry through from the source capitals.
    euro = pen("€")
    polygon(euro, [(cell * a, cap * b) for a, b in (
        (.87, .87), (.70, 1), (.43, 1), (.20, .83), (.13, .65),
        (.13, .35), (.20, .17), (.43, 0), (.70, 0), (.88, .13),
        (.76, .25), (.63, .16), (.48, .16), (.35, .25), (.29, .40),
        (.29, .60), (.35, .75), (.48, .84), (.63, .84), (.76, .75),
    )])
    for level in (.40, .61):
        rectangle(euro, cell * .06, cap * level - 34, cell * .70, cap * level + 34)
    polygon(pen("ẞ"), [(cell * a, cap * b) for a, b in (
        (.10, 0), (.10, .78), (.31, 1), (.70, 1), (.90, .80),
        (.69, .57), (.88, .46), (.96, .29), (.90, .14), (.72, 0),
        (.49, 0), (.34, .10), (.34, .29), (.53, .17), (.66, .17),
        (.78, .28), (.74, .38), (.47, .51), (.47, .60), (.68, .80),
        (.61, .84), (.38, .84), (.29, .74), (.29, 0),
    )])

    for char, rotation in zip("→↑←↓", range(4)):
        # Rotate a right-facing arrow, leaving a little more room vertically.
        points = [(-1, -.19), (.28, -.19), (.28, -.76), (1, 0),
                  (.28, .76), (.28, .19), (-1, .19)]
        for _ in range(rotation):
            points = [(-py, px) for px, py in points]
        polygon(pen(char), [(x + px * cell * .40, center + py * 207) for px, py in points])

    midline = (ascent + descent) // 2
    for alphabet, half in ((LIGHT_BOX, 38), (HEAVY_BOX, 70)):
        for char, directions in zip(alphabet, BOX_DIRECTIONS, strict=True):
            outline = pen(char)
            # Horizontal and vertical strokes share a center square at joins.
            if "L" in directions or "R" in directions:
                rectangle(outline, 0 if "L" in directions else x - half,
                          midline - half, cell if "R" in directions else x + half,
                          midline + half)
            if "U" in directions or "D" in directions:
                rectangle(outline, x - half, descent if "D" in directions else midline - half,
                          x + half, ascent if "U" in directions else midline + half)

    def block(char, left, bottom, right, top):
        height = ascent - descent
        rectangle(pen(char), left * cell, descent + bottom * height,
                  right * cell, descent + top * height)

    block("▀", 0, .5, 1, 1)
    for eighth in range(1, 9):
        block(chr(0x2580 + eighth), 0, 0, 1, eighth / 8)
    for eighth in range(1, 8):
        block(chr(0x2590 - eighth), 0, 0, eighth / 8, 1)
    block("▐", .5, 0, 1, 1)
    block("▔", 0, .875, 1, 1)
    block("▕", .875, 0, 1, 1)
    for char, quadrants in zip("▖▗▘▙▚▛▜▝▞▟",
                              ("2", "3", "0", "023", "03", "012", "013", "1", "12", "123"),
                              strict=True):
        height = (ascent - descent) / 2
        outline = pen(char)
        for index in map(int, quadrants):
            left = index % 2 * x
            bottom = descent + (1 - index // 2) * height
            rectangle(outline, left, bottom, left + x, bottom + height)
    for char, density in zip("░▒▓", (1, 2, 3), strict=True):
        outline = pen(char)
        tile_height = (ascent - descent) / 8
        tile_width = cell / 4
        for row in range(8):
            for column in range(4):
                if ((0, 2), (3, 1))[row % 2][column % 2] < density:
                    left = column * tile_width
                    bottom = descent + row * tile_height
                    rectangle(outline, left, bottom, left + tile_width, bottom + tile_height)
    return symbols


def combining_marks():
    shapes = {
        "\u0300": [[(-118, 128), (-38, 128), (81, 0), (4, 0)]],
        "\u0301": [[(-81, 0), (38, 128), (118, 128), (-4, 0)]],
        "\u0302": [[(-130, 0), (-25, 123), (25, 123), (130, 0),
                   (53, 0), (0, 65), (-53, 0)]],
        "\u0303": [[(-136, 32), (-92, 106), (-29, 110), (47, 66),
                   (100, 110), (136, 66), (87, 8), (30, 3), (-48, 46), (-100, 0)]],
        "\u0304": [[(-136, 23), (-136, 85), (136, 85), (136, 23)]],
        "\u0306": [[(-136, 118), (-70, 118), (-52, 58), (52, 58), (70, 118),
                   (136, 118), (100, 29), (56, 0), (-56, 0), (-100, 29)]],
        "\u0307": [[(-43, 48), (0, 97), (43, 48), (0, 0)]],
        "\u0308": [[(-137, 48), (-92, 99), (-47, 48), (-92, 0)],
                   [(47, 48), (92, 99), (137, 48), (92, 0)]],
        "\u030a": [[(-83, 59), (-42, 121), (42, 121), (83, 59), (42, 0), (-42, 0)],
                   [(-25, 36), (25, 36), (42, 59), (25, 85), (-25, 85), (-42, 59)]],
        "\u030b": [[(-148, 0), (-65, 123), (8, 123), (-75, 0)],
                   [(7, 0), (90, 123), (163, 123), (80, 0)]],
        "\u030c": [[(-130, 123), (-53, 123), (0, 58), (53, 123), (130, 123),
                   (25, 0), (-25, 0)]],
        "\u0327": [[(-13, 4), (62, 4), (24, -50), (83, -67), (73, -119),
                   (33, -147), (-62, -147), (-82, -102), (-7, -111),
                   (13, -90), (-43, -71)]],
        "\u0328": [[(18, 4), (91, 4), (46, -56), (51, -94), (107, -77),
                   (126, -119), (57, -146), (-11, -129), (-27, -80)]],
    }
    marks = {}
    for char, contours in shapes.items():
        pen = RecordingPen()
        for index, points in enumerate(contours):
            polygon(pen, points, hole=char == "\u030a" and index == 1)
        marks[char] = pen
    return marks
