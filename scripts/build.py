"""Draws the banner, headings, tech stack, project cards and buttons:  python3 scripts/build.py

Standard library only. Text is drawn as outlines: b = Sora Bold for headlines, r and m = Manrope for the lines underneath.
Words in [brackets] take the second colour.
"""
import json
import math
import os
import pathlib
import re

HERE = pathlib.Path(__file__).parent
OUT = HERE.parent / "assets"
GLYPHS, LOGOS, ICONS = (json.loads((HERE / f"{n}.json").read_text(encoding="utf-8")) for n in ("glyphs", "logos", "icons"))
PALETTES = {
 "emerald": {"light": dict(ink="#12262a", dim="#50666a", line="#d3e3df", tile="#f2f8f6", accent="#0c7a69", page="#ffffff", b1="#0a3a3a", b2="#0f6b5e", b3="#2a9d84", two="#f6d79b"),
             "dark": dict(ink="#e9f3f0", dim="#9db3ae", line="#22383a", tile="#111d21", accent="#63cdb4", page="#0d1117", b1="#0a2c2e", b2="#0d5148", b3="#1f7d69", two="#f6d79b")},
 "navy": {"light": dict(ink="#14233b", dim="#54637a", line="#d6dfeb", tile="#f4f7fb", accent="#b4552d", page="#ffffff", b1="#0f1f3a", b2="#1d3a63", b3="#33608f", two="#ffb48a"),
          "dark": dict(ink="#ebf0f8", dim="#a0adc0", line="#26334a", tile="#121a28", accent="#f2a27c", page="#0d1117", b1="#0f1c33", b2="#1a3355", b3="#2b5178", two="#ffb48a")},
 "graphite": {"light": dict(ink="#1c1d21", dim="#5e6068", line="#dfe0e4", tile="#f7f7f8", accent="#9a6a08", page="#ffffff", b1="#17181c", b2="#26282e", b3="#3d4048", two="#f0c25e"),
              "dark": dict(ink="#f1f1f3", dim="#a6a8b0", line="#2c2f37", tile="#16181e", accent="#e5b95a", page="#0d1117", b1="#1a1c21", b2="#282b32", b3="#3b3f49", two="#f0c25e")},
}
# To try another look:  PAL=navy python3 scripts/build.py
THEMES = PALETTES[os.environ.get("PAL", "emerald")]


