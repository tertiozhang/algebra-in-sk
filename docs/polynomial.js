"use strict";
const $ = id => document.getElementById(id);
const {samples, leaves, terms} = SK_DATA.reader.wordPolynomials;
const tiles = [];
let mode = 1;
let selected = samples.findIndex(s => s.t === -1 && s.j === 1);

function label(value) {
  const span = document.createElement("span");
  span.textContent = value;
  $("plot").append(span);
}

label("j↑");
for (let t = -2; t <= 2; t++) label(t);
samples.forEach(({t, j}, n) => {
  if (t === -2) label(j);
  const tile = document.createElement("button");
  tile.onclick = () => { selected = n; render(); };
  tiles.push(tile);
  $("plot").append(tile);
});
label("");
for (let t = -2; t <= 2; t++) label(t === 2 ? "t →" : "");

function render() {
  $("line").setAttribute("aria-pressed", mode === 0);
  $("curve").setAttribute("aria-pressed", mode === 1);
  tiles.forEach((tile, n) => {
    const {t, j, cases} = samples[n];
    const pass = cases[mode].yes;
    tile.textContent = pass ? "✓" : "·";
    tile.classList.toggle("yes", pass);
    tile.setAttribute("aria-pressed", n === selected);
    tile.setAttribute("aria-label", "t = " + t + ", j = " + j + (pass ? ", yes" : ", no"));
  });
  const {t, j, x, cases} = samples[selected];
  const {target, reduced, yes, steps} = cases[mode];
  $("coordinates").textContent = "t = " + t + "   ·   j = " + j;
  $("input").textContent = "x = " + x;
  $("alphabet").textContent = mode ? "First run gives the next letter B^(" + t + ")" : "Fixed letter B²";
  $("exponent").textContent = (mode ? "m = t² = " : "m = 2t = ") + target;
  $("rule").textContent = "x B⁻ᵐ a → " + (reduced || "ε");
  $("answer").textContent = "J = " + (yes ? "Yes" : "No");
  $("stats").textContent = leaves[mode].toLocaleString("en-US") + " SK leaves · " + steps.toLocaleString("en-US") + " steps";
  $("term").textContent = terms[mode];
}

$("line").onclick = () => { mode = 0; render(); };
$("curve").onclick = () => { mode = 1; render(); };
render();
