import math, random, subprocess, os
import numpy as np, cv2
try:
    import cairocffi as cairo
except (ImportError, OSError):
    import cairo  # Windows : pycairo (cairo inclus)

W, H, FPS = 1080, 1920, 30
FLOOR = 1250
BPM = 140
BEAT = 60 / BPM
WHITE = (1, 1, 1)

def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def rgba(ctx, a=1.0, c=WHITE):
    ctx.set_source_rgba(c[0], c[1], c[2], a)

def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()

# ------------------------------------------------------------ background
_bg = None
def background(ctx, rack='gym'):
    global _bg
    if _bg is None:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        c.set_source_rgb(0.04, 0.04, 0.045); c.paint()
        g = cairo.RadialGradient(W / 2, FLOOR - 200, 50, W / 2, FLOOR - 200, 1100)
        g.add_color_stop_rgba(0, 0.11, 0.11, 0.12, 1); g.add_color_stop_rgba(1, 0.04, 0.04, 0.045, 1)
        c.set_source(g); c.paint()
        # top rack: hanging plates / dumbbells outlines
        c.set_line_width(4); c.set_source_rgba(1, 1, 1, 0.55)
        c.move_to(0, 330); c.line_to(W, 330); c.stroke()
        for i in range(12):
            x = 45 + i * 90
            if i % 3 == 0:
                c.rectangle(x - 6, 230, 12, 100)
                rrect(c, x - 26, 210, 52, 26, 8); rrect(c, x - 26, 300, 52, 26, 8)
            else:
                c.arc(x, 280, 38 if i % 3 == 1 else 30, 0, 2 * math.pi)
                c.move_to(x + 9, 280); c.arc(x, 280, 9, 0, 2 * math.pi)
            c.stroke()
        # floor
        c.set_line_width(8); c.set_source_rgba(1, 1, 1, 0.95)
        c.move_to(0, FLOOR); c.line_to(W, FLOOR); c.stroke()
        g = cairo.LinearGradient(0, FLOOR, 0, H)
        g.add_color_stop_rgba(0, 0.12, 0.12, 0.13, 1); g.add_color_stop_rgba(1, 0.02, 0.02, 0.02, 1)
        c.rectangle(0, FLOOR + 4, W, H); c.set_source(g); c.fill()
        _bg = s
    ctx.set_source_surface(_bg, 0, 0); ctx.paint()

# ------------------------------------------------------------ text
def text(ctx, s, x, y, size, font='Archivo Black', a=1.0, anchor='c', spacing=0, color=WHITE):
    ctx.select_font_face(font); ctx.set_font_size(size)
    if spacing:
        widths = [ctx.text_extents(ch)[4] + spacing for ch in s]
        tw = sum(widths) - spacing
        cx = x - tw / 2 if anchor == 'c' else x
        for ch, w in zip(s, widths):
            ctx.move_to(cx, y); rgba(ctx, a, color); ctx.show_text(ch); cx += w
        return
    e = ctx.text_extents(s)
    ctx.move_to(x - e[4] / 2 if anchor == 'c' else x, y)
    rgba(ctx, a, color); ctx.show_text(s)

def label(ctx, s, x, y, a=1.0):
    text(ctx, s, x, y, 30, 'DejaVu Sans', a, spacing=5)
    ctx.set_line_width(3); rgba(ctx, a)
    ctx.move_to(x, y + 12); ctx.line_to(x, y + 46); ctx.stroke()
    ctx.move_to(x - 9, y + 36); ctx.line_to(x, y + 47); ctx.line_to(x + 9, y + 36); ctx.stroke()

def counter(ctx, n, x, y, a=1.0, pop=0.0, size=82):
    ctx.save(); ctx.translate(x, y); s = 1 + 0.25 * pop; ctx.scale(s, s)
    text(ctx, '×%d' % n, 0, 0, size, 'Archivo Black', a)
    ctx.restore()

def caption(ctx, lines, y, a=1.0, size=56, hl=None):
    for i, l in enumerate(lines):
        col = (1, 0.83, 0.25) if hl is not None and i == hl else WHITE
        text(ctx, l, W / 2, y + i * (size * 1.25), size, 'Anton', a, color=col)

def heart(ctx, x, y, s, a=1.0, fill=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 30)
    ctx.curve_to(-60, -10, -40, -60, 0, -30)
    ctx.curve_to(40, -60, 60, -10, 0, 30)
    ctx.close_path(); ctx.restore()
    ctx.set_source_rgba(1, 0.17, 0.33, a)
    ctx.fill()

def cta(ctx, t, t0, line1, line2=None):
    k = ease((t - t0) / 0.35)
    if k <= 0: return
    beat = 1 + 0.08 * max(0, math.sin((t - t0) * 2 * math.pi / (BEAT * 2))) ** 8
    heart(ctx, W / 2, 1480, 2.1 * k * beat, k)
    caption(ctx, [line1] + ([line2] if line2 else []), 1640, k, 58)

