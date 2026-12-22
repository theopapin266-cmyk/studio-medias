from art import *

SEA = 1330

def wide(ctx, t, lit=False, storm=0.0, beam=None, cx=560, w=620, top=980, ship_x=None, flagless=False):
    sky(ctx, storm=storm > 0.3)
    sea(ctx, SEA, t, storm, moonx=None if storm > 0.3 else 820)
    island(ctx, cx, top, w, SEA + 40, lit=lit, beam=beam)
    if ship_x is not None:
        ship(ctx, ship_x, SEA + 120, 0.7, t)
    front_waves(ctx, SEA + 330, t, storm)
    if storm > 0.3:
        rain(ctx, t, a=0.25 + 0.2 * storm)

def cam(ctx, t, d, z0=1.0, z1=1.08, cx=W / 2, cy=H / 2, dx=0, dy=0):
    f = t / max(d, 0.01)
    z = z0 + (z1 - z0) * f
    ctx.translate(cx + dx * f, cy + dy * f)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)

# ------------------------------------------------------------------ part 1
def hook(ctx, t, d, part):
    if part == 1:
        cam(ctx, t, d, 1.0, 1.18, cy=1000)
        wide(ctx, t)
        for i, name in enumerate(('James', 'Thomas', 'Donald')):
            a = 1 - ease((t - 1.0 - i * 0.9) / 0.6)
            person(ctx, 470 + i * 70, 990, 0.12, alpha=a, **KEEPERS[name])
    elif part == 2:
        cam(ctx, t, d, 1.15, 1.0, cy=1000)
        wide(ctx, t)
        for i in range(3):
            p = (t * 0.25 + i / 3) % 1
            ctx.save()
            ctx.translate(250 + i * 300, 700 - p * 300)
            ctx.select_font_face('Anton')
            ctx.set_font_size(160)
            ctx.move_to(-40, 0); ctx.text_path('?')
            src(ctx, '#ffd36b', 0.5 * math.sin(p * math.pi))
            ctx.fill(); ctx.restore()
    else:
        cam(ctx, t, d, 1.0, 1.12, cy=1000)
        wide(ctx, t, storm=1.0)
        bolt(ctx, t, 0.6, 300)
        flash(ctx, t, [0.6, 2.8])

def ship_approach(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.05)
    wide(ctx, t, cx=860, w=380, top=1150, ship_x=-200 + 520 * ease(t / d * 1.1))

def keepers(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.0)
    wall(ctx, '#1f2633', 1560)
    window(ctx, 380, 260, 320, 380, t, storm=False)
    names = ('James', 'Thomas', 'Donald')
    for i, n in enumerate(names):
        x = 210 + i * 330
        k = ease((t - 0.2 - i * 0.55) / 0.35)
        person(ctx, x, 2060 + (1 - k) * 300, 0.9, eyes='open', **KEEPERS[n])
        if k > 0:
            ctx.select_font_face('Anton'); ctx.set_font_size(58)
            ext = te(ctx, n.upper())
            rrect(ctx, x - ext.width / 2 - 24, 1000, ext.width + 48, 90, 45)
            src(ctx, '#ffd36b', k); ctx.fill()
            ctx.move_to(x - ext.width / 2 - ext.x_bearing, 1070)
            src(ctx, '#111111', k); ctx.show_text(n.upper())

def no_flag(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=700)
    sky(ctx)
    base, h = 2300, 1500
    lighthouse(ctx, 540, base, h, lit=False, flag=True)
    px = 540 + h * 0.15 * 0.75
    y0 = base - h - h * 0.35
    ctx.move_to(px + 4, y0 + 10)
    for k in range(10):
        ctx.line_to(px + 14 + 12 * math.sin(t * 6 + k * 0.8) * k / 9, y0 + 10 + k * 36)
    ctx.set_line_width(4); src(ctx, '#c8c8c8', 0.7); ctx.stroke()
    if t > 1.2:
        a = clamp01((t - 1.2) / 0.3)
        cx_, cy_ = px + 130, y0 + 420
        ctx.arc(cx_, cy_, 70, 0, 2 * math.pi)
        src(ctx, '#c0392b', 0.9 * a); ctx.fill()
        ctx.set_line_width(16); src(ctx, '#ffffff', a)
        ctx.move_to(cx_ - 30, cy_ - 30); ctx.line_to(cx_ + 30, cy_ + 30)
        ctx.move_to(cx_ + 30, cy_ - 30); ctx.line_to(cx_ - 30, cy_ + 30); ctx.stroke()

