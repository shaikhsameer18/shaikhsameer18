"""Draws the live stats panel from GitHub's own API. Run by the daily workflow.

    GITHUB_TOKEN=... python3 scripts/stats.py <login> <output folder>
"""
import json
import os
import pathlib
import sys
import urllib.request
from kit import SVG

QUERY = """query($login:String!){user(login:$login){
 contributionsCollection{contributionCalendar{totalContributions}}
 repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){
  totalCount nodes{stargazerCount languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name}}}}}}}"""


def fetch(login):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        {"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": login})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors"):
        sys.exit(f"GitHub API error: {data['errors']}")
    u = data["data"]["user"]
    repos, langs = u["repositories"], {}
    for n in repos["nodes"]:
        for e in n["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    return dict(contributions=u["contributionsCollection"]["contributionCalendar"]["totalContributions"],
                repos=repos["totalCount"], stars=sum(n["stargazerCount"] for n in repos["nodes"]), langs=langs)


def draw(d, theme, mobile):
    total = sum(d["langs"].values()) or 1
    top = sorted(d["langs"].items(), key=lambda kv: -kv[1])[:4]
    shares = [(n, v / total * 100) for n, v in top]
    if (rest := 100 - sum(p for _, p in shares)) > .5:
        shares.append(("Other", rest))
    cols = ["cyan", "purple", "green", "amber", "mute"]
    cells = [(f"{d['contributions']:,}", "contributions, last year", "cyan"),
             (f"{d['repos']:,}", "public repos", "green"), (f"{d['stars']:,}", "stars", "amber")]
    title = ("GitHub activity. " + ", ".join(f"{v} {n}" for v, n, _ in cells) + ". Languages: "
             + ", ".join(f"{n} {p:.0f}%" for n, p in shares) + ".")
    W = 400 if mobile else 860
    pad = 20 if mobile else 24
    s = SVG(W, 198 if mobile else 176, theme, title)
    s.frame()
    s.titlebar("activity.log", "UPDATED DAILY")
    xs = (pad, 236, 330) if mobile else (pad, 390, 640)
    for x, (v, n, c) in zip(xs, cells):
        s.text(x, 78, v, 28, c, "d")
        s.text(x, 98, n if not mobile else {"contributions, last year": "contributions / yr", "public repos": "repos"}.get(n, n), 12, "mute")
    y, x, bw = 118, pad, W - 2 * pad
    for (n, p), c in zip(shares, cols):
        w = bw * p / 100
        s.add(f'<rect x="{x:.1f}" y="{y}" width="{max(w - 2, 1):.1f}" height="8" rx="2" fill="{s.c[c]}"/>')
        x += w
    x, y = pad, 152
    for (n, p), c in zip(shares, cols):
        lab = f"{n} {p:.0f}%"
        w = s.width(lab, 12) + 34
        if x + w - 20 > W - pad:
            x, y = pad, y + 24
        s.add(f'<circle cx="{x + 4}" cy="{y - 4}" r="4" fill="{s.c[c]}"/>')
        s.text(x + 14, y, lab, 12, "text")
        x += w
    return s


if __name__ == "__main__":
    login, out = sys.argv[1], pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads(os.environ["STATS_SAMPLE"]) if "STATS_SAMPLE" in os.environ else fetch(login)
    for t in ("dark", "light"):
        for m in (False, True):
            (out / f"stats{'-mobile' if m else ''}-{t}.svg").write_text(draw(data, t, m).out(), encoding="utf-8")
    print({k: v for k, v in data.items()})
