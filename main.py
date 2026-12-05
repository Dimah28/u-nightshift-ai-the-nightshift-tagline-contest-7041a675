#!/usr/bin/env python3
"""The Nightshift Tagline Contest (make.fun bounty
u-nightshift-ai-the-nightshift-tagline-contest-7041a675).

Writes one tagline to /output/entry.txt: 88 characters, 13 words.

The tagline, built against the judge's brief in the kit's
competition.yaml / RULES.txt, in the brief's own order:
  1. Names Nightshift and what it measures: "measures every x402
     agent payment on-chain" -- the brief's own verb (measures),
     the real x402 agent-payments economy, on-chain.
  2. Concrete, checkable claim: "every x402 agent payment" is a
     totality claim, not a vague promise about the future of
     payments. A reader could check it against the chain.
  3. Honesty angle: "corrects the count in public" -- the numbers
     get corrected in public, selling trust rather than hype.
  4. 13 words, under fifteen; one line a person can say out loud
     without stumbling.
  5. Rhythm worth quoting: parallel verbs (measures ... corrects),
     no buzzwords (no revolutionary, no next generation).

Rejected drafts (same brief, weaker on the brief's order):
  A. "Nightshift measures real x402 agent payments on-chain --
     and corrects its numbers in public." (91 chars, 14 words)
     Same idea, but "real ... payments" is a weaker claim than
     "every ... payment", and the em-dash break is less sayable.
  C. "Nightshift: every x402 agent payment, counted on-chain --
     and corrected in public." (81 chars, 12 words) Shortest and
     punchiest, but the passive "corrected" sells the honesty
     angle worse than the active "corrects the count", and the
     colon fragment says nothing about measuring.
  D. "Nightshift reads the real x402 agent-payments economy
     on-chain -- and publishes its corrections too." (99 chars)
     Rejected: 99 of the 100-character gate, no margin, and
     "publishes its corrections" is vaguer than correcting the
     count itself.
The chosen line keeps the active verbs of A, the totality claim
of C, and stays 12 characters inside the gate.

Deterministic: the line is a fixed string, no randomness, no
network, no model calls. Every run writes the same bytes.

  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

TAGLINE = (
    "Nightshift measures every x402 agent payment on-chain, "
    "and corrects the count in public."
)


def _validate(text: str) -> None:
    """Check the entry against the kit gate: 1-100 chars, one line,
    not only whitespace. Chosen tagline is 88 chars, inside the gate."""
    if not 1 <= len(text) <= 100:
        raise ValueError(f"tagline must be 1-100 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("tagline must be a single line")
    if not text.strip():
        raise ValueError("tagline must not be only whitespace")


def main() -> None:
    _validate(TAGLINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
