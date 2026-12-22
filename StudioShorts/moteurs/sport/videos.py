from kit import *

B = lambda k: k * BEAT

# ===================================================================== 1. MOTIVATION / DISCIPLINE / EGO
V1_T = 24.0
V1_DROP = B(32)
MOT = [B(k) for k in (2, 3, 4, 5, 6, 7, 9, 12, 16)]
EGO = [B(4), B(10)]
EGO_FAIL = B(17)
DIS = [B(k) for k in range(2, 23, 2)] + [B(k) for k in range(23, 32)]
DIS_YEAR = (V1_DROP + 0.3, V1_DROP + 2.3, len(DIS), 365)

def dis_count(t):
    t0, t1, n0, n1 = DIS_YEAR
    if t < t0: return count(t, DIS)
    return int(n0 + (n1 - n0) * ease((t - t0) / (t1 - t0)))

def v1(ctx, t):
    background(ctx)
    fade = ease(t / 0.5)
    drop = t >= V1_DROP
    if not drop:
        text(ctx, 'QUI VA TENIR', W / 2, 520, 70, 'Anton', fade)
        text(ctx, 'LE PLUS LONGTEMPS ?', W / 2, 610, 70, 'Anton', fade, color=(1, 0.83, 0.25))
        xs = (220, 540, 860)
        # MOTIVATION
        sleep = t > B(18)
        lift = rep_phase(t, MOT)
        figure(ctx, xs[0], FLOOR, 1.0, tilt=-0.12 if sleep else 0, eyes='closed' if sleep else None)
        hy = head_y(FLOOR)
        if sleep:
            dumbbell(ctx, xs[0] + 120, FLOOR - 30, 0.9)
            zzz(ctx, xs[0] + 90, hy + 10, t)
        else:
            dumbbell(ctx, xs[0] + 105, FLOOR - 120 - 150 * lift, 0.9, ang=-0.3 * lift)
        label(ctx, 'MOTIVATION', xs[0], hy - 140)
        counter(ctx, count(t, MOT), xs[0], hy - 190, pop=last_pop(t, MOT))
        # EGO (big weight, fails)
        failed = t > EGO_FAIL
        lift = rep_phase(t, EGO, up=0.35, down=0.35)
        if not failed:
            shake = 6 * math.sin(t * 60) * (t > B(12))
            figure(ctx, xs[2] + shake * 0.3, FLOOR, 1.0, dark=True)
            plate_y = FLOOR - 150 - 160 * lift
            ctx.set_line_width(8); rgba(ctx); ctx.move_to(xs[2] - 150, plate_y + shake); ctx.line_to(xs[2] + 150, plate_y + shake); ctx.stroke()
            plate(ctx, xs[2] - 150, plate_y + shake, 62); plate(ctx, xs[2] + 150, plate_y + shake, 62)
        else:
            p = ease((t - EGO_FAIL) / 0.25)
            figure(ctx, xs[2] + 70 * p, FLOOR - 95 * p, 0.85, dark=True, tilt=-1.57 * p)
            ctx.set_line_width(8); rgba(ctx); ctx.move_to(xs[2] - 150, FLOOR - 62); ctx.line_to(xs[2] + 150, FLOOR - 62); ctx.stroke()
            plate(ctx, xs[2] - 150, FLOOR - 62, 62); plate(ctx, xs[2] + 150, FLOOR - 62, 62)
            if t - EGO_FAIL < 2.5:
                for k in range(3):
                    an = t * 4 + k * 2.1
                    text(ctx, '*', xs[2] + 120 + 50 * math.cos(an), FLOOR - 230 + 20 * math.sin(an), 46)
        label(ctx, 'EGO', xs[2], hy - 140)
        counter(ctx, count(t, EGO), xs[2], hy - 190, pop=last_pop(t, EGO))
        # DISCIPLINE
        lift = rep_phase(t, DIS, up=0.15, down=0.15)
        figure(ctx, xs[1], FLOOR, 1.0)
        dumbbell(ctx, xs[1] + 105, FLOOR - 120 - 150 * lift, 0.9, ang=-0.3 * lift)
        label(ctx, 'DISCIPLINE', xs[1], hy - 140)
        counter(ctx, count(t, DIS), xs[1], hy - 190, pop=last_pop(t, DIS))
    else:
        td = t - V1_DROP
        g = ease(td / 0.6)
        s = 1 + 0.4 * g
        text(ctx, '1 AN PLUS TARD', W / 2, 470, 64, 'Anton', ease(td / 0.3), color=(1, 0.83, 0.25))
        # plates piling up on both sides
        n = int(clamp((td - 0.3) / 5) * 14)
        for i in range(n):
            col, row = i % 2, i // 2
            for side in (-1, 1):
                x = W / 2 + side * (300 + col * 120)
                plate(ctx, x, FLOOR - 58 - row * 118 * 0.62, 58)
        reps = [V1_DROP + 0.4 + k * BEAT for k in range(60)]
        lift = rep_phase(t, reps, up=0.15, down=0.15)
        bar_y = FLOOR - 250 * s - 140 * lift
        figure(ctx, W / 2, FLOOR, s, wide=1.25)
        ctx.set_line_width(10); rgba(ctx); ctx.move_to(W / 2 - 230, bar_y); ctx.line_to(W / 2 + 230, bar_y); ctx.stroke()
        for sd in (-1, 1):
            plate(ctx, W / 2 + sd * 210, bar_y, 80); plate(ctx, W / 2 + sd * 245, bar_y, 64)
        hy = head_y(FLOOR, s)
        label(ctx, 'DISCIPLINE', W / 2, hy - 330)
        pop = 1.0 if td < 2.4 and (int(td * 12) % 2 == 0) else 0
        counter(ctx, dis_count(t), W / 2, hy - 380, pop=pop * 0.3, size=96)
        if td > 3.0:
            k = ease((td - 3.0) / 0.4)
            caption(ctx, ['LA MOTIVATION TE FAIT COMMENCER.', 'LA DISCIPLINE TE FAIT CONTINUER.'], 1420, k, 50, hl=1)
        if td > 5.4:
            ctx.rectangle(0, 1340, W, 500); ctx.set_source_rgba(0.04, 0.04, 0.045, ease((td - 5.4) / 0.3)); ctx.fill()
            cta(ctx, t, V1_DROP + 5.5, "LIKE SI T'ES", 'TEAM DISCIPLINE')