def flare(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.04)
    sky(ctx)
    sea(ctx, SEA, t)
    island(ctx, 900, 1150, 330, SEA + 40)
    ship(ctx, 330, SEA + 170, 1.0, t)
    # whistle steam
    if 0.2 < t < 1.6:
        p = (t - 0.2) / 1.4
        for k in range(4):
            ctx.arc(355 + k * 25 + p * 60, SEA + 170 - 230 - p * 120 - k * 20, 20 + p * 50, 0, 2 * math.pi)
            src(ctx, '#e8ecf3', 0.6 * (1 - p)); ctx.fill()
    tf = t - 1.6
    if tf > 0:
        if tf < 1.2:
            y = SEA - tf / 1.2 * 900
            ctx.move_to(330, SEA); ctx.line_to(330 + tf * 60, y)
            ctx.set_line_width(5); src(ctx, '#ff9a6b', 0.6); ctx.stroke()
            ctx.arc(330 + tf * 60, y, 14, 0, 2 * math.pi); src(ctx, '#ffd2b0'); ctx.fill()
        else:
            q = tf - 1.2
            x, y = 330 + 72, SEA - 900 + q * 80
            ctx.set_source(rad(x, y, 0, 700, [(0, '#ff5a3c', 0.5 * math.exp(-q * 0.6)), (1, '#ff5a3c', 0)]))
            ctx.paint()
            ctx.arc(x, y, 26, 0, 2 * math.pi); src(ctx, '#ffe0d0', math.exp(-q * 0.5)); ctx.fill()
    front_waves(ctx, SEA + 330, t)

def joseph_cliff(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.06, dy=120)
    sky(ctx)
    sea(ctx, 1500, t)
    # cliff
    ctx.move_to(420, H); ctx.line_to(470, 1400); ctx.line_to(520, 900); ctx.line_to(600, 300)
    ctx.line_to(680, -50); ctx.line_to(W + 10, -50); ctx.line_to(W + 10, H); ctx.close_path()
    ctx.set_source(lin(400, 0, W, 0, [(0, '#2c3445', 1), (1, '#151a24', 1)])); ctx.fill()
    for i in range(8):
        ctx.move_to(560 + i * 50, 200 + i * 180); ctx.line_to(700 + i * 40, 260 + i * 170)
    ctx.set_line_width(5); src(ctx, '#0e1219', 0.6); ctx.stroke()
    # rowboat leaving
    bx = 330 - t * 40
    ship_y = 1610 + 6 * math.sin(t * 2)
    ctx.move_to(bx - 110, ship_y); ctx.line_to(bx + 110, ship_y)
    ctx.line_to(bx + 80, ship_y + 40); ctx.line_to(bx - 80, ship_y + 40); ctx.close_path()
    src(ctx, '#4a3a2c'); ctx.fill()
    # rock ledge + joseph
    ctx.move_to(380, 1640); ctx.line_to(620, 1600); ctx.line_to(640, 1700); ctx.line_to(360, 1720); ctx.close_path()
    src(ctx, '#232a38'); ctx.fill()
    person(ctx, 520, 1620, 0.42, eyes='worried', face=1, **KEEPERS['Joseph'])
    front_waves(ctx, 1760, t)

def stairs(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08)
    sky(ctx)
    ctx.rectangle(0, 0, W, H)
    src(ctx, '#000000', 0.25); ctx.fill()
    # rock mass
    ctx.move_to(-10, H); ctx.line_to(-10, 900); ctx.line_to(W + 10, 200); ctx.line_to(W + 10, H); ctx.close_path()
    src(ctx, '#1d2330'); ctx.fill()
    n = 16
    for i in range(n):
        x = 60 + i * 64
        y = 1700 - i * 92
        ctx.rectangle(x, y, 70, 22); src(ctx, '#8d95a6'); ctx.fill()
        ctx.rectangle(x, y + 22, 70, 70); src(ctx, '#3a4254'); ctx.fill()
    # railing
    ctx.move_to(60, 1560); ctx.line_to(60 + n * 64, 1560 - n * 92)
    ctx.set_line_width(7); src(ctx, '#6c7487'); ctx.stroke()
    f = t / d
    i = 1 + f * 9
    x = 60 + i * 64 + 30
    y = 1700 - i * 92
    person(ctx, x, y, 0.36, walk=t * 6, **KEEPERS['Joseph'])

