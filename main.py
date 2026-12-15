"""Kitchen Perfumery: an inspired-by La Vie Est Belle blend (30 g batch).

Prints the recipe entry and also writes it to /output/entry.txt when
that directory is available. The entry text is kept within the
800-character gate; filler words were trimmed while every ingredient,
weight, step, and the patch-test warning stay intact.
"""

TEXT = """Kitchen Perfumery: La Vie Est Belle-inspired (30g)

Cosmetic-grade fragrance accords, not kitchen flavourings. Weigh into clean glass bottle: perfumer's alcohol/190-proof ethanol 25.0g; pear 0.6g; blackcurrant 0.5g; iris 0.8g; jasmine 0.7g; orange blossom 0.6g; praline-vanilla 1.0g; patchouli oil 0.3g; tonka bean 0.5g. Total 30.0g (~17% concentrate).

Mix: patchouli, tonka, praline-vanilla first, then iris, jasmine, orange blossom, then pear, blackcurrant. Alcohol last; cap, roll gently 1 min. Rest 24h, roll again; macerate 14 days in cool dark cupboard, rolling every 2-3 days. Cloudy? Chill overnight, decant via coffee filter. Label date+ingredients.

Patch test: drop on inner elbow, wait 24h; don't use if redness/itching/burning. Keep from eyes, broken skin, children, flames."""


def main() -> None:
    """Print the entry and mirror it to /output/entry.txt if possible."""
    assert len(TEXT) <= 800, f"entry too long: {len(TEXT)} chars"
    print(TEXT)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
