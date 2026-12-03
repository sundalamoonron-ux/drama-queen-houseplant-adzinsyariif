#!/usr/bin/env python3
"""Drama Queen Houseplant (u-adzinsyariif-drama-queen-houseplant-8e43dba3).

Writes a single line -- the most dramatic, funniest complaint of a
houseplant nobody has watered -- to /output/entry.txt, validating the
gate (UTF-8, 1-140 chars, not only whitespace) before writing.

Chosen line (audit of 6 candidates, pairwise on the judge brief:
on-subject neglect first, then stakes/betrayal, then a real laugh via
deadpan understatement / absurd precision / a turn at the end, then one
clear voice, then freshness):

 1. "Day 47 without water. I have started photosynthesizing out of
    pure spite." (diary-count trope is stock; spite is good, setup thin)
 2. "I asked for one glass of water and got a motivational speech about
    resilience, so here I am: resilient, and dying." (good turn, but the
    resilience-speech gag is a familiar shape; loses to 4 on freshness)
 3. "You watered the cactus once in March and called yourself a plant
    parent. I have been wilting in 4K since Tuesday." (cactus-parent
    angle is fine, but the betrayal lands softer than 4)
 4. "You remembered to water the plastic plant on the shelf. The plastic
    one. I have been wilting in 4K since Tuesday." (CHOSEN: betrayal --
    the fake plant got the water; absurd precision -- wilting in 4K;
    deadpan turn at the end; fresh angle; one wounded voice throughout)
 5. "My leaves are brown, my soil is dust, and you just told a guest I
    am 'low maintenance'." (wounded dignity, but the punch is a label,
    not a turn; loses to 4)
 6. "I have been holding this pose since March. A statue gets more
    water than I do." (decent deadpan, less fresh than 4; loses on
    stakes -- no betrayal, no accusation)
"""

import os

LINE = (
    "You remembered to water the plastic plant on the shelf. "
    "The plastic one. "
    "I have been wilting in 4K since Tuesday."
)


def main() -> None:
    line = LINE.strip()
    if not line or "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single non-empty line")
    if not (1 <= len(line) <= 140):
        raise SystemExit(f"entry line is {len(line)} chars, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
