"""Draws the banner and the game pieces:  python3 scripts/build.py"""
import math
import pathlib
import random
from kit import SVG

OUT = pathlib.Path(__file__).parent.parent / "assets"


def skyline(s, x0, x1, base, lo, hi, col, seed, lamps=0):
    rnd, x, d, win = random.Random(seed), x0, f"M{x0} {base}", []
    while x < x1:
        w, h = rnd.randint(16, 34), rnd.randint(lo, hi)
        d += f"V{base - h}" + (f"h{w / 2:g}v-9v9h{w / 2:g}" if rnd.random() < .22 else f"h{w}")
        for wy in range(base - h + 7, base - 6, 10):
            for wx in range(x + 5, x + w - 5, 8):
                if rnd.random() < lamps:
                    win.append((wx, wy))
        x += w
    s.add(f'<path d="{d}V{base}Z" fill="{s.c[col]}"/>')
    for i, (wx, wy) in enumerate(win):
        s.add(f'<rect class="w{i % 5}" x="{wx}" y="{wy}" width="3" height="4" rx=".6" fill="{s.c["lamp"]}" opacity=".8"/>')


def banner(t, m):
    W, H, sea = (400, 430, 312) if m else (860, 360, 262)
    dark = t == "dark"
    s = SVG(W, H, t, "A calm Mumbai evening by the sea, with a lit skyline and a cable bridge. Hi, I'm Sameer. I break things safely, then build them better.")
    s.grad("sky", (0, "s1", 1), (.62, "s2", 1), (1, "s3", 1))
    s.add(f'<rect width="{W}" height="{sea + 4}" fill="url(#sky)"/>')
    ox, oy = (306, 176) if m else (690, 82)
    if dark:
        rnd = random.Random(4)
        for i in range(34 if m else 70):
            s.add(f'<circle class="st{i % 4}" cx="{rnd.randint(8, W - 8)}" cy="{rnd.randint(8, sea - 110)}" r="{rnd.choice((.8, 1, 1.4))}" fill="{s.c["orb"]}" opacity=".7"/>')
    for r, o in ((74, .06), (52, .1), (33, .95)):
        s.add(f'<circle cx="{ox}" cy="{oy}" r="{r}" fill="{s.c["orb"]}" opacity="{o}"/>')
    if dark:
        for dx, dy, r in ((-9, -7, 6), (8, 5, 8), (-5, 14, 4)):
            s.add(f'<circle cx="{ox + dx}" cy="{oy + dy}" r="{r}" fill="#cfc3a8" opacity=".45"/>')
    for i, (cx, cy, k) in enumerate(((40, 172, .8), (170, 206, .6)) if m else ((500, 52, .9), (760, 150, .8), (560, 128, .7))):
        s.add(f'<g class="cl{i % 2}"><path transform="translate({cx} {cy}) scale({k})" d="M0 18a12 12 0 0 1 12-14 18 18 0 0 1 34-3 14 14 0 0 1 25 5 11 11 0 0 1 9 12Z" fill="{s.c["orb"]}" opacity="{.1 if dark else .55}"/></g>')
    skyline(s, 0, W, sea, 22, 74 if not m else 62, "far", 11)
    skyline(s, 0, 250 if m else 520, sea, 14, 46, "near", 7, .3 if dark else .16)
    # the bridge
    c, deck = s.c["near"], sea - 20
    px = (296,) if m else (610, 742)
    top = sea - (96 if m else 128)
    for p in px:
        for k in range(1, 9):
            for sg in (-1, 1):
                s.add(f'<path d="M{p} {top + 8 + k * 3}L{p + sg * k * (12 if m else 15)} {deck}" stroke="{c}" stroke-width="1"/>')
        s.add(f'<path d="M{p} {top}L{p - 9} {sea + 4}M{p} {top}L{p + 9} {sea + 4}" stroke="{c}" stroke-width="4.5" stroke-linecap="round"/>'
              f'<circle class="bc" cx="{p}" cy="{top - 3}" r="2.5" fill="{s.c["rose"]}"/>')
    bx = 180 if m else 470
    s.add(f'<path d="M{bx} {deck}H{W}" stroke="{c}" stroke-width="5"/>')
    for q in range(bx + 14, W, 44):
        s.add(f'<path d="M{q} {deck}V{sea + 4}" stroke="{c}" stroke-width="3"/>')
    for i in range(4):
        rev = i % 2
        s.add(f'<circle class="car{rev}" style="animation-delay:-{i * 3.7:.1f}s" cx="0" cy="{deck - 5 + rev * 1.5}" r="1.9" fill="{s.c["rose" if rev else "lamp"]}"/>')
    # the sea
    s.grad("sea", (0, "sea1", 1), (1, "sea2", 1))
    s.add(f'<rect y="{sea}" width="{W}" height="{H - sea}" fill="url(#sea)"/>')
    for i in range(7):
        w = 58 - i * 5
        s.add(f'<rect class="rf{i % 3}" x="{ox - w / 2}" y="{sea + 8 + i * 12}" width="{w}" height="2.6" rx="1.3" fill="{s.c["orb"]}" opacity="{.5 - i * .05:.2f}"/>')
    for i, (dy, o) in enumerate(((22, .5), (46, .65), (72, .85))):
        d = f"M-120 {sea + dy}" + "".join("q15 -7 30 0t30 0" for _ in range(W // 60 + 5)) + f"V{H + 4}H-120Z"
        s.add(f'<path class="wv{i}" d="{d}" fill="{s.c["sea2"]}" opacity="{o}"/>')
    bxx, byy = (92, sea + 44) if m else (330, sea + 42)
    s.add(f'<g class="boat"><path d="M{bxx - 22} {byy}h44l-7 11h-30Z" fill="{"#7d6a80" if dark else s.c["near"]}"/><path d="M{bxx} {byy - 3}v-32l19 28ZM{bxx - 3} {byy - 3}v-24l-14 20Z" fill="{s.c["orb"]}" opacity=".85"/>'
          f'<circle cx="{bxx + 16}" cy="{byy - 5}" r="2.4" fill="{s.c["lamp"]}"/></g>')
    x = 28 if m else 44
    s.text(x, 78 if m else 92, "Hi, I'm Sameer", 38 if m else 58, "text", "b")
    s.text(x, 112 if m else 128, "I break things safely,", 18 if m else 21, "text")
    s.text(x, 135 if m else 154, "then build them better.", 18 if m else 21, "text")
    s.css.append(
        "@keyframes tw{50%{opacity:.15}}" + "".join(f".st{i}{{animation:tw {4 + i * 1.3}s {i * .7}s ease-in-out infinite}}" for i in range(4)) +
        "@keyframes wi{0%,70%{opacity:.8}80%,95%{opacity:.12}}" + "".join(f".w{i}{{animation:wi {11 + i * 4}s {i * 2.1}s infinite}}" for i in range(5)) +
        "@keyframes cl{to{transform:translateX(38px)}}.cl0{animation:cl 26s ease-in-out infinite alternate}.cl1{animation:cl 34s ease-in-out infinite alternate-reverse}"
        f"@keyframes c0{{from{{transform:translateX({bx}px)}}to{{transform:translateX({W + 10}px)}}}}@keyframes c1{{from{{transform:translateX({W + 10}px)}}to{{transform:translateX({bx}px)}}}}"
        ".car0{animation:c0 15s linear infinite}.car1{animation:c1 17s linear infinite}.bc{animation:tw 2.8s infinite}"
        "@keyframes wv{to{transform:translateX(60px)}}.wv0{animation:wv 13s linear infinite}.wv1{animation:wv 9s linear infinite reverse}.wv2{animation:wv 7s linear infinite}"
        "@keyframes rf{50%{transform:translateX(5px);opacity:.2}}.rf0{animation:rf 4s ease-in-out infinite}.rf1{animation:rf 5.2s ease-in-out infinite}.rf2{animation:rf 3.4s ease-in-out infinite}"
        f".boat{{transform-origin:{bxx}px {byy + 6}px;animation:bo 6s ease-in-out infinite}}@keyframes bo{{0%,100%{{transform:rotate(-2.5deg)}}50%{{transform:translateY(3px) rotate(2.5deg)}}}}")
    return s


def piece(kind):
    ring = {"red": "#e0a3a9", "blue": "#93bcd6"}
    fill = {"red": "#c67c84", "blue": "#6397b8"}
    who = kind.split("-")[0]
    svg = '<rect x="1.5" y="1.5" width="45" height="45" rx="11" fill="#333b47"/>'
    if who == "empty":
        svg += '<circle cx="24" cy="24" r="16" fill="#262c35"/>'
    else:
        svg += f'<circle cx="24" cy="24" r="16" fill="{fill[who]}" stroke="{ring[who]}" stroke-width="2"/>'
        svg += ('<path d="m18 18 12 12m0-12L18 30" stroke="#fff" stroke-opacity=".85" stroke-width="3" stroke-linecap="round"/>' if who == "red"
                else '<path d="M24 15.500l7 2.800v5.200c0 5-3 7.800-7 9.500-4-1.700-7-4.500-7-9.500v-5.200Z" fill="#fff" fill-opacity=".85"/>')
        if kind.endswith("win"):
            svg += '<rect x="2.500" y="2.500" width="43" height="43" rx="10" stroke="#e6c98f" stroke-width="3"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48" fill="none">{svg}</svg>'


def drop(n):
    s = SVG(48, 40, "dark", f"Play column {n}")
    s.add('<rect x="1.5" y="1.5" width="45" height="37" rx="11" fill="#4a7562"/>')
    s.text(24, 21, str(n), 17, "#ffffff", "b", "middle")
    s.add('<path d="m18.500 27 5.500 5 5.500-5" stroke="#fff" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round"/>')
    return s.out()


if __name__ == "__main__":
    (OUT / "game").mkdir(parents=True, exist_ok=True)
    for t in ("dark", "light"):
        for m in (False, True):
            (OUT / f"banner{'-mobile' if m else ''}-{t}.svg").write_text(banner(t, m).out(), encoding="utf-8")
    for k in ("empty", "red", "blue", "red-win", "blue-win"):
        (OUT / "game" / f"{k}.svg").write_text(piece(k), encoding="utf-8")
    for n in range(1, 8):
        (OUT / "game" / f"drop-{n}.svg").write_text(drop(n), encoding="utf-8")
