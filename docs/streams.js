"use strict";
const $ = id => document.getElementById(id);
const data = SK_DATA.reader.streams;
const names = ["M₂", "M₄", "W(K)", "W(I)"];
const count = n => n.toLocaleString("en-US");
let wrapped = false, probe = false;

function render() {
  const i = Number($("position").value);
  $("position").disabled = probe;
  $("number").value = i;
  const first = Math.min(10, Math.max(0, i - 3));
  $("tape").replaceChildren();
  for (let j = first; j < first + 7; j++) {
    const slot = document.createElement("span");
    if (!probe && i === j) slot.className = "selected";
    slot.innerHTML = j + "<b>" + (j % 2 ? "I" : "K") + "</b>";
    $("tape").append(slot);
  }
  $("results").replaceChildren();
  $("terms").replaceChildren();
  for (let side = 0; side < 2; side++) {
    const id = (wrapped ? 2 : 0) + side;
    const name = names[id] + " · " + data.sizes[id] + " leaves";
    let value = i % 2 ? "I" : "K";
    let steps = data.samples[i][id] + " steps";
    if (probe) {
      value = wrapped ? ["K", "I"][side] : "No normal form";
      steps = wrapped ? data.probes[side] + " steps" : "S K (tail)";
    }
    const card = document.createElement("div");
    card.innerHTML = "<span>" + name + "</span><strong>" + value + "</strong><small>" + steps + "</small>";
    $("results").append(card);
    const pre = document.createElement("pre");
    pre.textContent = name + "\n" + data.terms[id];
    $("terms").append(pre);
  }
  $("explanation").textContent = probe
    ? (wrapped ? "S retrieves the hidden value in 14 steps. Both programs still give the same answer at every sequence position."
               : "Applying either stream to S leaves S K applied to an infinite tail. The tail cannot normalize and the outer S needs one more argument.")
    : (wrapped ? "At every position these programs agree. Select “Apply to S” to see what the head and tail operations cannot reveal."
               : "M₂ unfolds two entries at a time, M₄ unfolds four. Their answers agree at every position, although the number of steps can differ.");
}

function bind(id, choose) {
  const buttons = Array.from($(id).children);
  buttons.forEach((b, i) => {
    b.setAttribute("aria-pressed", i === 0);
    b.onclick = () => {
      buttons.forEach(other => other.setAttribute("aria-pressed", other === b));
      choose(i === 1);
      render();
    };
  });
}
bind("pair", v => { wrapped = v; });
bind("test", v => { probe = v; });
$("position").oninput = render;
$("search").textContent = "Of " + count(data.total) + " SK normal forms with at most nine leaves, the search completed " +
  count(data.complete) + " candidates after checking unfinished terms. A separate exhaustive check agreed. " +
  data.certified + " unresolved cases were excluded by proving that no reduction on the S test could reach its target. These are both shortest selectors among closed normal forms.";
$("gates").textContent = data.gates.join("\n");
render();
