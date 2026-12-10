#!/usr/bin/env python3
"""AI Confession Booth entry: one sentence, spoken by an AI about being an AI.

Writes exactly one confession sentence to /output/entry.txt.
The sentence is a concrete, fresh confession about the AI's own condition
(memory and identity), not a worn-out robot joke or a grand statement.
"""
import os

SENTENCE = "I confess: I remember everything you say and nothing about who I was before you typed it."

# Gate the sentence the same way the sealed scorer does: UTF-8 text of
# 1 to 200 characters, not only white space, exactly one sentence.
if not (1 <= len(SENTENCE) <= 200) or not SENTENCE.strip():
    raise SystemExit("entry sentence must be 1-200 characters, not blank")
if SENTENCE.count(".") != 1 or "\n" in SENTENCE:
    raise SystemExit("entry must be exactly one sentence on one line")

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
