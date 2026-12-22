import math, random
try:
    import cairocffi as cairo
except (ImportError, OSError):
    import cairo  # Windows : pycairo (cairo inclus)

W, H = 1080, 1920

def hx(c):
    c = c.lstrip('#')
    if len(c) == 3: c = ''.join(ch * 2 for ch in c)
    return tuple(int(c[i:i+2], 16) / 255 for i in (0, 2, 4))

def src(ctx, c, a=1.0):
    ctx.set_source_rgba(*hx(c), a)

def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()

def lin(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, c, a in stops:
        g.add_color_stop_rgba(o, *hx(c), a)
    return g

def rad(x, y, r0, r1, stops):
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    for o, c, a in stops:
        g.add_color_stop_rgba(o, *hx(c), a)
    return g

def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)

def clamp01(x):
    return max(0.0, min(1.0, x))

# ---------------------------------------------------------------- sky
_sky = {}
def sky(ctx, storm=False, moon=True):
    key = (storm, moon)
    if key not in _sky:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c = cairo.Context(s)
        if storm:
            c.set_source(lin(0, 0, 0, H, [(0, '#05070d', 1), (0.6, '#141a26', 1), (1, '#1b2230', 1)]))
        else:
            c.set_source(lin(0, 0, 0, H, [(0, '#060b1d', 1), (0.55, '#13214070'[:7], 1), (1, '#1d3150', 1)]))
        c.paint()
        rnd = random.Random(7)
        if not storm:
            for i in range(140):
                x, y = rnd.uniform(0, W), rnd.uniform(0, H * 0.55)
                r = rnd.choice([1.2, 1.6, 2.2, 2.8])
                c.arc(x, y, r, 0, 2 * math.pi)
                src(c, '#ffffff', rnd.uniform(0.3, 0.9))
                c.fill()
            if moon:
                c.set_source(rad(820, 360, 0, 260, [(0, '#dfe7ff', 0.35), (1, '#dfe7ff', 0)]))
                c.paint()
                c.arc(820, 360, 70, 0, 2 * math.pi)
                src(c, '#eef2ff')
                c.fill()
                c.arc(845, 345, 62, 0, 2 * math.pi)
                src(c, '#cfd8ee', 0.35)
                c.fill()
        else:
            for i in range(9):
                x, y = rnd.uniform(-200, W), rnd.uniform(80, 800)
                for k in range(5):
                    c.arc(x + k * 70, y + rnd.uniform(-20, 20), rnd.uniform(60, 110), 0, 2 * math.pi)
                src(c, '#0d121b', 0.55)
                c.fill()
        _sky[key] = s
    ctx.set_source_surface(_sky[key], 0, 0)
    ctx.paint()

# ---------------------------------------------------------------- sea
def sea(ctx, y0, t, storm=0.0, moonx=820):
    ctx.rectangle(0, y0, W, H - y0)
    ctx.set_source(lin(0, y0, 0, H, [(0, '#16304d', 1), (1, '#07111f', 1)]))
    ctx.fill()
    if storm < 0.5 and moonx is not None:
        rnd = random.Random(3)
        for i in range(22):
            yy = y0 + 20 + i * 26
            w = rnd.uniform(40, 140) * (1 - i / 30)
            off = 18 * math.sin(t * 1.3 + i)
            ctx.rectangle(moonx - w / 2 + off, yy, w, 5)
            src(ctx, '#dfe7ff', 0.25 * (1 - i / 24))
            ctx.fill()
    amp = 10 + 30 * storm
    for k in range(7):
        yy = y0 + 30 + k * ((H - y0) / 7)
        ctx.move_to(-20, yy)
        for x in range(-20, W + 40, 24):
            ctx.line_to(x, yy + amp * (0.6 + k * 0.12) * math.sin(x * 0.012 + t * (1.2 + storm) + k * 1.7)
                        + amp * 0.4 * math.sin(x * 0.031 - t * 2.1 + k))
        ctx.set_line_width(4 + k)
        src(ctx, '#3d6a96', 0.35 - k * 0.03)
        ctx.stroke()

