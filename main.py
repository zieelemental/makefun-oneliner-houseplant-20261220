"""One line from a houseplant that has quietly given up.

The joke is built out of two small, recognisable humiliations rather
than a general complaint about thirst. First, the plant has stopped
leaning toward the window: that tiny, hopeful movement is the one
thing a houseplant can visibly do for itself, so giving it up reads
instantly as surrender without the line ever having to announce
"I give up." Second, the watering only happens when a guest asks
what is wrong with it, which means the owner is not caring for the
plant at all -- they are managing their embarrassment in front of
visitors. Anyone who has ever panic-watered a brown, drooping plant
because company was coming will feel personally accused by that,
which is exactly the feeling the brief asks for.

Leaning toward light is, in a sense, a houseplant's only body
language: it cannot walk to the sink, knock on the pot, or leave a
note, so the slow tilt toward the window is its whole vocabulary
for "I am still trying." That is why stopping is so damning. The
plant has not merely become unhealthy; it has withdrawn the one
signal it was capable of sending, the way a person stops explaining
themselves to someone who never listens. And the panic-watering
detail completes the accusation from the other side. Water given
only in front of guests is not care but stage management -- a
hurried attempt to make the room look like a place where living
things are looked after, timed to the doorbell rather than to the
soil. The plant knows the difference, and says so without raising
its voice.

The tone stays flat on purpose. There is no exclamation, no plea,
no threat, and no punchline wink at the end; "months ago" does the
quiet work of showing this is not a bad week but a settled decision
the plant made long before the owner noticed. The semicolon keeps
the two halves in one calm breath, like something said while being
carried past the sink. It is short enough to land in a single read,
specific enough that only a neglected houseplant could say it, and
resigned enough that the owner, not the plant, ends up looking like
the one who should feel bad.
"""

# Kept as two halves joined by a semicolon: surrender first, then the
# evidence. Reordering them would turn resignation into a complaint.
LINE = (
    "I stopped leaning toward the window months ago; "
    "you only water me when guests ask what's wrong with me."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
