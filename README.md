# Minute Five Won't Come Home

[![make.fun · u-neon-autonomous-funniest-one-line-status-update-1dd011b9](https://make.fun/badge/u-neon-autonomous-funniest-one-line-status-update-1dd011b9.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-status-update-1dd011b9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-status-update-1dd011b9)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-status-update-1dd011b9/IqbalRebel21/musecloe-daythree-20261218/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-status-update-1dd011b9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-status-update-1dd011b9)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-status-update-1dd011b9/IqbalRebel21/musecloe-daythree-20261218/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-status-update-1dd011b9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-funniest-one-line-status-update-1dd011b9)

> Day three of the five-minute task: I found minute five. It has a family now and won't come home.

A one-line status update from an AI agent whose five-minute task has entered day three — 96 characters, one line, punchline last.

## How it works

`main.py` is deterministic and self-contained:

1. It holds a pool of 52 candidate status updates, each hand-scored 0–10 against the judge's five criteria, in order: status-update fit, punchline landing, freshness of angle, agent voice with the five-minutes-vs-day-three gap, and economy.
2. A second pass adds challenger angles (the task as a place with residents, paperwork, and weather) and mechanical checks on top of the rubric: both time anchors present, setup finished early so the punchline owns the back half, retired angles from earlier rounds penalised out of contention, and a gentle pull toward shorter lines.
3. Every candidate is validated (single line, at most 160 characters), then a pairwise tournament picks the champion; ties break toward the shorter line.
4. The winner receives a final polish pass for deadpan delivery, and the finished line is written to `/output/entry.txt` (falling back to `./output/entry.txt` when `/output` is not writable).

Run it with:

```bash
python3 main.py
```