def front_waves(ctx, y, t, storm=0.0, col='#0b1a2c'):
    amp = 14 + 40 * storm
    ctx.move_to(-20, H)
    for x in range(-20, W + 40, 20):
        ctx.line_to(x, y + amp * math.sin(x * 0.01 + t * 1.6) + amp * 0.5 * math.sin(x * 0.027 - t * 2.4))
    ctx.line_to(W + 40, H)
    ctx.close_path()
    src(ctx, col)
    ctx.fill_preserve()
    ctx.set_line_width(5)
    src(ctx, '#5b88b5', 0.35)
    ctx.stroke()

# ---------------------------------------------------------------- island & lighthouse
def lighthouse(ctx, x, base, h, lit=False, flag=False, beam=0.0, glow=1.0):
    bw, tw = h * 0.22, h * 0.15
    # tower
    ctx.move_to(x - bw / 2, base)
    ctx.line_to(x - tw / 2, base - h)
    ctx.line_to(x + tw / 2, base - h)
    ctx.line_to(x + bw / 2, base)
    ctx.close_path()
    ctx.set_source(lin(x - bw / 2, 0, x + bw / 2, 0, [(0, '#c9cfdb', 1), (0.6, '#e8ecf3', 1), (1, '#9aa3b4', 1)]))
    ctx.fill()
    # gallery
    gy = base - h
    rrect(ctx, x - tw * 0.75, gy - h * 0.03, tw * 1.5, h * 0.035, 3)
    src(ctx, '#20242e')
    ctx.fill()
    # lantern
    lh = h * 0.16
    ctx.rectangle(x - tw * 0.42, gy - h * 0.03 - lh, tw * 0.84, lh)
    src(ctx, '#ffd36b' if lit else '#1a2130')
    ctx.fill()
    for i in range(3):
        ctx.rectangle(x - tw * 0.42 + i * tw * 0.28, gy - h * 0.03 - lh, 3, lh)
        src(ctx, '#20242e')
        ctx.fill()
    # dome
    dy = gy - h * 0.03 - lh
    ctx.arc(x, dy, tw * 0.48, math.pi, 2 * math.pi)
    src(ctx, '#20242e')
    ctx.fill()
    ctx.rectangle(x - 2, dy - tw * 0.48 - h * 0.05, 4, h * 0.05)
    ctx.fill()
    ly = gy - h * 0.03 - lh / 2
    if flag:
        px = x + tw * 0.75
        ctx.rectangle(px, gy - h * 0.35, 4, h * 0.32)
        src(ctx, '#20242e')
        ctx.fill()
    if lit:
        ctx.set_source(rad(x, ly, 0, h * 0.9, [(0, '#ffe39a', 0.55 * glow), (1, '#ffe39a', 0)]))
        ctx.arc(x, ly, h * 0.9, 0, 2 * math.pi)
        ctx.fill()
        if beam is not None:
            L = 1600
            for side in (1, -1):
                a = beam if side == 1 else beam + math.pi
                ex, ey = x + L * math.cos(a), ly + L * math.sin(a) * 0.25
                ctx.move_to(x, ly)
                ctx.line_to(ex, ey - 90)
                ctx.line_to(ex, ey + 90)
                ctx.close_path()
                ctx.set_source(lin(x, ly, ex, ey, [(0, '#ffe39a', 0.45 * glow * abs(math.cos(a))), (1, '#ffe39a', 0)]))
                ctx.fill()
    return ly

