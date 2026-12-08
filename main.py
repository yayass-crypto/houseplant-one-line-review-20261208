"""Houseplant one-line review entry.

Writes the entry line to /output/entry.txt (no trailing newline, so the
file holds exactly the line the gate counts).
"""

import os

LINE = "Two stars. He waters me like a rumor — once, dramatically — then forgets me for eleven days. I survive on spite and one sunbeam. After 214 days, the verdict is: I am not his plant, I am his witness."

def main():
    # Gate self-check: the sealed scorer wants 1-199 characters of UTF-8
    # text, not only whitespace.
    assert 1 <= len(LINE) <= 199, "entry line must be 1-199 characters"
    assert LINE.strip(), "entry line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
