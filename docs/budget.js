"use strict";
const $ = id => document.getElementById(id);
const words = SK_DATA.reader.probeGrid.words;
const {tests, plans, terms} = SK_DATA.reader.fourCopies;
const buttons = document.querySelectorAll(".groupcontrols button");
let limit = "4";

function label(name) {
  if (name[0] === "h") return "Columns 0 or 1 in row " + name[1];
  const axis = name[0] === "r" ? "Row" : "Column";
  return name.length === 2 ? axis + " " + name[1] : axis + "s " + name[1] + " or " + name[2];
}

function line(tag, value) {
  const el = document.createElement(tag);
  el.textContent = value;
  return el;
}

function render() {
  const i = Number($("word").value);
  buttons.forEach(b => b.setAttribute("aria-pressed", b.value === limit));
  for (const [kind, plan] of Object.entries(plans[limit])) {
    let remaining = words.map((_, k) => k);
    let total = 0;
    const rows = plan.paths[i].map(name => {
      const {pattern, yes} = tests[name];
      const accepted = yes.includes(i);
      remaining = remaining.filter(k => yes.includes(k) === accepted);
      const count = pattern.match(/[xX]/g).length;
      total += count;
      const row = document.createElement("div");
      row.className = "ask";
      row.append(label(name) + "? ", line("b", accepted ? "Yes" : "No"),
        line("code", "J(" + pattern + ")"),
        line("small", count + (count === 1 ? " use" : " uses") + " · " + remaining.length + " left"));
      return row;
    });
    $(kind).replaceChildren(line("strong", plan.worst + " uses at worst"),
      line("small", "Here " + total + " uses · " + plan.steps[i].toLocaleString("en-US") + " SK steps"), ...rows);
  }
}

words.forEach((word, i) => $("word").add(new Option(word + " (" + Math.floor(i/4) + ", " + i%4 + ")", i)));
$("word").value = "15";
$("word").onchange = render;
buttons.forEach(b => b.onclick = () => { limit = b.value; render(); });
for (const [name, term] of Object.entries(terms)) {
  $("terms").append(line("h3", label(name)), line("pre", term));
}
render();