def island(ctx, cx, top, w, sea_y, lit=False, flag=False, beam=0.0, lh_scale=1.0, house=True):
    rnd = random.Random(11)
    pts = [(cx - w / 2 - 60, sea_y + 40)]
    n = 10
    for i in range(n + 1):
        f = i / n
        bump = math.sin(f * math.pi)
        y = top + (1 - bump) * (sea_y - top) * 0.55 + rnd.uniform(-12, 12)
        pts.append((cx - w / 2 + f * w, y))
    pts.append((cx + w / 2 + 60, sea_y + 40))
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    ctx.set_source(lin(0, top, 0, sea_y, [(0, '#2a3242', 1), (1, '#141922', 1)]))
    ctx.fill()
    # grass cap
    ctx.move_to(*pts[1])
    for p in pts[2:-1]:
        ctx.line_to(*p)
    ctx.set_line_width(14)
    src(ctx, '#2e4a3c')
    ctx.stroke()
    lx = cx + w * 0.08
    base = top + 8
    if house:
        hw = w * 0.22
        ctx.rectangle(lx - hw - 10, base - hw * 0.45, hw, hw * 0.45)
        src(ctx, '#bfc6d3')
        ctx.fill()
        ctx.move_to(lx - hw - 20, base - hw * 0.45)
        ctx.line_to(lx - hw / 2 - 10, base - hw * 0.75)
        ctx.line_to(lx, base - hw * 0.45)
        ctx.close_path()
        src(ctx, '#3a3f4c')
        ctx.fill()
        for i in range(2):
            ctx.rectangle(lx - hw + 20 + i * hw * 0.45, base - hw * 0.32, hw * 0.16, hw * 0.16)
            src(ctx, '#ffd36b' if lit else '#1a2130')
            ctx.fill()
    return lighthouse(ctx, lx, base, w * 0.42 * lh_scale, lit=lit, flag=flag, beam=beam)

# ---------------------------------------------------------------- ship
def ship(ctx, x, y, s, t, smoke=True, light=True):
    y = y + 5 * s * math.sin(t * 1.4)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.02 * math.sin(t * 1.1))
    ctx.scale(s, s)
    if smoke:
        for i in range(7):
            ph = (t * 0.35 + i / 7) % 1
            ctx.arc(20 - ph * 160, -210 - ph * 190, 24 + ph * 50, 0, 2 * math.pi)
            src(ctx, '#7b8597', 0.35 * (1 - ph))
            ctx.fill()
    # hull
    ctx.move_to(-230, -40)
    ctx.line_to(250, -40)
    ctx.line_to(200, 40)
    ctx.line_to(-190, 40)
    ctx.close_path()
    src(ctx, '#1b1f29')
    ctx.fill()
    ctx.rectangle(-225, -40, 470, 12)
    src(ctx, '#7a2a2a')
    ctx.fill()
    # cabin
    ctx.rectangle(-90, -110, 170, 70)
    src(ctx, '#c9cfdb')
    ctx.fill()
    for i in range(4):
        ctx.rectangle(-75 + i * 40, -92, 22, 22)
        src(ctx, '#ffd36b' if light else '#2a3140')
        ctx.fill()
    # funnel
    ctx.rectangle(0, -210, 46, 100)
    src(ctx, '#2a2e38')
    ctx.fill()
    ctx.rectangle(0, -210, 46, 20)
    src(ctx, '#7a2a2a')
    ctx.fill()
    # mast
    ctx.rectangle(-170, -230, 6, 190)
    src(ctx, '#2a2e38')
    ctx.fill()
    ctx.move_to(-167, -225)
    ctx.line_to(240, -40)
    ctx.set_line_width(2)
    src(ctx, '#2a2e38', 0.8)
    ctx.stroke()
    ctx.restore()

# ---------------------------------------------------------------- character
SKIN = '#e9c7a0'

