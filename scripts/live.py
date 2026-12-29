"""Draws the repo cards and the contribution city from GitHub's API. Run daily by the workflow.

    GITHUB_TOKEN=... python3 scripts/live.py <login> <output folder>
"""
import datetime as dt
import json
import os
import pathlib
import random
import sys
import urllib.request
from kit import SVG, wrap

CARDS = [  # repo, title, icon, colour, description
    ("shaikhsameer18", "GRC Lab", "shield-check", "sage", "Security audit kits for a made-up company. Fork them and use them."),
    ("CodeCollab", "CodeCollab", "code", "sky", "Code, run, sketch and push to GitHub together in one shared room."),
    ("ImposterGame", "ImposterGame", "device-gamepad-2", "rose", "A multiplayer bluffing game over WebSockets. No signup."),
    ("LotteryVault", "LotteryVault", "ticket", "sand", "An on-chain lottery. The contract holds the pot and pays the winner."),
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
                weeks=[(w["contributionDays"][0]["date"], sum(d["contributionCount"] for d in w["contributionDays"])) for w in cal["weeks"]])


def card(t, spec, info):
    repo, title, ic, col, desc = spec
    lang = (info.get("primaryLanguage") or {}).get("name", "Markdown") if repo != "shaikhsameer18" else "Markdown + Excel"
    stars, forks = info.get("stargazerCount", 0), info.get("forkCount", 0)
    s = SVG(415, 158, t, f"{title}. {desc} {lang}, {stars} stars, {forks} forks.")
    s.rect(.5, .5, 414, 157, "bg", "line", 16)
    s.add(f'<rect x="20" y="20" width="42" height="42" rx="13" fill="{s.c[col]}" fill-opacity=".16"/>')
    s.icon(ic, 30, 30, 22, col)
    s.text(76, 48, title, 20, "text", "b")
    for i, ln in enumerate(wrap(desc, 14.5, 375)):
        s.text(20, 86 + i * 20, ln, 14.5, "mute")
    s.add(f'<circle cx="25" cy="136" r="5" fill="{s.c[col]}"/>')
    x = s.text(37, 141, lang, 13.5, "text") + 20
    if repo != "shaikhsameer18":
        for name, n in (("star", stars), ("git-fork", forks)):
            s.icon(name, x, 128, 16, "mute")
            x = s.text(x + 21, 141, str(n), 13.5, "text") + 16
        if info.get("pushedAt"):
            s.text(395, 141, dt.date.fromisoformat(info["pushedAt"][:10]).strftime("%b %Y"), 13.5, "mute", "s", "end")
    return s


def city(t, m, d):
    """One building for each week. Busy weeks build towers, quiet weeks grow trees."""
    weeks = d["weeks"][-26:] if m else d["weeks"]
    W, H, base = (400, 270, 214) if m else (860, 290, 234)
    pad = 20 if m else 28
    s = SVG(W, H, t, f"{d['total']} contributions in the last year, drawn as a city. Each building is one week.")
    s.grad("sk", (0, "s1", 1), (.7, "s2", 1), (1, "s3", 1))
    s.add(f'<rect width="{W}" height="{H}" fill="url(#sk)"/>')
    rnd = random.Random(9)
    if t == "dark":
        for i in range(26 if m else 50):
            s.add(f'<circle class="s{i % 3}" cx="{rnd.randint(6, W - 6)}" cy="{rnd.randint(8, 120)}" r="1" fill="{s.c["orb"]}" opacity=".6"/>')
    x = s.text(pad, 48, str(d["total"]), 32, "text", "b") + 10
    s.text(x, 47, "contributions in the last year" if not m else "contributions", 16, "text")
    s.text(pad, 72, "Each building is one week" + (", last 6 months" if m else ". Busy weeks build towers, quiet weeks grow trees."), 14, "text")
    top, step = max(c for _, c in weeks) or 1, (W - 2 * pad) / len(weeks)
    s.add(f'<rect y="{base}" width="{W}" height="{H - base}" fill="{s.c["near"]}"/>')
    month = ""
    for i, (date, c) in enumerate(weeks):
        x, w = pad + i * step, step - 2
        if c:
            h = 20 + (c / top) ** .55 * 96
            s.add(f'<path d="M{x:.1f} {base}V{base - h + 3:.1f}q0-3 3-3h{w - 6:.1f}q3 0 3 3V{base}Z" fill="{s.c["near"]}"/>')
            if c > top * .5:
                s.add(f'<path d="M{x + w / 2:.1f} {base - h:.1f}v-10" stroke="{s.c["near"]}" stroke-width="1.5"/><circle class="s1" cx="{x + w / 2:.1f}" cy="{base - h - 11:.1f}" r="1.8" fill="{s.c["rose"]}"/>')
            for r in range(int((h - 8) // 9)):
                for k in range(2):
                    if rnd.random() < .72:
                        s.add(f'<rect class="l{rnd.randint(0, 4)}" x="{x + 2.6 + k * (w - 4) / 2:.1f}" y="{base - h + 6 + r * 9:.1f}" width="3.2" height="4.5" rx=".7" fill="{s.c["lamp"]}"/>')
        else:
            k = rnd.uniform(.8, 1.25)
            s.add(f'<path d="M{x + w / 2:.1f} {base}v-7" stroke="{s.c["near"]}" stroke-width="2"/><ellipse cx="{x + w / 2:.1f}" cy="{base - 11 * k:.1f}" rx="{4.6 * k:.1f}" ry="{6.5 * k:.1f}" fill="{s.c["sage"]}" opacity="{.5 if t == "dark" else .6}"/>')
        mon = dt.date.fromisoformat(date).strftime("%b")
        if mon != month and i < len(weeks) - 2:
            if i:
                s.text(x, base + 27, mon, 12.5, "#c3ccd8" if t == "dark" else "#22303a")
            month = mon
    s.css.append("@keyframes tw{50%{opacity:.15}}.s0{animation:tw 5s infinite}.s1{animation:tw 3.4s infinite}.s2{animation:tw 6.5s infinite}"
                 "@keyframes li{0%,72%{opacity:.95}82%,96%{opacity:.15}}" + "".join(f".l{i}{{animation:li {9 + i * 3}s {i * 1.7}s infinite}}" for i in range(5)))
    return s


if __name__ == "__main__":
    login, out = sys.argv[1], pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads(pathlib.Path(os.environ["SAMPLE"]).read_text()) if "SAMPLE" in os.environ else fetch(login)
    for t in ("dark", "light"):
        for spec in CARDS:
            (out / f"repo-{spec[1].replace(' ', '-').lower()}-{t}.svg").write_text(card(t, spec, data["repos"].get(spec[0], {})).out(), encoding="utf-8")
        for m in (False, True):
            (out / f"city{'-mobile' if m else ''}-{t}.svg").write_text(city(t, m, data).out(), encoding="utf-8")
    print(data["total"], "contributions,", len(data["repos"]), "repos")
