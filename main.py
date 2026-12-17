"""Write the vanilla-coffee room scent recipe to the grader's file."""

import os
from pathlib import Path

ENTRY = (
    "Velvet Lobby Simmer (room scent only)\n"
    "Ingredients: 500 ml water; 2 tbsp whole coffee beans, lightly cracked; "
    "1 vanilla pod, split and scraped (or 2 tsp vanilla bean paste); "
    "1 tsp dark brown sugar; 2 wide strips orange peel; "
    "1 small cinnamon stick; 3 cardamom pods, cracked; 1 tsp cocoa powder.\n"
    "1. Add everything to a small pan and bring just to a gentle simmer, "
    "never a boil.\n"
    "2. Keep on the lowest heat for 20 minutes, topping up with 100 ml "
    "hot water if it drops below half.\n"
    "3. Cool 10 minutes, then set the warm pan in the room; reheat gently "
    "once later. Never apply to skin or leave simmering unattended.\n"
    "Scent: soft vanilla first, warm coffee underneath, with orange and "
    "spice like a calm hotel lobby at dusk."
)


def main() -> None:
    # Gate: one UTF-8 text of 1 to 800 characters.
    assert 1 <= len(ENTRY) <= 800
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
