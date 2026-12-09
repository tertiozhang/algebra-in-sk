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

const gridWords = SK_DATA.reader.probeGrid.words;
const direction = SK_DATA.reader.directionalWords;
function selectPair() {
  const a = Number($("first").value), b = Number($("second").value);
  const question = direction.pairs.find(t => t.yes.includes(a) && t.yes.includes(b));
  $("targets").replaceChildren(...gridWords.map((w, i) => {
    const tile = document.createElement("span");
    const cost = document.createElement("small");
    cost.textContent = question.costs[i].toLocaleString("en-US");
    tile.append(w, cost);
    const accepted = question.yes.includes(i);
    tile.classList.toggle("chosen", accepted);
    tile.setAttribute("aria-label", w + (accepted ? " yes, " : " no, ") + steps(question.costs[i]));
    return tile;
  }));
  $("pairRule").textContent = "J(" + question.pattern + ")";
  $("pairNote").textContent = "Yes for " + gridWords[a] + " and " + gridWords[b] +
    " · " + question.leaves.toLocaleString("en-US") + " SK leaves";
}
function selectFirst() {
  const a = Number($("first").value);
  const previous = $("second").value;
  $("second").replaceChildren();
  gridWords.forEach((w, i) => {
    if ((a >> 2) !== (i >> 2) && a % 4 !== i % 4) $("second").add(new Option(w, i));
  });
  if (Array.from($("second").options).some(o => o.value === previous)) $("second").value = previous;
  selectPair();
}
gridWords.forEach((w, i) => $("first").add(new Option(w, i)));
$("first").onchange = selectFirst;
$("second").onchange = selectPair;
$("shortTerm").textContent = direction.term;
selectFirst();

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

const infinite = SK_DATA.reader.infiniteGrid;
let mode = 1;
function diagonal() {
  const i = Number($("rowIndex").value), j = Number($("colIndex").value);
  $("whole").setAttribute("aria-pressed", mode === 0);
  $("each").setAttribute("aria-pressed", mode === 1);
  $("plane").replaceChildren(...infinite.samples.map(sample => {
    const tile = document.createElement("span");
    const answer = sample.cases[mode].yes;
    tile.classList.toggle("yes", answer);
    tile.classList.toggle("current", sample.i === i && sample.j === j);
    tile.textContent = answer ? "✓" : "·";
    return tile;
  }));
  const sample = infinite.samples.find(s => s.i === i && s.j === j);
  const test = sample.cases[mode];
  $("readout").replaceChildren();
  for (const [tag, text] of [
    ["code", "x = " + sample.x], ["code", "y = " + test.other],
    ["code", "x y A → " + test.value], ["b", "J(x y A) = " + (test.yes ? "Yes" : "No")],
    ["small", infinite.leaves[mode].toLocaleString("en-US") + " SK leaves · " + steps(test.steps)]
  ]) {
    const element = document.createElement(tag);
    element.textContent = text;
    $("readout").append(element);
  }
  $("diagonalTerm").textContent = infinite.terms[mode];
}
for (const id of ["rowIndex", "colIndex"]) {
  for (let n = -3; n <= 3; n++) $(id).add(new Option(n, n));
  $(id).onchange = diagonal;
}
$("rowIndex").value = "1";
$("colIndex").value = "2";
$("whole").onclick = () => { mode = 0; diagonal(); };
$("each").onclick = () => { mode = 1; diagonal(); };
diagonal();
