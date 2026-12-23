"""One-line excuse: cat sat on my shoes (make.fun, gate 1-159 chars).

Three candidate drafts, judged on: sticking to the brief (late because
the cat sat on the shoes and refused to move), originality, first-glance
impact, and a punchline that lands at the very end.

Draft 1:
  "Sorry I'm late: my cat claimed my warm shoes as her bed, stared
  unblinking through three bribes, and I lost the negotiation to a
  9-pound landlord."
  Brief: exact - late, shoes occupied, refusal shown through the stare
  and the failed bribes. Originality: "9-pound landlord" reframes the
  cat as the one who owns the place, not a generic cat joke. Impact:
  warm shoes + unblinking stare are two concrete, relatable details in
  the first half. Punchline: saved for the last three words.

Draft 2:
  "Running late: my cat sat on both shoes, slow-blinked at my 9am
  meeting, and I legally can't move a sleeping cat - I checked, it's
  in our lease."
  Brief: on topic, and the missed meeting is a nice concrete stake.
  Originality: the lease gag is fun but a familiar "cat law" trope.
  Impact: slower start, the joke needs the whole setup. Punchline:
  "in our lease" lands, but softer than draft 1's landlord.

Draft 3:
  "Sorry, boss - I promised my cat last night I'd never disturb her,
  and this morning she chose my only shoes to enforce the contract."
  Brief: on topic, uses the promise-made-last-night detail. Originality:
  contract enforcement is neat but overlaps draft 2's legal angle.
  Impact: clean and short, yet the shoes arrive late in the line.
  Punchline: "enforce the contract" is tidy, less visual than a stare
  and a bribe negotiation.

Winner: draft 1. It stacks the two most relatable hostage details
(warm shoes, unblinking stare), shows the refusal instead of just
stating it (three bribes, all ignored), and ends on the strongest
image: losing a negotiation to a 9-pound landlord.
"""

# Refined from draft 1: "both" shoes (no escape route) and "tuna"
# bribes (a concrete bribe a real cat would actually refuse).
LINE = (
    "Sorry I'm late: my cat claimed both my warm shoes as her bed, "
    "stared unblinking through three tuna bribes, and I lost the "
    "negotiation to a 9-pound landlord."
)


def main() -> None:
    text = LINE.strip()
    # Gate from RULES.txt: UTF-8 text of 1 to 159 characters.
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars, gate is 1-159"
    assert "\n" not in text, "entry must be a single line"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        # Local test fallback only; in the grader /output exists.
        # Never create, remove, or chmod /output itself.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
