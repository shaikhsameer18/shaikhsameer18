# How this page works

| Part | File | Runs |
| :-- | :-- | :-- |
| Game and visitor wall | [`play/play.py`](../play/play.py) | When a visitor opens an issue |
| Repo cards and contribution blocks | [`live.py`](live.py) | Every day |
| Banner, headings, tickers and game pieces | [`build.py`](build.py) | By hand |
| Colours and drawing helpers | [`kit.py`](kit.py) | Used by the others |

Everything uses the Python standard library. Issue titles must match an exact pattern, and nothing else a visitor types is used.

**Want one like it?** Fork the repo, change the names in `live.py` and `play.py`, and turn on Actions.

Letter shapes come from Anton, Abril Fatface, Pacifico, Press Start 2P, Rubik Glitch, Rubik Mono One, Space Grotesk, Space Mono, UnifrakturMaguntia and Monoton (all SIL Open Font License 1.1). Icons come from Tabler Icons (MIT).
