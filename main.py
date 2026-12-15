import os

RECIPE = """DIY Inspired-by La Vie Est Belle Perfume (10.0 g concentrate)
Top: blackcurrant 0.8 g, pear 0.7 g
Heart: iris 1.2 g, jasmine 1.0 g, orange blossom 0.8 g
Base: praline 1.5 g, vanilla 1.5 g, patchouli 1.0 g, tonka bean 1.5 g
Total concentrate: 10.0 g. Carrier: 40.0 g perfumer's alcohol.
Mix: Weigh each ingredient on a 0.1 g scale into a clean glass bottle. Add carrier, swirl gently until blended. Cap tightly.
Maceration: Store dark and cool 14 days, swirling daily. Rest 2 days, then transfer to a spray bottle.
Safety: Patch-test a drop on inner wrist, wait 24 hours, and stop use if irritation occurs.
"""

def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    assert len(RECIPE) <= 800, len(RECIPE)
    print(path, len(RECIPE))

if __name__ == "__main__":
    main()
