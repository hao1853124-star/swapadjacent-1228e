// Swap the characters at positions 1-2, 3-4, ... on every line.
// A character is a Unicode code point, so lines are spread into code
// points (Array.from) rather than UTF-16 units; an odd last character
// keeps its place.  Only LF ends a line.
const fs = require("fs");
const path = require("path");
const inputDir = process.env.MAKEFUN_INPUT_DIR || "/input";
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const caseName = fs.readdirSync(inputDir).filter((n) => n.endsWith(".in")).sort()[0];
const text = fs.readFileSync(path.join(inputDir, caseName), "utf8");
const lines = text.split("\n");
if (lines.length && lines[lines.length - 1] === "") lines.pop();
const swapped = lines.map((line) => {
  const chars = Array.from(line);
  for (let i = 0; i + 1 < chars.length; i += 2) {
    const held = chars[i];
    chars[i] = chars[i + 1];
    chars[i + 1] = held;
  }
  return chars.join("");
});
fs.mkdirSync(outputDir, { recursive: true });
fs.writeFileSync(
  path.join(outputDir, caseName.slice(0, -3) + ".out"),
  swapped.length ? swapped.join("\n") + "\n" : "",
  "utf8"
);
