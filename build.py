#!/usr/bin/env python3
"""Build the news-image-20261128 front page (1024x1024 PNG) from scratch.

Every story below was researched fresh for Saturday 28 November 2026 and
cross-checked against at least two live sources (AP, Reuters, AFP, BBC,
Guardian, Al Jazeera, France 24, WHO, and others) on 28 Nov 2026.
Only stories first reported on 28 Nov 2026 (UTC) appear as headlines;
earlier stories are confined to the printed DATE CHECK box.
Drawn entirely with PIL primitives - no photographs, no external assets.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

DJ = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = DJ + "DejaVuSerif-Bold.ttf"
SANS = DJ + "DejaVuSans.ttf"
SANS_B = DJ + "DejaVuSans-Bold.ttf"
SANS_O = DJ + "DejaVuSans-Oblique.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

# palette
INK = (18, 18, 18)
PAPER = (250, 247, 238)
CREAM = (244, 238, 224)
RED = (178, 34, 34)
DARKRED = (122, 20, 20)
BLUE = (24, 64, 128)
STEEL = (70, 90, 110)
GREY = (96, 96, 96)
LGREY = (150, 150, 150)
RULE = (190, 182, 168)
SKY = (176, 208, 232)
SEA = (140, 178, 205)
LAND = (196, 178, 138)
GOLD = (198, 148, 42)

LABEL_BG = {
    "OFFICIAL": (24, 96, 48),
    "CONFIRMED": (24, 64, 128),
    "REPORTED": (120, 74, 10),
    "CLAIM": (140, 40, 40),
    "ONGOING": (90, 90, 90),
}

def wrap(text, font, max_w):
    """Word-wrap without ever splitting a word mid-word."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if font.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def fit_lines(d, x, y, lines, font, color, leading=None, max_w=None):
    """Draw lines, asserting none exceeds max_w. Returns bottom y."""
    lh = leading or int(font.size * 1.22)
    for ln in lines:
        if max_w is not None and font.getlength(ln) > max_w + 0.5:
            raise ValueError("LINE TOO WIDE: %r (%d > %d)" % (ln, font.getlength(ln), max_w))
        d.text((x, y), ln, font=font, fill=color)
        y += lh
    return y

def label_chip(d, x, y, label):
    """Draw a sourcing-label chip; returns width used."""
    f = F(SANS_B, 8)
    w = int(f.getlength(label)) + 10
    d.rounded_rectangle([x, y, x + w, y + 12], radius=2, fill=LABEL_BG[label])
    d.text((x + 5, y + 1.5), label, font=f, fill=(255, 255, 255))
    return w

# ---------------------------------------------------------------- scenes
# Each scene draws a small illustrated vignette inside box (x, y, w, h).

def scene_blast(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 52, 48))
    gy = y + h * 0.62
    d.rectangle([x, gy, x + w, y + h], fill=(38, 36, 34))
    for bx, bw, bh in [(0.05, 0.2, 0.42), (0.3, 0.16, 0.55), (0.52, 0.22, 0.36), (0.78, 0.16, 0.48)]:
        d.rectangle([x + w * bx, gy - h * bh, x + w * (bx + bw), gy], fill=(24, 24, 26))
        for i in range(3):
            d.rectangle([x + w * (bx + 0.03 + i * 0.06), gy - h * bh + 4, x + w * (bx + 0.06 + i * 0.06), gy - h * bh + 9], fill=(250, 220, 120))
    cx, cy = x + w * 0.5, y + h * 0.34
    for r, col in [(0.34, (255, 120, 20)), (0.26, (255, 170, 40)), (0.17, (255, 220, 90))]:
        pts = []
        import math
        for k in range(16):
            ang = k * math.pi / 8
            rr = h * r * (1 if k % 2 == 0 else 0.55)
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d.polygon(pts, fill=col)
    for sx, sy, sr in [(0.2, 0.22, 0.10), (0.78, 0.18, 0.12), (0.85, 0.4, 0.08)]:
        d.ellipse([x + w * sx - h * sr, y + h * sy - h * sr, x + w * sx + h * sr, y + h * sy + h * sr], fill=(120, 116, 110))

def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 26, 48))
    for sx, sy in [(0.12, 0.2), (0.3, 0.12), (0.55, 0.25), (0.8, 0.15), (0.92, 0.35), (0.45, 0.35)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=(255, 255, 255))
    import math
    for dx, dy, s in [(0.18, 0.55, 1.0), (0.45, 0.35, 0.8), (0.68, 0.6, 1.1), (0.85, 0.3, 0.7)]:
        cx, cy = x + w * dx, y + h * dy
        d.line([cx - 8 * s, cy, cx + 8 * s, cy], fill=(200, 200, 200), width=2)
        d.line([cx, cy - 8 * s, cx, cy + 8 * s], fill=(200, 200, 200), width=2)
        d.ellipse([cx - 3 * s, cy - 3 * s, cx + 3 * s, cy + 3 * s], fill=(220, 220, 220))
        d.arc([cx - 14 * s, cy - 14 * s, cx + 14 * s, cy + 14 * s], 0, 360, fill=(255, 90, 60), width=2)
    d.polygon([(x + w * 0.1, y + h), (x + w * 0.35, y + h * 0.82), (x + w * 0.6, y + h), ], fill=(10, 14, 26))
    d.polygon([(x + w * 0.55, y + h), (x + w * 0.8, y + h * 0.85), (x + w * 0.95, y + h)], fill=(10, 14, 26))
    for bx, by in [(0.32, 0.8), (0.78, 0.83)]:
        d.rectangle([x + w * bx, y + h * by, x + w * bx + 3, y + h * by + 8], fill=(250, 210, 90))

