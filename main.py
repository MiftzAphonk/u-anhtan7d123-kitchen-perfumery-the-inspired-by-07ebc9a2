"""Write the Santal-inspired formula to /output/entry.txt (<=1000 chars)."""
import os

FORMULA = "SANTAL-INSPIRED FORMULA (10.00 g concentrate)\nTop: FCF bergamot oil 0.45 g; cardamom oil 0.35 g; pink pepper oil 0.10 g.\nHeart: alpha-isomethyl ionone 0.70 g; Hedione 1.00 g; Iso E Super 2.20 g; cypriol oil 0.15 g.\nBase: Ebanol 0.90 g; Australian sandalwood oil 0.80 g; Javanol 0.55 g; Virginia cedarwood oil 0.45 g; ambroxan 0.35 g; Cashmeran 0.30 g; ethylene brassylate 0.70 g; rectified birch tar 0.05 g; dipropylene glycol 0.95 g.\nTotal: 10.00 g. Dilute in 40.00 g perfumer's alcohol (20% parfum, 50 g).\nMethod: weigh base, heart, then top into amber glass; stir until ambroxan dissolves. Add alcohol, cap, shake. Macerate 3-4 weeks dark and cool, shaking weekly; rest 48 h, then bottle. Dry-down: creamy sandalwood, dry cedar, soft leather, clean musk.\nSafety: never wear concentrate. Patch-test finished spray on inner elbow; wait 24-48 h and stop if irritation occurs. Keep from eyes, flames and children; check current IFRA limits before selling or gifting."

# gram weights in the order they appear in the formula
WEIGHTS = [0.45, 0.35, 0.10,          # top
           0.70, 1.00, 2.20, 0.15,    # heart
           0.90, 0.80, 0.55, 0.45, 0.35, 0.30, 0.70, 0.05, 0.95]  # base

def main():
    assert abs(sum(WEIGHTS) - 10.00) < 1e-9, sum(WEIGHTS)
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")
    print(dst, len(FORMULA), "chars; concentrate", round(sum(WEIGHTS), 2), "g")

if __name__ == "__main__":
    main()
