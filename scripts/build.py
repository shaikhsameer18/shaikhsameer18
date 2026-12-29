"""Draws the fixed graphics in assets/.  Edit the content here, then run:  python3 scripts/build.py"""
import math
import pathlib
import sys
from collections import Counter
from kit import RISK, SVG, wrap

ROOT = pathlib.Path(__file__).parent.parent
OUT = ROOT / "assets"
sys.path.insert(0, str(ROOT / "grc-lab" / "source"))
import data as lab  # noqa: E402  the risk map uses the GRC Lab's real numbers

THEMES93 = [("Organisational", 37, "gold"), ("People", 8, "blue"), ("Physical", 14, "orange"), ("Technological", 34, "green")]

WORK = [
    ("building-bank", "SEBI CSCRF", "Gap assessments, control checks and audit evidence", "gold"),
    ("certificate", "ISO 27001:2022", "Certified Lead Auditor for the clauses and Annex A controls", "green"),
    ("fingerprint", "DPDP Act", "Client compliance work on the Act and the 2025 Rules", "blue"),
    ("refresh", "BCP and DR", "Continuity plans, mock drills, RTO and RPO mapping", "orange"),
    ("alert-triangle", "Risk", "Registers, scoring, treatment plans and tracking", "red"),
    ("users-group", "Vendors", "Third-party risk assessments and follow-up", "gold"),
]
PATH = [
    ("school", "2021", "B.E. IT begins", "M.H. Saboo Siddik"),
    ("code", "2023", "Founder", "GeekyTechh, web studio"),
    ("award", "2025", "Graduated", "CGPA 9.06 / 10"),
    ("shield-check", "Oct 2025", "GRC Analyst", "Zoffec Infotech"),
    ("certificate", "Sep 2026", "Lead Auditor", "ISO 27001:2022"),
    ("flag", "Now", "Open to roles", "GRC, IT audit, risk"),
]
CREDS = [
    ("iso", "certificate", "ISO 27001:2022", "Lead Auditor", ["GSDC, certificate 46685", "Valid to September 2031"], "VERIFY", "gold"),
    ("sophos", "wall", "Sophos Firewall", "Certified Engineer", ["Issued by Sophos", "Firewall setup and support"], "2026", "blue"),
    ("degree", "school", "B.E. Information", "Technology", ["M.H. Saboo Siddik, Mumbai", "CGPA 9.06 / 10"], "2025", "green"),
]
PROJECTS = [
    ("codecollab", "code", "CodeCollab", "LIVE", "Code, run, sketch and push to GitHub together in one shared room.", ["TypeScript", "React", "Socket.io"], "blue"),
    ("impostergame", "device-gamepad-2", "ImposterGame", "LIVE", "A multiplayer bluffing game over WebSockets. No signup needed.", ["TypeScript", "React", "Node.js"], "red"),
    ("lotteryvault", "ticket", "LotteryVault", "SOURCE", "An on-chain lottery. The contract holds the pot and pays the winner.", ["Solidity", "Next.js", "web3.js"], "gold"),
    ("portfolio", "layout-dashboard", "Portfolio", "LIVE", "My personal site, built with Next.js and React.", ["Next.js", "React", "TypeScript"], "green"),
]
KITS = [
    ("iso", "clipboard-check", "ISO 27001 gap and risk kit", "All 93 controls assessed, 12 risks scored, and a dated plan to fix the gaps.",
     ["Gap assessment", "Risk register", "Treatment plan", "SoA", "Excel"], "gold"),
    ("dpdp", "fingerprint", "DPDP readiness kit", "Every key duty checked against the Act and Rules, with templates to use.",
     ["Checklist", "Data inventory", "Notice", "Breach runbook", "Excel"], "blue"),
]
TOOLS = [
    ("Security", "gold", [("Sophos XGS", "wall"), ("Burp Suite", "burpsuite"), ("Nmap", "radar"), ("Wireshark", "wireshark"),
                          ("OWASP", "owasp"), ("Kali Linux", "kalilinux")]),
    ("Build", "blue", [("TypeScript", "typescript"), ("React", "react"), ("Next.js", "nextdotjs"), ("Node.js", "nodedotjs"),
                       ("Tailwind", "tailwindcss"), ("Python", "python")]),
    ("Platform", "green", [("Linux", "linux"), ("Windows Server", "brand-windows"), ("AWS", "brand-aws"), ("Docker", "docker"),
                           ("Git", "git"), ("Postman", "postman")]),
]
BUTTONS = [("linkedin", "brand-linkedin", "LinkedIn", True), ("email", "mail", "Email", False), ("portfolio", "world", "Portfolio", False)]