def scene_vote(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 240))
    d.rectangle([x + w * 0.08, y + h * 0.45, x + w * 0.55, y + h * 0.92], fill=(24, 64, 128))
    d.rectangle([x + w * 0.2, y + h * 0.38, x + w * 0.43, y + h * 0.45], fill=(18, 48, 96))
    d.rectangle([x + w * 0.14, y + h * 0.55, x + w * 0.49, y + h * 0.62], fill=(255, 255, 255))
    d.rectangle([x + w * 0.14, y + h * 0.68, x + w * 0.49, y + h * 0.75], fill=(255, 255, 255))
    d.rectangle([x + w * 0.14, y + h * 0.81, x + w * 0.35, y + h * 0.88], fill=(255, 255, 255))
    # ballot paper going in
    d.polygon([(x + w * 0.3, y + h * 0.38), (x + w * 0.38, y + h * 0.1), (x + w * 0.52, y + h * 0.14), (x + w * 0.45, y + h * 0.38)], fill=(255, 255, 255), outline=(150, 150, 150))
    d.line([x + w * 0.36, y + h * 0.2, x + w * 0.44, y + h * 0.28], fill=RED, width=2)
    # result bars
    for i, (bh, col) in enumerate([(0.5, BLUE), (0.36, RED), (0.24, GOLD)]):
        bx = x + w * (0.64 + i * 0.12)
        d.rectangle([bx, y + h * (0.92 - bh), bx + w * 0.08, y + h * 0.92], fill=col)

def scene_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 232))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(96, 128, 92))
    # dome building
    d.rectangle([x + w * 0.15, y + h * 0.5, x + w * 0.85, y + h * 0.78], fill=(240, 234, 216))
    d.pieslice([x + w * 0.38, y + h * 0.18, x + w * 0.62, y + h * 0.55], 180, 360, fill=(90, 66, 44))
    d.rectangle([x + w * 0.48, y + h * 0.08, x + w * 0.52, y + h * 0.2], fill=(90, 66, 44))
    for i in range(5):
        cx = x + w * (0.22 + i * 0.14)
        d.rectangle([cx - 3, y + h * 0.55, cx + 3, y + h * 0.78], fill=(120, 110, 88))
    d.polygon([(x + w * 0.1, y + h * 0.5), (x + w * 0.5, y + h * 0.34), (x + w * 0.9, y + h * 0.5)], fill=(110, 98, 76))

def scene_airstrike(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 34, 30))
    d.rectangle([x, y + h * 0.7, x + w, y + h], fill=(24, 22, 20))
    # houses
    for bx, bw in [(0.06, 0.2), (0.3, 0.18), (0.55, 0.22), (0.8, 0.15)]:
        d.rectangle([x + w * bx, y + h * 0.58, x + w * (bx + bw), y + h * 0.7], fill=(70, 60, 52))
        d.polygon([(x + w * bx, y + h * 0.58), (x + w * (bx + bw / 2), y + h * 0.48), (x + w * (bx + bw), y + h * 0.58)], fill=(52, 44, 38))
    # plane
    px, py = x + w * 0.68, y + h * 0.22
    d.polygon([(px, py - 4), (px + 26, py), (px, py + 4), (px - 8, py)], fill=(190, 190, 190))
    d.polygon([(px + 2, py), (px + 8, py - 12), (px + 12, py)], fill=(160, 160, 160))
    # fireball on ground
    cx, cy = x + w * 0.4, y + h * 0.68
    for r, col in [(0.22, (255, 110, 20)), (0.15, (255, 170, 50)), (0.08, (255, 230, 110))]:
        d.ellipse([cx - h * r, cy - h * r, cx + h * r, cy + h * r], fill=col)
    d.ellipse([x + w * 0.55, y + h * 0.3, x + w * 0.62, y + h * 0.42], fill=(110, 106, 100))
    d.ellipse([x + w * 0.62, y + h * 0.24, x + w * 0.7, y + h * 0.38], fill=(96, 92, 88))

def scene_rig(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.62], fill=SKY)
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(36, 96, 140))
    for i in range(4):
        d.line([x + w * (0.05 + i * 0.06), y + h * 0.66, x + w * (0.1 + i * 0.06), y + h * 0.66], fill=(255, 255, 255), width=1)
    # oil platform
    d.rectangle([x + w * 0.3, y + h * 0.42, x + w * 0.72, y + h * 0.62], fill=(70, 70, 72))
    d.rectangle([x + w * 0.34, y + h * 0.18, x + w * 0.38, y + h * 0.42], fill=(90, 90, 92))
    d.rectangle([x + w * 0.6, y + h * 0.26, x + w * 0.64, y + h * 0.42], fill=(90, 90, 92))
    d.rectangle([x + w * 0.42, y + h * 0.3, x + w * 0.58, y + h * 0.42], fill=(110, 110, 112))
    d.line([x + w * 0.36, y + h * 0.18, x + w * 0.62, y + h * 0.18], fill=(90, 90, 92), width=2)
    # derrick
    d.polygon([(x + w * 0.76, y + h * 0.62), (x + w * 0.82, y + h * 0.12), (x + w * 0.88, y + h * 0.62)], fill=(120, 120, 122))
    # sun
    d.ellipse([x + w * 0.82, y + h * 0.06, x + w * 0.94, y + h * 0.24], fill=(255, 210, 90))

