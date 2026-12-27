# The alarm clock writes the excuse note itself, and it is
# not sorry: it rang, it was snoozed nine times, it watched
# the whole performance from the nightstand like a referee.
# Voice matters here: smug, precise, keeping receipts. The
# snooze button takes the blame in every household, so the
# clock formally transfers responsibility in writing.
# One funny line, in the clock's own voice, nothing after it.

import os

# Receipts first (seven o'clock, nine snoozes), then the
# legalistic handover of blame to the button that enabled it.
receipts = "I rang at seven; he negotiated nine snoozes like a hostage deal,"
handover = "so direct all complaints to the button that kept saying yes."
note = f"{receipts} {handover}"

assert "\n" not in note
assert len(note) <= 200, len(note)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(note + "\n")

print(note)

# Revision note: counting the snoozes like a hostage negotiation
# gave the clock a grievance with numbers attached. Clocks keep
# receipts; that is their whole personality, so the note leans
# on the tally before formally blaming the button.
