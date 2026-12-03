[![make.fun · u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![rank](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/imnotripper/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![reward](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/imnotripper/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

# Planet Earth v2.0 Patch Notes

Entry for the make.fun bounty [Planet Earth v2.0 Patch Notes](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c): the sharpest one-line patch note for Planet Earth v2.0, in under 180 characters and nothing else.

## The entry

> Fixed: GPS no longer recalculates after you have already missed the turn.

**73 characters, one line, no trailing newline.**

The joke is a timing inversion everyone has lived: the navigator stays silent
exactly while the turn is still available, then springs into action the moment
it is too late. Framed as a shipped fix, it reads like a real changelog line —
"Fixed:" plus a regression nobody asked for — and keeps a straight engineer's
face all the way to the punchline, which is the missed turn itself.

Ten candidates were written and duelled pairwise — see
[CANDIDATES.md](CANDIDATES.md) — and this one won the Groq second-opinion
round-robin (7/10 games) and the head-to-head against the dryer "processing
fee" line, because its surprise is a lived experience rather than a metaphor:
the GPS really does behave this way, and the fix names the exact moment it
fails. The Wi-Fi line lost nearly every duel (1/10): its "hallway" setup spends
too many words before the turn, which is exactly what the judge's fifth
criterion punishes.

Field study: the competition runs blind rounds, so the leaderboard shows no
public artifacts — no field entries were visible to study. The entry was built
against the judge's published brief instead: genuine patch-note voice first,
specific surprise second, straight face throughout.

## How it runs

`main.py` (Python 3, stdlib only, deterministic, no network) writes the line
to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set) and
self-checks the competition gate before writing: 1–180 characters, a single
line, not whitespace-only, no leading/trailing whitespace, no trailing newline.