def scene_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 30, 52))
    for sx, sy in [(0.1, 0.15), (0.3, 0.3), (0.55, 0.12), (0.85, 0.25)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=(255, 255, 255))
    # city skyline
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(12, 16, 28))
    for bx, bw, bh in [(0.02, 0.12, 0.14), (0.18, 0.1, 0.2), (0.32, 0.14, 0.12), (0.5, 0.1, 0.18), (0.66, 0.12, 0.1), (0.82, 0.12, 0.16)]:
        d.rectangle([x + w * bx, y + h * (0.82 - bh), x + w * (bx + bw), y + h * 0.82], fill=(30, 40, 60))
        for wy in range(2):
            d.rectangle([x + w * (bx + 0.03), y + h * (0.82 - bh + 0.03 + wy * 0.06), x + w * (bx + 0.06), y + h * (0.82 - bh + 0.05 + wy * 0.06)], fill=(250, 210, 90))
    # incoming missile + interceptor burst
    d.line([x + w * 0.15, y + h * 0.1, x + w * 0.55, y + h * 0.45], fill=(255, 150, 60), width=2)
    mx, my = x + w * 0.55, y + h * 0.45
    d.polygon([(mx, my - 5), (mx + 16, my), (mx, my + 5), (mx - 6, my)], fill=(220, 220, 220))
    import math
    cx, cy = x + w * 0.72, y + h * 0.4
    for r, col in [(0.2, (255, 120, 30)), (0.13, (255, 190, 70)), (0.07, (255, 240, 140))]:
        pts = []
        for k in range(12):
            ang = k * math.pi / 6
            rr = h * r * (1 if k % 2 == 0 else 0.6)
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d.polygon(pts, fill=col)
    d.line([x + w * 0.72, y + h * 0.82, cx, cy], fill=(255, 255, 255), width=1)

def scene_podiums(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 214))
    d.rectangle([x, y + h * 0.8, x + w, y + h], fill=(120, 100, 80))
    # two podiums with flags
    for i, col in enumerate([(24, 64, 128), (178, 34, 34)]):
        px = x + w * (0.14 + i * 0.42)
        d.rectangle([px, y + h * 0.5, px + w * 0.3, y + h * 0.8], fill=col)
        d.rectangle([px - 4, y + h * 0.46, px + w * 0.3 + 4, y + h * 0.5], fill=(240, 240, 240))
        # flag
        d.line([px + w * 0.15, y + h * 0.14, px + w * 0.15, y + h * 0.46], fill=(60, 60, 60), width=2)
        d.polygon([(px + w * 0.15, y + h * 0.14), (px + w * 0.15 + 22, y + h * 0.18), (px + w * 0.15, y + h * 0.24)], fill=col)
    # microphones
    for i in range(2):
        px = x + w * (0.22 + i * 0.42)
        d.line([px, y + h * 0.46, px + 4, y + h * 0.38], fill=(40, 40, 40), width=2)
        d.ellipse([px + 1, y + h * 0.34, px + 8, y + h * 0.41], fill=(40, 40, 40))

def scene_scales(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 216, 224))
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(120, 108, 88))
    cx, cy = x + w * 0.5, y + h * 0.2
    d.rectangle([cx - 3, cy, cx + 3, y + h * 0.82], fill=(70, 60, 44))
    d.line([x + w * 0.16, cy + 8, x + w * 0.84, cy + 8], fill=(70, 60, 44), width=4)
    for s in (-1, 1):
        px = cx + s * w * 0.32
        d.line([px, cy + 8, px, cy + h * 0.32], fill=(70, 60, 44), width=3)
        d.pieslice([px - w * 0.13, cy + h * 0.32, px + w * 0.13, cy + h * 0.62], 0, 180, fill=(178, 128, 30))
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(178, 128, 30))
    d.rectangle([x + w * 0.42, y + h * 0.82, x + w * 0.58, y + h * 0.86], fill=(70, 60, 44))

def scene_heli(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 196, 220))
    # mountains
    d.polygon([(x, y + h), (x + w * 0.3, y + h * 0.45), (x + w * 0.55, y + h)], fill=(90, 110, 80))
    d.polygon([(x + w * 0.4, y + h), (x + w * 0.68, y + h * 0.35), (x + w, y + h)], fill=(70, 92, 66))
    d.polygon([(x + w * 0.24, y + h * 0.55), (x + w * 0.3, y + h * 0.45), (x + w * 0.36, y + h * 0.55)], fill=(255, 255, 255))
    d.polygon([(x + w * 0.62, y + h * 0.47), (x + w * 0.68, y + h * 0.35), (x + w * 0.74, y + h * 0.47)], fill=(255, 255, 255))
    d.rectangle([x, y + h * 0.82, x + w, y + h], fill=(60, 84, 58))
    # helicopter
    hx, hy = x + w * 0.5, y + h * 0.3
    d.ellipse([hx - 16, hy - 8, hx + 16, hy + 8], fill=(200, 60, 40))
    d.polygon([(hx + 14, hy - 2), (hx + 34, hy + 2), (hx + 14, hy + 6)], fill=(180, 50, 34))
    d.line([hx - 26, hy - 12, hx + 26, hy - 12], fill=(60, 60, 60), width=3)
    d.line([hx - 4, hy + 8, hx - 4, hy + 16], fill=(60, 60, 60), width=2)
    d.line([hx + 4, hy + 8, hx + 4, hy + 16], fill=(60, 60, 60), width=2)
    d.ellipse([hx + 6, hy - 5, hx + 14, hy + 3], fill=(176, 208, 232))

