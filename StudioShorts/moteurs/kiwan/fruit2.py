"""Patch fruit.py's characters with the realistic sprites made from the user's group image."""
import math
try:
    import cairocffi as cairo
except (ImportError, OSError):
    import cairo  # Windows : pycairo (cairo inclus)
import fruit
from art import src

_S = {}
def surf(name):
    if name not in _S:
        _S[name] = cairo.ImageSurface.create_from_png(f'spr/{name}.png')
    return _S[name]

def spr(ctx, name, cx, foot, height, t=0, rot=0.0, alpha=1.0, flip=False, upper=1.0, breathe=True, dark=False):
    s = surf(name); w, h = s.get_width(), s.get_height()
    k = height / h
    sy = k * (1 + (0.015 * math.sin(t * 3.2) if breathe else 0))
    ctx.save()
    ctx.translate(cx, foot)
    ctx.rotate(rot)
    ctx.scale(-k if flip else k, sy)
    hh = h * upper
    ctx.rectangle(-w / 2, -h, w, hh)
    ctx.clip()
    if dark:
        ctx.push_group()
        ctx.set_source_surface(s, -w / 2, -h); ctx.paint()
        ctx.set_operator(cairo.OPERATOR_ATOP); ctx.set_source_rgba(0.08, 0.05, 0.1, 0.96); ctx.paint()
        ctx.pop_group_to_source(); ctx.paint()
    else:
        ctx.set_source_surface(s, -w / 2, -h)
        ctx.paint_with_alpha(alpha)
    ctx.restore()

def drop(ctx, x, y, r, col='#8fd3ff'):
    ctx.move_to(x, y - r * 2); ctx.curve_to(x + r, y - r, x + r, y + r * 0.8, x, y + r * 0.8)
    ctx.curve_to(x - r, y + r * 0.8, x - r, y - r, x, y - r * 2); src(ctx, col); ctx.fill()

def kiwi(ctx, x, y, s=1.0, t=0, mood='normal', mouth_k='smile', helmet=True, look=(0.2, 0), blink=False, tear=0.0,
         sweat=False, arm=0.0, wave=0.0, legs=True, alpha=1.0):
    H = 470 * s
    rot = (0.06 if mood == 'sad' else 0) + (0.05 * math.sin(t * 10) * wave)
    if legs:
        foot = y + 255 * s
        spr(ctx, 'kiwi', x, foot, H, t, rot, alpha)
    else:
        foot = y + 255 * s
        spr(ctx, 'kiwi', x, foot, H, t, rot, alpha, upper=0.78)
    top = foot - H
    if sweat:
        drop(ctx, x + 0.28 * H * 0.41, top + 0.36 * H, 10 * s * 1.6)
    if tear > 0:
        drop(ctx, x - 0.06 * H, top + 0.52 * H + tear * 0.15 * H, 9 * s * 1.5)

def pineapple(ctx, x, y, s=1.0, t=0, mouth_k='smirk', mood='mean', arm=0.0, glasses=True, legs=True, laugh=False):
    H = 680 * s
    rot = 0.05 * math.sin(t * 14) if (laugh or mouth_k == 'laugh') else 0.02 * math.sin(t * 2)
    foot = y + 340 * s
    spr(ctx, 'ananas', x, foot, H, t, rot, upper=1.0 if legs else 0.62)

def banana(ctx, x, y, s=1.0, t=0, mouth_k='laugh', phone=True, legs=True):
    H = 540 * s
    rot = 0.06 * math.sin(t * 13) if mouth_k == 'laugh' else 0.02 * math.sin(t * 2)
    spr(ctx, 'banane', x, y + 290 * s, H, t, rot, upper=1.0 if legs else 0.62)

def watermelon(ctx, x, y, s=1.0, t=0, mouth_k='laugh', arm=0.0, legs=True):
    H = 560 * s
    rot = 0.05 * math.sin(t * 12) if mouth_k == 'laugh' else 0.01 * math.sin(t * 2)
    spr(ctx, 'pasteque', x, y + 340 * s, H, t, rot, upper=1.0 if legs else 0.62)

def fig(ctx, x, y, s=1.0, t=0, silhouette=False):
    H = 420 * s
    foot = y + 190 * s
    spr(ctx, 'figue', x, foot, H, t, 0, dark=silhouette)
    if silhouette:
        top = foot - H
        for dx in (-0.12, 0.1):
            ctx.arc(x + dx * H, top + 0.33 * H, 7 * s, 0, 2 * math.pi)
        src(ctx, '#ffd36b', 0.9); ctx.fill()

for _n in ('kiwi', 'pineapple', 'banana', 'watermelon', 'fig'):
    setattr(fruit, _n, globals()[_n])

from fruit import SCENES, TITLES, HL, FOCUS, ZS  # noqa: E402,F401
