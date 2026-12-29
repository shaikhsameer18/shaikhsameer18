"""Tiny SVG kit, standard library only. Text is drawn as outlines, so all eleven fonts work everywhere."""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
GLYPHS = json.loads((HERE / "glyphs.json").read_text(encoding="utf-8"))
ICONS = json.loads((HERE / "icons.json").read_text(encoding="utf-8"))
RED, YEL, BLU, GRN, PNK = SPRINKLE = ["#ff3b30", "#ffcc00", "#2f7bff", "#00c26e", "#ff5fa8"]


class SVG:
    def __init__(self, w, h, theme, title, r=0, clear=False):
        self.clear = clear
        self.w, self.h, self.title, self.r = w, h, title, r
        self.bg, self.ink = ("#000", "#fff") if theme == "dark" else ("#fff", "#000")
        self.dim = "#a6a6a6" if theme == "dark" else "#555"
        self.body, self.css, self.used, self.n = [], [], {}, 0

    def add(self, s):
        self.body.append(s)

    def uid(self):
        self.n += 1
        return f"i{self.n}"

    @staticmethod
    def width(s, size, font="g"):
        return sum(GLYPHS[font][ch][0] for ch in s) * size / 1000

    def ref(self, font, ch):
        return self.used.setdefault((font, ch), f"{font}{ord(ch):x}")

    def run(self, x, y, s, size, fill, font="g", anchor="start"):
        """Text as a string, so it can be reused inside clips."""
        x -= {"start": 0, "middle": .5, "end": 1}[anchor] * self.width(s, size, font)
        out, pen = [], 0
        for ch in s:
            if GLYPHS[font][ch][1]:
                out.append(f'<use href="#{self.ref(font, ch)}" x="{pen}"/>')
            pen += GLYPHS[font][ch][0]
        return f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({size / 1000:g})">{"".join(out)}</g>'

    def text(self, x, y, s, size=16, fill=None, font="g", anchor="start"):
        self.add(self.run(x, y, s, size, fill or self.ink, font, anchor))
        return x + self.width(s, size, font)

    def mixed(self, x, y, parts):
        """[(text, size, font, colour)] on one baseline."""
        for s, size, font, fill in parts:
            x = self.text(x, y, s, size, fill, font)
        return x

    def fit(self, font, ch, x, y, w, h, fill):
        """One letter, scaled to fill a box."""
        _, _, x0, y0, x1, y1 = GLYPHS[font][ch]
        k = min(w / (x1 - x0), h / (y1 - y0))
        tx, ty = x + (w - (x1 - x0) * k) / 2 - x0 * k, y + (h - (y1 - y0) * k) / 2 - y0 * k
        return f'<use href="#{self.ref(font, ch)}" fill="{fill}" transform="translate({tx:.1f} {ty:.1f}) scale({k:.4f})"/>'

    def clip(self, shape, inner):
        i = self.uid()
        self.add(f'<clipPath id="{i}">{shape}</clipPath><g clip-path="url(#{i})">{inner}</g>')

    def sprinkle(self, x, y, i, k=1.0):
        c, a = SPRINKLE[i % 5], (i * 47) % 180
        shape = (f'<rect x="-9" y="-2.500" width="18" height="5" rx="2.500" fill="{c}"/>', f'<circle r="4.500" fill="{c}"/>',
                 f'<path d="M0-7 6.500 5h-13Z" fill="{c}"/>', f'<path d="M-12 0q4-8 8 0t8 0 8 0" stroke="{c}" stroke-width="3.500" stroke-linecap="round"/>',
                 f'<path d="M-6 0H6M0-6V6" stroke="{c}" stroke-width="4" stroke-linecap="round"/>', f'<circle r="5" stroke="{c}" stroke-width="3"/>')[i % 6]
        self.add(f'<g transform="translate({x:g} {y:g}) rotate({a}) scale({k})"><g class="sp" style="animation-delay:-{(i * 1.37) % 5:.2f}s">{shape}</g></g>')

    def back(self):
        return f'<rect width="{self.w}" height="{self.h}" fill="{self.bg}"/>'

    def out(self):
        defs = "".join(f'<path id="{gid}" d="{GLYPHS[f][ch][1]}"/>' for (f, ch), gid in self.used.items())
        css = "".join(self.css) + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
        if any('class="sp"' in b for b in self.body):
            css = ".sp{animation:sp 5s ease-in-out infinite}@keyframes sp{0%,100%{transform:none}30%{transform:translateY(-7px) rotate(70deg)}60%{transform:scale(.55) rotate(150deg)}}" + css
        t = self.title.replace("&", "&amp;").replace("<", "&lt;")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" fill="none" role="img">'
                f'<title>{t}</title><style>{css}</style><defs>{defs}</defs><clipPath id="card"><rect width="{self.w}" height="{self.h}" rx="{self.r}"/></clipPath>'
                f'<g clip-path="url(#card)" style="isolation:isolate">{"" if self.clear else self.back()}{"".join(self.body)}</g></svg>')


def wrap(s, size, width, font="g"):
    lines, cur = [], ""
    for word in s.split():
        t = f"{cur} {word}".strip()
        if cur and SVG.width(t, size, font) > width:
            lines.append(cur)
            cur = word
        else:
            cur = t
    return lines + [cur]
