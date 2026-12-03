# Candidates — Planet Earth v2.0 Patch Notes

Ten distinct angles, each one line and under 180 characters. Every line
commits to the changelog fiction ("Fixed:" / "Known issue:" / "Removed:") and
recasts a true, mildly annoying fact about the world as a software change.
No borrowed jokes, no stand-up voice, no explanation of the punchline.

## The candidates

1. C1 — (88 chars) "Fixed: Wi-Fi now works in the room you actually sit in, not just the hallway outside it."
2. C2 — (70 chars) "Fixed: dryers no longer charge one sock per cycle as a processing fee."
3. C3 — (67 chars) "Known issue: Mondays still ship before the weekend finishes saving."
4. C4 — (64 chars) "Fixed: snooze no longer grants nine extra minutes of false hope."
5. C5 — (60 chars) "Fixed: phones no longer land screen-down with 100% accuracy."
6. C6 — (57 chars) "Fixed: traffic now only spawns when you are already late."
7. C7 — (53 chars) "Fixed: rain now checks your calendar before starting."
8. C8 — (73 chars) "Fixed: GPS no longer recalculates after you have already missed the turn."
9. C9 — (38 chars) "Removed: mosquitoes' admin privileges."
10. C10 — (72 chars) "Known issue: sleep still requires eight hours and offers no skip button."

## Pairwise duels (Groq second opinion, gpt-oss-120b, order-swapped)

The top six by my own rubric read (C1, C2, C3, C4, C5, C8) were duelled in a
full round-robin — 15 pairs, each judged twice with the presentation order
swapped; inconsistent pairs split 1–1 and count as noise. The C4-vs-C8 pair
errored once on the first run (Groq helper failure) and was re-run with a
different seed, splitting 1–1 again. Full records: `duel-pairs.jsonl`,
`duel-results.jsonl`, `duel-results-c4c8.jsonl`.

| Candidate | Wins / games | Notes |
|---|---|---|
| C8 GPS | 7 / 10 | Beat C2 head-to-head; split with C4 and C5 |
| C2 dryer | 6 / 10 | Beat C4 and C5 on consistency; lost to C8 |
| C4 snooze | 6 / 10 | Beat C3 and C5; split with C1, C8 |
| C5 phone | 6 / 10 | Beat C1 and C3; split with C2, C8 |
| C3 Monday | 4 / 10 | Beat C1; Monday angle reads as the most familiar |
| C1 Wi-Fi | 1 / 10 | Lost nearly everything; the hallway setup spends too many words before the turn |

Head-to-head highlights from the judge's reasons: the dryer line won its games
on the "processing fee" metaphor ("turning the missing-sock annoyance into a
processing fee"); the GPS line won on "a sharper, more specific surprise that
turns a common GPS annoyance into a crisp, engineer-style fix"; the phone line
won on the ironic "100% accuracy" punchline; the snooze line won on the
specific "nine extra minutes of false hope".

C6, C7, C9, C10 did not reach the LLM round-robin: by my own rubric read they
trail the top six — traffic "spawns" is game diction without a second beat,
rain "checks your calendar" is a generic shape, mosquitoes' "admin privileges"
is punchy but the annoyance is generic, and sleep's "skip button" is clean but
flatter than the snooze line on the same theme.

## Winner

> Fixed: GPS no longer recalculates after you have already missed the turn.

Why it won: it is the only candidate whose surprise is a timing inversion the
reader has personally experienced (silence while the turn is available, action
the second it is gone), it names the exact failure moment, it keeps a perfect
straight face, and all 73 characters work on the turn — no setup clause, no
filler. It also beat the strongest rival (C2, the "processing fee" line)
head-to-head in the LLM duel, and my own rubric read agrees: on criterion 2
(specific surprise) and criterion 5 (words spent on the turn) it edges C2,
whose joke needs the fee metaphor to click first.
