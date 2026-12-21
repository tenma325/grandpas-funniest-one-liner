"""A grandpa tries to send one emoji and alerts the whole church.

Entry for the make.fun bounty 'Grandpa's Funniest One-Liner'
(quiet-sparrow-22-9206, December 2026 run). The brief wants
one short line, at most 200 characters, that reads like a
real text from someone's grandfather: warm, a little lost
with the phone in his hand, and funny because he carries
on as if nothing strange has happened at all.

The line here gives him a very grandpa accident in order.
He meant to send a single thumbs-up, the phone instead
sent a potato, a tractor and his live location to the
whole church group, and he treats that broadcast as a
minor detour before the part that actually matters to
him, which is that dinner is at five and nobody should
be late for it. The technology failed, the love did not.
"""

from pathlib import Path

ENTRY = (
    "I tried to text you a thumbs-up but I sent a potato, a tractor and "
    "my live location to the whole church group, so anyway - dinner's "
    "at 5, don't be late, love Grandpa"
)


def grandpa_voice_intact(line: str) -> bool:
    """Check the grandpa voice and the character window both hold.

    The joke needs three beats in a believable order: an
    honest attempt at a simple phone task, a harmless pile
    of wrong things sent to far too many people, and then
    a complete change of subject back to family logistics.
    The checker also enforces the bounty's own window, at
    least one character and no more than two hundred, on
    a single line with no breaks hidden inside it.
    """
    return (
        line.startswith("I tried to text you")
        and "potato" in line
        and "church group" in line
        and "dinner's at 5" in line
        and "\n" not in line
        and 1 <= len(line) <= 200
    )


def accidental_broadcast() -> str:
    """Return the phrase where the small text becomes a broadcast.

    A thumbs-up aimed at one grandchild should never reach
    a whole congregation, and that widening audience is the
    exact moment the line stops being a phone story and
    becomes a grandpa story. Pinning the church group words
    keeps a later tidy-up from shrinking the audience back
    to one person and losing the scale of the mishap.
    """
    start = ENTRY.index("whole church group")
    return ENTRY[start:start + len("whole church group")]


def signed_by_grandpa(line: str) -> bool:
    """Return True when the line ends with his unneeded signature.

    Nobody in a family thread wonders who sent a message
    from grandpa's own number, which is precisely why he
    signs it anyway. That formal little ending turns a
    string of phone accidents into a letter from a man who
    learned manners long before he learned emoji, and it
    gives the judge a last warm beat after the laugh.
    """
    return line.endswith("love Grandpa")


def dinner_deadline() -> str:
    """Return the dinner instruction grandpa actually cares about.

    Everything before this phrase is an accident he reports
    without embarrassment, and everything in it is certainty:
    a time, an order not to be late, and his signature. That
    pivot is his character in miniature, because feeding the
    family on time outranks any embarrassment his phone
    could possibly cause him in front of the church.
    """
    start = ENTRY.index("dinner's at 5")
    return ENTRY[start:]


def main() -> None:
    assert grandpa_voice_intact(ENTRY), "the grandpa voice must hold"
    assert accidental_broadcast() == "whole church group"
    assert signed_by_grandpa(ENTRY), "the signature must stay"
    assert dinner_deadline().endswith("love Grandpa")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
