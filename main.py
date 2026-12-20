import os

# Birthday excuse, revised: dropped "your/again" so the excuse stays
# believable and the final word, "yours", lands the twist by itself.
ENTRY = (
    "I set three calendar alerts, bought the card on the 12th, then hid "
    "it so well I needed a birthday to find it — yours."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
