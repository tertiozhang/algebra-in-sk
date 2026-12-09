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
