"""Benefit Math thumbnails: three approved themes (owner picked "all three, by video type").

  A · Decision board  (comparisons: "62 OR 70?")      cream, two number cards, gold band
  B · Dark alert      (mistakes / penalties: "+10%")  navy, huge orange number, a month strip
  C · Money split     (taxes / costs: "85% TAXED?")   yellow, a bar that shows the share

Every theme has: a topic chip (what the video is about), a 3-5 word hook, one visual proof and a picture
panel. The panel uses a photo from ~/BenefitMath/faces/<mood>/ when there is one, else a drawn icon.

Package field (all text in English, short):
  "thumbnail": {"template": "BM", "theme": "A", "chip": "SOCIAL SECURITY", "mood": "thinking",
                "hook": "62 OR 70?",
                "left":  {"label": "CLAIM AT 62", "value": "$1,400", "sub": "per month"},     # A
                "right": {"label": "WAIT TO 70",  "value": "$2,480", "sub": "per month"},     # A
                "band": "+$1,080 EVERY MONTH", "note": "Example: $2,000 full benefit at 67", # A
                "big": "+10%", "line": "every year late · for life",                         # B
                "strip": 8, "strip_mark": 4,                                                 # B (optional)
                "hl": "85%", "bar": 85, "bar_label": "TAXABLE", "cta": "CHECK YOUR NUMBER"}  # C
"""
from __future__ import annotations

import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps

from .. import config
from .primitives import font

W, H = 1280, 720
NAVY = (14, 42, 71)
CREAM = (246, 243, 236)
GOLD = (232, 163, 61)
YELLOW = (242, 193, 78)
ORANGE = (255, 159, 67)
RED = (179, 38, 30)
GREEN = (46, 125, 79)
SLATE = (74, 88, 104)
WHITE = (255, 255, 255)
LIGHT = (196, 207, 218)

THEMES = ("A", "B", "C")


def pick_theme(pkg: dict) -> str:
    th = pkg.get("thumbnail") or {}
    t = str(th.get("theme", "")).upper()
    if t in THEMES:
        return t
    if th.get("left") and th.get("right"):
        return "A"
    if th.get("bar") is not None:
        return "C"
    return "B"


def _fit(d, txt, kind, size, maxw, maxh=None, min_size=18):
    while size > min_size:
        f = font(kind, size)
        b = d.textbbox((0, 0), txt, font=f)
        if b[2] - b[0] <= maxw and (maxh is None or b[3] - b[1] <= maxh):
            return f
        size -= 2
    return font(kind, min_size)


def _text(d, xy, txt, f, fill, anchor="la"):
    d.text(xy, txt, font=f, fill=fill, anchor=anchor)
    b = d.textbbox(xy, txt, font=f, anchor=anchor)
    return b


def _chip(d, x, y, txt, bg, fg, size=34, maxw=700):
    f = _fit(d, txt, "black", size, maxw - 44)
    b = d.textbbox((0, 0), txt, font=f)
    w, h = b[2] - b[0] + 44, size + 26
    d.rounded_rectangle([x, y, x + w, y + h], radius=12, fill=bg)
    d.text((x + w / 2, y + h / 2), txt, font=f, fill=fg, anchor="mm")
    return y + h


IMG_EXT = (".jpg", ".jpeg", ".png", ".webp")


def _photos(name: str) -> list:
    """Pictures for `name`: files in faces/<name>/ and files named faces/<name>*.jpg (e.g. thinking-1.jpg)."""
    if not name:
        return []
    root = config.FACES_DIR
    found = []
    try:
        if (root / name).is_dir():
            found += [p for p in (root / name).iterdir() if p.suffix.lower() in IMG_EXT]
        found += [p for p in root.iterdir() if p.is_file() and p.suffix.lower() in IMG_EXT
                  and (p.stem.lower() == name or p.stem.lower().startswith(name + "-") or p.stem.lower().startswith(name + "_"))]
    except OSError:
        return []
    return sorted(set(found))