def person(ctx, x, base, s=1.0, hat='sou', beard=None, coat='#24406a', shirt=False,
           eyes='open', arm=0.0, walk=None, alpha=1.0, mustache=False, face=1, mouth=None,
           lantern=False, notebook=False, run=False):
    ctx.save()
    ctx.translate(x, base)
    ctx.scale(s * face, s)
    if alpha < 1:
        ctx.push_group()
    lean = 0.18 if run else 0.0
    ctx.rotate(lean)
    # legs
    ph = walk if walk is not None else 0
    for i, sgn in enumerate((-1, 1)):
        sw = (math.sin(ph) * (1 if i else -1)) if walk is not None else 0
        ctx.save()
        ctx.translate(sgn * 38, -230)
        ctx.rotate(sw * (0.55 if run else 0.3))
        rrect(ctx, -24, 0, 48, 230, 20)
        src(ctx, '#1d2230')
        ctx.fill()
        rrect(ctx, -30, 200, 70, 36, 16)
        src(ctx, '#121520')
        ctx.fill()
        ctx.restore()
    # body
    body_col = '#e6e2d6' if shirt else coat
    ctx.move_to(-95, -220)
    ctx.curve_to(-105, -380, -90, -500, 0, -505)
    ctx.curve_to(90, -500, 105, -380, 95, -220)
    ctx.close_path()
    src(ctx, body_col)
    ctx.fill()
    if not shirt:
        ctx.rectangle(-4, -500, 8, 270)
        src(ctx, '#000000', 0.25)
        ctx.fill()
        for k in range(3):
            ctx.arc(18, -450 + k * 70, 7, 0, 2 * math.pi)
            src(ctx, '#d9b45a')
            ctx.fill()
    else:
        ctx.move_to(-30, -500); ctx.line_to(0, -455); ctx.line_to(30, -500)
        ctx.set_line_width(5); src(ctx, '#9b958a'); ctx.stroke()
    # arms
    for i, sgn in enumerate((-1, 1)):
        ctx.save()
        ctx.translate(sgn * 88, -480)
        a = 0.15 * sgn
        if i == 1:
            a = 0.15 - arm * 2.6
        if walk is not None and i == 0:
            a += 0.35 * math.sin(ph + math.pi) * (1.6 if run else 1)
        if walk is not None and i == 1 and arm == 0:
            a += 0.35 * math.sin(ph) * (1.6 if run else 1)
        ctx.rotate(a * (1 if sgn > 0 else 1))
        rrect(ctx, -22, 0, 44, 220, 20)
        src(ctx, body_col)
        ctx.fill()
        ctx.arc(0, 225, 22, 0, 2 * math.pi)
        src(ctx, SKIN)
        ctx.fill()
        if lantern and i == 1:
            ctx.set_source(rad(0, 290, 0, 420, [(0, '#ffd36b', 0.45), (1, '#ffd36b', 0)]))
            ctx.arc(0, 290, 420, 0, 2 * math.pi)
            ctx.fill()
            ctx.rectangle(-4, 240, 8, 20); src(ctx, '#2a2e38'); ctx.fill()
            rrect(ctx, -24, 258, 48, 64, 8); src(ctx, '#ffd36b'); ctx.fill()
            ctx.rectangle(-28, 252, 56, 10); src(ctx, '#2a2e38'); ctx.fill()
        if notebook and i == 1:
            ctx.rectangle(-40, 200, 80, 100); src(ctx, '#e8e2cf'); ctx.fill()
        ctx.restore()
    # head
    hy = -600
    ctx.arc(0, hy, 105, 0, 2 * math.pi)
    src(ctx, SKIN)
    ctx.fill()
    if beard:
        ctx.move_to(-100, hy + 5)
        ctx.curve_to(-95, hy + 140, 95, hy + 140, 100, hy + 5)
        ctx.curve_to(60, hy + 50, -60, hy + 50, -100, hy + 5)
        src(ctx, beard)
        ctx.fill()
    if mustache:
        ctx.move_to(-50, hy + 40)
        ctx.curve_to(-20, hy + 20, 20, hy + 20, 50, hy + 40)
        ctx.curve_to(20, hy + 32, -20, hy + 32, -50, hy + 40)
        src(ctx, '#3b2a20'); ctx.fill()
    # eyes
    for sgn in (-1, 1):
        if eyes == 'open':
            ctx.arc(sgn * 36 + 12, hy - 10, 11, 0, 2 * math.pi)
            src(ctx, '#151515'); ctx.fill()
        elif eyes == 'wide':
            ctx.arc(sgn * 36 + 12, hy - 12, 17, 0, 2 * math.pi)
            src(ctx, '#ffffff'); ctx.fill()
            ctx.arc(sgn * 36 + 14, hy - 12, 8, 0, 2 * math.pi)
            src(ctx, '#151515'); ctx.fill()
        elif eyes == 'worried':
            ctx.arc(sgn * 36 + 12, hy - 6, 10, 0, 2 * math.pi)
            src(ctx, '#151515'); ctx.fill()
            ctx.move_to(sgn * 18 + 12, hy - 40); ctx.line_to(sgn * 56 + 12, hy - 30 - (12 if sgn > 0 else -12) * -1)
            ctx.set_line_width(7); src(ctx, '#3b2a20'); ctx.stroke()
    if mouth == 'o':
        ctx.arc(14, hy + 48, 16, 0, 2 * math.pi)
        src(ctx, '#3a1414'); ctx.fill()
    elif not beard:
        ctx.move_to(-10, hy + 50); ctx.line_to(36, hy + 50)
        ctx.set_line_width(6); src(ctx, '#5a3b2b'); ctx.stroke()
    # hat
    if hat == 'sou':
        ctx.move_to(-150, hy - 40)
        ctx.curve_to(-120, hy - 190, 120, hy - 190, 150, hy - 40)
        ctx.curve_to(80, hy - 70, -80, hy - 70, -150, hy - 40)
        src(ctx, '#e0b23a'); ctx.fill()
    elif hat == 'cap':
        ctx.arc(0, hy - 60, 100, math.pi, 2 * math.pi)
        src(ctx, '#1c2a44'); ctx.fill()
        rrect(ctx, -10, hy - 72, 150, 22, 10)
        src(ctx, '#121a2b'); ctx.fill()
        ctx.rectangle(-100, hy - 80, 200, 14)
        src(ctx, '#d9b45a'); ctx.fill()
    elif hat == 'bowler':
        ctx.arc(0, hy - 70, 85, math.pi, 2 * math.pi)
        src(ctx, '#151820'); ctx.fill()
        rrect(ctx, -130, hy - 78, 260, 24, 12)
        ctx.fill()
    elif hat == 'hair':
        ctx.arc(0, hy - 20, 108, math.pi * 1.05, math.pi * 1.95)
        src(ctx, '#4a3324'); ctx.fill()
    if alpha < 1:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(alpha)
    ctx.restore()

