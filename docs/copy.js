"use strict";
const $ = id => document.getElementById(id);
const {tiny, subsets, copied, totals, terms} = SK_DATA.reader.copyGrid;
const names = ["Rows 0 and 1", "Rows 0 and 2", "Columns 0 and 1", "Columns 0 and 2"];
const steps = n => n.toLocaleString("en-US") + " steps";
let mask = 9;

function render(value) {
  mask = value;
  const {pattern, yes, costs, leaves} = subsets[mask];
  Array.from($("choices").children).forEach((button, i) => {
    button.setAttribute("aria-pressed", yes.includes(i));
    button.lastElementChild.textContent = (yes.includes(i) ? "Yes" : "No") + " · " + steps(costs[i]);
  });
  const formula = document.createElement("b");
  formula.textContent = pattern;
  $("formulaText").replaceChildren("J(", formula, ")");
  const count = (pattern.match(/x/gi) || []).length;
  $("detail").textContent = count + " occurrences of x or X · " + leaves.toLocaleString("en-US") + " SK leaves";
}

tiny.forEach((word, i) => {
  const button = document.createElement("button");
  const label = document.createElement("b");
  label.textContent = word;
  button.append(label, document.createElement("small"));
  button.onclick = () => render(mask ^ (1 << i));
  $("choices").append(button);
});
$("diag").onclick = () => render(9);
$("all").onclick = () => render(15);
$("none").onclick = () => render(0);
render(mask);

function identify() {
  const i = $("word").selectedIndex;
  $("questions").replaceChildren();
  copied.forEach((test, k) => {
    const row = document.createElement("div");
    const title = document.createElement("span");
    const answer = document.createElement("b");
    const cost = document.createElement("code");
    title.textContent = names[k];
    answer.textContent = test.yes.includes(i) ? "Yes" : "No";
    cost.textContent = steps(test.costs[i]);
    row.append(title, answer, cost);
    $("questions").append(row);
  });
  $("six").textContent = steps(totals[0][i]);
  $("four").textContent = steps(totals[1][i]);
}

for (const word of SK_DATA.reader.probeGrid.words) $("word").add(new Option(word, word));
$("word").onchange = identify;
$("word").selectedIndex = 6;
identify();
terms.forEach((term, i) => {
  const pre = document.createElement("pre");
  pre.textContent = names[i] + " · J(" + copied[i].pattern + ")\n" + term;
  $("terms").append(pre);
});
