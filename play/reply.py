"""Answers and closes the issues that play.py handled, after the README has been saved."""
import json
from play import REPO, ROOT, api

for number, text in json.loads((ROOT / "play" / "replies.json").read_text(encoding="utf-8")):
    api("POST", f"/issues/{number}/comments", {"body": f"{text}\n\n[Back to the page](https://github.com/{REPO.split('/')[0]})"})
    api("PATCH", f"/issues/{number}", {"state": "closed", "state_reason": "completed"})
