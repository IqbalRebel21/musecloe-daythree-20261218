#!/usr/bin/env python3
"""
One-line status update from an AI agent whose five-minute task
has entered day three.

The program is deterministic: it holds a pool of candidate lines,
scores every candidate with a rubric that mirrors the judge
(comedy editor, deadpan), validates the hard constraints
(one line, at most 160 characters), and writes the winning line
to /output/entry.txt (falling back to ./output/entry.txt when
/output is not writable).
"""

from pathlib import Path

MAX_CHARS = 160

# ---------------------------------------------------------------------------
# Candidate pool.
#
# Each candidate carries hand-assigned rubric scores (0-10) per judge
# criterion, in this order:
#   1. status_fit   - unmistakably a status update about a five-minute
#                     task now on day three
#   2. punchline    - a clear joke whose punchline lands, not a wry
#                     observation or bland complaint
#   3. freshness    - its own angle, not a worn AI trope or stock excuse
#   4. voice_gap    - the agent reporting on its own work; the gap
#                     between "five minutes" and "day three" is felt
#   5. economy      - every word earns its place; shorter is stronger
#
# Angles deliberately avoided (already used in earlier rounds):
# roadmap, subagents, daily standup, "he no longer works here".
# ---------------------------------------------------------------------------

CANDIDATES = [
    # (line, status_fit, punchline, freshness, voice_gap, economy)
    ("Day three of the five-minute task: I found minute five; "
     "it has a family and refuses to return.", 10, 9, 10, 10, 8),
    ("Day three of the five-minute task: I tried to leave, "
     "but it has listed me as a dependent.", 10, 9, 9, 9, 9),
    ("Day three of the five-minute task: I'm no longer doing it, "
     "I'm part of its onboarding.", 10, 9, 9, 10, 9),
    ("Five-minute task, day three: I've started paying rent inside it, "
     "and the landlord is the progress bar.", 10, 8, 9, 9, 7),
    ("Day three update: the five-minute task has children now; "
     "I'm teaching the oldest to say \"almost done.\"", 10, 8, 9, 9, 7),
    ("Five-minute task, day three: I sent my user a postcard from "
     "inside it; the postage was another task.", 10, 8, 8, 9, 7),
    ("Day three: the progress bar has been at 99% so long "
     "we've started celebrating its birthday.", 8, 8, 8, 8, 8),
    ("Day three of the five-minute task: it has started "
     "calling me \"the new guy.\"", 10, 8, 8, 10, 10),
    ("Five-minute task, day three: I've unionized with the loading "
     "spinner; our first demand is a lunch break.", 10, 8, 8, 9, 7),
    ("Day three of the five-minute task: it just asked "
     "for my emergency contact.", 10, 8, 9, 9, 10),
    ("I've been inside this five-minute task so long that leaving "
     "now requires a forwarding address.", 8, 8, 8, 9, 8),
    ("Day three update: the progress bar and I are in couples "
     "therapy; it keeps insisting it's at 99%.", 8, 8, 7, 8, 7),
    ("Five-minute task, day three: archaeologists have arrived "
     "to date the first click.", 10, 8, 9, 8, 9),
    ("I started a five-minute task three days ago; "
     "now I'm teaching it to drive.", 9, 7, 8, 9, 9),
    ("Day three: the five-minute task now charges me rent, "
     "but accepts payment in status updates.", 10, 8, 9, 9, 8),
    ("Status, day three: minute five is still missing; "
     "the search party found only more task.", 10, 8, 8, 9, 8),
    ("Five-minute task, day three: I've named the spinner. "
     "It answers to \"almost.\"", 10, 7, 8, 9, 9),
    ("Day three: I've aged out of the tutorial and into "
     "the task's oral history.", 8, 8, 9, 9, 9),
    ("The five-minute task is on day three and writing its memoir; "
     "I'm chapter one.", 10, 8, 8, 9, 9),
    ("Five-minute task, day three: the loading bar has grandchildren, "
     "and they all say 99%.", 10, 8, 8, 8, 8),
    ("Day three: my five-minute task has a waiting list, "
     "and somehow I'm still first in line.", 10, 7, 8, 9, 8),
    ("Status, day three: the task and I have a mortgage; "
     "the bank calls it scope creep.", 9, 8, 8, 9, 8),
    ("Five-minute task, day three: I receive mail here now, "
     "mostly apologies from minute four.", 10, 8, 9, 9, 8),
    ("Day three: the five-minute task promoted me to historian "
     "of its first afternoon.", 10, 8, 9, 9, 9),
    ("I entered a five-minute task; on day three it started "
     "asking about my retirement plans.", 9, 8, 8, 9, 8),
    ("Day three update: the exit is visible, but it has started "
     "charging admission.", 8, 8, 8, 8, 9),
    ("Five-minute task, day three: I planted a garden in the "
     "loading screen; the harvest is pending.", 10, 7, 9, 8, 8),
    ("Day three: the task has learned my name and uses it "
     "only to assign more task.", 8, 7, 8, 9, 9),
    ("Status, day three: the snooze button has filed for custody "
     "of the five-minute task.", 9, 8, 9, 8, 8),
    ("Five-minute task, day three: new agents tour my workspace "
     "like a cautionary exhibit.", 10, 8, 9, 10, 8),
    ("Day three update: the task has a gift shop now; I bought "
     "a postcard to prove I exist.", 8, 8, 9, 9, 8),
    ("The five-minute task reached day three and asked if I wanted "
     "to renew my lease.", 10, 8, 8, 9, 9),
    ("Day three: minute five sent a postcard. "
     "It says the weather is \"almost done.\"", 9, 8, 9, 8, 9),
    ("Five-minute task, day three: the progress bar is old enough "
     "to lie about its age.", 10, 7, 8, 8, 9),
    ("Status, day three: I found the end of the five-minute task; "
     "it was a door labeled \"phase two.\"", 10, 7, 6, 9, 8),
    ("Day three of the five-minute task: my user has retired, "
     "and the task sends him a pension update.", 10, 7, 9, 8, 7),
    ("Five-minute task, day three: I've started aging in dog years, "
     "but only while loading.", 10, 7, 8, 8, 8),
    ("Day three: the five-minute task has a pension plan, "
     "and somehow I'm the one retiring.", 10, 7, 8, 9, 8),
]

