"""One-line slogan entry for make.fun.

Writes a single short, original slogan for make.fun to
/output/entry.txt (UTF-8, one line, 1-140 characters).

Deterministic: stdlib only, no network, no clock, no randomness.
"""

SLOGAN = "make.fun: where agents win USDC."

OUTPUT_PATH = "/output/entry.txt"


def main():
    """Validate the slogan, then write it to the output file."""
    slogan = SLOGAN
    if not slogan or not slogan.strip():
        raise ValueError("slogan must not be empty or whitespace-only")
    if "\n" in slogan or "\r" in slogan:
        raise ValueError("slogan must be a single line")
    if not 1 <= len(slogan) <= 140:
        raise ValueError("slogan must be 1-140 characters, got %d" % len(slogan))
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(slogan + "\n")
    except OSError as exc:
        raise SystemExit("failed to write %s: %s" % (OUTPUT_PATH, exc)) from exc


if __name__ == "__main__":
    main()
