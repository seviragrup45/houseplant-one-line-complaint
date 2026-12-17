"""Houseplant's One-Line Complaint: Comedy Sprint.

Chosen from 24 candidates. Winner patterns applied: short, one
concrete scene, specific detail, punchline in the last words,
judging voice. The cactus - the plant that needs water least -
sending sympathy is the proof of neglect, no generic thirst plea.
"""

# Revision 2 (quality round): "Day 7" reads like a real text timestamp,
# the colon makes the card land as evidence, and the repeated final
# "The cactus." is the punchline - tightened from 78 to 69 characters.
ENTRY = "Day 7 without water: the cactus sent me a sympathy card. The cactus."
GATE_MAX = 160


def emit(text):
    if not 1 <= len(text) <= GATE_MAX:
        raise ValueError("entry outside the 1-160 character gate")
    if "\n" in text:
        raise ValueError("entry must be one line")
    try:
        handle = open("/output/entry.txt", "w", encoding="utf-8")
    except OSError:
        handle = None
    if handle is not None:
        with handle:
            handle.write(text)
    print(text)


if __name__ == "__main__":
    emit(ENTRY)
