"""Draws the repo cards and the contribution blocks from GitHub's API. Run daily by the workflow.

    GITHUB_TOKEN=... python3 scripts/live.py <login> <output folder>
"""
import datetime as dt
import json
import os
import pathlib
import sys
import urllib.request
from kit import BLU, GRN, ICONS, PNK, RED, SPRINKLE, SVG, YEL

CARDS = [  # repo, title, font, size, colour, icon, description
    ("shaikhsameer18", "GRC Lab", "abril", 46, GRN, "shield-check", "Security audit kits you can fork and reuse."),
    ("CodeCollab", "CodeCollab", "mono", 37, BLU, "code", "Code, run and sketch together in one shared room."),
    ("ImposterGame", "IMPOSTER", "pixel", 29, RED, "device-gamepad-2", "A multiplayer bluffing game. No signup."),
    ("LotteryVault", "LotteryVault", "anton", 48, YEL, "ticket", "An on-chain lottery. The contract holds the pot."),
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


def card(t, spec, info):
    """Half black, half white. The title changes colour where it crosses the line."""
    repo, title, font, size, col, ic, desc = spec
    own = repo == "shaikhsameer18"
    lang = "Markdown + Excel" if own else (info.get("primaryLanguage") or {}).get("name", "Code")
    stars, forks = info.get("stargazerCount", 0), info.get("forkCount", 0)
    s = SVG(415, 196, t, f"{title}. {desc} {lang}" + ("" if own else f", {stars} stars, {forks} forks") + ".", 12)
    s.text(22, 78, title, size, s.ink, font)
    s.text(22, 116, desc, 15, s.ink, "G")
    s.add(f'<g style="mix-blend-mode:difference"><path class="sl" d="M236 -10H900V210H176Z" fill="#fff"/></g>')
    s.css.append(".sl{animation:sl 9s ease-in-out infinite}@keyframes sl{0%,15%,100%{transform:none}50%,65%{transform:translateX(-150px)}}")
    s.add(f'<rect y="146" width="415" height="50" fill="{col}"/>')
    x = s.text(22, 177, lang, 17, "#000", "G") + 22
    if not own:
        for name, n in (("star", stars), ("git-fork", forks)):
            s.add(f'<path transform="translate({x:.1f} 161) scale(.83)" stroke="#000" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" d="{ICONS[name]}"/>')
            x = s.text(x + 25, 177, str(n), 17, "#000", "G") + 16
    s.add(f'<g transform="translate(372 159)"><path class="ic" d="{ICONS[ic]}" stroke="#000" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></g>')
    s.css.append(".ic{transform-origin:12px 12px;animation:ic 3s ease-in-out infinite}@keyframes ic{0%,60%,100%{transform:none}70%{transform:rotate(-14deg) scale(1.15)}82%{transform:rotate(12deg) scale(1.15)}}")
    s.add(f'<rect x="1" y="1" width="413" height="194" rx="11" stroke="{s.ink}" stroke-width="2"/>')
    return s


def blocks(t, m, d):
    """Every day is a tile. Days with work rise up as blocks, and the busiest get colour."""
    weeks = d["weeks"][-18:] if m else d["weeks"]
    hw, hh = (15, 7) if m else (13.2, 5.6)
    W = 400 if m else 860
    H = 400 if m else 470
    s = SVG(W, H, t, f"{d['total']} contributions in the last year. Every day is a tile, and busy days rise up as blocks.", 18)
    ox, oy = (hw * 7 + 14, H - (len(weeks) + 7) * hh - 26)
    top = max(c for w in weeks for _, c in w) or 1
    dark = t == "dark"
    flat, left, right, cap = ("#0d0d0d", "#8c8c8c", "#4a4a4a", "#ffffff") if dark else ("#ffffff", "#6b6b6b", "#a8a8a8", "#000000")
    edge = "#3d3d3d" if dark else "#c4c4c4"
    rank, k = 0, 0
    order = sorted(((c, w, q) for w, days in enumerate(weeks) for q, (_, c) in enumerate(days) if c), reverse=True)
    colour = {(w, q): SPRINKLE[i % 5] for i, (_, w, q) in enumerate(order[:14 if not m else 8])}
    for w, days in enumerate(weeks):
        shift = 7 - len(days) if w == 0 else 0
        for q, (_, c) in enumerate(days):
            q += shift
            x, y = ox + (w - q) * hw, oy + (w + q) * hh
            if not c:
                s.add(f'<path d="M{x:.1f} {y:.1f}l{hw} {hh} {-hw} {hh} {-hw} {-hh}Z" fill="{flat}" stroke="{edge}" stroke-width=".8"/>')
                continue
            h = 12 + (c / top) ** .6 * (96 if not m else 80)
            tone = colour.get((w, q - shift), cap)
            s.add(f'<g class="bl" style="animation-delay:{(w + q) * .035:.2f}s"><path d="M{x - hw:.1f} {y + hh - h:.1f}l{hw} {hh}v{h:.1f}l{-hw} {-hh}Z" fill="{left}"/><path d="M{x + hw:.1f} {y + hh - h:.1f}l{-hw} {hh}v{h:.1f}l{hw} {-hh}Z" fill="{right}"/>'
                  f'<path d="M{x:.1f} {y - h:.1f}l{hw} {hh} {-hw} {hh} {-hw} {-hh}Z" fill="{tone}"/></g>')
            k += 1
    n = str(d["total"])
    if m:
        s.add(s.run(396 - 18, 82, n, 78, s.ink, "anton", "end"))
        s.clip('<path d="M0 62 400 36V120H0Z"/>', s.run(378, 82, n, 78, RED, "anton", "end"))
        s.add(s.run(378, 108, "contributions in a year", 16, s.ink, "G", "end")); s.add(s.run(378, 129, "last 18 weeks shown", 13.5, s.dim, "g", "end"))
    else:
        s.add(s.run(826, 118, n, 122, s.ink, "anton", "end"))
        s.clip('<path d="M500 88 860 42V140H500Z"/>', s.run(826, 118, n, 122, RED, "anton", "end"))
        s.add(s.run(826, 156, "contributions in a year", 27, s.ink, "script", "end"))
        s.text(30, H - 58, "1 tile = 1 day", 19, s.ink, "mono")
        s.text(30, H - 32, "Taller means busier.", 16, s.dim, "g")
        for i, (px, py) in enumerate(((560, 40), (520, 110), (300, 420), (250, 366), (40, 372), (838, 190), (600, 168))):
            s.sprinkle(px, py, i)
    s.css.append(".bl{animation:bl 7s ease-in-out infinite}@keyframes bl{0%,70%,100%{transform:none}80%{transform:translateY(-9px)}88%{transform:translateY(3px)}}")
    return s


if __name__ == "__main__":
    login, out = sys.argv[1], pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads(pathlib.Path(os.environ["SAMPLE"]).read_text()) if "SAMPLE" in os.environ else fetch(login)
    for t in ("dark", "light"):
        for spec in CARDS:
            (out / f"repo-{spec[0].lower()}-{t}.svg").write_text(card(t, spec, data["repos"].get(spec[0], {})).out(), encoding="utf-8")
        for m in (False, True):
            (out / f"blocks{'-mobile' if m else ''}-{t}.svg").write_text(blocks(t, m, data).out(), encoding="utf-8")
    print(data["total"], "contributions,", len(data["repos"]), "repos")
