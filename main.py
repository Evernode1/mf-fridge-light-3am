"""Pawprints in the Cheese — entry for make.fun competition u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d."""
import os

ENTRY = "3 a.m. under my light: Mum's cold lasagna, spooned 'just levelling the corner.' Blame the cat at breakfast; I saw you arrange the pawprints in the cheese."
MAX_CHARS = 160

def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
