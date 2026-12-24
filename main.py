"""Santal-inspired kitchen perfumery: render the formula to /output/entry.txt.

The recipe is data, not a blob: notes are (name, grams) per layer, the
renderer builds the judged text from them, and main() asserts the
concentrate totals exactly 10.00 g and the text fits the 1000-char gate
before anything is written.
"""
import os

# (ingredient, grams) -- a creamy sandalwood core (Ebanol/Javanol/sandalwood)
# dried out with cedar and leather, lifted by cardamom and violet-iris.
LAYERS = [
    ("Top", [
        ("FCF bergamot oil", 0.40),
        ("cardamom oil", 0.35),
        ("pink pepper oil", 0.10),
        ("violet leaf absolute 10% in DPG", 0.05),
    ]),
    ("Heart", [
        ("alpha-isomethyl ionone", 0.70),
        ("Hedione", 1.00),
        ("Iso E Super", 2.20),
        ("cypriol oil", 0.15),
    ]),
    ("Base", [
        ("Ebanol", 0.90),
        ("Australian sandalwood oil", 0.80),
        ("Javanol", 0.55),
        ("Virginia cedarwood oil", 0.45),
        ("ambroxan", 0.35),
        ("Cashmeran", 0.30),
        ("ethylene brassylate", 0.70),
        ("rectified birch tar", 0.05),
        ("dipropylene glycol", 0.95),
    ]),
]

ALCOHOL_G = 40.00  # 10 g concentrate + 40 g alcohol = 20% parfum, 50 g


def render():
    total = sum(g for _, notes in LAYERS for _, g in notes)
    lines = [f"SANTAL-INSPIRED FORMULA ({total:.2f} g concentrate)"]
    for layer, notes in LAYERS:
        lines.append(layer + ": " + "; ".join(f"{n} {g:.2f} g" for n, g in notes) + ".")
    lines.append(
        f"Total: {total:.2f} g. Dilute in {ALCOHOL_G:.2f} g perfumer's alcohol "
        f"(20% parfum, {total + ALCOHOL_G:.0f} g)."
    )
    lines.append(
        "Method: on a 0.01 g scale, weigh base, heart, then top into amber "
        "glass; stir till ambroxan dissolves. Add alcohol, cap, shake. "
        "Macerate 3-4 weeks dark/cool, shaking weekly; rest 48 h, bottle. "
        "Dry-down: creamy sandalwood, dry cedar, soft leather, clean musk."
    )
    lines.append(
        "Safety: never wear concentrate. Patch-test finished spray on inner "
        "elbow; wait 24-48 h, stop if irritated. Keep from eyes, flames, "
        "children; check IFRA limits before selling/gifting."
    )
    return "\n".join(lines)


def main():
    total = sum(g for _, notes in LAYERS for _, g in notes)
    assert abs(total - 10.00) < 1e-9, total
    text = render()
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(dst, len(text), "chars; concentrate", round(total, 2), "g")


if __name__ == "__main__":
    main()
