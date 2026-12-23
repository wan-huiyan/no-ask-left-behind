/** The invented worked example must count to what is committed, and must reject a quote that is not on the call. */
import { it } from "node:test";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { cpSync, mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { resolve, dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const EXAMPLE = resolve(ROOT, "examples/scoring");
const tally = (folder) => spawnSync("python3", [join(EXAMPLE, "tally.py"), folder], { encoding: "utf-8" });

it("tally.py reproduces the committed output, and the README quotes its summary line", () => {
  const r = tally(EXAMPLE);
  assert.equal(r.status, 0, r.stderr);
  const committed = readFileSync(join(EXAMPLE, "tally-output.txt"), "utf-8");
  assert.equal(r.stdout, committed);
  const summary = committed.trim().split("\n").at(-1);
  assert.ok(readFileSync(resolve(ROOT, "README.md"), "utf-8").includes(summary), `README lacks: ${summary}`);
});

it("tally.py fails when a quoted question is not on the call", () => {
  const copy = mkdtempSync(join(tmpdir(), "scoring-"));
  cpSync(EXAMPLE, copy, { recursive: true });
  const sheet = join(copy, "score-sheet.json");
  writeFileSync(sheet, readFileSync(sheet, "utf-8").replace("where is that renewal number from", "where is that other number from"));
  const r = tally(copy);
  assert.notEqual(r.status, 0);
  assert.match(r.stderr, /quote not found/);
});
