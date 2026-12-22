import sys, json, re, math, subprocess, os
try:
    import cairocffi as cairo
except (ImportError, OSError):
    import cairo  # Windows : pycairo (cairo inclus)
from art import *
from fruit import SCENES, TITLES as FT, HL as FHL, FOCUS as FF, ZS as FZ

FPS = 30
TOTAL_PARTS = 20
timing = json.load(open('timing.json'))
HL = FHL | {'1900', '26', '15', 'JAMES', 'THOMAS', 'DONALD', 'JOSEPH', 'MOORE', 'DISPARU', 'DISPARU.', 'PHARE', 'EILEAN', 'MÒR.',
      'RIEN.', 'PERSONNE.', 'ÉTEINT.', 'MANTEAU', 'INDICES.', 'VAGUE', 'GÉANTE', 'CORPS.', 'MUIRHEAD.', 'SURNATUREL.',
      'TERRIBLE', 'DONALD', 'EXPLOSENT', '120', 'RALLUMES', 'SURNATUREL.', 'CORPS.', 'MONSTRUEUSE', 'CARNAGE.', 'CHEMISE.', 'CIRÉS', 'ÉTEINT.', '11', 'BAGARRE.', 'NICKEL.', 'MINUSCULE.', 'NOMS.', 'BIZARRES.', 'INDICES.', 'ACCIDENT', 'ÉVAPORÉS.', 'FERMÉ.', 'FERMÉE', 'COLLÈGUES', 'FALAISE.', 'SILENCE', 'FUSÉE…', 'ARRÊTÉE…', 'ABONNE-TOI', 'TRACE', 'CHAT.', 'COUCOU', 'CŒUR', 'DÉFAITS.', 'CAILLOU', 'PREUVE.', 'COMMENTAIRE.', 'QUOI', 'POURQUOI', 'ÉTRANGE.', 'TEMPÊTE.'}

def chunks(cap):
    raw = cap.upper().replace('« ', '«').replace(' »', '»').split()
    toks = []
    for w in raw:
        if re.fullmatch(r'[:?!…;]', w) and toks:
            toks[-1] += ' ' + w
        else:
            toks.append(w)
    out, buf = [], ''
    for w in toks:
        core = re.sub(r'[^\w]', '', w)
        short = len(core) <= 3 and not core.isdigit()
        ends = bool(re.search(r'[.,:;?!…»]$', w))
        if buf:
            out.append(buf + ' ' + w); buf = ''
        elif short and ends and out:
            out[-1] += ' ' + w
        elif short and not ends:
            buf = w
        else:
            out.append(w)
    if buf:
        out.append(buf)
    return out

def caption_track(sents):
    track = []
    for s in sents:
        cs = chunks(s['cap'])
        wts = [len(c) + 3 for c in cs]
        tot = sum(wts); t = s['start']
        for c, wt in zip(cs, wts):
            dt = s['speech'] * wt / tot
            track.append((t, c)); t += dt
    return track

def draw_caption(ctx, txt, age):
    ctx.select_font_face('Anton')
    size = 125
    ctx.set_font_size(size)
    e = te(ctx, txt)
    if e.x_advance > 960:
        size = size * 960 / e.x_advance; ctx.set_font_size(size); e = te(ctx, txt)
    pop = 1 + 0.18 * max(0, 1 - age / 0.1)
    ctx.save(); ctx.translate(W / 2, 1260); ctx.scale(pop, pop)
    words = txt.split(); x = -e.x_advance / 2
    for i, w in enumerate(words):
        piece = w + (' ' if i < len(words) - 1 else '')
        ctx.move_to(x, size * 0.35); ctx.text_path(w)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(16); src(ctx, '#000000'); ctx.stroke_preserve()
        core = w.strip('«»,.:;?!')
        src(ctx, '#ffd36b' if (w in HL or core in HL) else '#ffffff'); ctx.fill()
        x += te(ctx, piece).x_advance
    ctx.restore()

TITLES = FT
def draw_badge(ctx, part):
    ctx.select_font_face('Anton'); ctx.set_font_size(42)
    txt = 'ÉPISODE %d/%d' % (part, TOTAL_PARTS)
    e = te(ctx, txt)
    rrect(ctx, W / 2 - e.x_advance / 2 - 26, 170, e.x_advance + 52, 66, 33); src(ctx, '#c0392b'); ctx.fill()
    ctx.move_to(W / 2 - e.x_advance / 2, 219); src(ctx, '#ffffff'); ctx.show_text(txt)
    for k, (line, col) in enumerate(zip(TITLES[part], ('#ffffff', '#ffd36b'))):
        if not line: continue
        ctx.set_font_size(74); e = te(ctx, line)
        ctx.move_to(W / 2 - e.x_advance / 2, 330 + k * 88); ctx.text_path(line)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(12); src(ctx, '#000000'); ctx.stroke_preserve()
        src(ctx, col); ctx.fill()

VIG = vignette_surface()
ZOOM = 1.1
ZS = FZ
FOCUS = FF

def frame(ctx, part, t, sents, track):
    idx = max(i for i, s in enumerate(sents) if s['start'] <= t + 1e-6) if t >= sents[0]['start'] else 0
    s = sents[idx]
    st = 0 if idx == 0 else s['start']
    en = s['end']
    lt = t - st
    ctx.save()
    fx, fy = FOCUS.get(s['scene'], (W / 2, H / 2))
    punch = 1 + 0.12 * (1 - ease(lt / 0.28)) if idx > 0 else 1
    z = ZS.get(s['scene'], ZOOM) * punch
    ctx.translate(fx, fy); ctx.scale(z, z); ctx.translate(-fx, -fy)
    SCENES[s['scene']](ctx, lt, en - st, part)
    ctx.restore()
    ctx.set_source_surface(VIG, 0, 0); ctx.paint()
    if lt < 0.08 and idx > 0:
        src(ctx, '#ffffff', 0.35 * (1 - lt / 0.08)); ctx.paint()
    draw_badge(ctx, part)
    cur = [c for c in track if c[0] <= t]
    if cur and t < s['start'] + s['speech'] + 0.25:
        draw_caption(ctx, cur[-1][1], t - cur[-1][0])

def still(part, t, out):
    m = timing[str(part)]; sents = m['sents']; tr = caption_track(sents)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    frame(ctx, part, t, sents, tr); surf.write_to_png(out)

def video(part):
    m = timing[str(part)]; sents = m['sents']; tr = caption_track(sents)
    n = int(math.ceil(m['total'] * FPS))
    tmp = f'part{part}_v.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(surf)
    for i in range(n):
        ctx.save(); ctx.set_source_rgb(0, 0, 0); ctx.paint(); ctx.restore()
        frame(ctx, part, i / FPS, sents, tr)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, f'part{part}_v.mp4')

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        still(int(sys.argv[2]), float(sys.argv[3]), sys.argv[4])
    else:
        video(int(sys.argv[2]))
