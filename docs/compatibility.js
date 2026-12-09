"use strict";
const {names, counts, conflicts, reflection} = SK_DATA.swap.bundles;
const {tested, matches, witness: [x, y, u, v]} = SK_DATA.swap.fiveLaws;
const points = ["red circle", "red square", "blue circle", "blue square"];
const equations = ["f(f(x)) = f(x)", "f(f(x)) = x", "f(x) = f(y) ⇒ x = y",
  "f(x ⋆ y) = f(x) ⋆ f(y)", "f(x ⋆ y) = f(y) ⋆ f(x)"];
const options = document.getElementById("options");
options.innerHTML = names.map((name, i) =>
  '<label><input type="checkbox" value="' + (1 << i) + '" checked> ' + name +
  '<span class="equation">' + equations[i] + '</span></label>').join("");
document.getElementById("witness").innerHTML = matches + ' of ' + tested + ' maps qualify for all five.<br>' +
  points[x] + ' ⋆ ' + points[y] + ' = ' + points[u] + '<br>' +
  points[y] + ' ⋆ ' + points[x] + ' = ' + points[v];

function update() {
  const mask = [...options.querySelectorAll("input:checked")].reduce((m, box) => m | Number(box.value), 0);
  const count = counts[mask];
  const bad = conflicts.filter(c => (mask & c) === c);
  const phrase = c => names.filter((_, i) => c & (1 << i)).join(" + ");
  let result = '<strong>' + count + ' of ' + counts[0] + ' maps ' +
    (count === 1 ? 'qualifies.' : 'qualify.') + '</strong> ';
  if (bad.length) {
    result += (bad.length === 1 ? 'One minimal conflict' : bad.length + ' minimal conflicts') +
      '<ul>' + bad.map(c => '<li>' + phrase(c) + '</li>').join('') + '</ul>';
  } else {
    result += (reflection & mask) === mask ? 'Reflection is among them.' : 'Reflection is excluded.';
  }
  document.getElementById("bundleResult").innerHTML = result;
}
options.onchange = update;
update();
