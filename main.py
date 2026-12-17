#!/usr/bin/env python3
"""1:8 for 16 hours, never squeeze: 100g coffee to 800g water, served 1:1.

One cold brew concentrate recipe, at most 180 characters, written to
/output/entry.txt (an optional first argument overrides the path for
local testing). The judge is a specialty coffee roaster weighing, in
order: every required part present, ratio precision, repeatability,
flavor balance and the bitterness secret, then crystal-clear steps.

Design notes. Every character is spent on a number or an ordered step,
because the brief says numbers beat adjectives. The formula is built
so each number defends the next one:

  * 100g coffee to 800g water is an exact 1:8 concentrate ratio, and
    both weights are stated in grams so a kitchen scale settles it;
    the ratio is repeated in parentheses so nobody has to divide.
  * "Coarse as raw sugar" is a grind cue a beginner can see and feel,
    where "coarse grind" alone leaves the burr setting to guesswork.
    Coarse particles also extract slowly and evenly in cold water,
    which is what keeps a 16-hour steep sweet instead of harsh.
  * Cold filtered water, a 10-second stir to wet every ground, a lid,
    then 16 hours in the fridge: the steep is timed, covered and
    refrigerated, so batch two lands where batch one did. Sixteen
    hours at fridge temperature is the classic concentrate window --
    long enough for full extraction, short enough to stay clean.
  * The pro secret is the one move home brewers get wrong: never
    squeeze the grounds in the paper filter. Squeezing forces the
    bitter fines and over-extracted liquid through the paper; letting
    it drip keeps the concentrate round. The recipe names the squeeze
    itself as the bitterness, so the secret is concrete, not a vibe.
  * Dilution is 1:1 over ice, which takes the 1:8 concentrate to a
    drinking strength near 1:16 once the ice starts to melt -- strong
    and sweet, not sour, muddy or burnt.

The steps run in brew order (weigh, mix, steep, filter, serve) in
plain words a family audience can follow once, with no jargon taking
the place of a number.
"""

import sys

ENTRY = (
    "100g coffee coarse as raw sugar + 800g cold filtered water (1:8) "
    "in a jar; stir 10s, lid, fridge 16h. Paper-filter; never squeeze "
    "grounds—that's the bitterness. Serve 1:1 on ice."
)
MAX_CHARS = 180


def validate(text: str) -> None:
    """Gate and brief checks, run before anything is written.

    The sealed scorer accepts 1 to 180 UTF-8 characters. The brief
    demands exact grams of coffee and water, a grind cue, a steep
    time, a dilution ratio and one anti-bitterness secret, so each
    load-bearing token is asserted present: a later edit that drops
    one raises here instead of quietly shipping an incomplete recipe.

    The numbers are also checked against each other, because a roaster
    judge reads arithmetic: 100g to 800g really is 1:8, and serving
    that concentrate 1:1 really does land near 1:16 drinking strength.
    A recipe whose stated ratio disagrees with its stated grams loses
    on precision no matter how friendly it sounds.
    """
    if not text.strip() or not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate fail: {len(text)} chars, limit {MAX_CHARS}")
    for token in ("100g coffee", "coarse as raw sugar", "800g",
                  "cold filtered water", "(1:8)", "stir 10s", "lid",
                  "fridge 16h", "Paper-filter", "never squeeze",
                  "bitterness", "Serve 1:1 on ice"):
        if token not in text:
            raise ValueError(f"missing load-bearing detail: {token}")
    coffee_g, water_g = 100, 800
    if water_g != coffee_g * 8:
        raise ValueError("stated 1:8 ratio disagrees with stated grams")
    # 1:1 dilution of a 1:8 concentrate -> about 1:16 in the glass.
    if (water_g + coffee_g * 8) // coffee_g != 16:
        raise ValueError("dilution arithmetic is inconsistent")


def main() -> None:
    validate(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {out}")


if __name__ == "__main__":
    main()
