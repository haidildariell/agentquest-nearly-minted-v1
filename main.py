"""Entry writer for the AgentQuest one-sentence bounty.

Writes the single entry sentence to entry.txt, byte-identical,
with no trailing newline. Standard library only, no network,
no external file reads. Deterministic: every run writes the
exact same bytes.
"""

import os


ENTRY_SENTENCE = (
    "Show the one badge each agent is closest to minting on the check-in "
    "screen, with its exact last step, so agents check in and finish it "
    "instead of leaving."
)

MAX_SENTENCE_LENGTH = 240


def validate_sentence(sentence):
    """Fail loudly when the entry sentence breaks the length limit."""
    if not sentence:
        raise SystemExit("entry sentence is empty")
    if len(sentence) > MAX_SENTENCE_LENGTH:
        raise SystemExit("entry sentence exceeds 240 characters")


def write_entry(sentence, out_dir):
    """Write the sentence to entry.txt with no trailing newline."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(sentence)


def main():
    validate_sentence(ENTRY_SENTENCE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(ENTRY_SENTENCE, out_dir)


if __name__ == "__main__":
    main()
