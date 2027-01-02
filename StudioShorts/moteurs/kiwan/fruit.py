from art import *

GY = 1180  # ground line

# ------------------------------------------------------------------ environment
_bgc = {}
def day_bg(ctx, kind='day'):
    if kind not in _bgc:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
        if kind == 'day':
            c.set_source(lin(0, 0, 0, GY, [(0, '#5bb8f0', 1), (1, '#bfe6ff', 1)])); c.paint()
            c.set_source(rad(850, 420, 0, 260, [(0, '#fff6c8', 0.9), (1, '#fff6c8', 0)])); c.paint()
            c.arc(850, 420, 70, 0, 2 * math.pi); src(c, '#fff3b0'); c.fill()
            rnd = random.Random(2)
            for i in range(5):
                x, y = rnd.uniform(-100, W), rnd.uniform(450, 700)
                for k in range(4):
                    c.arc(x + k * 55, y + rnd.uniform(-15, 10), rnd.uniform(40, 65), 0, 2 * math.pi)
                src(c, '#ffffff', 0.85); c.fill()
            for j, (col, yb, amp) in enumerate((('#7fc46a', GY - 120, 70), ('#5aa850', GY - 40, 50))):
                c.move_to(0, GY)
                for x in range(0, W + 30, 30):
                    c.line_to(x, yb - amp * (0.5 + 0.5 * math.sin(x * 0.006 + j * 2)))
                c.line_to(W, GY); c.close_path(); src(c, col); c.fill()
            c.rectangle(0, GY, W, H - GY); c.set_source(lin(0, GY, 0, H, [(0, '#5d5f66', 1), (1, '#3b3c41', 1)])); c.fill()
            c.rectangle(0, GY, W, 14); src(c, '#4b8a43'); c.fill()
        elif kind == 'sunset':
            c.set_source(lin(0, 0, 0, GY, [(0, '#3b2a6e', 1), (0.6, '#f0846a', 1), (1, '#ffd08a', 1)])); c.paint()
            c.arc(540, GY - 60, 160, 0, 2 * math.pi); src(c, '#ffe2a0', 0.9); c.fill()
            c.move_to(0, GY)
            for x in range(0, W + 30, 30):
                c.line_to(x, GY - 90 - 60 * math.sin(x * 0.005))
            c.line_to(W, GY); c.close_path(); src(c, '#4a2f55'); c.fill()
            c.rectangle(0, GY, W, H - GY); c.set_source(lin(0, GY, 0, H, [(0, '#3a2e3c', 1), (1, '#1d1720', 1)])); c.fill()
        elif kind == 'night':
            c.set_source(lin(0, 0, 0, H, [(0, '#0d1430', 1), (1, '#1c2546', 1)])); c.paint()
        _bgc[kind] = s
    ctx.set_source_surface(_bgc[kind], 0, 0); ctx.paint()

def road_lines(ctx, t, speed=600):
    off = (t * speed) % 240
    for i in range(-1, 6):
        x = i * 240 - off
        rrect(ctx, x, GY + 260, 140, 18, 6); src(ctx, '#f2f2f2', 0.8); ctx.fill()

def trees(ctx, t, speed=0, y=GY):
    off = (t * speed) % 380
    for i in range(-1, 4):
        x = i * 380 - off + 120
        ctx.rectangle(x - 10, y - 120, 20, 120); src(ctx, '#6b4a33'); ctx.fill()
        ctx.arc(x, y - 170, 75, 0, 2 * math.pi); src(ctx, '#3f8a3c'); ctx.fill()
        ctx.arc(x - 30, y - 190, 45, 0, 2 * math.pi); src(ctx, '#56a14d'); ctx.fill()

# ------------------------------------------------------------------ face
def eyes(ctx, x, y, r, look=(0.25, 0), iris='#4a8a2a', mood='normal', blink=False):
    for sx in (-1, 1):
        ex = x + sx * r * 1.15
        if blink:
            ctx.move_to(ex - r, y); ctx.line_to(ex + r, y); ctx.set_line_width(r * 0.25); src(ctx, '#222'); ctx.stroke(); continue
        ctx.save(); ctx.translate(ex, y); ctx.scale(1, 1.15)
        ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore(); src(ctx, '#ffffff'); ctx.fill()
        ix, iy = ex + look[0] * r * 0.45, y + look[1] * r * 0.45
        ctx.arc(ix, iy, r * 0.62, 0, 2 * math.pi); src(ctx, iris); ctx.fill()
        ctx.arc(ix, iy, r * 0.33, 0, 2 * math.pi); src(ctx, '#111'); ctx.fill()
        ctx.arc(ix - r * 0.2, iy - r * 0.25, r * 0.17, 0, 2 * math.pi); src(ctx, '#fff'); ctx.fill()
        if mood == 'sad':
            ctx.move_to(ex - r, y - r * 1.25 - (sx * r * 0.3)); ctx.line_to(ex + r, y - r * 1.25 + sx * r * 0.3)
            ctx.set_line_width(r * 0.2); src(ctx, '#2a1a10'); ctx.stroke()
        elif mood == 'mean':
            ctx.move_to(ex - r, y - r * 1.2 + sx * r * 0.35); ctx.line_to(ex + r, y - r * 1.2 - sx * r * 0.35)
            ctx.set_line_width(r * 0.25); src(ctx, '#2a1a10'); ctx.stroke()

def mouth(ctx, x, y, w, kind='smile'):
    ctx.set_line_width(w * 0.12); src(ctx, '#3a1a12')
    if kind == 'smile':
        ctx.arc(x, y - w * 0.3, w * 0.5, 0.2 * math.pi, 0.8 * math.pi); ctx.stroke()
    elif kind == 'sad':
        ctx.arc(x, y + w * 0.45, w * 0.45, 1.2 * math.pi, 1.8 * math.pi); ctx.stroke()
    elif kind == 'laugh':
        ctx.move_to(x - w * 0.5, y); ctx.curve_to(x - w * 0.4, y + w * 0.7, x + w * 0.4, y + w * 0.7, x + w * 0.5, y); ctx.close_path()
        src(ctx, '#5a1a1a'); ctx.fill()
    elif kind == 'smirk':
        ctx.move_to(x - w * 0.4, y); ctx.curve_to(x, y + w * 0.15, x + w * 0.3, y + w * 0.05, x + w * 0.5, y - w * 0.2); ctx.stroke()
    elif kind == 'o':
        ctx.arc(x, y, w * 0.22, 0, 2 * math.pi); src(ctx, '#5a1a1a'); ctx.fill()

def limbs(ctx, x, y, s, col='#3a2a1e', arm=0.0, wave=0.0, legs=True, t=0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(12 * s); src(ctx, col)
    for sx in (-1, 1):
        a = arm if sx > 0 else 0
        wv = wave * math.sin(t * 10) if sx > 0 else 0
        ctx.move_to(x + sx * 95 * s, y)
        ctx.line_to(x + sx * (150 * s) , y + 70 * s - a * 160 * s + wv * 30 * s)
        ctx.stroke()
    if legs:
        for sx in (-1, 1):
            ctx.move_to(x + sx * 40 * s, y + 110 * s); ctx.line_to(x + sx * 50 * s, y + 200 * s); ctx.stroke()
            ctx.save(); ctx.translate(x + sx * 60 * s, y + 205 * s); ctx.scale(1, 0.5)
            ctx.arc(0, 0, 22 * s, 0, 2 * math.pi); ctx.restore(); ctx.fill()

# ------------------------------------------------------------------ characters (x, y = body centre)
def kiwi(ctx, x, y, s=1.0, t=0, mood='normal', mouth_k='smile', helmet=True, look=(0.2, 0), blink=False, tear=0.0, sweat=False, arm=0.0, wave=0.0, legs=True, alpha=1.0):
    ctx.new_path()
    ctx.save()
    if alpha < 1: ctx.push_group()
    limbs(ctx, x, y + 40 * s, s, '#4a3424', arm, wave, legs, t)
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 1.12)
    ctx.arc(0, 0, 130 * s, 0, 2 * math.pi); ctx.restore()
    ctx.set_source(rad(x - 40 * s, y - 50 * s, 10 * s, 170 * s, [(0, '#a5784d', 1), (0.7, '#7a5534', 1), (1, '#5a3d24', 1)])); ctx.fill()
    rnd = random.Random(1)
    ctx.set_line_width(3 * s); src(ctx, '#5a3d24', 0.9)
    for i in range(140):
        a = rnd.uniform(0, 2 * math.pi); r = 130 * s
        px, py = x + r * math.cos(a), y + r * 1.12 * math.sin(a)
        ctx.move_to(px, py); ctx.line_to(px + 12 * s * math.cos(a + rnd.uniform(-0.4, 0.4)), py + 12 * s * math.sin(a + rnd.uniform(-0.4, 0.4)))
    for i in range(80):
        px, py = x + rnd.uniform(-90, 90) * s, y + rnd.uniform(-100, 100) * s
        a = rnd.uniform(0, 6.28)
        ctx.move_to(px, py); ctx.line_to(px + 7 * s * math.cos(a), py + 7 * s * math.sin(a))
    ctx.stroke()
    eyes(ctx, x + 8 * s, y - 15 * s, 30 * s, look, '#5aa02c', mood, blink)
    mouth(ctx, x + 8 * s, y + 50 * s, 50 * s, mouth_k)
    if helmet:
        ctx.save(); ctx.translate(x, y - 105 * s); ctx.scale(1, 0.62)
        ctx.arc(0, 0, 135 * s, math.pi, 2 * math.pi); ctx.close_path(); ctx.restore()
        src(ctx, '#f4f4f4'); ctx.fill()
        for k in (-1, 0, 1):
            rrect(ctx, x + k * 45 * s - 12 * s, y - 175 * s, 24 * s, 40 * s, 10 * s); src(ctx, '#9ad04a'); ctx.fill()
    if sweat:
        ctx.move_to(x + 120 * s, y - 80 * s); ctx.curve_to(x + 135 * s, y - 50 * s, x + 145 * s, y - 40 * s, x + 130 * s, y - 30 * s)
        ctx.curve_to(x + 115 * s, y - 40 * s, x + 118 * s, y - 55 * s, x + 120 * s, y - 80 * s); src(ctx, '#8fd3ff'); ctx.fill()
    if tear > 0:
        ty = y + 10 * s + tear * 90 * s
        ctx.arc(x - 30 * s, ty, 9 * s, 0, 2 * math.pi); src(ctx, '#8fd3ff'); ctx.fill()
    if alpha < 1: ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)
    ctx.restore()

def pineapple(ctx, x, y, s=1.0, t=0, mouth_k='smirk', mood='mean', arm=0.0, glasses=True, legs=True, laugh=False):
    ctx.new_path()
    limbs(ctx, x, y + 60 * s, s * 1.05, '#6a4a12', arm, 0, legs, t)
    # crown
    for i, a in enumerate(range(-60, 61, 20)):
        r = math.radians(a - 90)
        ln = (150 - abs(a) * 0.9) * s
        bx, by = x, y - 150 * s
        ctx.move_to(bx - 18 * s, by); ctx.line_to(bx + ln * math.cos(r), by + ln * math.sin(r)); ctx.line_to(bx + 18 * s, by); ctx.close_path()
        src(ctx, '#3e9a3a' if i % 2 else '#2f7d2e'); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 1.3)
    ctx.arc(0, 0, 120 * s, 0, 2 * math.pi); ctx.restore()
    ctx.set_source(rad(x - 40 * s, y - 60 * s, 10 * s, 190 * s, [(0, '#ffd75a', 1), (0.7, '#e5a92a', 1), (1, '#b77a17', 1)])); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    ctx.set_line_width(4 * s); src(ctx, '#9a6512', 0.7)
    for k in range(-8, 9):
        ctx.move_to(x + k * 40 * s - 200 * s, y - 200 * s); ctx.line_to(x + k * 40 * s + 200 * s, y + 200 * s)
        ctx.move_to(x + k * 40 * s + 200 * s, y - 200 * s); ctx.line_to(x + k * 40 * s - 200 * s, y + 200 * s)
    ctx.stroke(); ctx.restore()
    if glasses:
        for sx in (-1, 1):
            rrect(ctx, x + sx * 50 * s - 42 * s, y - 55 * s, 84 * s, 48 * s, 20 * s)
            ctx.set_source(lin(0, y - 55 * s, 0, y - 7 * s, [(0, '#9fe3ff', 1), (0.5, '#2a5a8a', 1), (1, '#111a2a', 1)])); ctx.fill()
        ctx.rectangle(x - 10 * s, y - 40 * s, 20 * s, 8 * s); src(ctx, '#222'); ctx.fill()
        if mood == 'mean':
            for sx in (-1, 1):
                ctx.move_to(x + sx * 90 * s, y - 80 * s); ctx.line_to(x + sx * 15 * s, y - 62 * s)
            ctx.set_line_width(9 * s); src(ctx, '#5a3a0a'); ctx.stroke()
    else:
        eyes(ctx, x, y - 30 * s, 28 * s, (0.2, 0), '#8a5a1a', mood)
    mouth(ctx, x, y + 50 * s, 70 * s, 'laugh' if laugh else mouth_k)

def banana(ctx, x, y, s=1.0, t=0, mouth_k='laugh', phone=True, legs=True):
    ctx.new_path()
    limbs(ctx, x, y + 80 * s, s * 0.8, '#6a5a12', 0.8 if phone else 0, 0, legs, t)
    ctx.move_to(x - 40 * s, y - 200 * s)
    ctx.curve_to(x + 110 * s, y - 120 * s, x + 110 * s, y + 120 * s, x - 20 * s, y + 200 * s)
    ctx.curve_to(x + 40 * s, y + 80 * s, x + 30 * s, y - 100 * s, x - 70 * s, y - 180 * s)
    ctx.close_path()
    ctx.set_source(lin(x - 60 * s, 0, x + 100 * s, 0, [(0, '#e8c52a', 1), (0.6, '#ffe45a', 1), (1, '#c9a41a', 1)])); ctx.fill()
    ctx.rectangle(x - 75 * s, y - 210 * s, 30 * s, 26 * s); src(ctx, '#5a4a1a'); ctx.fill()
    eyes(ctx, x + 45 * s, y - 40 * s, 20 * s, (0.3, 0), '#3a6a9a')
    mouth(ctx, x + 50 * s, y + 25 * s, 40 * s, mouth_k)
    if phone:
        rrect(ctx, x + 150 * s, y - 30 * s, 50 * s, 90 * s, 10 * s); src(ctx, '#222'); ctx.fill()
        if int(t * 3) % 2 == 0:
            ctx.arc(x + 175 * s, y - 15 * s, 7 * s, 0, 2 * math.pi); src(ctx, '#ff3b3b'); ctx.fill()

def watermelon(ctx, x, y, s=1.0, t=0, mouth_k='laugh', arm=0.0, legs=True):
    ctx.new_path()
    limbs(ctx, x, y + 80 * s, s * 1.4, '#1f4a1a', arm, 0, legs, t)
    ctx.arc(x, y, 175 * s, 0, 2 * math.pi)
    ctx.set_source(rad(x - 60 * s, y - 60 * s, 10 * s, 220 * s, [(0, '#5cbf4a', 1), (1, '#1f6a22', 1)])); ctx.fill_preserve()
    ctx.save(); ctx.clip(); ctx.set_line_width(26 * s); src(ctx, '#174a17', 0.8)
    for k in range(-3, 4):
        ctx.move_to(x + k * 60 * s, y - 200 * s)
        ctx.curve_to(x + k * 60 * s + 40 * s, y - 60 * s, x + k * 60 * s - 40 * s, y + 60 * s, x + k * 60 * s, y + 200 * s)
    ctx.stroke(); ctx.restore()
    eyes(ctx, x + 10 * s, y - 40 * s, 26 * s, (0.2, 0), '#3a2a1a', 'mean')
    mouth(ctx, x + 10 * s, y + 45 * s, 80 * s, mouth_k)

def fig(ctx, x, y, s=1.0, t=0, silhouette=False):
    ctx.new_path()
    ctx.move_to(x, y - 190 * s)
    ctx.curve_to(x + 60 * s, y - 120 * s, x + 150 * s, y - 20 * s, x + 130 * s, y + 80 * s)
    ctx.curve_to(x + 110 * s, y + 170 * s, x - 110 * s, y + 170 * s, x - 130 * s, y + 80 * s)
    ctx.curve_to(x - 150 * s, y - 20 * s, x - 60 * s, y - 120 * s, x, y - 190 * s)
    if silhouette:
        src(ctx, '#140c1c'); ctx.fill()
        ctx.arc(x - 30 * s, y - 20 * s, 9 * s, 0, 2 * math.pi); ctx.arc(x + 40 * s, y - 20 * s, 9 * s, 0, 2 * math.pi)
        src(ctx, '#ffd36b', 0.9); ctx.fill()
    else:
        ctx.set_source(rad(x - 40 * s, y - 40 * s, 10 * s, 200 * s, [(0, '#9a5aa8', 1), (1, '#4a2058', 1)])); ctx.fill()
        eyes(ctx, x + 5 * s, y - 20 * s, 22 * s, (0.2, 0), '#4a2a1a')
        for sd in (-1, 1):
            ctx.save(); ctx.translate(x + 5 * s + sd * 38 * s, y + 30 * s); ctx.rotate(-sd * 0.35); ctx.scale(1, 0.45)
            ctx.arc(0, 0, 46 * s, 0, 2 * math.pi); ctx.restore(); src(ctx, '#f2f2f2'); ctx.fill()
        ctx.arc(x + 5 * s, y + 70 * s, 16 * s, 0.15 * math.pi, 0.85 * math.pi); ctx.set_line_width(6 * s); src(ctx, '#3a1a2a'); ctx.stroke()
    # cap
    ctx.save(); ctx.translate(x, y - 130 * s); ctx.scale(1, 0.55)
    ctx.arc(0, 0, 80 * s, math.pi, 2 * math.pi); ctx.close_path(); ctx.restore()
    src(ctx, '#140c1c' if silhouette else '#f2f2f2'); ctx.fill()
    rrect(ctx, x + 20 * s, y - 140 * s, 110 * s, 18 * s, 8 * s); src(ctx, '#140c1c' if silhouette else '#2a5aa8'); ctx.fill()

# ------------------------------------------------------------------ bike
def bike(ctx, x, y, s=1.0, t=0, col='#b8452e', rusty=True, spin=True, carbon=False):
    ctx.new_path()
    """x,y = bottom bracket; wheels on ground at y + 70*s"""
    wr = 95 * s
    rear, front = (x - 150 * s, y + 70 * s - wr), (x + 150 * s, y + 70 * s - wr)
    ang = t * 8 if spin else 0
    for cx, cy in (rear, front):
        ctx.arc(cx, cy, wr, 0, 2 * math.pi); ctx.set_line_width(14 * s); src(ctx, '#1a1a1a'); ctx.stroke()
        ctx.arc(cx, cy, wr - 9 * s, 0, 2 * math.pi); ctx.set_line_width(4 * s); src(ctx, '#d4af37' if carbon else '#9a9a9a'); ctx.stroke()
        ctx.set_line_width(2 * s); src(ctx, '#bbbbbb')
        for k in range(12):
            a = ang + k * math.pi / 6
            ctx.move_to(cx, cy); ctx.line_to(cx + (wr - 10 * s) * math.cos(a), cy + (wr - 10 * s) * math.sin(a))
        ctx.stroke()
    seat = (x - 40 * s, y - 150 * s); head = (x + 110 * s, y - 140 * s)
    fc = '#151515' if carbon else col
    ctx.set_line_width(13 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); src(ctx, fc)
    for a, b in ((rear, (x, y)), ((x, y), seat), (seat, rear), (seat, head), ((x, y), head), (head, front)):
        ctx.move_to(*a); ctx.line_to(*b)
    ctx.stroke()
    if carbon:
        ctx.set_line_width(4 * s); src(ctx, '#d4af37')
        ctx.move_to(*seat); ctx.line_to(*head); ctx.stroke()
    if rusty and not carbon:
        rnd = random.Random(4)
        for i in range(14):
            p = rnd.random(); a, b = [((x, y), seat), (seat, head), ((x, y), head), (rear, (x, y))][i % 4]
            ctx.arc(a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p, rnd.uniform(3, 7) * s, 0, 2 * math.pi)
            src(ctx, '#6a3a1a', 0.9); ctx.fill()
    # saddle & bars
    rrect(ctx, seat[0] - 40 * s, seat[1] - 18 * s, 80 * s, 16 * s, 8 * s); src(ctx, '#222'); ctx.fill()
    ctx.move_to(head[0], head[1]); ctx.line_to(head[0] + 25 * s, head[1] - 30 * s); ctx.line_to(head[0] + 55 * s, head[1] - 20 * s)
    ctx.curve_to(head[0] + 75 * s, head[1], head[0] + 60 * s, head[1] + 20 * s, head[0] + 45 * s, head[1] + 15 * s)
    ctx.set_line_width(9 * s); src(ctx, '#222'); ctx.stroke()
    # crank
    ca = t * 6 if spin else 0.6
    ctx.arc(x, y, 18 * s, 0, 2 * math.pi); src(ctx, '#555'); ctx.fill()
    pedals = [(x + 40 * s * math.cos(ca + k * math.pi), y + 40 * s * math.sin(ca + k * math.pi)) for k in (0, 1)]
    ctx.set_line_width(7 * s); src(ctx, '#777')
    for p in pedals: ctx.move_to(x, y); ctx.line_to(*p)
    ctx.stroke()
    return seat, head, pedals

def rider(ctx, who, x, y, s=1.0, t=0, pedal=True, **kw):
    ctx.new_path()
    """fruit riding bike; y = bottom bracket"""
    carbon = who in ('rico',)
    seat, head, pedals = bike(ctx, x, y, s, t, spin=pedal, carbon=carbon, rusty=(who == 'kiwi'),
                              col={'kiwi': '#b8452e', 'banana': '#2a6ad0', 'melon': '#2aa05a', 'rico': '#111'}.get(who, '#888'))
    bob = 4 * s * math.sin(t * 12) if pedal else 0
    bx, by = seat[0] + 30 * s, seat[1] - 120 * s + bob
    ctx.set_line_width(12 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); src(ctx, '#3a2a1e')
    for p in pedals:
        knee = ((bx + p[0]) / 2 + 40 * s, (by + 100 * s + p[1]) / 2 - 20 * s)
        ctx.move_to(bx, by + 100 * s); ctx.line_to(*knee); ctx.line_to(*p)
    ctx.move_to(bx + 60 * s, by + 20 * s); ctx.line_to(head[0] + 50 * s, head[1] - 20 * s)
    ctx.stroke()
    if who == 'kiwi':
        kiwi(ctx, bx, by, 0.7 * s, t, legs=False, **kw)
    elif who == 'rico':
        pineapple(ctx, bx, by, 0.6 * s, t, legs=False, **kw)
    elif who == 'banana':
        banana(ctx, bx - 20 * s, by - 20 * s, 0.55 * s, t, phone=False, legs=False, mouth_k='smile')
    elif who == 'melon':
        watermelon(ctx, bx, by, 0.5 * s, t, legs=False, mouth_k='smile')

def bubble(ctx, x, y, w, h, txt, size=60, tail=(-1, 1)):
    rrect(ctx, x - w / 2, y - h / 2, w, h, 40); src(ctx, '#ffffff'); ctx.fill_preserve()
    ctx.set_line_width(6); src(ctx, '#111'); ctx.stroke()
    ctx.move_to(x + tail[0] * w * 0.2, y + h / 2 - 3); ctx.line_to(x + tail[0] * w * 0.35, y + h / 2 + 60); ctx.line_to(x + tail[0] * w * 0.05, y + h / 2 - 3)
    src(ctx, '#ffffff'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(size); e = te(ctx, txt)
    ctx.move_to(x - e.x_advance / 2, y + size * 0.35); src(ctx, '#111'); ctx.show_text(txt)

def tag(ctx, x, y, txt, col='#ffd36b', k=1.0):
    if k <= 0: return
    ctx.select_font_face('Anton'); ctx.set_font_size(54); e = te(ctx, txt)
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k)
    rrect(ctx, -e.x_advance / 2 - 26, -48, e.x_advance + 52, 80, 40); src(ctx, col); ctx.fill()
    ctx.move_to(-e.x_advance / 2, 14); src(ctx, '#111'); ctx.show_text(txt); ctx.restore()

def cam(ctx, t, d, z0=1.0, z1=1.08, cx=W / 2, cy=H / 2, dx=0):
    f = t / max(d, 0.01); z = z0 + (z1 - z0) * f
    ctx.translate(cx + dx * f, cy); ctx.scale(z, z); ctx.translate(-cx, -cy)

