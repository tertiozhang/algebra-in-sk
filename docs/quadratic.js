"use strict";
const $ = id => document.getElementById(id);
const {words, tables, terms, sizes} = SK_DATA.reader.quadratic;
const rings = [
  ["Gaussian integers", "a", "−1"],
  ["Split ring", "A", "1"],
  ["Dual numbers over ℤ", "", "0"],
  ["Golden ratio ring ℤ[φ]", "AB", "1 + t"]
];
const cases = [["AB", "Ab"], ["B", "B"], ["aA", "AB"]];
const show = s => s || "ε";

function format(word) {
  let x = 0, y = 0;
  for (const c of word) {
    if (c === "A") x++;
    if (c === "a") x--;
    if (c === "B") y++;
    if (c === "b") y--;
  }
  const real = String(x).replace("-", "−");
  if (!y) return real;
  const term = (Math.abs(y) === 1 ? "" : Math.abs(y)) + "t";
  if (!x) return (y < 0 ? "−" : "") + term;
  return real + (y < 0 ? " − " : " + ") + term;
}

function render() {
  const i = $("u").selectedIndex, j = $("v").selectedIndex;
  const u = words[i], v = words[j];
  $("expression").textContent = "(" + format(u) + ") × (" + format(v) + ")";
  $("products").replaceChildren();
  for (const [name, r, square] of rings) {
    const word = tables[r][i].split(",")[j];
    const panel = document.createElement("section");
    panel.innerHTML = "<h2>" + name + "</h2><span>t² = " + square + "</span><strong>" +
      format(word) + "</strong><code>" + show(word) + "</code>";
    $("products").append(panel);
  }
  const index = cases.findIndex(([a, b]) => u === a && v === b);
  Array.from($("examples").children).forEach((button, k) => button.setAttribute("aria-pressed", k === index));
  $("how").innerHTML = [
    "This product is <strong>1 − t²</strong>. In the split ring it vanishes even though both factors are nonzero.",
    "In the dual ring, <strong>t is nonzero but t² is zero</strong>. In the other three rings its square survives.",
    "The word <strong>abAB</strong> has no adjacent inverse pair. Its two coordinates still vanish. This is where order matters."
  ][index] || "Compare the four values. Only the product of the two t coefficients depends on the square rule.";
}

for (const id of ["u", "v"]) {
  for (const word of words) $(id).add(new Option(show(word) + " (" + format(word) + ")", word));
  $(id).onchange = render;
}
Array.from($("examples").children).forEach((button, k) => {
  button.onclick = () => {
    [$("u").value, $("v").value] = cases[k];
    render();
  };
});
function displayTerms(id, terms, sizes) {
  for (const [name, term] of Object.entries(terms)) {
    const pre = document.createElement("pre");
    pre.textContent = name + " · " + sizes[name] + " leaves\n" + term;
    $(id).append(pre);
  }
}
displayTerms("terms", terms, sizes);
$("examples").firstElementChild.click();

const free = SK_DATA.reader.freeProducts;
displayTerms("freeTerms", free.terms, free.sizes);
for (const accepted of [true, false]) {
  const group = document.createElement("optgroup");
  group.label = accepted ? "Associative rules" : "Archive · counterexamples";
  for (const row of free.rows) {
    if (row.accepted === accepted) group.append(new Option(show(row.rule), row.rule));
  }
  $("rule").append(group);
}

function renderProbes() {
  const row = free.rows.find(r => r.rule === $("rule").value);
  const names = ["AA", "AB"];
  const bad = row.probes.findIndex(([, , l, r]) => l !== r);
  $("verdict").textContent = row.accepted
    ? "Associative for all words by the two-test proof."
    : "Archive · Rejected because the two results differ at w = " + names[bad] + ".";
  $("witnesses").replaceChildren();
  row.probes.forEach(([left, right, l, r], index) => {
    const line = document.createElement("div");
    const title = document.createElement("b");
    title.textContent = "w = " + names[index] + (l === r ? " · Equal" : " · Different");
    line.append(title);
    for (const [label, raw, reduced] of [["(B × B) × w", left, l], ["B × (B × w)", right, r]]) {
      const output = document.createElement("code");
      const caption = document.createElement("small");
      caption.textContent = label;
      output.append(caption, show(raw) + (raw === reduced ? "" : " → " + show(reduced)));
      line.append(output);
    }
    $("witnesses").append(line);
  });
}
$("rule").onchange = renderProbes;
$("rule").value = "b";
renderProbes();