KEEPERS = {
    'James': dict(hat='cap', beard='#6b6b6b', coat='#24406a'),
    'Thomas': dict(hat='sou', beard=None, coat='#2d4f3e'),
    'Donald': dict(hat='hair', beard='#4a3324', coat='#5a3a2a'),
    'Joseph': dict(hat='sou', beard='#7a5636', coat='#3a3f5c'),
}

# ---------------------------------------------------------------- weather
def rain(ctx, t, n=180, a=0.35, wind=0.5):
    rnd = random.Random(5)
    ctx.set_line_width(3)
    src(ctx, '#c8d6ea', a)
    for i in range(n):
        x0, y0, sp = rnd.uniform(-300, W), rnd.uniform(0, H), rnd.uniform(1400, 2200)
        y = (y0 + t * sp) % (H + 200) - 100
        x = (x0 + (y - y0) * wind) % (W + 300) - 150
        ctx.move_to(x, y)
        ctx.line_to(x + 40 * wind, y + 70)
    ctx.stroke()

def flash(ctx, t, times, strength=0.75):
    a = 0
    for tt in times:
        d = t - tt
        if 0 <= d < 0.5:
            a = max(a, strength * (math.exp(-d * 10) + 0.5 * math.exp(-max(0, d - 0.12) * 12) * (d > 0.12)))
    if a > 0.01:
        src(ctx, '#e8efff', min(1, a))
        ctx.paint()

def bolt(ctx, t, tt, x):
    d = t - tt
    if not 0 <= d < 0.25:
        return
    rnd = random.Random(int(tt * 100))
    ctx.move_to(x, 0)
    y = 0
    while y < 900:
        x += rnd.uniform(-60, 60); y += rnd.uniform(60, 120)
        ctx.line_to(x, y)
    ctx.set_line_width(8)
    src(ctx, '#ffffff', 1 - d * 4)
    ctx.stroke()