def _face(names, w: int, h: int, seed: str) -> Image.Image | None:
    for name in ([names] if isinstance(names, str) else names):
        files = _photos(name)
        if not files:
            continue
        pick = files[random.Random(seed).randrange(len(files))]
        try:
            im = Image.open(pick)
            im = ImageOps.exif_transpose(im).convert("RGB")
            return ImageOps.fit(im, (w, h), method=Image.LANCZOS, centering=(0.5, 0.35))
        except Exception:
            continue
    return None


def _icon_panel(w: int, h: int, bg: tuple, kind: str, ink: tuple, accent: tuple) -> Image.Image:
    """A drawn stand-in for a photo: calculator (A), calendar with a missed month (B), a check (C)."""
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    cx, cy = w // 2, h // 2
    if kind == "A":          # calculator with "=" on the screen
        bw, bh = int(w * 0.62), int(h * 0.62)
        x0, y0 = cx - bw // 2, cy - bh // 2
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=34, fill=ink)
        d.rounded_rectangle([x0 + 26, y0 + 26, x0 + bw - 26, y0 + 150], radius=18, fill=accent)
        for k in range(2):
            d.rounded_rectangle([x0 + bw - 130, y0 + 62 + k * 40, x0 + bw - 56, y0 + 80 + k * 40], radius=5, fill=ink)
        gx, gy = x0 + 26, y0 + 180
        cw = (bw - 52 - 2 * 18) // 3
        chh = (bh - 206 - 3 * 18) // 4
        for r in range(4):
            for c in range(3):
                bx, by = gx + c * (cw + 18), gy + r * (chh + 18)
                d.rounded_rectangle([bx, by, bx + cw, by + chh], radius=12, fill=(36, 70, 104))
    elif kind == "B":        # calendar page, one month crossed out
        bw, bh = int(w * 0.66), int(h * 0.5)
        x0, y0 = cx - bw // 2, cy - bh // 2
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=26, fill=CREAM)
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + 70], radius=26, fill=accent)
        d.rectangle([x0, y0 + 44, x0 + bw, y0 + 70], fill=accent)
        for k in range(2):
            d.rounded_rectangle([x0 + 50 + k * (bw - 130), y0 - 26, x0 + 80 + k * (bw - 130), y0 + 30], radius=10, fill=ink)
        cs = (bw - 60) // 4
        for r in range(3):
            for c in range(4):
                bx, by = x0 + 30 + c * cs, y0 + 96 + r * ((bh - 120) // 3)
                d.rounded_rectangle([bx + 6, by, bx + cs - 6, by + (bh - 150) // 3], radius=8,
                                    fill=(214, 222, 230))
        bx, by = x0 + 30 + 3 * cs, y0 + 96 + 2 * ((bh - 120) // 3)
        sz = (bh - 150) // 3
        d.line([(bx + 14, by + 6), (bx + cs - 14, by + sz - 6)], fill=RED, width=12)
        d.line([(bx + cs - 14, by + 6), (bx + 14, by + sz - 6)], fill=RED, width=12)
    else:                    # benefit check
        bw, bh = int(w * 0.78), int(h * 0.36)
        x0, y0 = cx - bw // 2, cy - bh // 2
        d.rounded_rectangle([x0 + 18, y0 + 18, x0 + bw + 18, y0 + bh + 18], radius=20, fill=tuple(max(0, c - 40) for c in bg))
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=20, fill=WHITE)
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + 46], radius=20, fill=ink)
        d.rectangle([x0, y0 + 26, x0 + bw, y0 + 46], fill=ink)
        f = font("black", 92)
        d.text((x0 + 40, y0 + bh / 2 + 20), "$", font=f, fill=GREEN, anchor="lm")
        for k, ww in enumerate((0.55, 0.42, 0.3)):
            yy = y0 + 86 + k * 44
            d.rounded_rectangle([x0 + 120, yy, x0 + 120 + int((bw - 160) * ww), yy + 16], radius=8, fill=(205, 212, 220))
        d.line([(x0 + bw - 190, y0 + bh - 40), (x0 + bw - 40, y0 + bh - 40)], fill=ink, width=4)
    return im


