"""Count replies on two fictional posts about folding a paper crane."""

from typing import NamedTuple

# Each pair is (speaker, manually assigned label), in posting order.
POST_A = [
    ("Lin", "missing"),
    ("author", "reply"),
    ("Lin", "thanks"),
    ("Yu", "tried"),
    ("author", "reply"),
    ("Yu", "tried"),
    ("An", "saved"),
    ("author", "reply"),
]
POST_B = [
    ("Bo", "tried"),
    ("Jo", "saved"),
    ("May", "tried"),
]


class Counts(NamedTuple):
    total: int
    author_replies: int
    reader_replies: int
    readers: int
    readers_reporting: int


def count_replies(replies):
    """Count messages and distinct readers within one post."""
    author_replies = 0
    reader_replies = 0
    readers = set()
    reporting = set()

    for speaker, label in replies:
        if speaker == "author":
            author_replies += 1
            continue

        reader_replies += 1
        readers.add(speaker)
        if label == "tried":
            # A second report from Yu leaves the set unchanged.
            reporting.add(speaker)

    return Counts(
        author_replies + reader_replies,
        author_replies,
        reader_replies,
        len(readers),
        len(reporting),
    )


if __name__ == "__main__":
    print("Post", *Counts._fields, sep="\t")
    for name, replies in [("A", POST_A), ("B", POST_B)]:
        print(name, *count_replies(replies), sep="\t")
