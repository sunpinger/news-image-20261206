# -*- coding: utf-8 -*-
"""Flat, single-colour vector glyphs drawn with Pillow primitives.

Each glyph is drawn centred in a square box (x, y, s) in colour `fg`; `bg` is the
colour of the tile behind it, used for cut-outs (holes, grids, details).
No fonts, no external art: everything is primitives so rendering is deterministic.
"""

from PIL import ImageDraw


def _pt(x, y, s, fx, fy):
    return (x + fx * s, y + fy * s)


def draw_icon(d, x, y, s, key, fg, bg):
    f = {
        "tanker": _tanker,
        "satellite": _satellite,
        "flood": _flood,
        "car": _car,
        "marbles": _marbles,
        "quota": _quota,
        "heat": _heat,
        "warning": _warning,
        "lock": _lock,
    }.get(key, _dot)
    f(d, x, y, s, fg, bg)


def _rr(d, x, y, w, h, r, fill):
    d.rounded_rectangle([x, y, x + w, y + h], radius=r, fill=fill)


def _dot(d, x, y, s, fg, bg):
    d.ellipse([x + 0.3 * s, y + 0.3 * s, x + 0.7 * s, y + 0.7 * s], fill=fg)


def _tanker(d, x, y, s, fg, bg):
    # long low hull, bow to the right
    d.polygon([
        _pt(x, y, s, 0.08, 0.60), _pt(x, y, s, 0.92, 0.60),
        _pt(x, y, s, 0.84, 0.78), _pt(x, y, s, 0.16, 0.78),
    ], fill=fg)
    # superstructure + funnel (aft/left)
    d.rectangle([x + 0.14 * s, y + 0.44 * s, x + 0.32 * s, y + 0.60 * s], fill=fg)
    d.rectangle([x + 0.19 * s, y + 0.34 * s, x + 0.27 * s, y + 0.44 * s], fill=fg)
    # deck hatches (tanks)
    for hx in (0.42, 0.55, 0.68):
        d.rectangle([x + hx * s, y + 0.52 * s, x + (hx + 0.08) * s, y + 0.60 * s], fill=fg)
    # flames on deck
    for fx in (0.44, 0.60, 0.74):
        d.polygon([
            _pt(x, y, s, fx, 0.52), _pt(x, y, s, fx + 0.05, 0.34),
            _pt(x, y, s, fx + 0.10, 0.52),
        ], fill=fg)
    # wavy sea line
    pts = []
    n = 8
    for i in range(n + 1):
        fx = 0.06 + 0.88 * (i / n)
        fy = 0.86 + (0.03 if i % 2 == 0 else -0.03)
        pts.append(_pt(x, y, s, fx, fy))
    d.line(pts, fill=fg, width=max(2, int(0.05 * s)), joint="curve")


def _satellite(d, x, y, s, fg, bg):
    # solar panels (left/right) with grid
    for px in (0.06, 0.62):
        _rr(d, x + px * s, y + 0.40 * s, 0.32 * s, 0.20 * s, 0.02 * s, fg)
        for i in (1, 2):
            gx = x + (px + 0.32 * (i / 3.0)) * s
            d.line([(gx, y + 0.41 * s), (gx, y + 0.59 * s)], fill=bg, width=max(1, int(0.015 * s)))
    # body
    _rr(d, x + 0.42 * s, y + 0.36 * s, 0.16 * s, 0.28 * s, 0.03 * s, fg)
    # dish
    d.ellipse([x + 0.44 * s, y + 0.20 * s, x + 0.56 * s, y + 0.32 * s], fill=fg)
    d.line([_pt(x, y, s, 0.50, 0.32), _pt(x, y, s, 0.50, 0.36)], fill=fg, width=max(1, int(0.03 * s)))
    # signal arcs
    for r in (0.14, 0.20):
        d.arc([x + (0.50 - r) * s, y + (0.26 - r) * s, x + (0.50 + r) * s, y + (0.26 + r) * s],
              300, 360, fill=fg, width=max(1, int(0.02 * s)))


def _flood(d, x, y, s, fg, bg):
    # house
    d.rectangle([x + 0.34 * s, y + 0.34 * s, x + 0.66 * s, y + 0.62 * s], fill=fg)
    d.polygon([_pt(x, y, s, 0.28, 0.36), _pt(x, y, s, 0.50, 0.20),
               _pt(x, y, s, 0.72, 0.36)], fill=fg)
    # door cut-out
    d.rectangle([x + 0.46 * s, y + 0.48 * s, x + 0.54 * s, y + 0.62 * s], fill=bg)
    # flood waves
    for wy in (0.70, 0.79, 0.88):
        pts = []
        n = 8
        for i in range(n + 1):
            fx = 0.10 + (0.80) * (i / n)
            fy = wy + (0.03 if i % 2 == 0 else -0.03)
            pts.append(_pt(x, y, s, fx, fy))
        d.line(pts, fill=fg, width=max(2, int(0.045 * s)), joint="curve")


