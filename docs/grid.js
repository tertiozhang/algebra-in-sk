"use strict";
const $ = id => document.getElementById(id);
const {words, answers, table, terms, sizes} = SK_DATA.reader.probeGrid;
const ids = words.map((_, i) => i);
let path = [], pos = 0;

function cells(id, style) {
  $(id).replaceChildren(...words.map((s, i) => {
    const el = document.createElement("span");
    el.textContent = s;
    el.className = style(i);
    return el;
  }));
}

function splice() {
  const x = $("x").selectedIndex, y = $("y").selectedIndex;
  const z = table[x][y];
  cells("splice", i => i === z ? "hit" : (i >> 2) === (x >> 2) ? "row" : i % 4 === y % 4 ? "column" : "");
  $("output").textContent = words[x] + " ⋆ " + words[y] + " = " + words[z];
}

function plan() {
  const x = $("x").selectedIndex;
  let remaining = ids;
  path = [{remaining, text: "No answers yet"}];
  function ask(index) {
    const {p, q, yes} = answers[index];
    const accepted = yes.includes(x);
    remaining = remaining.filter(i => yes.includes(i) === accepted);
    const text = "J(" + [p, "x", q].filter(Boolean).join(" ") + ") = " + (accepted ? "yes" : "no");
    path.push({remaining, text});
    return accepted;
  }
  if ($("mode").value === "fixed") {
    for (let i = 0; i < 15; i++) ask(8 + i);
  } else if ($("mode").value === "both") {
    for (const i of [0, 1, 2, 4, 5, 6]) ask(i);
  } else {
    let row = 0;
    while (row < 3 && !ask(row)) row++;
    for (let j = 0; j < 3; j++) if (ask(8 + row * 4 + j)) break;
  }
  render(0);
}

function render(k) {
  pos = k;
  const {remaining, text} = path[k];
  $("probe").textContent = text;
  cells("remain", i => !remaining.includes(i) ? "out" : remaining.length === 1 ? "hit" : "");
  $("position").textContent = "Step " + k + " of " + (path.length - 1) + " · " +
    (remaining.length === 1 ? "x = " + words[remaining[0]] : remaining.length + " candidates");
  $("back").disabled = $("reset").disabled = k === 0;
  $("next").disabled = $("last").disabled = k === path.length - 1;
}

for (const id of ["x", "y"]) {
  for (const w of words) $(id).add(new Option(w, w));
}
$("x").selectedIndex = 6;
$("y").selectedIndex = 11;
$("x").onchange = () => { splice(); plan(); };
$("y").onchange = splice;
$("mode").onchange = plan;
$("reset").onclick = () => render(0);
$("back").onclick = () => render(pos - 1);
$("next").onclick = () => render(pos + 1);
$("last").onclick = () => render(path.length - 1);
for (const [name, term] of Object.entries(terms)) {
  const pre = document.createElement("pre");
  pre.textContent = name + " · " + sizes[name] + " leaves\n" + term;
  $("terms").append(pre);
}
splice();
plan();
