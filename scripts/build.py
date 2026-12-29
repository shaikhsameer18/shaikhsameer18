"""Draws the fixed graphics in assets/. Edit the content here, then run:

    python3 scripts/build.py
"""
import pathlib
from kit import SVG, wrap

OUT = pathlib.Path(__file__).parent.parent / "assets"

RULES = [
    ("01", "SEBI CSCRF", "Gap assessments, control validation, audit evidence", "ALLOW"),
    ("02", "ISO/IEC 27001:2022", "Certified Lead Auditor", "ALLOW"),
    ("03", "DPDP ACT 2023", "Compliance work on the Act and the 2025 Rules", "ALLOW"),
    ("04", "NIST CSF 2.0", "Control mapping behind CSCRF assessments", "ALLOW"),
    ("05", "BCP / DR", "Mock drills, continuity plans, RTO and RPO mapping", "ALLOW"),
    ("06", "RISK + VENDORS", "Risk assessment, treatment plans, third-party risk", "ALLOW"),
    ("07", "ANY", "Unowned risks and undocumented exceptions", "DENY"),
]

TOOLS = [
    ("SECURITY", "cyan", [("Sophos XGS", None), ("Burp Suite", "burpsuite"), ("Nmap", None),
                          ("Wireshark", "wireshark"), ("OWASP", "owasp"), ("Kali Linux", "kalilinux")]),
    ("BUILD", "purple", [("TypeScript", "typescript"), ("React", "react"), ("Next.js", "nextdotjs"),
                         ("Node.js", "nodedotjs"), ("Tailwind", "tailwindcss"), ("Python", "python")]),
    ("PLATFORM", "green", [("Linux", "linux"), ("Windows Server", None), ("AWS", None),
                           ("Docker", "docker"), ("Git", "git"), ("Postman", "postman")]),
]

PROJECTS = [
    ("codecollab", "CodeCollab", "LIVE", "A shared room to code, run, sketch and push to GitHub together in real time.",
     ["TypeScript", "React", "Socket.io"]),
    ("impostergame", "ImposterGame", "LIVE", "A multiplayer party game over WebSockets. No signup, installable as an app.",
     ["TypeScript", "React", "Node.js"]),
    ("lotteryvault", "LotteryVault", "SOURCE", "An on-chain lottery on Polygon. The smart contract holds the pot and pays the winner.",
     ["Solidity", "Next.js", "web3.js"]),
    ("portfolio", "Portfolio Console", "LIVE", "My portfolio, built as a live access-control console with a firewall ruleset.",
     ["Next.js", "React", "TypeScript"]),
]

BUTTONS = [("portfolio", "Portfolio", True), ("linkedin", "LinkedIn", False),
           ("email", "Email", False), ("credly", "Credly", False)]


def grid(s, step=24, top=35):
    d = "".join(f"M{x} {top}V{s.h - 1}" for x in range(step, s.w, step))
    d += "".join(f"M1 {y}H{s.w - 1}" for y in range(top + step, s.h - 14, step))
    s.add(f'<path d="{d}" stroke="{s.c["grid"]}"/>')


def pill(s, x, y, label, size=12):
    w = s.width(label, size, "b", .6) + 42
    s.rect(x, y, w, 30, "panel", "green", 15)
    s.add(f'<circle class="dot" cx="{x + 17}" cy="{y + 15}" r="4" fill="{s.c["green"]}"/>')
    s.text(x + 29, y + 15 + size * .36, label, size, "green", "b", track=.6)


