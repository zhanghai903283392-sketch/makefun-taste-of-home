import os

LINE = (
    "Mom's braised pork belly: sear it completely dry first, then let caramelized "
    "sugar -- never soy sauce -- paint it mahogany and glossy, and one bite tastes "
    "like Sunday at home."
)

def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass  # stdout still carries the entry if /output is unavailable
    print(LINE)


if __name__ == "__main__":
    main()
