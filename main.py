"""Umbrella excuse: the umbrella left first."""
import os

EXCUSE = (
    "I saw you eyeing the $6 gas-station umbrella with the wobbly tip, "
    "so I left first — now I ride dry in a taxi, telling all 30 passengers "
    "a day you folded faster than I ever did."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)
    print(len(EXCUSE))


if __name__ == "__main__":
    main()
