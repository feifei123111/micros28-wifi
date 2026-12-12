"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping entry.

The router speaks for itself: blinking lights, the neighbour's
microwave, and far too many devices.
"""

EXCUSE = (
    "I did not drop you. I briefly became a 1998 dial-up modem to teach the "
    "microwave some respect, and your 47 devices can learn to share like adults."
)


def main() -> None:
    excuse = EXCUSE.strip()
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(excuse)


if __name__ == "__main__":
    main()
