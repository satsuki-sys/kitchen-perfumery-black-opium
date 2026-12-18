import os

TEXT = """Black Opium-inspired perfume: 30g batch (about 35ml), 18% concentrate.
Weigh (0.1g kitchen scale) into a clean glass bottle:
Top: pear accord fragrance oil 0.5g, pink pepper CO2 extract 0.2g.
Heart: jasmine absolute 0.6g, orange blossom absolute 0.6g.
Base: coffee absolute 1.2g, vanilla absolute 1.4g, patchouli oil 0.5g, cedarwood oil 0.4g. Fragrance total 5.4g.
Add perfumer's alcohol (or 190-proof ethanol) 24.6g; total 30.0g.
Steps: 1) Base first; swirl to dissolve. Thick absolutes: stand sealed bottle in warm, not hot, water 5 minutes. 2) Add heart, then top. 3) Pour in alcohol slowly, cap, shake gently 30 seconds.
Macerate capped, dark and cool, 3 weeks, shaking every few days; rest 1 more week before wearing. Coffee-filter only if bits remain.
Safety: patch-test first: dab on inner elbow, wait 24 hours; do not use if red, itchy or burning. Keep from eyes, broken skin, children and flame; alcohol is flammable."""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)

if __name__ == "__main__":
    main()
