#!/usr/bin/env python3
"""Last Slice, One Line — writes the chosen one-liner to /output/entry.txt.

Chosen line (104 chars, under the 140-char gate), in the voice of the last
slice of pizza nobody took. Critique-picked from 6 DeepSeek candidates, then
tightened in revision: "This is my fourth hour" -> "Hour four" (same meaning,
12 bytes shorter — the ranking tie-break favours smaller text). Hostage angle
— concrete (garlic knots / plate / napkin / box), single voice, punch lands
at the end ("Send help — or at least a microwave").
"""
import os

LINE = "Hour four in the box. The garlic knots got a plate; I got a napkin. Send help — or at least a microwave."

def main():
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
