"""Draws the banner, headings, tickers and game pieces:  python3 scripts/build.py"""
import math
import pathlib
import random
from kit import BLU, GRN, PNK, RED, SPRINKLE, SVG, YEL

OUT = pathlib.Path(__file__).parent.parent / "assets"
FLIP = [("anton", "script", "pixel"), ("abril", "glitch", "black"), ("fat", "neon", "anton"),
        ("pixel", "abril", "fat"), ("glitch", "anton", "script"), ("neon", "fat", "abril")]


def burst(cx, cy, r, n, fill, cls=""):
    pts = " ".join(f"{cx + q * math.cos(math.pi * k / n):.1f},{cy + q * math.sin(math.pi * k / n):.1f}" for k in range(2 * n) for q in [r if k % 2 else r * .74])
    return f'<polygon class="{cls}" style="transform-origin:{cx}px {cy}px" points="{pts}" fill="{fill}"/>'


def hero(t, m):
    s = SVG(*((400, 640) if m else (860, 500)), t, "SAMEER, in letters that keep changing font. I break things safely, then build them better.", 18)
    W, H, ink = s.w, s.h, s.ink
    cw, ch, gap = (112, 132, 10) if m else (124, 188, 6)
    ox, oy = (22, 26) if m else (43, 36)
    cells = [(ox + (i % 3) * (cw + gap), oy + (i // 3) * (ch + gap)) if m else (ox + i * (cw + gap), oy) for i in range(6)]
    letters = lambda i, fill: "".join(
        f'<g class="v v{k}" style="animation-delay:{k * 3 + i * .22:.2f}s">{s.fit(FLIP[i][k], "SAMEER"[i], cells[i][0] + 7, cells[i][1] + 8, cw - 14, ch - 16, fill)}</g>' for k in range(3))
    for i, (x, y) in enumerate(cells):
        s.clip(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}"/>', letters(i, ink))
    # a ball made of dots
    bx, by, R = (292, 502, 92) if m else (716, 350, 104)
    n = 13
    for a in range(-n, n + 1):
        for b in range(-n, n + 1):
            d = math.hypot(a, b) / n
            if d < 1:
                light = max(0, (-a * .5 - b * .6) / n * .75 + math.sqrt(1 - d * d) * .62)
                s.add(f'<circle class="d{(a + b) % 4}" cx="{bx + a * R / n:.1f}" cy="{by + b * R / n:.1f}" r="{.7 + light * R / n * .56:.2f}" fill="{ink}"/>')
    # the line, in five fonts
    if m:
        s.mixed(22, 346, [("I ", 26, "g", ink), ("BREAK", 40, "glitch", ink)])
        s.mixed(22, 392, [("things safely,", 31, "script", ink)])
        s.mixed(22, 442, [("then ", 26, "g", ink), ("BUILD", 25, "pixel", ink)])
        s.mixed(22, 486, [("them ", 26, "g", ink)]); s.mixed(22, 540, [("better.", 46, "abril", ink)])
    else:
        s.mixed(43, 300, [("I ", 34, "g", ink), ("BREAK", 58, "glitch", ink), (" things safely,", 42, "script", ink)])
        s.mixed(43, 374, [("then ", 34, "g", ink), ("BUILD", 36, "pixel", ink), (" them ", 34, "g", ink), ("better.", 60, "abril", ink)])
    # moving checkerboard
    q, by0 = 17, H - 51
    d = "".join(f"M{x * q} {by0 + r * q}h{q}v{q}h-{q}Z" for r in range(3) for x in range(-2, W // q + 3) if (x + r) % 2)
    s.add(f'<path class="chk" d="{d}" fill="{ink}"/>')
    # shapes that flip black and white wherever they pass
    inv = 'fill="#fff" style="mix-blend-mode:difference"'
    s.add(f'<g style="mix-blend-mode:difference"><path class="slab" d="M{W * .5} -20H{W * 2.4}V{H + 20}H{W * .5 - 120}Z" fill="#fff"/></g>'
          f'<g style="mix-blend-mode:difference"><circle class="orb" cx="{W * .3}" cy="{H * .42}" r="{58 if m else 84}" fill="#fff"/></g>')
    # colour: half of some letters, plus sprinkles
    for i, col in ((0, RED), (2, BLU), (3, YEL), (5, GRN)):
        x, y = cells[i]
        lo = (f"M{x} {y + ch * .62}L{x + cw} {y + ch * .44}V{y + ch}H{x}Z", f"M{x + cw * .5} {y}H{x + cw}V{y + ch}H{x + cw * .5}Z")[i % 2]
        s.clip(f'<path d="{lo}"/>', letters(i, col))
    s.add(burst(*((352, 330, 32) if m else (806, 262, 40)), 11, YEL, "spin"))
    s.add(s.run(*((352, 338) if m else (806, 272)), "hi!", 23 if m else 29, "#000", "script", "middle"))
    pts = [(200, 14), (390, 120), (12, 312), (250, 318), (385, 392), (180, 560), (20, 572), (352, 572), (262, 452), (150, 306)] if m else \
          [(24, 22), (300, 18), (560, 20), (840, 30), (22, 250), (470, 250), (590, 262), (612, 330), (598, 420), (660, 432), (836, 330), (820, 430), (430, 412), (230, 424), (60, 422), (330, 330), (842, 190), (700, 238)]
    for i, (x, y) in enumerate(pts):
        s.sprinkle(x, y, i, .9 if m else 1.1)
    s.css.append(
        ".v{animation:v 9s infinite}.v1,.v2{opacity:0}@keyframes v{0%{opacity:1;transform:translateY(200px)}3.500%,30%{opacity:1;transform:none}33.300%{opacity:1;transform:translateY(-200px)}33.310%,100%{opacity:0;transform:translateY(-200px)}}"
        ".v0{animation-name:v0}@keyframes v0{0%,30%{opacity:1;transform:none}33.300%{opacity:1;transform:translateY(-200px)}33.310%,96.400%{opacity:0;transform:translateY(200px)}96.410%{opacity:1;transform:translateY(200px)}100%{opacity:1;transform:none}}"
        f".slab{{animation:slab 14s ease-in-out infinite}}@keyframes slab{{0%,12%,100%{{transform:none}}45%,57%{{transform:translateX({-W * .3:.0f}px)}}80%{{transform:translateX({W * .24:.0f}px)}}}}"
        f".orb{{animation:orb 11s ease-in-out infinite}}@keyframes orb{{0%,100%{{transform:none}}25%{{transform:translate({W * .42:.0f}px,{H * .12:.0f}px)}}50%{{transform:translate({W * .18:.0f}px,{H * .36:.0f}px) scale(1.300)}}75%{{transform:translate({-W * .16:.0f}px,{H * .1:.0f}px) scale(.7)}}}}"
        f".chk{{animation:chk 1.600s linear infinite}}@keyframes chk{{to{{transform:translateX({2 * q}px)}}}}"
        ".spin{animation:spin 12s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
        "@keyframes dt{50%{opacity:.25}}" + "".join(f".d{i}{{animation:dt 3.200s {i * .4:.1f}s ease-in-out infinite}}" for i in range(4)))
    return s


def heading(t, big, big_font, small, small_font, col, seed):
    """Two fonts, two colours. The right part sits on an inverted block."""
    H, pad = 74, 18
    fs = {"pixel": 32, "neon": 46, "fat": 38, "glitch": 48, "anton": 46, "abril": 50, "black": 50}[big_font]
    ss = {"script": 34, "mono": 27, "abril": 38, "G": 32, "anton": 40}[small_font]
    w1, w2 = SVG.width(small, ss, small_font), SVG.width(big, fs, big_font)
    s = SVG(int(w1 + w2 + pad * 3 + 40), H, t, f"{small} {big}", clear=True)
    s.text(2, 50, small, ss, s.ink, small_font)
    x = w1 + 16
    s.add(f'<path d="M{x + 8:.1f} 4H{x + w2 + pad * 2 + 8:.1f}L{x + w2 + pad * 2:.1f} {H - 4}H{x:.1f}Z" fill="{s.ink}"/>')
    base = 50 if big_font != "pixel" else 53
    tx = x + pad + 3
    s.add(s.run(tx, base, big, fs, s.bg, big_font))
    s.add(f'<clipPath id="lo"><path class="cut" d="M{x:.0f} 46L{x + w2 + 60:.0f} 32V{H}H{x:.0f}Z"/></clipPath><g clip-path="url(#lo)">{s.run(tx, base, big, fs, col, big_font)}</g>')
    s.css.append(".cut{animation:cut 5s ease-in-out infinite}@keyframes cut{50%{transform:translateY(-14px)}}")
    s.sprinkle(x + w2 + pad * 2 + 22, 18, seed, .95)
    s.sprinkle(x + w2 + pad * 2 + 24, 54, seed + 3, .8)
    return s


def ticker(t, m, rows, title, h=58):
    """Bands of text sliding past each other. Each word has its own font."""
    s = SVG(400 if m else 860, h * len(rows), t, title, 10)
    for r, words in enumerate(rows):
        y, inv = r * h, r % 2 == 0
        a, b = (s.ink, s.bg) if inv else (s.bg, s.ink)
        s.add(f'<rect y="{y}" width="{s.w}" height="{h}" fill="{a}"/>')
        x, inner, keep = 0, "", s.body
        s.body = []
        for i, (word, font) in enumerate(words):
            size = {"pixel": 21, "neon": 31, "fat": 26, "glitch": 32, "anton": 33, "abril": 33, "black": 36, "script": 29, "mono": 27, "G": 30}[font]
            col = SPRINKLE[(i + r * 2) % 5]
            s.text(x, y + h / 2 + size * (.36 if font != "pixel" else .5), word, size, b, font)
            x += s.width(word, size, font) + 24
            s.add(f'<g transform="translate({x:.1f} {y + h / 2})"><path class="ts" d="M0-11 3-3 11 0 3 3 0 11-3 3-11 0-3-3Z" fill="{col}"/></g>')
            x += 28
        inner, s.body = "".join(s.body), keep
        reps = math.ceil(s.w / x) + 1
        cls = f"tk{r}"
        s.add(f'<g class="{cls}">' + "".join(f'<g transform="translate({k * x:.1f} 0)">{inner}</g>' for k in range(reps)) + "</g>")
        fr, to = (0, -x) if r % 2 == 0 else (-x, 0)
        s.css.append(f".{cls}{{animation:{cls} {x / 42:.1f}s linear infinite}}@keyframes {cls}{{from{{transform:translateX({fr:.1f}px)}}to{{transform:translateX({to:.1f}px)}}}}")
    s.css.append(".ts{animation:ts 6s linear infinite}@keyframes ts{to{transform:rotate(360deg)}}")
    return s


def bye(t, m):
    s = SVG(*((400, 210) if m else (860, 230)), t, "Say hi. Send me an email.", 18)
    W, H = s.w, s.h
    k = .52 if m else 1
    y = 132 if m else 158
    x = s.text(22 if m else 40, y, "SAY", 170 * k, s.ink, "anton")
    s.text(x + 26 * k, y, "Hi!", 176 * k, s.ink, "abril")
    s.text(24 if m else 44, H - 24, "I read every email.", 19 if m else 22, s.ink, "mono")
    s.add(f'<g style="mix-blend-mode:difference"><circle class="o1" cx="{W * .78:.0f}" cy="{H / 2:.0f}" r="{H * .62:.0f}" fill="#fff"/></g>'
          f'<g style="mix-blend-mode:difference"><circle class="o2" cx="{W * .3:.0f}" cy="{H / 2:.0f}" r="{H * .34:.0f}" fill="#fff"/></g>')
    cx, cy, r = W - (62 if m else 120), H / 2, 40 if m else 62
    s.add(burst(cx, cy, r, 12, RED, "spin"))
    s.add(f'<g transform="translate({cx} {cy}) scale({r / 62:.2f})"><rect x="-26" y="-18" width="52" height="36" rx="4" fill="#fff"/><path d="m-24-14 24 19L24-14" stroke="#000" stroke-width="4" stroke-linejoin="round"/></g>')
    for i, (px, py) in enumerate(((.06, .12), (.42, .1), (.55, .82), (.66, .2), (.95, .12), (.93, .9), (.2, .07))):
        s.sprinkle(round(W * px), round(H * py), i + 1)
    s.css.append(f".spin{{animation:spin 14s linear infinite}}@keyframes spin{{to{{transform:rotate(360deg)}}}}.o1{{animation:o1 10s ease-in-out infinite}}@keyframes o1{{50%{{transform:translateX({-W * .4:.0f}px)}}}}"
                 f".o2{{animation:o2 8s ease-in-out infinite}}@keyframes o2{{50%{{transform:translateX({W * .3:.0f}px)}}}}")
    return s


def piece(kind):
    who = kind.split("-")[0]
    b = '<rect x="1" y="1" width="46" height="46" rx="6" fill="#000" stroke="#fff" stroke-opacity=".55" stroke-width="1.500"/>'
    if who == "empty":
        b += '<circle cx="24" cy="24" r="3" fill="#fff" fill-opacity=".45"/>'
    else:
        col = RED if who == "red" else BLU
        b += f'<circle cx="24" cy="24" r="17" fill="#fff"/><path d="M12 36A17 17 0 0 0 36 12Z" fill="{col}"/>'
        b += ('<path d="m17.500 17.500 13 13m0-13-13 13" stroke="#000" stroke-width="4.500" stroke-linecap="round"/>' if who == "red"
              else '<path d="M24 13.500l8.500 3.300v6.400c0 6-3.700 9.400-8.500 11.300-4.800-1.900-8.500-5.300-8.500-11.300v-6.400Z" fill="#000"/>')
        if kind.endswith("win"):
            b += f'<rect x="2" y="2" width="44" height="44" rx="5" stroke="{YEL}" stroke-width="4"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48" fill="none">{b}</svg>'


def drop(n):
    s = SVG(48, 48, "light", f"Play column {n}", 6)
    font, col = ["anton", "abril", "pixel", "black", "fat", "glitch", "script"][n - 1], SPRINKLE[(n - 1) % 5]
    s.add('<rect x="1" y="1" width="46" height="46" rx="5" stroke="#000" stroke-width="2"/>')
    s.add(s.fit(font, str(n), 10, 6, 28, 27, "#000"))
    s.clip('<path d="M0 26 48 13V48H0Z"/>', s.fit(font, str(n), 10, 6, 28, 27, col))
    s.add('<path d="M18 38h12l-6 6Z" fill="#000"/>')
    return s.out()


HEADS = [("play", "FIREWALL", "glitch", "Beat my", "script", RED), ("night", "NIGHT SHIFT", "pixel", "Survive the", "abril", BLU),
         ("wall", "WALL", "fat", "The visitor", "mono", PNK), ("made", "MADE", "anton", "Things I", "script", GRN),
         ("tools", "Tools", "black", "My daily", "G", RED), ("year", "BLOCKS", "abril", "A year in", "mono", BLU)]
SAY = [[("BREAK IT", "glitch"), ("safely", "script"), ("BUILD IT", "anton"), ("better", "abril"), ("PLAY THE GAME", "pixel"), ("Sign the wall", "black"), ("MUMBAI", "fat")]]
KIT = [[("Burp Suite", "anton"), ("Wireshark", "script"), ("KALI LINUX", "glitch"), ("OWASP", "fat"), ("Nmap", "abril"), ("Sophos", "mono"), ("ISO 27001", "pixel")],
       [("TypeScript", "G"), ("React", "script"), ("NEXT.JS", "pixel"), ("Node.js", "anton"), ("Tailwind", "abril"), ("PYTHON", "fat"), ("Solidity", "black")],
       [("Linux", "mono"), ("DOCKER", "anton"), ("Git", "abril"), ("GitHub Actions", "script"), ("POSTMAN", "fat"), ("Vercel", "black"), ("AWS", "pixel")]]
KIT_ALT = "Tools I use: " + ", ".join(w for r in KIT for w, _ in r).title().replace("Iso", "ISO") + "."

if __name__ == "__main__":
    (OUT / "game").mkdir(parents=True, exist_ok=True)
    for f in OUT.rglob("*.svg"):
        f.unlink()
    put = lambda n, d: (OUT / f"{n}.svg").write_text(d, encoding="utf-8")
    for t in ("dark", "light"):
        for m in (False, True):
            x = f"{'-mobile' if m else ''}-{t}"
            put("hero" + x, hero(t, m).out())
            put("ticker" + x, ticker(t, m, SAY, "Break it safely. Build it better. Play the game. Sign the wall. Mumbai.").out())
            put("tools" + x, ticker(t, m, KIT, KIT_ALT, 62).out())
            put("bye" + x, bye(t, m).out())
        for i, (slug, big, bf, small, sf, col) in enumerate(HEADS):
            put(f"h-{slug}-{t}", heading(t, big, bf, small, sf, col, i).out())
    for k in ("empty", "red", "blue", "red-win", "blue-win"):
        put(f"game/{k}", piece(k))
    for n in range(1, 8):
        put(f"game/drop-{n}", drop(n))
    fs = list(OUT.rglob("*.svg"))
    print(len(fs), "graphics,", sum(f.stat().st_size for f in fs) // 1024, "KB, biggest", max((f.stat().st_size // 1024, f.name) for f in fs))