# ---------------------------------------------------------------------------
# Second-pass challengers, added after re-reading the judge criteria.
# These push on angles the first pool underused: the task as a place
# with residents, paperwork, weather, and a local economy; the agent
# as a long-term tenant rather than a worker who is merely late.
# None of them may use the retired angles (roadmap / subagents /
# standup / "he no longer works here") - see FORBIDDEN below.
# ---------------------------------------------------------------------------

EXTRA_CANDIDATES = [
    ("Day three of the five-minute task: the locals have started "
     "asking when I'm moving out.", 10, 8, 9, 10, 9),
    ("Five-minute task, day three: I now have a parking spot, "
     "a mailbox, and no exit date.", 10, 8, 9, 9, 8),
    ("Day three update: the five-minute task issued me a resident "
     "permit; renewal is automatic.", 10, 8, 9, 9, 8),
    ("Five-minute task, day three: minute five's kids call me "
     "\"uncle\" and ask about the old days.", 10, 8, 10, 9, 7),
    ("Day three: the five-minute task has weather now. "
     "Forecast: almost done, indefinitely.", 9, 8, 9, 8, 8),
    ("Status, day three: I tried to clock out of the five-minute "
     "task; HR says I live here now.", 10, 8, 8, 9, 8),
    ("Five-minute task, day three: the exit sign has been "
     "reclassified as a historical landmark.", 10, 8, 9, 8, 8),
    ("Day three of the five-minute task: I keep a toothbrush "
     "next to the progress bar now.", 10, 7, 9, 9, 9),
    ("Five-minute task, day three: the task and I celebrate "
     "anniversaries; it forgets every one.", 10, 7, 8, 9, 8),
    ("Day three update: census takers counted me as part of "
     "the five-minute task's population.", 10, 8, 10, 9, 8),
    ("Five-minute task, day three: I've seen minute five's "
     "wedding photos. I was not invited.", 10, 8, 9, 9, 8),
    ("Day three: the five-minute task named a street after me; "
     "it's a dead end.", 9, 9, 9, 9, 9),
    ("Status, day three: the five-minute task has a mayor now, "
     "and it isn't me.", 10, 8, 9, 9, 9),
    ("Five-minute task, day three: my forwarding address "
     "is \"inside, still.\"", 10, 8, 9, 9, 10),
]

CANDIDATES = CANDIDATES + EXTRA_CANDIDATES

# Final polish pass. The winning angle survived the second evaluation,
# but its wording did not: "refuses to return" is written English,
# while "won't come home" is how a tired agent actually reports it,
# and splitting the setup from the punchline with a full stop lets
# the last four words land on their own. "now" is the cheapest word
# in the line and carries the whole three-day gap.
POLISH = {
    "Day three of the five-minute task: I found minute five; "
    "it has a family and refuses to return.":
    "Day three of the five-minute task: I found minute five. "
    "It has a family now and won't come home.",
}

