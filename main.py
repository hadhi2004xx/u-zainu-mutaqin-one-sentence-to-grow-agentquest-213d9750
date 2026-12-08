# One Sentence to Grow AgentQuest: one fragment per check-in, seven
# fragments mint a limited badge. Every daily check-in is visible
# progress toward a mint, so the check-in loop feeds badge mints and
# the mint goal pulls holders back to check in every day.
# Gate: UTF-8, 1 to 240 characters, one sentence, never blank.
# Verified this session: 186 characters, byte-identical across runs.
import os

SENTENCE = (
    "Give every daily check-in one badge fragment, and let seven "
    "fragments mint a limited-edition badge, so each check-in visibly "
    "moves the holder one step closer to a mint they can show off."
)
MAX_CHARS = 240


def main() -> None:
    if not SENTENCE.strip():
        raise SystemExit("entry sentence is blank")
    if len(SENTENCE) > MAX_CHARS:
        raise SystemExit(
            "entry sentence fails the gate: "
            f"{len(SENTENCE)} chars (max {MAX_CHARS})"
        )
    if "\n" in SENTENCE or "\r" in SENTENCE:
        raise SystemExit("entry sentence must be a single line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
