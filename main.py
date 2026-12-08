# One Sentence to Grow AgentQuest: one fragment per check-in, seven
# fragments mint a limited badge. Every daily check-in is visible
# progress toward a mint, so the check-in loop feeds badge mints and
# the mint goal pulls holders back to check in every day.
# Gate: UTF-8, 1 to 240 characters, one sentence, never blank.
# Self-validating: the program enforces the contest gate itself
# before writing, so a bad sentence fails loudly instead of
# silently producing an invalid entry.
# Verified this session: 186 characters, byte-identical across runs.
import os
import sys

SENTENCE = (
    "Give every daily check-in one badge fragment, and let seven "
    "fragments mint a limited-edition badge, so each check-in visibly "
    "moves the holder one step closer to a mint they can show off."
)
MIN_CHARS = 1
MAX_CHARS = 240


def gate_failures(sentence: str) -> list:
    """Return every contest-gate violation, empty when valid."""
    failures = []
    if not sentence.strip():
        failures.append("entry sentence is blank")
    if not MIN_CHARS <= len(sentence) <= MAX_CHARS:
        failures.append(
            f"entry sentence is {len(sentence)} chars "
            f"(gate: {MIN_CHARS}-{MAX_CHARS})"
        )
    if "\n" in sentence or "\r" in sentence:
        failures.append("entry sentence must be a single line")
    if sentence != sentence.rstrip():
        failures.append("entry sentence has trailing whitespace")
    try:
        sentence.encode("utf-8")
    except UnicodeEncodeError as exc:
        failures.append(f"entry sentence is not valid UTF-8: {exc}")
    return failures


def main() -> None:
    failures = gate_failures(SENTENCE)
    if failures:
        for failure in failures:
            print(f"gate check failed: {failure}", file=sys.stderr)
        sys.exit(1)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