def door(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=1000)
    sky(ctx)
    ctx.rectangle(0, 900, W, H - 900); src(ctx, '#1e2a26'); ctx.fill()
    # compound wall
    ctx.rectangle(0, 700, W, 520); src(ctx, '#aeb5c2'); ctx.fill()
    for i in range(0, W, 120):
        ctx.rectangle(i, 700, 3, 520); src(ctx, '#000000', 0.15); ctx.fill()
    # house door
    rrect(ctx, 400, 820, 280, 400, 14); src(ctx, '#3a2a20'); ctx.fill()
    for k in range(3):
        ctx.rectangle(420, 850 + k * 120, 240, 8); src(ctx, '#000000', 0.25); ctx.fill()
    ctx.arc(640, 1030, 14, 0, 2 * math.pi); src(ctx, '#d9b45a'); ctx.fill()
    # gate bars
    for i in range(12):
        ctx.rectangle(40 + i * 85, 1100, 12, 420); src(ctx, '#20242e'); ctx.fill()
    ctx.rectangle(30, 1140, W - 60, 14); ctx.rectangle(30, 1460, W - 60, 14); ctx.fill()
    # lock pulse
    p = 0.5 + 0.5 * math.sin(t * 6)
    ctx.arc(540, 1300, 46 + 8 * p, 0, 2 * math.pi); src(ctx, '#c0392b', 0.25); ctx.fill()
    rrect(ctx, 505, 1280, 70, 60, 8); src(ctx, '#d9b45a'); ctx.fill()
    ctx.arc(540, 1280, 24, math.pi, 2 * math.pi); ctx.set_line_width(10); ctx.stroke()
    person(ctx, 250, 2050, 0.8, eyes='worried', face=1, arm=0.6 if (t % 1.2) < 0.6 else 0.45, **KEEPERS['Joseph'])

def interior(ctx, t, d, part):
    cam(ctx, t, d, 1.05, 1.0)
    wall(ctx)
    window(ctx, 620, 480, 300, 340, t)
    clock(ctx, 300, 700, 130, t)
    bed(ctx, 80, 1400)
    bed(ctx, 600, 1600)
    # flicker of lantern light
    fl = 0.85 + 0.15 * math.sin(t * 17) * math.sin(t * 7)
    ctx.set_source(rad(540, 1100, 0, 900, [(0, '#ffd36b', 0.18 * fl), (1, '#000000', 0)])); ctx.paint()

def vanish(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08)
    wall(ctx, '#1d2230', 1560)
    window(ctx, 380, 260, 320, 380, t)
    for i, n in enumerate(('James', 'Thomas', 'Donald')):
        a = 0.85 * (1 - ease((t - 0.3 - i * 0.45) / 0.5))
        if a > 0.01:
            person(ctx, 210 + i * 330, 2060, 0.9, alpha=a, **KEEPERS[n])
        ctx.save(); ctx.translate(210 + i * 330, 2060); ctx.scale(0.9, 0.9)
        ctx.set_dash([18, 14]); ctx.set_line_width(6)
        ctx.arc(0, -600, 105, 0, 2 * math.pi)
        src(ctx, '#ffffff', 0.35 * (1 - a)); ctx.stroke(); ctx.restore()

def teaser(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.15, cy=1000)
    wide(ctx, t, storm=0.6 if part == 2 else 0.0)
    flash(ctx, t, [0.4])
    k = ease((t - (d - 2.2)) / 0.4)
    if k > 0:
        ctx.select_font_face('Anton'); ctx.set_font_size(150)
        txt = 'PARTIE %d' % (part + 1)
        e = te(ctx, txt)
        ctx.move_to(W / 2 - e.width / 2 - e.x_bearing, 560)
        ctx.text_path(txt)
        src(ctx, '#ffd36b', k); ctx.fill_preserve()
        ctx.set_line_width(10); src(ctx, '#000000', k); ctx.stroke()

