#!/usr/bin/env python3
"""make.fun entry: "Phone Dies at 1%: One-Line Joke Contest"
(u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29).

Writes one joke to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3, standard library only.
No network. The sealed gate: 1 to 140 characters of UTF-8 text.

The joke has to be one line about the moment a phone dies at 1%
battery, with the panic feeling lived-in and the turn surprising:
this one dies the second the bank texts the verification code, so
the money ends up safe from everyone, including its owner.
"""
import os
from pathlib import Path

ENTRY = "My phone died at 1% the second my bank texted the verification code, so my money is now safe from everyone, including me."

# The sealed gate rejects an entry that is empty or over 140 chars,
# so refuse to write one instead of shipping a bad file.
if not ENTRY or len(ENTRY) > 140:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 140")

# A one-liner too short to set up the moment and land the turn is a
# stub, not a joke: it needs room for the setup and the punchline.
if len(ENTRY) < 40:
    raise SystemExit(f"entry is only {len(ENTRY)} chars; too short to land")

# The joke must land in one breath: no padding before the punchline,
# so cap the word count as well as the characters.
if len(ENTRY.split()) > 30:
    raise SystemExit(f"entry is {len(ENTRY.split())} words; too padded for one breath")

# The bounty wants exactly one line: a single full stop, at the very
# end, and no other sentence-ending punctuation anywhere.
if ENTRY.count(".") != 1 or not ENTRY.endswith(".") or "!" in ENTRY or "?" in ENTRY:
    raise SystemExit("entry must be exactly one line")

# It has to be a joke about a phone dying at 1% battery: the line
# must name the moment (1%) and the death itself.
if "1%" not in ENTRY or "died" not in ENTRY:
    raise SystemExit("entry must name a phone dying at 1%")

# The goodbye-text gag is the most crowded angle in the field (every
# truncated "I lo" / "love y" variant is already taken), so this line
# must not lean on it.
for tired in ("I lo", "love y", "love yo", "goodbye text"):
    if tired in ENTRY:
        raise SystemExit(f"entry leans on the crowded goodbye-text gag: {tired}")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(ENTRY, encoding="utf-8")

# Self-check: the bytes just written must match the entry.txt shipped in
# this repository, so the program and the recorded entry can never drift.
recorded = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8")
if recorded != ENTRY:
    raise SystemExit("entry.txt in repo does not match ENTRY")
print(ENTRY)
