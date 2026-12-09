"use strict";
const hidden = SK_DATA.splice.hidden;
const $ = id => document.getElementById(id);
const symbols = ["●", "▲", "■", "◆"];
const shapes = ["circle", "triangle", "square", "diamond"];
const glyph = i => symbols[i % 4];
const header = i => '<th aria-label="' + shapes[i] + '">' + glyph(i) + '</th>';
const cell = (i, j) => {
  const c = hidden.cyclic[i][4+j], v = hidden.klein[i][4+j];
  return '<td><button data-i="' + i + '" data-j="' + j + '" aria-label="' +
    shapes[i] + ' and ' + shapes[j] + ' give ' + shapes[c] + ' and ' + shapes[v] + '">' +
    glyph(c) + ' ' + glyph(v) + '</button></td>';
};
$("products").innerHTML = "<thead><tr><th>x y</th>" + symbols.map((_, i) => header(i)).join("") +
  "</tr></thead><tbody>" + symbols.map((_, i) => "<tr>" + header(i) +
    symbols.map((_, j) => cell(i, j)).join("") + "</tr>").join("") + "</tbody>";
let left = 1;
function render(i, j) {
  left = i;
  const y = 4 + j;
  $("inputsPair").textContent = "Red " + shapes[i] + " × Blue " + shapes[j];
  $("resetShape").textContent = glyph(hidden.reset[i]);
  $("spliceShape").textContent = glyph(hidden.splice[i][y]);
  $("cyclicShape").textContent = glyph(hidden.cyclic[i][y]);
  $("kleinShape").textContent = glyph(hidden.klein[i][y]);
  const probe = hidden.probes.find(p => p.pair[0] === i && p.pair[1] === j);
  $("answers").textContent = "Outputs across four tables · " + probe.answers.map(glyph).join(" ");
  $("labelBits").textContent = probe.labels.toFixed(3) + " bits";
  $("classBits").textContent = probe.classes.toFixed(3) + " bits";
  $("products").querySelectorAll("button").forEach(button => {
    button.setAttribute("aria-pressed", +button.dataset.i === i && +button.dataset.j === j);
  });
}
$("products").onclick = event => {
  const button = event.target.closest("button");
  if (button) render(+button.dataset.i, +button.dataset.j);
};
$("squareShape").onclick = () => render(left, left);
render(1, 1);

const encodings = SK_DATA.splice.capacity;
for (const {q} of encodings) $("palette").add(new Option(String(q), String(q)));
$("palette").value = "4";
function renderColors() {
  const {q, counts, codes} = encodings[$("palette").selectedIndex];
  const d = Number($("tests").value);
  const tests = Array.from({length: d}, (_, k) => q + k < 5 ? q + k : 0);
  const groups = new Map();
  Array.from("ABCDEFGHI").forEach((color, i) => {
    const code = codes[i % codes.length];
    const answer = tests.map(t => t === 0 ? 0 : code[t - q]).join("");
    if (!groups.has(answer)) groups.set(answer, []);
    groups.get(answer).push(color);
  });
  $("totals").textContent = counts.slice(0, d+1).join(" → ") + " distinguishable groups";
  $("colorGroups").replaceChildren();
  for (const [response, colors] of groups) {
    const box = document.createElement("div");
    const digits = document.createElement("b");
    digits.textContent = response;
    box.append(digits, colors.join(" "));
    $("colorGroups").append(box);
  }
  $("testOrder").textContent = "Test shapes in order · " + tests.join(", ");
}
$("palette").onchange = renderColors;
$("tests").onchange = renderColors;
renderColors();

const recovery = SK_DATA.splice.recovery;
const labels = ["Red circle", "Red square", "Red triangle", "Blue circle", "Blue square", "Blue triangle"];
const variants = ["Full state", "One builder", "From input"];
labels.forEach((label, i) => $("probeInput").add(new Option(label, String(i))));
$("recoveredTerms").textContent = "U = " + recovery.extractor + "\n\nProbe = " + recovery.probe;
function showCost() {
  const i = $("probeInput").selectedIndex;
  $("probeOutput").textContent = "Output · " + labels[Math.floor(i / 3)];
  $("probeCosts").innerHTML = recovery.costs.map((r, k) =>
    '<tr><th scope="row">' + variants[k] + '</th><td>' + r.leaves.toLocaleString("en-US") +
    "</td><td>" + r.steps[i] + "</td></tr>").join("");
}
$("probeInput").onchange = showCost;
showCost();