# ------------------------------------------------------------------ part 2
def search(ctx, t, d, part):
    wall(ctx, '#151a24', 1560)
    window(ctx, 640, 260, 300, 360, t)
    clock(ctx, 260, 480, 110, t)
    x = 120 + (t / d) * 760
    ctx.rectangle(0, 0, W, H); src(ctx, '#000000', 0.45); ctx.fill()
    person(ctx, x, 1980, 0.8, walk=t * 5, lantern=True, eyes='worried', **KEEPERS['Joseph'])

def island_top(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.06)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#1b4f7a', 1), (1, '#123a5c', 1)])); ctx.paint()
    ctx.set_line_width(2); src(ctx, '#ffffff', 0.08)
    for i in range(0, W, 60):
        ctx.move_to(i, 0); ctx.line_to(i, H)
    for j in range(0, H, 60):
        ctx.move_to(0, j); ctx.line_to(W, j)
    ctx.stroke()
    rnd = random.Random(4)
    ctx.move_to(540 + 380, 900)
    for k in range(1, 41):
        a = k / 40 * 2 * math.pi
        r = 330 + 60 * math.sin(a * 3 + 1) + rnd.uniform(-15, 15)
        ctx.line_to(540 + r * math.cos(a) * 1.15, 900 + r * math.sin(a) * 0.8)
    ctx.close_path()
    src(ctx, '#4e6b4a'); ctx.fill_preserve()
    ctx.set_line_width(10); src(ctx, '#e8e2cf', 0.6); ctx.stroke()
    ctx.rectangle(590, 820, 60, 60); src(ctx, '#ffffff'); ctx.fill()
    # dashed search path
    pts = [(620, 850), (420, 760), (260, 900), (420, 1080), (700, 1060), (860, 900), (760, 720), (560, 680)]
    f = clamp01(t / (d * 0.9))
    tot = len(pts) - 1
    seg = f * tot
    ctx.set_dash([24, 18]); ctx.set_line_width(9); src(ctx, '#ffd36b')
    ctx.move_to(*pts[0])
    for i in range(1, len(pts)):
        if i <= seg:
            ctx.line_to(*pts[i])
        else:
            p0, p1 = pts[i - 1], pts[i]
            r = seg - (i - 1)
            if r > 0:
                ctx.line_to(p0[0] + (p1[0] - p0[0]) * r, p0[1] + (p1[1] - p0[1]) * r)
            break
    ctx.stroke(); ctx.set_dash([])
    ctx.select_font_face('Anton'); ctx.set_font_size(54); src(ctx, '#e8e2cf', 0.8)
    ctx.move_to(370, 560); ctx.show_text('EILEAN MÒR')

def lamp(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.1, cy=900)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#0d1220', 1), (1, '#1b2232', 1)])); ctx.paint()
    for i in range(6):
        ctx.rectangle(i * 200 - 20, 0, 14, H); src(ctx, '#05070c'); ctx.fill()
    # fresnel lens
    cx, cy = 540, 900
    for k in range(9, 0, -1):
        rrect(ctx, cx - k * 42, cy - k * 52, k * 84, k * 104, k * 30)
        src(ctx, '#9fd0e6' if k % 2 else '#6aa5c2', 0.25 + 0.04 * k); ctx.fill()
    ctx.arc(cx, cy, 40, 0, 2 * math.pi); src(ctx, '#ffd36b', 0.5); ctx.fill()
    for i in range(5):
        ph = (t * 0.7 + i * 0.37) % 1
        x = cx - 300 + (i * 157) % 600
        y = cy - 380 + (i * 211) % 760
        s = math.sin(ph * math.pi)
        ctx.move_to(x - 30 * s, y); ctx.line_to(x + 30 * s, y)
        ctx.move_to(x, y - 30 * s); ctx.line_to(x, y + 30 * s)
        ctx.set_line_width(5); src(ctx, '#ffffff', s); ctx.stroke()
    rrect(ctx, cx - 230, 1420, 460, 60, 10); src(ctx, '#2a2e38'); ctx.fill()

