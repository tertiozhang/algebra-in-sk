"use strict";
const $ = id => document.getElementById(id);
const {words, table, terms, sizes} = SK_DATA.reader.integers;
const show = s => s || "ε";
const offset = s => Array.from(s).reduce((n, c) => n + (c === "P" ? 1 : -1), 0);
const number = z => String(z).replace("-", "−");
const signed = z => z < 0 ? "(" + number(z) + ")" : String(z);
const repr = z => (z < 0 ? "D" : "P").repeat(Math.abs(z));
let op = "mul";

function bind(id, select) {
  const buttons = Array.from($(id).children);
  buttons.forEach((button, i) => {
    button.onclick = () => {
      buttons.forEach(b => b.setAttribute("aria-pressed", b === button));
      select(i, button);
    };
  });
  return buttons;
}

function compare(reverse) {
  const panel = $("comparison");
  panel.replaceChildren();
  let tape = [0, 1, 2, 3, 4, 5];
  function row(label) {
    const line = document.createElement("div");
    line.className = "line";
    line.innerHTML = "<b>" + label + "</b>" + tape.slice(0, 5).map(n => n === -1
      ? '<span class="new">K</span>' : "<span>X<sub>" + n + "</sub></span>").join("") + "…";
    panel.append(line);
  }
  row("Input");
  for (const c of reverse ? "DP" : "PD") {
    if (c === "P") tape.unshift(-1);
    else tape.shift();
    row(c === "P" ? "Push" : "Drop");
  }
  const note = document.createElement("strong");
  note.textContent = reverse ? "Only position 0 changed. Net shift 0." : "Every entry is restored. Net shift 0.";
  panel.append(note);
}

function render() {
  const i = $("u").selectedIndex, j = $("v").selectedIndex;
  const a = words[i], b = words[j], x = offset(a), y = offset(b);
  $("v").disabled = op === "neg";
  const result = op === "neg" ? table[i].neg : table[i][op].split(",")[j];
  const z = offset(result);
  const expr = op === "neg" ? "−" + signed(x) : number(x) + (op === "mul" ? " × " : " + ") + signed(y);
  $("equation").textContent = expr + " = " + number(z);
  let action = result;
  while (action.includes("DP")) action = action.replaceAll("DP", "");
  for (const [id, name, word] of [["raw", "SK output word", result], ["exact", "Exact action", action],
                                ["integer", "Integer representative", repr(z)]]) {
    $(id).innerHTML = name + " <b>" + show(word) + "</b>";
  }
  const flip = table[j].neg;
  $("method").textContent = {
    neg: "Exchange P and D throughout " + show(a) + ". This reverses the sign of its shift.",
    add: "Concatenate " + show(a) + " and " + show(b) + ". The right word acts first.",
    mul: "In " + show(a) + ", replace every P with " + show(b) + " and every D with its direction swap " + show(flip) + "."
  }[op];
}

for (const id of ["u", "v"]) {
  for (const word of words) $(id).add(new Option(show(word) + " (" + number(offset(word)) + ")", word));
  $(id).onchange = render;
}
$("u").value = "PP";
$("v").value = "DDD";
bind("directions", compare)[0].click();
bind("ops", (_, button) => { op = button.dataset.op; render(); })[2].click();
for (const [name, term] of Object.entries(terms)) {
  const pre = document.createElement("pre");
  pre.textContent = name + " · " + sizes[name] + " leaves\n" + term;
  $("terms").append(pre);
}
