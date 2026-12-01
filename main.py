# Sincerely Not Sorry: A Housecat's One-Line Apology — entry for
# u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a (make.fun).
# A program that writes one shameless one-line cat apology to entry.txt.
# Deterministic: the same bytes on every run, no randomness, no network,
# no I/O besides the single output file. Pure Python 3.13 stdlib.
#
# The line (110 characters, one sentence): the cat apologises for the
# coffee on the keyboard, then immediately blames the cup for hogging
# the warmest keys and claims it pays rent in purrs. Unapologetic,
# concrete feline logic (warm keys are the cat's bed), punchline in the
# last few words. No stock cat line, no "I meant to do that".
import os

LINE = (
    "I apologise for the coffee on your keyboard, but the cup was "
    "hogging the warmest keys and I pay rent in purrs."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