def v1_sfx():
    ev = [('tick', e) for e in MOT + EGO + DIS] + [('thud', EGO_FAIL + 0.2), ('whoosh', V1_DROP - 0.25)]
    t0, t1, n0, n1 = DIS_YEAR
    last = n0
    for i in range(int((t1 - t0) * FPS)):
        tt = t0 + i / FPS; c = dis_count(tt)
        if c != last and i % 2 == 0: ev.append(('tick', tt))
        last = c
    return ev

# ===================================================================== 2. LA SALLE EN JANVIER
V2_T = 25.0
V2_DROP = B(33)
MONTHS = ['JANVIER', 'FÉVRIER', 'MARS', 'AVRIL', 'MAI', 'JUIN', 'JUILLET', 'AOÛT', 'SEPTEMBRE', 'OCTOBRE', 'NOVEMBRE', 'DÉCEMBRE']
GONE = {0: B(18), 1: B(19), 2: B(20), 3: B(21), 5: B(22), 6: B(23), 7: B(26), 8: B(28)}  # index -> vanish time
ME = 4
XS2 = [120 + i * 105 for i in range(9)]

def month_at(t):
    if t < B(16): return 0
    if t < B(24): return 1
    if t < V2_DROP: return 2
    return min(11, 3 + int((t - V2_DROP) / (BEAT * 1.0)))

