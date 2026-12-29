"""Runs the game and the visitor wall. Visitors open an issue, this script reads it and updates the README.

Issue titles are the only input. They must match one of two exact patterns, so nothing a visitor types
can reach the page or the shell. Free text is never copied anywhere.
"""
import datetime as dt
import json
import os
import pathlib
import random
import re
import urllib.request

ROOT = pathlib.Path(__file__).parent.parent
STATE, README = ROOT / "play" / "state.json", ROOT / "README.md"
REPO = os.environ.get("GITHUB_REPOSITORY", "shaikhsameer18/shaikhsameer18")
COLS, ROWS = 7, 6
STAMPS = {"wave": "👋", "coffee": "☕", "shield": "🛡️", "rocket": "🚀"}
TITLE = re.compile(r"(?:play: ([1-7])|sign: (wave|coffee|shield|rocket))")
LOGIN = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})")


def line(b, who):
    """The four winning cells, or None. A column is a string of r and b, bottom first."""
    at = lambda c, r: 0 <= c < COLS and 0 <= r < len(b[c]) and b[c][r] == who
    for c in range(COLS):
        for r in range(ROWS):
            for dc, dr in ((1, 0), (0, 1), (1, 1), (1, -1)):
                cells = [(c + dc * k, r + dr * k) for k in range(4)]
                if all(at(*x) for x in cells):
                    return cells
    return None


def moves(b):
    return [c for c in (3, 2, 4, 1, 5, 0, 6) if len(b[c]) < ROWS]


def put(b, c, who):
    return [col + who if i == c else col for i, col in enumerate(b)]


def firewall(b, rnd=random):
    """Good, but beatable: takes a win, blocks a loss, avoids handing one over, and otherwise plays loosely."""
    opts = moves(b)
    for who in "br":
        for c in opts:
            if line(put(b, c, who), who):
                return c
    safe = [c for c in opts if not any(line(put(put(b, c, "b"), d, "r"), "r") for d in moves(put(b, c, "b")))] or opts
    return rnd.choices(safe, weights=[4 - abs(3 - c) for c in safe])[0]


def new_state():
    return dict(board=[""] * COLS, over="", score=dict(visitors=0, firewall=0, draws=0), players={}, last=[], wall=[])


def play(s, c, user):
    if s["over"]:
        s["board"], s["over"] = [""] * COLS, ""
    if len(s["board"][c]) >= ROWS:
        return f"Column {c + 1} is full. Pick another one."
    s["board"] = put(s["board"], c, "r")
    s["last"] = [[user, c + 1]] + s["last"][:4]
    if user:
        s["players"].setdefault(user, 0)
    if line(s["board"], "r"):
        s["over"] = "visitors"
        s["score"]["visitors"] += 1
        if user:
            s["players"][user] += 1
        return f"You dropped into column {c + 1} and **broke through the firewall!** 🎉"
    msg = f"You dropped into column {c + 1}."
    if moves(s["board"]):
        f = firewall(s["board"])
        s["board"] = put(s["board"], f, "b")
        msg += f" The firewall answered in column {f + 1}."
        if line(s["board"], "b"):
            s["over"] = "firewall"
            s["score"]["firewall"] += 1
            return msg + " **It blocked the attack.** Your next move starts a new game."
    if not moves(s["board"]):
        s["over"] = "draws"
        s["score"]["draws"] += 1
        return msg + " The board is full, so it's a draw."
    return msg + " Your turn again."


def sign(s, stamp, user):
    if not user:
        return "Only personal GitHub accounts can sign the wall."
    s["wall"] = [[user, stamp, dt.date.today().isoformat()]] + [w for w in s["wall"] if w[0].lower() != user.lower()]
    return f"You're on the wall {STAMPS[stamp]} Thanks for stopping by!"


def link(title):
    body = "Press the green button to send this. The page updates in under a minute."
    return f"https://github.com/{REPO}/issues/new?title={title.replace(': ', '%3A+')}&body={body.replace(' ', '+').replace(chr(39), '%27')}"


