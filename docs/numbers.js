"use strict";

(() => {
  const el = id => document.getElementById(id);
  const terms = Symbolic.numbers(SK_NUMBERS);
  const range = Array.from({length: SK_NUMBERS.limit + 1}, (_, i) => i);
  el("numberDefs").querySelector(".skline").textContent = [
    ...Object.keys(SK_NUMBERS.terms).map(k => k + " := " + Symbolic.write(terms[k])),
    ...range.map(i => i + " := " + Symbolic.write(terms.numeral(i)))
  ].join("\n");
  const left = el("firstNumber"), right = el("secondNumber");
  let mode = "add";
  for (const select of [left, right]) {
    for (const i of range) select.add(new Option(i, i));
    select.onchange = draw;
  }
  left.value = 2;
  right.value = 3;
  for (const button of el("numberModes").querySelectorAll("button")) {
    button.onclick = () => { mode = button.dataset.mode; draw(); };
  }

  function draw() {
    const m = +left.value, n = +right.value;
    const run = Symbolic.arithmetic(SK_NUMBERS, mode, m, n);
    const binary = mode === "add" || mode === "multiply";
    for (const b of el("numberModes").querySelectorAll("button"))
      b.setAttribute("aria-pressed", b.dataset.mode === mode);
    el("prefix").textContent = {next:"N", pred:"P", zero:"Z"}[mode] || "";
    right.hidden = el("numberSign").hidden = !binary;
    el("numberSign").textContent = mode === "add" ? "+" : "×";
    el("numericResult").textContent = mode === "read" ? "" : "= " + run.answer;
    const [rule, expression, meaning] = {
      read: ["0 := K I     1 := I     2 := N 1     3 := N 2     …", m + " f x",
        m === 0 ? "Zero leaves the starting point x alone." :
          "Count the occurrences of f around x. Each one represents a single action."],
      next: ["N := S B", "N " + m + " f x →* f (" + m + " f x)",
        "The successor adds one more f around the result."],
      zero: ["Z := S I (K 0)", "Z " + m + " f x →* " + m + " 0 f x",
        m === 0 ? "Yes. Zero repetitions leave f alone, so f acts once on x." :
          "No. The first 0 replaces f with I. Further repetitions still give I, so x stays put."],
      pred: ["P n →* n H D I", "P " + m + " f x →* " + m + " H D I f x",
        m === 0 ? "We keep zero at zero. No steps are taken." :
          "The first step changes the state but leaves the count at zero. Each later step adds one."],
      add: ["m + n := A m n", "A " + m + " " + n + " f x →* " + m + " f (" + n + " f x)",
        "Start at x. Apply f " + times(n) + ", then apply it " + times(m) + " more."],
      multiply: ["m × n := B m n", "B " + m + " " + n + " f x →* " + m + " (" + n + " f) x",
        "Make one action that applies f " + times(n) + ". Repeat that action " + times(m) + "."]
    }[mode];
    el("numberRule").textContent = rule;
    const result = document.createElement("span");
    result.textContent = "→* " + run.path.at(-1);
    el("working").replaceChildren(expression + " ", result);
    el("countMeaning").textContent = meaning;
    el("stateStrip").hidden = el("predDefs").hidden = mode !== "pred";
    if (mode === "pred") {
      const states = ["D", ...Array.from({length:m}, (_, i) => i === 0 ? "Z" : "T " + i)];
      el("stateStrip").textContent = "States under H    " + states.join("  →  ") +
        "    ·    Read with I to get " + run.answer;
    }
    Symbolic.showSteps(el("numberSteps"), run);
  }
  function times(k) { return k === 1 ? "once" : k + " times"; }
  draw();

  const labels = {
    "1110":"NAND", "0001":"AND", "0111":"OR", "0110":"Exclusive OR",
    "1001":"Equivalence", "1000":"NOR", "1101":"m implies n", "1011":"n implies m",
    "0010":"m and not n", "0100":"n and not m", "0011":"m is positive", "0101":"n is positive",
    "1100":"m is zero", "1010":"n is zero", "0000":"Always false", "1111":"Always true"
  };
  const test = el("logicTest"), a = el("logicM"), b = el("logicN");
  for (const [bits, name] of Object.entries(labels)) test.add(new Option(name, bits));
  test.value = "1110";
  for (const select of [a, b]) for (const i of range) select.add(new Option(i, i));
  a.value = 2;
  b.value = 3;
  for (const select of [test, a, b]) select.onchange = decide;
  function decide() {
    const bits = test.value, m = +a.value, n = +b.value;
    const row = SK_NUMBERS.tests[bits];
    const run = Symbolic.logic(SK_NUMBERS, bits, m, n);
    const name = Symbolic.write(row.tree);
    const actual = name.replaceAll("m", m).replaceAll("n", n);
    el("logicFormula").textContent = name + "   ·   " + actual + "   reads as " + run.answer;
    el("logicMeaning").textContent = "Shortest with " + row.cost +
      (row.cost === 1 ? " symbol" : " symbols") + " from m, n and 0. Parentheses are free.";
    const grid = el("truthGrid");
    grid.replaceChildren();
    for (let i = 0; i < 4; i++) {
      const cell = document.createElement("div");
      cell.textContent = (i < 2 ? "m = 0" : "m > 0") + (i % 2 ? ", n > 0" : ", n = 0");
      const value = document.createElement("b");
      value.textContent = bits[i];
      cell.append(value);
      if (i === 2 * (m > 0) + (n > 0)) cell.setAttribute("aria-current", "true");
      grid.append(cell);
    }
    Symbolic.showSteps(el("logicSteps"), run);
  }
  decide();
})();
