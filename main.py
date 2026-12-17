"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Technique rationale
-------------------
Scorched flavour spreads three ways: stirring/scraping mixes charred bits
upward, trapped steam carries burnt smell back into clean grains, and
continued heat keeps cooking the bottom. The winning rescue therefore
(1) stops the heat and lifts only the pale top layer, sacrificing a thin
buffer above the crust so no char rides along, (2) spreads the rice thin
in a wide bowl so steam vents away instead of condensing back in, which
keeps grains fluffy and separate rather than mushy, and (3) rests it
briefly under a clean damp towel, a classic odor absorber, before a
gentle fluff that does not crush the grains. Every tool named (spoon,
bowl, towel) is already in a home kitchen; nothing needs buying.

Internal tournament summary
---------------------------
Fourteen distinct three-step variants were drafted and compared pairwise
on practicality, texture, odor removal, char exclusion, and clarity:
bread-slice cover, onion-half cover, damp-towel cover, cold-water sink
plunge, rinsing the saved rice, butter/lemon masking, vinegar steam,
re-steaming in a fresh pot, spreading on a tray, resting covered in the
original pot, buffer-layer lift, spoonful-by-spoonful lift, flat-spoon
lift, and a witty "funeral for the crust" version. Rinsing and
re-steaming lost on texture (mushy); onion lost on flavour transfer;
vinegar steam and butter masking lost on practicality and on hiding
rather than removing odor; resting in the scorched pot lost because the
rice keeps absorbing smell; the cold-water plunge was practical but ate
characters better spent on the buffer layer. The finalist combines the
buffer-layer lift, wide-bowl venting, and damp-towel rest, then was
tightened word by word to stay within 280 characters including newlines.
"""

import os

STEPS = (
    "1. Kill heat at once; don't stir. Lift only pale top rice with a "
    "flat spoon, leaving crust and a thin buffer.",
    "2. Spread thin in a wide bowl so steam carries burnt smell away, "
    "not into grains.",
    "3. Cover 5 minutes with a clean damp towel to absorb lingering "
    "odor, then fluff gently.",
)


def main() -> None:
    text = "\n".join(STEPS)
    assert len(STEPS) == 3
    assert len(text) <= 280, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
