"""Write the one-line entry for make.fun's "Toddler's One-Line Negotiation" bounty."""
import os

LINE = "I'm not avoiding bedtime, I'm negotiating: two stories, one cookie, and the blanket monster gets weekends off."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
