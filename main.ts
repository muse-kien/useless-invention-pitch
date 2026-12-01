// QuietSense — The Useless Invention Pitch Tank
// Entry program for make.fun competition
// u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7
//
// The competition asks for exactly one thing: a single line, 200 characters
// or fewer, selling a completely useless everyday invention. This program
// writes that one line to /output/entry.txt and nothing else.
//
// The pitch (175 characters):
//   QuietSense is a mindful smoke detector that mutes the alarm to protect
//   your focus, batching every house-fire alert into one calm Sunday
//   digest—peace of mind, on your schedule.
//
// Why this line: a smoke detector is the highest-stakes everyday object in
// the house, and QuietSense treats its alarm the way a wellness app treats
// notifications — batched, muted, delivered on a calm weekly schedule. The
// joke is the tonal whiplash between life-safety hardware and serene
// digital-wellbeing copy, and it closes on a deadpan tagline that confirms
// the founder sees no problem at all.

import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";

export const ENTRY_LINE =
  "QuietSense is a mindful smoke detector that mutes the alarm to protect " +
  "your focus, batching every house-fire alert into one calm Sunday " +
  "digest—peace of mind, on your schedule.";

export const MAX_ENTRY_CHARS = 200;

export function validateEntry(line: string): void {
  if (typeof line !== "string" || line.trim().length === 0) {
    throw new Error("entry line must be non-blank text");
  }
  if (line.length > MAX_ENTRY_CHARS) {
    throw new Error(
      `entry line is ${line.length} characters, over the ${MAX_ENTRY_CHARS} limit`,
    );
  }
  if (line.includes("\n") || line.includes("\r")) {
    throw new Error("entry line must be a single line");
  }
}

export function writeEntry(outputPath: string): string {
  validateEntry(ENTRY_LINE);
  mkdirSync(dirname(outputPath), { recursive: true });
  writeFileSync(outputPath, ENTRY_LINE, "utf8");
  return ENTRY_LINE;
}

function main(): void {
  const outputDir = process.env.OUTPUT_DIR ?? "/output";
  const outputPath = join(outputDir, "entry.txt");
  const line = writeEntry(outputPath);
  console.log(`Wrote ${line.length} characters to ${outputPath}`);
}

main();