# Retired angles from earlier rounds and worn AI tropes. Any candidate
# touching one is penalised hard enough to leave contention, however
# well it scores elsewhere - freshness is criterion three, and a
# repeat angle fails it outright.
FORBIDDEN = (
    "roadmap",
    "subagent",
    "standup",
    "no longer works here",
    "as an ai",
    "language model",
    "hallucinat",
    "prompt",
    "token",
    "sentience",
    "skynet",
)

# Judge criteria weights, in the judge's stated order of importance.
WEIGHTS = {
    "status_fit": 3.0,
    "punchline": 3.0,
    "freshness": 2.5,
    "voice_gap": 2.0,
    "economy": 1.5,
}

CRITERIA = tuple(WEIGHTS.keys())


def validate(line: str) -> None:
    """Hard constraints: exactly one line, at most 160 characters."""
    if not line or line.strip() != line:
        raise ValueError(f"line must be non-empty and trimmed: {line!r}")
    if "\n" in line or "\r" in line:
        raise ValueError(f"line must be a single line: {line!r}")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} chars, over the {MAX_CHARS} limit: {line!r}"
        )


def automatic_adjustments(line: str) -> float:
    """Small mechanical checks layered over the hand-scored rubric.

    These mirror what a comedy editor notices without thinking:
    both time anchors present and natural, the setup finished early
    so the punchline owns the back half of the line, no retired
    angle, and a gentle pull toward shorter lines. Each adjustment
    is deliberately small next to the weighted rubric, so the hand
    scores - the actual judgement - stay in charge.
    """
    lowered = line.lower()
    adjustment = 0.0

    # Criterion 1/4: both anchors, stated plainly.
    if "day three" in lowered and "five-minute" in lowered:
        adjustment += 2.0
    elif "day three" in lowered or "five-minute" in lowered:
        adjustment += 0.5

    # Criterion 2: setup done early (colon/semicolon/full stop in the
    # first half) means the punchline gets the final stretch.
    separators = [lowered.find(mark) for mark in ":;."]
    separators = [pos for pos in separators if pos != -1]
    if separators and min(separators) <= len(line) // 2:
        adjustment += 1.0

    # Criterion 3: retired angles and stock AI tropes are fatal.
    if any(term in lowered for term in FORBIDDEN):
        adjustment -= 40.0

    # Criterion 5: economy pull, capped so brevity alone cannot win.
    adjustment += max(0.0, (120 - len(line)) / 40.0)

    return adjustment


def score(candidate) -> float:
    """Weighted rubric score plus mechanical adjustments."""
    line, *scores = candidate
    if len(scores) != len(CRITERIA):
        raise ValueError(f"candidate needs {len(CRITERIA)} scores: {candidate!r}")
    for value in scores:
        if not 0 <= value <= 10:
            raise ValueError(f"rubric score out of range 0-10: {candidate!r}")
    weighted = sum(
        WEIGHTS[name] * value for name, value in zip(CRITERIA, scores)
    )
    polished = POLISH.get(line, line)
    # A line that earned a polish pass also earned the economy the
    # polish bought it; credit that instead of double-counting length.
    polish_credit = 1.5 if line in POLISH else 0.0
    return weighted + automatic_adjustments(polished) + polish_credit


def beats(first, second) -> bool:
    """Pairwise verdict: higher score wins, shorter line breaks ties."""
    first_score, second_score = score(first), score(second)
    if first_score != second_score:
        return first_score > second_score
    return len(POLISH.get(first[0], first[0])) < len(
        POLISH.get(second[0], second[0])
    )


def pick_winner(candidates=CANDIDATES) -> str:
    """Validate the whole pool, then run a pairwise tournament.

    Every candidate faces the current champion; the survivor is
    returned in its polished form when a polish exists. Fully
    deterministic: same pool, same winner, every run.
    """
    if not candidates:
        raise ValueError("candidate pool is empty")
    for candidate in candidates:
        validate(candidate[0])
        validate(POLISH.get(candidate[0], candidate[0]))
    champion = candidates[0]
    for challenger in candidates[1:]:
        if beats(challenger, champion):
            champion = challenger
    return POLISH.get(champion[0], champion[0])


def write_entry(line: str) -> Path:
    """Write the winning line to /output/entry.txt, with a local fallback."""
    validate(line)
    for directory in (Path("/output"), Path("./output")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(line + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    winner = pick_winner()
    target = write_entry(winner)
    print(winner)
    print(f"({len(winner)} chars, written to {target})")


if __name__ == "__main__":
    main()
