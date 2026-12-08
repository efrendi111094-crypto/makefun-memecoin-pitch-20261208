"""One-Line Memecoin Pitch.

A deterministic, standard-library-only program that writes a single
original one-sentence pitch for an invented memecoin to
/output/entry.txt.

The pitch is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run.

Why this coin: VoicemailCoin is invented here -- a web search on
8 Dec 2026 found no token by that name (only VoiceCoin, a different
voice-economy project, and unrelated tickers). The joke works in one
beat and only works for this name: a voicemail is the one message
nobody ever checks, so a coin nobody ever checks can never go down.
The pitch is delivered with a straight face, as a real claim -- the
only asset with that property -- which makes the coin take itself
seriously while the logic quietly collapses. No dog, no moon, no
Elon: the angle is the forgotten inbox, not the first memecoin joke
anyone would reach for.
"""

import os

# The pitch: name + ticker, then one sentence. "Nobody ever checks"
# is the voicemail's defining trait; "so it can never go down" turns
# it into a mock investment promise. The name and the line need each
# other -- the promise only follows from voicemail. 1-160 characters
# per the gate; checked in main().
PITCH = (
    "VoicemailCoin ($VMAIL): the only asset nobody ever checks, "
    "so it can never go down."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = PITCH
    assert 1 <= len(text) <= 160, f"pitch is {len(text)} chars"
    assert text.strip(), "pitch must not be only whitespace"
    assert "\n" not in text, "the entry is a single line"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
