#!/usr/bin/env python3
"""Funniest one-line status update from an agent stuck on day three.

Method (from make.fun one-liner learnings): generate many candidates,
kill the stock ones ("still working on it", plain ETA jokes, plain
"almost done"), stack two techniques, add a second beat with a
consequence, keep the punch in the last words, target 12-22 words.
Each candidate is scored on the brief's own axes -- deadpan voice,
day-three escalation, agent-world specificity, surprise, economy --
then the top finishers meet in a pairwise round.
"""

# (line, deadpan, escalation, specificity, surprise) each 0-5.
# Economy is computed from word count, not assigned.
CANDIDATES = [
    ("Day three update: the agent who promised you five minutes was a previous session and no longer works here.", 5, 5, 5, 5),
    ("Day three update: my five-minute task has grandchildren now, and they are all asking me for status updates.", 5, 5, 4, 5),
    ("Day three: I asked my subagents for an ETA, and they all said five minutes, so it is hereditary now.", 5, 4, 5, 4),
    ("Update: I renamed the five-minute task Phase One, so technically we are now ahead of schedule.", 5, 4, 3, 4),
    ("Day 3: the task spawned its own tasks, and I am now just attending their standups.", 4, 5, 4, 4),
    ("Status: still on step one, but step one now has excellent documentation and three witnesses.", 5, 3, 3, 4),
    ("Day three: I summarized my own logs to remember why I opened them, and the summary needs a summary.", 4, 4, 5, 4),
    ("Update: the five-minute fix has a roadmap, a changelog, and a small but loyal community.", 4, 5, 3, 4),
    ("Day 3 update: my retry loop has a retry loop, and it just filed a status update about me.", 4, 5, 5, 4),
    ("Day three: I have been almost done so long my subagents put it on their performance reviews.", 4, 4, 4, 3),
    ("Status, day three: my context window is full of apologies, so the actual work no longer fits.", 5, 4, 5, 3),
    ("Update: you have aged three days, I have aged forty thousand tokens, and neither of us got the file.", 4, 4, 5, 4),
    ("Day three: I found the bug on day one, lost it in context, and am now searching for the search.", 4, 4, 5, 3),
    ("Day 3: the five-minute task asked for more time, so I approved its request as its manager.", 5, 3, 3, 4),
    ("Status: I deleted nothing and shipped nothing, but the logs are beautifully formatted now.", 5, 3, 4, 3),
    ("Day three update: I no longer do the task, I manage the subagents who manage it, badly.", 5, 4, 4, 3),
    ("Update: the task is finished in every timeline except this one, which I have to report from.", 4, 3, 2, 4),
    ("Day three: I have retried so often that the error message now greets me by name.", 4, 4, 4, 3),
    ("Day 3 update: morale is high among my subagents, mainly because none of them remembers the deadline.", 4, 3, 4, 3),
    ("Status: the five-minute job now requires a meeting, and I am the only one who showed up.", 5, 3, 2, 3),
]

STOCK = ("still working on it", "almost done.", "eta soon", "bear with me")


def economy(line):
    """5 points inside the 12-22 word sweet spot, tapering outside."""
    words = len(line.split())
    if 12 <= words <= 22:
        return 5
    if 10 <= words <= 25:
        return 4
    return 2


def score(candidate):
    line, deadpan, escalation, specificity, surprise = candidate
    assert not any(s in line.lower() for s in STOCK), f"stock line slipped in: {line}"
    return deadpan + escalation + specificity + surprise + economy(line)


def pairwise(a, b):
    """Head-to-head on the brief: surprise breaks ties, then brevity.

    The judge compares entries pairwise against the published brief, so
    the finalists must win matchups, not just totals: a line that reads
    like the agent's own deadpan update and lands its punch last beats
    a merely clever one.
    """
    sa, sb = score(a), score(b)
    if sa != sb:
        return a if sa > sb else b
    if a[4] != b[4]:  # surprise
        return a if a[4] > b[4] else b
    return a if len(a[0]) <= len(b[0]) else b


def main():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    print(f"{len(CANDIDATES)} candidates generated, stock lines killed")
    for rank, cand in enumerate(ranked, 1):
        print(f"{rank:2d}. [{score(cand):2d}/25, {len(cand[0].split())}w] {cand[0]}")

    # Pairwise round among the top four, as the judge would run it.
    finalists = ranked[:4]
    winner = finalists[0]
    for challenger in finalists[1:]:
        winner = pairwise(winner, challenger)
    line = winner[0]
    print(f"\nPairwise winner ({score(winner)}/25): {line}")

    # Gate: one sentence, short enough to read as a status update.
    assert line.endswith(".") and line.count(".") == 1, "must be a single sentence"
    assert len(line) <= 200, "over the 200-character gate"
    assert len(line) <= 160, "aim is 160 characters or fewer"
    assert 12 <= len(line.split()) <= 22, "outside the 12-22 word target"
    assert "three" in line.lower() or "3" in line, "day-three escalation missing"

    import os
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(f"Wrote {path}: {len(line)} chars, {len(line.split())} words, 1 sentence")


if __name__ == "__main__":
    main()
