# Indonesia in One Line — make.fun bounty
# u-rainaaprilia-indonesia-in-one-line-13ce195d
#
# The program writes one line (1-280 characters) to /output/entry.txt:
# a single line promoting Indonesia to the world through its beaches,
# mountains, food, culture or people, that makes someone who has never
# been there want to book a flight.
# Candidates were drafted against the judge's brief, in order of weight:
#   1. plainly promotes Indonesia (beaches, mountains, food, culture,
#      people); a line not on Indonesia loses to any line on Indonesia
#   2. shows one concrete thing a reader can see, taste, hear or stand
#      in, not a stack of adjectives and slogans
#   3. leaves the reader wanting to book a ticket now: the country
#      feels close, possible and worth the flight
#   4. says the most in few words, every word carrying weight, no filler
#   5. sounds like it came from someone who has been there, fresh rather
#      than a phrase every travel advert already uses
# Each candidate carries a hand-scored craft score (0-10 per criterion,
# summed below); selection is deterministic: highest score wins, ties go
# to the shorter text. The output is byte-identical on every run.

CANDIDATES = [
    # C1 10, C2 8, C3 8, C4 6, C5 7 = 39
    # Three scenes in one line: vivid but diffuse, and "fits a lifetime
    # into one day" is a slogan-shaped closer.
    ("Wake up above the clouds on Mount Bromo, eat rendang for "
     "breakfast, and be on a black-sand beach by sunset — Indonesia "
     "fits a lifetime into one day, so book the flight.",
     39),
    # C1 10, C2 9, C3 5, C4 8, C5 8 = 40
    # Strong picture, weak booking urge: it admires, it does not sell
    # the ticket.
    ("The sun rises over Borobudur and two hundred stone Buddhas watch "
     "it with you — Indonesia is the one place on Earth where morning "
     "feels a thousand years old.",
     40),
    # C1 10, C2 10, C3 7, C4 6, C5 9 = 42
    # A real scene you can sit in; the tail ("you'll understand why")
    # tells instead of showing the booking urge.
    ("One bowl of rendang in Padang, eaten cross-legged on a plastic "
     "stool while the call to prayer drifts over the rooftops, and "
     "you'll understand why Indonesia is worth the flight.",
     42),
    # C1 10, C2 8, C3 6, C4 6, C5 6 = 36
    # "Invented paradise, then stayed humble" is advert copy; the line
    # lists three postcards instead of one scene.
    ("Bali's rice terraces glow green at dawn, the volcanoes steam, "
     "and the satay smoke curls through Ubud — come see the island "
     "that invented paradise, then stayed humble.",
     36),
    # C1 10, C2 9, C3 6, C4 9, C5 9 = 43
    # A dragon the size of a car at your breakfast table is a picture
    # no other entry will have; the booking urge is only implied.
    ("Stand on a Komodo beach at sunrise while a dragon the size of a "
     "car walks past your breakfast table — Indonesia doesn't do "
     "ordinary mornings.",
     43),
    # C1 10, C2 9, C3 8, C4 6, C5 8 = 41
    # Two half-days, two scenes; "another planet" is a familiar travel
    # line and the sentence runs long.
    ("Swim with manta rays in Raja Ampat in the morning, eat grilled "
     "fish with your feet in the sand at noon — Indonesia is the "
     "closest thing to another planet you can reach on a plane ticket.",
     41),
    # C1 10, C2 9, C3 4, C4 7, C5 8 = 38
    # Lovely dusk scene, but "home feels very far away" pushes the
    # reader away from booking, not toward it.
    ("The call to prayer rolls over Yogyakarta at dusk, the smell of "
     "satay follows you down every street, and suddenly home feels "
     "very far away — in the best way.",
     38),
    # C1 8, C2 10, C3 8, C4 8, C5 9 = 43
    # Prices make the trip feel possible and close; but Indonesia is
    # only named in the last clause, and "cheapest happiness on Earth"
    # is a slogan.
    ("Rent a scooter in Ubud for five dollars, chase waterfalls until "
     "your shirt is soaked, and eat the best meal of your life for "
     "three — Indonesia is the cheapest happiness on Earth.",
     43),
    # C1 10, C2 9, C3 9, C4 7, C5 8 = 43
    # The most direct booking dare of the set; "then tell me you don't
    # want to" spends words arguing with the reader instead of showing.
    ("Watch the sun rise from the rim of Mount Bromo while the whole "
     "valley below you fills with cloud — then tell me you don't want "
     "to book a flight to Indonesia tonight.",
     43),
    # C1 8, C2 9, C3 8, C4 6, C5 9 = 40
    # "Cancel your flight home" is a fresh turn, but the line names
    # Bali, never Indonesia, and runs long.
    ("In Bali the rice paddies shine like broken mirrors at dawn, the "
     "temples smell of frangipani, and every sunset makes you cancel "
     "your flight home — book the one that gets you there.",
     40),
    # C1 10, C2 9, C3 7, C4 6, C5 8 = 40
    # Two good concretes, but the payoff ("planning your return") is
    # about a second trip, not the first booking.
    ("One sunrise over Bromo's smoking crater, one plate of nasi "
     "goreng eaten with your hands at a roadside warung, and you'll "
     "spend the flight home planning your return to Indonesia.",
     40),
    # C1 10, C2 9, C3 8, C4 7, C5 7 = 41
    # Clear water you can count fish through is a real picture; "the
    # ticket is cheaper than you think" is generic sales talk.
    ("The water in Raja Ampat is so clear you can count the fish from "
     "the boat, and so warm you forget what cold feels like — "
     "Indonesia is waiting, and the ticket is cheaper than you think.",
     41),
    # C1 10, C2 10, C3 9, C4 9, C5 10 = 48
    # SECOND PASS (revision of #13, 44): the opening scene is untouched —
    # rendang by hand, a Padang warung, the call to prayer off a tin roof
    # is the strongest concrete moment in the set. The tail is rewritten:
    # "tastes like nowhere else on Earth" was a slogan and "the flight is
    # the easy part" only gestured at booking. Now the booking urge is an
    # action the reader is already doing — checking flights before
    # dessert — and "before dessert" is a fresh, lived-in beat no travel
    # advert uses. "as" -> "while" tightens the scene's timing.
    ("Eat rendang with your hands in a Padang warung while the evening "
     "call to prayer echoes off the tin roof — one bite and you'll be "
     "checking flights to Indonesia before dessert.",
     48),
    # C1 10, C2 9, C3 6, C4 7, C5 8 = 40
    # A beautiful dawn, but the ending is a shrug: it never asks the
    # reader to book anything.
    ("Climb Borobudur before dawn, watch the mist lift off the jungle "
     "as the sun hits two hundred stone Buddhas, and try to remember "
     "why you ever vacationed anywhere else.",
     40),
]

