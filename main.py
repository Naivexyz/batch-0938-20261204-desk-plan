"""Seven-Day Desk-Break Plan.

Writes the plan entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./output/entry.txt when the variable is unset).
"""

import os

ENTRY = """Seven-Day Desk-Break Plan — 5 minutes a day, no equipment, chair optional.

Day 1 — Neck & shoulders: slow neck half-circles (5 each way), shoulder rolls (10), hold each gently, breathe normally.
Day 2 — Eyes: look at something 20 feet away for 20 seconds, blink slowly 10 times, then close your eyes and rest them for 30 seconds.
Day 3 — Spine: seated, hands on knees, arch your back slowly then round it (8 reps); twist gently left and right, holding 10 seconds each.
Day 4 — Hips & legs: stand, march in place 30 seconds, then do 10 slow sit-to-stands from your chair, knees tracking over toes.
Day 5 — Wrists & hands: stretch each wrist back gently for 15 seconds, spread fingers wide then make fists (10 reps), shake hands loose.
Day 6 — Posture: sit tall, squeeze shoulder blades together for 5 seconds (10 reps), then chin tucks — pull your chin straight back, hold 5 seconds, 8 reps.
Day 7 — Breathing reset: sit tall, breathe in for 4 counts, out for 6, for 2 minutes; finish with a slow full-body stretch, arms overhead.

Stop if anything hurts. Small daily breaks beat one heroic stretch."""


def main():
    # Sanity-check the entry before writing: non-empty, within the
    # 900-1100 character window, and all seven days present.
    assert ENTRY.strip(), "entry text is empty"
    assert 900 <= len(ENTRY) <= 1100, f"entry is {len(ENTRY)} chars, want 900-1100"
    for day in range(1, 8):
        assert f"Day {day} " in ENTRY, f"entry is missing Day {day}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass  # /output is a root-owned mount in the grader; chmod fails there
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"Wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
