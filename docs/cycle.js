"use strict";
const $ = id => document.getElementById(id);
const {profiles, costs} = SK_DATA.right.cycle;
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