def gate(s, x, y, w, h, stack=False):
    """The signature: regulations go in, evidence comes out."""
    c, cy = s.c, y + h / 2
    gx = x + w * .56
    srcs = ["SEBI CSCRF", "ISO 27001", "DPDP ACT"]
    cols = ["cyan", "purple", "amber"]
    lab = 84
    for i, (n, col) in enumerate(zip(srcs, cols)):
        yy = y + h * (i + .5) / 3
        s.rect(x, yy - 14, lab, 28, "panel", col, 6)
        s.text(x + lab / 2, yy + 4, n, 11, col, "b", "middle")
        p = f"M{x + lab} {yy:g}C{x + lab + 34} {yy:g} {gx - 56:g} {cy:g} {gx - 25:g} {cy:g}"
        s.add(f'<path d="{p}" stroke="{c[col]}" stroke-opacity=".45" stroke-width="1.5"/>')
        s.add(f'<circle class="pk" r="3.5" fill="{c[col]}" style="offset-path:path(\'{p}\');'
              f'animation:go 3.6s {i * 1.2:g}s linear infinite both"/>')
    ox = x + w - 78
    p = f"M{gx + 25:g} {cy:g}H{ox:g}"
    s.add(f'<path d="{p}" stroke="{c["green"]}" stroke-opacity=".6" stroke-width="1.5"/>')
    s.add(f'<circle class="pk" r="3.5" fill="{c["green"]}" style="offset-path:path(\'{p}\');'
          f'animation:go 1.2s .6s linear infinite both"/>')
    s.add(f'<path transform="translate({gx:g} {cy:g})" d="M0-34 25-24V-2C25 15 14 27 0 34-14 27-25 15-25-2V-24Z" '
          f'fill="{c["panel"]}" stroke="{c["green"]}" stroke-width="2" stroke-linejoin="round"/>')
    s.add(f'<path transform="translate({gx:g} {cy:g})" d="M-10 0-3 8 11-8" stroke="{c["green"]}" '
          f'stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
    s.rect(ox, cy - 24, 78, 48, "panel", "green", 6)
    s.text(ox + 39, cy - 4, "AUDIT", 11, "green", "b", "middle")
    s.text(ox + 39, cy + 12, "EVIDENCE", 11, "green", "b", "middle")
    s.css.append("@keyframes go{0%{offset-distance:0%;opacity:0}12%,88%{opacity:1}"
                 "100%{offset-distance:100%;opacity:0}}"
                 "@keyframes pulse{50%{opacity:.35}}.dot{animation:pulse 2.4s ease-in-out infinite}")


HERO_ALT = "Sameer Ahmed Shaikh, Cybersecurity GRC Analyst, Mumbai. Open to GRC roles."


def hero(theme, mobile):
    if mobile:
        s = SVG(400, 452, theme, HERO_ALT)
        s.frame(); grid(s); s.titlebar("sameer@mumbai", "POLICY ACTIVE")
        s.text(24, 90, "SAMEER", 40, "text", "d")
        s.text(24, 132, "AHMED SHAIKH", 33, "cyan", "d")
        s.text(24, 170, "Cybersecurity GRC Analyst", 17, "text", "b")
        s.text(24, 194, "Security rules in. Audit evidence out.", 13, "mute")
        pill(s, 24, 214, "OPEN TO GRC ROLES")
        gate(s, 24, 276, 352, 144)
        return s
    s = SVG(860, 300, theme, HERO_ALT)
    s.frame(); grid(s); s.titlebar("sameer@mumbai: ~/firewall/policy", "POLICY ACTIVE")
    s.text(36, 104, "SAMEER", 50, "text", "d")
    s.text(36, 152, "AHMED SHAIKH", 41, "cyan", "d")
    s.text(36, 192, "Cybersecurity GRC Analyst", 18, "text", "b")
    s.text(36, 216, "Security rules in. Audit evidence out.", 13.5, "mute")
    pill(s, 36, 238, "OPEN TO GRC ROLES")
    gate(s, 480, 84, 346, 166)
    return s


def rules(theme, mobile):
    title = "What I work on. " + " ".join(f"{n}: {d}. {a}." for _, n, d, a in RULES)
    if mobile:
        s = SVG(400, 46 + 74 * len(RULES), theme, title)
        s.frame(); s.titlebar("ruleset", "7 RULES")
        for i, (no, name, desc, act) in enumerate(RULES):
            y = 40 + i * 74
            col = "green" if act == "ALLOW" else "red"
            if i:
                s.hline(20, 380, y)
            s.text(20, y + 26, no, 12, "mute")
            s.text(48, y + 26, name, 14, "cyan" if act == "ALLOW" else "red", "b")
            s.text(380, y + 26, act, 12, col, "b", "end")
            for j, ln in enumerate(wrap(desc, 12.5, 325)):
                s.text(48, y + 45 + j * 16, ln, 12.5, "text")
        return s
    s = SVG(860, 72 + 38 * len(RULES), theme, title)
    s.frame(); s.titlebar("ruleset: what I work on", "7 RULES")
    for x, h in ((24, "NO"), (68, "SERVICE"), (290, "SCOPE")):
        s.text(x, 56, h, 11, "mute", "b", track=1)
    s.text(836, 56, "ACTION", 11, "mute", "b", "end", track=1)
    for i, (no, name, desc, act) in enumerate(RULES):
        y = 66 + i * 38
        ok = act == "ALLOW"
        s.hline(24, 836, y)
        s.text(24, y + 24, no, 13, "mute")
        s.text(68, y + 24, name, 14, "cyan" if ok else "red", "b")
        s.text(290, y + 24, desc, 13.5, "text")
        s.rect(772, y + 8, 64, 22, "panel", "green" if ok else "red", 5)
        s.text(804, y + 23, act, 11.5, "green" if ok else "red", "b", "middle")
    return s


def tools(theme, mobile):
    title = "Toolkit. " + " ".join(f"{g.title()}: {', '.join(n for n, _ in items)}." for g, _, items in TOOLS)
    W = 400 if mobile else 860
    size, ch = 13, 34
    left = 20 if mobile else 128

    def layout():
        rows, y = [], 50 if not mobile else 46
        for g, col, items in TOOLS:
            gy = y
            if mobile:
                y += 26
            x = left
            chips = []
            for n, ic in items:
                w = SVG.width(n, size) + (44 if ic else 24)
                if x + w > W - 20:
                    x, y = left, y + ch + 8
                chips.append((x, y, w, n, ic))
                x += w + 8
            rows.append((g, col, gy, chips))
            y += ch + (16 if mobile else 14)
        return rows, y
    rows, H = layout()
    s = SVG(W, int(H + 4), theme, title)
    s.frame(); s.titlebar("toolkit", "18 LOADED")
    for g, col, gy, chips in rows:
        s.text(20 if mobile else 24, gy + (15 if mobile else 21), g, 11.5, col, "b", track=1)
        for x, y, w, n, ic in chips:
            s.rect(x, y, w, ch, "panel", "line", 7)
            if ic:
                s.icon(ic, x + 12, y + 9, 16, col)
            s.text(x + (34 if ic else 12), y + 21.5, n, size, "text")
    return s


def card(theme, p):
    _, name, state, desc, stack = p
    s = SVG(420, 160, theme, f"{name}. {desc} Built with {', '.join(stack)}.")
    s.rect(.5, .5, 419, 159, "bg", "line", 12)
    s.add(f'<path d="M1 34V12.5A11.5 11.5 0 0 1 12.5 1H60" stroke="{s.c["cyan"]}" stroke-width="2" stroke-linecap="round"/>')
    s.text(22, 42, name, 18, "text", "b")
    col = "green" if state == "LIVE" else "purple"
    w = s.width(state, 11, "b", .6) + 18
    s.rect(398 - w, 25, w, 22, "panel", col, 5)
    s.text(398 - w / 2, 40, state, 11, col, "b", "middle", track=.6)
    for i, ln in enumerate(wrap(desc, 13, 376)):
        s.text(22, 72 + i * 20, ln, 13, "mute")
    x = 22
    for t in stack:
        w = s.width(t, 12) + 20
        s.rect(x, 118, w, 25, "panel", "line", 6)
        s.text(x + 10, 135, t, 12, "cyan")
        x += w + 8
    return s


def button(theme, label, primary):
    w = int(SVG.width(label, 13, "b") + 26)
    s = SVG(w, 38, theme, label)
    s.rect(.75, .75, w - 1.5, 36.5, "btn" if primary else "panel", "btn" if primary else "line", 8)
    s.text(w / 2, 23.5, label, 13, "btntext" if primary else "text", "b", "middle")
    return s


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.svg"):
        f.unlink()
    for t in ("dark", "light"):
        for name, fn in (("hero", hero), ("rules", rules), ("tools", tools)):
            for m in (False, True):
                (OUT / f"{name}{'-mobile' if m else ''}-{t}.svg").write_text(fn(t, m).out(), encoding="utf-8")
        for p in PROJECTS:
            (OUT / f"card-{p[0]}-{t}.svg").write_text(card(t, p).out(), encoding="utf-8")
        for slug, label, primary in BUTTONS:
            (OUT / f"btn-{slug}-{t}.svg").write_text(button(t, label, primary).out(), encoding="utf-8")
    print(len(list(OUT.glob("*.svg"))), "graphics,", sum(f.stat().st_size for f in OUT.glob("*.svg")) // 1024, "KB")