def interior_ok(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.06)
    wall(ctx, '#2a2320', 1500)
    window(ctx, 640, 300, 300, 340, t, storm=False)
    # table
    rrect(ctx, 200, 1180, 680, 40, 10); src(ctx, '#6b4a33'); ctx.fill()
    ctx.rectangle(240, 1220, 30, 300); ctx.rectangle(810, 1220, 30, 300); ctx.fill()
    for i in range(3):
        ctx.save(); ctx.scale(1, 0.35)
        ctx.arc(330 + i * 210, 1175 / 0.35, 60, 0, 2 * math.pi)
        src(ctx, '#e8e2cf'); ctx.fill(); ctx.restore()
    # chairs upright
    for x in (120, 900):
        ctx.rectangle(x, 1020, 26, 480); ctx.rectangle(x - 10 if x > 500 else x, 1260, 90, 24)
        src(ctx, '#4a3424'); ctx.fill()
    k = ease((t - 0.3) / 0.3)
    if k > 0:
        ctx.arc(540, 760, 120 * k, 0, 2 * math.pi); src(ctx, '#27ae60', 0.9); ctx.fill()
        ctx.move_to(480, 760); ctx.line_to(525, 805); ctx.line_to(610, 715)
        ctx.set_line_width(22 * k); src(ctx, '#ffffff'); ctx.stroke()

def slate(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08)
    wall(ctx, '#241e1b', 1700)
    rrect(ctx, 130, 480, 820, 720, 18); src(ctx, '#6b4a33'); ctx.fill()
    ctx.rectangle(165, 515, 750, 650); src(ctx, '#23292b'); ctx.fill()
    lines = ['13 DÉC. — VENT FORT', '14 DÉC. — TEMPÊTE', '15 DÉC. — ?']
    ctx.select_font_face('Comic Relief'); ctx.set_font_size(58)
    total = sum(len(l) for l in lines)
    nchar = int(total * clamp01(t / (d * 0.7)))
    for i, l in enumerate(lines):
        s = l[:max(0, nchar)]
        nchar -= len(l)
        ctx.move_to(200, 650 + i * 160)
        src(ctx, '#ffd36b' if i == 2 else '#e8e8e0', 0.9)
        ctx.show_text(s)
    if t > d * 0.7:
        ctx.rectangle(180, 900, 720, 140)
        ctx.set_line_width(8); src(ctx, '#c0392b', clamp01((t - d * 0.7) / 0.3)); ctx.stroke()

def ship_dark(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.05)
    sky(ctx)
    sea(ctx, SEA, t)
    island(ctx, 820, 1120, 380, SEA + 40, lit=False)
    ship(ctx, -150 + t / d * 650, SEA + 150, 0.6, t)
    front_waves(ctx, SEA + 330, t)
    ctx.select_font_face('Anton'); ctx.set_font_size(64)
    rrect(ctx, 300, 600, 480, 110, 20); src(ctx, '#000000', 0.5); ctx.fill()
    ctx.move_to(340, 680); src(ctx, '#ffd36b'); ctx.show_text('15 DÉC. — NUIT')
    if (t % 1.0) < 0.5:
        ctx.arc(820 + 380 * 0.08, 650, 70, 0, 2 * math.pi)
        ctx.set_line_width(8); src(ctx, '#c0392b', 0.8); ctx.stroke()

def coat_rack(ctx, t, show_missing=True, zoom_label=False):
    wall(ctx, '#2a2320', 1700)
    ctx.rectangle(100, 570, 880, 40); src(ctx, '#6b4a33'); ctx.fill()
    for i in range(3):
        x = 240 + i * 300
        ctx.arc(x, 620, 18, 0, 2 * math.pi); src(ctx, '#d9b45a'); ctx.fill()
        if i < 2:
            if show_missing:
                ctx.set_dash([20, 14]); ctx.set_line_width(6)
                ctx.move_to(x, 630); ctx.line_to(x + 110, 710); ctx.line_to(x + 120, 1350)
                ctx.line_to(x - 120, 1350); ctx.line_to(x - 110, 710); ctx.close_path()
                src(ctx, '#e0b23a', 0.6 + 0.3 * math.sin(t * 5)); ctx.stroke(); ctx.set_dash([])
        else:
            ctx.move_to(x, 630); ctx.line_to(x + 120, 710); ctx.line_to(x + 140, 1400)
            ctx.line_to(x - 140, 1400); ctx.line_to(x - 120, 710); ctx.close_path()
            src(ctx, KEEPERS['Donald']['coat']); ctx.fill()
            ctx.rectangle(x - 3, 710, 6, 690); src(ctx, '#000000', 0.3); ctx.fill()

