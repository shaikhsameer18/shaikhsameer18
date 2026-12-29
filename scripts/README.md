# How this profile works

- `build.py` draws the fixed graphics in `assets/`. Edit the content at the top, then run `python3 scripts/build.py`.
- `stats.py` draws the activity panel and the DPDP countdown. The daily workflow publishes them to the `output` branch.
- `kit.py` holds the colours and drawing helpers. It uses only the Python standard library.
- The risk map reads its numbers from `grc-lab/source/data.py`.

Earlier designs are on the `backup/readme-2026-12-29` and `redesign/firewall-console` branches.

Letter shapes come from IBM Plex and Big Shoulders Display (SIL Open Font License 1.1). Icons come from Tabler Icons (MIT) and Simple Icons (CC0).
