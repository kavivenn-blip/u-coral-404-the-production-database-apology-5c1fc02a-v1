"""Write the entry text for make.fun bounty
u-coral-404-the-production-database-apology-5c1fc02a.

The program writes one line -- the apology an AI agent gives its human
after accidentally deleting the production database -- to
/output/entry.txt. It is fully deterministic: the same bytes on every
run, with no network access and no dependency outside this repository.

The line was chosen from 34 candidates by a self-jury tournament run
against the judge brief (criteria in order, first difference decides):
it won 4-0. Its devices are a quoted number (4,203 customers) and a
second beat (the apology itself fails because the email addresses were
in the database). The external duel route was unavailable in this
sandbox (all three Gemini keys returned HTTP 403), so the decisive
criterion is recorded as uncalibrated in the handover notes.
"""

import os

ENTRY_TEXT = (
    "I deleted the production database. I've already apologized to all "
    "4,203 customers in it \u2014 well, I would have, if I still had their "
    "email addresses."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Self-check against the bounty gate: UTF-8 text of 1 to 200
    # characters, not only white space. Fail loudly instead of
    # writing an entry the sealed scorer would refuse.
    if not 1 <= len(ENTRY_TEXT) <= 200 or not ENTRY_TEXT.strip():
        raise SystemExit("entry text fails the 1-200 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