def v2(ctx, t):
    background(ctx)
    m = month_at(t)
    mt = {0: 0, 1: B(16), 2: B(24)}.get(m, V2_DROP + (m - 3) * BEAT)
    pop = max(0, 1 - (t - mt) / 0.15)
    ctx.save(); ctx.translate(W / 2, 560); ctx.scale(1 + 0.2 * pop, 1 + 0.2 * pop)
    text(ctx, MONTHS[m], 0, 0, 110, 'Anton', 1, color=(1, 0.83, 0.25))
    ctx.restore()
    after = t >= V2_DROP
    if not after:
        text(ctx, 'LA SALLE DE SPORT EN', W / 2, 440, 50, 'Anton', 0.9)
        alive = [i for i in range(9) if not (i in GONE and t >= GONE[i])]
        for i in range(9):
            if i in GONE and t >= GONE[i]:
                poof(ctx, XS2[i], FLOOR - 160, (t - GONE[i]) / 0.4)
                continue
            ph = t * 2 * math.pi / (BEAT * 2) + i * 0.7
            jump = abs(math.sin(ph)) * 40
            # slowing down in février (except me)
            if m >= 1 and i != ME:
                jump *= 0.4
            figure(ctx, XS2[i], FLOOR - jump, 0.5)
        n = len(alive)
        if m == 2 and n == 1:
            label(ctx, 'TOI', XS2[ME], head_y(FLOOR, 0.5) - 110)
            counter(ctx, 1, XS2[ME], head_y(FLOOR, 0.5) - 160, size=70)
        else:
            label(ctx, 'RÉSOLUTIONS', W / 2, head_y(FLOOR, 0.5) - 110)
            gone_times = [v for v in GONE.values() if v <= t]
            counter(ctx, n, W / 2, head_y(FLOOR, 0.5) - 160, pop=max(0, 1 - (t - max(gone_times)) / 0.15) if gone_times else 0, size=78)
        if m == 0 and t > B(4):
            caption(ctx, ['TOUT LE MONDE', 'COMMENCE.'], 1440, ease((t - B(4)) / 0.3), 60)
        if m == 2 and t > B(29):
            caption(ctx, ['IL NE RESTE', 'QUE TOI.'], 1440, ease((t - B(29)) / 0.3), 60, hl=1)
    else:
        td = t - V2_DROP
        g = ease(td / 4.5)
        s = 0.5 + 0.55 * g
        x = XS2[ME] + (W / 2 - XS2[ME]) * ease(td / 0.6)
        reps = [V2_DROP + 0.2 + k * BEAT for k in range(60)]
        lift = rep_phase(t, reps, up=0.15, down=0.15)
        figure(ctx, x, FLOOR, s, wide=1 + 0.3 * g)
        dumbbell(ctx, x + 110 * s, FLOOR - 120 * s - 150 * s * lift, 0.9 * s / 0.5 * 0.55, ang=-0.3 * lift)
        dumbbell(ctx, x - 110 * s, FLOOR - 120 * s - 150 * s * rep_phase(t, [r + BEAT / 2 for r in reps], 0.15, 0.15), 0.9 * s / 0.5 * 0.55, ang=0.3)
        hy = head_y(FLOOR, s)
        label(ctx, 'TOI', x, hy - 120)
        sessions = int(1 + 155 * ease(td / 5.0))
        counter(ctx, sessions, x, hy - 170, size=90, pop=0.3 if td < 5 and int(td * 10) % 2 == 0 else 0)
        text(ctx, 'SÉANCES', x + 0, hy - 270, 30, 'DejaVu Sans', 0.8, spacing=5)
        if td > 5.4:
            caption(ctx, ['SOIS CELUI QUI', 'EST ENCORE LÀ EN MARS.'], 1420, ease((td - 5.4) / 0.3), 56, hl=1)
        if td > 7.6:
            ctx.rectangle(0, 1340, W, 500); ctx.set_source_rgba(0.04, 0.04, 0.045, ease((td - 7.6) / 0.3)); ctx.fill()
            cta(ctx, t, V2_DROP + 7.7, 'LIKE SI TU SERAS', 'ENCORE LÀ EN MARS')

def v2_sfx():
    ev = [('poof', v) for v in GONE.values()] + [('whoosh', V2_DROP - 0.25)]
    ev += [('tick', B(16)), ('tick', B(24))] + [('tick', V2_DROP + k * BEAT) for k in range(9)]
    return ev

# ===================================================================== 3. 6H DU MATIN
V3_T = 24.0
V3_DROP = B(30)
RINGS = [B(2), B(8), B(14), B(19), B(24)]
SNOOZE = [r + B(2) for r in RINGS[:4]]
CLOCK = ['06:00', '06:05', '06:10', '06:15', '06:20']