class SVG:
    def __init__(self, w, h, t, title):
        self.w, self.h, self.title, self.c, self.t = w, h, title, THEMES[t], t
        self.body, self.css, self.used, self.defs = [], "", {}, ""

    def add(self, s):
        self.body.append(s)

    @staticmethod
    def width(s, size, font="r"):
        return sum(GLYPHS[font][c][0] for c in s) * size / 1000

    def text(self, x, y, s, size, fill="ink", font="r", anchor="start"):
        """Draws one line. [Bracketed] letters get the accent, or the colour named after a bar: fill="ink|#fc0"."""
        fill, _, second = fill.partition("|")
        plain = re.sub(r"[\[\]]", "", s)
        x -= {"start": 0, "middle": .5, "end": 1}[anchor] * self.width(plain, size, font)
        for i, part in enumerate(re.split(r"[\[\]]", s)):
            col, pen, out = (second or "accent") if i % 2 else fill, 0, []
            for ch in part:
                adv, d = GLYPHS[font][ch]
                if d:
                    out.append(f'<use href="#{self.used.setdefault((font, ch), f"{font}{ord(ch):x}")}" x="{pen}"/>')
                pen += adv
            if out:
                self.add(f'<g fill="{self.c.get(col, col)}" transform="translate({x:.1f} {y:.1f}) scale({size / 1000:g})">{"".join(out)}</g>')
            x += pen * size / 1000
        return x

    def logo(self, name, cx, cy, box):
        w, h, body = LOGOS[name]
        k = min(box / w, box / h)
        if name == "aws" and self.t == "dark":
            body = body.replace("#252f3e", self.c["ink"]).replace("#252F3E", self.c["ink"])
        if name == "socketio" and self.t == "dark":
            body = re.sub("#fff(?:fff)?|white", self.c["tile"], body, flags=re.I)
        if name == "github":
            body = body.replace("#161614", self.c["ink"])
        self.add(f'<g transform="translate({cx - w * k / 2:.2f} {cy - h * k / 2:.2f}) scale({k:.5f})" fill="#000">{body.replace("INK", self.c["ink"])}</g>')

    def icon(self, name, x, y, size, col="accent"):
        self.add(f'<g transform="translate({x:.1f} {y:.1f}) scale({size / 24:.4f})" stroke="{self.c.get(col, col)}" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')

    def box(self, x, y, w, h, r, fill="tile", stroke="line"):
        self.add(f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="{r}" fill="{self.c[fill]}" stroke="{self.c[stroke]}"/>')

    def save(self, name):
        glyphs = "".join(f'<path id="{i}" d="{GLYPHS[f][c][1]}"/>' for (f, c), i in self.used.items())
        css = f"<style>{self.css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>" if self.css else ""
        t = self.title.replace("&", "&amp;")
        (OUT / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" fill="none" role="img">'
                                         f"<title>{t}</title>{css}<defs>{glyphs}{self.defs}</defs>{''.join(self.body)}</svg>", encoding="utf-8")


def wave(w, base, amp, length, bottom):
    """A smooth wave two periods wider than the picture, so it can slide without a seam."""
    d, x, up = f"M{-length} {base}", -length, 1
    while x < w + length:
        d += f"q{length / 4:.0f} {-amp * up} {length / 2:.0f} 0"
        x, up = x + length / 2, -up
    return f"{d}V{bottom}H{-length}Z"


def banner(t, m, foot=False):
    w, h = (400, 70 if foot else 216) if m else (860, 84 if foot else 230)
    s = SVG(w, h, t, "" if foot else "Sameer Ahmed Shaikh. Cybersecurity Analyst. AppSec, GRC and SOC.")
    stops = [s.c["b1"], s.c["b2"], s.c["b3"]]
    s.defs = ('<linearGradient id="g" x1="0" y1="0" x2="1" y2=".25">' + "".join(f'<stop offset="{i / 2}" stop-color="{c}"/>' for i, c in enumerate(stops[::-1] if foot else stops))
              + f'</linearGradient><radialGradient id="l" cx=".82" cy="0" r=".7"><stop stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
              f'<pattern id="d" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#fff" fill-opacity=".1"/></pattern><clipPath id="c"><rect width="{w}" height="{h}" rx="{0 if foot else 14}"/></clipPath>')
    long = 400 if m else 860
    waves = f'<path class="w1" d="{wave(w, h - 38, 22, long, h + 40)}" fill="{s.c["page"]}" fill-opacity=".3"/><path class="w2" d="{wave(w, h - 20, 18, long, h + 40)}" fill="{s.c["page"]}"/>'
    if foot:
        s.add(f'<g clip-path="url(#c)"><g transform="matrix(1 0 0 -1 0 {h})"><rect width="{w}" height="{h}" fill="url(#g)"/>{waves}</g></g>')
    else:
        s.add(f'<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="url(#g)"/><rect width="{w}" height="{h}" fill="url(#l)"/><rect width="{w}" height="{h}" fill="url(#d)"/>{waves}</g>')
        two = f"#ffffff|{s.c['two']}"
        if m:
            s.text(200, 66, "[Sam]eer Ahmed", 34, two, "b", "middle")
            s.text(200, 106, "[Sha]ikh", 34, two, "b", "middle")
            s.text(200, 138, "Cybersecurity Analyst", 17, "#ffffff", "r", "middle")
            s.text(200, 160, "AppSec · GRC · SOC", 15, "#ffffff", "r", "middle")
        else:
            s.text(430, 98, "[Sam]eer Ahmed [Sha]ikh", 52, two, "b", "middle")
            s.text(430, 138, "Cybersecurity Analyst  ·  AppSec  ·  GRC  ·  SOC", 20, "#ffffff", "r", "middle")
    s.css = f".w1{{animation:w 16s linear infinite}}.w2{{animation:w 24s linear infinite reverse}}@keyframes w{{from{{transform:translateX(0)}}to{{transform:translateX({long}px)}}}}"
    return s


def heading(t, icon, label):
    plain = re.sub(r"[\[\]]", "", label)
    s = SVG(int(SVG.width(plain, 25, "b")) + 54, 40, t, plain)
    s.box(0, 1, 38, 38, 10)
    s.icon(icon, 8, 9, 22)
    s.text(50, 29, label, 25, "ink", "b")
    return s


def stack(t, m):
    names = "; ".join(re.sub(r"[\[\]]", "", a) + ": " + ", ".join(x[-1] if isinstance(x, tuple) else x for x in b) for a, b in STACK)
    per, pitch, tile = (4, 99, 58) if m else (7, 101, 58)
    rows = [(a, b, 1 if isinstance(b[0], str) else math.ceil(len(b) / per)) for a, b in STACK]
    hs = [((44 + (98 if isinstance(b[0], str) else r * 96)) if m else (70 if isinstance(b[0], str) else 108)) for a, b, r in rows]
    s = SVG(400 if m else 860, sum(hs) + 2, t, names)
    y = 1
    for i, ((label, items, _), h) in enumerate(zip(rows, hs)):
        if i:
            s.add(f'<path d="M0 {y - .5}H{s.w}" stroke="{s.c["line"]}"/>')
        s.text(2, y + (30 if m else h / 2 + 6), label, 18, "ink", "b")
        if isinstance(items[0], str):
            x, yy = (0, y + 44) if m else (142, y + h / 2 - 17)
            for word in items:
                w = s.width(word, 15, "m") + 28
                if x + w > s.w:
                    x, yy = (0 if m else 142), yy + 44
                s.box(x, yy, w, 34, 17)
                s.text(x + w / 2, yy + 22.500, word, 15, "ink", "m", "middle")
                x += w + 9
        else:
            for k, (logo, name) in enumerate(items):
                cx = (k % per) * pitch + (tile / 2 + 21 if m else 142 + tile / 2 + 8)
                cy = y + (44 if m else 13) + (k // per) * 96 + tile / 2
                s.box(cx - tile / 2, cy - tile / 2, tile, tile, 15)
                s.logo(logo, cx, cy, 33)
                s.text(cx, cy + tile / 2 + 18, name, 13, "dim", "m", "middle")
        y += h
    return s


def project(t, icon, title, lines, logos, note):
    plain = re.sub(r"[\[\]]", "", title)
    s = SVG(415, 186, t, f"{plain}. {' '.join(lines)}")
    s.box(0, 0, 415, 186, 16)
    s.icon(icon, 22, 24, 26)
    s.text(60, 45, title, 23, "ink", "b")
    for i, line in enumerate(lines):
        s.text(22, 82 + i * 23, line, 16, "dim")
    x = 22
    for n in logos:
        s.logo(n, x + 12, 150, 24)
        x += 36
    if not logos:
        for word in ("ISO 27001", "DPDP", "Excel"):
            x = s.text(x, 155, word, 14.500, "ink", "m") + 16
    s.text(369, 155, note, 14.500, "accent", "m", "end")
    s.icon("arrow-up-right", 374, 141, 19)
    return s


def button(t, logo, label, sub=""):
    w = int(max(SVG.width(label, 16, "m"), SVG.width(sub, 13))) + 72
    h = 58 if sub else 46
    s = SVG(w, h, t, f"{label}. {sub}" if sub else label)
    s.box(0, 0, w, h, 13)
    (s.icon(logo, 16, h / 2 - 12, 24) if logo in ICONS else s.logo(logo, 28, h / 2, 23))
    s.text(52, 25 if sub else 29, label, 16, "ink", "m")
    if sub:
        s.text(52, 44, sub, 13, "dim")
    return s


HEADS = [("about", "user-shield", "[Abo]ut Me"), ("certs", "certificate", "[Cert]ifications & Learning"), ("stack", "stack-2", "[Tech] Stack"),
         ("projects", "folders", "[Fea]tured Projects"), ("blogs", "pencil", "[Blo]gs & Writeups"), ("activity", "chart-line", "[Contri]bution Activity"),
         ("education", "school", "[Edu]cation"), ("connect", "world-www", "[Con]nect With Me")]
STACK = [("[Sec]urity", [("nmap", "Nmap"), ("wireshark", "Wireshark"), ("burpsuite", "Burp Suite"), ("owasp", "OWASP"), ("openvpn", "OpenVPN"), ("kali", "Kali Linux")]),
         ("[GR]C", ["SEBI CSCRF", "ISO 27001", "NIST CSF 2.0", "DPDP Act 2023", "RARTP / TPRA"]),
         ("[We]b", [("nextjs", "Next.js"), ("react", "React"), ("tailwind", "Tailwind"), ("nodejs", "Node.js"), ("html5", "HTML5"), ("css", "CSS")]),
         ("[Lang]uages", [("python", "Python"), ("javascript", "JavaScript"), ("typescript", "TypeScript"), ("java", "Java")]),
         ("[Plat]forms", [("aws", "AWS"), ("linux", "Linux"), ("windows", "Windows"), ("git", "Git"), ("github", "GitHub"), ("docker", "Docker"), ("postman", "Postman")])]
PROJECTS = [("grc-lab", "file-check", "[GRC] Lab", ["ISO 27001 and DPDP audit kits, built around", "a made-up company. Free to fork and reuse."], [], "View kits"),
            ("codecollab", "code", "[Code]Collab", ["Code together in one live room, with an", "editor, whiteboard and chat."], ["react", "typescript", "socketio"], "View code"),
            ("imposter", "spy", "[Imposter]Game", ["A multiplayer bluffing game. Find the", "imposter before they blend in."], ["react", "typescript", "tailwind"], "View code"),
            ("nextlife", "plant-2", "[Next]Life", ["A web app for managing your personal life", "in one place. Works offline."], ["nextjs", "typescript", "tailwind"], "View code")]
BUTTONS = [("iso", "certificate", "ISO 27001", "Lead Auditor"), ("sophos", "shield-check", "Sophos Firewall", "Certified Engineer"), ("tryhackme", "tryhackme", "TryHackMe", "My profile"),
           ("linkedin", "linkedin", "LinkedIn", ""), ("gmail", "gmail", "Gmail", ""), ("portfolio", "world-www", "Portfolio", ""), ("leetcode", "leetcode", "LeetCode", ""),
           ("hackerrank", "hackerrank", "HackerRank", ""), ("linktree", "linktree", "Linktree", "")]

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.svg"):
        f.unlink()
    for t in THEMES:
        for m in (False, True):
            x = f"{'-mobile' if m else ''}-{t}"
            banner(t, m).save("banner" + x)
            banner(t, m, True).save("footer" + x)
            stack(t, m).save("stack" + x)
        for slug, icon, label in HEADS:
            heading(t, icon, label).save(f"h-{slug}-{t}")
        for slug, *rest in PROJECTS:
            project(t, *rest).save(f"p-{slug}-{t}")
        for slug, *rest in BUTTONS:
            button(t, *rest).save(f"b-{slug}-{t}")
    fs = list(OUT.glob("*.svg"))
    print(len(fs), "graphics,", sum(f.stat().st_size for f in fs) // 1024, "KB")
