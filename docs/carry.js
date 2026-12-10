"use strict";
const $ = id => document.getElementById(id);
const data = SK_DATA.right.cycle.carry;
const pair = i => Math.floor(i / 3) + String(i % 3);
const points = Array.from({length: 9}, (_, i) => i);
const presets = Array.from(document.querySelectorAll("[data-rule]"));
let current;
let selected = 9 * 6 + 3;

const controls = [0, 1, 2].map(i => {
  const label = document.createElement("label");
  const menu = document.createElement("select");
  label.append("Leaving " + i, menu);
  for (const j of [0, 1, 2]) menu.add(new Option("+" + j, j));
  menu.onchange = () => show(controls.map(el => el.value).join(""));
  $("shifts").append(label);
  return menu;
});

function heading(row, text, scope) {
  const th = document.createElement("th");
  th.scope = scope;
  th.textContent = text;
  row.append(th);
  return th;
}
const head = $("labels").insertRow();
heading(head, "+", "col");
const columns = points.map(i => heading(head, pair(i), "col"));
const rows = [];
const cells = [];
for (const i of points) {
  const row = $("entries").insertRow();
  rows.push(heading(row, pair(i), "row"));
  for (const j of points) {
    const button = document.createElement("button");
    button.onclick = () => select(i * 9 + j);
    row.insertCell().append(button);
    cells.push(button);
  }
}

function select(index) {
  selected = index;
  const left = Math.floor(index / 9);
  const right = index % 9;
  columns.forEach((cell, j) => cell.classList.toggle("active", j === right));
  rows.forEach((cell, i) => cell.classList.toggle("active", i === left));
  cells.forEach((el, i) => el.setAttribute("aria-pressed", i === index));
  $("sum").textContent = pair(left) + " + " + pair(right) + " = " + cells[index].textContent;
}

function show(signal) {
  const next = data.shifts.find(row => row.signal === signal);
  const table = data.tables[next.key];
  const previous = current && data.tables[current.key];
  if (!previous || current.signal === signal) {
    $("comparison").textContent = "Try “Add 1 to all shifts” and watch the route and the addition table.";
  } else {
    const changed = [...table].filter((v, i) => v !== previous[i]).length;
    $("comparison").textContent = current.signal + " → " + signal + " · " +
      (changed ? changed + " of 81 sums changed." : "The move changed. All 81 sums stayed the same.");
  }
  current = next;
  controls.forEach((el, i) => { el.value = signal[i]; });
  presets.forEach(el => el.setAttribute("aria-pressed", el.dataset.rule === signal));
  $("route").replaceChildren();
  for (const p of next.orbit) {
    const item = document.createElement("span");
    item.textContent = pair(p) + " → ";
    $("route").append(item);
  }
  $("route").append("00");
  const kind = next.orbit.length === 9 ? "C₉" : "C₃ × C₃";
  $("structure").textContent = kind + " · " + next.orbit.length + " positions on this route";
  const twice = Number(table[9 * 3 + 3]);
  $("test").textContent = "10 + 10 + 10 = " + pair(Number(table[9 * 3 + twice]));
  $("probeMoves").textContent = [1, 4, 7].map(i => pair(i) + " → " + pair(next.probe[i])).join("   ");
  const count = new Set(next.probe).size;
  const idempotent = next.probe.every(x => next.probe[x] === x);
  $("probeKind").textContent = count === 9 ? "Reversible" :
    (idempotent ? "Irreversible · idempotent" : "Irreversible");
  $("probeCount").textContent = count + " distinct outputs from 9 inputs";
  cells.forEach((el, i) => {
    el.textContent = pair(Number(table[i]));
    el.setAttribute("aria-label", pair(Math.floor(i / 9)) + " plus " + pair(i % 9) + " equals " + el.textContent);
  });
  select(selected);
  $("move").textContent = next.term;
  $("sizes").textContent = "G U takes " + next.setup + " innermost reductions to produce a normal form with " +
    next.leaves.toLocaleString("en-US") + " SK leaves.";
}

presets.forEach(el => { el.onclick = () => show(el.dataset.rule); });
$("offset").onclick = () => show(controls.map(el => (Number(el.value) + 1) % 3).join(""));
$("maker").textContent = data.make;
$("tripler").textContent = data.triple;
$("argument").textContent = data.argument;
$("extension").textContent = data.extend;
show("001");
