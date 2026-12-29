"""Draws the banner, headings, tools and game pieces:  python3 scripts/build.py"""
import pathlib
from kit import PALETTE, SVG, plain, rosette

OUT = pathlib.Path(__file__).parent.parent / "assets"


def hero(t, m):
    """The name in two tones. Every few seconds the colour quietly takes one letter more, or one less."""
    s = SVG(*((400, 520) if m else (860, 360)), t, "Sameer. I break things safely, then build them better.")
    rosette(s, *((200, 372, 142) if m else (704, 180, 154)))
    size = 118 if m else 144
    x, y = (0, 96) if m else (0, 168)
    for i, ch in enumerate("Sameer"):
        end = s.text(x, y, ch, size, "ink", "b") if i else x + s.width(ch, size, "b")
        if i < 3:
            s.text(x, y, ch, size, "blue", "b", cls=("", "l1", "l2")[i])
        x = end
    for i, line in enumerate(("I break things safely,", "then build them better.")):
        s.text(3 if m else 6, (142 if m else 228) + i * (36 if m else 44), line, 32 if m else 38, "dim")
    s.css.append(".l1{animation:l1 24s ease-in-out infinite}.l2{animation:l2 24s ease-in-out infinite}"
                 "@keyframes l1{0%,68%{opacity:1}75%,93%{opacity:0}100%{opacity:1}}@keyframes l2{0%,43%{opacity:1}50%,93%{opacity:0}100%{opacity:1}}")
    return s


def heading(t, big, small, col):
    """Bold headline on top, light serif line under it."""
    s = SVG(int(max(SVG.width(plain(big), 38, "b"), SVG.width(small, 23))) + 6, 84, t, f"{plain(big)}. {small}")
    s.duo(0, 38, big, 38, col)
    s.text(1, 70, small, 23, "dim")
    return s


def tools(t, m):
    s = SVG(400 if m else 860, 330 if m else 186, t, TOOLS_ALT)
    y = 0
    for i, (label, col, lines) in enumerate(TOOLS):
        if i:
            s.add(f'<path d="M0 {y + .5}H{s.w}" stroke="{s.c["line"]}"/>')
        if m:
            s.duo(0, y + 34, label, 21, col)
            for k, line in enumerate(lines):
                s.text(0, y + 62 + k * 27, line, 20.5, "dim")
            y += 110
        else:
            s.duo(0, y + 39, label, 23, col)
            s.text(150, y + 39, ", ".join(lines), 24, "dim")
            y += 62
    return s


def bye(t, m):
    s = SVG(*((400, 200) if m else (860, 210)), t, "Say hello. I read every email.")
    s.add(f'<clipPath id="f"><rect width="{s.w}" height="{s.h}"/></clipPath><g clip-path="url(#f)">')
    rosette(s, *((330, 190, 120) if m else (700, 190, 168)), "sage", "gold")
    s.add("</g>")
    s.duo(0, 92 if m else 104, "Say [hel]lo.", 62 if m else 84, "sage")
    s.text(2 if m else 4, 134 if m else 156, "I read every email.", 27 if m else 32, "dim")
    return s


def piece(kind):
    """Mid tones that sit well on both the light and the dark page."""
    who = kind.split("-")[0]
    b = '<rect x="2" y="2" width="44" height="44" rx="10" fill="#7d8896" fill-opacity=".13"/>'
    if who == "empty":
        b += '<circle cx="24" cy="24" r="2.500" fill="#7d8896" fill-opacity=".6"/>'
    else:
        b += f'<circle cx="24" cy="24" r="14.500" fill="{"#c4775e" if who == "red" else "#4f86b3"}"/>'
        if who == "blue":
            b += '<circle cx="24" cy="24" r="8.500" stroke="#fff" stroke-opacity=".75" stroke-width="1.500"/>'
        if kind.endswith("win"):
            b += '<rect x="3.500" y="3.500" width="41" height="41" rx="9" stroke="#b8963e" stroke-width="2.500"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="48" height="48" fill="none">{b}</svg>'


def drop(n):
    s = SVG(48, 48, "light", f"Play column {n}")
    s.text(24, 27, str(n), 21, "#5b8fba", "b", "middle")
    s.add('<path d="m19 35 5 5 5-5" stroke="#7d8896" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    return s.out()


HEADS = [("play", "Beat my [fire]wall", "Connect four in a row before it does.", "blue"),
         ("night", "Survive the [nig]ht shift", "One alert at 2 a.m. What would you do?", "clay"),
         ("wall", "The [vis]itor wall", "Leave a stamp beside your name.", "sage"),
         ("made", "Things I [ma]de", "Open one, or try it right now.", "gold"),
         ("tools", "My [to]olkit", "What I reach for most days.", "blue"),
         ("year", "A [ye]ar of work", "Each circle is a week. Bigger means busier.", "clay")]
TOOLS = [("[Sec]urity", "blue", ["Burp Suite, Wireshark, Kali Linux", "Nmap, OWASP, Sophos"]),
         ("[Bu]ild", "sage", ["TypeScript, React, Next.js, Node.js", "Tailwind, Python, Solidity"]),
         ("[Sh]ip", "clay", ["Linux, Docker, Git, GitHub Actions", "Postman, Vercel, AWS"])]
TOOLS_ALT = " ".join(f"{plain(a)}: {', '.join(c)}." for a, _, c in TOOLS)

if __name__ == "__main__":
    (OUT / "game").mkdir(parents=True, exist_ok=True)
    for f in OUT.rglob("*.svg"):
        f.unlink()
    put = lambda n, d: (OUT / f"{n}.svg").write_text(d, encoding="utf-8")
    for t in PALETTE:
        for m in (False, True):
            for name, draw in (("hero", hero), ("tools", tools), ("bye", bye)):
                put(f"{name}{'-mobile' if m else ''}-{t}", draw(t, m).out())
        for slug, big, small, col in HEADS:
            put(f"h-{slug}-{t}", heading(t, big, small, col).out())
    for k in ("empty", "red", "blue", "red-win", "blue-win"):
        put(f"game/{k}", piece(k))
    for n in range(1, 8):
        put(f"game/drop-{n}", drop(n))
    fs = list(OUT.rglob("*.svg"))
    print(len(fs), "graphics,", sum(f.stat().st_size for f in fs) // 1024, "KB")
