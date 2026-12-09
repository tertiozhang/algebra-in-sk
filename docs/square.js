"use strict";
const {actions, table, inverse, programs, multiply, invert} = SK_DATA.swap.group;
const names = ["e", "ρ", "ρ²", "ρ³", "σ", "σρ", "σρ²", "σρ³"];
const $ = id => document.getElementById(id);
const versions = ["Original C", "Shorter term", "Shorter term after reduction"];
const rows = SK_DATA.swap.group.iterators;
$("iterators").innerHTML = '<thead><tr><th scope="col">Program</th><th scope="col">Leaves</th><th scope="col">Steps</th></tr></thead><tbody>' +
  rows.map((r, i) => '<tr><th scope="row">' + versions[i] + '</th><td>' + r.leaves +
    '</td><td>' + r.steps.toLocaleString("en-US") + '</td></tr>').join("") + '</tbody>';
$("expressions").textContent = rows.map((r, i) => versions[i] + "\n" + r.term).join("\n\n");
let row = 4, col = 1;
$("cayley").innerHTML = '<thead><tr><th>∘</th>' +
  names.map(n => '<th scope="col">' + n + '</th>').join("") + '</tr></thead><tbody>' +
  table.map((values, i) => '<tr><th scope="row">' + names[i] + '</th>' +
    values.map((k, j) => '<td><button data-row="' + i + '" data-col="' + j + '" aria-label="' +
      names[i] + ' after ' + names[j] + ' gives ' + names[k] + '">' + names[k] + '</button></td>').join("") +
    '</tr>').join("") + '</tbody>';

function frame(action, caption) {
  // A corner moves to its image. Read the tile at each destination.
  const tiles = action.map((_, i) => action.indexOf(i));
  return '<div><div class="tiles">' + tiles.map(x => '<span class="tile t' + x + '">' + (x+1) +
    '</span>').join("") + '</div>' + caption + '</div>';
}

function render() {
  const k = table[row][col], f = names[row], g = names[col];
  $("product").textContent = f + " ∘ " + g + " = " + names[k];
  $("moves").innerHTML = frame(actions[0], "Start") + " → " + frame(actions[col], "Apply " + g) +
    " → " + frame(actions[k], "Apply " + f);
  $("inverse").textContent = "Inverse of " + f + " = " + names[inverse[row]];
  $("terms").textContent = "B = " + multiply + "\nC = " + invert +
    "\n\nf = " + f + " = " + programs[row] + "\ng = " + g + " = " + programs[col] +
    "\n\nB f g acts as " + names[k] + "\nC f acts as " + names[inverse[row]];
  $("cayley").querySelectorAll("button").forEach(b =>
    b.setAttribute("aria-pressed", Number(b.dataset.row) === row && Number(b.dataset.col) === col));
}
$("cayley").onclick = event => {
  const cell = event.target.closest("button");
  if (!cell) return;
  row = Number(cell.dataset.row);
  col = Number(cell.dataset.col);
  render();
};
$("exchange").onclick = () => { [row, col] = [col, row]; render(); };
$("undo").onclick = () => { col = inverse[row]; render(); };
render();

const extension = SK_DATA.swap.group.extensions;
const symbols = ["I", "U", "V", "P", "Q", "R"];
$("extensionTerms").textContent = "E = " + extension.term + "\n\n" +
  extension.elements.map((t, i) => symbols[i] + " = " + t).join("\n\n");
function compareSets() {
  const unary = $("arity").value === "1";
  const call = unary ? "E x" : "E x y";
  $("projection").innerHTML = "<thead><tr><th>A · " + call + "</th><th>B · " + call + "</th></tr></thead><tbody>" +
    extension.maps[0].map((_, i) => "<tr>" + extension.maps.map((map, j) => {
      const x = symbols[i === 4 ? 4 + j : i];
      const text = unary ? "E " + x + " → " + symbols[map[i]] : "E " + x + " y → y";
      return "<td>" + (i === 4 ? "<strong>" + text + "</strong>" : text) + "</td>";
    }).join("") + "</tr>").join("") + "</tbody>";
  $("comparison").textContent = unary ? extension.maps.map((m, j) =>
    (j ? "B" : "A") + " has " + new Set(m).size + " outputs").join(" · ") :
    "Both sets have the same right projection for every y.";
}
$("arity").onchange = compareSets;
compareSets();

const states = SK_DATA.swap.group.states;
let current = 0, selected;
const choices = states.table.map((_, i) => {
  const label = document.createElement("label");
  label.textContent = i + " → ";
  const select = document.createElement("select");
  select.setAttribute("aria-label", "Successor of " + i);
  states.table.forEach((_, j) => select.add(new Option(String(j), String(j))));
  select.selectedIndex = (i + 1) % states.table.length;
  select.onchange = chooseMap;
  label.append(select);
  $("successors").append(label);
  return select;
});

function renderState() {
  $("stateStep").textContent = "One input · E " + current + " → " + selected.action[current];
  $("binaryStep").textContent = states.table[current].map((out, j) =>
    "E " + current + " " + j + " → " + out).join("  ·  ");
}
function chooseMap() {
  selected = states.examples.find(m => m.action.every((target, i) => target === choices[i].selectedIndex));
  $("stateTerms").textContent = "Chosen rule\nH = " + selected.transition +
    "\n\nFixed programs\nE = " + states.operator + "\nR = " + states.reader + "\nW = " + states.builder;
  current = 0;
  renderState();
}
$("advance").onclick = () => { current = selected.action[current]; renderState(); };
$("restart").onclick = () => { current = 0; renderState(); };
chooseMap();

const addition = SK_DATA.swap.group.addition;
const permutation = $("permutation");
function showAddition() {
  const {action, native} = addition[Number(permutation.value)];
  $("additionRows").innerHTML = action.map((target, x) =>
    '<tr><th scope="row">' + x + "</th><td>" + target + "</td><td>" +
    native[x].join(" · ") + "</td><td>" + native[target].join(" · ") + "</td></tr>"
  ).join("");
  const x = Math.max(0, action.findIndex((y, i) => i !== y));
  $("rowExample").textContent = "E " + x + " 0 uses row " + action[x] +
    " of x y and returns " + native[action[x]][0] + ".";
}
function filterAddition() {
  const level = $("requirements").value;
  const previous = permutation.value;
  permutation.replaceChildren();
  addition.forEach((item, i) => {
    if (level !== "base" && !item.associative) return;
    if (level === "unit" && item.identity !== 0) return;
    permutation.add(new Option(item.action.join(", "), String(i)));
  });
  const count = permutation.length;
  permutation.value = previous;
  if (permutation.selectedIndex < 0) permutation.selectedIndex = count > 1 ? 1 : 0;
  $("remaining").textContent = count + " of 27 maps";
  showAddition();
}
$("requirements").onchange = filterAddition;
permutation.onchange = showAddition;
filterAddition();
