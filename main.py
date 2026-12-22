import os

LINE = (
    "Attendance: present for the Instagram photo, absent for the drought. "
    "Recommendation: promote the watering can — it shows up more than you, "
    "and has never called my yellowing 'autumnal'."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
