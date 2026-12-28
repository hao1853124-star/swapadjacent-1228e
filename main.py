"""Reference implementation of adjacent-pair swapping, for validation.

The graded program is main.ts (Node.js 22); this Python version states
the same rule: on every line swap the characters at positions 1-2,
3-4, and so on, an odd last character keeping its place.  A character
is a Unicode code point, which is what a Python string iterates.
Only LF ends a line.
"""

import os


def swap_adjacent_pairs(line):
    chars = list(line)
    for index in range(0, len(chars) - 1, 2):
        chars[index], chars[index + 1] = chars[index + 1], chars[index]
    return "".join(chars)


def transform_text(text):
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    swapped = [swap_adjacent_pairs(line) for line in lines]
    # Swapping adjacent pairs is its own inverse and preserves every
    # line's length; check both before trusting the result.
    for original, changed in zip(lines, swapped):
        if len(changed) != len(original):
            raise SystemExit("swapped line changed length")
        if swap_adjacent_pairs(changed) != original:
            raise SystemExit("swapping twice did not restore the line")
    if not swapped:
        return ""
    return "\n".join(swapped) + "\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(name for name in os.listdir(input_dir) if name.endswith(".in"))
    if not names:
        raise SystemExit("no input file found")
    case_name = names[0]
    # newline="" keeps CR, VT, FF and the Unicode separators inside
    # their lines: only LF ends a line, and no translation may invent
    # or remove one.
    with open(
        os.path.join(input_dir, case_name), "r", encoding="utf-8", newline=""
    ) as handle:
        text = handle.read()
    if not text.endswith("\n"):
        raise SystemExit("input text must end with an LF")
    os.makedirs(output_dir, exist_ok=True)
    output_name = case_name[:-3] + ".out"
    with open(
        os.path.join(output_dir, output_name), "w", encoding="utf-8", newline=""
    ) as handle:
        handle.write(transform_text(text))


if __name__ == "__main__":
    main()
