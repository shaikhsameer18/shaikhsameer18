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
    "dark": dict(bg="#060b14", panel="#0b1424", line="#1b3049", grid="#0d1a2b", text="#e3eef8",
                 mute="#8ba0b6", cyan="#22d3ff", green="#19f0a0", purple="#a58bff",
                 amber="#ffb938", red="#ff7185", btn="#22d3ff", btntext="#04111c"),
    "light": dict(bg="#f7fafc", panel="#ffffff", line="#cfdce7", grid="#eaf1f6", text="#0c1a29",
                  mute="#4d6176", cyan="#00719f", green="#08764a", purple="#6440c4",
                  amber="#8f5600", red="#bd2440", btn="#00719f", btntext="#ffffff"),
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class SVG:
    def __init__(self, w, h, theme, title):
        self.w, self.h, self.c, self.title = w, h, THEMES[theme], title
        self.body, self.css, self.used = [], [], {}

    def add(self, s):
        self.body.append(s)

    @staticmethod
    def width(s, size, font="m", track=0):
        return sum(GLYPHS[font][ch][0] for ch in s) * size / 1000 + track * max(len(s) - 1, 0)

    def text(self, x, y, s, size=13, fill="text", font="m", anchor="start", track=0, cls=""):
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

    def icon(self, name, x, y, size, fill="cyan"):
        self.add(f'<path transform="translate({x:g} {y:g}) scale({size / 24:g})" '
                 f'fill="{self.c.get(fill, fill)}" d="{ICONS[name]}"/>')

    def frame(self, r=12):
        self.rect(.5, .5, self.w - 1, self.h - 1, "bg", "line", r)

    def titlebar(self, left, right="", h=34):
        self.add(f'<path d="M1 {h}H{self.w - 1}" stroke="{self.c["line"]}"/>')
        for i, col in enumerate(("red", "amber", "green")):
            self.add(f'<circle cx="{18 + i * 14}" cy="{h / 2}" r="4" fill="{self.c[col]}" opacity=".85"/>')
        self.text(68, h / 2 + 4, left, 11.5, "mute")
        if right:
            self.text(self.w - 16, h / 2 + 4, right, 11.5, "green", anchor="end")

    def out(self):
        defs = "".join(f'<path id="{gid}" d="{GLYPHS[f][ch][1]}"/>' for (f, ch), gid in self.used.items())
        css = "".join(self.css)
        if css:
            css += "@media (prefers-reduced-motion:reduce){*{animation:none!important}.pk{display:none}}"
        style = f"<style>{css}</style>" if css else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" fill="none" role="img"><title>{esc(self.title)}</title>'
                f'{style}<defs>{defs}</defs>{"".join(self.body)}</svg>')


def wrap(s, size, width, font="m"):
    lines, cur = [], ""
    for word in s.split():
        t = f"{cur} {word}".strip()
        if SVG.width(t, size, font) > width and cur:
            lines.append(cur)
            cur = word
        else:
            cur = t
    return lines + [cur]
