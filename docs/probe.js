"use strict";
const $ = id => document.getElementById(id);
const {words, costs, terms, sizes} = SK_DATA.reader.assocProbe;
const show = s => s || "ε";
const cases = [["A", "ABb"], ["AB", "BA"], ["A", "AB"]];

function render() {
  const u = $("u").value, v = $("v").value;
  const [d, q, ...counts] = costs[$("u").selectedIndex].split(",")[$("v").selectedIndex].split("/");
  const same = q === "A";
  $("diff").textContent = show(d);
  $("query").textContent = show(q);
  $("answer").textContent = same ? "Yes · K" : "No · S K";
  $("equal").textContent = show(u) + (same ? " = " : " ≠ ") + show(v);
  document.querySelectorAll(".cost").forEach((row, i) => {
    row.querySelector("b").textContent = counts[i];
    row.querySelector("i").style.width = (100 * counts[i] / Math.max(...counts)) + "%";
  });
  const second = d === "A" || /^[Bb]*$/.test(d);
  $("note").textContent = (second
    ? "The first adaptive question accepts " + show(d) + ", so the program also tests Ad."
    : "The first adaptive question rejects " + show(d) + ", so the program stops early.") +
    " Values of d and ddA are shown after cancellation.";
  Array.from($("examples").children).forEach((button, i) => {
    button.setAttribute("aria-pressed", cases[i][0] === u && cases[i][1] === v);
  });
}

for (const id of ["u", "v"]) {
  for (const s of words) $(id).add(new Option(show(s), s));
  $(id).onchange = render;
}
Array.from($("examples").children).forEach((button, i) => {
  button.onclick = () => {
    [$("u").value, $("v").value] = cases[i];
    render();
  };
});
for (const [name, term] of Object.entries(terms)) {
  const pre = document.createElement("pre");
  pre.textContent = name + " · " + sizes[name] + " leaves\n" + term;
  $("terms").append(pre);
}
$("examples").firstElementChild.click();
