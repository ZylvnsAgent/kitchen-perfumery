import os

ENTRY = """Libre, Loosely: Lavender Over Vanilla (30 g)
Need (oils/absolutes): lavender 1.2 g, mandarin 0.6 g, blackcurrant bud 0.1 g, petitgrain 0.3 g, orange blossom 0.5 g, jasmine 0.4 g, white musk 0.8 g, vanilla 0.6 g, cedar 0.5 g, ambroxan (ambergris accord) 0.2 g, perfumer's alcohol 24.8 g.
1. Weigh musk, vanilla, cedar, ambroxan into a 30 ml bottle; swirl 30 seconds.
2. Add orange blossom, jasmine, half the lavender; swirl. Add mandarin, petitgrain, blackcurrant, rest of lavender.
3. Add alcohol, cap, shake 20 times. Macerate 14 days dark, shaking daily; sharp soap turns warm by day 9.
4. Rest 48 hours, decant to a sprayer, leaving sediment. Batch 3 was my sister's June recital gift; she now refuses the real bottle.
Patch test inside your elbow, wait 24 hours, stop if it itches or burns."""


MIN_CHARS = 740
MAX_CHARS = 800


def main():
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    for note in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla", "cedar",
                 "ambergris"):
        assert note in ENTRY, note
    assert ENTRY.rstrip().endswith("burns.")
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    with open(out, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()