def glow(s, x, y, r, col, op=.2):
    gid = f"g{len(s.body)}"
    s.add(f'<radialGradient id="{gid}"><stop stop-color="{s.c[col]}" stop-opacity="{op}"/>'
          f'<stop offset="1" stop-color="{s.c[col]}" stop-opacity="0"/></radialGradient>'
          f'<clipPath id="c{gid}"><rect x="1" y="1" width="{s.w - 2}" height="{s.h - 2}" rx="13.5"/></clipPath>'
          f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{gid})" clip-path="url(#c{gid})"/>')


def wheel(s, cx, cy, R):
    """All 93 Annex A controls, one tick each, switched on in order."""
    c, gap = s.c, 7
    step = (360 - 4 * gap) / 93
    ang, n = -90 + gap / 2, 0
    P = lambda r, a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    for r, op in ((R * .72, .8), (R * .5, .6)):
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" stroke="{c["line"]}" stroke-opacity="{op}"/>')
    x1, y1 = P(R * .72, -34)
    x2, y2 = P(R * .72, 0)
    s.add(f'<linearGradient id="sw" gradientUnits="userSpaceOnUse" x1="{x2:.1f}" y1="{y2:.1f}" x2="{x1:.1f}" y2="{y1:.1f}">'
          f'<stop stop-color="{c["gold"]}" stop-opacity=".5"/><stop offset="1" stop-color="{c["gold"]}" stop-opacity="0"/></linearGradient>')
    s.add(f'<g class="sweep"><path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{R * .72:.1f} {R * .72:.1f} 0 0 1 {x2:.1f} {y2:.1f}Z" fill="url(#sw)"/>'
          f'<path d="M{cx} {cy}L{x2:.1f} {y2:.1f}" stroke="{c["gold"]}" stroke-width="1.5"/></g>')
    for _, count, col in THEMES93:
        a0 = ang
        for _ in range(count):
            a = ang + step / 2
            (xa, ya), (xb, yb) = P(R * .8, a), P(R * .97, a)
            s.add(f'<path class="tk" style="animation-delay:{.3 + n * .022:.2f}s" d="M{xa:.1f} {ya:.1f}L{xb:.1f} {yb:.1f}" '
                  f'stroke="{c[col]}" stroke-width="{R * .03:.1f}" stroke-linecap="round"/>')
            ang += step
            n += 1
        (xa, ya), (xb, yb) = P(R * 1.06, a0), P(R * 1.06, ang)
        s.add(f'<path d="M{xa:.1f} {ya:.1f}A{R * 1.06:.1f} {R * 1.06:.1f} 0 {int(ang - a0 > 180)} 1 {xb:.1f} {yb:.1f}" '
              f'stroke="{c[col]}" stroke-opacity=".45" stroke-width="1.5"/>')
        ang += gap
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{R * .48:.1f}" fill="{c["bg"]}" stroke="{c["line"]}"/>')
    s.text(cx, cy + R * .07, "93", R * .52, "text", "d", "middle")
    s.text(cx, cy + R * .21, "Annex A", R * .105, "mute", "s", "middle")
    s.text(cx, cy + R * .33, "controls", R * .105, "mute", "s", "middle")
    s.css.append(f".tk{{animation:on .5s both}}@keyframes on{{from{{opacity:.08}}}}"
                 f".sweep{{transform-origin:{cx}px {cy}px;animation:spin 7s linear infinite}}@keyframes spin{{to{{transform:rotate(360deg)}}}}")


def stamp(s, cx, cy, k=1.0):
    c = s.c["red"]
    s.add(f'<g transform="translate({cx} {cy}) rotate(9) scale({k})"><g class="st">')
    s.add(f'<rect x="-82" y="-31" width="164" height="62" rx="7" fill="{s.c["bg"]}" fill-opacity=".94" stroke="{c}" stroke-width="3"/>'
          f'<rect x="-76" y="-25" width="152" height="50" rx="4" stroke="{c}" stroke-opacity=".7"/>')
    s.text(0, 4, "LEAD AUDITOR", 27, "red", "d", "middle", track=.8)
    s.text(0, 19, "ISO/IEC 27001:2022", 11, "red", "m", "middle")
    s.add("</g></g>")
    s.css.append(".st{animation:slam .45s 2.7s cubic-bezier(.2,1.5,.4,1) both}@keyframes slam{from{opacity:0;transform:scale(2.4)}}")


def legend(s, x, y, w):
    for i, (n, k, col) in enumerate(THEMES93):
        xx, yy = x + (i % 2) * w, y + (i // 2) * 21
        s.add(f'<circle cx="{xx + 4}" cy="{yy - 4}" r="4" fill="{s.c[col]}"/>')
        s.text(xx + 14, yy, f"{k} {n}", 12.5, "mute")


def live(s, x, y, label):
    w = s.width(label, 13.5, "b") + 46
    s.add(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="34" rx="17" fill="{s.c["green"]}" fill-opacity=".12" stroke="{s.c["green"]}" stroke-opacity=".6"/>'
          f'<circle class="pg" cx="{x + 19}" cy="{y + 17}" r="4.5" fill="{s.c["green"]}"/><circle cx="{x + 19}" cy="{y + 17}" r="4.5" fill="{s.c["green"]}"/>')
    s.text(x + 32, y + 22, label, 13.5, "green", "b")
    s.css.append(f".pg{{transform-origin:{x + 19}px {y + 17}px;animation:pg 2s ease-out infinite}}@keyframes pg{{to{{transform:scale(3);opacity:0}}}}")


HERO = "Sameer Ahmed Shaikh, Cybersecurity GRC Analyst and ISO 27001 Lead Auditor in Mumbai. Open to GRC roles."


def hero(t, m):
    s = SVG(400, 716, t, HERO) if m else SVG(860, 430, t, HERO)
    s.frame()
    cx, cy, R = (200, 478, 138) if m else (668, 196, 138)
    glow(s, cx, cy, R * 1.55, "gold", .2 if t == "dark" else .12)
    x = 30 if m else 44
    a, b, z = (88, 148, 64) if m else (108, 183, 82)
    s.text(x, a, "SAMEER", z, "text", "d")
    s.text(x, b, "AHMED SHAIKH", z, "gold", "d")
    y = b + (36 if m else 44)
    s.text(x, y, "Cybersecurity GRC Analyst", 20 if m else 23, "text", "b")
    for i, ln in enumerate(("I find the gap, prove it with evidence", "and help close it.")):
        s.text(x, y + 27 + i * 21, ln, 15.5, "mute")
    live(s, x, y + (66 if m else 74), "Open to GRC, audit and risk roles")
    wheel(s, cx, cy, R)
    stamp(s, cx + R * .74, cy - R * .76, .86 if m else .95)
    if m:
        legend(s, 62, 668, 146)
    else:
        legend(s, 540, 378, 146)
        s.icon("map-search", x, 370, 18, "mute"); s.text(x + 26, 384, "Mumbai, India", 13.5, "mute")
    return s


def work(t, m):
    title = "What I do. " + " ".join(f"{n}: {d}." for _, n, d, _ in WORK)
    W, cols, cw, ch = (400, 1, 364, 88) if m else (860, 3, 264, 134)
    rows = math.ceil(len(WORK) / cols)
    s = SVG(W, 36 + rows * (ch + 12) - 12 + (0 if m else 0), t, title)
    s.frame(crop=False)
    for i, (ic, n, d, col) in enumerate(WORK):
        x, y = 18 + (i % cols) * (cw + 16), 18 + (i // cols) * (ch + 12)
        s.rect(x, y, cw, ch, "panel", "line", 10)
        s.add(f'<path d="M{x + 1} {y + 16}v{ch - 32}" stroke="{s.c[col]}" stroke-width="3" stroke-linecap="round"/>')
        if m:
            s.badge(ic, x + 16, y + 22, 44, col)
            s.text(x + 74, y + 32, n, 17, "text", "b")
            for j, ln in enumerate(wrap(d, 13, cw - 90)):
                s.text(x + 74, y + 52 + j * 18, ln, 13, "mute")
        else:
            s.badge(ic, x + 18, y + 18, 42, col)
            s.text(x + 74, y + 45, n, 19, "text", "b")
            for j, ln in enumerate(wrap(d, 13.5, cw - 36)):
                s.text(x + 18, y + 87 + j * 19, ln, 13.5, "mute")
    return s


def risk(t, m):
    ap = [c for c in lab.CONTROLS if c["status"] != "Not applicable"]
    ok = sum(c["status"] == "Implemented" for c in ap)
    bad = sum(lab.rating(lab.sc(r[4]) if hasattr(lab, "sc") else r[4][0] * r[4][1]) in ("High", "Critical") for r in lab.RISKS)
    after = sum(lab.rating(r[5][0] * r[5][1]) in ("High", "Critical") for r in lab.RISKS)
    s = SVG(*((400, 706) if m else (860, 420)), t,
            f"Risk map from the sample ISO 27001 kit. {bad} of {len(lab.RISKS)} risks are High or Critical today and {after} after treatment. {ok} of {len(ap)} controls are in place.")
    s.frame()
    s.head(30, 52, "FROM HIGH RISK TO UNDER CONTROL", "", 27 if m else 34)
    s.text(30, 76, "Fictional company, real method", 14, "mute")
    ox, oy, cs = (62, 104, 60) if m else (74, 102, 54)
    for L in range(1, 6):
        for I in range(1, 6):
            col = s.c[RISK[lab.rating(L * I)]]
            s.add(f'<rect x="{ox + (I - 1) * cs + 1.5}" y="{oy + (5 - L) * cs + 1.5}" width="{cs - 3}" height="{cs - 3}" rx="6" '
                  f'fill="{col}" fill-opacity="{.2 if t == "dark" else .17}" stroke="{col}" stroke-opacity=".3"/>')
    for k in range(1, 6):
        s.text(ox + (k - .5) * cs, oy + 5 * cs + 17, str(k), 12, "mute", "m", "middle")
        s.text(ox - 13, oy + (5.5 - k) * cs + 4, str(k), 12, "mute", "m", "middle")
    s.text(ox + 2.5 * cs, oy + 5 * cs + 35, "Impact", 12.5, "mute", "s", "middle")
    s.add(f'<g transform="rotate(-90 {ox - 32} {oy + 2.5 * cs})">')
    s.text(ox - 32, oy + 2.5 * cs + 4, "Likelihood", 12.5, "mute", "s", "middle")
    s.add("</g>")
    occ, occ2 = Counter(), Counter()

    def spot(p, seen):
        i = seen[p]; seen[p] += 1
        g = cs * .25
        dx, dy = ((-g, -g), (g, -g), (-g, g), (g, g))[i % 4]
        return ox + (p[1] - .5) * cs + dx, oy + (5.5 - p[0]) * cs + dy
    for i, r in enumerate(lab.RISKS):
        (x1, y1), (x2, y2) = spot(r[4], occ), spot(r[5], occ2)
        ca, cb = s.c[RISK[lab.rating(r[4][0] * r[4][1])]], s.c[RISK[lab.rating(r[5][0] * r[5][1])]]
        s.add(f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="9" stroke="{ca}" stroke-opacity=".55" stroke-dasharray="2 3"/>')
        s.add(f'<g class="mv" style="--x:{x1 - x2:.1f}px;--y:{y1 - y2:.1f}px;animation-delay:{i * .09:.2f}s">'
              f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="10.5" fill="{s.c["bg"]}" stroke="{cb}" stroke-width="1.5"/>')
        s.text(x2, y2 + 3.8, str(i + 1), 10.5, "text", "b", "middle")
        s.add("</g>")
    s.css.append(".mv{animation:mv 9s cubic-bezier(.7,0,.2,1) infinite both}@keyframes mv{0%,18%{transform:translate(var(--x),var(--y))}42%,86%{transform:none}100%{transform:translate(var(--x),var(--y))}}")
    if m:
        x, y, w = 30, 480, 340
    else:
        x, y, w = 410, 110, 420
    s.text(x, y + 60, str(bad), 84, "red", "d")
    x2 = x + s.width(str(bad), 84, "d") + 18
    s.add(f'<path class="ar" d="M{x2:.0f} {y + 31}h44m-11-10 11 10-11 10" stroke="{s.c["mute"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    s.text(x2 + 62, y + 60, str(after), 84, "green", "d")
    tx = x2 + 62 + s.width(str(after), 84, "d") + 20
    for j, ln in enumerate(("High or Critical", "risks, today and", "after treatment")):
        s.text(tx, y + 14 + j * 20, ln, 15, "text")
    yy = y + 92
    cnt = Counter(c["status"] for c in ap)
    bx = x
    for n, col in (("Implemented", "green"), ("Partial", "gold"), ("Missing", "red")):
        bw = w * cnt[n] / len(ap)
        s.add(f'<rect class="gr" x="{bx:.1f}" y="{yy}" width="{bw - 3:.1f}" height="16" rx="4" fill="{s.c[col]}"/>')
        bx += bw
    s.css.append(f".gr{{transform-origin:{x}px 0;animation:gr 1.2s .3s cubic-bezier(.2,.8,.2,1) both}}@keyframes gr{{from{{opacity:.35}}}}")
    bx = x
    for n, lab_, col in (("Implemented", "in place", "green"), ("Partial", "partial", "gold"), ("Missing", "missing", "red")):
        s.text(bx, yy + 44, str(cnt[n]), 25, col, "d")
        k = s.width(str(cnt[n]), 25, "d")
        s.text(bx + k + 7, yy + 43, lab_, 14, "mute")
        bx += k + s.width(lab_, 14) + 28
    yy += 76
    if not m:
        tops = sorted(lab.RISKS, key=lambda r: -(r[4][0] * r[4][1]))[:3]
        for j, r in enumerate(tops):
            s.hline(x, x + w, yy + j * 34)
            s.text(x, yy + 22 + j * 34, r[0], 12, "gold", "m")
            s.text(x + 38, yy + 22 + j * 34, r[1], 13, "text")
        s.hline(x, x + w, yy + 102)
    else:
        for j, ln in enumerate(wrap("Each numbered dot is a risk moving to its target as fixes land.", 13.5, w)):
            s.text(x, yy + j * 19, ln, 13.5, "mute")
    return s


def kitcard(t, k):
    slug, ic, n, d, files, col = k
    s = SVG(415, 212, t, f"{n}. {d}")
    s.frame(crop=False)
    glow(s, 372, 26, 120, col, .16)
    s.badge(ic, 22, 22, 46, col)
    s.text(82, 52, n, 19, "text", "b")
    for j, ln in enumerate(wrap(d, 14, 370)):
        s.text(22, 96 + j * 20, ln, 14, "mute")
    x, y = 22, 140
    for f in files:
        w = s.width(f, 12.5) + 20
        if x + w > 395:
            x, y = 22, y + 32
        s.rect(x, y, w, 26, "panel", "line", 6)
        s.text(x + 10, y + 17.5, f, 12.5, "text")
        x += w + 7
    s.text(393, 193, "Open", 13.5, col, "b", "end")
    return s


PLAT = [
    ("GRC Platform", "Tracks SEBI CSCRF controls, risk plans and vendor reviews in one place", "gold"),
    ("CTEM Platform", "Finds exposures, ranks them and follows each one to a fix", "red"),
    ("Network Monitoring", "Watches uptime and device health, and raises firewall alerts", "green"),
]


def platforms(t, m):
    s = SVG(*((400, 648) if m else (860, 268)), t, "Platforms built at Zoffec Infotech. " + " ".join(f"{n}: {d}." for n, d, _ in PLAT))
    s.frame(crop=False)
    c = s.c
    for i, (n, d, col) in enumerate(PLAT):
        x, y, w = (18, 18 + i * 208, 364) if m else (18 + i * 280, 18, 264)
        h = 196 if m else 232
        s.rect(x, y, w, h, "panel", "line", 10)
        vy, vh = y + 12, 92 if m else 110
        s.add(f'<rect x="{x + 12}" y="{vy}" width="{w - 24}" height="{vh}" rx="7" fill="{c["soft"]}"/>')
        mx, my = x + w / 2, vy + vh / 2
        if i == 0:
            for r in range(3):
                ry = vy + vh * (r + .5) / 3
                s.add(f'<rect x="{mx - 92}" y="{ry - 9:.1f}" width="18" height="18" rx="4" stroke="{c[col]}" stroke-width="1.5"/>'
                      f'<path class="ck" pathLength="1" style="animation-delay:{r * .7}s" d="M{mx - 88} {ry:.1f}l4 4 7-8" stroke="{c["green"]}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'
                      f'<rect x="{mx - 62}" y="{ry - 4:.1f}" width="154" height="8" rx="4" fill="{c["line"]}"/>'
                      f'<rect class="fl" style="animation-delay:{r * .7}s;transform-origin:{mx - 62}px 0" x="{mx - 62}" y="{ry - 4:.1f}" width="{(150, 112, 136)[r]}" height="8" rx="4" fill="{c[col]}"/>')
        elif i == 1:
            for r in (16, 30, 44):
                s.add(f'<circle cx="{mx}" cy="{my}" r="{r}" stroke="{c["line"]}" stroke-width="1.5"/>')
            s.add(f'<path class="rd" style="transform-origin:{mx}px {my}px" d="M{mx} {my}V{my - 44}A44 44 0 0 1 {mx + 38} {my - 22}Z" fill="{c[col]}" fill-opacity=".35"/>')
            for j, (dx, dy, k) in enumerate(((20, -26, "red"), (-30, -8, "orange"), (12, 28, "gold"), (-14, 16, "green"))):
                s.add(f'<circle class="bl" style="animation-delay:{j * .9}s" cx="{mx + dx}" cy="{my + dy}" r="5" fill="{c[k]}"/>')
        else:
            a, b = x + 24, x + w - 24
            p = f"M{a} {my}H{mx - 60}l9-14 10 28 13-52 14 66 11-40 8 12H{mx + 40}l8-10 9 10H{b}"
            s.add(f'<path d="{p}" stroke="{c["line"]}" stroke-width="2"/><path class="ecg" pathLength="1" d="{p}" stroke="{c[col]}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>')
        ty = vy + vh + 28
        s.text(x + 16, ty, n, 18, "text", "b")
        for j, ln in enumerate(wrap(d, 13.5, w - 32)):
            s.text(x + 16, ty + 24 + j * 19, ln, 13.5, "mute")
    s.css.append(".ck{stroke-dasharray:1;animation:ck 5s ease-in-out infinite both}@keyframes ck{0%,8%{stroke-dashoffset:1}20%,92%{stroke-dashoffset:0}100%{stroke-dashoffset:1}}"
                 ".fl{animation:fl 5s ease-in-out infinite both}@keyframes fl{0%{transform:scaleX(.3)}20%,92%{transform:none}100%{transform:scaleX(.3)}}"
                 ".rd{animation:rd 4s linear infinite}@keyframes rd{to{transform:rotate(360deg)}}.bl{animation:bl 3.6s infinite}@keyframes bl{50%{opacity:.25}}"
                 ".ecg{stroke-dasharray:1;animation:ecg 4s ease-in-out infinite both}@keyframes ecg{0%{stroke-dashoffset:1}55%,85%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}")
    return s


def path(t, m):
    title = "Career path. " + " ".join(f"{y}: {a}, {b}." for _, y, a, b in PATH)
    n = len(PATH)
    s = SVG(*((400, 40 + n * 78) if m else (860, 208)), t, title)
    s.frame(crop=False)
    if m:
        s.add(f'<path class="ln" pathLength="1" d="M48 44V{44 + (n - 1) * 78 + 10}" stroke="{s.c["gold"]}" stroke-width="2"/>')
    else:
        s.add(f'<path class="ln" pathLength="1" d="M78 56H{78 + (n - 1) * 141}" stroke="{s.c["gold"]}" stroke-width="2"/>')
    s.body.insert(-1, s.body[-1].replace(' class="ln" pathLength="1"', ' stroke-opacity=".3"'))
    s.css.append(".ln{stroke-dasharray:1;animation:ln 2.4s ease-out both}@keyframes ln{from{stroke-dashoffset:1}}.nd{animation:nd .6s both}@keyframes nd{from{opacity:.55;transform:translateY(6px)}}")
    for i, (ic, y, a, b) in enumerate(PATH):
        col = "green" if i == n - 1 else "gold"
        s.add(f'<g class="nd" style="animation-delay:{i * .38:.2f}s">')
        x, yy = (48, 48 + i * 78) if m else (78 + i * 141, 56)
        s.add(f'<circle cx="{x}" cy="{yy}" r="23" fill="{s.c["bg"]}" stroke="{s.c[col]}" stroke-width="2"/>')
        s.icon(ic, x - 11, yy - 11, 22, col)
        if m:
            s.text(88, yy - 10, y, 13, col, "m"); s.text(88, yy + 9, a, 17, "text", "b"); s.text(88, yy + 28, b, 13.5, "mute")
        else:
            s.text(x, 112, y, 13, col, "m", "middle"); s.text(x, 138, a, 16, "text", "b", "middle"); s.text(x, 160, b, 12.5, "mute", "s", "middle")
        s.add("</g>")
    return s


def cred(t, k):
    slug, ic, a, b, lines, tag, col = k
    s = SVG(275, 236, t, f"{a} {b}. {'. '.join(lines)}.")
    s.frame(crop=False)
    c = s.c[col]
    cx, cy = 56, 58
    pts = " ".join(f"{cx + r * math.cos(math.radians(q * 11.25)):.1f},{cy + r * math.sin(math.radians(q * 11.25)):.1f}" for q in range(32) for r in [(34 if q % 2 else 30)])
    s.add(f'<path d="M{cx - 16} {cy + 22}l-8 34 14-6 6 12 6-30ZM{cx + 16} {cy + 22}l8 34-14-6-6 12-6-30Z" fill="{c}" fill-opacity=".45"/>'
          f'<polygon points="{pts}" fill="{s.c["panel"]}" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>')
    s.icon(ic, cx - 15, cy - 15, 30, col)
    w = s.width(tag, 12, "m") + 20
    s.add(f'<rect x="{255 - w:.0f}" y="22" width="{w:.0f}" height="26" rx="6" fill="{c}" fill-opacity="{1 if tag == "VERIFY" else .13}"/>')
    s.text(255 - w / 2, 39.5, tag, 12, "ink" if tag == "VERIFY" else col, "m", "middle")
    s.text(20, 146, a, 19, "text", "b"); s.text(20, 169, b, 19, "text", "b")
    for j, ln in enumerate(lines):
        s.text(20, 195 + j * 19, ln, 13.5, "mute")
    return s


def card(t, k):
    slug, ic, n, state, d, stack, col = k
    s = SVG(415, 178, t, f"{n}. {d} Built with {', '.join(stack)}.")
    s.frame(crop=False)
    glow(s, 40, 40, 110, col, .15)
    s.badge(ic, 20, 20, 44, col)
    s.text(78, 49, n, 19, "text", "b")
    sc = "green" if state == "LIVE" else "gold"
    w = s.width(state, 11.5, "m") + (30 if state == "LIVE" else 18)
    s.rect(395 - w, 29, w, 25, "panel", sc, 6)
    if state == "LIVE":
        s.add(f'<circle class="lv" cx="{395 - w + 12:.1f}" cy="41.5" r="3.5" fill="{s.c["green"]}"/>')
        s.css.append(".lv{animation:lv 1.8s infinite}@keyframes lv{50%{opacity:.25}}")
    s.text(395 - 9, 45.5, state, 11.5, sc, "m", "end")
    for j, ln in enumerate(wrap(d, 14, 372)):
        s.text(20, 91 + j * 20, ln, 14, "mute")
    x = 20
    for q in stack:
        w = s.width(q, 12.5) + 20
        s.rect(x, 134, w, 26, "panel", "line", 6)
        s.text(x + 10, 151.5, q, 12.5, "text")
        x += w + 7
    return s


def tools(t, m):
    title = "Toolkit. " + " ".join(f"{g}: {', '.join(n for n, _ in it)}." for g, _, it in TOOLS)
    W, left, ch = (400, 20, 36) if m else (860, 122, 38)
    rows, y = [], 20
    for g, col, items in TOOLS:
        gy = y
        y += 28 if m else 0
        x, chips = left, []
        for n, ic in items:
            w = SVG.width(n, 13.5) + 46
            if x + w > W - 16:
                x, y = left, y + ch + 8
            chips.append((x, y, w, n, ic))
            x += w + 7
        rows.append((g, col, gy, chips))
        y += ch + (18 if m else 14)
    s = SVG(W, int(y + 4), t, title)
    s.frame(crop=False)
    for g, col, gy, chips in rows:
        s.text(22, gy + (16 if m else 25), g, 16, col, "b")
        for x, y, w, n, ic in chips:
            s.rect(x, y, w, ch, "panel", "line", 8)
            s.icon(ic, x + 11, y + ch / 2 - 9, 18, col)
            s.text(x + 36, y + ch / 2 + 4.8, n, 13.5, "text")
    return s


def cta(t, m):
    s = SVG(*((400, 214) if m else (860, 150)), t, "Hiring for GRC, IT audit or risk? Send me an email.")
    s.frame()
    glow(s, s.w - 90, s.h - 30, 190, "gold", .22 if t == "dark" else .13)
    if m:
        s.text(30, 66, "HIRING FOR GRC,", 38, "text", "d"); s.text(30, 104, "AUDIT OR RISK?", 38, "gold", "d")
        s.text(30, 132, "Based in Mumbai. Open to remote work.", 14, "mute")
        x, y = 30, 150
    else:
        s.text(36, 72, "HIRING FOR GRC, AUDIT OR RISK?", 44, "text", "d")
        s.text(36, 104, "Based in Mumbai. Open to remote work.", 15.5, "mute")
        x, y = 652, 54
    s.rect(x, y, 170, 42, "gold", None, 9)
    s.icon("mail", x + 22, y + 11, 20, "ink", 2)
    s.text(x + 52, y + 27, "Send an email", 15, "ink", "b")
    return s


def button(t, ic, label, primary):
    w = int(SVG.width(label, 14, "b") + 54)
    s = SVG(w, 40, t, label)
    s.rect(.75, .75, w - 1.5, 38.5, "gold" if primary else "panel", "gold" if primary else "line", 9)
    s.icon(ic, 13, 11, 18, "ink" if primary else "gold", 2)
    s.text(38, 25, label, 14, "ink" if primary else "text", "b")
    return s


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob("*.svg"):
        f.unlink()
    put = lambda n, s: (OUT / f"{n}.svg").write_text(s.out(), encoding="utf-8")
    for t in ("dark", "light"):
        for name, fn in dict(hero=hero, work=work, risk=risk, platforms=platforms, path=path, tools=tools, cta=cta).items():
            for m in (False, True):
                put(f"{name}{'-mobile' if m else ''}-{t}", fn(t, m))
        for k in KITS: put(f"kit-{k[0]}-{t}", kitcard(t, k))
        for k in CREDS: put(f"cred-{k[0]}-{t}", cred(t, k))
        for k in PROJECTS: put(f"card-{k[0]}-{t}", card(t, k))
        for slug, ic, label, p in BUTTONS: put(f"btn-{slug}-{t}", button(t, ic, label, p))
    print(len(list(OUT.glob("*.svg"))), "graphics,", sum(f.stat().st_size for f in OUT.glob("*.svg")) // 1024, "KB")
