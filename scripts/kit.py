"""Tiny SVG kit, standard library only. Text is drawn as outlines, so it looks the same everywhere."""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
GLYPHS = json.loads((HERE / "glyphs.json").read_text(encoding="utf-8"))
ICONS = json.loads((HERE / "icons.json").read_text(encoding="utf-8"))

# Dusk for dark mode, a hazy morning for light mode. Low contrast shapes, readable text.
THEMES = {
    "dark": dict(bg="#22272f", panel="#2a3039", line="#3a424e", text="#d3dae3", mute="#98a4b3", sage="#93bfa5",
                 lav="#b0a8dc", sand="#dcc296", rose="#d9a0a5", sky="#8eb6d0", s1="#262b3c", s2="#3b3a55", s3="#6b5566",
                 far="#3a3a52", near="#2a2c3e", sea1="#38394f", sea2="#232938", orb="#eadfc6", lamp="#e6c98f"),
    "light": dict(bg="#edf0ec", panel="#f6f7f4", line="#cfd6cf", text="#37414c", mute="#586572", sage="#3c7056",
                  lav="#62589b", sand="#7b5c22", rose="#964b53", sky="#33657f", s1="#c9d8de", s2="#dfe1dc", s3="#efdccb",
                  far="#b9c5c9", near="#93a5ad", sea1="#b4c8cd", sea2="#9ab3ba", orb="#fbf3df", lamp="#fdf0cf"),
}


class SVG:
    def __init__(self, w, h, theme, title):
        self.w, self.h, self.c, self.title = w, h, THEMES[theme], title
        self.body, self.css, self.used = [], [], {}

    def add(self, s):
        self.body.append(s)

    @staticmethod
    def width(s, size, font="s"):
        return sum(GLYPHS[font][ch][0] for ch in s) * size / 1000

    def text(self, x, y, s, size=14, fill="text", font="s", anchor="start"):
        w = self.width(s, size, font)
        x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
        out, pen = [], 0
        for ch in s:
            adv, d = GLYPHS[font][ch]
            if d:
                gid = self.used.setdefault((font, ch), f"{font}{ord(ch):x}")
                out.append(f'<use href="#{gid}" x="{pen}"/>')
            pen += adv
        self.add(f'<g fill="{self.c.get(fill, fill)}" transform="translate({x:.1f} {y:.1f}) scale({size / 1000:g})">{"".join(out)}</g>')
        return x + w

    def rect(self, x, y, w, h, fill="panel", stroke="line", r=10):
        st = f' stroke="{self.c.get(stroke, stroke)}"' if stroke else ""
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{self.c.get(fill, fill)}"{st}/>')

    def icon(self, name, x, y, size, fill="sage", weight=1.75):
        self.add(f'<path transform="translate({x:g} {y:g}) scale({size / 24:g})" stroke="{self.c.get(fill, fill)}" '
                 f'stroke-width="{weight}" stroke-linecap="round" stroke-linejoin="round" d="{ICONS[name]}"/>')

    def grad(self, gid, *stops, x2=0, y2=1):
        st = "".join(f'<stop offset="{o}" stop-color="{self.c.get(c, c)}" stop-opacity="{a}"/>' for o, c, a in stops)
        self.add(f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{st}</linearGradient>')

    def out(self):
        defs = "".join(f'<path id="{gid}" d="{GLYPHS[f][ch][1]}"/>' for (f, ch), gid in self.used.items())
        css = "".join(self.css) + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
        t = self.title.replace("&", "&amp;").replace("<", "&lt;")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
                f'fill="none" role="img"><title>{t}</title><style>{css}</style><clipPath id="card"><rect width="{self.w}" height="{self.h}" rx="16"/></clipPath>'
                f'<defs>{defs}</defs><g clip-path="url(#card)">{"".join(self.body)}</g></svg>')


def wrap(s, size, width, font="s"):
    lines, cur = [], ""
    for word in s.split():
        t = f"{cur} {word}".strip()
        if cur and SVG.width(t, size, font) > width:
            lines.append(cur)
            cur = word
        else:
            cur = t
    return lines + [cur]
