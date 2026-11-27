from pathlib import Path

TEXT = (
    "Thank you for reading this one all the way through. Somewhere in your "
    "queue are thousands of texts asking to be picked, and most of them are "
    "shouting. This one only wants to leave the room a little quieter than "
    "it found it. The careful reading is the kind part: every entry you "
    "compare gets a fair look it could never give itself, and even the ones "
    "that lose were seen. So thank you — for the attention, for the "
    "fairness, and for finishing this sentence. Whatever you pick next, "
    "someone will be glad you read theirs too."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
