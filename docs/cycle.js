"use strict";
const $ = id => document.getElementById(id);
const {profiles, costs, orders} = SK_DATA.right.cycle;
const lookup = word => profiles.find(profile => profile.words.includes(word));
const format = n => n.toLocaleString("en-US");
const presets = Array.from($("examples").querySelectorAll("button"));
let word = "10000000";

const nodes = Array.from(word, (_, i) => {
  const button = document.createElement("button");
  button.textContent = i;
  button.setAttribute("aria-label", "Mark position " + i);
  const angle = Math.PI * i / 4;
  button.style.left = (127 + 103 * Math.sin(angle)) + "px";
  button.style.top = (127 - 103 * Math.cos(angle)) + "px";
  button.onclick = () => {
    word = word.slice(0, i) + (word[i] === "0" ? "1" : "0") + word.slice(i + 1);
    render();
  };
  $("ring").append(button);
  return button;
});

function showClasses() {
  const k = Number($("reads").value);
  $("length").value = k;
  const groups = new Map();
  nodes.forEach((_, i) => {
    const prefix = (word + word).slice(i, i+k);
    if (!groups.has(prefix)) groups.set(prefix, []);
    groups.get(prefix).push(i);
  });
  $("classes").replaceChildren();
  for (const [prefix, starts] of groups) {
    const box = document.createElement("div");
    const pattern = document.createElement("b");
    pattern.textContent = prefix || "No reads";
    box.append(pattern, starts.join(", "));
    $("classes").append(box);
  }
}

function render() {
  const {period, maps, reads} = lookup(word);
  nodes.forEach((node, i) => node.setAttribute("aria-pressed", word[i] === "1"));
  presets.forEach(button => button.setAttribute("aria-pressed", button.dataset.word === word));
  $("word").textContent = word;
  $("functions").textContent = format(maps);
  $("period").textContent = "Period " + period + " · " + period + (period === 1 ? " distinct view" : " distinct views");
  $("depth").textContent = reads + (reads === 1 ? " read" : " reads") + " to distinguish these views";
  showClasses();
}

$("reads").oninput = showClasses;
presets.forEach(button => button.onclick = () => { word = button.dataset.word; render(); });
$("costs").innerHTML = costs.map(c => '<tr><th scope="row">' + c.word + "</th><td>" +
  lookup(c.word).reads + "</td><td>" + c.leaves + "</td><td>" +
  format(c.steps.reduce((a, b) => a+b, 0)) + "</td></tr>").join("");
render();

$("fixedWord").textContent = orders.word;
function showOrder(variant, active) {
  for (const button of $("orders").children) button.setAttribute("aria-pressed", button === active);
  $("levels").replaceChildren();
  variant.order.forEach((offset, level) => {
    const row = document.createElement("div");
    const nodes = document.createElement("span");
    const count = 2 ** level;
    for (let i = 0; i < count; i++) {
      const node = document.createElement("b");
      node.textContent = "+" + offset;
      nodes.append(node);
    }
    const label = document.createElement("small");
    label.textContent = count + " × " + orders.weights[offset] + " = " +
      count * orders.weights[offset] + " leaves";
    row.append(nodes, label);
    $("levels").append(row);
  });
  const fixed = document.createElement("small");
  fixed.textContent = "Final shifts add " + orders.fixed + " leaves in every order.";
  $("levels").append(fixed);
  $("totals").textContent = variant.size + " SK leaves · " + format(variant.steps) + " total steps";
}
for (const variant of orders.variants) {
  const button = document.createElement("button");
  button.textContent = variant.order.join(" → ");
  button.onclick = () => showOrder(variant, button);
  $("orders").append(button);
}
$("orders").firstElementChild.click();

const {scan} = SK_DATA.right.cycle;
$("scanTitle").textContent = "Show the program (" + scan.size + " SK leaves)";
$("scanCode").textContent = scan.program;
function choices(id, items, label, select) {
  const box = $(id);
  items.forEach((item, i) => {
    const button = document.createElement("button");
    button.textContent = label(item, i);
    button.onclick = () => {
      for (const other of box.children) other.setAttribute("aria-pressed", other === button);
      select(item);
    };
    box.append(button);
  });
  box.firstElementChild.click();
}

for (let i = 0; i < scan.examples[0].word.length; i++) $("start").add(new Option(i, i));
$("start").value = "1";
function journey(example) {
  const i = Number($("start").value);
  const n = example.word.length;
  const target = example.targets?.[i];
  const distance = target === undefined ? n : (target - i + n) % n;
  const path = Array.from({length: distance + 1}, (_, j) => (i + j) % n);
  $("route").textContent = path.join(" → ");
  if (target === undefined) {
    $("outcome").textContent = "Same recursive call after one lap";
    $("work").textContent = "Staged schedule · " + example.entry + " setup steps, then " +
      format(example.lap) + " steps per lap";
  } else {
    $("outcome").textContent = "First mark at position " + target;
    $("work").textContent = "Staged: " + format(example.staged[i]) +
      " steps · Leftmost outermost: " + format(example.leftmost[i]) + " steps";
  }
}
choices("patterns", scan.examples, e => e.word, e => {
  $("start").onchange = () => journey(e);
  journey(e);
});

const nameOf = i => "ABCD"[i];
$("sideA").textContent = scan.pair.left.map(nameOf).join(", ");
$("sideB").textContent = scan.pair.right.map(nameOf).join(", ");
choices("answers", scan.pair.outputs, (_, i) => "f(0) = f(1) = " + i, ([a, b]) => {
  $("conflict").innerHTML = "Input B must return <strong>" + nameOf(a) +
    "</strong> in the first encoding and <strong>" + nameOf(b) + "</strong> in the second.";
});

choices("countSets", SK_DATA.right.cycle.separation,
  c => c.readings.map(r => r.count).join(", "), c => {
    $("countMinimum").textContent = "Minimum · " + c.size + " states";
    $("countPath").textContent = Array.from({length: c.size + 1}, (_, i) => i % c.size).join(" → ");
    $("landings").replaceChildren();
    for (const r of c.readings) {
      const box = document.createElement("div");
      const state = document.createElement("b");
      state.textContent = "State " + r.state;
      const cost = document.createElement("small");
      cost.textContent = r.steps + " SK steps";
      box.append(r.count + " moves", state, cost);
      $("landings").append(box);
    }
    $("moveTitle").textContent = "Show the move · " + c.leaves + " SK leaves";
    $("moveTerm").textContent = c.term.toUpperCase();
  });
