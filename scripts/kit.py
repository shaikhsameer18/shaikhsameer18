"""Tiny SVG kit. Standard library only.

Text is drawn as outlines, so every graphic looks the same on every device
and never depends on a font or image host being online.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
GLYPHS = json.loads((HERE / "glyphs.json").read_text(encoding="utf-8"))
ICONS = json.loads((HERE / "icons.json").read_text(encoding="utf-8"))

THEMES = {
    "dark": dict(bg="#0c0d10", panel="#15171c", line="#2b2e37", soft="#1c1f26", text="#f4f0e6", mute="#a8a397",
                 gold="#efbd4e", green="#45d695", red="#ff6d5a", orange="#ff9d45", blue="#86adff", ink="#171307"),
    "light": dict(bg="#fbf8f0", panel="#ffffff", line="#ddd4bf", soft="#f2ecdd", text="#1b1a17", mute="#655e4f",
                  gold="#8a5f00", green="#0b7449", red="#b8321f", orange="#a34c00", blue="#2b55b8", ink="#ffffff"),
}
RISK = {"Critical": "red", "High": "orange", "Medium": "gold", "Low": "green"}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class SVG:
    def __init__(self, w, h, theme, title):
        self.w, self.h, self.c, self.title = w, h, THEMES[theme], title
        self.body, self.css, self.used = [], [], {}

    def add(self, s):
        self.body.append(s)

    @staticmethod
    def width(s, size, font="s", track=0):
        return sum(GLYPHS[font][ch][0] for ch in s) * size / 1000 + track * max(len(s) - 1, 0)

    def text(self, x, y, s, size=13, fill="text", font="s", anchor="start", track=0, cls=""):
        w = self.width(s, size, font, track)
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        k = size / 1000
        out, pen = [], 0
        for ch in s:
            adv, d = GLYPHS[font][ch]
            if d:
                gid = self.used.setdefault((font, ch), f"{font}{ord(ch):x}")
                out.append(f'<use href="#{gid}" x="{pen:.0f}"/>')
            pen += adv + track / k
        attr = f' class="{cls}"' if cls else ""
        self.add(f'<g{attr} fill="{self.c.get(fill, fill)}" '
                 f'transform="translate({x:.1f} {y:.1f}) scale({k:g})">{"".join(out)}</g>')
        return x + w

    def rect(self, x, y, w, h, fill="panel", stroke="line", r=8, extra=""):
        f = self.c.get(fill, fill)
        st = f' stroke="{self.c.get(stroke, stroke)}"' if stroke else ""
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{f}"{st}{extra}/>')

    def hline(self, x1, x2, y, extra=""):
        self.add(f'<path d="M{x1} {y}H{x2}" stroke="{self.c["line"]}"{extra}/>')

    def icon(self, name, x, y, size, fill="gold", weight=1.75):
        solid, d = ICONS[name]
        c = self.c.get(fill, fill)
        paint = f'fill="{c}"' if solid else (f'stroke="{c}" stroke-width="{weight}" stroke-linecap="round" '
                                             'stroke-linejoin="round"')
        self.add(f'<path transform="translate({x:g} {y:g}) scale({size / 24:g})" {paint} d="{d}"/>')

    def badge(self, name, x, y, size=40, col="gold"):
        """An icon in a tinted tile."""
        c = self.c[col]
        self.add(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size * .25:g}" fill="{c}" '
                 f'fill-opacity=".13" stroke="{c}" stroke-opacity=".45"/>')
        k = size * .56
        self.icon(name, x + (size - k) / 2, y + (size - k) / 2, k, col)

    def frame(self, r=14, crop=True):
        self.rect(.5, .5, self.w - 1, self.h - 1, "bg", "line", r)
        if crop:  # registration marks, like a printed audit file
            w, h, g = self.w, self.h, 14
            d = "".join(f"M{x} {y}h{a}M{x} {y}v{b}" for x, y, a, b in
                        ((g, g, 9, 9), (w - g, g, -9, 9), (g, h - g, 9, -9), (w - g, h - g, -9, -9)))
            self.add(f'<path d="{d}" stroke="{self.c["mute"]}" stroke-opacity=".55"/>')

    def head(self, x, y, title, sub="", size=30):
        self.text(x, y, title, size, "text", "d")
        if sub:
            self.text(x, y + 22, sub, 13.5, "mute")

    def out(self):
        defs = "".join(f'<path id="{gid}" d="{GLYPHS[f][ch][1]}"/>' for (f, ch), gid in self.used.items())
        css = "".join(self.css)
        if css:
            css += "@media (prefers-reduced-motion:reduce){*{animation:none!important}.pk{display:none}}"
        style = f"<style>{css}</style>" if css else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" fill="none" role="img"><title>{esc(self.title)}</title>'
                f'{style}<defs>{defs}</defs>{"".join(self.body)}</svg>')


def wrap(s, size, width, font="s"):
    lines, cur = [], ""
    for word in s.split():
        t = f"{cur} {word}".strip()
        if SVG.width(t, size, font) > width and cur:
            lines.append(cur)
            cur = word
        else:
            cur = t
    return lines + [cur]
