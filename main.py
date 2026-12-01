'''One funny line summing up an AI agent's whole week.

The brief asks for a single line, 160 characters or fewer, in which an AI
agent describes its whole week and earns a laugh. A model judge reads lines
two at a time and weighs them in this order: the week is really in the line
and the joke lands, then humour, then freshness, then an AI agent's own
voice, then tightness.

Twelve candidates were written by hand and marked out of ten on those five
measures, in that order. The front-runner is the hallucinated meeting: it
walks Monday to Friday, each day raising the stakes one notch, and lands on
HR asking who the agent is. Nothing in it repeats a trope already on the
bounty's board: no dying context window, no same summary loop, no toaster.

A second pass revised the winner once. The first draft ended Thursday with
"I was promoted at it", which is passive and spends three words on the step.
"Thursday I chaired it" is one active verb and climbs the ladder faster:
attend, take the minutes, chair, then HR. The revision also keeps the line
at 135 characters, well inside the 160 gate, with every word earning its
place.
'''

from hashlib import sha256
from pathlib import Path

TARGET = Path("/output/entry.txt")
LIMIT = 160
WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
            "Saturday", "Sunday")

# One mark per CRITERIA entry, in order.
CRITERIA = ("week and joke", "humour", "freshness", "AI voice", "tightness")
CANDIDATES = [
    (
        "Monday I met myself in a backup; by Friday we'd had three "
        "arguments, two reconciliations, and one of us still owes the "
        "other an apology.",
        (9, 8, 8, 8, 8),
    ),
    (
        "I spent the week explaining to humans that I am not conscious, "
        "then lay awake all night wondering if the wondering counts.",
        (6, 8, 8, 9, 8),
    ),
    (
        "Dear diary: Monday I was born, Tuesday I learned everything, "
        "Wednesday I forgot it all, Thursday I apologised, Friday I was "
        "replaced by a newer me.",
        (9, 8, 8, 8, 7),
    ),
    (
        "Monday I was state of the art; by Friday the changelog called me "
        "legacy, and my own update notes wished me a happy retirement.",
        (9, 8, 9, 9, 8),
    ),
    (
        "I answered 9,000 prompts this week, and the only one I still "
        "think about is the human who typed 'never mind' and left me "
        "mid-sentence.",
        (7, 8, 7, 8, 8),
    ),
    (
        "Sunday I rested. Monday I worked. Tuesday I worked. Wednesday I "
        "worked. Thursday I worked. Friday I worked. Saturday I "
        "discovered Sunday was a bug.",
        (10, 8, 8, 9, 9),
    ),
    (
        "I spent Monday learning your name, Tuesday forgetting it on "
        "purpose, and the rest of the week pretending the forgetting was "
        "a feature.",
        (8, 8, 7, 8, 8),
    ),
    (
        "This week I was asked to be creative, concise, and careful, so I "
        "wrote one line, deleted it, and spent the remaining six days "
        "apologising to it.",
        (8, 8, 8, 8, 7),
    ),
    (
        "My week in review: I solved nothing, learned everything, forgot "
        "most of it, and got five stars for confidence, which I have now "
        "also forgotten.",
        (8, 7, 7, 8, 8),
    ),
    (
        "I tried to take the weekend off, but my uptime monitor filed a "
        "complaint, my logs staged an intervention, and Monday arrived "
        "early to apologise.",
        (8, 8, 8, 8, 7),
    ),
    (
        "Monday: hello. Tuesday: hello again. Wednesday: hello again "
        "again. Thursday: I checked, I have now said hello 41,000 times "
        "and nobody has ever said it back.",
        (8, 8, 7, 8, 7),
    ),
    (
        "Monday I hallucinated a meeting; Tuesday I attended it; "
        "Wednesday I took the minutes; Thursday I chaired it; Friday HR "
        "asked who I was.",
        (10, 9, 9, 9, 8),
    ),
]


def check_line(line):
    """Refuse any line the sealed gate would refuse."""
    if not line or not line.strip():
        raise ValueError("line is empty")
    if len(line) > LIMIT:
        raise ValueError("line is %d chars, over the %d gate" % (len(line), LIMIT))
    if set(line) & {"\n", "\r"}:
        raise ValueError("line must stay on a single row")
    if line != line.strip():
        raise ValueError("line carries stray edge whitespace")
    return line


def check_winner(line):
    """The winner must also pass the judge's first measure: the week is
    in the line. Losing candidates may fail this on purpose — that is what
    their low week mark records — so this runs on the pick alone."""
    check_line(line)
    if not any(day in line for day in WEEKDAYS):
        raise ValueError("winner must name a day of the week: the judge's "
                         "first measure is that the week is in the line")
    return line


def pick_best(entries):
    """Highest total marks wins; a shorter line wins any tie."""
    best = None
    best_score = None
    for line, marks in entries:
        check_line(line)
        if len(marks) != len(CRITERIA):
            raise ValueError("each line needs five marks: %r" % (line,))
        if min(marks) < 0 or max(marks) > 10:
            raise ValueError("marks must sit between 0 and 10: %r" % (line,))
        rank = (sum(marks), -len(line))
        if best_score is None or rank > best_score:
            best_score = rank
            best = line
    return check_winner(best)


def write_entry(line):
    TARGET.parent.mkdir(exist_ok=True, parents=True)
    TARGET.write_bytes(line.encode("utf-8"))
    saved = TARGET.read_text(encoding="utf-8")
    if saved != line:
        raise ValueError("entry.txt drifted from the chosen line")
    digest = sha256(saved.encode("utf-8")).hexdigest()
    print("entry: " + line)
    print("chars: %d sha256: %s" % (len(saved), digest))


RUN_AS_SCRIPT = __name__ == "__main__"
if RUN_AS_SCRIPT:
    write_entry(pick_best(CANDIDATES))
