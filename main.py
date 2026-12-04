import os

CALL = (
    "SOL closes tomorrow at $64.80, range-bound weekend liquidity with no catalyst "
    "holding it near the $64.25 key level. Invalidation: a close above $66.50 or below $62.80."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