def _panel(pkg: dict, theme: str, w: int, h: int, bg: tuple, ink: tuple, accent: tuple) -> Image.Image:
    th = pkg.get("thumbnail") or {}
    mood = th.get("mood") or {"A": "thinking", "B": "worried", "C": "happy"}[theme]
    names = [n for n in (th.get("photo"), mood) if n]
    return _face(names, w, h, pkg.get("id", "x")) or _icon_panel(w, h, bg, theme, ink, accent)


def _brand(d, x, y, color, anchor="ra"):
    f = font("black", 28)
    d.text((x, y), "Benefit Math", font=f, fill=color, anchor=anchor)


# ------------------------------------------------------------------ A · decision board
def _theme_a(pkg: dict) -> Image.Image:
    th = pkg["thumbnail"]
    img = Image.new("RGB", (W, H), CREAM)
    pw = 440
    img.paste(_panel(pkg, "A", pw, H, (201, 211, 221), NAVY, GOLD), (0, 0))
    d = ImageDraw.Draw(img)
    x0, x1 = pw + 48, W - 48
    y = _chip(d, x0, 46, str(th.get("chip", "")).upper(), NAVY, CREAM, 32, x1 - x0) + 16
    hook = str(th.get("hook", "")).upper()
    hf = _fit(d, hook, "black", 136, x1 - x0, 136)
    b = _text(d, (x0, y + 6), hook, hf, NAVY)
    y = b[3] + 30
    cw = (x1 - x0 - 20) // 2
    ch = 218
    for k, (side, edge) in enumerate(((th.get("left") or {}, RED), (th.get("right") or {}, GREEN))):
        cx = x0 + k * (cw + 20)
        d.rounded_rectangle([cx, y, cx + cw, y + ch], radius=18, fill=WHITE, outline=edge, width=5)
        lf = _fit(d, str(side.get("label", "")).upper(), "black", 30, cw - 40)
        d.text((cx + 22, y + 20), str(side.get("label", "")).upper(), font=lf, fill=edge)
        vf = _fit(d, str(side.get("value", "")), "black", 80, cw - 40, 84)
        d.text((cx + 22, y + 66), str(side.get("value", "")), font=vf, fill=NAVY)
        sf = font("semi", 26)
        d.text((cx + 22, y + ch - 44), str(side.get("sub", "")), font=sf, fill=SLATE)
    y += ch + 30
    band = str(th.get("band", "")).upper()
    if band:
        bf = _fit(d, band, "black", 40, x1 - x0 - 230)
        bb = d.textbbox((0, 0), band, font=bf)
        d.rounded_rectangle([x0, y, x0 + bb[2] - bb[0] + 44, y + 66], radius=12, fill=GOLD)
        d.text((x0 + 22, y + 33), band, font=bf, fill=NAVY, anchor="lm")
    _brand(d, x1, y + 20, NAVY)
    if th.get("note"):
        d.text((x0, H - 44), str(th["note"]), font=font("med", 22), fill=SLATE)
    return img


