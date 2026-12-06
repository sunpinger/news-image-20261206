# -*- coding: utf-8 -*-
"""Render the 6 December 2026 world-news infographic to entry.png.

Deterministic: fixed 1024x1024 canvas, integer layout, bundled IBM Plex fonts,
no randomness, no network.  Run:  python3 render.py [out_path]
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

import news_data as D
from icons import draw_icon

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))

# ---- palette --------------------------------------------------------------
BG      = (246, 243, 234)   # warm newsprint
CARD    = (252, 251, 247)   # near-white card
INK     = (22, 22, 21)
MUTED   = (96, 93, 85)
RULE    = (206, 202, 191)
RED     = (179, 38, 30)
SHADOW  = (224, 220, 209)

CAT = {
    "conflict": (168, 52, 40),
    "security": (43, 60, 104),
    "disaster": (166, 78, 36),
    "politics": (44, 88, 140),
    "election": (124, 62, 118),
    "climate":  (44, 122, 88),
    "tech":     (18, 108, 110),
    "world":    (92, 90, 96),
    "sport":    (36, 118, 118),
}

# ---- fonts ----------------------------------------------------------------
def _vf(size, variation):
    f = ImageFont.truetype(os.path.join(HERE, "fonts", "IBMPlexSans-VF.ttf"), size)
    f.set_variation_by_name(variation)
    return f

def _serif(size, weight="Bold"):
    name = "IBMPlexSerif-Bold.ttf" if weight == "Bold" else "IBMPlexSerif-SemiBold.ttf"
    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)

SANS_REG  = lambda s: _vf(s, "Regular")
SANS_MED  = lambda s: _vf(s, "Medium")
SANS_SEMI = lambda s: _vf(s, "SemiBold")
SANS_BOLD = lambda s: _vf(s, "Bold")
SERIF     = _serif

# ---- text helpers ---------------------------------------------------------
def draw_tracked(d, xy, text, font, fill, tracking=2):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + tracking

def tracked_width(d, text, font, tracking=2):
    w = 0
    for ch in text:
        w += d.textlength(ch, font=font) + tracking
    return max(0, w - tracking)

def wrap(d, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        test = wd if not cur else cur + " " + wd
        if d.textlength(test, font=font) <= maxw:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

def fit_lines(d, text, font, maxw, maxlines):
    lines = wrap(d, text, font, maxw)
    if len(lines) <= maxlines:
        return lines
    kept = lines[:maxlines]
    last = kept[-1]
    while d.textlength(last + "\u2026", font=font) > maxw and " " in last:
        last = last.rsplit(" ", 1)[0]
    kept[-1] = last + "\u2026"
    return kept

def draw_lines(d, xy, lines, font, fill, lh):
    x, y = xy
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

# ---- decorative -----------------------------------------------------------
def draw_globe(d, cx, cy, r, col):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=3)
    d.line([cx - r, cy, cx + r, cy], fill=col, width=2)
    d.ellipse([cx - r * 0.42, cy - r, cx + r * 0.42, cy + r], outline=col, width=2)
    d.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], 0, 180, fill=col, width=2)
    d.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55], 180, 360, fill=col, width=2)

# ---- cards ----------------------------------------------------------------
def card(d, x, y, w, h, s, big):
    col = CAT.get(s["cat"], MUTED)
    pad = 18 if big else 14
    bar = 8 if big else 6
    icon = 60 if big else 46
    # shadow + body
    d.rounded_rectangle([x + 3, y + 4, x + w + 3, y + h + 4], radius=10, fill=SHADOW)
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=CARD)
    # top accent bar
    d.rounded_rectangle([x, y, x + w, y + bar + 6], radius=10, fill=col)
    d.rectangle([x, y + bar, x + w, y + bar + 6], fill=col)
    # icon tile (top-right)
    ix = x + w - pad - icon
    iy = y + bar + 10
    d.rounded_rectangle([ix, iy, ix + icon, iy + icon], radius=8, fill=col)
    draw_icon(d, ix + icon * 0.14, iy + icon * 0.14, icon * 0.72, s["icon"], CARD, col)
    # region / place kicker (top-left, clipped before the icon)
    tk_font = SANS_BOLD(17) if big else SANS_BOLD(14)
    tag_y = y + bar + 12
    avail = ix - (x + pad) - 8
    if d.textlength(s["region"], font=tk_font) <= avail:
        d.text((x + pad, tag_y), s["region"], font=tk_font, fill=col)
        tag_w = d.textlength(s["region"], font=tk_font) + 7
        place_font = SANS_MED(15) if big else SANS_MED(12)
        ptext = "  " + s["place"]
        if tag_w + d.textlength(ptext, font=place_font) <= avail:
            d.text((x + pad + tag_w, tag_y + (3 if big else 1)), ptext, font=place_font, fill=MUTED)
    # headline
    hfont = SERIF(31) if big else SERIF(23)
    hx = x + pad
    hy = iy + icon + (10 if big else 8)
    hw = w - 2 * pad
    hlines = fit_lines(d, s["headline"], hfont, hw, 3 if big else 2)
    hlh = 37 if big else 28
    y2 = draw_lines(d, (hx, hy), hlines, hfont, INK, hlh)
    # detail
    dfont = SANS_REG(19) if big else SANS_REG(15)
    dlh = 24 if big else 20
    dlines = fit_lines(d, s["detail"], dfont, hw, 3 if big else 2)
    draw_lines(d, (hx, y2 + (8 if big else 6)), dlines, dfont, MUTED, dlh)

# ---- main -----------------------------------------------------------------
def build(out_path):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    M = 28
    right = W - M
    cw = right - M

    # ---------- masthead ----------
    d.rectangle([M, 18, right, 23], fill=RED)
    # eyebrow
    eb = SANS_BOLD(22)
    draw_tracked(d, (M, 32), D.KICKER, eb, RED, tracking=3)
    # right eyebrow block
    sbm = SANS_MED(17)
    label = "ONE DAY \u00b7 SIX CONTINENTS"
    d.text((right - d.textlength(label, font=sbm), 36), label, font=sbm, fill=MUTED)
    # date
    datef = SERIF(78)
    d.text((M - 3, 54), D.DATE_MAIN, font=datef, fill=INK)
    # weekday + globe on the right
    draw_globe(d, right - 40, 96, 34, RED)
    wd = SANS_BOLD(20)
    d.text((M, 142), D.DATE_EYEBROW, font=wd, fill=RED)
    # rule
    d.rectangle([M, 168, right, 171], fill=INK)
    # subhead
    subf = SANS_MED(20)
    d.text((M, 180), D.SUBHEAD, font=subf, fill=MUTED)

    # ---------- lead row ----------
    top = 212
    gap = 14
    lh_ = 300
    lw = (cw - 2 * gap) // 3
    for i, s in enumerate(D.LEADS):
        card(d, M + i * (lw + gap), top, lw, lh_, s, big=True)

    # ---------- card grid (2 x 3) ----------
    gtop = top + lh_ + 12
    ch_ = 186
    for i, s in enumerate(D.CARDS):
        r = i // 3
        c = i % 3
        card(d, M + c * (lw + gap), gtop + r * (ch_ + 12), lw, ch_, s, big=False)

    # ---------- ticker (wraps to two lines) ----------
    ty = gtop + 2 * ch_ + 12 + 10
    d.rectangle([M, ty, right, ty + 2], fill=RULE)
    lab = SANS_BOLD(14)
    d.text((M, ty + 8), "ALSO ON 6 DEC", font=lab, fill=RED)
    x0 = M + d.textlength("ALSO ON 6 DEC   ", font=lab)
    tick_font = SANS_MED(14)
    items = "   \u00b7   ".join(D.TICKER)
    tlines = wrap(d, items, tick_font, right - x0)[:2]
    for i, ln in enumerate(tlines):
        d.text((M if i else x0, ty + 8 + i * 19), ln, font=tick_font, fill=INK)

    # ---------- footer ----------
    fy = H - 56
    d.rectangle([M, fy, right, fy + 2], fill=RULE)
    d.text((M, fy + 9), D.SOURCES, font=SANS_MED(14), fill=MUTED)
    d.text((M, fy + 30), D.FOOTNOTE, font=SANS_MED(14), fill=MUTED)
    # small caption right
    cap = "Info: make.fun news edition"
    cf = SANS_MED(13)
    d.text((right - d.textlength(cap, font=cf), fy + 30), cap, font=cf, fill=(150, 146, 135))

    img.save(out_path, format="PNG", optimize=False)
    return img

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "entry.png")
    build(out)
    sz = os.path.getsize(out)
    print("wrote", out, sz, "bytes")
