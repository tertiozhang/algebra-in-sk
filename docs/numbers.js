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
    el("prefix").textContent = mode === "next" ? "N" : "";
    right.hidden = el("numberSign").hidden = !binary;
    el("numberSign").textContent = mode === "add" ? "+" : "×";
    el("numericResult").textContent = mode === "read" ? "" : "= " + run.answer;
    const [rule, expression, meaning] = {
      read: ["0 := K I     1 := I     2 := N 1     3 := N 2     …", m + " f x",
        m === 0 ? "Zero leaves the starting point x alone." :
          "Count the occurrences of f around x. Each one represents a single action."],
      next: ["N := S B", "N " + m + " f x →* f (" + m + " f x)",
        "The successor adds one more f around the result."],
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
    Symbolic.showSteps(el("numberSteps"), run);
  }
  function times(k) { return k === 1 ? "once" : k + " times"; }
  draw();
})();
