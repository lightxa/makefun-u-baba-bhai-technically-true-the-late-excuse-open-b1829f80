"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: I came by repeatedly halving the distance: "
    "400 metres, 200, 100, 50. After 19 halvings I was 0.8 "
    "millimetres away and still not here, so I abandoned mathematics."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
