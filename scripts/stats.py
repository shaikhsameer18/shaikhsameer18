"""Draws the live stats panel and the DPDP countdown from GitHub's own API. Run by the daily workflow.

    GITHUB_TOKEN=... python3 scripts/stats.py <login> <output folder>
"""
import datetime as dt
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
    shares = [(n, v / total * 100) for n, v in sorted(d["langs"].items(), key=lambda kv: -kv[1])[:4]]
    if (rest := 100 - sum(p for _, p in shares)) > .5:
        shares.append(("Other", rest))
    cols = ["blue", "gold", "green", "orange", "mute"]
    cells = [(f"{d['contributions']:,}", "contributions in a year", "gold"),
             (f"{d['repos']:,}", "public repos", "green"), (f"{d['stars']:,}", "stars", "blue")]
    title = ("GitHub activity. " + ", ".join(f"{v} {n}" for v, n, _ in cells) + ". Languages: "
             + ", ".join(f"{n} {p:.0f}%" for n, p in shares) + ".")
    W, pad = (400, 24) if mobile else (860, 30)
    s = SVG(W, 200 if mobile else 164, theme, title)
    s.frame(crop=False)
    for x, (v, n, c) in zip((pad, 214, 318) if mobile else (pad, 330, 560), cells):
        s.text(x, 60, v, 44, c, "d")
        s.text(x, 84, {"contributions in a year": "contributions", "public repos": "repos"}.get(n, n) if mobile else n, 13.5, "mute")
    x, y, bw = pad, 104, W - 2 * pad
    for (n, p), c in zip(shares, cols):
        w = bw * p / 100
        s.add(f'<rect x="{x:.1f}" y="{y}" width="{max(w - 3, 1):.1f}" height="10" rx="3" fill="{s.c[c]}"/>')
        x += w
    x, y = pad, 141
    for (n, p), c in zip(shares, cols):
        lab = f"{n} {p:.0f}%"
        w = s.width(lab, 13) + 36
        if x + w - 22 > W - pad:
            x, y = pad, y + 25
        s.add(f'<circle cx="{x + 4}" cy="{y - 4.5}" r="4" fill="{s.c[c]}"/>')
        s.text(x + 14, y, lab, 13, "text")
        x += w
    return s


def countdown(theme, mobile, today=None):
    """Days until the main DPDP duties start, 18 months after 13 November 2025."""
    today = today or dt.datetime.now(dt.timezone(dt.timedelta(hours=5, minutes=30))).date()
    start, mid, end = dt.date(2025, 11, 13), dt.date(2026, 11, 13), dt.date(2027, 5, 13)
    left = max((end - today).days, 0)
    msg = "days until the main DPDP duties start" if left else "The main DPDP duties are in force"
    W, pad = (400, 24) if mobile else (860, 30)
    s = SVG(W, 184 if mobile else 176, theme, f"{left} {msg}, 13 May 2027." if left else msg + ".")
    s.frame(crop=False)
    big = str(left) if left else "LIVE"
    s.text(pad, 72, big, 68, "blue", "d")
    x = pad + s.width(big, 68, "d") + 20
    if mobile:
        for i, ln in enumerate(("days until the main", "DPDP duties start") if left else ("DPDP duties are", "now in force")):
            s.text(x, 46 + i * 23, ln, 17, "text", "b")
    else:
        s.text(x, 48, msg, 21, "text", "b")
        s.text(x, 72, "India's Digital Personal Data Protection Act 2023 and Rules 2025", 14, "mute")
    y, a, b = 108, pad + 6, W - pad - 6
    at = lambda d: a + (b - a) * min(max((d - start).days / (end - start).days, 0), 1)
    s.add(f'<path d="M{a} {y}H{b}" stroke="{s.c["line"]}" stroke-width="6" stroke-linecap="round"/>'
          f'<path d="M{a} {y}H{at(today):.1f}" stroke="{s.c["blue"]}" stroke-opacity=".4" stroke-width="6" stroke-linecap="round"/>'
          f'<path class="bar" pathLength="1" d="M{a} {y}H{at(today):.1f}" stroke="{s.c["blue"]}" stroke-width="6" stroke-linecap="round"/>')
    s.css.append(".bar{stroke-dasharray:1;animation:bar 1.8s ease-out both}@keyframes bar{from{stroke-dashoffset:1}}")
    for d, l1, l2, an in ((start, "Nov 2025", "Rules notified", "start"), (mid, "Nov 2026", "Consent Managers", "middle"), (end, "May 2027", "Main duties", "end")):
        x, on = at(d), today >= d
        s.add(f'<circle cx="{x:.1f}" cy="{y}" r="8" fill="{s.c["blue" if on else "bg"]}" stroke="{s.c["blue"]}" stroke-width="2"/>')
        tx = {"start": pad, "middle": x, "end": W - pad}[an]
        s.text(tx, y + 30, l1, 13, "blue", "m", an)
        if mobile:
            s.text(tx, y + 50, l2 if an != "middle" else "Consent Mgrs", 12.5, "mute", "s", an)
        else:
            k = s.width(l1, 13, "m") + 10
            s.text({"start": pad + k, "middle": x, "end": W - pad - k}[an], y + (30 if an != "middle" else 48), l2, 13, "mute", "s", an)
    return s


if __name__ == "__main__":
    login, out = sys.argv[1], pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads(os.environ["STATS_SAMPLE"]) if "STATS_SAMPLE" in os.environ else fetch(login)
    for t in ("dark", "light"):
        for m in (False, True):
            tail = f"{'-mobile' if m else ''}-{t}.svg"
            (out / f"stats{tail}").write_text(draw(data, t, m).out(), encoding="utf-8")
            (out / f"dpdp{tail}").write_text(countdown(t, m).out(), encoding="utf-8")
    print(data)
