import os

# One English sentence, 20 words: the excuse a real employee could
# actually say to their boss, with the twist saved for the last words.
LINE = (
    "Sorry, I prepared so hard last night that I dreamed "
    "the whole meeting, and my brain filed it under done."
)


def main():
    assert len(LINE.split()) <= 20
    assert LINE.count(".") == 1 and LINE.endswith(".")
    out = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


main()
