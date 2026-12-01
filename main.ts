// QuietSense — a mindful smoke detector that files fire alerts for Sunday.

import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";

// The pitch (167 characters):
export const ENTRY_LINE =
  "QuietSense is a mindful smoke detector that mutes the alarm to protect " +
  "your focus, holding any fire alert for one calm Sunday digest, " +
  "delivered after the smoke clears.";

export const MAX_ENTRY_CHARS = 200;

export function validateEntry(line: string): void {
  if (typeof line !== "string" || line.trim().length === 0) {
    throw new Error("entry line must be non-blank text");
  }
  if (Buffer.byteLength(line, "utf8") > MAX_ENTRY_CHARS) {
    throw new Error(
      `entry line is ${Buffer.byteLength(line, "utf8")} UTF-8 bytes, over the ${MAX_ENTRY_CHARS} limit`,
    );
  }
  if (
    line.includes("\n") ||
    line.includes("\r") ||
    line.includes("\u2028") ||
    line.includes("\u2029")
  ) {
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
  const outputDir = process.env.OUTPUT_DIR?.trim() || "/output";
  const outputPath = join(outputDir, "entry.txt");
  const line = writeEntry(outputPath);
  console.log(`Wrote ${line.length} characters to ${outputPath}`);
}

main();