def _car(d, x, y, s, fg, bg):
    # body
    _rr(d, x + 0.10 * s, y + 0.48 * s, 0.80 * s, 0.22 * s, 0.05 * s, fg)
    # cabin
    d.polygon([_pt(x, y, s, 0.28, 0.48), _pt(x, y, s, 0.38, 0.32),
               _pt(x, y, s, 0.64, 0.32), _pt(x, y, s, 0.74, 0.48)], fill=fg)
    d.rectangle([x + 0.36 * s, y + 0.36 * s, x + 0.62 * s, y + 0.48 * s], fill=bg)
    # wheels
    for wx in (0.28, 0.72):
        d.ellipse([x + (wx - 0.09) * s, y + 0.60 * s, x + (wx + 0.09) * s, y + 0.78 * s], fill=fg)
        d.ellipse([x + (wx - 0.035) * s, y + 0.645 * s, x + (wx + 0.035) * s, y + 0.735 * s], fill=bg)


def _marbles(d, x, y, s, fg, bg):
    # drum
    _rr(d, x + 0.26 * s, y + 0.30 * s, 0.48 * s, 0.56 * s, 0.06 * s, fg)
    _rr(d, x + 0.32 * s, y + 0.38 * s, 0.36 * s, 0.42 * s, 0.04 * s, bg)
    # marbles inside
    for cx, cy in [(0.44, 0.58), (0.56, 0.58), (0.50, 0.70)]:
        d.ellipse([x + (cx - 0.05) * s, y + (cy - 0.05) * s,
                   x + (cx + 0.05) * s, y + (cy + 0.05) * s], fill=fg)
    # marble dropping
    d.ellipse([x + 0.45 * s, y + 0.12 * s, x + 0.55 * s, y + 0.22 * s], fill=fg)


def _quota(d, x, y, s, fg, bg):
    # three figures; middle raised (representation)
    for i, (cx, top) in enumerate([(0.26, 0.40), (0.50, 0.30), (0.74, 0.40)]):
        d.ellipse([x + (cx - 0.075) * s, y + top * s, x + (cx + 0.075) * s, y + (top + 0.15) * s], fill=fg)
        # body
        d.polygon([
            _pt(x, y, s, cx - 0.11, 0.86), _pt(x, y, s, cx - 0.08, top + 0.16),
            _pt(x, y, s, cx + 0.08, top + 0.16), _pt(x, y, s, cx + 0.11, 0.86),
        ], fill=fg)


def _heat(d, x, y, s, fg, bg):
    # sun
    sc = (0.40, 0.38, 0.18)
    d.ellipse([x + (sc[0] - sc[2]) * s, y + (sc[1] - sc[2]) * s,
               x + (sc[0] + sc[2]) * s, y + (sc[1] + sc[2]) * s], fill=fg)
    import math
    for k in range(8):
        a = math.radians(k * 45)
        x1 = cxy = 0
        cx, cy = sc[0], sc[1]
        x1 = cx + (sc[2] + 0.05) * math.cos(a)
        y1 = cy + (sc[2] + 0.05) * math.sin(a)
        x2 = cx + (sc[2] + 0.12) * math.cos(a)
        y2 = cy + (sc[2] + 0.12) * math.sin(a)
        d.line([(x + x1 * s, y + y1 * s), (x + x2 * s, y + y2 * s)], fill=fg, width=max(1, int(0.03 * s)))
    # thermometer
    tx, ty = 0.78, 0.30
    d.rounded_rectangle([x + (tx - 0.045) * s, y + ty * s, x + (tx + 0.045) * s, y + 0.72 * s],
                        radius=int(0.045 * s), fill=fg)
    d.ellipse([x + (tx - 0.09) * s, y + 0.68 * s, x + (tx + 0.09) * s, y + 0.86 * s], fill=fg)
    d.rectangle([x + (tx - 0.018) * s, y + 0.42 * s, x + (tx + 0.018) * s, y + 0.70 * s], fill=bg)


def _warning(d, x, y, s, fg, bg):
    d.polygon([_pt(x, y, s, 0.50, 0.16), _pt(x, y, s, 0.88, 0.84),
               _pt(x, y, s, 0.12, 0.84)], fill=fg)
    d.rectangle([x + 0.465 * s, y + 0.40 * s, x + 0.535 * s, y + 0.62 * s], fill=bg)
    d.ellipse([x + 0.465 * s, y + 0.67 * s, x + 0.535 * s, y + 0.74 * s], fill=bg)


def _lock(d, x, y, s, fg, bg):
    # shackle
    d.arc([x + 0.32 * s, y + 0.18 * s, x + 0.68 * s, y + 0.54 * s], 180, 360,
          fill=fg, width=max(2, int(0.07 * s)))
    # body
    _rr(d, x + 0.26 * s, y + 0.42 * s, 0.48 * s, 0.40 * s, 0.06 * s, fg)
    # keyhole
    d.ellipse([x + 0.455 * s, y + 0.52 * s, x + 0.545 * s, y + 0.61 * s], fill=bg)
    d.rectangle([x + 0.485 * s, y + 0.585 * s, x + 0.515 * s, y + 0.70 * s], fill=bg)