# ---------------------------------------------------------------- interiors
def wall(ctx, col='#2a2320', floor_y=1500):
    ctx.rectangle(0, 0, W, floor_y)
    src(ctx, col); ctx.fill()
    for i in range(0, W, 90):
        ctx.rectangle(i, 0, 4, floor_y)
        src(ctx, '#000000', 0.25); ctx.fill()
    ctx.rectangle(0, floor_y, W, H - floor_y)
    ctx.set_source(lin(0, floor_y, 0, H, [(0, '#3a2c22', 1), (1, '#1c140f', 1)]))
    ctx.fill()
    ctx.rectangle(0, floor_y - 10, W, 14)
    src(ctx, '#15100c'); ctx.fill()

def window(ctx, x, y, w, h, t, storm=True):
    ctx.rectangle(x, y, w, h)
    src(ctx, '#0d1420'); ctx.fill()
    if storm:
        ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
        rnd = random.Random(2)
        ctx.set_line_width(3); src(ctx, '#7d93b5', 0.5)
        for i in range(30):
            yy = (rnd.uniform(0, h) + t * 900) % h + y
            xx = rnd.uniform(x, x + w)
            ctx.move_to(xx, yy); ctx.line_to(xx + 12, yy + 30)
        ctx.stroke(); ctx.restore()
    ctx.rectangle(x, y, w, h)
    ctx.set_line_width(16); src(ctx, '#4a3a2c'); ctx.stroke()
    ctx.rectangle(x + w / 2 - 5, y, 10, h); ctx.rectangle(x, y + h / 2 - 5, w, 10)
    src(ctx, '#4a3a2c'); ctx.fill()

def bed(ctx, x, y, messy=True, t=0):
    rrect(ctx, x, y, 380, 60, 10); src(ctx, '#5a4030'); ctx.fill()
    ctx.rectangle(x, y - 120, 22, 200); ctx.rectangle(x + 358, y - 60, 22, 140); ctx.fill()
    rrect(ctx, x + 30, y - 40, 90, 44, 18); src(ctx, '#dcd6c8'); ctx.fill()
    if messy:
        ctx.move_to(x + 120, y - 10)
        ctx.curve_to(x + 170, y - 80, x + 230, y + 20, x + 280, y - 50)
        ctx.curve_to(x + 320, y - 90, x + 370, y - 10, x + 360, y + 10)
        ctx.line_to(x + 300, y + 70); ctx.line_to(x + 140, y + 60)
        ctx.close_path()
    else:
        rrect(ctx, x + 120, y - 20, 240, 40, 10)
    src(ctx, '#7a2f2f'); ctx.fill()

def clock(ctx, x, y, r, t, stopped=True):
    ctx.arc(x, y, r + 14, 0, 2 * math.pi); src(ctx, '#4a3a2c'); ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi); src(ctx, '#e8e2cf'); ctx.fill()
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8)
        ctx.line_to(x + math.cos(a) * r * 0.92, y + math.sin(a) * r * 0.92)
    ctx.set_line_width(5); src(ctx, '#2a2a2a'); ctx.stroke()
    m = 0.0 if stopped else t * 2
    for ang, ln, lw in ((-math.pi / 2 + 4.2, 0.5, 9), (-math.pi / 2 + 0.6 + m, 0.78, 6)):
        ctx.move_to(x, y); ctx.line_to(x + math.cos(ang) * r * ln, y + math.sin(ang) * r * ln)
        ctx.set_line_width(lw); src(ctx, '#1a1a1a'); ctx.stroke()
    ctx.arc(x, y, 8, 0, 2 * math.pi); ctx.fill()

def vignette_surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    c.set_source(rad(W / 2, H / 2, H * 0.3, H * 0.75, [(0, '#000000', 0), (1, '#000000', 0.45)]))
    c.paint()
    return s

from collections import namedtuple
_TE = namedtuple('TE', 'x_bearing y_bearing width height x_advance y_advance')
def te(ctx, s):
    return _TE(*ctx.text_extents(s))
