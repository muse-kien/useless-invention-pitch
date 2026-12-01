// Tests for the QuietSense pitch entry (main.ts).
// Run: node test.mjs
// Verifies the program writes exactly the chosen line to /output/entry.txt:
// UTF-8, a single line, 1-200 characters, non-blank, byte-identical to the
// pitch in main.ts.

import { execFileSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import assert from "node:assert/strict";

const EXPECTED =
  "QuietSense is a mindful smoke detector that mutes the alarm to protect " +
  "your focus, holding any fire alert for one calm Sunday digest, " +
  "delivered after the smoke clears.";

let passed = 0;

function check(name, fn) {
  try {
    fn();
    passed += 1;
    console.log(`ok - ${name}`);
  } catch (err) {
    console.error(`FAIL - ${name}: ${err.message}`);
    process.exitCode = 1;
  }
}

// Run main.ts into a scratch output dir so tests never touch /output.
const scratch = mkdtempSync(join(tmpdir(), "quietsense-test-"));
try {
  execFileSync(process.execPath, ["main.ts"], {
    env: { ...process.env, OUTPUT_DIR: scratch },
    cwd: import.meta.dirname,
    stdio: "pipe",
  });

  const outPath = join(scratch, "entry.txt");
  const raw = readFileSync(outPath);
  const text = raw.toString("utf8");

  check("output is valid UTF-8 and round-trips byte-identically", () => {
    assert.equal(Buffer.from(text, "utf8").toString("hex"), raw.toString("hex"));
  });

  check("output is exactly the chosen pitch line", () => {
    assert.equal(text, EXPECTED);
  });

  check("output is a single line (no newline characters)", () => {
    assert.equal(text.includes("\n"), false);
    assert.equal(text.includes("\r"), false);
  });

  check("output is non-blank", () => {
    assert.notEqual(text.trim().length, 0);
  });

  check("output is 167 characters, within the 1-200 gate", () => {
    assert.equal(text.length, 167);
    assert.equal(Buffer.byteLength(text, "utf8"), 167);
    assert.ok(text.length >= 1 && text.length <= 200);
  });

  check("pitch names a made-up invention with an everyday job", () => {
    assert.ok(text.startsWith("QuietSense is a mindful smoke detector"));
    assert.ok(text.includes("Sunday digest"));
    assert.ok(text.endsWith("delivered after the smoke clears."));
  });

  check("empty-string OUTPUT_DIR falls back to /output", () => {
    execFileSync(process.execPath, ["main.ts"], {
      env: { ...process.env, OUTPUT_DIR: "" },
      cwd: import.meta.dirname,
      stdio: "pipe",
    });
    assert.equal(readFileSync("/output/entry.txt", "utf8"), EXPECTED);
  });

  check("running twice is deterministic (same bytes)", () => {
    execFileSync(process.execPath, ["main.ts"], {
      env: { ...process.env, OUTPUT_DIR: scratch },
      cwd: import.meta.dirname,
      stdio: "pipe",
    });
    assert.equal(readFileSync(outPath).toString("utf8"), EXPECTED);
  });
} finally {
  rmSync(scratch, { recursive: true, force: true });
}

console.log(`\n${passed} test(s) passed.`);
if (process.exitCode) console.log("Some tests FAILED.");