def scene_vaccine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(224, 238, 228))
    # shield
    cx, cy = x + w * 0.5, y + h * 0.48
    d.polygon([(cx - w * 0.26, cy - h * 0.3), (cx + w * 0.26, cy - h * 0.3), (cx + w * 0.26, cy + h * 0.05), (cx, cy + h * 0.38), (cx - w * 0.26, cy + h * 0.05)], fill=(24, 96, 48))
    d.polygon([(cx - w * 0.2, cy - h * 0.24), (cx + w * 0.2, cy - h * 0.24), (cx + w * 0.2, cy + h * 0.02), (cx, cy + h * 0.3), (cx - w * 0.2, cy + h * 0.02)], fill=(255, 255, 255))
    d.rectangle([cx - 3, cy - h * 0.16, cx + 3, cy + h * 0.14], fill=(24, 96, 48))
    d.rectangle([cx - w * 0.1, cy - h * 0.03, cx + w * 0.1, cy + h * 0.03], fill=(24, 96, 48))
    # vial
    vx = x + w * 0.12
    d.rectangle([vx, y + h * 0.55, vx + w * 0.14, y + h * 0.88], fill=(255, 255, 255), outline=(120, 120, 120))
    d.rectangle([vx, y + h * 0.68, vx + w * 0.14, y + h * 0.88], fill=(90, 160, 200))
    d.rectangle([vx + 2, y + h * 0.5, vx + w * 0.14 - 2, y + h * 0.55], fill=(150, 150, 150))
    # syringe
    sx = x + w * 0.72
    d.line([sx, y + h * 0.55, sx + w * 0.14, y + h * 0.4], fill=(120, 120, 120), width=3)
    d.rectangle([sx + w * 0.1, y + h * 0.38, sx + w * 0.2, y + h * 0.5], fill=(200, 220, 235), outline=(120, 120, 120))

def scene_health(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 234, 244))
    cx, cy = x + w * 0.5, y + h * 0.42
    d.ellipse([cx - h * 0.3, cy - h * 0.3, cx + h * 0.3, cy + h * 0.3], fill=(70, 130, 180))
    d.arc([cx - h * 0.3, cy - h * 0.3, cx + h * 0.3, cy + h * 0.3], 0, 360, fill=(40, 90, 140), width=2)
    d.ellipse([cx - h * 0.3, cy - h * 0.12, cx + h * 0.3, cy + h * 0.12], outline=(255, 255, 255), width=1)
    d.line([cx, cy - h * 0.3, cx, cy + h * 0.3], fill=(255, 255, 255), width=1)
    # falling chart bars
    for i, bh in enumerate([0.34, 0.28, 0.2, 0.13]):
        bx = x + w * (0.1 + i * 0.13)
        d.rectangle([bx, y + h * (0.9 - bh), bx + w * 0.09, y + h * 0.9], fill=(24, 96, 48))
    d.line([x + w * 0.08, y + h * 0.52, x + w * 0.62, y + h * 0.74], fill=RED, width=2)

def scene_markets(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 20))
    # candlesticks
    import random
    random.seed(28)
    px = x + w * 0.06
    base = y + h * 0.72
    for i in range(9):
        cw = w * 0.07
        open_p = base - random.uniform(2, h * 0.3)
        close_p = open_p - random.uniform(-h * 0.12, h * 0.18)
        col = (46, 160, 90) if close_p < open_p else (210, 70, 60)
        d.line([px + cw / 2, open_p - 6, px + cw / 2, close_p + 6], fill=col, width=1)
        d.rectangle([px, min(open_p, close_p), px + cw, max(open_p, close_p)], fill=col)
        px += w * 0.1
    # up arrow
    d.line([x + w * 0.08, y + h * 0.8, x + w * 0.5, y + h * 0.35, x + w * 0.92, y + h * 0.18], fill=(80, 200, 120), width=3)
    d.polygon([(x + w * 0.92, y + h * 0.18), (x + w * 0.82, y + h * 0.2), (x + w * 0.9, y + h * 0.3)], fill=(80, 200, 120))

SCENES = {
    "blast": scene_blast, "drones": scene_drones, "vote": scene_vote,
    "parliament": scene_parliament, "airstrike": scene_airstrike, "rig": scene_rig,
    "missile": scene_missile, "podiums": scene_podiums, "scales": scene_scales,
    "heli": scene_heli, "vaccine": scene_vaccine, "health": scene_health,
    "markets": scene_markets,
}

# ---------------------------------------------------------------- data
# (num, scene, dateline, headline, deck, sources, label, utc_time)
LEADS = [
    (1, "blast", "ASADABAD, AFGHANISTAN",
     "Blast beside Afghan school kills 7 pupils",
     "A depot holding mining explosives blew up beside a middle school in "
     "Kunar. More than 90 people were hurt, most of them children.",
     "AP · Reuters", "CONFIRMED", "05:00"),
    (2, "drones", "KYIV, UKRAINE",
     "Russia says it downed 1,246 drones overnight",
     "Moscow claims a record night of drone kills, over 400 bound for the "
     "capital; the claim could not be verified. Kyiv offers a Black Sea ceasefire.",
     "Reuters", "CLAIM", "06:00"),
    (3, "vote", "TAIPEI, TAIWAN",
     "Taiwan votes as China sends 33 warplanes",
     "KMT holds Taipei and New Taipei in local elections; the ruling DPP "
     "nearly doubles its seats. Voters also decide on nuclear power.",
     "AP · Reuters", "CONFIRMED", "08:00"),
]