def hooks(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.05)
    coat_rack(ctx, t)
    k = ease((t - d * 0.5) / 0.4)
    for i in range(2):
        x = 240 + i * 300
        ctx.select_font_face('Anton'); ctx.set_font_size(60)
        ctx.move_to(x - 60, 1470); src(ctx, '#e0b23a', k); ctx.show_text('CIRÉ')

def coat(ctx, t, d, part):
    cam(ctx, t, d, 1.25, 1.5, cx=840, cy=950)
    coat_rack(ctx, t, show_missing=False)
    rrect(ctx, 760, 790, 170, 70, 10); src(ctx, '#e8e2cf'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(44)
    ctx.move_to(778, 843); src(ctx, '#1a1a1a'); ctx.show_text('DONALD')

def donald_storm(ctx, t, d, part):
    sky(ctx, storm=True)
    ctx.rectangle(0, 1450, W, H); src(ctx, '#1a2420'); ctx.fill()
    x = -100 + t / d * 1100
    person(ctx, x, 1920, 0.7, walk=t * 9, run=True, shirt=True, eyes='wide', **{k: v for k, v in KEEPERS['Donald'].items() if k != 'coat'})
    rain(ctx, t, n=260, a=0.45, wind=0.7)
    flash(ctx, t, [d * 0.6])

# ------------------------------------------------------------------ part 3
def telegram(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.06)
    ctx.set_source(lin(0, 0, 0, H, [(0, '#2a2320', 1), (1, '#15100c', 1)])); ctx.paint()
    ctx.save(); ctx.translate(540, 820); ctx.rotate(-0.04)
    ctx.rectangle(-420, -330, 840, 660); src(ctx, '#efe6cc'); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(70); src(ctx, '#7a2a2a')
    ctx.move_to(-360, -230); ctx.show_text('TÉLÉGRAMME')
    ctx.rectangle(-370, -200, 740, 6); ctx.fill()
    ctx.select_font_face('Courier 10 Pitch', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(44)
    lines = ['26 DÉC. 1900 - HESPERUS', 'UN TERRIBLE ACCIDENT', 'EST ARRIVÉ AUX FLANNAN.', 'LES TROIS GARDIENS', 'ONT DISPARU.']
    n = int(sum(len(l) for l in lines) * clamp01(t / (d * 0.8)))
    src(ctx, '#1a1a1a')
    for i, l in enumerate(lines):
        ctx.move_to(-360, -110 + i * 80); ctx.show_text(l[:max(0, n)]); n -= len(l)
    ctx.restore()

def muirhead(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.05)
    sky(ctx, moon=False)
    ctx.rectangle(0, 0, W, H); src(ctx, '#8aa0c0', 0.12); ctx.fill()
    ctx.move_to(0, 1450); ctx.curve_to(400, 1400, 700, 1480, W, 1420); ctx.line_to(W, H); ctx.line_to(0, H)
    src(ctx, '#2e4a3c'); ctx.fill()
    lighthouse(ctx, 850, 1440, 560)
    person(ctx, 380, 2010, 0.85, hat='bowler', mustache=True, coat='#2b2b33', notebook=True, arm=0.45, eyes='open')
    ctx.select_font_face('Anton'); ctx.set_font_size(54)
    rrect(ctx, 150, 1000, 460, 90, 45); src(ctx, '#ffd36b'); ctx.fill()
    ctx.move_to(185, 1068); src(ctx, '#111111'); ctx.show_text('ROBERT MUIRHEAD')

def landing(ctx, t, damaged=False):
    sky(ctx, storm=True)
    sea(ctx, 1450, t, storm=0.6, moonx=None)
    # cliff with steps going down to the right
    ctx.move_to(-10, 700); ctx.line_to(620, 700); ctx.line_to(760, 1500); ctx.line_to(-10, 1500); ctx.close_path()
    src(ctx, '#232a38'); ctx.fill()
    for i in range(9):
        ctx.rectangle(560 + i * 22, 760 + i * 80, 120, 18); src(ctx, '#8d95a6'); ctx.fill()
    # railing
    ctx.set_line_width(9); src(ctx, '#b8bfcc')
    for i in range(6):
        x = 120 + i * 90
        if damaged and i in (3, 4, 5):
            ctx.move_to(x, 700); ctx.curve_to(x + 30, 640, x + 70, 650, x + 90 + (i - 3) * 20, 610 - (i - 3) * 20)
        else:
            ctx.move_to(x, 700); ctx.line_to(x, 620)
    ctx.stroke()
    if damaged:
        ctx.move_to(120, 620); ctx.line_to(390, 620); ctx.curve_to(450, 560, 520, 640, 600, 540)
    else:
        ctx.move_to(120, 620); ctx.line_to(570, 620)
    ctx.stroke()

def west(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08, cy=900)
    landing(ctx, t, damaged=True)
    rain(ctx, t, a=0.3)
    ctx.select_font_face('Anton'); ctx.set_font_size(60)
    rrect(ctx, 420, 950, 400, 100, 20); src(ctx, '#000000', 0.5); ctx.fill()
    ctx.move_to(460, 1022); src(ctx, '#ffd36b'); ctx.show_text('CÔTÉ OUEST')

def damage(ctx, t, d, part):
    cam(ctx, t, d, 1.35, 1.45, cx=380, cy=420)
    landing(ctx, t, damaged=True)
    # empty crevice where the box was
    ctx.set_dash([16, 12]); ctx.set_line_width(6)
    ctx.rectangle(180, 450, 160, 110); src(ctx, '#ffd36b', 0.6 + 0.4 * math.sin(t * 5)); ctx.stroke(); ctx.set_dash([])
    # box flying away
    p = clamp01(t / d)
    ctx.save(); ctx.translate(260 + p * 500, 500 - p * 260 + p * p * 400); ctx.rotate(p * 4)
    ctx.rectangle(-60, -40, 120, 80); src(ctx, '#7a5636'); ctx.fill(); ctx.restore()

def wave(ctx, t, d, part):
    landing(ctx, t)
    for i in range(3):
        person(ctx, 200 + i * 130, 700, 0.18, **KEEPERS[('James', 'Thomas', 'Donald')[i]])
    f = ease(t / (d * 0.8))
    top = 1500 - f * 1300
    ctx.move_to(W + 50, H)
    ctx.line_to(W + 50, top)
    ctx.curve_to(W - 200, top - 120, 200 + (1 - f) * 600, top - 60, 120 + (1 - f) * 700, top + 220)
    ctx.curve_to(260 + (1 - f) * 700, top + 120, 420 + (1 - f) * 500, top + 300, 400 + (1 - f) * 500, H)
    ctx.close_path()
    ctx.set_source(lin(0, top, 0, H, [(0, '#3d6a96', 1), (0.4, '#1b3a5c', 1), (1, '#0b1a2c', 1)])); ctx.fill_preserve()
    ctx.set_line_width(14); src(ctx, '#dfe9f5', 0.8); ctx.stroke()
    rain(ctx, t, a=0.35)

def donald_run(ctx, t, d, part):
    landing(ctx, t)
    for i in range(2):
        person(ctx, 420 + i * 120, 700, 0.2, **KEEPERS[('James', 'Thomas')[i]])
    x = -60 + t / d * 360
    person(ctx, x, 700, 0.2, walk=t * 10, run=True, shirt=True, mouth='o', arm=0.9, eyes='wide',
           **{k: v for k, v in KEEPERS['Donald'].items() if k != 'coat'})
    if (t % 0.6) < 0.35:
        ctx.select_font_face('Anton'); ctx.set_font_size(90); src(ctx, '#ffffff')
        ctx.move_to(x + 20, 520); ctx.show_text('!')
    rain(ctx, t, a=0.35)

def empty_sea(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.08)
    sky(ctx)
    sea(ctx, 1050, t * 0.6)
    front_waves(ctx, 1700, t * 0.6)

def rumors(ctx, t, d, part):
    ctx.set_source(lin(0, 0, 0, H, [(0, '#0d1220', 1), (1, '#1b2232', 1)])); ctx.paint()
    third = d / 3.2
    for i in range(3):
        k = ease((t - 0.1 - i * third) / 0.3)
        if k <= 0:
            continue
        y = 560 + i * 250
        ctx.save(); ctx.translate(540, y); ctx.scale(k, k)
        rrect(ctx, -420, -120, 840, 240, 40); src(ctx, '#ffffff', 0.08); ctx.fill()
        if i == 0:
            person(ctx, -230, 100, 0.27, arm=0.8, eyes='worried', **KEEPERS['James'])
            person(ctx, -120, 100, 0.27, face=-1, arm=0.8, eyes='worried', **KEEPERS['Thomas'])
            label = 'BAGARRE ?'
        elif i == 1:
            ship(ctx, -160, 40, 0.42, t, light=False)
            label = 'ENLÈVEMENT ?'
        else:
            gx = -160; gy = 0 + 10 * math.sin(t * 3)
            ctx.move_to(gx - 70, gy + 110)
            ctx.curve_to(gx - 90, gy - 120, gx + 90, gy - 120, gx + 70, gy + 110)
            for j in range(4):
                ctx.line_to(gx + 70 - (j + 0.5) * 35, gy + 85 + (15 if j % 2 else -5))
            ctx.close_path(); src(ctx, '#e8eef8', 0.85); ctx.fill()
            for s_ in (-1, 1):
                ctx.arc(gx + s_ * 25, gy - 20, 12, 0, 2 * math.pi)
            src(ctx, '#111111'); ctx.fill()
            label = 'SURNATUREL ?'
        ctx.select_font_face('Anton'); ctx.set_font_size(66); src(ctx, '#ffd36b')
        ctx.move_to(20, 25); ctx.show_text(label)
        ctx.restore()

def relight(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.05, cy=1000)
    on = t > d * 0.55
    wide(ctx, t, lit=on, beam=(t * 0.9) if on else None)
    if not on:
        ctx.set_source(rad(600, 640, 0, 60, [(0, '#ffd36b', 0.9 * (t % 0.5 < 0.25)), (1, '#ffd36b', 0)]))
        ctx.paint()

def today(ctx, t, d, part):
    cam(ctx, t, d, 1.0, 1.12, cy=900)
    wide(ctx, t, lit=True, beam=t * 0.8)
    ctx.select_font_face('Anton'); ctx.set_font_size(64)
    rrect(ctx, 330, 600, 420, 110, 20); src(ctx, '#000000', 0.5); ctx.fill()
    ctx.move_to(372, 680); src(ctx, '#ffd36b'); ctx.show_text("AUJOURD'HUI")

def cta(ctx, t, d, part):
    wide(ctx, t, lit=True, beam=t * 0.8)
    ctx.rectangle(0, 0, W, H); src(ctx, '#000000', 0.45); ctx.fill()
    k = ease(t / 0.4)
    ctx.save(); ctx.translate(540, 700); ctx.scale(k, k)
    rrect(ctx, -260, -200, 520, 340, 60); src(ctx, '#ffffff'); ctx.fill()
    ctx.move_to(-120, 130); ctx.line_to(-180, 250); ctx.line_to(-20, 130); ctx.close_path(); ctx.fill()
    ctx.select_font_face('Anton'); ctx.set_font_size(240); src(ctx, '#111111')
    e = te(ctx, '?'); ctx.move_to(-e.width / 2 - e.x_bearing, 90); ctx.show_text('?')
    ctx.restore()

SCENES = {k: v for k, v in globals().items() if callable(v) and k in (
    'hook ship_approach keepers no_flag flare joseph_cliff stairs door interior vanish teaser search island_top lamp '
    'interior_ok slate ship_dark hooks coat donald_storm telegram muirhead west damage wave donald_run empty_sea '
    'rumors relight today cta').split()}