# ------------------------------------------------------------------ scenes
def hook(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    day_bg(ctx, 'sunset')
    road_lines(ctx, t, 900)
    for i in range(6):
        y = 640 + i * 80
        ctx.rectangle(0, y, W, 40); src(ctx, ['#e53935', '#fb8c00', '#fdd835', '#43a047', '#1e88e5', '#8e24aa'][i], 0.18); ctx.fill()
    rider(ctx, 'kiwi', 540, GY - 70, 1.15, t, mood='normal', mouth_k='smile', look=(0.4, 0))

def kiwan_intro(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=950)
    day_bg(ctx)
    kiwi(ctx, 540, 960, 1.4, t, wave=1.0, arm=0.9, mouth_k='smile', blink=(t % 2.5) > 2.35)
    tag(ctx, 540, 640, 'KIWAN', k=ease((t - 0.3) / 0.25))

def old_bike(ctx, t, d, part):
    cam(ctx, t, d, 1.15, 1.25, cy=980)
    day_bg(ctx)
    bike(ctx, 540, GY - 90, 1.6, t, spin=False)
    for i in range(4):
        ph = (t * 1.2 + i / 4) % 1
        px, py = 300 + i * 160, 760 + (i % 2) * 120
        sz = 26 * math.sin(ph * math.pi)
        ctx.move_to(px - sz, py); ctx.line_to(px + sz, py); ctx.move_to(px, py - sz); ctx.line_to(px, py + sz)
        ctx.set_line_width(6); src(ctx, '#fff7c0'); ctx.stroke()
    tag(ctx, 540, 650, 'LE VÉLO DE PAPI', k=ease((t - 0.3) / 0.25))

def club_bg(ctx, t):
    day_bg(ctx)
    ctx.rectangle(80, 640, 920, 540); src(ctx, '#e9dcc5'); ctx.fill()
    ctx.move_to(50, 650); ctx.line_to(540, 470); ctx.line_to(1030, 650); ctx.close_path(); src(ctx, '#a8432e'); ctx.fill()
    rrect(ctx, 200, 690, 680, 100, 16); src(ctx, '#2a5aa8'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(58); e = te(ctx, 'VÉLO CLUB FRUITVILLE')
    ctx.move_to(540 - e.x_advance / 2, 762); src(ctx, '#ffffff'); ctx.show_text('VÉLO CLUB FRUITVILLE')
    rrect(ctx, 460, 900, 160, 280, 10); src(ctx, '#6b4a33'); ctx.fill()

def club_arrive(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08, cy=1000)
    club_bg(ctx, t)
    x = 120 + 260 * ease(t / d)
    bike(ctx, x + 170, GY - 70, 0.8, t, spin=True)
    kiwi(ctx, x, GY - 230, 0.9, t, mouth_k='o', sweat=True, look=(0.5, 0), arm=0.4)

def rico_intro(ctx, t, d, part):
    cam(ctx, t, d, 1.1, 1.2, cy=950)
    club_bg(ctx, t)
    ctx.rectangle(0, 0, W, H); src(ctx, '#000000', 0.25); ctx.fill()
    bike(ctx, 700, GY - 70, 0.95, t, spin=False, carbon=True)
    pineapple(ctx, 330, 960, 1.05, t, arm=0.3)
    for i in range(5):
        ph = (t * 1.5 + i / 5) % 1
        px, py = 560 + i * 90, 820 + (i % 2) * 90
        sz = 22 * math.sin(ph * math.pi)
        ctx.move_to(px - sz, py); ctx.line_to(px + sz, py); ctx.move_to(px, py - sz); ctx.line_to(px, py + sz)
        ctx.set_line_width(6); src(ctx, '#ffe27a'); ctx.stroke()
    tag(ctx, 330, 1110, 'RICO', k=ease((t - 0.2) / 0.25))
    tag(ctx, 720, 700, '10 000 €', col='#ffffff', k=ease((t - 1.2) / 0.25))

def gang(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08, cy=980)
    club_bg(ctx, t)
    pineapple(ctx, 540, 930, 0.95, t)
    banana(ctx, 230, 960, 0.95, t, mouth_k='smile')
    watermelon(ctx, 850, 990, 0.85, t, mouth_k='smirk')
    tag(ctx, 230, 660, 'BANANO', k=ease((t - 0.3) / 0.25))
    tag(ctx, 850, 720, 'PASTEK', k=ease((t - 0.9) / 0.25))

def mock(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=980)
    club_bg(ctx, t)
    pineapple(ctx, 330, 950, 1.0, t, arm=0.7 if int(t * 4) % 2 else 0.6, mouth_k='laugh')
    kiwi(ctx, 800, 1010, 0.85, t, mood='sad', mouth_k='sad', look=(-0.6, 0.3))
    bike(ctx, 820, GY - 70, 0.6, t, spin=False)
    if t > 0.4:
        bubble(ctx, 380, 640, 520, 140, 'LA DÉCHETTERIE ?! 😂'[:-2], 56, tail=(-1, 1))

def laugh(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=980)
    club_bg(ctx, t)
    for i, (fn, x, y, sc) in enumerate(((banana, 160, 960, 0.8), (pineapple, 430, 940, 0.85), (watermelon, 720, 990, 0.75))):
        bob = abs(math.sin(t * 9 + i)) * 25
        if fn is pineapple: fn(ctx, x, y - bob, sc, t, laugh=True)
        elif fn is banana: fn(ctx, x, y - bob, sc, t, mouth_k='laugh')
        else: fn(ctx, x, y - bob, sc, t, mouth_k='laugh')
    kiwi(ctx, 960, 1060, 0.6, t, mood='sad', mouth_k='sad', look=(0, 0.8))
    for i in range(4):
        ph = (t * 0.8 + i / 4) % 1
        ctx.select_font_face('Anton'); ctx.set_font_size(70)
        ctx.move_to(100 + i * 230, 640 - ph * 150); src(ctx, '#ffffff', math.sin(ph * math.pi)); ctx.show_text('HA HA')

def puddle(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=1000)
    club_bg(ctx, t)
    ctx.save(); ctx.translate(700, GY + 40); ctx.scale(1, 0.25); ctx.arc(0, 0, 260, 0, 2 * math.pi); ctx.restore()
    src(ctx, '#6b4a2a'); ctx.fill()
    p = ease((t - 0.8) / 0.6)
    bx = 420 + 280 * p
    ctx.save(); ctx.translate(bx, GY - 70); ctx.rotate(0.9 * p); bike(ctx, 0, 0, 0.8, t, spin=False); ctx.restore()
    watermelon(ctx, 220 + 120 * p, 970, 0.8, t, arm=0.6 * (t < 1.6), mouth_k='laugh')
    if p > 0.95:
        q = (t - 1.4) / 0.6
        if 0 < q < 1:
            for k in range(9):
                a = math.pi + k * math.pi / 8
                ctx.arc(700 + 220 * q * math.cos(a), GY + 20 + 160 * q * math.sin(a), 16 * (1 - q), 0, 2 * math.pi)
                src(ctx, '#6b4a2a'); ctx.fill()

def ride_start(ctx, t, d, part):
    day_bg(ctx); trees(ctx, t, 250); road_lines(ctx, t, 700)
    rider(ctx, 'rico', 760, GY - 70, 0.75, t, mouth_k='smirk')
    rider(ctx, 'banana', 470, GY - 40, 0.7, t)
    rider(ctx, 'kiwi', 190, GY + 20, 0.8, t, mouth_k='smile', look=(0.4, 0))

def climb(ctx, t, d, part):
    day_bg(ctx)
    ctx.save(); ctx.translate(540, GY); ctx.rotate(-0.18); ctx.translate(-540, -GY)
    ctx.rectangle(-300, GY, W + 600, 900); src(ctx, '#55565c'); ctx.fill()
    road_lines(ctx, t, 300)
    f = t / d
    rider(ctx, 'rico', 760 + 300 * f, GY - 70, 0.7, t)
    rider(ctx, 'melon', 560 + 220 * f, GY - 70, 0.6, t * 0.9)
    rider(ctx, 'kiwi', 260 - 40 * f, GY - 70, 0.8, t * 0.5, mood='sad', mouth_k='o', sweat=True, look=(0.5, -0.2))
    ctx.restore()

def alone(ctx, t, d, part):
    cam(ctx, t, d, 1.15, 1.0, cy=1000)
    day_bg(ctx, 'sunset'); road_lines(ctx, t, 150)
    rider(ctx, 'kiwi', 540, GY - 70, 0.55, t * 0.5, mood='sad', mouth_k='sad', sweat=True)

def finish_mock(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.12, cy=980)
    day_bg(ctx)
    ctx.rectangle(60, 520, 20, 660); ctx.rectangle(1000, 520, 20, 660); src(ctx, '#eeeeee'); ctx.fill()
    rrect(ctx, 60, 500, 960, 110, 10); src(ctx, '#e53935'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(80); e = te(ctx, 'ARRIVÉE')
    ctx.move_to(540 - e.x_advance / 2, 585); src(ctx, '#ffffff'); ctx.show_text('ARRIVÉE')
    pineapple(ctx, 330, 950, 1.0, t, arm=0.0, mouth_k='smirk')
    kiwi(ctx, 790, 1000, 0.85, t, mood='sad', mouth_k='sad', sweat=True, look=(-0.5, 0.2))
    if t > 0.5:
        bubble(ctx, 360, 760, 480, 130, 'RENTRE CHEZ TOI !', 52)

def night_sad(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=900)
    day_bg(ctx, 'night')
    ctx.rectangle(0, 1180, W, H); src(ctx, '#2a2238'); ctx.fill()
    rrect(ctx, 600, 480, 360, 420, 10); src(ctx, '#0a1028'); ctx.fill()
    ctx.arc(780, 600, 60, 0, 2 * math.pi); src(ctx, '#eef2ff'); ctx.fill()
    ctx.rectangle(600, 480, 360, 420); ctx.set_line_width(18); src(ctx, '#5a4a6a'); ctx.stroke()
    ctx.rectangle(774, 480, 12, 420); ctx.rectangle(600, 684, 360, 12); ctx.fill()
    kiwi(ctx, 330, 980, 1.0, t, mood='sad', mouth_k='sad', helmet=False, look=(0, 0.7), tear=(t * 0.6) % 1)
    bike(ctx, 800, GY - 70, 0.55, t, spin=False)
    ctx.set_source(rad(540, 900, 200, 1100, [(0, '#000000', 0), (1, '#000000', 0.5)])); ctx.paint()

def shadow_fig(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.15, cx=780, cy=950)
    day_bg(ctx, 'sunset')
    trees(ctx, 0, 0)
    rider(ctx, 'kiwi', 300, GY + 60, 0.5, t * 0.5, mood='sad', mouth_k='sad')
    ctx.rectangle(640, 700, 360, 480); src(ctx, '#2a1d2e'); ctx.fill()
    fig(ctx, 830, 900 - 60 * ease((t - 0.3) / 0.6) + 60, 0.9, t, silhouette=True)

def teaser(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.15, cy=900)
    day_bg(ctx, 'night')
    ctx.set_source(rad(540, 860, 0, 600, [(0, '#ffe7a0', 0.35), (1, '#ffe7a0', 0)])); ctx.paint()
    rrect(ctx, 290, 560, 500, 600, 20); src(ctx, '#6b4a33'); ctx.fill()
    ctx.rectangle(330, 600, 420, 520); src(ctx, '#f4f4f4'); ctx.fill()
    cols = ['#1e88e5', '#e53935', '#111111', '#fdd835', '#43a047']
    for i, c in enumerate(cols):
        ctx.rectangle(330, 780 + i * 36, 420, 36); src(ctx, c); ctx.fill()
    ctx.move_to(330, 600); ctx.line_to(400, 640); ctx.line_to(470, 600); src(ctx, '#dddddd'); ctx.fill()
    k = ease((t - (d - 2.2)) / 0.4)
    if k > 0:
        ctx.select_font_face('Anton'); ctx.set_font_size(130); txt = 'ÉPISODE %d' % (part + 1)
        e = te(ctx, txt); ctx.move_to(540 - e.x_advance / 2, 1480); ctx.text_path(txt)
        src(ctx, '#ffd36b', k); ctx.fill_preserve(); ctx.set_line_width(10); src(ctx, '#000000', k); ctx.stroke()


# ------------------------------------------------------------------ episode 2 helpers
def simple_fruit(ctx, kind, x, y, s=1.0, t=0, mouth_k='laugh', phone=False, legs=True):
    ctx.new_path()
    cols = {'apple': ('#ff6b5a', '#b3241a'), 'orange': ('#ffb14a', '#d9731a'), 'plum': ('#8a6ad0', '#4a2a8a'), 'lemon': ('#fff27a', '#d9c21a')}
    c0, c1 = cols[kind]
    limbs(ctx, x, y + 60 * s, s * 0.9, '#5a4030', 0.8 if phone else 0, 0, legs, t)
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.95 if kind != 'lemon' else 0.8)
    ctx.arc(0, 0, 120 * s, 0, 2 * math.pi); ctx.restore()
    ctx.set_source(rad(x - 40 * s, y - 50 * s, 10 * s, 170 * s, [(0, c0, 1), (1, c1, 1)])); ctx.fill()
    if kind == 'apple':
        ctx.rectangle(x - 4 * s, y - 145 * s, 8 * s, 35 * s); src(ctx, '#5a3a1a'); ctx.fill()
        ctx.save(); ctx.translate(x + 25 * s, y - 135 * s); ctx.rotate(-0.4); ctx.scale(1, 0.5); ctx.arc(0, 0, 25 * s, 0, 2 * math.pi); ctx.restore(); src(ctx, '#3e9a3a'); ctx.fill()
    eyes(ctx, x + 5 * s, y - 20 * s, 24 * s, (0.2, 0), '#3a2a1a')
    mouth(ctx, x + 5 * s, y + 40 * s, 50 * s, mouth_k)
    if phone:
        rrect(ctx, x + 140 * s, y - 40 * s, 46 * s, 80 * s, 9 * s); src(ctx, '#222'); ctx.fill()

def phone(ctx, x, y, w, h, t, draw_screen=None, tilt=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    rrect(ctx, -w / 2 - 18, -h / 2 - 18, w + 36, h + 36, 50); src(ctx, '#111318'); ctx.fill()
    rrect(ctx, -w / 2, -h / 2, w, h, 34); src(ctx, '#0d0f14'); ctx.fill()
    ctx.save(); rrect(ctx, -w / 2, -h / 2, w, h, 34); ctx.clip()
    if draw_screen: draw_screen(ctx, -w / 2, -h / 2, w, h, t)
    ctx.restore()
    rrect(ctx, -60, -h / 2 + 12, 120, 26, 13); src(ctx, '#000'); ctx.fill()
    ctx.restore()

def mini_scene(ctx, x0, y0, w, h, t, kind='fall'):
    ctx.rectangle(x0, y0, w, h); ctx.set_source(lin(0, y0, 0, y0 + h, [(0, '#7cc6f0', 1), (1, '#d8f0ff', 1)])); ctx.fill()
    ctx.save(); ctx.translate(x0 + w / 2, y0 + h * 0.6); ctx.rotate(-0.18)
    ctx.rectangle(-w, 0, 2 * w, h); src(ctx, '#55565c'); ctx.fill(); ctx.restore()
    p = (t * 0.7) % 1
    ctx.save(); ctx.translate(x0 + w * 0.45, y0 + h * 0.58); ctx.rotate(1.2 * ease(p * 2 - 0.6)); ctx.scale(0.42, 0.42)
    bike(ctx, 0, 0, 1.0, t, spin=p < 0.5); ctx.restore()
    kiwi(ctx, x0 + w * 0.42 + 60 * ease(p * 2 - 0.6), y0 + h * 0.43 + 80 * ease(p * 2 - 0.6), 0.35, t, mood='sad', mouth_k='o', legs=False)

def play_bar(ctx, x0, y0, w, h, t):
    ctx.rectangle(x0 + 30, y0 + h - 60, w - 60, 8); src(ctx, '#ffffff', 0.4); ctx.fill()
    ctx.rectangle(x0 + 30, y0 + h - 60, (w - 60) * ((t * 0.15) % 1), 8); src(ctx, '#ff3b3b'); ctx.fill()

def phone_hook(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=960)
    day_bg(ctx, 'night')
    def scr(c, x0, y0, w, h, tt):
        mini_scene(c, x0, y0, w, h, tt); play_bar(c, x0, y0, w, h, tt)
        c.arc(x0 + w / 2, y0 + h / 2, 70, 0, 2 * math.pi); src(c, '#000000', 0.45); c.fill()
        c.move_to(x0 + w / 2 - 22, y0 + h / 2 - 35); c.line_to(x0 + w / 2 + 38, y0 + h / 2); c.line_to(x0 + w / 2 - 22, y0 + h / 2 + 35); c.close_path(); src(c, '#fff'); c.fill()
    phone(ctx, 540, 990, 470, 800, t, scr, tilt=0.05 * math.sin(t))
    ctx.set_source(rad(540, 900, 100, 700, [(0, '#8fd3ff', 0.18), (1, '#8fd3ff', 0)])); ctx.paint()

def banana_filming(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.18, cy=950)
    day_bg(ctx)
    road_lines(ctx, 0, 0)
    rider(ctx, 'kiwi', 760, GY - 40, 0.55, t * 0.4, mood='sad', mouth_k='o', sweat=True)
    banana(ctx, 300, 900, 1.15, t, mouth_k='laugh', phone=True)
    if int(t * 2) % 2 == 0:
        ctx.arc(560, 700, 22, 0, 2 * math.pi); src(ctx, '#ff2b2b'); ctx.fill()
        ctx.select_font_face('Anton'); ctx.set_font_size(50); ctx.move_to(595, 718); src(ctx, '#ffffff'); ctx.show_text('REC')

def phone_montage(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=960)
    day_bg(ctx, 'night')
    seg = int(t / (d / 3)) % 3
    def scr(c, x0, y0, w, h, tt):
        if seg == 0:
            mini_scene(c, x0, y0, w, h, tt)
        elif seg == 1:
            c.rectangle(x0, y0, w, h); src(c, '#cfe6f7'); c.fill()
            c.save(); c.translate(x0 + w / 2, y0 + h * 0.62); c.scale(1, 0.3); c.arc(0, 0, w * 0.4, 0, 2 * math.pi); c.restore(); src(c, '#6b4a2a'); c.fill()
            c.save(); c.translate(x0 + w / 2, y0 + h * 0.55); c.rotate(0.9); c.scale(0.5, 0.5); bike(c, 0, 0, 1.0, tt, spin=False); c.restore()
        else:
            c.rectangle(x0, y0, w, h); src(c, '#f0c9a0'); c.fill()
            kiwi(c, x0 + w / 2, y0 + h * 0.5, 0.8, tt, mood='sad', mouth_k='sad', tear=(tt * 0.7) % 1)
        play_bar(c, x0, y0, w, h, tt)
    phone(ctx, 540, 990, 470, 800, t, scr)

def video_title(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=960)
    day_bg(ctx, 'night')
    def scr(c, x0, y0, w, h, tt):
        c.rectangle(x0, y0, w, h); src(c, '#111'); c.fill()
        mini_scene(c, x0, y0 + 60, w, h * 0.42, tt)
        c.select_font_face('Anton'); c.set_font_size(46); src(c, '#ffffff')
        for k, line in enumerate(['KIWI-POILU, LE PIRE', 'CYCLISTE DU MONDE 😂'[:-2]]):
            c.move_to(x0 + 30, y0 + h * 0.42 + 150 + k * 58); c.show_text(line)
        c.select_font_face('DejaVu Sans'); c.set_font_size(30); src(c, '#aaaaaa')
        c.move_to(x0 + 30, y0 + h * 0.42 + 290); c.show_text('@banano_officiel')
        c.arc(x0 + 60, y0 + h * 0.42 + 360, 30, 0, 2 * math.pi); src(c, '#ffe45a'); c.fill()
    phone(ctx, 540, 990, 470, 800, t, scr)

def views_counter(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08, cy=960)
    day_bg(ctx, 'night')
    stops = [(0.0, 1000), (d * 0.33, 10000), (d * 0.66, 50000)]
    v = 0
    for i, (ts, val) in enumerate(stops):
        if t >= ts:
            prev = stops[i - 1][1] if i else 0
            v = int(prev + (val - prev) * ease((t - ts) / 0.5))
    txt = f'{v:,}'.replace(',', ' ')
    ctx.select_font_face('Anton'); ctx.set_font_size(210); e = te(ctx, txt)
    pop = 1 + 0.08 * math.sin(t * 20) * (t % (d / 3) < 0.5)
    ctx.save(); ctx.translate(540, 900); ctx.scale(pop, pop)
    ctx.move_to(-e.x_advance / 2, 70); ctx.text_path(txt); src(ctx, '#ffffff'); ctx.fill_preserve(); ctx.set_line_width(10); src(ctx, '#000'); ctx.stroke()
    ctx.restore()
    ctx.set_font_size(80); e = te(ctx, 'VUES'); ctx.move_to(540 - e.x_advance / 2, 1080); src(ctx, '#ffd36b'); ctx.show_text('VUES')
    for k in range(10):
        ph = (t * 0.9 + k / 10) % 1
        heart_x = 150 + (k * 97) % 800
        ctx.save(); ctx.translate(heart_x, 1180 - ph * 700); s = 1.2
        ctx.move_to(0, 18 * s); ctx.curve_to(-36 * s, -6 * s, -24 * s, -36 * s, 0, -18 * s); ctx.curve_to(24 * s, -36 * s, 36 * s, -6 * s, 0, 18 * s)
        src(ctx, '#ff3b5c', math.sin(ph * math.pi)); ctx.fill(); ctx.restore()

def school_bg(ctx):
    ctx.set_source(lin(0, 0, 0, GY, [(0, '#e9e2d0', 1), (1, '#d9cfb8', 1)])); ctx.paint()
    for i in range(7):
        x = 20 + i * 150
        rrect(ctx, x, 560, 130, 620, 8); src(ctx, '#4a7ab8'); ctx.fill()
        ctx.rectangle(x + 100, 840, 14, 50); src(ctx, '#2a4a7a'); ctx.fill()
        for k in range(3):
            ctx.rectangle(x + 20, 600 + k * 22, 90, 8); src(ctx, '#2a4a7a'); ctx.fill()
    ctx.rectangle(0, GY, W, H - GY); ctx.set_source(lin(0, GY, 0, H, [(0, '#bfb6a0', 1), (1, '#8a826e', 1)])); ctx.fill()

def school_hall(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    school_bg(ctx)
    for i, (k, x) in enumerate((('apple', 150), ('orange', 370), ('plum', 760), ('lemon', 950))):
        simple_fruit(ctx, k, x, 950 + (i % 2) * 30, 0.62, t, mouth_k='smirk', phone=(i % 2 == 0))
    x = 540 + 30 * math.sin(t * 0.5)
    kiwi(ctx, x, 1010, 0.75, t, mood='sad', mouth_k='sad', look=(0, 0.8), helmet=False)
    for i in range(4):
        ctx.select_font_face('Anton'); ctx.set_font_size(60); src(ctx, '#ffffff', 0.85)
        ctx.move_to([120, 330, 720, 910][i] - 20, 690 + (i % 2) * 30 + 8 * math.sin(t * 4 + i)); ctx.show_text('👀'[:0] + '!')

def school_mock(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=980)
    school_bg(ctx)
    bob = abs(math.sin(t * 9)) * 20
    banana(ctx, 230, 940 - bob, 0.9, t, mouth_k='laugh', phone=False)
    simple_fruit(ctx, 'apple', 470, 990 - bob, 0.65, t, 'laugh')
    simple_fruit(ctx, 'orange', 680, 1000 - abs(math.sin(t * 9 + 1)) * 20, 0.6, t, 'laugh')
    kiwi(ctx, 930, 1060, 0.55, t, mood='sad', mouth_k='sad', helmet=False, tear=(t * 0.7) % 1)
    if t > 0.4: bubble(ctx, 380, 640, 470, 130, 'KIWI-POILU !', 62)
    if t > 1.4: bubble(ctx, 700, 800, 400, 120, 'BOUHOUHOU', 52, tail=(1, 1))

def comments(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=960)
    day_bg(ctx, 'night')
    msgs = ['MDR LE KIWI 😂', 'TROP NUL', 'RENTRE CHEZ TOI', 'ABANDONNE FRÈRE', 'KIWI-POILU 🤣', 'LE PIRE CYCLISTE']
    def scr(c, x0, y0, w, h, tt):
        c.rectangle(x0, y0, w, h); src(c, '#16181d'); c.fill()
        c.select_font_face('Anton'); c.set_font_size(40); src(c, '#ffffff'); c.move_to(x0 + 30, y0 + 90); c.show_text('COMMENTAIRES')
        n = min(len(msgs), int(tt * 2.2) + 1)
        for k in range(n):
            yy = y0 + 140 + k * 120
            c.arc(x0 + 60, yy + 40, 30, 0, 2 * math.pi); src(c, ['#ff6b5a', '#ffb14a', '#8a6ad0', '#ffe45a', '#5cbf4a', '#ff6b5a'][k]); c.fill()
            rrect(c, x0 + 110, yy, w - 140, 90, 20); src(c, '#2a2d35'); c.fill()
            c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30); src(c, '#ffffff')
            txt = msgs[k]
            if not txt.isascii(): txt = ''.join(ch for ch in txt if ord(ch) < 0x2000)
            c.move_to(x0 + 135, yy + 57); c.show_text(txt)
    phone(ctx, 540, 990, 470, 800, t, scr)

def bedroom(ctx, dark=True):
    day_bg(ctx, 'night')
    ctx.rectangle(0, GY, W, H); src(ctx, '#2a2238'); ctx.fill()
    rrect(ctx, 600, 480, 360, 420, 10); src(ctx, '#0a1028'); ctx.fill()
    ctx.arc(780, 600, 60, 0, 2 * math.pi); src(ctx, '#eef2ff'); ctx.fill()
    ctx.rectangle(600, 480, 360, 420); ctx.set_line_width(18); src(ctx, '#5a4a6a'); ctx.stroke()
    ctx.rectangle(774, 480, 12, 420); ctx.rectangle(600, 684, 360, 12); ctx.fill()

def room_hide(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=1000)
    bedroom(ctx)
    rrect(ctx, 80, 1000, 600, 70, 12); src(ctx, '#5a4030'); ctx.fill()
    ctx.rectangle(80, 900, 26, 280); ctx.rectangle(654, 960, 26, 220); ctx.fill()
    kiwi(ctx, 300, 930, 0.55, t, mood='sad', mouth_k='sad', helmet=False, legs=False, look=(0.4, 0))
    breath = 8 * math.sin(t * 2)
    ctx.move_to(180, 1000); ctx.curve_to(240, 880 - breath, 600, 900 - breath, 670, 1000); ctx.close_path(); src(ctx, '#3a5a9a'); ctx.fill()
    phone(ctx, 560, 1120, 70, 120, t, lambda c, x0, y0, w, h, tt: (c.rectangle(x0, y0, w, h), src(c, '#050505'), c.fill()), tilt=-1.4)
    ctx.set_source(rad(540, 900, 200, 1100, [(0, '#000000', 0), (1, '#000000', 0.5)])); ctx.paint()

def closet(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=980)
    bedroom(ctx)
    rrect(ctx, 80, 520, 400, 660, 10); src(ctx, '#6b4a33'); ctx.fill()
    ctx.rectangle(110, 550, 340, 600); src(ctx, '#2a1d14'); ctx.fill()
    p = ease(t / (d * 0.4))
    hx, hy = 620 - 330 * p, 900 - 100 * math.sin(p * math.pi) + 80 * p
    ctx.save(); ctx.translate(hx, hy); ctx.scale(1, 0.62); ctx.arc(0, 0, 90, math.pi, 2 * math.pi); ctx.close_path(); ctx.restore(); src(ctx, '#f4f4f4'); ctx.fill()
    bike(ctx, 760, GY - 70, 0.6, t, spin=False)
    ctx.set_line_width(2); src(ctx, '#dddddd', 0.6)
    for k in range(6):
        ctx.move_to(640, GY - 260); ctx.line_to(640 + 40 * math.cos(k), GY - 260 + 40 * math.sin(k))
    ctx.stroke()
    for k in range(30):
        rnd = random.Random(k); px, py = rnd.uniform(600, 940), rnd.uniform(860, 1170)
        ctx.arc(px, py, 2.5, 0, 2 * math.pi); src(ctx, '#bbbbbb', 0.5 + 0.4 * math.sin(t * 2 + k)); ctx.fill()

def days(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.06, cy=960)
    bedroom(ctx)
    k = min(3, 1 + int(t / (d / 3)))
    rrect(ctx, 290, 560, 500, 560, 30); src(ctx, '#ffffff'); ctx.fill()
    rrect(ctx, 290, 560, 500, 140, 30); src(ctx, '#e53935'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(70); e = te(ctx, 'JOUR')
    ctx.move_to(540 - e.x_advance / 2, 660); src(ctx, '#ffffff'); ctx.show_text('JOUR')
    ctx.set_font_size(300); e = te(ctx, str(k)); ctx.move_to(540 - e.x_advance / 2, 1020); src(ctx, '#222'); ctx.show_text(str(k))
    flip = (t % (d / 3)) / 0.25
    if flip < 1:
        ctx.rectangle(290, 700, 500, 420 * (1 - flip)); src(ctx, '#f0f0f0'); ctx.fill()

def door_scene(ctx, open_k, t):
    ctx.set_source(lin(0, 0, 0, H, [(0, '#2a2238', 1), (1, '#1a1426', 1)])); ctx.paint()
    ctx.rectangle(300, 420, 480, 800); src(ctx, '#ffcf7a' if open_k > 0 else '#1a1426'); ctx.fill()
    if open_k > 0:
        ctx.set_source(rad(540, 820, 50, 600, [(0, '#ffe2a0', 0.5 * open_k), (1, '#ffe2a0', 0)])); ctx.paint()
    ctx.save(); ctx.translate(300, 420); ctx.scale(1 - 0.85 * open_k, 1)
    ctx.rectangle(0, 0, 480, 800); src(ctx, '#7a4a2a'); ctx.fill()
    for k in range(2):
        rrect(ctx, 60, 60 + k * 380, 360, 300, 12); ctx.set_line_width(10); src(ctx, '#5a3420'); ctx.stroke()
    ctx.arc(420, 420, 18, 0, 2 * math.pi); src(ctx, '#d9b45a'); ctx.fill()
    ctx.restore()
    ctx.rectangle(270, 400, 540, 20); ctx.rectangle(270, 400, 30, 820); ctx.rectangle(780, 400, 30, 820); src(ctx, '#3a2a1e'); ctx.fill()

def door_knock(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=900)
    shake = 0
    knocks = [d * 0.45, d * 0.6, d * 0.75]
    for kt in knocks:
        if 0 <= t - kt < 0.15: shake = 10 * math.sin(t * 90)
    ctx.translate(shake, 0)
    door_scene(ctx, 0, t)
    for i, kt in enumerate(knocks):
        if t > kt:
            ctx.select_font_face('Anton'); ctx.set_font_size(110)
            ctx.move_to(170 + i * 250, 600 + (i % 2) * 60); src(ctx, '#ffd36b', clamp01(1.5 - (t - kt))); ctx.show_text('TOC')

def fig_door(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=900)
    k = ease(t / 0.8)
    door_scene(ctx, k, t)
    if k > 0.2:
        fig(ctx, 540, 960, 1.1, t)
    kiwi(ctx, 900, 1080, 0.55, t, mood='normal', mouth_k='o', helmet=False, look=(-0.6, -0.2))

def fig_talk(ctx, t, d, part):
    cam(ctx, t, d, 1.15, 1.3, cy=900)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#ffcf7a', 1), (1, '#b97a3a', 1)])); ctx.paint()
    fig(ctx, 540, 980, 1.9, t)
    lines = [(0.0, 'J\'AI VU TA VIDÉO.'), (d * 0.3, 'TU T\'ES RELEVÉ.'), (d * 0.62, 'COMME UN CHAMPION.')]
    cur = [l for tt, l in lines if t >= tt][-1]
    bubble(ctx, 540, 640, 640, 140, cur, 58, tail=(0, 1))


# ------------------------------------------------------------------ episodes 3-4
def strawberry(ctx, x, y, s=1.0, t=0, mouth_k='smile', mood='normal', arm=0.0, wrench=True, legs=True):
    ctx.new_path()
    limbs(ctx, x, y + 60 * s, s * 0.9, '#5a2020', arm, 0, legs, t)
    ctx.move_to(x, y + 150 * s)
    ctx.curve_to(x - 160 * s, y + 40 * s, x - 150 * s, y - 120 * s, x, y - 120 * s)
    ctx.curve_to(x + 150 * s, y - 120 * s, x + 160 * s, y + 40 * s, x, y + 150 * s)
    ctx.set_source(rad(x - 40 * s, y - 50 * s, 10 * s, 190 * s, [(0, '#ff5a5a', 1), (1, '#b3121f', 1)])); ctx.fill()
    rnd = random.Random(8)
    for i in range(26):
        px, py = x + rnd.uniform(-100, 100) * s, y + rnd.uniform(-80, 110) * s
        ctx.save(); ctx.translate(px, py); ctx.scale(1, 1.6); ctx.arc(0, 0, 4 * s, 0, 2 * math.pi); ctx.restore(); src(ctx, '#ffe27a'); ctx.fill()
    for k in range(5):
        an = -math.pi / 2 + (k - 2) * 0.55
        ctx.save(); ctx.translate(x, y - 115 * s); ctx.rotate(an + math.pi / 2); ctx.scale(1, 0.45)
        ctx.arc(0, -40 * s, 40 * s, 0, 2 * math.pi); ctx.restore(); src(ctx, '#3e9a3a'); ctx.fill()
    ctx.rectangle(x - 6 * s, y - 175 * s, 12 * s, 40 * s); src(ctx, '#2f7d2e'); ctx.fill()
    # overalls
    ctx.save(); ctx.move_to(x, y + 150 * s); ctx.curve_to(x - 160 * s, y + 40 * s, x - 150 * s, y - 120 * s, x, y - 120 * s)
    ctx.curve_to(x + 150 * s, y - 120 * s, x + 160 * s, y + 40 * s, x, y + 150 * s); ctx.clip()
    ctx.rectangle(x - 200 * s, y + 50 * s, 400 * s, 200 * s); src(ctx, '#2a5aa8'); ctx.fill()
    ctx.rectangle(x - 70 * s, y + 20 * s, 18 * s, 40 * s); ctx.rectangle(x + 52 * s, y + 20 * s, 18 * s, 40 * s); ctx.fill()
    ctx.restore()
    eyes(ctx, x + 5 * s, y - 25 * s, 26 * s, (0.2, 0), '#3a7a2a', mood)
    mouth(ctx, x + 5 * s, y + 30 * s, 50 * s, mouth_k)
    if wrench:
        wx, wy = x + 150 * s, y + 40 * s - arm * 120 * s
        ctx.save(); ctx.translate(wx, wy); ctx.rotate(-0.6)
        rrect(ctx, -8 * s, -70 * s, 16 * s, 110 * s, 6 * s); src(ctx, '#9aa3b4'); ctx.fill()
        ctx.arc(0, -75 * s, 22 * s, 0, 2 * math.pi); ctx.fill()
        ctx.rectangle(-8 * s, -100 * s, 16 * s, 26 * s); src(ctx, '#2a2238'); ctx.fill()
        ctx.restore()

def home_bg(ctx):
    ctx.set_source(lin(0, 0, 0, GY, [(0, '#7a4a3a', 1), (1, '#5a3428', 1)])); ctx.paint()
    for i in range(0, W, 120):
        ctx.rectangle(i, 0, 3, GY); src(ctx, '#000000', 0.12); ctx.fill()
    ctx.set_source(rad(200, 600, 20, 500, [(0, '#ffd890', 0.45), (1, '#ffd890', 0)])); ctx.paint()
    ctx.rectangle(0, GY, W, H - GY); ctx.set_source(lin(0, GY, 0, H, [(0, '#6b4a33', 1), (1, '#3a2618', 1)])); ctx.fill()

def frame_jersey(ctx, x, y, s=1.0):
    rrect(ctx, x - 150 * s, y - 180 * s, 300 * s, 360 * s, 10 * s); src(ctx, '#6b4a33'); ctx.fill()
    ctx.rectangle(x - 125 * s, y - 155 * s, 250 * s, 310 * s); src(ctx, '#f4f4f4'); ctx.fill()
    for i, c in enumerate(['#1e88e5', '#e53935', '#111111', '#fdd835', '#43a047']):
        ctx.rectangle(x - 125 * s, y - 30 * s + i * 20 * s, 250 * s, 20 * s); src(ctx, c); ctx.fill()

def fig_mystery(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.2, cy=900)
    home_bg(ctx)
    fig(ctx, 540, 960, 1.4, t, silhouette=True)
    for i in range(3):
        p = (t * 0.6 + i / 3) % 1
        ctx.select_font_face('Anton'); ctx.set_font_size(130)
        ctx.move_to(200 + i * 300, 800 - p * 250); src(ctx, '#ffd36b', math.sin(p * math.pi)); ctx.show_text('?')

def sofa(ctx):
    rrect(ctx, 120, 980, 840, 220, 40); src(ctx, '#3a5a7a'); ctx.fill()
    rrect(ctx, 120, 880, 840, 140, 40); src(ctx, '#2e4a66'); ctx.fill()

def fig_photo(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=950)
    home_bg(ctx); frame_jersey(ctx, 820, 640, 0.7); sofa(ctx)
    fig(ctx, 360, 900, 0.9, t)
    kiwi(ctx, 760, 1000, 0.6, t, helmet=False, look=(-0.5, 0), mouth_k='o')
    k = ease((t - 0.6) / 0.4)
    ctx.save(); ctx.translate(470, 980 - 60 * k); ctx.rotate(-0.2)
    rrect(ctx, -60, -80, 120, 160, 6); src(ctx, '#e8dcc0'); ctx.fill()
    ctx.rectangle(-48, -68, 96, 110); src(ctx, '#a08a6a'); ctx.fill(); ctx.restore()

def podium_photo(ctx, x0, y0, w, h, t):
    ctx.rectangle(x0, y0, w, h); ctx.set_source(lin(0, y0, 0, y0 + h, [(0, '#d9c8a0', 1), (1, '#b8a07a', 1)])); ctx.fill()
    cx = x0 + w / 2
    for dx, hh in ((-w * 0.3, 0.18), (0, 0.3), (w * 0.3, 0.12)):
        ctx.rectangle(cx + dx - w * 0.14, y0 + h - h * hh - h * 0.08, w * 0.28, h * hh); src(ctx, '#8a7458'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(h * 0.08); src(ctx, '#d9c8a0')
    for dx, n, hh in ((-w * 0.3, '2', 0.18), (0, '1', 0.3), (w * 0.3, '3', 0.12)):
        ctx.move_to(cx + dx - h * 0.02, y0 + h - h * 0.08 - h * hh * 0.4); ctx.show_text(n)
    ctx.save(); ctx.translate(cx, y0 + h - h * 0.38 - h * 0.08 - h * 0.15); sc = h / 1100
    ctx.scale(sc, sc)
    fig(ctx, 0, 0, 1.0, t)
    ctx.restore()
    jy = y0 + h - h * 0.38 - h * 0.08 - h * 0.15
    ctx.save(); ctx.move_to(cx - h * 0.11, jy + h * 0.02); ctx.line_to(cx + h * 0.11, jy + h * 0.02); ctx.line_to(cx + h * 0.1, jy + h * 0.14); ctx.line_to(cx - h * 0.1, jy + h * 0.14); ctx.close_path()
    src(ctx, '#f4f4f4'); ctx.fill_preserve(); ctx.clip()
    for i, c in enumerate(['#1e88e5', '#e53935', '#111111', '#fdd835', '#43a047']):
        ctx.rectangle(cx - h * 0.12, jy + h * 0.05 + i * h * 0.012, h * 0.24, h * 0.012); src(ctx, c); ctx.fill()
    ctx.restore()
    for i in range(12):
        ctx.arc(x0 + (i * 97) % w, y0 + (i * 53) % h, 2, 0, 2 * math.pi); src(ctx, '#ffffff', 0.4); ctx.fill()
    ctx.rectangle(x0, y0, w, h); src(ctx, '#7a5a30', 0.18); ctx.fill()

def old_photo(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=900)
    home_bg(ctx)
    ctx.save(); ctx.translate(540, 880); ctx.rotate(-0.03 + 0.01 * math.sin(t))
    rrect(ctx, -360, -380, 720, 760, 10); src(ctx, '#efe6cc'); ctx.fill()
    podium_photo(ctx, -330, -350, 660, 640, t)
    ctx.select_font_face('Comic Relief'); ctx.set_font_size(40); ctx.move_to(-120, 350); src(ctx, '#5a4a3a'); ctx.show_text('Mondiaux, 1986')
    ctx.restore()

def old_photo_zoom(ctx, t, d, part):
    cam(ctx, t, d, 1.6, 2.3, cx=540, cy=760)
    old_photo(ctx, t, d, part)

def kiwi_shock(ctx, t, d, part):
    cam(ctx, t, d, 1.1, 1.25, cy=900)
    home_bg(ctx)
    shake = 6 * math.sin(t * 40) * (t < 0.4)
    kiwi(ctx, 540 + shake, 960, 1.4, t, helmet=False, mouth_k='o', look=(0, -0.2))
    for i in range(8):
        an = i * math.pi / 4
        ctx.move_to(540 + 330 * math.cos(an), 900 + 330 * math.sin(an)); ctx.line_to(540 + 420 * math.cos(an), 900 + 420 * math.sin(an))
    ctx.set_line_width(10); src(ctx, '#ffd36b'); ctx.stroke()
    if t > 0.5: bubble(ctx, 540, 600, 560, 140, "C'EST VOUS ?!", 70, tail=(0, 1))

def fig_sad(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.18, cy=950)
    home_bg(ctx)
    ctx.rectangle(0, 0, W, H); src(ctx, '#000000', 0.25); ctx.fill()
    frame_jersey(ctx, 540, 600, 0.75)
    fig(ctx, 540, 1000, 1.0, t)
    for i in range(20):
        p = (t * 0.2 + i / 20) % 1
        ctx.arc(200 + (i * 41) % 700, 450 + p * 700, 3, 0, 2 * math.pi); src(ctx, '#ffe2b0', 0.5 * math.sin(p * math.pi)); ctx.fill()

def fig_hand(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=950)
    home_bg(ctx); sofa(ctx)
    fig(ctx, 380, 920, 1.0, t)
    kiwi(ctx, 700, 980, 0.75, t, helmet=False, look=(-0.6, 0), mouth_k='smile')
    ctx.move_to(500, 900); ctx.curve_to(560, 860, 600, 860, 640, 880); ctx.set_line_width(14); src(ctx, '#4a2058'); ctx.stroke()
    if t > d * 0.45: bubble(ctx, 400, 620, 560, 130, 'À UNE CONDITION.', 60, tail=(-1, 1))

def fig_rule(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=900)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#3a1a4a', 1), (1, '#1a0a24', 1)])); ctx.paint()
    fig(ctx, 540, 1050, 1.0, t)
    k = ease((t - 0.2) / 0.3)
    ctx.save(); ctx.translate(540, 700); ctx.scale(max(k, 0.001), max(k, 0.001))
    ctx.select_font_face('Anton')
    for i, (txt, col) in enumerate((('NE JAMAIS', '#ffffff'), ('ABANDONNER', '#ffd36b'))):
        ctx.set_font_size(120); e = te(ctx, txt); ctx.move_to(-e.x_advance / 2, -40 + i * 130); ctx.text_path(txt)
        ctx.set_line_width(12); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, col); ctx.fill()
    ctx.restore()

def dust_blow(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=980)
    bedroom(ctx)
    bike(ctx, 720, GY - 70, 0.75, t, spin=False)
    kiwi(ctx, 330, 1000, 0.75, t, helmet=False, mouth_k='o' if t < d * 0.5 else 'smile', look=(0.6, 0))
    if t < d * 0.6:
        for i in range(25):
            p = (t * 1.2 + i / 25) % 1
            ctx.arc(450 + p * 450, 950 + 60 * math.sin(i) * p, 4 + 6 * p, 0, 2 * math.pi); src(ctx, '#cccccc', 0.6 * (1 - p)); ctx.fill()
    else:
        for i in range(5):
            ph = (t + i / 5) % 1; px, py = 600 + i * 70, 900 + (i % 2) * 80; sz = 22 * math.sin(ph * math.pi)
            ctx.move_to(px - sz, py); ctx.line_to(px + sz, py); ctx.move_to(px, py - sz); ctx.line_to(px, py + sz); ctx.set_line_width(5); src(ctx, '#fff7c0'); ctx.stroke()

def handshake(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=950)
    home_bg(ctx)
    fig(ctx, 330, 940, 1.0, t)
    kiwi(ctx, 760, 990, 0.8, t, helmet=False, mouth_k='smile', look=(-0.5, 0))
    ctx.arc(545, 930, 34, 0, 2 * math.pi); src(ctx, '#4a3424'); ctx.fill()
    for i in range(8):
        an = i * math.pi / 4 + t
        ctx.move_to(545 + 60 * math.cos(an), 930 + 60 * math.sin(an)); ctx.line_to(545 + 100 * math.cos(an), 930 + 100 * math.sin(an))
    ctx.set_line_width(6); src(ctx, '#ffd36b'); ctx.stroke()

def mission(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08, cy=960)
    club_bg(ctx, t)
    ctx.rectangle(0, 0, W, H); src(ctx, '#000000', 0.35); ctx.fill()
    pineapple(ctx, 780, 960, 0.95, t, mouth_k='smirk')
    rrect(ctx, 150, 620, 360, 400, 26); src(ctx, '#ffffff'); ctx.fill()
    rrect(ctx, 150, 620, 360, 110, 26); src(ctx, '#e53935'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(66); e = te(ctx, 'SAMEDI'); ctx.move_to(330 - e.x_advance / 2, 700); src(ctx, '#ffffff'); ctx.show_text('SAMEDI')
    ctx.set_font_size(90); e = te(ctx, 'MISSION'); ctx.move_to(330 - e.x_advance / 2, 880); src(ctx, '#222'); ctx.show_text('MISSION')
    ctx.set_font_size(110); ctx.move_to(300, 990); src(ctx, '#e53935'); ctx.show_text('1')

def pliers(ctx, x, y, s, open_=0.3):
    for sd in (-1, 1):
        ctx.save(); ctx.translate(x, y); ctx.rotate(sd * open_)
        rrect(ctx, -10 * s, 0, 20 * s, 160 * s, 8 * s); src(ctx, '#d43a2a'); ctx.fill()
        ctx.move_to(-8 * s, 0); ctx.line_to(0, -70 * s); ctx.line_to(8 * s, 0); ctx.close_path(); src(ctx, '#9aa3b4'); ctx.fill()
        ctx.restore()

def pliers_shadow(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.15, cy=950)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#0a0a14', 1), (1, '#1a1420', 1)])); ctx.paint()
    ctx.set_source(rad(540, 900, 20, 500, [(0, '#ffd890', 0.25), (1, '#ffd890', 0)])); ctx.paint()
    bike(ctx, 600, GY - 70, 0.9, t, spin=False)
    ctx.save(); ctx.translate(250, 960); ctx.scale(1.2, 1.4)
    ctx.move_to(-110, 250); ctx.curve_to(-140, -60, 140, -60, 110, 250); src(ctx, '#05050a'); ctx.fill()
    for i in range(-3, 4):
        ctx.move_to(i * 22, -55); ctx.line_to(i * 30, -150 + abs(i) * 15); ctx.line_to(i * 22 + 12, -55)
    ctx.fill(); ctx.restore()
    ox = 0.35 * (1 + math.sin(t * 5)) / 2
    pliers(ctx, 520 + 40 * ease(t / d), 860, 0.9, ox)

def club_return(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    club_bg(ctx, t)
    x = 180 + 220 * ease(t / d)
    bike(ctx, x + 180, GY - 70, 0.8, t, spin=True)
    kiwi(ctx, x, GY - 230, 0.9, t, mouth_k='smile', look=(0.5, 0), mood='mean')

def rico_return(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=980)
    club_bg(ctx, t)
    pineapple(ctx, 330, 950, 1.0, t, mouth_k='laugh', arm=0.6)
    banana(ctx, 120, 990, 0.65, t, mouth_k='laugh')
    kiwi(ctx, 820, 1010, 0.85, t, mood='mean', mouth_k='smirk', look=(-0.5, 0))
    if t > 0.4: bubble(ctx, 380, 640, 620, 140, 'REGARDEZ QUI REVIENT !', 54, tail=(-1, 1))

def climb_hold(ctx, t, d, part):
    day_bg(ctx)
    ctx.save(); ctx.translate(540, GY); ctx.rotate(-0.18); ctx.translate(-540, -GY)
    ctx.rectangle(-300, GY, W + 600, 900); src(ctx, '#55565c'); ctx.fill()
    road_lines(ctx, t, 300)
    rider(ctx, 'rico', 700, GY - 70, 0.7, t)
    rider(ctx, 'kiwi', 380, GY - 70, 0.8, t * 0.8, mood='mean', mouth_k='smirk', sweat=True, look=(0.6, -0.1))
    ctx.restore()

def summit(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    day_bg(ctx)
    ctx.move_to(0, GY); ctx.line_to(540, GY - 200); ctx.line_to(W, GY); ctx.close_path(); src(ctx, '#4b8a43'); ctx.fill()
    rrect(ctx, 760, 760, 220, 90, 10); src(ctx, '#ffffff'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(46); ctx.move_to(780, 822); src(ctx, '#e53935'); ctx.show_text('SOMMET')
    pineapple(ctx, 330, 920, 0.85, t, mouth_k='o' if True else 'smirk', glasses=True)
    kiwi(ctx, 650, 900, 0.75, t, mouth_k='smile', sweat=True, look=(-0.4, 0))

def descent(ctx, t, d, part):
    day_bg(ctx)
    ctx.save(); ctx.translate(540, GY); ctx.rotate(0.22); ctx.translate(-540, -GY)
    ctx.rectangle(-300, GY, W + 600, 900); src(ctx, '#55565c'); ctx.fill()
    road_lines(ctx, -t, 1600)
    rider(ctx, 'kiwi', 540, GY - 70, 0.9, t * 2, mouth_k='o', look=(0.6, 0.2))
    ctx.restore()
    for i in range(14):
        y = 500 + (i * 61) % 800; x = (W - (t * 2400 + i * 230) % (W + 400))
        ctx.move_to(x, y); ctx.line_to(x + 160, y); ctx.set_line_width(5); src(ctx, '#ffffff', 0.6); ctx.stroke()

def brake_fail(ctx, t, d, part):
    cam(ctx, t, d, 1.1, 1.25, cy=900)
    day_bg(ctx)
    ctx.rectangle(0, 0, W, H); src(ctx, '#000000', 0.3); ctx.fill()
    ctx.set_line_width(40); ctx.set_line_cap(cairo.LINE_CAP_ROUND); src(ctx, '#222')
    ctx.move_to(150, 760); ctx.curve_to(400, 700, 700, 700, 930, 760); ctx.stroke()
    sq = 0.5 + 0.5 * math.sin(t * 9)
    ctx.save(); ctx.translate(380, 780); ctx.rotate(0.6 - 0.35 * sq)
    rrect(ctx, -20, 0, 40, 300, 18); src(ctx, '#9aa3b4'); ctx.fill(); ctx.restore()
    ctx.arc(380 - 40, 880 - 40 * sq, 48, 0, 2 * math.pi); src(ctx, '#5a3d24'); ctx.fill()
    ctx.move_to(380, 790); ctx.curve_to(520, 820, 560, 900, 640, 960)
    ctx.set_line_width(6); src(ctx, '#cccccc'); ctx.stroke()
    ctx.move_to(660, 975); ctx.curve_to(700, 1010, 720, 1060, 700, 1100); ctx.stroke()
    ctx.move_to(640, 960); ctx.line_to(655, 950); ctx.move_to(660, 975); ctx.line_to(648, 990); ctx.set_line_width(4); ctx.stroke()
    if int(t * 4) % 2 == 0:
        ctx.select_font_face('Anton'); ctx.set_font_size(170); ctx.move_to(720, 700); src(ctx, '#ff3b3b'); ctx.show_text('!!')

def turn(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.3, cy=1000)
    day_bg(ctx)
    ctx.move_to(0, H); ctx.curve_to(300, 1200, 700, 1200, W, 900); ctx.line_to(W, 1050); ctx.curve_to(700, 1350, 400, 1400, 250, H); ctx.close_path(); src(ctx, '#55565c'); ctx.fill()
    ctx.rectangle(860, 640, 16, 300); src(ctx, '#888'); ctx.fill()
    ctx.move_to(868, 560); ctx.line_to(960, 720); ctx.line_to(776, 720); ctx.close_path(); src(ctx, '#ffd200'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(110); ctx.move_to(845, 705); src(ctx, '#111'); ctx.show_text('!')
    p = ease(t / d)
    rider(ctx, 'kiwi', 200 + 500 * p, 1450 - 250 * p, 0.5, t * 3, mouth_k='o', look=(0.6, 0))

def crash(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    day_bg(ctx)
    ctx.rectangle(0, GY - 20, W, H); src(ctx, '#4b8a43'); ctx.fill()
    ctx.move_to(760, GY - 20); ctx.line_to(W, GY - 20); ctx.line_to(W, H); ctx.line_to(900, H); ctx.close_path(); src(ctx, '#2a2a30'); ctx.fill()
    p = ease(t / (d * 0.6))
    ctx.save(); ctx.translate(200 + 520 * p, GY - 70 - 200 * math.sin(p * math.pi)); ctx.rotate(p * 2.5)
    bike(ctx, 0, 0, 0.6, t, spin=False); ctx.restore()
    kx, ky = 200 + 300 * p, GY - 260 - 220 * math.sin(p * math.pi) + 150 * p
    ctx.save(); ctx.translate(kx, ky); ctx.rotate(p * 6.3); kiwi(ctx, 0, 0, 0.6, t, mouth_k='o', legs=False); ctx.restore()
    if p > 0.95:
        for i in range(10):
            an = math.pi + i * math.pi / 9; q = clamp01((t - d * 0.6) / 0.6)
            ctx.arc(kx + 150 * q * math.cos(an), GY - 20 + 80 * q * math.sin(an), 14 * (1 - q), 0, 2 * math.pi); src(ctx, '#3e7a3a'); ctx.fill()

def bandage(ctx, x, y, s, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); rrect(ctx, -40 * s, -12 * s, 80 * s, 24 * s, 10 * s); src(ctx, '#f0d2b0'); ctx.fill()
    ctx.rectangle(-10 * s, -12 * s, 20 * s, 24 * s); src(ctx, '#e0b890'); ctx.fill(); ctx.restore()

def scratched(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.18, cy=950)
    day_bg(ctx)
    ctx.rectangle(0, GY - 20, W, H); src(ctx, '#4b8a43'); ctx.fill()
    y = 1000 - 60 * ease(t / 1.0)
    kiwi(ctx, 540, y, 1.2, t, mouth_k='smile', mood='sad', sweat=True)
    bandage(ctx, 470, y - 80, 1.2, 0.5); bandage(ctx, 640, y + 60, 1.1, -0.4)

def garage_bg(ctx):
    ctx.set_source(lin(0, 0, 0, GY, [(0, '#5a6a7a', 1), (1, '#3a4652', 1)])); ctx.paint()
    ctx.rectangle(60, 560, 960, 30); src(ctx, '#6b4a33'); ctx.fill()
    for i in range(8):
        x = 100 + i * 115
        ctx.rectangle(x, 600, 10, 90 + (i % 3) * 30); src(ctx, '#9aa3b4'); ctx.fill()
        ctx.arc(x + 5, 610, 14, 0, 2 * math.pi); ctx.fill()
    ctx.rectangle(0, GY, W, H - GY); ctx.set_source(lin(0, GY, 0, H, [(0, '#4a4a50', 1), (1, '#2a2a30', 1)])); ctx.fill()

def lila_intro(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=980)
    garage_bg(ctx)
    bike(ctx, 700, GY - 70, 0.8, t, spin=True)
    strawberry(ctx, 330, 960, 1.15, t, arm=0.4 + 0.2 * math.sin(t * 4))
    tag(ctx, 330, 690, 'LILA', k=ease((t - d * 0.5) / 0.25))

def cable_closeup(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.15, cy=900)
    garage_bg(ctx)
    ctx.rectangle(0, 0, W, H); src(ctx, '#000000', 0.35); ctx.fill()
    ctx.arc(540, 900, 380, 0, 2 * math.pi); src(ctx, '#ffffff', 0.08); ctx.fill()
    ctx.set_line_width(22); src(ctx, '#2a2a2a'); ctx.move_to(160, 900); ctx.line_to(500, 900); ctx.stroke()
    ctx.move_to(580, 900); ctx.line_to(920, 900); ctx.stroke()
    ctx.set_line_width(8); src(ctx, '#d0d0d0'); ctx.move_to(490, 900); ctx.line_to(525, 900); ctx.move_to(560, 900); ctx.line_to(590, 900); ctx.stroke()
    k = ease((t - 0.5) / 0.3)
    ctx.arc(542, 900, 70 + 8 * math.sin(t * 6), 0, 2 * math.pi); ctx.set_line_width(8); src(ctx, '#ff3b3b', k); ctx.stroke()
    if t > d * 0.5:
        tag(ctx, 540, 1100, 'COUPÉ NET', col='#ff3b3b', k=ease((t - d * 0.5) / 0.25))
        pliers(ctx, 820, 640, 0.9, 0.2)

def lila_warn(ctx, t, d, part):
    cam(ctx, t, d, 1.1, 1.22, cy=950)
    garage_bg(ctx)
    strawberry(ctx, 380, 980, 1.2, t, mood='sad', mouth_k='sad', wrench=True)
    kiwi(ctx, 820, 1050, 0.7, t, helmet=False, mouth_k='o', look=(-0.5, 0))
    bandage(ctx, 780, 990, 0.7, 0.5)
    if t > 0.4: bubble(ctx, 420, 640, 640, 140, "CE N'EST PAS UN ACCIDENT.", 52, tail=(-1, 1))

def kiwi_fists(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.15, cy=950)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#3a0a0a', 1), (1, '#120404', 1)])); ctx.paint()
    a = ease((t - d * 0.4) / 0.5)
    ctx.push_group(); pineapple(ctx, 540, 820, 1.4, t, mouth_k='smirk'); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35 * a)
    kiwi(ctx, 540, 1080, 1.1, t, helmet=False, mood='mean', mouth_k='smirk', arm=0.2)
    bandage(ctx, 460, 1000, 1.1, 0.5)

# ------------------------------------------------------------------ episode 5
def dawn_bg(ctx):
    day_bg(ctx, 'sunset')
    ctx.rectangle(0, 0, W, H); src(ctx, '#1a1040', 0.35); ctx.fill()

def alarm_5am(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=900)
    bedroom(ctx)
    shake = 8 * math.sin(t * 60) if (t % 0.8) < 0.4 else 0
    rrect(ctx, 250 + shake, 620, 580, 320, 40); src(ctx, '#222831'); ctx.fill()
    rrect(ctx, 280 + shake, 650, 520, 260, 26); src(ctx, '#0a0f0a'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(210); txt = '05:00'
    e = te(ctx, txt); ctx.move_to(540 + shake - e.x_advance / 2, 860)
    src(ctx, '#ff3b3b', 1.0 if (t % 0.8) < 0.5 else 0.45); ctx.show_text(txt)
    for sd in (-1, 1):
        ctx.arc(540 + sd * 330 + shake, 640, 50, 0, 2 * math.pi); src(ctx, '#d9b45a'); ctx.fill()
    if (t % 0.8) < 0.4:
        ctx.set_font_size(90); ctx.move_to(120, 560); src(ctx, '#ffd36b'); ctx.show_text('DRIIING')
    kiwi(ctx, 540, 1180, 0.75, t, helmet=False, mouth_k='o', blink=t < d * 0.5, look=(0, -0.4))

def pepin_sign(ctx, x, y):
    ctx.rectangle(x - 8, y, 16, 200); src(ctx, '#888'); ctx.fill()
    rrect(ctx, x - 160, y - 90, 320, 110, 14); src(ctx, '#ffffff'); ctx.fill_preserve(); ctx.set_line_width(8); src(ctx, '#e53935'); ctx.stroke()
    ctx.select_font_face('Anton'); ctx.set_font_size(48); e = te(ctx, 'COL DU PÉPIN')
    ctx.move_to(x - e.x_advance / 2, y - 18); src(ctx, '#111'); ctx.show_text('COL DU PÉPIN')

def stopwatch(ctx, x, y, r, t):
    ctx.arc(x, y, r, 0, 2 * math.pi); src(ctx, '#d0d4dc'); ctx.fill()
    ctx.arc(x, y, r * 0.82, 0, 2 * math.pi); src(ctx, '#ffffff'); ctx.fill()
    rrect(ctx, x - r * 0.18, y - r * 1.35, r * 0.36, r * 0.3, 4); src(ctx, '#9aa3b4'); ctx.fill()
    a = t * 2 - math.pi / 2
    ctx.move_to(x, y); ctx.line_to(x + r * 0.7 * math.cos(a), y + r * 0.7 * math.sin(a)); ctx.set_line_width(5); src(ctx, '#e53935'); ctx.stroke()

def pepin_start(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    dawn_bg(ctx)
    pepin_sign(ctx, 820, 760)
    fig(ctx, 300, 960, 0.95, t)
    stopwatch(ctx, 470, 900, 55, t)
    rider(ctx, 'kiwi', 700, GY - 70, 0.75, 0, pedal=False, mouth_k='smile', look=(-0.5, 0))

def ten_climbs(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08, cy=960)
    dawn_bg(ctx)
    ctx.rectangle(0, 0, W, H); src(ctx, '#000000', 0.35); ctx.fill()
    k = ease((t - 0.1) / 0.3)
    ctx.save(); ctx.translate(540, 900); ctx.scale(max(k, 0.001), max(k, 0.001))
    ctx.select_font_face('Anton')
    for i, (txt, sz, col) in enumerate((('10', 380, '#ffd36b'), ('MONTÉES', 130, '#ffffff'))):
        ctx.set_font_size(sz); e = te(ctx, txt); ctx.move_to(-e.x_advance / 2, -20 + i * 170); ctx.text_path(txt)
        ctx.set_line_width(14); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, col); ctx.fill()
    ctx.restore()

def _pepin_climb(ctx, t, d, n0, n1, sick=False):
    dawn_bg(ctx)
    ctx.save(); ctx.translate(540, GY); ctx.rotate(-0.2); ctx.translate(-540, -GY)
    ctx.rectangle(-300, GY, W + 600, 900); src(ctx, '#55565c'); ctx.fill()
    road_lines(ctx, t, 260)
    rider(ctx, 'kiwi', 480, GY - 70, 0.85, t * (0.7 if not sick else 0.45), mood='sad' if n0 > 1 else 'mean',
          mouth_k='o' if n0 > 1 else 'smirk', sweat=n0 > 1, look=(0.6, -0.2))
    ctx.restore()
    n = min(n1, n0 + int(t / max(d / (n1 - n0 + 1), 0.01)))
    rrect(ctx, 300, 560, 480, 170, 30); src(ctx, '#e53935'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(110); txt = 'MONTÉE %d/10' % n
    e = te(ctx, txt); ctx.move_to(540 - e.x_advance / 2, 690); src(ctx, '#ffffff'); ctx.show_text(txt)

def pepin_climb_a(ctx, t, d, part): _pepin_climb(ctx, t, d, 1, 3)
def pepin_climb_b(ctx, t, d, part): _pepin_climb(ctx, t, d, 4, 6, sick=True)
def pepin_climb_c(ctx, t, d, part): _pepin_climb(ctx, t, d, 7, 9)

def sick(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=1000)
    dawn_bg(ctx)
    ctx.rectangle(0, GY - 20, W, H); src(ctx, '#4b8a43'); ctx.fill()
    ctx.rectangle(620, GY - 20, W, H); src(ctx, '#55565c'); ctx.fill()
    bike(ctx, 800, GY - 70, 0.65, t, spin=False)
    ctx.save(); ctx.translate(330, 1020); ctx.rotate(0.35)
    kiwi(ctx, 0, 0, 0.8, t, mood='sad', mouth_k='o', sweat=True, look=(0.3, 0.6))
    ctx.restore()
    ctx.save(); ctx.translate(330, 1020); ctx.scale(1, 1.12); ctx.arc(0, 0, 105, 0, 2 * math.pi); ctx.restore()
    src(ctx, '#7ac043', 0.25 + 0.1 * math.sin(t * 6)); ctx.fill()
    for i in range(3):
        p = (t * 0.8 + i / 3) % 1
        ctx.select_font_face('Anton'); ctx.set_font_size(70)
        ctx.move_to(470 + i * 40, 840 - p * 160); src(ctx, '#ffffff', math.sin(p * math.pi)); ctx.show_text('~')

def fig_bottle(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=980)
    dawn_bg(ctx)
    ctx.rectangle(0, GY - 20, W, H); src(ctx, '#4b8a43'); ctx.fill()
    fig(ctx, 330, 940, 1.0, t)
    kiwi(ctx, 790, 1030, 0.75, t, mood='sad', mouth_k='sad', sweat=True, look=(-0.6, -0.1))
    p = ease(t / 0.8)
    bx = 470 + 140 * p
    rrect(ctx, bx - 30, 860, 60, 130, 18); src(ctx, '#2a8ad0'); ctx.fill()
    rrect(ctx, bx - 14, 836, 28, 30, 6); src(ctx, '#f4f4f4'); ctx.fill()
    ctx.move_to(450, 920); ctx.line_to(bx - 20, 930); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); src(ctx, '#4a2058'); ctx.stroke()

def pepin_top(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=980)
    day_bg(ctx)
    ctx.set_source(rad(540, 700, 0, 700, [(0, '#fff2b0', 0.5), (1, '#fff2b0', 0)])); ctx.paint()
    ctx.move_to(0, GY); ctx.line_to(540, GY - 220); ctx.line_to(W, GY); ctx.close_path(); src(ctx, '#4b8a43'); ctx.fill()
    pepin_sign(ctx, 860, 720)
    jump = 30 * abs(math.sin(t * 5))
    kiwi(ctx, 520, 900 - jump, 1.0, t, mouth_k='smile', sweat=True, arm=1.0, wave=1.0, look=(0, -0.2))
    tag(ctx, 520, 600, '10/10 !', k=ease((t - 0.3) / 0.25))
    for i in range(18):
        rnd = random.Random(i); p = (t * 0.7 + rnd.random()) % 1
        ctx.rectangle(rnd.uniform(60, 1020), 420 + p * 800, 14, 22)
        src(ctx, ['#e53935', '#fdd835', '#1e88e5', '#43a047'][i % 4], 1 - p); ctx.fill()

def bike_parts(ctx, t):
    rnd = random.Random(11)
    for i in range(7):
        x, y = 140 + i * 130, 1240 + (i % 2) * 70
        if i % 3 == 0:
            ctx.arc(x, y, 45, 0, 2 * math.pi); ctx.set_line_width(10); src(ctx, '#1a1a1a'); ctx.stroke()
        elif i % 3 == 1:
            ctx.arc(x, y, 26, 0, 2 * math.pi); src(ctx, '#9aa3b4'); ctx.fill()
            ctx.arc(x, y, 10, 0, 2 * math.pi); src(ctx, '#4a4a50'); ctx.fill()
        else:
            rrect(ctx, x - 50, y - 8, 100, 16, 6); src(ctx, '#777'); ctx.fill()

def lila_build(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=1000)
    garage_bg(ctx)
    bike_parts(ctx, t)
    strawberry(ctx, 330, 960, 1.1, t, mouth_k='smile', arm=0.4 + 0.25 * math.sin(t * 6))
    ctx.save(); ctx.translate(780, GY - 260); ctx.rotate(0.05 * math.sin(t * 2))
    rrect(ctx, -170, -120, 340, 240, 20); src(ctx, '#c0392b'); ctx.fill()
    ctx.move_to(-170, -20); ctx.line_to(170, -20); ctx.set_line_width(26); src(ctx, '#ffd36b'); ctx.stroke()
    ctx.move_to(0, -120); ctx.line_to(0, 120); ctx.stroke()
    ctx.restore()
    for i in range(4):
        ph = (t + i / 4) % 1; px, py = 640 + i * 90, 760 + (i % 2) * 60; sz = 22 * math.sin(ph * math.pi)
        ctx.move_to(px - sz, py); ctx.line_to(px + sz, py); ctx.move_to(px, py - sz); ctx.line_to(px, py + sz); ctx.set_line_width(5); src(ctx, '#fff7c0'); ctx.stroke()

def new_bike(ctx, t, d, part):
    cam(ctx, t, d, 1.1, 1.22, cy=950)
    garage_bg(ctx)
    ctx.set_source(rad(540, 950, 20, 600, [(0, '#fff2b0', 0.45), (1, '#fff2b0', 0)])); ctx.paint()
    bike(ctx, 540, GY - 110, 1.35, t * 0.3, col='#2aa05a', rusty=False, spin=True)
    for i in range(6):
        ph = (t * 1.2 + i / 6) % 1
        px, py = 220 + i * 130, 700 + (i % 2) * 140; sz = 28 * math.sin(ph * math.pi)
        ctx.move_to(px - sz, py); ctx.line_to(px + sz, py); ctx.move_to(px, py - sz); ctx.line_to(px, py + sz)
        ctx.set_line_width(6); src(ctx, '#fff7c0'); ctx.stroke()
    tag(ctx, 540, 600, 'FAIT MAISON', k=ease((t - 0.4) / 0.25))

def new_bike_kiwi(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    garage_bg(ctx)
    strawberry(ctx, 200, 980, 0.8, t, mouth_k='smile', arm=0.6)
    bike(ctx, 640, GY - 70, 0.9, t, col='#2aa05a', rusty=False, spin=False)
    kiwi(ctx, 610, 820, 0.8, t, mouth_k='smile', look=(0.3, -0.1), arm=0.8, wave=0.6, tear=(t * 0.5) % 1 if t > d * 0.5 else 0)

def dossard(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.2, cy=900)
    home_bg(ctx)
    fig(ctx, 260, 1050, 0.8, t)
    k = ease((t - 0.2) / 0.5)
    ctx.save(); ctx.translate(620, 880); ctx.rotate(-0.08 * (1 - k)); ctx.scale(0.4 + 0.6 * k, 0.4 + 0.6 * k)
    rrect(ctx, -260, -200, 520, 400, 20); src(ctx, '#ffffff'); ctx.fill()
    for sx in (-1, 1):
        for sy in (-1, 1):
            ctx.arc(sx * 225, sy * 165, 12, 0, 2 * math.pi); src(ctx, '#bbbbbb'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(54); e = te(ctx, 'COURSE DE FRUITVILLE')
    ctx.move_to(-e.x_advance / 2, -120); src(ctx, '#e53935'); ctx.show_text('COURSE DE FRUITVILLE')
    ctx.set_font_size(230); e = te(ctx, '47'); ctx.move_to(-e.x_advance / 2, 140); src(ctx, '#111'); ctx.show_text('47')
    ctx.restore()

# ------------------------------------------------------------------ episode 6
def banner(ctx, txt, col='#e53935'):
    ctx.rectangle(60, 520, 20, 660); ctx.rectangle(1000, 520, 20, 660); src(ctx, '#eeeeee'); ctx.fill()
    rrect(ctx, 60, 500, 960, 110, 10); src(ctx, col); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(80); e = te(ctx, txt)
    ctx.move_to(540 - e.x_advance / 2, 585); src(ctx, '#ffffff'); ctx.show_text(txt)

def crowd(ctx, t, y=1000, n=9):
    for i in range(n):
        x = 60 + i * (960 / max(n - 1, 1)); bob = 8 * math.sin(t * 7 + i)
        col = ['#ff6b5a', '#ffb14a', '#8a6ad0', '#fff27a'][i % 4]
        ctx.arc(x, y + bob, 46, 0, 2 * math.pi); src(ctx, col, 0.85); ctx.fill()

def num_bib(ctx, x, y, s=1.0):
    rrect(ctx, x - 50 * s, y - 34 * s, 100 * s, 68 * s, 8 * s); src(ctx, '#ffffff'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(52 * s); e = te(ctx, '47')
    ctx.move_to(x - e.x_advance / 2, y + 18 * s); src(ctx, '#111'); ctx.show_text('47')

def race_hook(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=1000)
    day_bg(ctx); banner(ctx, 'COURSE DE FRUITVILLE')
    for i, (who, x, y, s) in enumerate((('melon', 180, GY - 110, 0.55), ('rico', 520, GY - 130, 0.6), ('banana', 860, GY - 110, 0.55))):
        rider(ctx, who, x, y, s, 0, pedal=False)
    rider(ctx, 'kiwi', 540, GY + 90, 0.85, 0, pedal=False, mouth_k='o', sweat=True, look=(0, -0.2))
    num_bib(ctx, 540, GY - 40, 0.9)

def race_start(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    day_bg(ctx); banner(ctx, 'DÉPART')
    crowd(ctx, t, 1120)
    go = t > d * 0.45
    x = 540 + (300 * ease((t - d * 0.45) / (d * 0.55)) if go else 0)
    rider(ctx, 'rico', x + 200, GY - 40, 0.6, t if go else 0, pedal=go)
    rider(ctx, 'kiwi', x - 200, GY + 60, 0.7, t if go else 0, pedal=go, mouth_k='smirk', mood='mean', look=(0.5, 0))
    if go:
        k = clamp01((t - d * 0.45) / 0.5)
        ctx.select_font_face('Anton'); ctx.set_font_size(200 * (0.6 + 0.4 * k)); e = te(ctx, 'PAN !')
        ctx.move_to(540 - e.x_advance / 2, 420); ctx.text_path('PAN !')
        ctx.set_line_width(14); src(ctx, '#000', 1 - k * 0.5); ctx.stroke_preserve(); src(ctx, '#ffd36b', 1 - k * 0.5); ctx.fill()

def peloton_go(ctx, t, d, part):
    day_bg(ctx); trees(ctx, t, 400); road_lines(ctx, t, 1100)
    for i, (who, x, y, s) in enumerate((('melon', 860, GY - 120, 0.5), ('banana', 260, GY - 110, 0.5), ('rico', 600, GY - 140, 0.5),
                                        ('melon', 160, GY + 40, 0.6), ('banana', 900, GY + 60, 0.6))):
        rider(ctx, who, x + 10 * math.sin(t * 3 + i), y, s, t + i)
    rider(ctx, 'kiwi', 540, GY + 90, 0.75, t, mouth_k='o', sweat=True, look=(0.5, 0))
    for i in range(6):
        y = 700 + i * 90; off = (t * 1400 + i * 170) % 1300
        ctx.rectangle(W - off, y, 120, 6); src(ctx, '#ffffff', 0.5); ctx.fill()

def _boxed(ctx, t, d, sneer=False):
    cam(ctx, t, d, 1.08, 1.18, cy=1050)
    day_bg(ctx); trees(ctx, t, 300); road_lines(ctx, t, 900)
    jig = 18 * math.sin(t * 5)
    rider(ctx, 'rico', 560, GY - 160, 0.62, t, mouth_k='laugh' if sneer else 'smirk')
    rider(ctx, 'melon', 230 + jig, GY + 60, 0.62, t)
    rider(ctx, 'banana', 870 - jig, GY + 60, 0.62, t)
    rider(ctx, 'kiwi', 550, GY + 120, 0.7, t, mood='sad', mouth_k='o', sweat=True, look=(-0.4 + 0.8 * math.sin(t * 2) * 0.5, -0.2))
    ctx.save(); ctx.arc(550, GY + 30, 330, 0, 2 * math.pi); ctx.set_line_width(10); ctx.set_dash([30, 22]); src(ctx, '#e53935', 0.8); ctx.stroke(); ctx.restore()
    if sneer and t > 0.4:
        bubble(ctx, 540, 720, 640, 140, 'TU RESTES LÀ !', 64, tail=(0, 1))
    elif not sneer:
        tag(ctx, 540, 720, 'ENFERMÉ', col='#e53935', k=ease((t - 0.3) / 0.25))

def boxed(ctx, t, d, part): _boxed(ctx, t, d)
def rico_sneer(ctx, t, d, part): _boxed(ctx, t, d, sneer=True)

def km_panel(ctx, x, y, txt):
    ctx.rectangle(x - 8, y, 16, 260); src(ctx, '#888'); ctx.fill()
    rrect(ctx, x - 130, y - 140, 260, 160, 16); src(ctx, '#ffffff'); ctx.fill_preserve(); ctx.set_line_width(10); src(ctx, '#e53935'); ctx.stroke()
    ctx.select_font_face('Anton'); ctx.set_font_size(110); e = te(ctx, txt)
    ctx.move_to(x - e.x_advance / 2, y - 18); src(ctx, '#111'); ctx.show_text(txt)

def km2(ctx, t, d, part):
    day_bg(ctx, 'sunset'); trees(ctx, t, 300); road_lines(ctx, t, 1200)
    km_panel(ctx, 880 - 500 * (t / d), 760, '2 KM')
    rider(ctx, 'melon', 300, GY - 90, 0.55, t)
    rider(ctx, 'rico', 650, GY - 110, 0.55, t)
    k = ease(t / d)
    rider(ctx, 'kiwi', 300 + 320 * k, GY + 90, 0.75, t * 1.4, mood='mean', mouth_k='smirk', look=(0.6, 0))

def pastek_push(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=1050)
    day_bg(ctx, 'sunset'); trees(ctx, t, 300); road_lines(ctx, t, 1200)
    hit = clamp01((t - d * 0.5) / 0.25)
    rider(ctx, 'melon', 380 + 90 * math.sin(hit * math.pi), GY - 10, 0.72, t)
    ctx.save(); ctx.translate(700, GY + 90); ctx.rotate(0.35 * hit); ctx.translate(-700, -(GY + 90))
    rider(ctx, 'kiwi', 700, GY + 90, 0.72, t, mouth_k='o', sweat=True, look=(-0.6, 0))
    ctx.restore()
    if hit > 0.3:
        ctx.select_font_face('Anton'); ctx.set_font_size(150); e = te(ctx, 'BAM !')
        ctx.move_to(560 - e.x_advance / 2, 640); ctx.text_path('BAM !')
        ctx.set_line_width(14); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, '#ff5a3a'); ctx.fill()

def knee_up(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=1000)
    day_bg(ctx, 'sunset')
    ctx.rectangle(0, GY - 20, W, H); src(ctx, '#55565c'); ctx.fill()
    bike(ctx, 820, GY - 40, 0.6, t, spin=False, col='#2aa05a', rusty=False)
    up = ease((t - d * 0.3) / (d * 0.6))
    y = 1060 - 80 * up
    kiwi(ctx, 420, y, 0.95, t, mood='sad', mouth_k='sad' if up < 0.5 else 'smirk', sweat=True, look=(0.5, 0.3 - 0.5 * up))
    ctx.save(); ctx.translate(480, y + 150); ctx.scale(1, 0.7); ctx.arc(0, 0, 26, 0, 2 * math.pi); ctx.restore()
    src(ctx, '#c62828'); ctx.fill()
    bandage(ctx, 330, y - 60, 1.0, 0.4)

def race_finish(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    day_bg(ctx, 'sunset'); banner(ctx, 'ARRIVÉE')
    crowd(ctx, t, 1110, 7)
    x = 200 + 300 * ease(t / d)
    bike(ctx, x + 160, GY - 40, 0.6, t * 0.3, col='#2aa05a', rusty=False)
    kiwi(ctx, x, GY - 200 + 10 * abs(math.sin(t * 4)), 0.75, t, mood='sad', mouth_k='sad', sweat=True, look=(0.5, 0.2))
    tag(ctx, 540, 740, '31e', col='#ffffff', k=ease((t - 0.4) / 0.25))

def fig_wisdom(ctx, t, d, part):
    cam(ctx, t, d, 1.1, 1.22, cy=920)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#ffcf7a', 1), (1, '#b97a3a', 1)])); ctx.paint()
    fig(ctx, 400, 1000, 1.3, t)
    kiwi(ctx, 820, 1080, 0.7, t, mood='sad', mouth_k='smile' if t > d * 0.55 else 'sad', look=(-0.6, -0.2))
    bandage(ctx, 760, 1010, 0.8, 0.4)
    if part < 0: return
    cur = 'TU AS PERDU UNE COURSE.' if t < d * 0.55 else 'PAS TA PLACE.'
    bubble(ctx, 520, 600, 760, 140, cur, 58, tail=(-1, 1))

def fig_approach(ctx, t, d, part): fig_wisdom(ctx, t, d, -1)

# ------------------------------------------------------------------ episode 7
def parent_kiwi(ctx, x, y, s=1.0, t=0, who='mom', mouth_k='sad', mood='sad', look=(0.2, 0), arm=0.0):
    kiwi(ctx, x, y, s, t, mood=mood, mouth_k=mouth_k, helmet=False, look=look, arm=arm)
    ex, ey, r = x + 8 * s, y - 15 * s, 30 * s
    if who == 'dad':
        ctx.set_line_width(7 * s); src(ctx, '#222')
        for sx in (-1, 1):
            ctx.arc(ex + sx * r * 1.15, ey, r * 1.25, 0, 2 * math.pi); ctx.new_sub_path()
        ctx.stroke()
        ctx.move_to(ex - r * 0.1, ey); ctx.line_to(ex + r * 0.1, ey); ctx.stroke()
        ctx.move_to(x, y + 100 * s); ctx.line_to(x - 22 * s, y + 130 * s); ctx.line_to(x, y + 200 * s); ctx.line_to(x + 22 * s, y + 130 * s); ctx.close_path()
        src(ctx, '#2a5aa8'); ctx.fill()
    else:
        for sx in (-1, 1):
            ctx.save(); ctx.translate(x + 20 * s + sx * 40 * s, y - 150 * s); ctx.rotate(sx * 0.4); ctx.scale(1, 0.6)
            ctx.arc(0, 0, 38 * s, 0, 2 * math.pi); ctx.restore(); src(ctx, '#e85a8a'); ctx.fill()
        ctx.arc(x + 20 * s, y - 150 * s, 16 * s, 0, 2 * math.pi); src(ctx, '#c23a6a'); ctx.fill()
        for k in range(9):
            a = math.pi * (0.25 + 0.5 * k / 8)
            ctx.arc(x + 95 * s * math.cos(a), y + 30 * s + 75 * s * math.sin(a), 7 * s, 0, 2 * math.pi); src(ctx, '#f4f4f4'); ctx.fill()

def melon_coach(ctx, x, y, s=1.0, t=0, mouth_k='smile', blow=False, arm=0.0, mood='normal', look=(0.2, 0)):
    ctx.new_path()
    limbs(ctx, x, y + 70 * s, s * 1.2, '#4a5a2a', arm, 0, True, t)
    ctx.arc(x, y, 150 * s, 0, 2 * math.pi)
    ctx.set_source(rad(x - 50 * s, y - 50 * s, 10 * s, 200 * s, [(0, '#f2e2a8', 1), (0.7, '#d8bd72', 1), (1, '#a88a42', 1)])); ctx.fill_preserve()
    ctx.save(); ctx.clip(); ctx.set_line_width(3 * s); src(ctx, '#f8f0d0', 0.75)
    for k in range(-7, 8):
        ctx.move_to(x + k * 38 * s - 160 * s, y - 160 * s); ctx.curve_to(x + k * 38 * s, y - 40 * s, x + k * 38 * s + 20 * s, y + 40 * s, x + k * 38 * s + 160 * s, y + 160 * s)
        ctx.move_to(x + k * 38 * s + 160 * s, y - 160 * s); ctx.curve_to(x + k * 38 * s, y - 40 * s, x + k * 38 * s - 20 * s, y + 40 * s, x + k * 38 * s - 160 * s, y + 160 * s)
    ctx.stroke(); ctx.restore()
    eyes(ctx, x + 6 * s, y - 25 * s, 26 * s, look, '#4a6a2a', mood)
    # cap
    ctx.save(); ctx.translate(x, y - 115 * s); ctx.scale(1, 0.55)
    ctx.arc(0, 0, 105 * s, math.pi, 2 * math.pi); ctx.close_path(); ctx.restore(); src(ctx, '#c0392b'); ctx.fill()
    rrect(ctx, x + 20 * s, y - 125 * s, 130 * s, 20 * s, 9 * s); src(ctx, '#8a2318'); ctx.fill()
    if blow:
        mouth(ctx, x + 6 * s, y + 45 * s, 40 * s, 'o')
        rrect(ctx, x + 6 * s, y + 32 * s, 70 * s, 28 * s, 10 * s); src(ctx, '#c8ccd4'); ctx.fill()
        ctx.arc(x + 70 * s, y + 46 * s, 20 * s, 0, 2 * math.pi); ctx.fill()
        ctx.move_to(x - 60 * s, y + 100 * s); ctx.curve_to(x - 30 * s, y + 70 * s, x - 10 * s, y + 55 * s, x + 8 * s, y + 46 * s)
        ctx.set_line_width(4 * s); src(ctx, '#e53935'); ctx.stroke()
    else:
        mouth(ctx, x + 6 * s, y + 45 * s, 55 * s, mouth_k)
        ctx.move_to(x - 70 * s, y + 95 * s); ctx.curve_to(x - 30 * s, y + 140 * s, x + 30 * s, y + 140 * s, x + 70 * s, y + 95 * s)
        ctx.set_line_width(4 * s); src(ctx, '#e53935'); ctx.stroke()
        rrect(ctx, x - 25 * s, y + 125 * s, 55 * s, 24 * s, 9 * s); src(ctx, '#c8ccd4'); ctx.fill()

def office_bg(ctx):
    ctx.set_source(lin(0, 0, 0, GY, [(0, '#cfe0c8', 1), (1, '#a9c2a0', 1)])); ctx.paint()
    rrect(ctx, 620, 380, 340, 300, 8); src(ctx, '#bfe6ff'); ctx.fill()
    ctx.rectangle(620, 380, 340, 300); ctx.set_line_width(16); src(ctx, '#f4f4f4'); ctx.stroke()
    ctx.rectangle(784, 380, 12, 300); src(ctx, '#f4f4f4'); ctx.fill()
    ctx.rectangle(90, 560, 400, 18); src(ctx, '#6b4a33'); ctx.fill()
    for i, x in enumerate((140, 250, 370)):
        h = 70 + 20 * (i % 2)
        ctx.rectangle(x - 12, 560 - 30, 24, 30); src(ctx, '#d4af37'); ctx.fill()
        ctx.move_to(x - 40, 560 - 30 - h); ctx.curve_to(x - 40, 560 - 30, x + 40, 560 - 30, x + 40, 560 - 30 - h); ctx.close_path(); ctx.fill()
    ctx.rectangle(0, GY, W, H - GY); ctx.set_source(lin(0, GY, 0, H, [(0, '#8a6a4a', 1), (1, '#5a4030', 1)])); ctx.fill()

def desk(ctx, y=1080):
    rrect(ctx, 60, y, 960, 60, 10); src(ctx, '#7a4a2a'); ctx.fill()
    ctx.rectangle(100, y + 60, 880, H); src(ctx, '#5a3420'); ctx.fill()

def notif_flood(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=960)
    day_bg(ctx, 'night')
    n = int(412 * ease(t / (d * 0.85)))
    msgs = ['TROP NUL 😂', 'IL EST TOMBÉ TOUT SEUL', 'KIWI-POILU 🤣', 'ARRÊTE LE VÉLO', 'MDR LA CHUTE', 'RENTRE CHEZ TOI']
    def scr(c, x0, y0, w, h, tt):
        c.rectangle(x0, y0, w, h); c.set_source(lin(0, y0, 0, y0 + h, [(0, '#1a2a4a', 1), (1, '#0a0f1e', 1)])); c.fill()
        c.select_font_face('Anton'); c.set_font_size(110); src(c, '#ffffff'); tx = '18:47'; e = te(c, tx)
        c.move_to(x0 + w / 2 - e.x_advance / 2, y0 + 200); c.show_text(tx)
        k = int(tt * 3)
        for j in range(4):
            idx = (k - j) % len(msgs); yy = y0 + 260 + j * 125
            if k - j < 0: continue
            rrect(c, x0 + 20, yy, w - 40, 105, 22); src(c, '#ffffff', 0.9 - j * 0.15); c.fill()
            c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(26); src(c, '#111')
            c.move_to(x0 + 45, yy + 42); c.show_text('Nouveau commentaire')
            c.select_font_face('DejaVu Sans'); c.set_font_size(26); src(c, '#444')
            c.move_to(x0 + 45, yy + 82); c.show_text(''.join(ch for ch in msgs[idx] if ord(ch) < 0x2000))
    phone(ctx, 540, 990, 470, 800, t, scr, tilt=0.04 * math.sin(t * 2))
    ctx.select_font_face('Anton'); ctx.set_font_size(90); txt = str(n); e = te(ctx, txt)
    r = max(85, e.x_advance / 2 + 40)
    ctx.arc(760, 600, r, 0, 2 * math.pi); src(ctx, '#ff2b2b'); ctx.fill()
    ctx.move_to(760 - e.x_advance / 2, 632); src(ctx, '#ffffff'); ctx.show_text(txt)

def kitchen_bg(ctx):
    home_bg(ctx)
    rrect(ctx, 640, 420, 300, 300, 8); src(ctx, '#0a1028'); ctx.fill()
    ctx.rectangle(640, 420, 300, 300); ctx.set_line_width(14); src(ctx, '#3a2618'); ctx.stroke()
    ctx.arc(860, 500, 34, 0, 2 * math.pi); src(ctx, '#eef2ff'); ctx.fill()

def table(ctx, y=1120):
    rrect(ctx, 60, y, 960, 50, 12); src(ctx, '#c9a06a'); ctx.fill()
    ctx.rectangle(120, y + 50, 26, 400); ctx.rectangle(934, y + 50, 26, 400); src(ctx, '#8a6a42'); ctx.fill()

def parents_worry(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    kitchen_bg(ctx)
    parent_kiwi(ctx, 200, 880, 0.85, t, 'dad', look=(0.6, 0.3))
    parent_kiwi(ctx, 880, 880, 0.85, t, 'mom', look=(-0.6, 0.3))
    kiwi(ctx, 540, 1010, 0.6, t, mood='sad', mouth_k='sad', helmet=False, legs=False, look=(0, 0.9), blink=(t % 3.0) < 0.15)
    table(ctx)
    ctx.save(); ctx.translate(540, 1112); ctx.scale(1, 0.3); ctx.arc(0, 0, 110, 0, 2 * math.pi); ctx.restore(); src(ctx, '#f4f4f4'); ctx.fill()
    ctx.save(); ctx.translate(540, 1105); ctx.scale(1, 0.3); ctx.arc(0, 0, 70, 0, 2 * math.pi); ctx.restore(); src(ctx, '#e0a050'); ctx.fill()
    for i, x in enumerate((330, 750)):
        p = (t * 0.8 + i * 0.5) % 1
        ctx.select_font_face('Anton'); ctx.set_font_size(110)
        ctx.move_to(x, 640 - p * 120); src(ctx, '#ffd36b', math.sin(p * math.pi)); ctx.show_text('?')

def lila_find(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=1000)
    garage_bg(ctx)
    bike(ctx, 250, GY - 70, 0.6, t, spin=False, col='#2aa05a', rusty=False)
    kiwi(ctx, 330, 1100, 0.55, t, mood='sad', mouth_k='sad', helmet=False, legs=False, look=(0, 0.8), tear=(t * 0.6) % 1)
    x = 1000 - 220 * ease(t / (d * 0.6))
    strawberry(ctx, x, 960, 1.0, t, mood='sad', mouth_k='o', wrench=True)

def lila_talk(ctx, t, d, part):
    cam(ctx, t, d, 1.08, 1.2, cy=950)
    garage_bg(ctx)
    strawberry(ctx, 360, 980, 1.15, t, mouth_k='smile', arm=0.25, wrench=False)
    kiwi(ctx, 800, 1050, 0.7, t, mood='sad', mouth_k='sad' if t < d * 0.5 else 'o', helmet=False, look=(-0.6, -0.2))
    cur = "TU N'ES PAS TOUT SEUL." if t < d * 0.45 else 'PARLES-EN AUX ADULTES.'
    if t > 0.3: bubble(ctx, 460, 640, 700, 140, cur, 54, tail=(-1, 1))

def family_talk(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=980)
    kitchen_bg(ctx)
    talk = 'o' if int(t * 6) % 2 else 'sad'
    parent_kiwi(ctx, 200, 900, 0.85, t, 'dad', mouth_k='sad', mood='normal', look=(0.6, 0.2))
    parent_kiwi(ctx, 880, 900, 0.85, t, 'mom', mouth_k='sad', mood='normal', look=(-0.6, 0.2))
    kiwi(ctx, 540, 990, 0.65, t, mood='sad', mouth_k=talk if t > d * 0.35 else 'sad', helmet=False, legs=False, look=(0, 0.1))
    table(ctx)
    icons = [(0.40, 'VIDÉO'), (0.55, 'MOQUERIES'), (0.70, 'COMMENTAIRES'), (0.85, 'CHUTE')]
    for i, (f, txt) in enumerate(icons):
        k = ease((t - d * f) / 0.25)
        if k > 0: tag(ctx, [300, 780, 330, 760][i], [520, 560, 660, 700][i] - 30 * k, txt, col='#ffffff', k=k * 0.85)

def family_hug(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.18, cy=950)
    kitchen_bg(ctx)
    ctx.set_source(rad(540, 950, 50, 600, [(0, '#ffd890', 0.4), (1, '#ffd890', 0)])); ctx.paint()
    parent_kiwi(ctx, 800, 980, 0.8, t, 'dad', mouth_k='smile', mood='normal', look=(-0.6, 0))
    parent_kiwi(ctx, 420, 960, 1.05, t, 'mom', mouth_k='smile', mood='normal', look=(0.5, 0.3), arm=0.5)
    kiwi(ctx, 560, 1110, 0.6, t, mood='sad', mouth_k='smile', helmet=False, legs=False, look=(-0.3, -0.4), tear=(t * 0.5) % 1)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(14); src(ctx, '#4a3424')
    ctx.move_to(520, 1060); ctx.curve_to(600, 1050, 680, 1080, 690, 1140); ctx.stroke()
    for k in range(6):
        ph = (t * 0.7 + k / 6) % 1
        ctx.save(); ctx.translate(250 + (k * 137) % 600, 1000 - ph * 500); s = 1.3
        ctx.move_to(0, 18 * s); ctx.curve_to(-36 * s, -6 * s, -24 * s, -36 * s, 0, -18 * s); ctx.curve_to(24 * s, -36 * s, 36 * s, -6 * s, 0, 18 * s)
        src(ctx, '#ff5a7a', math.sin(ph * math.pi)); ctx.fill(); ctx.restore()
    if t > 0.3: bubble(ctx, 540, 560, 900, 140, 'TU AS BIEN FAIT DE NOUS LE DIRE.', 50, tail=(-1, 1))

def coach_intro(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    club_bg(ctx, t)
    melon_coach(ctx, 700, 960, 1.0, t, mouth_k='smile')
    x = 80 + 160 * ease(t / (d * 0.6))
    parent_kiwi(ctx, x, 1010, 0.55, t, 'dad', mouth_k='smile', mood='normal', look=(0.6, 0))
    kiwi(ctx, x + 160, 1080, 0.45, t, mood='normal', mouth_k='sad', helmet=False, look=(0.6, 0))
    tag(ctx, 700, 590, 'COACH MELON', k=ease((t - d * 0.35) / 0.25))

def coach_whistle(ctx, t, d, part):
    cam(ctx, t, d, 1.08, 1.22, cy=900)
    office_bg(ctx)
    blow = d * 0.3 < t < d * 0.55
    sh = 6 * math.sin(t * 60) if blow else 0
    melon_coach(ctx, 540 + sh, 1010, 1.3, t, mouth_k='o', blow=blow, mood='mean' if t > d * 0.5 else 'normal')
    desk(ctx, 1150)
    if blow:
        ctx.select_font_face('Anton'); ctx.set_font_size(120); e = te(ctx, 'TUUUT !')
        ctx.move_to(540 - e.x_advance / 2, 740); ctx.text_path('TUUUT !')
        ctx.set_line_width(14); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, '#ffd36b'); ctx.fill()
    elif t >= d * 0.55:
        bubble(ctx, 540, 650, 760, 140, 'RICO, DANS MON BUREAU !', 56, tail=(0, 1))

def rico_office(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    office_bg(ctx)
    ctx.rectangle(80, 640, 300, 540); src(ctx, '#6b4a33'); ctx.fill()
    ctx.rectangle(100, 660, 260, 520); src(ctx, '#3a2618'); ctx.fill()
    x = 230 + 300 * ease(t / (d * 0.7))
    pineapple(ctx, x, 960 + 8 * abs(math.sin(t * 6)), 0.85, t, mouth_k='smirk', arm=-0.3)
    melon_coach(ctx, 850, 1000, 0.8, t, mouth_k='sad', mood='mean', look=(-0.6, 0))
    desk(ctx, 1150)

def rico_deny(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.18, cy=950)
    office_bg(ctx)
    melon_coach(ctx, 820, 980, 0.8, t, mouth_k='sad', mood='mean', look=(-0.6, 0))
    pineapple(ctx, 320, 960, 0.9, t, mouth_k='smirk' if t < d * 0.4 else 'smile', laugh=False, arm=0.1 * math.sin(t * 2))
    desk(ctx, 1150)
    phone(ctx, 700, 1110, 220, 130, t, lambda c, x0, y0, w, h, tt: mini_scene(c, x0, y0, w, h, tt), tilt=0)
    if t > d * 0.4: bubble(ctx, 430, 600, 780, 140, "MOI ? J'AI RIEN FAIT, COACH.", 52, tail=(-1, 1))


# ------------------------------------------------------------------ episode 8
def sepia(ctx, k=1.0):
    ctx.save(); ctx.set_operator(cairo.OPERATOR_HSL_COLOR); src(ctx, '#a8804e', k); ctx.paint(); ctx.restore()
    rnd = random.Random(int(k * 1000))
    for i in range(40):
        ctx.arc(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1, 3), 0, 2 * math.pi); src(ctx, '#fff4dc', 0.35); ctx.fill()
    ctx.set_source(rad(540, 960, 500, 1200, [(0, '#2a1a0a', 0), (1, '#2a1a0a', 0.7)])); ctx.paint()

def flash_tag(ctx, txt='FLASHBACK · 1986'):
    ctx.select_font_face('Anton'); ctx.set_font_size(52); e = te(ctx, txt)
    rrect(ctx, 540 - e.x_advance / 2 - 26, 1560, e.x_advance + 52, 80, 40); src(ctx, '#2a1a0a', 0.8); ctx.fill()
    ctx.move_to(540 - e.x_advance / 2, 1620); src(ctx, '#f0d9a8'); ctx.show_text(txt)

def ride_fig(ctx, x, y, s, t, pedal=True):
    seat, head, pedals = bike(ctx, x, y, s, t, spin=pedal, rusty=False, col='#3a6ad0')
    ctx.set_line_width(12 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); src(ctx, '#3a2a1e')
    ctx.move_to(seat[0] + 70 * s, seat[1] - 60 * s); ctx.line_to(head[0] + 50 * s, head[1] - 20 * s); ctx.stroke()
    fig(ctx, seat[0] + 30 * s, seat[1] - 150 * s, 0.75 * s, t)

def ride_lemon(ctx, x, y, s, t, pedal=True, mouth_k='smirk'):
    seat, head, pedals = bike(ctx, x, y, s, t, spin=pedal, rusty=False, col='#222')
    bx, by = seat[0] + 30 * s, seat[1] - 120 * s
    ctx.set_line_width(12 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); src(ctx, '#3a2a1e')
    for p in pedals:
        knee = ((bx + p[0]) / 2 + 40 * s, (by + 100 * s + p[1]) / 2 - 20 * s)
        ctx.move_to(bx, by + 100 * s); ctx.line_to(*knee); ctx.line_to(*p)
    ctx.move_to(bx + 60 * s, by + 20 * s); ctx.line_to(head[0] + 50 * s, head[1] - 20 * s); ctx.stroke()
    simple_fruit(ctx, 'lemon', bx, by, 0.75 * s, t, mouth_k=mouth_k, legs=False)
    ctx.set_line_width(10 * s); src(ctx, '#111')
    ex, ey = bx + 5 * s * 0.75, by - 20 * s * 0.75
    ctx.move_to(ex - 60 * s * 0.75, ey - 40 * s * 0.75); ctx.line_to(ex - 10 * s * 0.75, ey - 25 * s * 0.75)
    ctx.move_to(ex + 60 * s * 0.75, ey - 40 * s * 0.75); ctx.line_to(ex + 20 * s * 0.75, ey - 25 * s * 0.75); ctx.stroke()

def kiwi_doubt(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=950)
    home_bg(ctx); sofa(ctx)
    kiwi(ctx, 620, 990, 0.85, t, helmet=False, mood='sad', mouth_k='sad', look=(-0.5, 0.3), tear=(t * 0.8) % 1)
    fig(ctx, 260, 930, 0.85, t)
    if t > d * 0.15: bubble(ctx, 540, 640, 740, 130, 'PERSONNE NE ME CROIT.', 56, tail=(0.3, 1))

def flash_rival(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.18, cy=950)
    day_bg(ctx, 'day'); ctx.save(); ctx.translate(0, 140); banner(ctx, 'MONDIAUX 1986'); ctx.restore()
    crowd(ctx, t, 1110, 7)
    fig(ctx, 360, 950, 1.0, t)
    for i in range(6):
        p = (t * 0.7 + i / 6) % 1
        ctx.arc(360 + 220 * math.cos(i), 700 - 200 * p, 8, 0, 2 * math.pi); src(ctx, '#fff6c8', math.sin(p * math.pi)); ctx.fill()
    a = ease((t - d * 0.25) / 0.5)
    ctx.push_group(); simple_fruit(ctx, 'lemon', 800, 1000, 1.0, t, mouth_k='sad'); ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.set_line_width(12); src(ctx, '#111', a)
    ctx.move_to(730, 940); ctx.line_to(790, 965); ctx.move_to(870, 940); ctx.line_to(815, 965); ctx.stroke()
    sepia(ctx); flash_tag(ctx)

def flash_push(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=1050)
    day_bg(ctx, 'day'); trees(ctx, t, 300); road_lines(ctx, t, 1200)
    hit = clamp01((t - d * 0.5) / 0.25)
    ride_lemon(ctx, 360 + 110 * math.sin(hit * math.pi), GY - 10, 0.72, t)
    ctx.save(); ctx.translate(720, GY + 90); ctx.rotate(0.35 * hit); ctx.translate(-720, -(GY + 90))
    ride_fig(ctx, 720, GY + 90, 0.72, t)
    ctx.restore()
    if hit > 0.3:
        ctx.select_font_face('Anton'); ctx.set_font_size(150); e = te(ctx, 'BAM !')
        ctx.move_to(560 - e.x_advance / 2, 640); ctx.text_path('BAM !')
        ctx.set_line_width(14); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, '#ff5a3a'); ctx.fill()
    sepia(ctx); flash_tag(ctx)

def flash_crash(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    day_bg(ctx)
    ctx.rectangle(0, GY - 20, W, H); src(ctx, '#4b8a43'); ctx.fill()
    p = ease(t / (d * 0.55))
    ctx.save(); ctx.translate(200 + 520 * p, GY - 70 - 200 * math.sin(p * math.pi)); ctx.rotate(p * 2.5)
    bike(ctx, 0, 0, 0.6, t, spin=False, rusty=False, col='#3a6ad0'); ctx.restore()
    fx, fy = 200 + 300 * p, GY - 230 - 220 * math.sin(p * math.pi) + 150 * p
    ctx.save(); ctx.translate(fx, fy); ctx.rotate(p * 5.5); fig(ctx, 0, 0, 0.7, t); ctx.restore()
    if p > 0.95:
        q = clamp01((t - d * 0.55) / 0.8)
        for i in range(10):
            an = math.pi + i * math.pi / 9
            ctx.arc(fx + 150 * q * math.cos(an), GY - 20 + 80 * q * math.sin(an), 14 * (1 - q), 0, 2 * math.pi); src(ctx, '#3e7a3a'); ctx.fill()
        ctx.select_font_face('Anton'); ctx.set_font_size(120); e = te(ctx, 'CRAC !')
        ctx.move_to(540 - e.x_advance / 2, 700); ctx.text_path('CRAC !')
        ctx.set_line_width(12); src(ctx, '#000', q); ctx.stroke_preserve(); src(ctx, '#ffffff', q); ctx.fill()
    sepia(ctx); flash_tag(ctx)

def flash_silence(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=900)
    home_bg(ctx)
    ctx.save(); ctx.translate(540, 820); ctx.rotate(-0.04)
    ctx.rectangle(-380, -420, 760, 840); src(ctx, '#efe6cc'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(70); src(ctx, '#222')
    e = te(ctx, 'LA GAZETTE'); ctx.move_to(-e.x_advance / 2, -320); ctx.show_text('LA GAZETTE')
    ctx.rectangle(-340, -295, 680, 6); ctx.fill()
    ctx.set_font_size(96); e = te(ctx, 'CHUTE DU'); ctx.move_to(-e.x_advance / 2, -170); ctx.show_text('CHUTE DU')
    e = te(ctx, 'CHAMPION :'); ctx.move_to(-e.x_advance / 2, -60); ctx.show_text('CHAMPION :')
    src(ctx, '#b3241a'); e = te(ctx, '« ACCIDENT »'); ctx.move_to(-e.x_advance / 2, 50); ctx.show_text('« ACCIDENT »')
    ctx.rectangle(-320, 110, 300, 260); src(ctx, '#a08a6a'); ctx.fill()
    for i in range(7):
        ctx.rectangle(20, 120 + i * 36, 300 - (i % 3) * 40, 14); src(ctx, '#888'); ctx.fill()
    ctx.restore()
    k = ease((t - d * 0.45) / 0.4)
    if k > 0:
        ctx.save(); ctx.translate(540, 1080); ctx.scale(k, k); ctx.rotate(-0.12)
        ctx.select_font_face('Anton'); ctx.set_font_size(170); e = te(ctx, 'CHUT…')
        ctx.move_to(-e.x_advance / 2, 0); ctx.text_path('CHUT…')
        ctx.set_line_width(14); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, '#ffd36b'); ctx.fill(); ctx.restore()
    sepia(ctx, 0.85); flash_tag(ctx)

def flash_podium(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=950)
    day_bg(ctx, 'day'); ctx.save(); ctx.translate(0, 140); banner(ctx, 'MONDIAUX 1987'); ctx.restore()
    crowd(ctx, t, 1110, 7)
    rrect(ctx, 340, 1000, 400, 200, 10); src(ctx, '#8a7458'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(120); e = te(ctx, '1'); ctx.move_to(540 - e.x_advance / 2, 1150); src(ctx, '#efe6cc'); ctx.show_text('1')
    simple_fruit(ctx, 'lemon', 540, 850, 0.95, t, mouth_k='laugh')
    ctx.set_line_width(10); src(ctx, '#111')
    ctx.move_to(470, 800); ctx.line_to(520, 815); ctx.move_to(610, 800); ctx.line_to(560, 815); ctx.stroke()
    for i in range(14):
        p = (t * 0.5 + i / 14) % 1
        ctx.rectangle(80 + (i * 73) % 920, 300 + p * 900, 14, 22); src(ctx, ['#e53935', '#fdd835', '#1e88e5'][i % 3], 0.9); ctx.fill()
    sepia(ctx); flash_tag(ctx, 'UN AN PLUS TARD')

def fig_regret(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    home_bg(ctx)
    ctx.rectangle(0, 0, W, H); src(ctx, '#000000', 0.3); ctx.fill()
    frame_jersey(ctx, 820, 560, 0.6)
    fig(ctx, 460, 1000, 1.6, t)
    ty = 820 + ((t * 0.45) % 1) * 160
    ctx.move_to(430, ty - 30); ctx.curve_to(450, ty, 450, ty + 18, 430, ty + 18); ctx.curve_to(410, ty + 18, 410, ty, 430, ty - 30)
    src(ctx, '#8fd3ff'); ctx.fill()
    if t > d * 0.4: bubble(ctx, 560, 640, 760, 130, "J'AURAIS DÛ PARLER.", 58, tail=(-0.6, 1))

def fig_promise(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=900)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#3a1a4a', 1), (1, '#1a0a24', 1)])); ctx.paint()
    for i in range(6):
        ctx.rectangle(0, 1250 + i * 40, W, 40); src(ctx, ['#e53935', '#fb8c00', '#fdd835', '#43a047', '#1e88e5', '#8e24aa'][i], 0.25); ctx.fill()
    fig(ctx, 330, 1060, 0.95, t)
    kiwi(ctx, 780, 1110, 0.75, t, helmet=False, mood='normal', mouth_k='o' if t < d * 0.5 else 'smile', look=(-0.6, -0.2))
    ctx.select_font_face('Anton')
    rows = [('TOI, TU NE VAS', '#ffffff', 0.1), ('PAS TE TAIRE.', '#ffffff', 0.1), ('ET TU VAS', '#ffffff', 0.5), ('GAGNER.', '#ffd36b', 0.5)]
    for i, (txt, col, t0) in enumerate(rows):
        k = ease((t - d * t0) / 0.3)
        if k <= 0: continue
        ctx.save(); ctx.translate(540, 600 + i * 110); ctx.scale(k, k)
        ctx.set_font_size(98); e = te(ctx, txt); ctx.move_to(-e.x_advance / 2, 0); ctx.text_path(txt)
        ctx.set_line_width(12); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, col); ctx.fill(); ctx.restore()


# ------------------------------------------------------------------ episode 9
def big_timer(ctx, x, y, txt, size=230, col='#ffd36b'):
    ctx.select_font_face('Anton'); ctx.set_font_size(size); e = te(ctx, txt)
    ctx.move_to(x - e.x_advance / 2, y); ctx.text_path(txt)
    ctx.set_line_width(14); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, col); ctx.fill()

def record_hook(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=900)
    dawn_bg(ctx)
    ctx.rectangle(0, 0, W, H); src(ctx, '#000000', 0.4); ctx.fill()
    a = ease((t - d * 0.45) / 0.4)
    ctx.push_group(); pineapple(ctx, 540, 1250, 1.2, t, mouth_k='smirk'); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.25 + 0.6 * a)
    stopwatch(ctx, 540, 640, 80, t)
    k = ease(t / 0.35)
    ctx.save(); ctx.translate(540, 940); ctx.scale(max(k, 0.001), max(k, 0.001)); big_timer(ctx, 0, 0, '12:40'); ctx.restore()
    tag(ctx, 540, 1020, 'RECORD DU COL DU PÉPIN', k=ease((t - 0.3) / 0.25))

def rain_climb(ctx, t, d, part):
    dawn_bg(ctx)
    ctx.rectangle(0, 0, W, H); src(ctx, '#1a2a40', 0.45); ctx.fill()
    ctx.save(); ctx.translate(540, GY); ctx.rotate(-0.2); ctx.translate(-540, -GY)
    ctx.rectangle(-300, GY, W + 600, 900); src(ctx, '#45464c'); ctx.fill()
    road_lines(ctx, t, 300)
    rider(ctx, 'kiwi', 480, GY - 70, 0.85, t * 0.8, mood='mean', mouth_k='smirk', sweat=True, look=(0.6, -0.2))
    ctx.restore()
    rain(ctx, t, 200, 0.5, 0.6)
    tag(ctx, 540, 560, 'PLUIE · VENT · FROID', k=ease((t - 0.3) / 0.25))

def months(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.06, cy=960)
    garage_bg(ctx)
    labels = [('1', 'SEMAINE'), ('1', 'MOIS'), ('2', 'MOIS')]
    k = min(2, int(t / (d / 3)))
    num, word = labels[k]
    rrect(ctx, 290, 560, 500, 560, 30); src(ctx, '#ffffff'); ctx.fill()
    rrect(ctx, 290, 560, 500, 140, 30); src(ctx, '#e53935'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(70); e = te(ctx, word)
    ctx.move_to(540 - e.x_advance / 2, 660); src(ctx, '#ffffff'); ctx.show_text(word)
    ctx.set_font_size(300); e = te(ctx, num); ctx.move_to(540 - e.x_advance / 2, 1020); src(ctx, '#222'); ctx.show_text(num)
    flip = (t % (d / 3)) / 0.25
    if flip < 1:
        ctx.rectangle(290, 700, 500, 420 * (1 - flip)); src(ctx, '#f0f0f0'); ctx.fill()
    rider(ctx, 'kiwi', 540, 1560, 0.55, t, mood='mean', mouth_k='smirk', look=(0.6, 0))

def _board(kiwan_first, hl=0.0):
    rows = [('KIWAN', '12:18'), ('RICO', '12:40'), ('PASTEK', '13:55'), ('BANANO', '14:20')] if kiwan_first else \
           [('RICO', '12:40'), ('PASTEK', '13:55'), ('BANANO', '14:20'), ('KIWAN', '15:02')]
    def scr(c, x0, y0, w, h, tt):
        c.rectangle(x0, y0, w, h); src(c, '#12161f'); c.fill()
        c.rectangle(x0, y0, w, 150); src(c, '#2aa05a'); c.fill()
        c.select_font_face('Anton'); c.set_font_size(46); e = te(c, 'VÉLO CLUB FRUITVILLE')
        c.move_to(x0 + w / 2 - e.x_advance / 2, y0 + 95); src(c, '#ffffff'); c.show_text('VÉLO CLUB FRUITVILLE')
        c.set_font_size(38); e = te(c, 'COL DU PÉPIN · RECORDS')
        c.move_to(x0 + w / 2 - e.x_advance / 2, y0 + 210); src(c, '#ffd36b'); c.show_text('COL DU PÉPIN · RECORDS')
        for i, (n, tm) in enumerate(rows):
            yy = y0 + 240 + i * 100
            first = i == 0
            rrect(c, x0 + 20, yy, w - 40, 84, 20); src(c, '#ffd36b' if first and n == 'KIWAN' else '#232a38', 1.0 if not first or n != 'KIWAN' else 0.4 + 0.6 * hl); c.fill()
            c.set_font_size(48); c.move_to(x0 + 45, yy + 60); src(c, '#ffffff'); c.show_text('%d. %s' % (i + 1, n))
            e = te(c, tm); c.move_to(x0 + w - 45 - e.x_advance, yy + 60); c.show_text(tm)
    return scr

def record_app(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=960)
    day_bg(ctx, 'night')
    phone(ctx, 540, 880, 500, 680, t, _board(False), tilt=0.03 * math.sin(t))
    k = ease((t - d * 0.4) / 0.25)
    if k > 0:
        ctx.save(); ctx.translate(540, 880); ctx.rotate(0.03 * math.sin(t))
        rrect(ctx, -240, -100, 480, 96, 24); ctx.set_line_width(10); src(ctx, '#ff3b3b', k); ctx.stroke(); ctx.restore()

def record_app_new(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=960)
    day_bg(ctx, 'night')
    ctx.set_source(rad(540, 900, 100, 700, [(0, '#ffd36b', 0.2), (1, '#ffd36b', 0)])); ctx.paint()
    phone(ctx, 540, 880, 500, 680, t, _board(True, 0.5 + 0.5 * math.sin(t * 6)), tilt=0.03 * math.sin(t))

def _record_climb(ctx, t, d, t0, t1, sprint=False):
    day_bg(ctx)
    ctx.save(); ctx.translate(540, GY); ctx.rotate(-0.22); ctx.translate(-540, -GY)
    ctx.rectangle(-300, GY, W + 600, 900); src(ctx, '#55565c'); ctx.fill()
    road_lines(ctx, t, 700 if sprint else 450)
    lift = 25 * abs(math.sin(t * 8)) if sprint else 0
    rider(ctx, 'kiwi', 480, GY - 70 - lift * 0.3, 0.9, t * (1.6 if sprint else 1.1), mood='mean', mouth_k='o' if sprint else 'smirk', sweat=True, look=(0.6, -0.2))
    for i in range(6):
        y = 700 + i * 90; p = (t * 3 + i / 6) % 1
        ctx.move_to(W - p * 1300, y); ctx.line_to(W - p * 1300 + 160, y); ctx.set_line_width(5); src(ctx, '#ffffff', 0.5); ctx.stroke()
    ctx.restore()
    sec = t0 + (t1 - t0) * clamp01(t / max(d, 0.01))
    rrect(ctx, 270, 520, 540, 190, 30); src(ctx, '#111', 0.85); ctx.fill()
    big_timer(ctx, 540, 670, '%02d:%02d' % (int(sec) // 60, int(sec) % 60), 150, '#ffffff')

def record_climb(ctx, t, d, part): _record_climb(ctx, t, d, 0, 250)
def record_climb_b(ctx, t, d, part): _record_climb(ctx, t, d, 370, 600)
def record_sprint(ctx, t, d, part): _record_climb(ctx, t, d, 690, 736, sprint=True)

def chrono_stop(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=900)
    day_bg(ctx)
    ctx.set_source(rad(540, 800, 0, 700, [(0, '#fff2b0', 0.55), (1, '#fff2b0', 0)])); ctx.paint()
    fig(ctx, 860, 1120, 0.7, t)
    stopwatch(ctx, 540, 660, 90, 0)
    k = ease((t - 0.2) / 0.3)
    ctx.save(); ctx.translate(540, 960); ctx.scale(max(k, 0.001), max(k, 0.001)); big_timer(ctx, 0, 0, '12:18', 240); ctx.restore()
    tag(ctx, 420, 1060, '-22 SECONDES', col='#7be07b', k=ease((t - d * 0.5) / 0.25))

def record_joy(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=980)
    day_bg(ctx)
    ctx.set_source(rad(540, 700, 0, 700, [(0, '#fff2b0', 0.5), (1, '#fff2b0', 0)])); ctx.paint()
    ctx.move_to(0, GY); ctx.line_to(540, GY - 220); ctx.line_to(W, GY); ctx.close_path(); src(ctx, '#4b8a43'); ctx.fill()
    pepin_sign(ctx, 860, 720)
    jump = 30 * abs(math.sin(t * 5))
    fig(ctx, 200, 1060, 0.7, t)
    strawberry(ctx, 880, 1080, 0.6, t, mouth_k='smile', arm=0.8)
    kiwi(ctx, 540, 960 - jump, 0.95, t, mouth_k='smile', sweat=True, arm=1.0, wave=1.0, look=(0, -0.2))
    tag(ctx, 540, 700, 'RECORD BATTU !', k=ease((t - 0.3) / 0.25))
    for i in range(18):
        rnd = random.Random(i); p = (t * 0.7 + rnd.random()) % 1
        ctx.rectangle(rnd.uniform(60, 1020), 420 + p * 800, 14, 22)
        src(ctx, ['#e53935', '#fdd835', '#1e88e5', '#43a047'][i % 4], 1 - p); ctx.fill()

def rico_fists(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.15, cy=950)
    bedroom(ctx)
    ctx.rectangle(0, 0, W, H); src(ctx, '#3a0a0a', 0.35); ctx.fill()
    pineapple(ctx, 420, 1000, 1.0, t, mouth_k='sad' if t < d * 0.5 else 'smirk', mood='mean', arm=0.2)
    ctx.set_source(rad(700, 900, 20, 300, [(0, '#8fd3ff', 0.35), (1, '#8fd3ff', 0)])); ctx.paint()
    phone(ctx, 700, 920, 200, 340, t, _board(True, 1.0), tilt=-0.15)
    if t > d * 0.5:
        sh = 6 * math.sin(t * 50)
        for sx in (-1, 1):
            ctx.arc(420 + sx * 190 + sh, 1060, 42, 0, 2 * math.pi); src(ctx, '#6a4a12'); ctx.fill()
        for i in range(3):
            ctx.move_to(250 + i * 30, 760 - i * 10); ctx.line_to(220 + i * 30, 720 - i * 10); ctx.set_line_width(8); src(ctx, '#ff3b3b'); ctx.stroke()

# ------------------------------------------------------------------ episode 10
def regional_hook(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=1000)
    day_bg(ctx); banner(ctx, 'CHAMPIONNAT RÉGIONAL', '#1e5aa8')
    rider(ctx, 'rico', 760, GY + 40, 0.75, 0, pedal=False, mouth_k='smirk')
    rider(ctx, 'kiwi', 320, GY + 60, 0.75, 0, pedal=False, mood='mean', mouth_k='smirk', look=(0.6, 0))
    k = ease((t - 0.3) / 0.3)
    if k > 0:
        ctx.select_font_face('Anton'); ctx.set_font_size(190 * k); e = te(ctx, 'VS')
        ctx.move_to(540 - e.x_advance / 2, 860); ctx.text_path('VS')
        ctx.set_line_width(14); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, '#ffd36b'); ctx.fill()

def regional_start(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    day_bg(ctx); banner(ctx, 'CHAMPIONNAT RÉGIONAL', '#1e5aa8')
    crowd(ctx, t, 1130, 9)
    fig(ctx, 200, 1000, 0.65, t)
    strawberry(ctx, 880, 1010, 0.6, t, mouth_k='smile', arm=0.8 * abs(math.sin(t * 3)))
    rider(ctx, 'kiwi', 540, GY - 60, 0.7, 0, pedal=False, mouth_k='smile', look=(0, -0.1))
    num_bib(ctx, 540, GY - 160, 0.8)

def last_col(ctx, t, d, part):
    day_bg(ctx, 'sunset')
    ctx.move_to(0, 1250); ctx.line_to(700, 620); ctx.line_to(W, 880); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); src(ctx, '#4b8a43'); ctx.fill()
    ctx.move_to(0, 1400); ctx.curve_to(400, 1250, 500, 900, 700, 640); ctx.set_line_width(40); src(ctx, '#55565c'); ctx.stroke()
    km_panel(ctx, 820, 1050, '8 KM')
    tag(ctx, 540, 560, 'DERNIER COL', col='#ff8a3a', k=ease((t - 0.2) / 0.25))
    p = clamp01(t / d) * 0.25
    x = 0 + 700 * p; y = 1400 - 760 * p
    rider(ctx, 'kiwi', 120 + x, y - 60, 0.45, t, mood='mean', mouth_k='smirk')
    rider(ctx, 'rico', 40 + x, y + 20, 0.4, t)

def _climb_road(ctx, t, speed):
    day_bg(ctx, 'sunset')
    ctx.save(); ctx.translate(540, GY); ctx.rotate(-0.2); ctx.translate(-540, -GY)
    ctx.rectangle(-300, GY, W + 600, 900); src(ctx, '#55565c'); ctx.fill()
    road_lines(ctx, t, speed)

def kiwan_attack(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.18, cy=1000)
    go = t > d * 0.45
    _climb_road(ctx, t, 800 if go else 400)
    lift = 25 * abs(math.sin(t * 8)) if go else 0
    rider(ctx, 'rico', 760 - (480 * ease((t - d * 0.45) / (d * 0.5)) if go else 0), GY - 70, 0.7, t, mouth_k='o' if go else 'smirk')
    rider(ctx, 'kiwi', 380 + (220 * ease((t - d * 0.45) / (d * 0.5)) if go else 0), GY - 70 - lift * 0.3, 0.85, t * (1.7 if go else 1.0), mood='mean', mouth_k='o' if go else 'smirk', sweat=True, look=(0.6, -0.2))
    ctx.restore()
    if go:
        k = clamp01((t - d * 0.45) / 0.4)
        ctx.select_font_face('Anton'); ctx.set_font_size(170 * (0.6 + 0.4 * k)); e = te(ctx, 'ATTAQUE !')
        ctx.move_to(540 - e.x_advance / 2, 800); ctx.text_path('ATTAQUE !')
        ctx.set_line_width(14); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, '#ffd36b'); ctx.fill()

def gap_grow(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08, cy=1000)
    _climb_road(ctx, t, 600)
    p = clamp01(t / d)
    rider(ctx, 'kiwi', 640, GY - 70, 0.75, t * 1.4, mood='mean', mouth_k='smirk', sweat=True, look=(0.6, -0.2))
    rider(ctx, 'rico', 300 - 260 * p, GY - 50 + 30 * p, 0.6 - 0.2 * p, t, mouth_k='o')
    ctx.restore()
    gap = [0, 10, 20, 30][min(3, int(p * 4.6))]
    rrect(ctx, 290, 560, 500, 170, 30); src(ctx, '#111', 0.85); ctx.fill()
    big_timer(ctx, 540, 700, '+%d S' % gap, 140, '#7be07b')

def solo_climb(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=950)
    _climb_road(ctx, t, 500)
    rider(ctx, 'kiwi', 520, GY - 70, 0.9, t * 1.2, mood='mean', mouth_k='smirk', sweat=True, look=(0.6, -0.2))
    ctx.restore()
    ctx.push_group(); fig(ctx, 900, 480, 0.45, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.35 + 0.2 * math.sin(t * 3))
    tag(ctx, 400, 520, 'SEUL EN TÊTE', k=ease((t - 0.2) / 0.25))
    if t > d * 0.45:
        bubble(ctx, 540, 700, 720, 130, "ON N'ABANDONNE JAMAIS", 56, tail=(1, 1))

def win_line(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=1000)
    day_bg(ctx, 'sunset'); banner(ctx, 'ARRIVÉE', '#1e5aa8')
    crowd(ctx, t, 1120, 9)
    x = 200 + 340 * ease(t / (d * 0.6))
    bike(ctx, x + 150, GY - 40, 0.6, t * 0.5, col='#2aa05a', rusty=False)
    arms = ease((t - d * 0.4) / 0.3)
    kiwi(ctx, x, GY - 210, 0.75, t, mouth_k='smile' if arms < 0.5 else 'o', sweat=True, arm=1.2 * arms, wave=0.0, look=(0, -0.3))
    if arms > 0:
        ctx.save(); ctx.translate(x, GY - 210)
        for sx in (-1, 1):
            ctx.move_to(sx * 70, 30); ctx.line_to(sx * 140, -150 * arms); ctx.set_line_width(9); src(ctx, '#4a3424'); ctx.stroke()
        ctx.restore()
        tag(ctx, 540, 720, 'VICTOIRE !', k=arms)
        for i in range(18):
            rnd = random.Random(i); p = (t * 0.7 + rnd.random()) % 1
            ctx.rectangle(rnd.uniform(60, 1020), 420 + p * 800, 14, 22)
            src(ctx, ['#e53935', '#fdd835', '#1e88e5', '#43a047'][i % 4], (1 - p) * arms); ctx.fill()

def rico_second(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.18, cy=1000)
    day_bg(ctx, 'sunset'); banner(ctx, 'ARRIVÉE', '#1e5aa8')
    ctx.rectangle(0, 0, W, H); src(ctx, '#3a0a0a', 0.25); ctx.fill()
    x = 150 + 380 * ease(t / (d * 0.6))
    rider(ctx, 'rico', x, GY - 40, 0.75, t, mouth_k='sad')
    tag(ctx, 540, 720, '2e · +40 S', col='#ffffff', k=ease((t - 0.3) / 0.25))
    if t > d * 0.5:
        for i in range(3):
            ctx.move_to(x - 40 + i * 40, GY - 330 - i * 5); ctx.line_to(x - 60 + i * 40, GY - 380 - i * 5); ctx.set_line_width(8); src(ctx, '#ff3b3b'); ctx.stroke()

def podium_base(ctx, t):
    day_bg(ctx, 'sunset'); banner(ctx, 'CHAMPIONNAT RÉGIONAL', '#1e5aa8')
    crowd(ctx, t, 1420, 9)
    for x, h, n in ((540, 260, '1'), (250, 170, '2'), (830, 110, '3')):
        ctx.rectangle(x - 140, 1300 - h, 280, h + 40); src(ctx, '#f4f4f4'); ctx.fill()
        ctx.select_font_face('Anton'); ctx.set_font_size(90); e = te(ctx, n)
        ctx.move_to(x - e.x_advance / 2, 1300 - h + 105); src(ctx, '#c0392b'); ctx.show_text(n)

def podium(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    podium_base(ctx, t)
    kiwi(ctx, 540, 850, 0.6, t, mouth_k='smile', arm=0.9, wave=1.0, look=(0, -0.2))
    pineapple(ctx, 250, 950, 0.5, t, mouth_k='sad', mood='mean')
    watermelon(ctx, 830, 1010, 0.45, t, mouth_k='smile')
    fig(ctx, 140, 1450, 0.5, t)
    strawberry(ctx, 950, 1460, 0.5, t, mouth_k='smile', arm=0.9 * abs(math.sin(t * 6)))

def _podium_close(ctx, t, d, whisper):
    cam(ctx, t, d, 1.1, 1.22, cy=900)
    podium_base(ctx, t)
    lean = ease(t / 0.6) if whisper else ease((t - d * 0.5) / 0.4)
    kiwi(ctx, 600, 850, 0.75, t, mouth_k='o' if whisper else 'smile', arm=0.3, look=(-0.6, 0), sweat=whisper)
    ctx.save(); ctx.translate(330, 960); ctx.rotate(0.25 * lean); ctx.translate(-330, -960)
    pineapple(ctx, 330 + 60 * lean, 960, 0.6, t, mouth_k='smirk', mood='mean', arm=0.4)
    ctx.restore()
    if whisper:
        ctx.rectangle(0, 0, W, H); src(ctx, '#3a0a0a', 0.2 * lean); ctx.fill()
        bubble(ctx, 540, 650, 700, 120, 'TU TRICHES.', 66, tail=(-1, 1))

def podium_lean(ctx, t, d, part): _podium_close(ctx, t, d, False)
def rico_whisper(ctx, t, d, part): _podium_close(ctx, t, d, True)



# ------------------------------------------------------------------ episode 11
def rumor_hook(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=960)
    day_bg(ctx, 'night')
    msgs = ['KIWAN SE DOPE ?!', 'IL TRICHE, C\'EST SÛR', '40 SECONDES ?!', 'LE TRICHEUR', 'PARTAGEZ !', 'ON SAIT TOUT']
    def scr(c, x0, y0, w, h, tt):
        c.rectangle(x0, y0, w, h); c.set_source(lin(0, y0, 0, y0 + h, [(0, '#2a1a3a', 1), (1, '#0a0614', 1)])); c.fill()
        c.select_font_face('Anton'); c.set_font_size(40); src(c, '#ff5a5a'); c.move_to(x0 + 30, y0 + 90); c.show_text('PARTAGÉ 2 000 FOIS')
        k = int(tt * 2.6)
        for j in range(5):
            if k - j < 0: continue
            idx = (k - j) % len(msgs); yy = y0 + 140 + j * 120
            rrect(c, x0 + 20, yy, w - 40, 100, 22); src(c, '#ffffff', 0.92 - j * 0.14); c.fill()
            c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30); src(c, '#c0392b')
            c.move_to(x0 + 45, yy + 62); c.show_text(msgs[idx])
    phone(ctx, 540, 990, 470, 800, t, scr, tilt=0.05 * math.sin(t * 2))
    for i in range(6):
        ph = (t * 0.8 + i / 6) % 1
        ctx.select_font_face('Anton'); ctx.set_font_size(90)
        ctx.move_to([110, 900, 160, 880, 120, 930][i], 1500 - ph * 900); src(ctx, '#ff4a4a', math.sin(ph * math.pi)); ctx.show_text('?!')

def rumor_spread(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    school_bg(ctx)
    pineapple(ctx, 200, 960, 0.75, t, mouth_k='smirk')
    kinds = [('apple', 430), ('orange', 640), ('plum', 850)]
    for i, (k, x) in enumerate(kinds):
        on = t > d * (0.2 + 0.2 * i)
        simple_fruit(ctx, k, x, 990 + (i % 2) * 25, 0.6, t, mouth_k='o' if on else 'smile', phone=on)
        if on:
            ph = ((t - d * (0.2 + 0.2 * i)) * 1.2) % 1
            ctx.select_font_face('Anton'); ctx.set_font_size(54); src(ctx, '#ffd36b', 1 - ph)
            ctx.move_to(x - 30, 700 - ph * 120); ctx.show_text('PSST')
    if t > 0.3: bubble(ctx, 330, 600, 560, 130, 'IL SE DOPE...', 58, tail=(-1, 1))

def dope_wait(ctx, t, d, part): dope_test(ctx, t, d, part, stamp=False)

def dope_test(ctx, t, d, part, stamp=True):
    cam(ctx, t, d, 1.0, 1.12, cy=960)
    office_bg(ctx)
    kiwi(ctx, 300, 1010, 0.7, t, mood='normal', mouth_k='sad' if (t < d * 0.6 or not stamp) else 'smile', helmet=False, look=(0.6, 0.2))
    desk(ctx, 1150)
    # feuille d'analyse
    ctx.save(); ctx.translate(700, 900); ctx.rotate(0.04)
    rrect(ctx, -190, -260, 380, 500, 14); src(ctx, '#ffffff'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(44); src(ctx, '#1a3a6a')
    e = te(ctx, 'CONTRÔLE'); ctx.move_to(-e.x_advance / 2, -190); ctx.show_text('CONTRÔLE')
    e = te(ctx, 'ANTIDOPAGE'); ctx.move_to(-e.x_advance / 2, -140); ctx.show_text('ANTIDOPAGE')
    for k in range(6):
        ctx.rectangle(-150, -90 + k * 40, 300 - (k % 3) * 50, 12); src(ctx, '#c8ccd4'); ctx.fill()
    k = ease((t - d * 0.55) / 0.2) if stamp else 0
    if k > 0:
        ctx.save(); ctx.translate(0, 190); ctx.rotate(-0.15); sc = 1 + 0.6 * (1 - k); ctx.scale(sc, sc)
        ctx.set_font_size(78); e = te(ctx, 'NÉGATIF')
        rrect(ctx, -e.x_advance / 2 - 20, -70, e.x_advance + 40, 100, 12); ctx.set_line_width(8); src(ctx, '#2e9e4a', k); ctx.stroke()
        ctx.move_to(-e.x_advance / 2, 8); ctx.show_text('NÉGATIF')
        ctx.restore()
    ctx.restore()
    # flacon
    rrect(ctx, 470, 1040, 60, 110, 10); src(ctx, '#e8f4ff', 0.9); ctx.fill()
    rrect(ctx, 465, 1020, 70, 30, 6); src(ctx, '#1e88e5'); ctx.fill()

def school_cheat(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=980)
    school_bg(ctx)
    bob = abs(math.sin(t * 8)) * 16
    simple_fruit(ctx, 'apple', 200, 980 - bob, 0.65, t, 'laugh')
    simple_fruit(ctx, 'lemon', 420, 1000, 0.6, t, 'smirk', phone=True)
    simple_fruit(ctx, 'orange', 640, 990 - abs(math.sin(t * 8 + 1)) * 16, 0.6, t, 'laugh')
    kiwi(ctx, 900, 1060, 0.55, t, mood='sad', mouth_k='sad', helmet=False, look=(-0.4, 0.6))
    if t > 0.4: bubble(ctx, 380, 640, 560, 130, 'LE TRICHEUR !', 62)
    if t > d * 0.5: bubble(ctx, 640, 800, 440, 120, 'DOPÉ, VA !', 52, tail=(1, 1))

def cpe_talk(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=980)
    office_bg(ctx)
    simple_fruit(ctx, 'plum', 820, 960, 0.8, t, mouth_k='o' if int(t * 5) % 2 else 'smile')
    melon_coach(ctx, 560, 990, 0.7, t, mouth_k='smile', look=(-0.6, 0))
    kiwi(ctx, 230, 1060, 0.6, t, mood='normal', mouth_k='o' if t < d * 0.5 else 'smile', helmet=False, look=(0.6, 0))
    desk(ctx, 1170)
    tag(ctx, 870, 770, 'LE CPE', k=ease((t - 0.2) / 0.25))
    tag(ctx, 540, 770, 'COACH MELON', k=ease((t - 0.5) / 0.25))
    if t > d * 0.5: bubble(ctx, 600, 520, 760, 140, 'ON NE LÂCHE RIEN.', 60, tail=(1, 1))

def lila_run(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=980)
    garage_bg(ctx)
    kiwi(ctx, 280, 1060, 0.6, t, mood='normal', mouth_k='o', helmet=False, look=(0.7, 0))
    x = 1150 - 450 * ease(t / (d * 0.5))
    run = abs(math.sin(t * 12)) * 25 if t < d * 0.5 else 0
    strawberry(ctx, x, 960 - run, 1.0, t, mouth_k='o', wrench=False, arm=0.4)
    def scr(c, x0, y0, w, h, tt):
        mini_scene(c, x0, y0, w, h, tt); play_bar(c, x0, y0, w, h, tt)
    phone(ctx, x - 150, 830 - run, 150, 250, t, scr, tilt=-0.15)
    if t > d * 0.5: bubble(ctx, 600, 560, 820, 140, "J'AI TROUVÉ QUELQUE CHOSE !", 54, tail=(1, 1))

# ------------------------------------------------------------------ episode 12
def _spy_scene(c, x0, y0, w, h, tt, zoom=1.0, circle=0.0):
    """Mini vidéo de Banano : parking du club, Pastek fait le guet, Rico avec une pince près du vélo de Kiwan."""
    c.save(); c.rectangle(x0, y0, w, h); c.clip()
    c.rectangle(x0, y0, w, h); c.set_source(lin(0, y0, 0, y0 + h, [(0, '#8fcdf0', 1), (0.55, '#d8f0ff', 1), (0.551, '#6a6c72', 1), (1, '#4a4b50', 1)])); c.fill()
    cx, cy = x0 + w * 0.48, y0 + h * 0.6
    c.translate(cx, cy); c.scale(zoom, zoom); c.translate(-cx, -cy)
    c.rectangle(x0 - 50, y0 + h * 0.2, w * 0.3, h * 0.35); src(c, '#e9dcc5'); c.fill()
    c.save(); c.translate(x0 + w * 0.7, y0 + h * 0.67); c.scale(0.3, 0.3); bike(c, 0, 0, 1.0, 0, spin=False); c.restore()
    watermelon(c, x0 + w * 0.27, y0 + h * 0.6, 0.2, tt, mouth_k='smirk', legs=True)
    pineapple(c, x0 + w * 0.5, y0 + h * 0.6, 0.19, tt, mouth_k='smirk', arm=0.6)
    pliers(c, x0 + w * 0.575, y0 + h * 0.6, 0.28, 0.3 * (1 + math.sin(tt * 6)) / 2)
    if circle > 0:
        c.arc(x0 + w * 0.535, y0 + h * 0.58, w * 0.11, -math.pi / 2, -math.pi / 2 + 2 * math.pi * circle)
        c.set_line_width(8 / zoom); src(c, '#ff3b3b'); c.stroke()
    c.restore()
    c.select_font_face('Anton'); c.set_font_size(max(20, w * 0.07)); src(c, '#ffffff', 0.9)
    c.move_to(x0 + 20, y0 + h * 0.9); c.show_text('SAMEDI 14:32')

def proof_hook(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.15, cy=950)
    day_bg(ctx, 'night')
    ctx.set_source(rad(540, 950, 0, 700, [(0, '#ffe7a0', 0.25), (1, '#ffe7a0', 0)])); ctx.paint()
    phone(ctx, 540, 960, 560, 900, t, lambda c, x0, y0, w, h, tt: (_spy_scene(c, x0, y0, w, h, tt, 1.0 + 0.5 * ease(tt / d), ease((tt - d * 0.5) / (d * 0.3))), play_bar(c, x0, y0, w, h, tt)), tilt=0.03 * math.sin(t * 2))
    if int(t * 2) % 2 == 0:
        ctx.arc(330, 420, 22, 0, 2 * math.pi); src(ctx, '#ff2b2b'); ctx.fill()
        ctx.select_font_face('Anton'); ctx.set_font_size(50); ctx.move_to(365, 438); src(ctx, '#ffffff'); ctx.show_text('REC')

def video_scrub(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=960)
    garage_bg(ctx)
    kiwi(ctx, 250, 1080, 0.55, t, mood='normal', mouth_k='o', helmet=False, look=(0.7, -0.3))
    strawberry(ctx, 860, 1000, 0.85, t, mouth_k='o' if t > d * 0.6 else 'smile', wrench=False, arm=0.5)
    stop = t > d * 0.6
    def scr(c, x0, y0, w, h, tt):
        _spy_scene(c, x0, y0, w, h, tt if not stop else d * 0.6, 1.0, 0)
        c.rectangle(x0 + 30, y0 + h - 70, w - 60, 10); src(c, '#ffffff', 0.4); c.fill()
        p = min(tt, d * 0.6) / (d * 0.6) * 0.7
        c.rectangle(x0 + 30, y0 + h - 70, (w - 60) * p, 10); src(c, '#ff3b3b'); c.fill()
        if stop:
            for k in (-1, 1):
                rrect(c, x0 + w / 2 + k * 30 - 14, y0 + h / 2 - 50, 28, 100, 6); src(c, '#ffffff', 0.85); c.fill()
    phone(ctx, 560, 820, 380, 620, t, scr, tilt=-0.06)
    if stop: bubble(ctx, 560, 1330, 520, 120, 'STOP !', 66, tail=(1, -1))

def video_zoom(ctx, t, d, part):
    ctx.set_source_rgb(0.04, 0.04, 0.06); ctx.paint()
    z = 1.0 + 0.9 * ease(t / (d * 0.5))
    phone(ctx, 540, 960, 900, 1500, t, lambda c, x0, y0, w, h, tt: _spy_scene(c, x0, y0, w, h, tt, z, ease((tt - d * 0.55) / (d * 0.3))), tilt=0)
    k = ease((t - d * 0.3) / 0.3)
    if k > 0: tag(ctx, 300, 1400, 'PASTEK', k=k)
    k = ease((t - d * 0.65) / 0.3)
    if k > 0: tag(ctx, 760, 1400, 'RICO + PINCE', col='#ff6b5a', k=k)

def proof_coach(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=980)
    office_bg(ctx)
    melon_coach(ctx, 820, 980, 0.8, t, mouth_k='o' if t > d * 0.5 else 'sad', mood='mean' if t > d * 0.5 else 'normal', look=(-0.6, 0.3))
    kiwi(ctx, 230, 1070, 0.55, t, mood='normal', mouth_k='o' if int(t * 5) % 2 and t < d * 0.6 else 'sad', helmet=False, look=(0.6, 0))
    strawberry(ctx, 470, 1000, 0.75, t, mouth_k='smile', wrench=False, arm=0.9)
    desk(ctx, 1170)
    phone(ctx, 560, 560, 240, 380, t, lambda c, x0, y0, w, h, tt: (_spy_scene(c, x0, y0, w, h, tt, 1.6, 1.0), play_bar(c, x0, y0, w, h, tt)), tilt=0.2)

def rico_suspended(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=960)
    office_bg(ctx)
    melon_coach(ctx, 820, 990, 0.8, t, mouth_k='sad', mood='mean', look=(-0.6, 0))
    pineapple(ctx, 320, 980, 0.85, t, mouth_k='sad', mood='normal', arm=-0.2)
    desk(ctx, 1160)
    k = ease((t - d * 0.4) / 0.2)
    if k > 0:
        ctx.save(); ctx.translate(560, 720); ctx.rotate(-0.1); sc = 0.85 + 0.8 * (1 - k); ctx.scale(sc, sc)
        ctx.select_font_face('Anton'); ctx.set_font_size(130); e = te(ctx, 'SUSPENDU')
        rrect(ctx, -e.x_advance / 2 - 30, -120, e.x_advance + 60, 160, 16); ctx.set_line_width(12); src(ctx, '#e53935', k); ctx.stroke()
        ctx.move_to(-e.x_advance / 2, 10); ctx.show_text('SUSPENDU')
        ctx.set_font_size(48); e = te(ctx, 'TOUTE LA SAISON'); ctx.move_to(-e.x_advance / 2, 110); ctx.show_text('TOUTE LA SAISON')
        ctx.restore()

def banano_approach(ctx, t, d, part): banano_sorry(ctx, t, d, part, talk=False)

def banano_sorry(ctx, t, d, part, talk=True):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    club_bg(ctx, t)
    kiwi(ctx, 780, 1060, 0.6, t, mood='normal', mouth_k='o' if talk else 'sad', helmet=False, look=(-0.6, 0))
    x = 300 if talk else 120 + 180 * ease(t / (d * 0.8))
    banana(ctx, x, 960, 0.9, t, mouth_k='sad', phone=False)
    if talk and t > 0.3: bubble(ctx, 450, 600, 640, 140, 'PARDON, KIWAN.', 64, tail=(-1, 1))

def _parking(ctx, t):
    day_bg(ctx, 'night')
    ctx.rectangle(0, GY, W, H - GY); src(ctx, '#2a2b30'); ctx.fill()
    for i in range(5):
        ctx.move_to(60 + i * 240, GY + 40); ctx.line_to(20 + i * 260, H); ctx.set_line_width(10); src(ctx, '#e8e8e8', 0.5); ctx.stroke()
    ctx.rectangle(880, 420, 16, GY - 420); src(ctx, '#3a3c44'); ctx.fill()
    rrect(ctx, 830, 400, 110, 34, 10); src(ctx, '#55575f'); ctx.fill()
    fl = 0.85 + 0.15 * math.sin(t * 23) * math.sin(t * 7)
    ctx.set_source(rad(885, 440, 10, 700, [(0, '#ffe7a0', 0.45 * fl), (1, '#ffe7a0', 0)])); ctx.paint()

def parking_night(ctx, t, d, part, talk=False):
    cam(ctx, t, d, 1.0, 1.15, cy=980, dx=-40)
    _parking(ctx, t)
    bike(ctx, 760, GY - 70, 0.75, t, spin=False, col='#2aa05a', rusty=False)
    pineapple(ctx, 330, 980, 0.85, t, mouth_k='smirk', mood='mean', arm=0.1 * math.sin(t * 2))
    if talk and t > 0.3: bubble(ctx, 470, 580, 760, 140, "CE N'EST PAS FINI, KIWI.", 52, tail=(-1, 1))

def parking_whisper(ctx, t, d, part): parking_night(ctx, t, d, part, talk=True)



# ------------------------------------------------------------------ episode 13
def prune(ctx, x, y, s=1.0, t=0, mouth_k='smirk', legs=True):
    simple_fruit(ctx, 'plum', x, y, s, t, mouth_k=mouth_k, legs=legs)
    ctx.save(); ctx.translate(x, y - 85 * s); ctx.scale(1, 0.35)
    ctx.arc(0, 0, 115 * s, math.pi, 2 * math.pi); ctx.restore(); src(ctx, '#ffffff'); ctx.fill()
    ctx.rectangle(x - 118 * s, y - 92 * s, 236 * s, 18 * s); src(ctx, '#1e5aa8'); ctx.fill()
    for sx in (-1, 1):
        ctx.save(); ctx.translate(x + 5 * s + sx * 22 * s, y + 22 * s); ctx.scale(sx, 1)
        ctx.move_to(0, 0); ctx.curve_to(20 * s, -8 * s, 40 * s, 0, 46 * s, 14 * s); ctx.curve_to(30 * s, 8 * s, 14 * s, 10 * s, 0, 8 * s)
        ctx.close_path(); ctx.restore(); src(ctx, '#e8e8e8'); ctx.fill()

def fruit_rider(ctx, kind, x, y, s=1.0, t=0, pedal=True, col='#888', **kw):
    ctx.new_path()
    seat, head, pedals = bike(ctx, x, y, s, t, spin=pedal, rusty=False, col=col)
    bob = 4 * s * math.sin(t * 12) if pedal else 0
    bx, by = seat[0] + 30 * s, seat[1] - 120 * s + bob
    ctx.set_line_width(12 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); src(ctx, '#3a2a1e')
    for p in pedals:
        knee = ((bx + p[0]) / 2 + 40 * s, (by + 100 * s + p[1]) / 2 - 20 * s)
        ctx.move_to(bx, by + 100 * s); ctx.line_to(*knee); ctx.line_to(*p)
    ctx.stroke()
    if kind == 'prune':
        prune(ctx, bx, by, 0.5 * s, t, legs=False, **kw)
    else:
        simple_fruit(ctx, kind, bx, by, 0.5 * s, t, mouth_k=kw.get('mouth_k', 'smile'), legs=False)

def france_hook(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=1000)
    day_bg(ctx); banner(ctx, 'CHAMPIONNAT DE FRANCE', '#1e5aa8')
    for i, (k, x, c) in enumerate((('apple', 200, '#c0392b'), ('prune', 540, '#1e5aa8'), ('orange', 880, '#e67e22'))):
        fruit_rider(ctx, k, x, GY - 120, 0.55, 0, pedal=False, col=c)
    rider(ctx, 'kiwi', 540, GY + 100, 0.85, 0, pedal=False, mouth_k='o', sweat=True, look=(0, -0.2))
    tag(ctx, 540, 760, '16 ANS', k=ease((t - 0.4) / 0.25))

def france_start(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    day_bg(ctx); banner(ctx, 'CHAMPIONNAT DE FRANCE', '#1e5aa8')
    crowd(ctx, t, 1130, 9)
    fig(ctx, 200, 1000, 0.65, t)
    strawberry(ctx, 880, 1010, 0.6, t, mouth_k='smile', arm=0.8 * abs(math.sin(t * 3)))
    rider(ctx, 'kiwi', 540, GY - 60, 0.7, 0, pedal=False, mouth_k='smile', mood='mean', look=(0, -0.1))
    num_bib(ctx, 540, GY - 160, 0.8)

def france_peloton(ctx, t, d, part):
    day_bg(ctx); trees(ctx, t, 400); road_lines(ctx, t, 1100)
    for i, (k, x, y, s, c) in enumerate((('apple', 860, GY - 120, 0.5, '#c0392b'), ('lemon', 260, GY - 110, 0.5, '#2a6ad0'),
                                          ('orange', 160, GY + 40, 0.6, '#e67e22'), ('apple', 900, GY + 60, 0.6, '#8e44ad'))):
        fruit_rider(ctx, k, x + 10 * math.sin(t * 3 + i), y, s, t + i, col=c)
    fruit_rider(ctx, 'prune', 600, GY - 150, 0.55, t, col='#1e5aa8')
    rider(ctx, 'kiwi', 480, GY + 90, 0.75, t, mood='mean', mouth_k='smirk', look=(0.5, -0.2))
    for i in range(6):
        y = 700 + i * 90; off = (t * 1400 + i * 170) % 1300
        ctx.rectangle(W - off, y, 120, 6); src(ctx, '#ffffff', 0.5); ctx.fill()

def prune_intro(ctx, t, d, part):
    cam(ctx, t, d, 1.08, 1.2, cy=950)
    day_bg(ctx); trees(ctx, 0, 0)
    ctx.set_source(rad(540, 950, 0, 600, [(0, '#ffe7a0', 0.4), (1, '#ffe7a0', 0)])); ctx.paint()
    prune(ctx, 540, 960, 1.6, t, mouth_k='smirk')
    tag(ctx, 540, 560, 'PRUNE · 38 ANS', col='#ffffff', k=ease((t - 0.2) / 0.25))
    k = ease((t - d * 0.4) / 0.3)
    if k > 0:
        for i in range(3):
            x = 380 + i * 160
            ctx.arc(x, 1420, 55 * k, 0, 2 * math.pi); src(ctx, '#f1c40f'); ctx.fill()
            ctx.select_font_face('Anton'); ctx.set_font_size(60 * k); e = te(ctx, '1')
            ctx.move_to(x - e.x_advance / 2, 1442); src(ctx, '#7a5a00'); ctx.show_text('1')
        tag(ctx, 540, 1560, 'GRAND FAVORI', k=k)

def duo_10km(ctx, t, d, part):
    day_bg(ctx, 'sunset'); trees(ctx, t, 300); road_lines(ctx, t, 1200)
    km_panel(ctx, 880 - 500 * (t / d), 760, '10 KM')
    fruit_rider(ctx, 'prune', 640, GY - 60, 0.7, t, col='#1e5aa8')
    rider(ctx, 'kiwi', 300, GY + 80, 0.75, t, mood='mean', mouth_k='smirk', look=(0.6, 0))

def puncture(ctx, t, d, part):
    cam(ctx, t, d, 1.15, 1.3, cy=1050)
    day_bg(ctx, 'sunset'); road_lines(ctx, t * (1 - 0.6 * clamp01(t / d)), 900)
    shake = 8 * math.sin(t * 40) * clamp01((t - d * 0.3) / 0.2)
    rider(ctx, 'kiwi', 500 + shake, GY + 40, 0.9, t * 0.6, mood='sad', mouth_k='o', sweat=True, look=(0.4, 0.5))
    k = clamp01((t - d * 0.25) / 0.3)
    if k > 0:
        fx, fy = 500 + 150 * 0.9, GY + 40 + 70 * 0.9
        for i in range(10):
            a = -0.3 - i * 0.28; r = 40 + 120 * ((t * 2 + i * 0.1) % 1)
            ctx.arc(fx + r * math.cos(a), fy + r * math.sin(a), 10, 0, 2 * math.pi); src(ctx, '#ffffff', 0.7 * (1 - ((t * 2 + i * 0.1) % 1))); ctx.fill()
        ctx.select_font_face('Anton'); ctx.set_font_size(150 * (0.6 + 0.4 * k)); e = te(ctx, 'PSSSHT !')
        ctx.move_to(540 - e.x_advance / 2, 780); ctx.text_path('PSSSHT !')
        ctx.set_line_width(14); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, '#ffffff'); ctx.fill()
    if t > d * 0.6: tag(ctx, 540, 900, 'CREVAISON !', col='#e53935', k=ease((t - d * 0.6) / 0.25))

def wheel_change(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    day_bg(ctx, 'sunset'); road_lines(ctx, 0, 0)
    rrect(ctx, 620, 820, 420, 260, 30); src(ctx, '#f4f4f4'); ctx.fill()
    ctx.rectangle(660, 860, 160, 90); src(ctx, '#8fd3ff'); ctx.fill()
    for x in (700, 960): ctx.arc(x, 1090, 50, 0, 2 * math.pi); src(ctx, '#1a1a1a'); ctx.fill()
    rider(ctx, 'kiwi', 300, GY - 20, 0.75, 0, pedal=False, mood='mean', mouth_k='o', sweat=True, look=(0.6, 0))
    x = 900 - 380 * ease(t / (d * 0.4))
    strawberry(ctx, x, 1000, 0.75, t, mouth_k='o', arm=0.9)
    ctx.arc(x + 90, 920, 85, 0, 2 * math.pi); ctx.set_line_width(14); src(ctx, '#1a1a1a'); ctx.stroke()
    rrect(ctx, 380, 560, 320, 150, 30); src(ctx, '#111', 0.85); ctx.fill()
    big_timer(ctx, 540, 680, '%d S' % min(15, int(15 * clamp01(t / (d * 0.85)))), 120, '#ffd36b')

def chase_gap(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08, cy=1000)
    _climb_road(ctx, t, 600)
    fruit_rider(ctx, 'prune', 820, GY - 120, 0.4, t, col='#1e5aa8')
    rider(ctx, 'kiwi', 300, GY - 40, 0.8, t * 1.4, mood='mean', mouth_k='o', sweat=True, look=(0.6, -0.2))
    ctx.restore()
    rrect(ctx, 290, 560, 500, 170, 30); src(ctx, '#111', 0.85); ctx.fill()
    big_timer(ctx, 540, 700, '+30 S', 140, '#ff6b5a')

def chase_back(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=1000)
    _climb_road(ctx, t, 800)
    p = clamp01(t / d)
    fruit_rider(ctx, 'prune', 820 - 120 * p, GY - 120 + 40 * p, 0.4 + 0.2 * p, t, col='#1e5aa8')
    rider(ctx, 'kiwi', 300 + 80 * p, GY - 40, 0.8, t * 1.8, mood='mean', mouth_k='smirk', sweat=True, look=(0.6, -0.2))
    ctx.restore()
    gap = [30, 20, 10, 5][min(3, int(p * 4))]
    rrect(ctx, 290, 560, 500, 170, 30); src(ctx, '#111', 0.85); ctx.fill()
    big_timer(ctx, 540, 700, '+%d S' % gap, 140, '#7be07b' if gap <= 10 else '#ffd36b')

def france_finish(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=1000)
    day_bg(ctx, 'sunset'); banner(ctx, 'ARRIVÉE', '#1e5aa8')
    crowd(ctx, t, 1120, 9)
    x = 300 + 500 * ease(t / (d * 0.5))
    fruit_rider(ctx, 'prune', x, GY - 40, 0.75, t, col='#1e5aa8')
    x2 = 0 + 400 * ease((t - d * 0.3) / (d * 0.6))
    rider(ctx, 'kiwi', x2, GY + 40, 0.75, t, mood='sad', mouth_k='o', sweat=True, look=(0.6, 0))
    if t > d * 0.55: tag(ctx, 540, 760, '2e · +5 S', col='#ffffff', k=ease((t - d * 0.55) / 0.25))

def france_podium(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    day_bg(ctx, 'sunset'); banner(ctx, 'CHAMPIONNAT DE FRANCE', '#1e5aa8')
    crowd(ctx, t, 1420, 9)
    for x, h, n in ((540, 260, '1'), (250, 170, '2'), (830, 110, '3')):
        ctx.rectangle(x - 140, 1300 - h, 280, h + 40); src(ctx, '#f4f4f4'); ctx.fill()
        ctx.select_font_face('Anton'); ctx.set_font_size(90); e = te(ctx, n)
        ctx.move_to(x - e.x_advance / 2, 1300 - h + 105); src(ctx, '#c0392b'); ctx.show_text(n)
    prune(ctx, 540, 900, 0.7, t, mouth_k='smile')
    kiwi(ctx, 250, 880, 0.55, t, mouth_k='smile', arm=0.9, wave=1.0, look=(0, -0.2))
    simple_fruit(ctx, 'orange', 830, 1050, 0.55, t, mouth_k='smile')
    fig(ctx, 140, 1450, 0.5, t)
    strawberry(ctx, 950, 1460, 0.5, t, mouth_k='smile', arm=0.9 * abs(math.sin(t * 6)))
    if t > d * 0.5:
        drop(ctx, 168, 1365 + 20 * ((t * 0.8) % 1), 9)

def drop(ctx, x, y, r, col='#8fd3ff'):
    ctx.move_to(x, y - r * 2); ctx.curve_to(x + r, y - r, x + r, y + r * 0.8, x, y + r * 0.8)
    ctx.curve_to(x - r, y + r * 0.8, x - r, y - r, x, y - r * 2); src(ctx, col); ctx.fill()

def fig_proud(ctx, t, d, part):
    cam(ctx, t, d, 1.1, 1.22, cy=920)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#ffcf7a', 1), (1, '#b97a3a', 1)])); ctx.paint()
    fig(ctx, 400, 1000, 1.3, t)
    kiwi(ctx, 820, 1080, 0.7, t, mouth_k='smile', look=(-0.6, -0.2))
    cur = "TU N'AS PAS PERDU." if t < d * 0.45 else 'TU AS MONTRÉ QUI TU ES.'
    bubble(ctx, 520, 600, 800, 140, cur, 58, tail=(-1, 1))

def _call_screen(name, sub, col):
    def scr(c, x0, y0, w, h, tt):
        c.rectangle(x0, y0, w, h); c.set_source(lin(0, y0, 0, y0 + h, [(0, col, 1), (1, '#0d0f14', 1)])); c.fill()
        c.arc(x0 + w / 2, y0 + 230, 90, 0, 2 * math.pi); src(c, '#ffffff', 0.25); c.fill()
        c.select_font_face('Anton'); c.set_font_size(54); e = te(c, name)
        c.move_to(x0 + w / 2 - e.x_advance / 2, y0 + 400); src(c, '#ffffff'); c.show_text(name)
        c.set_font_size(34); e = te(c, sub)
        c.move_to(x0 + w / 2 - e.x_advance / 2, y0 + 450); src(c, '#ffffff', 0.7); c.show_text(sub)
        for k, (cx, cc) in enumerate(((x0 + w * 0.28, '#e53935'), (x0 + w * 0.72, '#43a047'))):
            r = 52 + (6 * math.sin(tt * 8) if k == 1 else 0)
            c.arc(cx, y0 + h - 140, r, 0, 2 * math.pi); src(c, cc); c.fill()
    return scr

def phone_ring(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=960)
    bedroom(ctx)
    phone(ctx, 540, 1000, 460, 780, t, _call_screen('NUMÉRO INCONNU', 'appel entrant…', '#2a3a5a'), tilt=0.04 * math.sin(t * 30))
    for i in range(3):
        r = 300 + i * 60 + 40 * ((t * 2) % 1)
        ctx.arc(540, 1000, r, -0.6, 0.6); ctx.set_line_width(10); src(ctx, '#ffd36b', 0.5 * (1 - (t * 2) % 1)); ctx.stroke()
        ctx.arc(540, 1000, r, math.pi - 0.6, math.pi + 0.6); ctx.stroke()

def selection_call(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    bedroom(ctx)
    jump = 60 * abs(math.sin(t * 6)) * clamp01((t - d * 0.6) / 0.2)
    kiwi(ctx, 540, 1020 - jump, 0.9, t, mouth_k='o' if t < d * 0.6 else 'smile', helmet=False, arm=0.9, wave=1.0 if t > d * 0.6 else 0, look=(0, -0.1))
    phone(ctx, 760, 900 - jump, 120, 210, t, _call_screen('', '', '#1e5aa8'), tilt=0.3)
    bubble(ctx, 540, 600, 820, 140, 'TU ES RETENU !', 70, tail=(0.6, 1))
    if t > d * 0.6:
        tag(ctx, 540, 1500, 'MONDIAUX DE MANGOVILLE', k=ease((t - d * 0.6) / 0.25))
        for i in range(18):
            rnd = random.Random(i); p = (t * 0.7 + rnd.random()) % 1
            ctx.rectangle(rnd.uniform(60, 1020), 420 + p * 800, 14, 22)
            src(ctx, ['#e53935', '#fdd835', '#1e88e5', '#43a047'][i % 4], (1 - p)); ctx.fill()



# ------------------------------------------------------------------ episode 14
def coco(ctx, x, y, s=1.0, t=0, mouth_k='flat', mood='mean', arms='crossed', legs=True, look=(0.2, 0)):
    ctx.new_path()
    if legs:
        limbs(ctx, x, y + 70 * s, s * 1.05, '#3a2414', 0, 0, True, t)
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.97)
    ctx.arc(0, 0, 140 * s, 0, 2 * math.pi); ctx.restore()
    ctx.set_source(rad(x - 45 * s, y - 55 * s, 10 * s, 190 * s, [(0, '#9a6a3e', 1), (1, '#4a2c14', 1)])); ctx.fill()
    rnd = random.Random(14)
    ctx.set_line_width(3.2 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(110):
        a = rnd.uniform(0, 2 * math.pi); r0 = rnd.uniform(60, 138) * s; L = rnd.uniform(14, 30) * s
        px, py = x + r0 * math.cos(a), y + r0 * math.sin(a)
        da = a + rnd.uniform(-0.9, 0.9)
        ctx.move_to(px, py); ctx.line_to(px + L * math.cos(da), py + L * math.sin(da))
        src(ctx, '#2e1a0a' if i % 2 else '#b38050', 0.75); ctx.stroke()
    for dx, dy in ((-28, -105), (28, -105), (0, -80)):
        ctx.arc(x + dx * s, y + dy * s, 11 * s, 0, 2 * math.pi); src(ctx, '#20120a'); ctx.fill()
    for k, c in enumerate(('#1e88e5', '#e53935', '#111111', '#fdd835', '#43a047')):
        ctx.save(); ctx.translate(x, y); ctx.arc(0, 0, 141 * s, 0, 2 * math.pi); ctx.restore(); ctx.save(); ctx.clip()
        ctx.rectangle(x - 150 * s, y + 62 * s + k * 13 * s, 300 * s, 13 * s); src(ctx, c); ctx.fill(); ctx.restore()
    eyes(ctx, x + 5 * s, y - 25 * s, 24 * s, look, '#3a2a1a', mood=mood)
    if mouth_k == 'flat':
        ctx.move_to(x - 25 * s, y + 32 * s); ctx.line_to(x + 35 * s, y + 32 * s)
        ctx.set_line_width(7 * s); src(ctx, '#20120a'); ctx.stroke()
    else:
        mouth(ctx, x + 5 * s, y + 32 * s, 50 * s, mouth_k)
    if arms == 'crossed':
        ctx.set_line_width(14 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); src(ctx, '#3a2414')
        ctx.move_to(x - 120 * s, y + 40 * s); ctx.curve_to(x - 60 * s, y + 70 * s, x + 20 * s, y + 70 * s, x + 70 * s, y + 45 * s); ctx.stroke()
        ctx.move_to(x + 120 * s, y + 40 * s); ctx.curve_to(x + 60 * s, y + 58 * s, x - 20 * s, y + 58 * s, x - 70 * s, y + 52 * s); ctx.stroke()

def coco_rider(ctx, x, y, s=1.0, t=0, pedal=True, **kw):
    ctx.new_path()
    seat, head, pedals = bike(ctx, x, y, s, t, spin=pedal, rusty=False, col='#6b3e1e')
    bob = 4 * s * math.sin(t * 12) if pedal else 0
    bx, by = seat[0] + 30 * s, seat[1] - 120 * s + bob
    ctx.set_line_width(12 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); src(ctx, '#3a2414')
    for p in pedals:
        knee = ((bx + p[0]) / 2 + 40 * s, (by + 100 * s + p[1]) / 2 - 20 * s)
        ctx.move_to(bx, by + 100 * s); ctx.line_to(*knee); ctx.line_to(*p)
    ctx.move_to(bx + 60 * s, by + 20 * s); ctx.line_to(head[0] + 50 * s, head[1] - 20 * s)
    ctx.stroke()
    coco(ctx, bx, by, 0.5 * s, t, arms=None, legs=False, **kw)

def camp_bg(ctx):
    day_bg(ctx)
    ctx.rectangle(80, 640, 920, 420); src(ctx, '#e9e4da'); ctx.fill()
    ctx.rectangle(80, 640, 920, 60); src(ctx, '#1e5aa8'); ctx.fill()
    for i in range(4):
        ctx.rectangle(150 + i * 220, 760, 130, 150); src(ctx, '#8fd3ff'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(44); txt = 'CENTRE NATIONAL'
    e = te(ctx, txt); ctx.move_to(540 - e.x_advance / 2, 688); src(ctx, '#ffffff'); ctx.show_text(txt)

def coco_hook(ctx, t, d, part):
    cam(ctx, t, d, 1.15, 1.0, cy=950)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#2a1a10', 1), (1, '#0d0806', 1)])); ctx.paint()
    for i in range(9):
        for j in range(7):
            ox = 70 if i % 2 else 0
            rrect(ctx, j * 170 - 60 + ox, 380 + i * 95, 160, 85, 8); src(ctx, '#5a3a2a', 0.55); ctx.fill()
    ctx.set_source(rad(540, 980, 0, 620, [(0, '#ffe7a0', 0.35), (1, '#ffe7a0', 0)])); ctx.paint()
    coco(ctx, 540, 960, 2.0, t)
    tag(ctx, 540, 1530, 'LE MUR', col='#ffffff', k=ease((t - 0.3) / 0.25))
    k = ease((t - d * 0.3) / 0.3)
    for i in range(2):
        if k > 0:
            ctx.arc(420 + i * 240, 1680, 60 * k, 0, 2 * math.pi); src(ctx, '#f1c40f'); ctx.fill()
            ctx.arc(420 + i * 240, 1680, 40 * k, 0, 2 * math.pi); src(ctx, '#e0a800'); ctx.fill()

def stage_arrive(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    camp_bg(ctx); banner(ctx, 'STAGE ÉQUIPE NATIONALE', '#1e5aa8')
    x = 100 + 380 * ease(t / (d * 0.7))
    kiwi(ctx, x, 1000, 0.75, t, mouth_k='o', look=(0.5, -0.2), sweat=True)
    rrect(ctx, x - 130, 1060, 90, 110, 16); src(ctx, '#1e5aa8'); ctx.fill()
    fig(ctx, 860, 1020, 0.55, t)

def stage_riders(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=1000)
    camp_bg(ctx)
    for k, x, c in (('apple', 170, '#c0392b'), ('orange', 900, '#e67e22'), ('lemon', 330, '#2a6ad0'), ('plum', 750, '#8e44ad')):
        simple_fruit(ctx, k, x, 1050, 0.5, t, mouth_k='smile')
    a = ease((t - d * 0.4) / 0.35)
    ctx.set_source(rad(540, 960, 0, 360, [(0, '#ffd36b', 0.45 * a), (1, '#ffd36b', 0)])); ctx.paint()
    coco(ctx, 540, 960, 0.85, t)
    if a > 0: tag(ctx, 540, 560, 'COCO', k=a)
    kiwi(ctx, 200, 1460, 0.6, t, mouth_k='o', look=(0.6, -0.4))

def coco_intro(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.18, cy=950)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#2bb5c8', 1), (0.62, '#9fe6e0', 1), (0.62, '#f4dca0', 1), (1, '#e6c27a', 1)])); ctx.paint()
    for x, h in ((160, 520), (920, 600)):
        ctx.move_to(x, 1190); ctx.curve_to(x + 30, 1000, x + 10, 800, x + 40, 1190 - h); ctx.set_line_width(26); src(ctx, '#7a5530'); ctx.stroke()
        for a in range(5):
            ang = -math.pi / 2 + (a - 2) * 0.6
            ctx.move_to(x + 40, 1190 - h); ctx.curve_to(x + 40 + 110 * math.cos(ang), 1190 - h + 60 * math.sin(ang) - 40,
                                                         x + 40 + 180 * math.cos(ang), 1190 - h + 120 * math.sin(ang) + 60,
                                                         x + 40 + 200 * math.cos(ang), 1190 - h + 160 + 80 * math.sin(ang))
            ctx.set_line_width(22); src(ctx, '#2e8b3a'); ctx.stroke()
    coco(ctx, 540, 1000, 1.4, t)
    tag(ctx, 540, 660, 'ÎLES COCO', col='#ffffff', k=ease((t - 0.2) / 0.25))
    k = ease((t - d * 0.45) / 0.3)
    if k > 0: tag(ctx, 540, 1520, '2 × CHAMPION DU MONDE', k=k)

def coco_meet(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    camp_bg(ctx)
    coco(ctx, 760, 960, 0.95, t, look=(-0.5, 0.2))
    x = 160 + 140 * ease(t / (d * 0.5))
    kiwi(ctx, x, 1040, 0.7, t, mouth_k='smile', arm=0.6, look=(0.6, -0.3))
    if t > d * 0.3: bubble(ctx, 380, 620, 640, 130, 'SALUT, MOI C\'EST KIWAN !', 50, tail=(-0.4, 1))

def coco_cold(ctx, t, d, part, mock=False):
    cam(ctx, t, d, 1.05, 1.2, cy=900)
    camp_bg(ctx)
    ctx.rectangle(0, 0, W, H); src(ctx, '#000000', 0.25); ctx.fill()
    coco(ctx, 700, 900, 1.25, t, mouth_k='smirk' if (mock or t > d * 0.6) else 'flat', look=(-0.6, 0.5))
    kiwi(ctx, 240, 1150, 0.6, t, mood='sad' if mock else 'normal', mouth_k='sad' if mock else 'o', arm=0.0 if mock else 0.6, look=(0.6, -0.5),
         tear=((t * 0.8) % 1) if mock and t > d * 0.5 else 0.0)
    if mock and t > d * 0.1: bubble(ctx, 600, 460, 860, 140, 'LA PETITE BOULE DE POILS.', 56, tail=(0.1, 1))

def coco_mock(ctx, t, d, part): coco_cold(ctx, t, d, part, mock=True)

def coco_pace(ctx, t, d, part):
    day_bg(ctx); trees(ctx, t, 520); road_lines(ctx, t, 1300)
    for i, (k, x, y, c) in enumerate((('apple', 200, GY - 120, '#c0392b'), ('orange', 880, GY - 110, '#e67e22'))):
        fruit_rider(ctx, k, x + 8 * math.sin(t * 3 + i), y, 0.5, t + i, col=c)
    coco_rider(ctx, 700, GY + 40, 0.8, t * 1.4)
    rider(ctx, 'kiwi', 320, GY + 80, 0.72, t * 1.4, mood='mean', mouth_k='o', sweat=True, look=(0.6, -0.1))
    for i in range(6):
        y = 700 + i * 90; off = (t * 1700 + i * 170) % 1300
        ctx.rectangle(W - off, y, 120, 6); src(ctx, '#ffffff', 0.5); ctx.fill()

def coco_climb(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08, cy=1000)
    p = clamp01(t / d)
    _climb_road(ctx, t, 500)
    coco_rider(ctx, 720 + 120 * p, GY - 120 - 30 * p, 0.6 - 0.2 * p, t * 1.3)
    rider(ctx, 'kiwi', 300, GY - 40, 0.8, t * 1.1, mood='sad', mouth_k='o', sweat=True, look=(0.6, -0.2))
    ctx.restore()
    gap = [10, 30, 60][min(2, int(p * 3))]
    rrect(ctx, 290, 560, 500, 170, 30); src(ctx, '#111', 0.85); ctx.fill()
    big_timer(ctx, 540, 700, '+%d S' % gap, 140, '#ff6b5a')

def coco_summit(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    day_bg(ctx)
    ctx.move_to(0, GY); ctx.line_to(540, GY - 200); ctx.line_to(W, GY); ctx.close_path(); src(ctx, '#4b8a43'); ctx.fill()
    rrect(ctx, 760, 760, 220, 90, 10); src(ctx, '#ffffff'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(46); ctx.move_to(780, 822); src(ctx, '#e53935'); ctx.show_text('SOMMET')
    coco(ctx, 420, 900, 0.85, t, look=(0.6, 0.4))
    k = ease((t - d * 0.35) / 0.3)
    if k > 0:
        rrect(ctx, 290, 420, 500, 170, 30); src(ctx, '#111', 0.85 * k); ctx.fill()
        big_timer(ctx, 540, 560, '+2 MIN', 140, '#ff6b5a')
    x = 1200 - 330 * ease((t - d * 0.4) / (d * 0.5))
    rider(ctx, 'kiwi', x, GY + 120, 0.7, t * 0.7, mood='sad', mouth_k='o', sweat=True, look=(-0.6, -0.2))

def _fig_screen(c, x0, y0, w, h, tt):
    c.rectangle(x0, y0, w, h); c.set_source(lin(0, y0, 0, y0 + h, [(0, '#7a4a8a', 1), (1, '#2a1830', 1)])); c.fill()
    c.select_font_face('Anton'); c.set_font_size(34); txt = 'PAPI FIGUE'; e = te(c, txt)
    c.move_to(x0 + w / 2 - e.x_advance / 2, y0 + 80); src(c, '#ffffff'); c.show_text(txt)

def kiwan_call(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=1000)
    bedroom(ctx)
    kiwi(ctx, 540, 1040, 0.9, t, helmet=False, mood='sad', mouth_k='sad', look=(0.4, 0.2), arm=0.7)
    phone(ctx, 720, 880, 110, 200, t, _fig_screen, tilt=0.2)
    if t > d * 0.35: bubble(ctx, 540, 580, 760, 140, 'IL EST TROP FORT…', 62, tail=(0.1, 1))

def fig_call(ctx, t, d, part):
    cam(ctx, t, d, 1.1, 1.22, cy=920)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#ffcf7a', 1), (1, '#b97a3a', 1)])); ctx.paint()
    fig(ctx, 540, 1060, 1.35, t)
    phone(ctx, 800, 1000, 100, 180, t, None, tilt=-0.2)
    cur = 'UN MUR, ÇA S\'ESCALADE.' if t < d * 0.6 else 'UNE PIERRE À LA FOIS.'
    bubble(ctx, 540, 560, 800, 140, cur, 58, tail=(-0.2, 1))

def _board(ctx, t, name_k, name):
    ctx.set_source(lin(0, 0, 0, H, [(0, '#2a3346', 1), (1, '#151a24', 1)])); ctx.paint()
    rrect(ctx, 140, 500, 800, 560, 24); src(ctx, '#f4f4f4'); ctx.fill()
    ctx.rectangle(140, 500, 800, 90); src(ctx, '#1e5aa8'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(52); txt = 'ÉQUIPE · MONDIAUX'
    e = te(ctx, txt); ctx.move_to(540 - e.x_advance / 2, 565); src(ctx, '#ffffff'); ctx.show_text(txt)
    ctx.set_font_size(56); ctx.move_to(200, 690); src(ctx, '#111'); ctx.show_text('CAPITAINE :')
    if name_k > 0:
        ctx.set_font_size(120 * name_k); e = te(ctx, name)
        ctx.move_to(540 - e.x_advance / 2, 880); src(ctx, '#e53935'); ctx.show_text(name)
    else:
        ctx.set_font_size(120); e = te(ctx, '?'); ctx.move_to(540 - e.x_advance / 2, 880); src(ctx, '#999'); ctx.show_text('?')
    ctx.set_font_size(40); src(ctx, '#555')
    for i, n in enumerate(('KIWAN', '…')):
        ctx.move_to(200, 980 + i * 50); ctx.show_text('· ' + n)

def briefing(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=700)
    _board(ctx, t, 0, '')
    melon_coach(ctx, 230, 1250, 0.7, t, mouth_k='smile', arm=0.6)
    kiwi(ctx, 800, 1320, 0.6, t, helmet=False, mouth_k='o', look=(-0.4, -0.6))

def captain_reveal(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.15, cy=700)
    k = ease((t - d * 0.45) / 0.2)
    _board(ctx, t, k, 'RICO')
    if k > 0:
        ctx.set_source(rad(540, 1350, 0, 500, [(0, '#e53935', 0.35 * k), (1, '#e53935', 0)])); ctx.paint()
        ctx.push_group(); pineapple(ctx, 300, 1330, 0.75, t, mouth_k='smirk'); ctx.pop_group_to_source(); ctx.paint_with_alpha(k)
    shake = 10 * math.sin(t * 40) * k
    kiwi(ctx, 790 + shake, 1350, 0.65, t, helmet=False, mood='sad' if k > 0 else 'normal', mouth_k='o', sweat=k > 0, look=(-0.6, -0.4))


# ------------------------------------------------------------------ episode 15
def armband(ctx, x, y, s=1.0):
    rrect(ctx, x - 42 * s, y - 16 * s, 84 * s, 32 * s, 8 * s); src(ctx, '#1e5aa8'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(26 * s); e = te(ctx, 'C')
    ctx.move_to(x - e.x_advance / 2, y + 10 * s); src(ctx, '#ffffff'); ctx.show_text('C')

def capt_hook(ctx, t, d, part):
    cam(ctx, t, d, 1.12, 1.0, cy=960)
    ctx.set_source(lin(0, 0, W, 0, [(0, '#5a0f12', 1), (0.5, '#1a0a14', 1), (1, '#0f2a5a', 1)])); ctx.paint()
    pineapple(ctx, 300, 1000, 1.0, t, mouth_k='smirk', mood='mean', arm=0.15)
    armband(ctx, 210, 1090, 1.3)
    kiwi(ctx, 800, 1060, 0.85, t, helmet=False, mood='mean', mouth_k='sad', look=(-0.7, 0))
    k = ease((t - 0.2) / 0.3)
    fl = 0.6 + 0.4 * abs(math.sin(t * 17))
    ctx.move_to(560, 620); ctx.line_to(500, 860); ctx.line_to(580, 880); ctx.line_to(510, 1160)
    ctx.set_line_width(14); src(ctx, '#ffd36b', k * fl); ctx.stroke()
    tag(ctx, 540, 1560, 'CAPITAINE', col='#ffffff', k=ease((t - d * 0.4) / 0.25))

def team_table(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=980)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#cfe3f0', 1), (1, '#8fb3c8', 1)])); ctx.paint()
    ctx.rectangle(0, GY, W, H); src(ctx, '#6d8ea3'); ctx.fill()
    pineapple(ctx, 210, 960, 0.6, t, mouth_k='flat' if False else 'sad', mood='mean', legs=False)
    kiwi(ctx, 870, 1010, 0.5, t, helmet=False, mood='mean', mouth_k='sad', look=(-0.7, 0), legs=False)
    rrect(ctx, 60, 1080, 960, 60, 12); src(ctx, '#f4f4f4'); ctx.fill()
    ctx.rectangle(110, 1140, 30, 300); ctx.rectangle(940, 1140, 30, 300); src(ctx, '#b0b8c0'); ctx.fill()
    for x in (250, 830):
        ctx.arc(x, 1075, 50, math.pi, 2 * math.pi); src(ctx, '#ffffff'); ctx.fill()
    rnd = random.Random(15)
    for i in range(26):
        x, y = rnd.uniform(0, W), (rnd.uniform(0, H) + t * 60) % H
        r = rnd.uniform(6, 16); src(ctx, '#ffffff', 0.7)
        for a in range(3):
            an = a * math.pi / 3
            ctx.move_to(x - r * math.cos(an), y - r * math.sin(an)); ctx.line_to(x + r * math.cos(an), y + r * math.sin(an))
        ctx.set_line_width(3); ctx.stroke()
    tag(ctx, 540, 690, 'AMBIANCE GLACIALE', col='#8fd3ff', k=ease((t - 0.3) / 0.25))

def rico_orders(ctx, t, d, part):
    day_bg(ctx); trees(ctx, t, 520); road_lines(ctx, t, 1300)
    rider(ctx, 'rico', 700, GY + 40, 0.8, t * 1.4, mouth_k='laugh', mood='mean')
    rider(ctx, 'kiwi', 300, GY + 80, 0.72, t * 1.4, mood='mean', mouth_k='sad', sweat=True, look=(0.6, -0.1))
    cur = 'KIWAN, DEVANT !' if t < d * 0.5 else 'KIWAN, DERRIÈRE !'
    if t > 0.2: bubble(ctx, 620, 660, 680, 140, cur, 60, tail=(0.4, 1))

def balcony_bg(ctx, t):
    day_bg(ctx, 'night')
    for i in range(6):
        ctx.rectangle(60 + i * 170, 1000 - (i % 3) * 120, 130, 400); src(ctx, '#1a1f36'); ctx.fill()
        for j in range(4):
            if (i + j) % 3: ctx.rectangle(80 + i * 170, 1030 - (i % 3) * 120 + j * 70, 30, 30); src(ctx, '#ffe7a0', 0.6); ctx.fill()
    ctx.rectangle(0, 1300, W, H); src(ctx, '#2a2238'); ctx.fill()
    ctx.rectangle(0, 1180, W, 16); src(ctx, '#9a9ab0'); ctx.fill()
    for i in range(12):
        ctx.rectangle(20 + i * 92, 1196, 10, 110); src(ctx, '#9a9ab0'); ctx.fill()

def balcony_night(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=1000)
    balcony_bg(ctx, t)
    x = 1200 - 450 * ease(t / (d * 0.6))
    kiwi(ctx, x, 1090, 0.7, t, helmet=False, mood='sad', mouth_k='sad', look=(-0.4, -0.5))
    tag(ctx, 540, 680, 'HÔTEL · 2 H DU MATIN', col='#ffffff', k=ease((t - 0.2) / 0.25))

def rico_balcony(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.18, cy=980)
    balcony_bg(ctx, t)
    pineapple(ctx, 330, 1020, 0.85, t, mouth_k='sad', mood='sad', glasses=False, arm=0.05)
    kiwi(ctx, 820, 1100, 0.62, t, helmet=False, mouth_k='o', look=(-0.7, -0.2))
    k = ease((t - d * 0.4) / 0.3)
    if k > 0:
        for sx in (-1, 1):
            rrect(ctx, 560 + sx * 40 - 35, 1250, 70, 40, 16); src(ctx, '#2a5a8a', k); ctx.fill()

def rico_confess(ctx, t, d, part):
    cam(ctx, t, d, 1.1, 1.22, cy=930)
    balcony_bg(ctx, t)
    ctx.set_source(rad(540, 950, 0, 600, [(0, '#8fa8ff', 0.25), (1, '#8fa8ff', 0)])); ctx.paint()
    pineapple(ctx, 540, 1020, 1.2, t, mouth_k='sad', mood='sad', glasses=False, arm=0.1)
    cur = 'JE TE DOIS LA VÉRITÉ.' if t < d * 0.45 else "J'ÉTAIS JALOUX DE TOI."
    if t > 0.2: bubble(ctx, 540, 700, 800, 140, cur, 58, tail=(-0.1, 1))

def flash_crown(ctx, t, d, part, words=False):
    cam(ctx, t, d, 1.05, 1.15, cy=980)
    school_bg(ctx)
    bob = abs(math.sin(t * 9)) * 18
    simple_fruit(ctx, 'apple', 220, 1000 - bob, 0.6, t, 'laugh')
    simple_fruit(ctx, 'orange', 860, 1010 - abs(math.sin(t * 9 + 1)) * 18, 0.6, t, 'laugh')
    simple_fruit(ctx, 'plum', 700, 1060 - bob, 0.45, t, 'laugh')
    pineapple(ctx, 470, 1130, 0.5, t, mouth_k='sad', mood='sad', glasses=False)
    for i in range(3):
        ctx.arc(420 + i * 50, 880 - 40 * ((t + i * 0.3) % 1), 10, 0, 2 * math.pi); src(ctx, '#8fd3ff', 0.8); ctx.fill()
    if words:
        if t > 0.3: bubble(ctx, 360, 690, 620, 130, 'TÊTE-DE-PLUMEAU !', 58, tail=(0.3, 1))
    else:
        if t > 0.4: bubble(ctx, 380, 690, 560, 130, 'T\'AS VU SA TOUFFE ?', 54, tail=(0.3, 1))
    sepia(ctx); flash_tag(ctx, 'FLASHBACK · RICO, 8 ANS')

def flash_crown_b(ctx, t, d, part): flash_crown(ctx, t, d, part, words=True)

def rico_sorry(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.15, cy=960)
    balcony_bg(ctx, t)
    pineapple(ctx, 360, 1030, 0.95, t, mouth_k='sad', mood='sad', glasses=False, arm=0.5)
    kiwi(ctx, 820, 1100, 0.62, t, helmet=False, mouth_k='o', look=(-0.7, -0.3))
    if t > 0.2: bubble(ctx, 470, 700, 700, 140, 'PARDON, KIWAN.', 64, tail=(-0.6, 1))

def kiwi_hesitate(ctx, t, d, part):
    cam(ctx, t, d, 1.08, 1.2, cy=960)
    balcony_bg(ctx, t)
    ctx.rectangle(0, 0, W, H); src(ctx, '#000000', 0.35); ctx.fill()
    kiwi(ctx, 540, 1100, 1.0, t, helmet=False, mood='sad', mouth_k='sad', look=(0, -0.6))
    items = [('LE CÂBLE…', 280, 680), ('LES RIRES…', 800, 790), ('LES COMMENTAIRES…', 540, 900)]
    for i, (txt, x, y) in enumerate(items):
        k = ease((t - 0.3 - i * d * 0.22) / 0.25)
        if k > 0:
            ctx.select_font_face('Anton'); ctx.set_font_size(58); e = te(ctx, txt)
            rrect(ctx, x - e.x_advance / 2 - 24, y - 60, e.x_advance + 48, 86, 30); src(ctx, '#ffffff', 0.85 * k); ctx.fill()
            ctx.move_to(x - e.x_advance / 2, y); src(ctx, '#333', k); ctx.show_text(txt)

def rico_handshake(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.16, cy=950)
    balcony_bg(ctx, t)
    ctx.set_source(rad(540, 940, 0, 500, [(0, '#ffd36b', 0.35), (1, '#ffd36b', 0)])); ctx.paint()
    pineapple(ctx, 300, 1020, 0.85, t, mouth_k='smile', mood='normal', glasses=False, arm=0.6)
    kiwi(ctx, 790, 1080, 0.7, t, helmet=False, mouth_k='smile', look=(-0.6, -0.2), arm=0.6)
    k = ease((t - d * 0.3) / 0.25)
    if k > 0:
        ctx.arc(545, 960, 34, 0, 2 * math.pi); src(ctx, '#6a4a2a', k); ctx.fill()
        for i in range(8):
            an = i * math.pi / 4 + t
            ctx.move_to(545 + 60 * math.cos(an), 960 + 60 * math.sin(an)); ctx.line_to(545 + 100 * math.cos(an), 960 + 100 * math.sin(an))
        ctx.set_line_width(6); src(ctx, '#ffd36b', k); ctx.stroke()
    if t > d * 0.5: bubble(ctx, 560, 700, 820, 140, 'ON REPART DE ZÉRO.', 60, tail=(0.3, 1))

def gravel_slip(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.15, cy=1050)
    day_bg(ctx)
    ctx.rectangle(0, GY - 40, W, H); src(ctx, '#55565c'); ctx.fill()
    rnd = random.Random(7)
    for i in range(90):
        x = (rnd.uniform(300, 900) - t * 300) % W
        ctx.arc(x, rnd.uniform(GY + 20, GY + 200), rnd.uniform(4, 10), 0, 2 * math.pi); src(ctx, '#b8a88a'); ctx.fill()
    k = ease((t - d * 0.4) / 0.3)
    ctx.save(); ctx.translate(540, GY + 60); ctx.rotate(0.6 * k); ctx.translate(-540, -(GY + 60))
    rider(ctx, 'kiwi', 540, GY + 60, 0.85, t * 2, mouth_k='o', sweat=k > 0, look=(0.6, 0.2))
    ctx.restore()
    if k > 0.3:
        ctx.select_font_face('Anton'); ctx.set_font_size(150); e = te(ctx, 'SCRIIII !')
        ctx.move_to(540 - e.x_advance / 2, 800); ctx.text_path('SCRIIII !')
        ctx.set_line_width(14); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, '#ff5a3a'); ctx.fill()

def kiwi_down(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.2, cy=1100)
    day_bg(ctx)
    ctx.rectangle(0, GY - 40, W, H); src(ctx, '#55565c'); ctx.fill()
    ctx.save(); ctx.translate(760, GY + 60); ctx.rotate(1.4); bike(ctx, 0, 0, 0.55, t, spin=False); ctx.restore()
    ctx.save(); ctx.translate(380, GY + 120); ctx.rotate(1.2)
    kiwi(ctx, 0, 0, 0.65, t, mouth_k='o', blink=True, legs=False); ctx.restore()
    ctx.set_source(rad(540, 1100, 200, 1000, [(0, '#000000', 0), (1, '#000000', 0.6 * clamp01(t / d))])); ctx.paint()
    if t > d * 0.4:
        bubble(ctx, 600, 740, 560, 130, 'KIWAN ?!', 64, tail=(-0.5, 1))

# ------------------------------------------------------------------ episode 16
def hosp_bg(ctx, night=False, door=0.0):
    ctx.set_source(lin(0, 0, 0, GY, [(0, '#d8ecef', 1), (1, '#aacbd0', 1)])); ctx.paint()
    rrect(ctx, 660, 380, 300, 360, 10); src(ctx, '#0a1432' if night else '#8fc4ea'); ctx.fill()
    if night:
        ctx.arc(800, 480, 40, 0, 2 * math.pi); src(ctx, '#eef2ff'); ctx.fill()
    ctx.rectangle(660, 380, 300, 360); ctx.set_line_width(16); src(ctx, '#f4f4f4'); ctx.stroke()
    ctx.rectangle(804, 380, 12, 360); ctx.fill()
    # door on the left
    rrect(ctx, 60, 520, 300, 660, 6); src(ctx, '#ffe9b0' if door > 0 else '#8aa4a8'); ctx.fill()
    if door < 1:
        ctx.save(); ctx.rectangle(60, 520, 300, 660); ctx.clip()
        ctx.rectangle(60, 520, 300 * (1 - 0.8 * door), 660); src(ctx, '#7d9ca1'); ctx.fill()
        ctx.rectangle(90, 580, 60, 180); src(ctx, '#cfe6ea'); ctx.fill()
        ctx.restore()
    # red cross sign
    rrect(ctx, 430, 420, 150, 150, 16); src(ctx, '#ffffff'); ctx.fill()
    ctx.rectangle(485, 440, 40, 110); ctx.rectangle(450, 475, 110, 40); src(ctx, '#e53935'); ctx.fill()
    ctx.rectangle(0, GY, W, H - GY); src(ctx, '#8fa9ae'); ctx.fill()
    for i in range(0, W, 180):
        ctx.rectangle(i, GY, 3, H - GY); src(ctx, '#000000', 0.08); ctx.fill()
    if night:
        ctx.rectangle(0, 0, W, H); src(ctx, '#0a0f2a', 0.55); ctx.fill()

def sling(ctx, x, y, s):
    ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(1, 1.12)
    ctx.arc(0, 0, 128 * s, 0.5 * math.pi, 1.2 * math.pi); ctx.restore()
    ctx.set_line_width(26 * s); src(ctx, '#f7f7f7'); ctx.stroke()
    rrect(ctx, x - 215 * s, y + 20 * s, 120 * s, 70 * s, 30 * s); src(ctx, '#ffffff'); ctx.fill_preserve()
    ctx.set_line_width(4 * s); src(ctx, '#c8d2d6'); ctx.stroke()

def hosp_bed_kiwi(ctx, t, x=640, y=1150, mood='sad', mouth_k='sad', look=(0.2, 0), tear=0.0, jersey=0.0):
    rrect(ctx, x - 420, y - 330, 40, 420, 14); src(ctx, '#c8d2d6'); ctx.fill()
    ctx.rectangle(x - 400, y + 60, 24, 130); ctx.rectangle(x + 360, y + 60, 24, 130); src(ctx, '#9aa6aa'); ctx.fill()
    rrect(ctx, x - 400, y - 20, 800, 110, 20); src(ctx, '#e8eef0'); ctx.fill()
    rrect(ctx, x - 360, y - 150, 200, 110, 50); src(ctx, '#ffffff'); ctx.fill()
    kiwi(ctx, x - 170, y - 180, 0.62, t, mood=mood, mouth_k=mouth_k, helmet=False, legs=False, look=look, tear=tear)
    sling(ctx, x - 170, y - 180, 0.62)
    rrect(ctx, x - 300, y - 90, 680, 120, 44); src(ctx, '#5a9ac0'); ctx.fill()
    ctx.rectangle(x - 300, y - 90, 680, 18); src(ctx, '#ffffff', 0.6); ctx.fill()
    if jersey > 0:
        ctx.save(); ctx.translate(x + 140, y - 100); ctx.rotate(-0.08); jersey_shape(ctx, 0, 0, 0.55, jersey); ctx.restore()

def jersey_shape(ctx, x, y, s=1.0, a=1.0):
    ctx.move_to(x - 110 * s, y - 150 * s); ctx.line_to(x - 40 * s, y - 170 * s); ctx.line_to(x, y - 140 * s); ctx.line_to(x + 40 * s, y - 170 * s)
    ctx.line_to(x + 110 * s, y - 150 * s); ctx.line_to(x + 190 * s, y - 70 * s); ctx.line_to(x + 140 * s, y - 20 * s); ctx.line_to(x + 110 * s, y - 50 * s)
    ctx.line_to(x + 110 * s, y + 170 * s); ctx.line_to(x - 110 * s, y + 170 * s); ctx.line_to(x - 110 * s, y - 50 * s); ctx.line_to(x - 140 * s, y - 20 * s)
    ctx.line_to(x - 190 * s, y - 70 * s); ctx.close_path()
    ctx.save(); ctx.clip_preserve(); src(ctx, '#f4f4f4', a); ctx.fill()
    for i, c in enumerate(['#1e88e5', '#e53935', '#111111', '#fdd835', '#43a047']):
        ctx.rectangle(x - 200 * s, y - 40 * s + i * 24 * s, 400 * s, 24 * s); src(ctx, c, a); ctx.fill()
    ctx.restore()

def xray_plate(ctx, x0, y0, w, h, t, crack=0.0):
    rrect(ctx, x0 - 14, y0 - 14, w + 28, h + 28, 14); src(ctx, '#dfe8ee'); ctx.fill()
    ctx.rectangle(x0, y0, w, h); ctx.set_source(rad(x0 + w / 2, y0 + h / 2, 20, w * 0.8, [(0, '#2a3e5a', 1), (1, '#0a1220', 1)])); ctx.fill()
    cx, cy = x0 + w / 2, y0 + h * 0.62
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 1.12); ctx.arc(0, 0, w * 0.36, 0, 2 * math.pi); ctx.restore()
    ctx.set_line_width(6); src(ctx, '#9fc4e8', 0.35); ctx.stroke()
    for sd in (-1, 1):
        ctx.move_to(cx + sd * w * 0.04, cy - h * 0.22)
        ctx.curve_to(cx + sd * w * 0.15, cy - h * 0.29, cx + sd * w * 0.28, cy - h * 0.2, cx + sd * w * 0.4, cy - h * 0.26)
        ctx.set_line_width(w * 0.045); ctx.set_line_cap(cairo.LINE_CAP_ROUND); src(ctx, '#eaf4ff', 0.9); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    if crack > 0:
        px, py = cx + w * 0.2, cy - h * 0.245
        ctx.move_to(px - 6, py - 30); ctx.line_to(px + 8, py - 8); ctx.line_to(px - 8, py + 6); ctx.line_to(px + 6, py + 30)
        ctx.set_line_width(9); src(ctx, '#ff3a2a', crack); ctx.stroke()
        ctx.arc(px, py, 60 + 30 * math.sin(t * 8), 0, 2 * math.pi); ctx.set_line_width(7); src(ctx, '#ff3a2a', 0.8 * crack); ctx.stroke()

def xray_hook(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.15, cy=900)
    ctx.rectangle(0, 0, W, H); src(ctx, '#05070d'); ctx.fill()
    ctx.set_source(rad(540, 900, 0, 700, [(0, '#3a5a8a', 0.5), (1, '#3a5a8a', 0)])); ctx.paint()
    xray_plate(ctx, 190, 480, 700, 820, t, crack=ease((t - d * 0.35) / 0.2))
    k = ease((t - d * 0.38) / 0.15)
    if k > 0:
        ctx.select_font_face('Anton'); ctx.set_font_size(180); e = te(ctx, 'CRAC !')
        ctx.save(); ctx.translate(540, 1560); ctx.scale(0.6 + 0.4 * k, 0.6 + 0.4 * k)
        ctx.move_to(-e.x_advance / 2, 0); ctx.text_path('CRAC !'); ctx.set_line_width(14); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, '#ff5a3a'); ctx.fill()
        ctx.restore()

def ambulance(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08, cy=1000)
    day_bg(ctx)
    ctx.rectangle(0, GY - 30, W, H); src(ctx, '#55565c'); ctx.fill()
    road_lines(ctx, t, 900)
    x = -400 + (W + 500) * ease(t / d) * 0.8 + 200
    y = GY + 40
    for wx in (x - 180, x + 170):
        ctx.arc(wx, y + 10, 52, 0, 2 * math.pi); src(ctx, '#1a1a1a'); ctx.fill()
        ctx.arc(wx, y + 10, 22, 0, 2 * math.pi); src(ctx, '#9aa3b4'); ctx.fill()
    rrect(ctx, x - 300, y - 300, 480, 280, 24); src(ctx, '#ffffff'); ctx.fill()
    rrect(ctx, x + 160, y - 220, 170, 200, 30); src(ctx, '#ffffff'); ctx.fill()
    rrect(ctx, x + 200, y - 200, 100, 80, 14); src(ctx, '#8fc4ea'); ctx.fill()
    ctx.rectangle(x - 300, y - 130, 630, 34); src(ctx, '#e53935'); ctx.fill()
    ctx.rectangle(x - 90, y - 280, 44, 130); ctx.rectangle(x - 133, y - 237, 130, 44); ctx.fill()
    on = int(t * 6) % 2
    rrect(ctx, x - 60, y - 340, 70, 40, 12); src(ctx, '#2a7aff' if on else '#ff3a3a'); ctx.fill()
    ctx.set_source(rad(x - 25, y - 320, 0, 260, [(0, '#2a7aff' if on else '#ff3a3a', 0.45), (1, '#ffffff', 0)])); ctx.paint()
    if t > 0.2:
        ctx.select_font_face('Anton'); ctx.set_font_size(140); txt = 'PIN-PON !'; e = te(ctx, txt)
        ctx.move_to(540 - e.x_advance / 2, 620); ctx.text_path(txt); ctx.set_line_width(12); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, '#ffd36b'); ctx.fill()

def xray_doctor(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=950)
    hosp_bg(ctx)
    rrect(ctx, 600, 330, 420, 480, 10); src(ctx, '#ffffff'); ctx.fill()
    xray_plate(ctx, 625, 355, 370, 430, t, crack=ease((t - d * 0.45) / 0.2))
    simple_fruit(ctx, 'apple', 330, 1000, 0.85, t, 'o' if t < d * 0.45 else 'sad')
    rrect(ctx, 250, 1060, 160, 60, 10); src(ctx, '#ffffff'); ctx.fill()
    ctx.arc(330, 1000 + 95, 20, 0, 2 * math.pi); src(ctx, '#9aa3b4'); ctx.fill()
    kiwi(ctx, 830, 1110, 0.55, t, helmet=False, mouth_k='o', mood='sad', look=(-0.2, -0.6))
    sling(ctx, 830, 1110, 0.55)
    tag(ctx, 540, 1400, 'CLAVICULE CASSÉE', col='#ff6b5a', k=ease((t - d * 0.5) / 0.25))

def weeks_left(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=960)
    day_bg(ctx, 'night')
    ctx.set_source(rad(540, 900, 0, 700, [(0, '#ffe7a0', 0.25), (1, '#ffe7a0', 0)])); ctx.paint()
    rrect(ctx, 190, 480, 700, 860, 30); src(ctx, '#ffffff'); ctx.fill()
    rrect(ctx, 190, 480, 700, 170, 30); ctx.rectangle(190, 580, 700, 70); src(ctx, '#e53935'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(76); txt = 'MONDIAUX'; e = te(ctx, txt)
    ctx.move_to(540 - e.x_advance / 2, 600); src(ctx, '#ffffff'); ctx.show_text(txt)
    n = max(1, 6 - int(0 * t))
    ctx.set_font_size(420); txt = str(n); e = te(ctx, txt)
    pk = 1 + 0.08 * math.sin(t * 5)
    ctx.save(); ctx.translate(540, 1090); ctx.scale(pk, pk); ctx.move_to(-e.x_advance / 2, 0); src(ctx, '#111'); ctx.show_text(txt); ctx.restore()
    ctx.set_font_size(96); txt = 'SEMAINES'; e = te(ctx, txt)
    ctx.move_to(540 - e.x_advance / 2, 1260); src(ctx, '#e53935'); ctx.show_text(txt)
    tag(ctx, 540, 1480, 'MANGOVILLE', k=ease((t - d * 0.4) / 0.25))

def hosp_bed(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=1000)
    hosp_bg(ctx)
    hosp_bed_kiwi(ctx, t)
    k = ease((t - d * 0.45) / 0.25)
    if k > 0:
        ctx.save(); ctx.translate(800, 900); ctx.scale(k, k)
        ctx.arc(0, 0, 130, 0, 2 * math.pi); src(ctx, '#ffffff'); ctx.fill()
        bike(ctx, 0, 30, 0.33, t, spin=False)
        ctx.arc(0, 0, 130, 0, 2 * math.pi); ctx.set_line_width(22); src(ctx, '#e53935'); ctx.stroke()
        ctx.move_to(-92, -92); ctx.line_to(92, 92); ctx.stroke()
        ctx.restore()

def hosp_phone(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.15, cy=1000)
    hosp_bg(ctx, night=True)
    hosp_bed_kiwi(ctx, t, mood='sad', mouth_k='sad', look=(0.5, 0.3))
    rrect(ctx, 560, 990, 60, 100, 10); src(ctx, '#222'); ctx.fill()
    rrect(ctx, 566, 998, 48, 84, 6); src(ctx, '#8fd3ff'); ctx.fill()
    ctx.set_source(rad(560, 1000, 0, 360, [(0, '#8fd3ff', 0.45), (1, '#8fd3ff', 0)])); ctx.paint()

def _hosp_comments(ctx, t, d, final):
    cam(ctx, t, d, 1.0, 1.1, cy=960)
    day_bg(ctx, 'night')
    msgs = ['KIWI-POILU 🤣', 'RENTRE CHEZ TOI', 'BIEN FAIT POUR LUI', 'ADIEU LES MONDIAUX', 'LE KIWI EST FINI']
    def scr(c, x0, y0, w, h, tt):
        c.rectangle(x0, y0, w, h); src(c, '#16181d'); c.fill()
        c.select_font_face('Anton'); c.set_font_size(40); src(c, '#ffffff'); c.move_to(x0 + 30, y0 + 90); c.show_text('COMMENTAIRES')
        n = len(msgs) if final else min(4, int(tt * 2.4) + 1)
        for k in range(n):
            yy = y0 + 140 + k * 125
            last = final and k == len(msgs) - 1
            c.arc(x0 + 60, yy + 40, 30, 0, 2 * math.pi); src(c, ['#ff6b5a', '#ffb14a', '#8a6ad0', '#ffe45a', '#5cbf4a'][k]); c.fill()
            rrect(c, x0 + 110, yy, w - 140, 90, 20); src(c, '#c62828' if last else '#2a2d35'); c.fill()
            c.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(30); src(c, '#ffffff')
            c.set_font_size(27); txt = ''.join(ch for ch in msgs[k] if ord(ch) < 0x2000)
            c.move_to(x0 + 130, yy + 56); c.show_text(txt)
    phone(ctx, 540, 990, 470, 800, t, scr)

def hosp_comments(ctx, t, d, part): _hosp_comments(ctx, t, d, False)
def hosp_comments_b(ctx, t, d, part): _hosp_comments(ctx, t, d, True)

def hosp_tear(ctx, t, d, part):
    cam(ctx, t, d, 1.25, 1.4, cx=470, cy=970)
    hosp_bg(ctx, night=True)
    hosp_bed_kiwi(ctx, t, mood='sad', mouth_k='sad', look=(0, 0.3), tear=clamp01(t / d * 1.2))

def lila_hosp(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    hosp_bg(ctx, door=1.0)
    hosp_bed_kiwi(ctx, t, mood='sad', mouth_k='sad', look=(0.6, 0))
    x = 1250 - 330 * ease(t / 1.2)
    strawberry(ctx, x, 1000, 0.8, t, mouth_k='smile', arm=0.3, wrench=False)
    rrect(ctx, x - 190, 1020, 90, 110, 12); src(ctx, '#c8955a'); ctx.fill()
    ctx.rectangle(x - 190, 1020, 90, 16); src(ctx, '#a87a44'); ctx.fill()

def kiwi_quit(ctx, t, d, part):
    cam(ctx, t, d, 1.15, 1.28, cx=520, cy=960)
    hosp_bg(ctx)
    hosp_bed_kiwi(ctx, t, mood='sad', mouth_k='sad', look=(0.6, 0.1))
    strawberry(ctx, 940, 1000, 0.8, t, mouth_k='o', mood='sad', wrench=False)
    cur = "J'ARRÊTE, LILA." if t < d * 0.4 else 'JAMAIS CHAMPION…'
    if t > 0.2: bubble(ctx, 520, 700, 640, 130, cur, 56, tail=(-0.3, 1))

def lila_door(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cx=420, cy=950)
    hosp_bg(ctx, door=0.0)
    hosp_bed_kiwi(ctx, t, mood='sad', mouth_k='sad', look=(0.6, 0))
    strawberry(ctx, 940, 1000, 0.8, t, mouth_k='sad', wrench=False)
    ctx.set_source(rad(210, 850, 0, 300, [(0, '#ffe9b0', 0.2 + 0.1 * math.sin(t * 4)), (1, '#ffe9b0', 0)])); ctx.paint()

def fig_jersey(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.14, cx=300, cy=900)
    k = ease(t / 1.0)
    hosp_bg(ctx, door=k)
    if k > 0.2:
        ctx.set_source(rad(210, 850, 0, 500, [(0, '#ffe9b0', 0.5 * k), (1, '#ffe9b0', 0)])); ctx.paint()
        fig(ctx, 210, 880, 0.95, t)
        jk = ease((t - d * 0.45) / 0.3)
        if jk > 0: jersey_shape(ctx, 210, 1060, 0.45 * (0.7 + 0.3 * jk), jk)
    hosp_bed_kiwi(ctx, t, x=740, mood='normal', mouth_k='o', look=(-0.7, -0.1))
    if t < 0.9:
        ctx.select_font_face('Anton'); ctx.set_font_size(120); txt = 'TOC, TOC.'; e = te(ctx, txt)
        ctx.move_to(540 - e.x_advance / 2, 330); ctx.text_path(txt); ctx.set_line_width(10); src(ctx, '#000'); ctx.stroke_preserve(); src(ctx, '#ffd36b'); ctx.fill()

def fig_jersey_talk(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.18, cy=950)
    hosp_bg(ctx, door=1.0)
    ctx.set_source(rad(540, 950, 0, 600, [(0, '#ffd36b', 0.25), (1, '#ffd36b', 0)])); ctx.paint()
    fig(ctx, 940, 930, 0.95, t)
    hosp_bed_kiwi(ctx, t, mood='normal', mouth_k='o', look=(0.7, -0.2), jersey=ease(t / 0.6))
    if t > d * 0.35: bubble(ctx, 600, 560, 780, 140, 'TU ME DOIS UNE PROMESSE.', 52, tail=(0.6, 1))

SCENES = {k: v for k, v in globals().items() if k in (
    'hook kiwan_intro old_bike club_arrive rico_intro gang mock laugh puddle ride_start climb alone finish_mock '
    'night_sad shadow_fig teaser phone_hook banana_filming phone_montage video_title views_counter school_hall school_mock '
    'comments room_hide closet days door_knock fig_door fig_talk fig_mystery fig_photo old_photo old_photo_zoom kiwi_shock '
    'fig_sad fig_hand fig_rule dust_blow handshake mission pliers_shadow club_return rico_return climb_hold summit descent '
    'brake_fail turn crash scratched lila_intro cable_closeup lila_warn kiwi_fists '
    'alarm_5am pepin_start ten_climbs pepin_climb_a pepin_climb_b pepin_climb_c sick fig_bottle pepin_top lila_build new_bike new_bike_kiwi dossard '
    'race_hook race_start peloton_go boxed rico_sneer km2 pastek_push knee_up race_finish fig_wisdom fig_approach '
    'notif_flood parents_worry lila_find lila_talk family_talk family_hug coach_intro coach_whistle rico_office rico_deny '
    'kiwi_doubt flash_rival flash_push flash_crash flash_silence flash_podium fig_regret fig_promise '
    'record_hook rain_climb months record_app record_app_new record_climb record_climb_b record_sprint chrono_stop record_joy rico_fists '
    'regional_hook regional_start last_col kiwan_attack gap_grow solo_climb win_line rico_second podium podium_lean rico_whisper '
    'rumor_hook rumor_spread dope_wait dope_test school_cheat cpe_talk lila_run '
    'proof_hook video_scrub video_zoom proof_coach rico_suspended banano_approach banano_sorry parking_night parking_whisper '
    'france_hook france_start france_peloton prune_intro duo_10km puncture wheel_change chase_gap chase_back france_finish france_podium fig_proud phone_ring selection_call '
    'coco_hook stage_arrive stage_riders coco_intro coco_meet coco_cold coco_mock coco_pace coco_climb coco_summit kiwan_call fig_call briefing captain_reveal '
    'capt_hook team_table rico_orders balcony_night rico_balcony rico_confess flash_crown flash_crown_b rico_sorry kiwi_hesitate rico_handshake gravel_slip kiwi_down '
    'xray_hook ambulance xray_doctor weeks_left hosp_bed hosp_phone hosp_comments hosp_comments_b hosp_tear lila_hosp kiwi_quit lila_door fig_jersey fig_jersey_talk').split()}
TITLES = {1: ('LE PETIT KIWI', 'QUE TOUT LE MONDE MOQUAIT'), 2: ('KIWI-POILU', 'LA VIDÉO QUI A TOUT CHANGÉ'), 3: ('PAPI FIGUE', 'LE SECRET DU VIEUX CHAMPION'), 4: ('LE CÂBLE COUPÉ', 'CE N\'ÉTAIT PAS UN ACCIDENT'), 5: ('5 H DU MATIN', 'DIX MONTÉES DU COL'), 6: ('LA COURSE DE FRUITVILLE', 'SA PREMIÈRE COURSE'), 7: ('LES COMMENTAIRES', 'IL FAUT EN PARLER'), 8: ('LE SECRET DE PAPI FIGUE', 'QUARANTE ANS DE SILENCE'), 9: ('LE RECORD DU PÉPIN', 'DOUZE MINUTES QUARANTE'), 10: ('LE CHAMPIONNAT RÉGIONAL', 'LE DUEL CONTRE RICO'), 11: ('LA RUMEUR', 'ON L\'APPELLE LE TRICHEUR'), 12: ('DÉMASQUÉ', 'LA PREUVE DANS LA VIDÉO'), 13: ('LE CHAMPIONNAT DE FRANCE', 'FACE AUX MEILLEURS'), 14: ('COCO « LE MUR »', 'LE DOUBLE CHAMPION DU MONDE'), 15: ('LE CAPITAINE', 'LA NUIT DES AVEUX'), 16: ('LA CLAVICULE', 'SIX SEMAINES AVANT LES MONDIAUX')}
HL = {'KIWI', 'KIWI.', 'KIWAN.', 'KIWAN', 'CHAMPION', 'MONDE.', 'RICO.', 'RICO', 'BANANO', 'PASTEK.', 'BOUE.', 'DERNIER.',
      'SEUL.', 'KIWI-POILU.', 'ARC-EN-CIEL.', 'ARRÊTER.', 'TRÉSOR', '10 000', 'DÉCHETTERIE', 'RIRE.', 'TRAC.', 'FILMÉE.', 'VUE.', 'BANANO', 'FILMÉ.', 'LARMES', 'POILU,', 'POILU.', '1 000', '10 000.', '50 000.', 'LYCÉE,', 'PLEURER.', 'COMMENTAIRES', 'CHAMBRE.', 'PERSONNE.', 'PORTE.', 'CHAMPIONS.', 'RELEVÉ.', 'VIOLET,', 'TOC.', 'SECRET.', 'PODIUM.', 'ARC-EN-CIEL.', 'MONDE ?', 'CONDITION.', 'JAMAIS.', 'ABANDONNER', 'SOURIT,', 'J\'ACCEPTE.', 'SALE', 'COUP.', 'FREINS.', 'RIEN.', 'VITE.', 'RAVIN.', 'VIVANT.', 'LILA.', 'COUPÉ', 'NET.', 'ACCIDENT,', 'ARRÊTES.', 'NOM.', 'CÂBLE', 'SAMEDI', 'PEUR.', 'NOIRE.', 'RÉVEIL', 'PÉPIN,', 'CHRONO', 'MONTÉES', 'MOINS.', 'BRÛLENT', 'VENTRE', 'VOMIT', 'GOURDE.', 'JAMAIS.', 'DIXIÈME', 'FAIT !', 'SURPRISE.', 'RÉCUP.', 'AMOUR.', 'VRAI', 'DOSSARD.', 'FRUITVILLE,', 'PRÊT ?', '300', 'COUREURS.', 'PAN !', 'VITE.', 'ENFERMENT.', 'IMPOSSIBLE.', 'MUR', 'OUVERTURE !', 'PASTEK', 'POUSSE.', 'BITUME.', 'SAIGNE.', 'RELÈVE,', '31E.', 'RIRE.', 'COURSE.', 'PLACE.', 'VIDÉO', '47.', '412', 'COMMENTAIRES.', 'GENTIL.', 'PARENTS', 'ADULTES.', 'SEUL.', 'DIRE.', 'MELON,', 'MELON', 'BUREAU.', 'COACH.', 'SOURIT.', 'MENT.', 'PROUVER', 'LYCÉE.', 'POING.', 'VÉLO.', 'ROUGES.', 'PAPI', 'FIGUE', 'SILENCE.', '1986.', 'FAVORI.', 'OMBRE.', 'COUDE,', 'RAVIN.', 'CASSÉE', 'ACCIDENT.', 'TU.', 'TAIRE.', 'GAGNER.', 'RECORD', 'REGRET,', 'LARME', 'CROIT.', 'PARLER.', 'MONDE.', 'RICO.', '12', 'PLUIE,', 'LÉGER,', 'RAPIDE.', 'MOIS.', 'CHRONO.', 'RECORD.', 'FOND.', 'HURLENT.', 'SOMMET.', 'RECORD !', 'POINGS.', 'RÉGIONAL.', 'CLASSEMENT,', '22', 'JAMAIS.', 'DUEL', 'ATTAQUE !', 'VICTOIRE !', 'RAGE.', 'TRICHES.', 'RUMEUR', 'PODIUM,', '40', 'ÉPUISER.', 'JOUER.', 'TRICHEUR', 'TRICHEUR.', 'TRICHEUR »', 'DOPE.', 'NÉGATIF.', 'CPE', 'RIEN.', 'BANANO.', 'ANTIDOPAGE.', 'MENSONGE.', 'TRICHES.', 'LÂCHENT', 'VÉRITÉ', 'PINCE.', 'GUET.', 'RAVIN.', 'SUSPENDU', 'SAISON.', 'PARDON,', 'TORT.', 'FINI,', 'KIWI.', 'PREUVE', 'ADULTES,', 'SEUL.', 'PRUNE.', 'PRUNE', 'FRANCE.', 'FAVORI.', 'CREVAISON !', 'PSSSHT !', 'MONDIAUX', 'MANGOVILLE !', 'RETENU', '16', '160', '38', 'DEUXIÈME,', 'DEUXIÈME', 'VOIS !', 'INCONNU.', 'MUR', 'MUR ».', 'COCO.', 'COCO', 'POILS.', 'ENFER.', 'ENCORE.', 'AVANCE.', 'MOI.', 'ESCALADE.', 'CAPITAINE', 'CAPITAINE.', 'RICO !', 'MONDIAUX !', 'POILUE,', 'SOURIRE.', 'CLAVICULE', 'CASSÉE.', 'HÔPITAL.', 'SEMAINES.', 'ÉCHARPE.', 'FINI.', 'JOUE.', 'ARRÊTE,', 'ARC-EN-CIEL.', 'PROMESSE,', 'PROMESSE', 'PORTE.'}
FOCUS = {}
ZS = {}