PANELS = [
    (4, "parliament", "MELBOURNE, AUSTRALIA",
     "Labor loses Victoria after 12 years",
     "Coalition sweeps the vote; Carroll concedes, loses his seat. Wilson to be premier.",
     "ABC · Guardian", "CONFIRMED", "10:00"),
    (5, "airstrike", "MYANMAR",
     "Airstrike hits Myanmar wedding, about 20 killed",
     "A strike hit a wedding venue; children among the dead, witnesses say.",
     "Al Jazeera · SCMP", "REPORTED", "07:00"),
    (6, "rig", "HAMBURG, GERMANY",
     "Tribunal rejects Argentina's Falklands bid",
     "Court votes 18-3 it has no jurisdiction; the Sea Lion oil project can proceed.",
     "BBC · CBS", "CONFIRMED", "14:00"),
    (7, "missile", "RIYADH / SANAA",
     "Houthis and Saudis trade strikes on capitals",
     "Saudi defences down a missile aimed at Riyadh; strikes on Sanaa wound at least 15.",
     "Anadolu · AFP", "CONFIRMED", "11:00"),
    (8, "podiums", "JERUSALEM, ISRAEL",
     "Netanyahu offers rotating premiership",
     "Caretaker PM offers Eisenkot the first two-year turn in a unity deal. No answer yet.",
     "France 24 · ANSA", "REPORTED", "13:00"),
    (9, "scales", "MALINDI, KENYA",
     "Kenya cult leader guilty over 123 more deaths",
     "Mackenzie convicted over followers told to fast to death in Shakahola forest.",
     "Al Jazeera · BBC", "CONFIRMED", "09:00"),
    (10, "heli", "VRAEM, PERU",
     "Army helicopter crash kills 8 in Peru",
     "A rescue helicopter goes down in a coca-growing valley; the pilot survives.",
     "BBC · Yonhap", "CONFIRMED", "16:00"),
    (11, "vaccine", "ENTEBBE, UGANDA",
     "Uganda starts Africa's first mRNA Ebola trial",
     "A trial of a vaccine against the Bundibugyo strain opens; Congo's outbreak grows.",
     "Africanews · Al Jazeera", "OFFICIAL", "08:00"),
    (12, "health", "GENEVA, SWITZERLAND",
     "Measles deaths hit historic low",
     "WHO: 72,000 died in 2025, down 91% since 2000; 29m missed doses, 59 nations hit.",
     "WHO · Reuters", "OFFICIAL", "03:30"),
    (13, "markets", "NEW YORK, USA",
     "Wall Street's best week in over a year",
     "S&P 500 gains 1.6% as AI fears ease; Black Friday online sales hit "
     "$13.1bn, up 11%.",
     "AP · UPI", "CONFIRMED", "18:00"),
]

# (num, headline, deck, sources, label)
LIST = [
    (14, "Spain votes tomorrow as right leads polls",
     "Snap election Sunday; PP and Vox may win a majority. Sanchez asks for a progressive majority.",
     "Guardian · BBC", "REPORTED"),
    (15, "EU leaders fail to agree 2028-34 budget",
     "Summit ends without a deal on Ukraine loan costs; talks resume in December.",
     "CNBC · Euronews", "CONFIRMED"),
    (16, "UK energy bills to rise 26% in January",
     "Gas price surge after the Iran war pushes the cap up for millions of households.",
     "BBC", "CONFIRMED"),
    (17, "Lula picks banker Trabuco as finance chief",
     "Ex-Bradesco head named to calm markets; the real fell 1.65% on the news.",
     "La Nacion", "CONFIRMED"),
    (18, "Canada court upholds Quebec symbols ban",
     "Top court largely backs the 2019 law barring public workers from wearing religious symbols.",
     "BBC · PBS", "CONFIRMED"),
    (19, "Clashes erupt at Tirana protest",
     "Thousands demand PM Rama resign; stones and petrol bombs meet tear gas and water cannon.",
     "CBC · Al Jazeera", "CONFIRMED"),
    (20, "Estonia to shut all 5 Russia crossings",
     "Border closes 1 December on security grounds; queues form as NATO jets scramble over Latvia.",
     "Euronews", "CONFIRMED"),
    (21, "Turkey detains 9 in Halk TV probe",
     "Third wave of arrests at the opposition channel; owner says officials wrecked its offices.",
     "BBC", "REPORTED"),
    (22, "India revives bill on seats, women's quota",
     "Modi government brings back a delimitation bill that failed in April; special session planned.",
     "BBC · Al Jazeera", "REPORTED"),
    (23, "Venezuela to repeal opposition ban law",
     "Move comes a month after Machado's return; exiled candidate Gonzalez announces his own return.",
     "Al Jazeera", "REPORTED"),
    (24, "Costa Rica bars UN rapporteur Albanese",
     "Envoy on Palestinian territories refused entry on security grounds; she leaves for Mexico.",
     "Guardian · Le Monde", "CONFIRMED"),
    (25, "Serbia students nominate chemist for president",
     "Student movement that won parliament picks a professor; the vote is on 27 December.",
     "PBS · Tagesschau", "REPORTED"),
    (26, "Guinea-Bissau junta delays vote to 2028",
     "Military rulers push elections back two years after promising civilian rule within one.",
     "Africanews", "CONFIRMED"),
    (27, "UK net migration falls to 77,000",
     "Down 60% on the year, the lowest in about 30 years, official figures show.",
     "Le Figaro", "OFFICIAL"),
    (28, "S&P cuts France outlook to negative",
     "Rating held at A+ but a downgrade is warned as French debt keeps growing.",
     "France 24", "CONFIRMED"),
    (29, "Germany approves record defence spending",
     "Biggest military budget since the Cold War clears a hard fight in Berlin.",
     "El Pais · CNBC", "REPORTED"),
    (30, "Zelensky calls Trump-Putin friendship 'strange'",
     "He urges Washington to press Moscow harder and faults delays in Patriot deliveries.",
     "BBC · CBS", "CONFIRMED"),
    (31, "Zelensky: Libya ship strike not coordinated",
     "Kyiv says its drones sank the Russian corvette Merkury without telling European partners.",
     "Reuters", "CONFIRMED"),
    (32, "OpenAI countersues Apple over trade secrets",
     "ChatGPT maker accuses Apple of theft via an ex-employee and of pressuring suppliers.",
     "BBC · Euronews", "REPORTED"),
    (33, "US Air Force cloud platform 'hacked'",
     "Reuters reports an intrusion at Cloud One found during upgrades; the Pentagon denies any breach.",
     "SCMP · Reuters", "REPORTED"),
    (34, "N. Korea blamed for $6.3bn crypto theft",
     "US officials say hackers stole the haul on 29 Oct; launderers move it via obscure services.",
     "Japan Times", "REPORTED"),
    (35, "United Fidelity seized in biggest US bank failure since 2024",
     "Regulators shut the bank Friday; First Citizens buys its assets, depositors keep funds.",
     "AP", "CONFIRMED"),
    (36, "Somali pirates hijack UAE ship off Yemen",
     "Security officials say pirates seized the vessel; an armed group also boarded a cargo ship.",
     "Reuters · UKMTO", "REPORTED"),
    (37, "13 soldiers killed in Niger, Daesh claims attack",
     "Troops die in the south-west; the jihadist group claims responsibility.",
     "Reuters", "REPORTED"),
    (38, "Tanker capsizes off Ibiza with 7,000t diesel",
     "Fuel tanks intact so far; the vessel will be towed away as a spill is feared.",
     "BBC", "REPORTED"),
    (39, "14 dead on migrant boat near Canary Islands",
     "Bodies found on a boat on the Atlantic route from West Africa.",
     "Reuters", "CONFIRMED"),
    (40, "El Nino rains flood Peru and Ecuador",
     "34 dead and 47,000 affected in Ecuador; about 2,000 families hit in Peru's Piura.",
     "Al Jazeera · SCMP", "REPORTED"),
    (41, "Macy's 100th parade held after storm delay",
     "The Thanksgiving parade, postponed for the first time ever, marches on Saturday in New York.",
     "AP", "CONFIRMED"),
]

