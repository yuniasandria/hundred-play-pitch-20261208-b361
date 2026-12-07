#!/usr/bin/env python3
"""Hundred-Play Pitch v2 — 'House Rules' (batch b361).

A family card game where the rules are rewritten every Sunday: each week
deals 3 new rules from a deck of 100, so the winning move is never the same
twice. The entry is written to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""
import os

PITCH = """Name: House Rules

Hook: Every Sunday your family plays the same card game, except someone rewrites 3 rules before dinner and nobody admits who.

Core loop: In the first 30 seconds you read tonight's 3 new rules, throw out the hand you planned, and play the one card that breaks them.

Why replay: Each week deals 3 new rules from a deck of 100, so the winning move is never the same twice; lose one Sunday and all you've lost is dessert, not the family crown — and next week, the rules change again."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    if os.path.getsize(target) == 0:
        raise RuntimeError("entry.txt is empty")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(PITCH + "\n")
    except OSError:
        pass
    print("entry.txt written")


if __name__ == "__main__":
    main()
