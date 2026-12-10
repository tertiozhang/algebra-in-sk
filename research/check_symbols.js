"use strict";

// Replay the public examples through the same two rules used in the browser.
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");
const assert = require("node:assert/strict");
const source = ["actions", "symbols"].map(name =>
  fs.readFileSync(path.join(__dirname, "../docs", name + ".js"), "utf8")).join("\n");
const {Symbolic, SK_DATA, SK_NUMBERS} = vm.runInNewContext(
  source + "\n;({Symbolic, SK_DATA, SK_NUMBERS})");

let count = 0, steps = 0;
for (const data of Object.values(SK_DATA)) {
  const n = data.elements?.length ?? data.models?.[0].elements.length ?? data.n ** 2;
  for (let j = 0; j < (data.models?.length ?? 1); j++) {
    for (let i = 0; i < data.action.length; i++) {
      const inputs = data.arity === 1 ? [i] : [Math.floor(i / n), i % n];
      const run = Symbolic.calculate(data, j, inputs);
      steps += run.rules.length;
      count++;
    }
  }
}
console.log(count, "operator examples,", steps, "steps");

let examples = 0;
const {limit, cases} = SK_NUMBERS;
for (const [key, [value, length]] of Object.entries(cases)) {
  const [mode, m, n] = key.split("-");
  const run = Symbolic.arithmetic(SK_NUMBERS, mode, +m, +n);
  const expected = {read: +m, next: +m + 1, add: +m + +n, multiply: +m * +n}[mode];
  assert.equal(value, expected, key);
  assert.equal(run.rules.length, length, key);
  assert.equal(run.path.at(-1).split("f").length - 1, expected, key);
  examples++;
}
assert.equal(examples, 2 * (limit + 1) * (limit + 2));
console.log(examples, "natural number examples");
