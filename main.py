"""make.fun first-to-pass: even-square sum (evensq-1224).

Algorithm: read the .in file as raw bytes and, for each whitespace-
separated token, decide evenness from its LAST decimal digit only
(tok[-1] in b"02468") — no int parsing for odd tokens, and negatives
work too because e.g. "-13" ends in "3" (odd). For every even token,
convert to int exactly and add its square to the total. Python's
arbitrary-precision big-int arithmetic keeps the running sum exact
regardless of magnitude, so there is no overflow. The final exact sum
is written as "<total>\n" (ASCII) to the matching .out file.
"""

import os

IN_DIR = "/input"
OUT_DIR = "/output"
EVEN_DIGITS = b"02468"


def main() -> None:
    names = sorted(n for n in os.listdir(IN_DIR) if n.endswith(".in"))
    in_name = names[0]
    with open(os.path.join(IN_DIR, in_name), "rb") as f:
        data = f.read()

    total = 0
    for tok in data.split():
        # Parity of a decimal int is its last digit; bytes check avoids
        # parsing odd tokens (incl. negatives: "-13" ends in "3" -> odd).
        if tok[-1] in EVEN_DIGITS:
            value = int(tok)
            total += value * value

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, in_name[:-3] + ".out"), "w",
              encoding="ascii") as f:
        f.write(str(total) + "\n")


if __name__ == "__main__":
    main()
