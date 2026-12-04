#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan entry for make.fun.

Deterministic, stdlib only, no network. Writes the condensed seven-day
desk-break plan (981 characters, within the bounty's 1-1000 character
limit) to /output/entry.txt, and to entry.txt next to this script when
run locally for verification.
"""

import os

TEXT = """**Seven-Day Desk-Break Plan — 5 minutes a day, no equipment.**

**Day 1 — Neck & Shoulders:** Sit tall. Ear to shoulder, 20s each side. Roll shoulders back 10, forward 10.

**Day 2 — Eyes:** 20-20-20, twice: gaze 6m away for 20s, then palms over closed eyes for 30s.

**Day 3 — Chest:** Stand. Hands clasped behind back, lift gently, hold 20s. Then 10 wall angels.

**Day 4 — Hips:** Sit at the chair edge. Slide one foot back, feel the hip stretch, hold 30s, switch. Twice each side.

**Day 5 — Wrists:** Arm out, palm up. Pull fingers back 15s; palm down, press hand back 15s. Both sides. 10 fist squeezes per hand.

**Day 6 — Breath + Wall Sit:** Back to wall, knees at 90 degrees, hold 30s, in for 4, out for 6. Repeat twice.

**Day 7 — Flow:** 45s each: neck rolls, shoulder rolls, chest opener, side stretch, hip stretch, 3 slow breaths.

**Safety:** Gentle moves only. Stop if anything hurts, and see a doctor if you have an injury or feel sharp pain, numbness or dizziness."""


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_path = None
    with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    if out_path:
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(TEXT)
    print(f"wrote entry.txt ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
