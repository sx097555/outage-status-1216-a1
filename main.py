#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line — make.fun bounty entry.

Writes one status line (at most 140 characters, one line) to
/output/entry.txt.

Three candidates were compared against the judge's criteria (calms
both the exhausted engineer and the nervous customer, genuinely
funny, lands in one breath):

A. "Status: we're down, we're awake, and nobody is blaming the
   intern — fix in progress, next update in 15 minutes." (111 chars)
   The intern joke is warm, but it says nothing about the customer's
   real fear: is my data okay? Rejected.
B. "3 a.m. update: the site is down, coffee is up, and the team
   that broke it is the team fixing it — no data lost." (111 chars)
   Coffee-up is a nice flip, but "the team that broke it" sounds
   like blame at the exact moment trust is needed. Rejected.
C. A data-safe / sleep-isn't contrast: honest about being down,
   reassures the customer their data is safe, jokes at the team's
   expense (not the customer's), and ends with a concrete next
   update time. Picked.

Revision: the first draft opened with a flat "3 a.m. status:" label
and the stiff "our sleep is not". It was rewritten to lead with the
honest admission ("We're down at 3 a.m."), contract the joke to
"our sleep isn't" so it lands faster, swap generic "engineers" for
"real humans" (the thing a nervous customer actually wants to hear
from a status page), and close on the explicit promise "next update
in 15 minutes" instead of a vague "update in 15 minutes".
"""

import os

ENTRY = "We're down at 3 a.m., your data is safe and our sleep isn't — real humans are fixing it, next update in 15 minutes."


def main() -> None:
    assert 100 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
