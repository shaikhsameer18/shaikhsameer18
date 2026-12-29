"""Tiny SVG kit, standard library only. Two fonts, drawn as outlines so they look the same everywhere:
b = Hanken Grotesk ExtraBold for headlines, s = Newsreader Light for the line underneath."""
import json
import math
import pathlib
import re

HERE = pathlib.Path(__file__).parent
GLYPHS = json.loads((HERE / "glyphs.json").read_text(encoding="utf-8"))
ICONS = json.loads((HERE / "icons.json").read_text(encoding="utf-8"))
PALETTE = {
    "light": dict(ink="#16191f", dim="#57606c", line="#d5dae1", panel="#f4f6f8", blue="#2f6690", sage="#3a7760", clay="#a4553e", gold="#86661c"),
    "dark": dict(ink="#eceff4", dim="#a0a9b6", line="#2d343e", panel="#141a22", blue="#86b6dc", sage="#8cc4ab", clay="#dfa18c", gold="#d3b873"),
}


class SVG:
    def __init__(self, w, h, theme, title):
        self.w, self.h, self.title, self.c = w, h, title, PALETTE[theme]
        self.body, self.css, self.used = [], [], {}

    def add(self, s):
        self.body.append(s)

    @staticmethod
    def width(s, size, font="s"):
        return sum(GLYPHS[font][ch][0] for ch in s) * size / 1000

    def text(self, x, y, s, size, fill="ink", font="s", anchor="start", cls=""):
        x -= {"start": 0, "middle": .5, "end": 1}[anchor] * self.width(s, size, font)
        out, pen = [], 0
        for ch in s:
            if GLYPHS[font][ch][1]:
                out.append(f'<use href="#{self.used.setdefault((font, ch), f"{font}{ord(ch):x}")}" x="{pen}"/>')
            pen += GLYPHS[font][ch][0]
        c = f' class="{cls}"' if cls else ""
        self.add(f'<g{c} fill="{self.c.get(fill, fill)}" transform="translate({x:.1f} {y:.1f}) scale({size / 1000:g})">{"".join(out)}</g>')
        return x + pen * size / 1000

    def duo(self, x, y, s, size, colour):
        """Bold headline in two tones. The part in [brackets] gets the colour: "Beat my [fire]wall"."""
        for i, part in enumerate(re.split(r"[\[\]]", s)):
            x = self.text(x, y, part, size, colour if i % 2 else "ink", "b")
        return x

    def out(self):
        defs = "".join(f'<path id="{gid}" d="{GLYPHS[f][ch][1]}"/>' for (f, ch), gid in self.used.items())
        css = "".join(self.css) + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}" if self.css else ""
        t = self.title.replace("&", "&amp;").replace("<", "&lt;")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" fill="none" role="img">'
                f'<title>{t}</title>{f"<style>{css}</style>" if css else ""}<defs>{defs}</defs>{"".join(self.body)}</svg>')


def plain(s):
    return re.sub(r"[\[\]]", "", s)


def wave_ring(s, cx, cy, r, amp, petals, copies, colour, width=.8, alpha=.75, cls=""):
    """One ring of a guilloche, the fine line pattern on banknotes and certificates: a wavy circle, turned a little at a time."""
    n = petals * 10
    pts = [(math.cos(a) * q, math.sin(a) * q) for k in range(n) for a in [2 * math.pi * k / n] for q in [r + amp * math.cos(petals * a)]]
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(n):  # smooth curve through the points
        p0, p1, p2, p3 = (pts[(i + j) % n] for j in (-1, 0, 1, 2))
        d += "C" + " ".join(f"{v:.1f}" for v in (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]))
    gid = f"w{len(s.body)}"
    turns = "".join(f'<use href="#{gid}" transform="rotate({360 / petals * k / copies:.3f})"/>' for k in range(1, copies))
    s.add(f'<g transform="translate({cx} {cy})"><g{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} stroke="{s.c.get(colour, colour)}" stroke-width="{width}" stroke-opacity="{alpha}"><path id="{gid}" d="{d}Z"/>{turns}</g></g>')


def rosette(s, cx, cy, R, a="blue", b="clay", move=True):
    """The seal. Rings turn once every few minutes, slow enough to feel still."""
    f, g = ("ra", "rb") if move else ("", "")
    n = 9 if R > 100 else 4
    k = min(1, .55 + R / 400)
    wave_ring(s, cx, cy, R * .84, R * .15, 18, n, a, .8 * k + .1, .7, f)
    wave_ring(s, cx, cy, R * .56, R * .125, 12, n, b, .8 * k + .1, .7, g)
    wave_ring(s, cx, cy, R * .27, R * .14, 8, n - 1, a, .8 * k + .1, .75, f)
    if move:
        s.css.append(".ra{animation:r 200s linear infinite}.rb{animation:r 160s linear infinite reverse}@keyframes r{to{transform:rotate(360deg)}}")