def draw_game(s):
    b, win = s["board"], set(line(s["board"], "r") or line(s["board"], "b") or [])
    a = lambda c, inner: f'<a href="{link(f"play: {c + 1}")}">{inner}</a>'
    img = lambda f, alt, h: f'<img src="assets/game/{f}.svg" alt="{alt}" width="44">'
    rows = ["".join(a(c, img(f"drop-{c + 1}", f"Play column {c + 1}", 40)) for c in range(COLS))]
    for r in reversed(range(ROWS)):
        row = ""
        for c in range(COLS):
            k = {"r": "red", "b": "blue"}[b[c][r]] if r < len(b[c]) else "empty"
            row += a(c, img(k + ("-win" if (c, r) in win else ""), {"red": "Visitor", "blue": "Firewall", "empty": "Empty"}[k], 48))
        rows.append(row)
    head = {"": "**Your move.** Click any column.", "visitors": "**Visitors broke through!** Click any column to start a new game.",
            "firewall": "**The firewall held.** Click any column to try again.", "draws": "**It's a draw.** Click any column to start again."}[s["over"]]
    sc = s["score"]
    out = f"{head}\n\n" + "<p>\n" + "<br>\n".join(rows) + "\n</p>\n\n"
    out += f"❌ Visitors **{sc['visitors']}** · 🛡️ Firewall **{sc['firewall']}** · Draws **{sc['draws']}** · Players **{len(s['players'])}**\n"
    who = [f"[{u}](https://github.com/{u}) played {c}" for u, c in s["last"] if u]
    if who:
        out += "\n**Last moves:** " + " · ".join(who) + "\n"
    best = sorted((kv for kv in s["players"].items() if kv[1]), key=lambda kv: -kv[1])[:3]
    if best:
        out += "\n**Top players:** " + " · ".join(f"[{u}](https://github.com/{u}) {n}" for u, n in best) + "\n"
    return out


def draw_wall(s):
    out = "**Leave a stamp:** " + " &nbsp; ".join(f"[{e} {k.title()}]({link('sign: ' + k)})" for k, e in STAMPS.items()) + "\n\n"
    if not s["wall"]:
        return out + "Nobody has signed yet. **You could be the first.**\n"
    cells = [f'<td align="center"><a href="https://github.com/{u}"><img src="https://github.com/{u}.png?size=96" width="48" alt="{u}"><br><sub>{STAMPS[k]} {u}</sub></a></td>' for u, k, _ in s["wall"][:24]]
    out += "<table>\n" + "\n".join("<tr>" + "".join(cells[i:i + 6]) + "</tr>" for i in range(0, len(cells), 6)) + "\n</table>\n"
    return out + f"\n**{len(s['wall'])}** signed so far\n"


def render(s):
    t = README.read_text(encoding="utf-8")
    for name, body in (("game", draw_game(s)), ("wall", draw_wall(s))):
        t, n = re.subn(rf"(<!-- {name}:start -->).*?(<!-- {name}:end -->)", lambda m: f"{m[1]}\n{body}\n{m[2]}", t, flags=re.S)
        assert n == 1, name
    README.write_text(t, encoding="utf-8")


def api(method, path, body=None):
    req = urllib.request.Request(f"https://api.github.com/repos/{REPO}{path}", json.dumps(body).encode() if body else None,
                                 {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json"}, method=method)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


if __name__ == "__main__":
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else new_state()
    done = []
    if "GITHUB_TOKEN" in os.environ:  # every waiting move, oldest first, so none is lost when several arrive together
        for i in api("GET", "/issues?state=open&sort=created&direction=asc&per_page=100"):
            m = None if "pull_request" in i else TITLE.fullmatch(i["title"].strip().lower())
            if m:
                login = i["user"]["login"]
                user = login if LOGIN.fullmatch(login) else ""
                done.append((i["number"], play(state, int(m[1]) - 1, user) if m[1] else sign(state, m[2], user)))
    STATE.write_text(json.dumps(state, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    render(state)
    (ROOT / "play" / "replies.json").write_text(json.dumps(done), encoding="utf-8")
    print(len(done), "handled")