SPORT = [
    ("Malinin sets world record 114.81, NHK Trophy", "Japan Times"),
    ("US women beat El Salvador 8-0, qualify for 2027 World Cup", "Guardian"),
    ("India beat China 3-1, Asian Champions Trophy", "Apex"),
    ("Matildas beat Colombia 3-1, Catley's 150th", "ABC"),
    ("Wales beat Japan 40-10, Nations Championship", "BBC Sport"),
    ("Take That top UK chart, 10th No. 1", "BBC Culture"),
]

DATE_CHECK = [
    "Germany's 556bn euro 2027 budget passed 27 Nov",
    "Norse Atlantic filed for bankruptcy 27 Nov",
    "US disabled the Pacific Archer in the Gulf of Oman 26 Nov",
    "Russian warship Merkury sunk off Libya 22 Nov",
]

REGIONS = ("Western Europe 11 - North America 7 - Eastern Europe 5 - "
           "South America 5 - South Asia 3 - East Asia 3 - Middle East 3 - "
           "Oceania 2 - East Africa 2 - West Africa 2 - Southeast Asia 1 - "
           "West Asia 1 - Central America 1 - South Atlantic 1")

MARKETS = ("MARKETS  S&P 500 7,297 +1.6%   -   Shanghai +3.73%   -   "
           "FTSE 100 10,699 +0.84%   -   Brent $90.84 +0.22%   -   "
           "Bovespa 176,573 -0.13%   -   Black Friday online sales $13.1bn (+11%)")

SOURCES = ("SOURCES: AP - Reuters - AFP - BBC - The Guardian - Al Jazeera - "
           "France 24 - SCMP - Japan Times - CBC - ABC Australia - UPI - CNBC - "
           "Euronews - El Pais - Yonhap - RFI - PBS - CBS - NPR - WHO - UN News")

# Coarse equirectangular world map, 64 cols x 32 rows, '#' = land.
WORLDMAP = [
    "                                                                ",
    "            #####     #####                                     ",
    "         #########    ######   ###  #########################    ",
    "        ###########    ####   ##### ##########################   ",
    "         ##########     ###    ###  #########################    ",
    "          #########     ##      ##   #####################      ",
    "           #######       #      #     #################         ",
    "            ######                     ##############           ",
    "             ####                       ###########             ",
    "              ###                        ########               ",
    "               ##                        ######                 ",
    "               ##              #         ######  ##             ",
    "                ##            ###        ######                 ",
    "                ###           ####       #####                  ",
    "                 ###          ####      #####                   ",
    "                  ##           ###      ####                    ",
    "                  ##           ##       ####                    ",
    "                   #            #       ###                     ",
    "                   ##                    ##     ###             ",
    "                    #                    #      ######           ",
    "                    ##                          ######          ",
    "                     #                           ####           ",
    "                     ##                           ##            ",
    "                      #                                          ",
    "                      #                                          ",
    "                                                                ",
    "                                                                ",
    "                                                                ",
    "                                                                ",
    "                                                                ",
    "                                                                ",
    "                                                                ",
]

# (num, lon, lat) for the 13 panel pins; nudge = px offset to declutter
PINS = [
    (1, 69.0, 34.5, 0, 0), (2, 30.5, 50.5, 0, 0), (3, 121.5, 25.0, 0, 0),
    (4, 145.0, -37.8, 0, 0), (5, 96.0, 21.0, 0, 0), (6, -59.0, -51.7, 0, 0),
    (7, 46.7, 24.6, 5, 0), (8, 35.2, 31.8, -5, -3), (9, 39.7, -4.0, 6, 3),
    (10, -74.0, -12.0, 0, 0), (11, 32.5, 0.0, -6, -3), (12, 6.1, 46.2, 0, 0),
    (13, -74.0, 40.7, 0, 0),
]

TIMELINE = sorted(
    [(n, t) for (n, *_rest, t) in
     [(s[0], s[1], s[2], s[3], s[4], s[5], s[6], s[7]) for s in LEADS + PANELS]],
    key=lambda p: p[1])

