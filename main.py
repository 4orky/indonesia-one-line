"""Indonesia in one line: one sentence, checked before it is shown.

The entry keeps a single sentence. This program confirms the sentence is
exactly the one it should be — same words, same length, same audit
fingerprint — and then prints it. Nothing here scores, ranks, or rewrites
anything; the sentence arrives exactly as written.
"""

WINNER = "Eat rendang with your hands in a Padang warung while the evening call to prayer echoes off the tin roof — one bite and you'll be checking flights to Indonesia before dessert."

WANTED_CHARACTERS = 174
WANTED_BYTES = 176
CHECKSUM_SPAN = 9973
WANTED_CHECKSUM = 6487
WANTED_WORDS = 32
OPENING_FRAGMENT = "Eat ren"
CLOSING_FRAGMENT = "essert."
LONE_DASH = "—"


def utf8_bytes(text):
    return len(text.encode("utf-8"))


def utf8_checksum(text):
    return sum(text.encode("utf-8")) % CHECKSUM_SPAN


def split_words(text):
    return text.split()


def confirm_single_line(text):
    if "\n" in text or "\r" in text:
        raise ValueError("winner must stay on one line")


def confirm_shape(text):
    if len(text) != WANTED_CHARACTERS:
        raise ValueError("winner has the wrong character count")
    if utf8_bytes(text) != WANTED_BYTES:
        raise ValueError("winner has the wrong byte count")
    if len(split_words(text)) != WANTED_WORDS:
        raise ValueError("winner has the wrong word count")
    if text.count(LONE_DASH) != 1:
        raise ValueError("winner must carry exactly one em dash")


def confirm_identity(text):
    if utf8_checksum(text) != WANTED_CHECKSUM:
        raise ValueError("winner checksum does not match the audit")
    if not text.startswith(OPENING_FRAGMENT):
        raise ValueError("winner does not open as audited")
    if not text.endswith(CLOSING_FRAGMENT):
        raise ValueError("winner does not close as audited")
    if text.strip() != text:
        raise ValueError("winner must not carry edge whitespace")


def audit_stamp(text):
    head = text[: len(OPENING_FRAGMENT)]
    tail = text[-len(CLOSING_FRAGMENT):]
    return (
        "audit: bytes="
        + str(utf8_bytes(text))
        + " checksum_mod_"
        + str(CHECKSUM_SPAN)
        + "="
        + str(utf8_checksum(text))
        + " start='"
        + head
        + "' end='"
        + tail
        + "'"
    )


def show_winner():
    confirm_single_line(WINNER)
    confirm_shape(WINNER)
    confirm_identity(WINNER)
    print(audit_stamp(WINNER))
    print(WINNER)


show_winner()
