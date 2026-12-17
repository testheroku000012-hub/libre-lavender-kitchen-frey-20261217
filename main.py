"""Original inspired-by Libre kitchen perfumery recipe: every ingredient in grams for one 10 g bottle, with mixing, maceration and patch-test steps."""

ENTRY = "Lavender Libre, 10 g bottle (original inspired-by blend)\nPerfumer's alcohol 7.20 g; distilled water 0.80 g.\nTop: lavender oil 0.48 g, mandarin oil 0.32 g, blackcurrant bud absolute 0.09 g, petitgrain oil 0.20 g.\nHeart: orange blossom absolute 0.24 g, jasmine absolute 0.16 g.\nBase: ambrette musk 0.18 g, vanilla absolute 0.12 g, cedarwood oil 0.09 g, ambroxan (ambergris-style) 0.12 g.\nMethod: weigh oils/absolutes into a glass vial, add alcohol, swirl until clear, add water, cap. Macerate 14 days in a dark cupboard, shaking gently daily; chill 2 hours, filter if cloudy, bottle.\nSafety: patch-test one drop inside the elbow and wait 24 hours; stop if irritated. Flammable—keep from flame and eyes."


# Blind-QA winner: lavender-forward; blackcurrant bumped 0.07 -> 0.09 g per relay note.
def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