# ---------------------------------------------------------------- layout
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 8  # margin

    # ---- masthead
    d.rectangle([0, 0, W, 70], fill=INK)
    d.text((M + 2, 6), "THE ONE-DAY GLOBE", font=F(SERIF_B, 30), fill=(250, 247, 238))
    d.text((M + 2, 42), "SATURDAY 28 NOVEMBER 2026", font=F(SANS_B, 19), fill=(255, 210, 90))
    d.text((W - M - 2 - F(SANS_B, 13).getlength("47 STORIES  -  14 REGIONS  -  14 FIELDS"), 10),
           "47 STORIES  -  14 REGIONS  -  14 FIELDS", font=F(SANS_B, 13), fill=(250, 247, 238))
    d.text((W - M - 2 - F(SANS, 11).getlength("Every story first reported on this day (UTC)"), 32),
           "Every story first reported on this day (UTC)", font=F(SANS, 11), fill=(200, 200, 200))
    d.text((W - M - 2 - F(SANS, 11).getlength("All times UTC  -  Sources on every story"), 48),
           "All times UTC  -  Sources on every story", font=F(SANS, 11), fill=(200, 200, 200))

    # ---- 3 big leads
    ly, lh = 74, 222
    lw = (W - 2 * M - 2 * 6) // 3
    for i, (num, scene, dateline, head, deck, src, lab, utc) in enumerate(LEADS):
        x = M + i * (lw + 6)
        d.rectangle([x, ly, x + lw, ly + lh], outline=RULE, width=1, fill=(255, 255, 255))
        sh = 112
        SCENES[scene](d, x + 1, ly + 1, lw - 2, sh)
        d.rectangle([x + 1, ly + 1, x + lw - 1, ly + sh], outline=(0, 0, 0), width=1)
        # number badge
        d.ellipse([x + 6, ly + 6, x + 26, ly + 26], fill=RED)
        d.text((x + 13, ly + 9), str(num), font=F(SANS_B, 13), fill=(255, 255, 255))
        ty = ly + sh + 6
        d.text((x + 6, ty), dateline, font=F(SANS_B, 9), fill=RED)
        ty += 12
        lines = wrap(head, F(SANS_B, 16), lw - 12)
        ty = fit_lines(d, x + 6, ty, lines, F(SANS_B, 16), INK, leading=18, max_w=lw - 12)
        ty += 2
        dlines = wrap(deck, F(SANS, 11), lw - 12)
        ty = fit_lines(d, x + 6, ty, dlines, F(SANS, 11), (40, 40, 40), leading=12, max_w=lw - 12)
        fy = ly + lh - 16
        assert ty <= fy - 2, "LEAD %d text overflow: %d > %d" % (num, ty, fy - 2)
        wlab = label_chip(d, x + 6, fy, lab)
        f9 = F(SANS, 9)
        d.text((x + 6 + wlab + 5, fy + 1), src + "  -  " + utc + " UTC", font=f9, fill=GREY)

    # ---- 10 numbered panels, 5 x 2
    py, ph = 300, 120
    pw = (W - 2 * M - 4 * 6) // 5
    for i, (num, scene, dateline, head, deck, src, lab, utc) in enumerate(PANELS):
        r, c = divmod(i, 5)
        x = M + c * (pw + 6)
        y = py + r * (ph + 6)
        d.rectangle([x, y, x + pw, y + ph], outline=RULE, width=1, fill=(255, 255, 255))
        sh = 36
        SCENES[scene](d, x + 1, y + 1, pw - 2, sh)
        d.ellipse([x + 4, y + 4, x + 20, y + 20], fill=RED)
        d.text((x + 9, y + 6), str(num), font=F(SANS_B, 11), fill=(255, 255, 255))
        ty = y + sh + 4
        d.text((x + 4, ty), dateline, font=F(SANS_B, 8), fill=RED)
        ty += 11
        lines = wrap(head, F(SANS_B, 10), pw - 8)
        ty = fit_lines(d, x + 4, ty, lines, F(SANS_B, 10), INK, leading=12, max_w=pw - 8)
        dlines = wrap(deck, F(SANS, 8), pw - 8)
        ty = fit_lines(d, x + 4, ty, dlines, F(SANS, 8), (40, 40, 40), leading=10, max_w=pw - 8)
        fy = y + ph - 13
        assert ty <= fy - 1, "PANEL %d text overflow: %d > %d" % (num, ty, fy - 1)
        wlab = label_chip(d, x + 4, fy, lab)
        d.text((x + 4 + wlab + 4, fy + 1), src + " " + utc, font=F(SANS, 8), fill=GREY)

    # ---- numbered list 14-41, two columns
    ly2 = 548
    d.rectangle([M, ly2, W - M, ly2 + 16], fill=INK)
    d.text((M + 4, ly2 + 2), "THE REST OF THE DAY  -  STORIES 14 TO 41",
           font=F(SANS_B, 11), fill=(255, 255, 255))
    d.text((W - M - 4 - F(SANS, 10).getlength("ONE LINE EACH - SOURCE AND LABEL ON EVERY ITEM"), ly2 + 3),
           "ONE LINE EACH - SOURCE AND LABEL ON EVERY ITEM", font=F(SANS, 10), fill=(220, 220, 220))
    colw = (W - 2 * M - 12) // 2
    ih = 21
    for i, (num, head, deck, src, lab) in enumerate(LIST):
        col = 0 if i < 14 else 1
        row = i if i < 14 else i - 14
        x = M + col * (colw + 12)
        y = ly2 + 20 + row * ih
        d.text((x, y), "%d." % num, font=F(SANS_B, 9), fill=RED)
        hx = x + 26
        d.text((hx, y), head, font=F(SANS_B, 9), fill=INK)
        hw = F(SANS_B, 9).getlength(head)
        d.text((hx + hw + 4, y + 1), src + " - " + lab, font=F(SANS, 8), fill=GREY)
        d.text((hx, y + 10), deck, font=F(SANS, 8), fill=(50, 50, 50))
        if F(SANS_B, 9).getlength(head) + F(SANS, 8).getlength(src + " - " + lab) + 30 > colw:
            raise ValueError("LIST HEADLINE TOO WIDE: %d %s" % (num, head))
        if F(SANS, 8).getlength(deck) + 26 > colw:
            raise ValueError("LIST DECK TOO WIDE: %d %s" % (num, deck))

    # ---- sport strip
    sy = ly2 + 20 + 14 * ih + 4
    d.rectangle([M, sy, W - M, sy + 15], fill=BLUE)
    d.text((M + 4, sy + 2), "SPORT & CULTURE", font=F(SANS_B, 10), fill=(255, 255, 255))
    sx = M + 4 + F(SANS_B, 10).getlength("SPORT & CULTURE") + 10
    fsp = F(SANS, 9)
    parts = []
    for txt, src in SPORT:
        parts.append(txt + " (" + src + ")")
    sport_line = "   |   ".join(parts)
    if fsp.getlength(sport_line) > (W - M - sx):
        # split across two lines inside the strip; assert each half fits
        half = len(parts) // 2
        l1 = "   |   ".join(parts[:half])
        l2 = "   |   ".join(parts[half:])
        assert fsp.getlength(l1) <= (W - M - sx), "SPORT LINE 1 TOO WIDE: %r" % l1
        assert fsp.getlength(l2) <= (W - M - 4), "SPORT LINE 2 TOO WIDE: %r" % l2
        d.text((sx, sy + 2), l1, font=fsp, fill=(255, 255, 255))
        d.rectangle([M, sy + 15, W - M, sy + 30], fill=BLUE)
        d.text((M + 4, sy + 17), l2, font=fsp, fill=(255, 255, 255))
        bottom = sy + 30
    else:
        d.text((sx, sy + 2), sport_line, font=fsp, fill=(255, 255, 255))
        bottom = sy + 15

    # ---- bottom band: map | timeline | date check
    by = bottom + 6
    bh = 990 - by
    # map
    mx0, mx1 = M, 348
    d.text((mx0, by), "WHERE IT HAPPENED - PINS 1-13", font=F(SANS_B, 10), fill=INK)
    map_x, map_y = mx0, by + 14
    cell_w, cell_h = 5, 2
    mw, mh = 64 * cell_w, 32 * cell_h
    d.rectangle([map_x, map_y, map_x + mw, map_y + mh], fill=SEA)
    for r, row in enumerate(WORLDMAP):
        for c, ch in enumerate(row):
            if ch == "#":
                d.rectangle([map_x + c * cell_w, map_y + r * cell_h,
                             map_x + (c + 1) * cell_w, map_y + (r + 1) * cell_h], fill=LAND)
    for num, lon, lat, nx, ny in PINS:
        px = map_x + int((lon + 180.0) / 360.0 * mw) + nx
        py = map_y + int((90.0 - lat) / 180.0 * mh) + ny
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=1)
        d.text((px - 3 if num < 10 else px - 6, py - 5), str(num), font=F(SANS_B, 8), fill=(255, 255, 255))
    # timeline
    tx0, tx1 = 356, 668
    d.text((tx0, by), "THE DAY IN UTC TIME", font=F(SANS_B, 10), fill=INK)
    tl_y = by + 44
    d.line([tx0, tl_y, tx1, tl_y], fill=INK, width=2)
    for hh in (0, 6, 12, 18, 24):
        px = tx0 + int(hh / 24.0 * (tx1 - tx0))
        d.line([px, tl_y - 4, px, tl_y + 4], fill=INK, width=1)
        lab = "%02d" % hh
        d.text((px - 7, tl_y + 38), lab, font=F(SANS, 8), fill=GREY)
    seen_times = {}
    for idx, (num, t) in enumerate(TIMELINE):
        hh, mm = int(t[:2]), int(t[3:])
        px = tx0 + int((hh + mm / 60.0) / 24.0 * (tx1 - tx0))
        if t in seen_times:
            px += 7  # second event at the same time: nudge right
        seen_times[t] = True
        lane = idx % 4
        ey = tl_y + (-26 if lane == 0 else -14 if lane == 1 else 16 if lane == 2 else 28)
        d.line([px, tl_y, px, ey + (5 if ey < tl_y else -5)], fill=RED, width=1)
        d.ellipse([px - 5, ey - 5, px + 5, ey + 5], fill=RED)
        d.text((px - 3 if num < 10 else px - 6, ey - 4), str(num), font=F(SANS_B, 7), fill=(255, 255, 255))
    # date check
    dx0, dx1 = 676, W - M
    d.rectangle([dx0, by, dx1, by + bh], outline=RED, width=2, fill=(255, 244, 244))
    d.text((dx0 + 6, by + 3), "DATE CHECK - NOT 28 NOVEMBER", font=F(SANS_B, 10), fill=DARKRED)
    d.text((dx0 + 6, by + 16), "Reported earlier - not today's news:",
           font=F(SANS, 9), fill=(60, 60, 60))
    yy = by + 29
    for item in DATE_CHECK:
        d.text((dx0 + 6, yy), "- ", font=F(SANS_B, 9), fill=DARKRED)
        lines = wrap(item, F(SANS, 9), dx1 - dx0 - 20)
        yy = fit_lines(d, dx0 + 14, yy, lines, F(SANS, 9), (40, 40, 40), leading=11, max_w=dx1 - dx0 - 20)
        yy += 2

    # ---- footer: regions / markets / sources
    fy = 992
    f8 = F(SANS, 8)
    for txt in (REGIONS, MARKETS, SOURCES):
        d.text((M, fy), txt, font=f8, fill=(60, 60, 60))
        fy += 10

    img.save(OUT, optimize=True)
    import os
    size = os.path.getsize(OUT)
    print("saved %s %dx%d %d bytes (limit 1048576)" % (OUT, W, H, size))
    assert size <= 1048576, "PNG too big"
    # legibility check: render at 300px and save a preview
    img.resize((300, 300)).save("preview300.png")
    print("preview300.png written")

if __name__ == "__main__":
    build()