# ------------------------------------------------------------------ B · dark alert
def _theme_b(pkg: dict) -> Image.Image:
    th = pkg["thumbnail"]
    img = Image.new("RGB", (W, H), NAVY)
    pw = 420
    img.paste(_panel(pkg, "B", pw, H, (42, 69, 97), NAVY, ORANGE), (W - pw, 0))
    d = ImageDraw.Draw(img)
    x0, x1 = 56, W - pw - 40
    y = _chip(d, x0, 46, str(th.get("chip", "")).upper(), ORANGE, NAVY, 32, x1 - x0) + 14
    hook = str(th.get("hook", "")).upper()
    hf = _fit(d, hook, "black", 86, x1 - x0, 92)
    b = _text(d, (x0, y), hook, hf, CREAM)
    y = b[3] + 10
    big = str(th.get("big", ""))
    bf = _fit(d, big, "black", 200, x1 - x0, 200)
    b = _text(d, (x0 - 6, y), big, bf, ORANGE)
    y = b[3] + 14
    line = str(th.get("line", ""))
    if line:
        lf = _fit(d, line, "xbold", 44, x1 - x0)
        b = _text(d, (x0, y), line, lf, CREAM)
        y = b[3] + 22
    n, mark = int(th.get("strip", 8) or 0), int(th.get("strip_mark", 4) or 0)
    if n:
        sw = min(56, (x1 - x0 - 8 * (n - 1)) // n)
        for k in range(n):
            bx = x0 + k * (sw + 8)
            last = k == n - 1
            fill = ORANGE if last else (GOLD if k + 1 == mark else (70, 92, 116))
            d.rounded_rectangle([bx, y, bx + sw, y + 34], radius=6, fill=fill)
            if last:
                d.line([(bx + 16, y + 9), (bx + sw - 16, y + 25)], fill=NAVY, width=5)
                d.line([(bx + sw - 16, y + 9), (bx + 16, y + 25)], fill=NAVY, width=5)
        y += 50
    if th.get("note"):
        d.text((x0, max(y, H - 70)), str(th["note"]), font=font("med", 24), fill=LIGHT)
    _brand(d, x1, H - 66, GOLD)
    return img


# ------------------------------------------------------------------ C · money split
def _theme_c(pkg: dict) -> Image.Image:
    th = pkg["thumbnail"]
    img = Image.new("RGB", (W, H), YELLOW)
    pw = 400
    img.paste(_panel(pkg, "C", pw, H, (227, 178, 60), NAVY, GOLD), (0, 0))
    d = ImageDraw.Draw(img)
    x0, x1 = pw + 48, W - 52
    y = _chip(d, x0, 46, str(th.get("chip", "")).upper(), NAVY, CREAM, 30, x1 - x0) + 16
    hook = str(th.get("hook", "")).upper()
    hl = str(th.get("hl", "")).upper()
    words = hook.split()
    # two lines: split near the middle, the highlighted word drawn in red
    cut = max(1, (len(words) + 1) // 2)
    lines = [" ".join(words[:cut]), " ".join(words[cut:])] if len(words) > 1 else [hook]
    size = 108
    for _ in range(40):
        f = font("black", size)
        if all(d.textbbox((0, 0), ln, font=f)[2] <= x1 - x0 for ln in lines if ln):
            break
        size -= 4
    for ln in lines:
        if not ln:
            continue
        x = x0
        for k, wd in enumerate(ln.split()):
            col = RED if hl and wd.strip("?!.,") == hl else NAVY
            piece = wd + (" " if k < len(ln.split()) - 1 else "")
            d.text((x, y), piece, font=f, fill=col)
            x += d.textlength(piece, font=f)
        y += int(size * 0.98)
    y += 18
    pct = max(5, min(100, int(th.get("bar", 50))))
    bw = x1 - x0
    d.rounded_rectangle([x0, y, x1, y + 96], radius=16, fill=WHITE, outline=NAVY, width=5)
    fill_w = int((bw - 10) * pct / 100)
    d.rounded_rectangle([x0 + 5, y + 5, x0 + 5 + fill_w, y + 91], radius=12, fill=RED)
    lab = str(th.get("bar_label", "")).upper()
    if lab:
        lf = _fit(d, lab, "black", 36, max(40, fill_w - 40))
        d.text((x0 + 26, y + 48), lab, font=lf, fill=WHITE, anchor="lm")
    y += 110
    if th.get("line"):
        lf = _fit(d, str(th["line"]), "xbold", 30, bw)
        b = _text(d, (x0, y), str(th["line"]), lf, NAVY)
        y = b[3] + 18
    cta = str(th.get("cta", "")).upper()
    if cta:
        cf = _fit(d, cta, "black", 32, bw - 260)
        cb = d.textbbox((0, 0), cta, font=cf)
        d.rounded_rectangle([x0, y, x0 + cb[2] - cb[0] + 36, y + 56], radius=12, fill=NAVY)
        d.text((x0 + 18, y + 28), cta, font=cf, fill=YELLOW, anchor="lm")
    _brand(d, x1, H - 66, NAVY)
    return img


def render(pkg: dict, out_path: str) -> str:
    theme = pick_theme(pkg)
    img = {"A": _theme_a, "B": _theme_b, "C": _theme_c}[theme](pkg)
    img.save(out_path, "JPEG", quality=92)
    return theme