def v3(ctx, t):
    background(ctx)
    before = t < V3_DROP
    nsn = count(t, SNOOZE)
    if before:
        text(ctx, 'TON CERVEAU', W / 2, 470, 70, 'Anton')
        text(ctx, 'À 6H DU MATIN :', W / 2, 560, 70, 'Anton', color=(1, 0.83, 0.25))
        # bed
        bx, by = 300, FLOOR - 120
        ctx.set_line_width(7); rgba(ctx)
        ctx.rectangle(bx - 220, by, 440, 40); ctx.stroke()
        ctx.move_to(bx - 220, by - 120); ctx.line_to(bx - 220, FLOOR); ctx.move_to(bx + 220, by - 40); ctx.line_to(bx + 220, FLOOR); ctx.stroke()
        # sleeper: head on pillow + blanket hump
        rrect(ctx, bx - 205, by - 36, 90, 36, 14); ctx.stroke()
        ctx.new_sub_path(); ctx.arc(bx - 150, by - 80, 50, 0, 2 * math.pi); rgba(ctx); ctx.fill()
        breath = 6 * math.sin(t * 2.5)
        ctx.move_to(bx - 100, by); ctx.curve_to(bx - 60, by - 110 - breath, bx + 180, by - 90 - breath, bx + 215, by)
        ctx.close_path(); ctx.set_source_rgba(0.06, 0.06, 0.07); ctx.fill_preserve(); rgba(ctx); ctx.stroke()
        ring = any(0 <= t - r < B(2) for r in RINGS)
        # clock on the right
        cx, cy = 300, 830
        shake = 8 * math.sin(t * 70) if ring else 0
        rrect(ctx, cx - 130 + shake, cy - 70, 260, 140, 30); ctx.set_source_rgba(0.06, 0.06, 0.07); ctx.fill_preserve()
        ctx.set_line_width(7); rgba(ctx); ctx.stroke()
        idx = min(len(CLOCK) - 1, count(t, RINGS) - 1) if t >= RINGS[0] else 0
        text(ctx, CLOCK[idx], cx + shake, cy + 26, 72, 'Archivo Black')
        if ring:
            for sd in (-1, 1):
                for k in range(3):
                    r = 160 + k * 30
                    ctx.new_sub_path()
                    if sd > 0: ctx.arc(cx, cy, r, -0.4, 0.4)
                    else: ctx.arc(cx, cy, r, math.pi - 0.4, math.pi + 0.4)
                    ctx.set_line_width(5); rgba(ctx, 0.7 - k * 0.2); ctx.stroke()
        # FLEMME (dark, grows) vs DISCIPLINE (white, shrinks)
        fs = 0.6 + 0.1 * nsn
        ds = 0.6 - 0.07 * nsn
        figure(ctx, 680, FLOOR, fs, dark=True)
        figure(ctx, 950, FLOOR, ds)
        label(ctx, 'FLEMME', 680, head_y(FLOOR, fs) - 125)
        label(ctx, 'DISCIPLINE', 950, head_y(FLOOR, ds) - 110)
        # snooze counter on clock top
        text(ctx, 'SNOOZE', cx + 230, cy + 60, 30, 'DejaVu Sans', 0.85, spacing=5)
        counter(ctx, nsn, cx + 230, cy + 15, pop=last_pop(t, SNOOZE), size=70)
    else:
        td = t - V3_DROP
        text(ctx, '06:20', W / 2, 470, 60, 'Archivo Black', 0.9)
        text(ctx, 'ON Y VA.', W / 2, 570, 80, 'Anton', ease(td / 0.3), color=(1, 0.83, 0.25))
        # sunrise
        sr = ease(td / 6)
        g = cairo.RadialGradient(W / 2, FLOOR, 10, W / 2, FLOOR, 500)
        g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.45 * sr); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, FLOOR); ctx.fill()
        ctx.new_sub_path(); ctx.arc(W / 2, FLOOR, 140, math.pi, 2 * math.pi); rgba(ctx, 0.9 * sr); ctx.set_line_width(6); ctx.stroke()
        # running figure (moves in place, lines speed)
        ph = t * 2 * math.pi / BEAT
        bounce = abs(math.sin(ph)) * 30
        for k in range(6):
            y = FLOOR - 120 - k * 40
            off = (t * 900 + k * 170) % (W + 300) - 150
            ctx.move_to(W - off, y); ctx.line_to(W - off + 80, y); ctx.set_line_width(4); rgba(ctx, 0.35); ctx.stroke()
        # legs
        for sd in (-1, 1):
            a = 0.6 * math.sin(ph) * sd
            ctx.move_to(W / 2, FLOOR - 70 - bounce); ctx.line_to(W / 2 + 70 * math.sin(a), FLOOR - 70 - bounce + 70 * math.cos(a))
            ctx.set_line_width(14); rgba(ctx); ctx.stroke()
        figure(ctx, W / 2, FLOOR - 70 - bounce, 0.9, tilt=0.15)
        hy = head_y(FLOOR - 70, 0.9)
        label(ctx, 'TOI', W / 2, hy - 120)
        km = min(5, int(td / 1.0))
        text(ctx, 'KM', W / 2, hy - 270, 30, 'DejaVu Sans', 0.8, spacing=5)
        counter(ctx, km, W / 2, hy - 170, size=88, pop=max(0, 1 - (td % 1.0) / 0.15) if 1 <= td < 6 else 0)
        if td > 3.0:
            caption(ctx, ['LE PLUS DUR, CE N\'EST PAS LE SPORT.', "C'EST DE SORTIR DU LIT."], 1420, ease((td - 3.0) / 0.3), 50, hl=1)
        if td > 6.2:
            ctx.rectangle(0, 1340, W, 500); ctx.set_source_rgba(0.04, 0.04, 0.045, ease((td - 6.2) / 0.3)); ctx.fill()
            cta(ctx, t, V3_DROP + 6.3, "LIKE SI T'AS DÉJÀ", 'FAIT SNOOZE 4 FOIS')

def v3_sfx():
    ev = [('ring', r) for r in RINGS] + [('tick', s) for s in SNOOZE] + [('whoosh', V3_DROP - 0.25)]
    ev += [('tick', V3_DROP + k) for k in range(1, 6)]
    return ev

VIDEOS = {
    1: dict(fn=v1, T=V1_T, drop=V1_DROP, sfx=v1_sfx, name='Sport_Motivation_vs_Discipline'),
    2: dict(fn=v2, T=V2_T, drop=V2_DROP, sfx=v2_sfx, name='Sport_La_salle_en_janvier'),
    3: dict(fn=v3, T=V3_T, drop=V3_DROP, sfx=v3_sfx, name='Sport_6h_du_matin'),
}