# ------------------------------------------------------------ figures
def figure(ctx, x, base, s=1.0, dark=False, a=1.0, tilt=0.0, wide=1.0, eyes=None):
    ctx.save(); ctx.translate(x, base); ctx.rotate(tilt); ctx.scale(s, s)
    bw, bh = 110 * wide, 150
    ctx.move_to(-bw, 0); ctx.curve_to(-bw, -bh * 1.2, bw, -bh * 1.2, bw, 0); ctx.close_path()
    hr = 70
    ctx.new_sub_path(); ctx.arc(0, -bh - hr + 8, hr, 0, 2 * math.pi)
    if dark:
        ctx.set_source_rgba(0.02, 0.02, 0.02, a); ctx.fill_preserve()
        ctx.set_line_width(6); rgba(ctx, a); ctx.stroke()
    else:
        rgba(ctx, a); ctx.fill()
    if eyes == 'closed':
        for sx in (-24, 24):
            ctx.move_to(sx - 12, -bh - hr + 8); ctx.line_to(sx + 12, -bh - hr + 8)
        ctx.set_line_width(5); ctx.set_source_rgba(0, 0, 0, a) if not dark else rgba(ctx, a); ctx.stroke()
    ctx.restore()

def head_y(base, s=1.0):
    return base - s * (150 + 70 - 8)

def dumbbell(ctx, x, y, s=1.0, a=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.set_line_width(5); rgba(ctx, a)
    ctx.move_to(-38, 0); ctx.line_to(38, 0); ctx.stroke()
    for sx in (-1, 1):
        rrect(ctx, sx * 38 - 11, -30, 22, 60, 6)
        rrect(ctx, sx * 52 - 8, -22, 16, 44, 5)
    ctx.set_source_rgba(0.04, 0.04, 0.045, a); ctx.fill_preserve(); rgba(ctx, a); ctx.stroke()
    ctx.restore()

def plate(ctx, x, y, r, a=1.0):
    ctx.new_sub_path(); ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.set_source_rgba(0.06, 0.06, 0.07, a); ctx.fill_preserve()
    ctx.set_line_width(5); rgba(ctx, a); ctx.stroke()
    ctx.new_sub_path(); ctx.arc(x, y, r * 0.25, 0, 2 * math.pi); ctx.stroke()

def zzz(ctx, x, y, t, a=1.0):
    for i in range(3):
        p = (t * 0.8 + i / 3) % 1
        text(ctx, 'z', x + p * 50 + i * 6, y - p * 90, 34 + i * 6, 'DejaVu Sans', a * math.sin(p * math.pi))

def poof(ctx, x, y, p):
    if not 0 <= p < 1: return
    ctx.set_line_width(5); rgba(ctx, 1 - p)
    for k in range(10):
        an = k * math.pi / 5
        r0, r1 = 30 + 120 * p, 60 + 150 * p
        ctx.move_to(x + r0 * math.cos(an), y + r0 * math.sin(an)); ctx.line_to(x + r1 * math.cos(an), y + r1 * math.sin(an))
    ctx.stroke()

def rep_phase(t, events, up=0.18, down=0.2):
    """0..1 lift amount from the closest rep event."""
    best = 0.0
    for e in events:
        d = t - e
        if -up <= d <= 0: best = max(best, 1 + d / up)
        elif 0 < d <= down: best = max(best, 1 - d / down)
    return ease(best)

def count(t, events):
    return sum(1 for e in events if e <= t)

def last_pop(t, events):
    past = [t - e for e in events if e <= t]
    return max(0.0, 1 - min(past) / 0.15) if past else 0.0

# ------------------------------------------------------------ glow + encode
def glow(arr):
    small = cv2.resize(arr, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    small = cv2.subtract(small, (110, 110, 110, 0))
    small = cv2.convertScaleAbs(small, alpha=1.7)
    b1 = cv2.GaussianBlur(small, (0, 0), 5)
    b2 = cv2.GaussianBlur(small, (0, 0), 14)
    b = cv2.addWeighted(b1, 0.7, b2, 0.6, 0)
    b = cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR)
    return cv2.add(arr, b)

def render(fn, T, out, still_times=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    def draw(t):
        ctx.save(); ctx.set_source_rgb(0, 0, 0); ctx.paint(); ctx.restore()
        ctx.save(); fn(ctx, t); ctx.restore(); surf.flush()
        a = np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, :3]
        return glow(np.ascontiguousarray(a))
    if still_times:
        for tt in still_times:
            cv2.imwrite(f'{out}_{tt:05.1f}.jpg', draw(tt))
        return
    tmp = out + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp],
                         stdin=subprocess.PIPE)
    for i in range(int(T * FPS)):
        p.stdin.write(draw(i / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, out)