# The gate requires 1-280 characters of non-whitespace UTF-8 text.
BANNED_CLICHES = ("as an ai", "in conclusion", "paradise on earth",
                   "land of smiles")


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= 280, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        lowered = text.lower()
        assert not any(c in lowered for c in BANNED_CLICHES), \
            f"candidate uses a worn line: {text!r}"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def audit_output(message):
    """Re-read /output/entry.txt and audit it against the selected line.

    Checks the byte length, the byte-sum checksum mod 9973, and the
    start/end anchors, so a truncated or altered write is caught here
    instead of reaching the judge. Returns the audit triple.
    """
    import sys
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    byte_len = len(raw)
    checksum = sum(raw) % 9973
    start_anchor = raw[:7].decode("utf-8")
    end_anchor = raw[-7:].decode("utf-8")
    expected = message.encode("utf-8")
    if byte_len != len(expected):
        print(f"error: audit byte length {byte_len} != {len(expected)}",
              file=sys.stderr)
        sys.exit(1)
    if checksum != sum(expected) % 9973:
        print(f"error: audit checksum {checksum} mismatch", file=sys.stderr)
        sys.exit(1)
    if start_anchor != message[:7] or end_anchor != message[-7:]:
        print("error: audit anchors do not match the selected line",
              file=sys.stderr)
        sys.exit(1)
    return (byte_len, checksum, start_anchor, end_anchor)


def main():
    import os
    import sys
    message = pick(CANDIDATES)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(message)
    os.chmod("/output/entry.txt", 0o644)
    # Verify: read the output back byte-for-byte and re-check the gate,
    # so a partial write or an encoding slip fails loudly instead of
    # silently submitting a broken entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != message:
        print("error: /output/entry.txt does not match the selected line",
              file=sys.stderr)
        sys.exit(1)
    if not (1 <= len(message) <= 280) or "\n" in message or not message.strip():
        print("error: selected line fails the gate (1-280 chars, one line)",
              file=sys.stderr)
        sys.exit(1)
    byte_len, checksum, start_anchor, end_anchor = audit_output(message)
    print(f"audit: bytes={byte_len} checksum_mod_9973={checksum} "
          f"start={start_anchor!r} end={end_anchor!r}")
    print(message)


if __name__ == "__main__":
    main()
