"""Draws the repo cards and the year of circles from GitHub's API. Run daily by the workflow.

    GITHUB_TOKEN=... python3 scripts/live.py <login> <output folder>
"""
import datetime as dt
import json
import math
import os
import pathlib
import sys
import urllib.request
from kit import ICONS, PALETTE, SVG, plain, rosette

CARDS = [  # repo, title, colour, description
    ("shaikhsameer18", "[GRC] Lab", "blue", "Security audit kits to fork and reuse."),
    ("CodeCollab", "[Code]Collab", "sage", "Code, run and sketch in one shared room."),
    ("ImposterGame", "[Impo]ster", "clay", "A multiplayer bluffing game. No signup."),
    ("LotteryVault", "[Lot]teryVault", "gold", "A lottery that runs on the blockchain."),
]
QUERY = """query($login:String!){user(login:$login){
 contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}
 repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){nodes{name stargazerCount forkCount pushedAt primaryLanguage{name}}}}}"""


def fetch(login):
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
                                 {"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": login})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors"):
        sys.exit(f"GitHub API error: {data['errors']}")
    u = data["data"]["user"]
    cal = u["contributionsCollection"]["contributionCalendar"]
    return dict(total=cal["totalContributions"], repos={n["name"]: n for n in u["repositories"]["nodes"]},
                weeks=[[(d["date"], d["contributionCount"]) for d in w["contributionDays"]] for w in cal["weeks"]])


def art(s, repo, col):
    """One quiet line drawing per project."""
    c, dim = s.c[col], s.c["dim"]
    if repo == "shaikhsameer18":  # a certificate seal
        rosette(s, 207, 84, 66, "blue", "blue", False)
    elif repo == "CodeCollab":  # two people's lines, woven together
        for who, tone in ((0, c), (1, dim)):
            for k in range(9):
                d = "".join(f"{'L' if x else 'M'}{x} {84 + math.sin(x / 415 * math.pi * 3 + who * math.pi) * (46 - k * 4.6):.1f}" for x in range(0, 416, 5))
                s.add(f'<path d="{d}" stroke="{tone}" stroke-width=".9" stroke-opacity="{.8 - k * .06:.2f}"/>')
    elif repo == "ImposterGame":  # everyone looks the same, except one
        for i in range(27):
            x, y, odd = 63 + i % 9 * 36, 48 + i // 9 * 36, i == 15
            s.add(f'<circle cx="{x}" cy="{y}" r="10.5" ' + (f'fill="{c}"/>' if odd else f'stroke="{dim}" stroke-opacity=".55"/>'))
    else:  # a drum of tickets, one drawn
        for i in range(1, 210):
            r, a = 4.75 * math.sqrt(i), i * 2.39996
            win = i == 118
            s.add(f'<circle cx="{207 + r * math.cos(a) * 1.9:.1f}" cy="{84 + r * math.sin(a):.1f}" r="{6 if win else 1.5}" fill="{c if win else dim}" fill-opacity="{1 if win else .6}"/>')


def card(t, spec, info):
    """Picture on top, name in two tones, one light line of text."""
    repo, title, col, desc = spec
    own = repo == "shaikhsameer18"
    lang = "Markdown and Excel" if own else (info.get("primaryLanguage") or {}).get("name", "Code")
    stars, forks = info.get("stargazerCount", 0), info.get("forkCount", 0)
    s = SVG(415, 300, t, f"{plain(title)}. {desc} {lang}" + ("" if own else f", {stars} stars, {forks} forks") + ".")
    s.add(f'<clipPath id="k"><rect width="415" height="300" rx="14"/></clipPath><g clip-path="url(#k)"><rect width="415" height="168" fill="{s.c["panel"]}"/>')
    art(s, repo, col)
    s.add("</g>")
    s.duo(24, 212, title, 29, col)
    s.text(24, 241, desc, 20.5, "dim")
    x = s.text(24, 275, lang, 17.5, "dim") + 20
    if not own:
        for name, n in (("star", stars), ("git-fork", forks)):
            if n:
                s.add(f'<path transform="translate({x:.1f} 261) scale(.68)" stroke="{s.c["dim"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="{ICONS[name]}"/>')
                x = s.text(x + 21, 275, str(n), 17.5, "dim") + 14
    s.add(f'<rect x=".5" y=".5" width="414" height="299" rx="13.5" stroke="{s.c["line"]}"/>')
    return s


def year(t, m, d):
    """One circle per week on a single line. The area of the circle is the number of contributions."""
    W, H = (400, 250) if m else (860, 250)
    s = SVG(W, H, t, f"{d['total']} contributions in the last year. Each circle is a week, and bigger means busier.")
    sums = [sum(c for _, c in w) for w in d["weeks"]]
    top, R, pad, y = max(sums) or 1, 34 if m else 50, 36 if m else 52, 158 if m else 150
    step = (W - pad * 2) / max(1, len(sums) - 1)
    n = str(d["total"])
    cut = max(1, len(n) // 2)
    x = s.duo(0, 60 if m else 66, f"[{n[:cut]}]{n[cut:]}", 58 if m else 68, "clay")
    s.text(x + 14, 60 if m else 66, "contributions", 26 if m else 32, "dim")
    s.add(f'<path d="M0 {y}H{W}" stroke="{s.c["line"]}"/>')
    big = {i for i in sorted(range(len(sums)), key=lambda i: -sums[i])[:3] if sums[i]}
    last = ""
    for i, c in enumerate(sums):
        cx, day = pad + i * step, dt.date.fromisoformat(d["weeks"][i][0][0])
        r = max(2, R * math.sqrt(c / top)) if c else 1.2
        s.add(f'<circle cx="{cx:.1f}" cy="{y}" r="{r:.1f}" ' + (f'fill="{s.c["clay" if i in big else "blue"]}" fill-opacity=".28" stroke="{s.c["clay" if i in big else "blue"]}"/>' if c else f'fill="{s.c["dim"]}" fill-opacity=".7"/>'))
        name = day.strftime("%b")
        if name != last and day.day <= 7 and (not m or day.month % 3 == 1) and cx < W - 24:
            s.text(cx, H - 12, name, 16 if m else 17.5, "dim", anchor="middle")
        last = name
    return s


if __name__ == "__main__":
    login, out = sys.argv[1], pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads(pathlib.Path(os.environ["SAMPLE"]).read_text()) if "SAMPLE" in os.environ else fetch(login)
    for t in PALETTE:
        for spec in CARDS:
            (out / f"repo-{spec[0].lower()}-{t}.svg").write_text(card(t, spec, data["repos"].get(spec[0], {})).out(), encoding="utf-8")
        for m in (False, True):
            (out / f"year{'-mobile' if m else ''}-{t}.svg").write_text(year(t, m, data).out(), encoding="utf-8")
    print(data["total"], "contributions,", len(data["repos"]), "repos")
