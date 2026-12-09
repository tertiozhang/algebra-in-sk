"use strict";
// Grid indices use row-major order. The group uses the abstract names e and a.
const catalog = [
  ["Changing the axioms", [
    ["group", "C₂", "Cyclic group", "The inverse operator G is itself a group element in A and B. Switch between them to see it change from identity to generator. C uses a different pair with the same multiplication table.", "e ⋆ x = x ⋆ e = x,   a ⋆ a = e", "joint_groups", 1, 1],
    ["idem", "∨", "Semilattice", "Keep the same elements and identity. Replace the inverse axiom with idempotence. The search finds a new operation where a combined with itself gives a. It also turns out to be commutative.", "e ⋆ x = x ⋆ e = x,   a ⋆ a = a", "require_idempotence", 1, 1]
  ]],
  ["Changing the carrier", [
    ["carrier", "F", "One term, two laws", "Keep F and e fixed. On {e, a} the operation forms a group. On {e, z} it forms a semilattice. Try mixing a and z, then reverse the inputs.", "F x y →* x K y x", "carrier_change", 1, 2],
    ["zero", "H", "Group with zero", "Keep all three elements. Changing just a ⋆ z from a to z makes the whole table associative. The original group sits inside a monoid with an absorbing zero.", "a ⋆ a = e,   x ⋆ z = z ⋆ x = z", "adjoin_zero", 1, 2],
    ["reader", "D", "Beyond the table", "H and J multiply the same three elements. Choose a stored value below. The external reader D retrieves it from both programs. What happens when each program reads itself?", "D F →* F d e", "internal_observation", 1, 1],
    ["partial", "L", "Partial application", "Each program Hₓ implements the same multiplication table and carries a value x. Give Hᵧ just one input, a. Pass that unfinished call to Hₓ. Which value comes back?", "x ⋆ y = Hₓ e (Hᵧ a)", "partial_reader", 1, 2]
  ]],
  ["Selection & pairing", [
    ["left", "K", "Left projection", "Return the first input. Changing the second input has no effect.", "K x y = x", "first_last", 0, 3],
    ["right", "SK", "Right projection", "Return the second input. The first input is discarded.", "S K x y = y", "first_last", 0, 3],
    ["splice", "⋆", "Rectangular band", "Take the color from the left and the shape from the right. The result can differ from both inputs.", "(a, b) ⋆ (c, d) = (a, d)", "first_last", 0, 3]
  ]],
  ["Symmetries", [
    ["swap", "σ", "Reflection", "Exchange the two coordinates. On a square grid this reflects each point across the main diagonal.", "σ(a, b) = (b, a)", "square", 1],
    ["rotate", "ρ", "Quarter turn", "Rotate the grid a quarter turn clockwise. Repeat four times to return to the starting point.", "ρ(a, b) = (b, 1 − a)", "square", 0]
  ]],
  ["Information loss", [
    ["erase", "Z", "Reset", "Make every object red while keeping its shape. Blue and red versions of a shape become indistinguishable.", "Z(a, b) = (0, b)", "folds", 3],
    ["merge", "E", "Partial merge", "Change red to blue. Gold stays distinct. With three colors, a merge preserves a distinction that a reset loses.", "E(a, b) = (u(a), b)", "merge_cost", 2],
    ["copy", "D", "Diagonal map", "Copy the color index into both coordinates. Red becomes a red circle and blue becomes a blue square.", "D(a, b) = (a, a)", "duplicate", 2]
  ]],
  ["Conditional maps", [
    ["flip", "R", "Local swap", "Switch circles and squares only in the blue row. Both red objects stay fixed.", "R(a, b) = (a, a ⊕ b)", "local_gates", 2],
    ["reset", "M", "Point merge", "Turn the blue square into a blue circle. All three other points stay fixed.", "M(a, b) = (a, ¬a ∧ b)", "local_gates", 3],
    ["half", "H", "Half adder", "Read the two coordinates as truth values. The output color records AND and the output shape records XOR.", "H(a, b) = (a ∧ b, a ⊕ b)", "final_join", 3]
  ]]
];
const ops = new Map(catalog.flatMap(([, items]) => items.map(item => [item[0], item])));
const $ = name => document.getElementById(name);
const colors = ["red", "blue", "gold"], shapes = ["circle", "square", "triangle"];
const arrow = '<svg class="to" viewBox="0 0 56 22" aria-hidden="true"><path d="M2 11h50m-10-9 10 9-10 9" stroke="currentColor" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>';
let op, data, inputs, points, tab = "laws", laws;
const color = i => colors[Math.floor(i / data.n)];
const shape = i => shapes[i % data.n];
const label = i => op[0] === "partial" ? "element " + "eaz"[i] :
  data.elements ? ["identity", "element a", "element z"][i] :
  data.models ? ["identity", op[0] === "idem" ? "absorber" : "generator"][i] : color(i) + " " + shape(i);
const nameOf = i => label(i)[0].toUpperCase() + label(i).slice(1);
const icon = i => data.models || data.elements ? '<i aria-hidden="true" class="element">' + "eaz"[i] + '</i>' :
  '<span aria-hidden="true" class="shape ' + label(i) + '"></span>';
const pair = i => "(" + Math.floor(i / data.n) + ", " + (i % data.n) + ")";
const binary = () => data.arity === 2;
const index = (a, b) => binary() ? a * points.length + b : a;
const act = (a, b) => data.action[index(a, b)];
const join = (a, b) => a - a % data.n + b % data.n;
const directory = catalog.map(([group, rows]) =>
  '<div class="group">' + group + '</div>' + rows.map(([key, symbol, title]) =>
    '<a class="operator" href="#' + key + '"><i>' + symbol + '</i>' + title + '</a>').join("")).join("");
$("rail").innerHTML = '<div class="railHead">Operators <span>' + ops.size + '</span></div>' + directory;
$("mobileRail").innerHTML = directory;
$("browse").querySelector("span").textContent = ops.size;
$("browse").onclick = () => $("drawer").showModal();
$("close").onclick = () => $("drawer").close();
$("drawer").onclick = e => { if (e.target === $("drawer") || e.target.closest("a")) $("drawer").close(); };
function select() {
  const key = location.hash.slice(1);
  const comparing = (data?.models && !data.elements && SK_DATA[key]?.models && !SK_DATA[key].elements) ||
    (data?.elements && SK_DATA[key]?.elements);
  op = ops.get(key) || ops.get("splice");
  data = SK_DATA[op[0]];
  points = Array.from({length: data.elements?.length ?? data.models?.[0].elements.length ?? data.n ** 2}, (_, i) => i);
  $("models").hidden = !data.models;
  $("models").querySelector(".choice > span").textContent = data.reader ? "Stored value" : "SK representation";
  $("variants").innerHTML = (data.models || []).map((_, i) =>
    '<button class="variant" data-model="' + i + '">' + "ABC"[i] + (data.reader ? " · " + "eaz"[i] : "") + '</button>').join("");
  if (data.reader) model = 1;
  document.title = op[2] + " · Algebra in SK";
  $("title").textContent = op[2];
  $("description").textContent = op[3];
  $("kind").textContent = binary() ? "Binary" : "Unary";
  $("formula").textContent = op[4];
  $("source").href = "https://github.com/tertiozhang/algebra-in-sk/blob/main/research/" + op[5] + ".py";
  document.querySelectorAll(".operator").forEach(a => a.setAttribute("aria-current", a.hash === "#" + op[0]));
  $("controls").innerHTML = Array.from({length:data.arity}, (_, side) =>
    '<div class="choice ' + (data.n === 3 ? 'many' : '') + '"><span>' + (binary() ? ["Left", "Right"][side] : "Input") +
    '</span><div class="picks">' + points.map(i => '<button class="pick" data-side="' + side + '" data-point="' + i +
    '" title="' + nameOf(i) + '" aria-label="' + (binary() ? ["Left", "Right"][side] : "Input") + ' ' + label(i) + '">' + icon(i) + '</button>').join("") + '</div></div>').join("");
  laws = evaluateLaws();
  if (comparing) render();
  else reset();
  window.scrollTo(0, 0);
}
let model = 0;
function reset() { inputs = op.slice(6); model = data.reader ? 1 : 0; render(); }
$("variants").onclick = e => {
  const button = e.target.closest("[data-model]");
  if (button) { model = +button.dataset.model; render(); }
};
$("reset").onclick = reset;
function node(i, caption, output = false) {
  return '<div class="node' + (output ? ' output' : '') + '"><span class="label">' + caption +
    '</span><div class="orbit">' + icon(i) + '</div><strong>' + nameOf(i) + '</strong></div>';
}
function readout(m, k) {
  const cell = (value, steps) => '<td><strong>' + "eaz"[value] + '</strong><small>' + steps + ' steps</small></td>';
  const row = (name, f) => '<tr><th scope="row">' + name + '</th>' + cell(data.action[k], f.steps[k]) +
    cell(f.result, f.readSteps) + cell(f.selfResult, f.selfSteps) + '</tr>';
  return '<table aria-label="Compare external and internal readings"><tbody>' +
    '<tr><th>Program F</th><th>F x y</th><th>D F</th><th>F e (F a)</th></tr>' +
    row("H", m) + row("J", m.other) + '</tbody></table>';
}
function render() {
  const [a, b] = inputs;
  const out = act(a, b);
  $("diagram").className = binary() ? "" : "unary";
  $("diagram").innerHTML = (binary() ?
    node(a, 'Left <i>x</i>') + '<span class="sign">' + (data.models || data.elements || op[0] === "splice" ? "⋆" : ",") + '</span>' + node(b, 'Right <i>y</i>') + arrow :
    node(a, 'Input <i>x</i>') + '<span class="sign">' + op[1] + arrow + '</span>') + node(out, "Result", true);
  document.querySelectorAll(".pick").forEach(b => b.setAttribute("aria-pressed", inputs[+b.dataset.side] === +b.dataset.point));
  if (data.models) {
    const m = data.models[model];
    document.querySelectorAll(".variant").forEach(b => b.setAttribute("aria-pressed", +b.dataset.model === model));
    $("encoding").innerHTML = data.reader ? readout(m, index(a,b)) :
      m.elements.map((term, i) =>
      '<code>' + "ea"[i] + (term === m.g ? ' = G' : '') + ' = ' + term + '</code>').join("") +
      (!m.g || m.elements.includes(m.g) ? "" : "<code>G = " + m.g + "</code>") +
      '<strong>' + m.steps[index(a,b)] + ' steps</strong>';
  }
  if (tab === "laws" && $("detail").dataset.display === op[0] + tab) return;
  renderTab();
}
$("controls").onclick = e => {
  const b = e.target.closest(".pick");
  if (!b) return;
  inputs[+b.dataset.side] = +b.dataset.point;
  render();
};
function evaluateLaws() {
  const f = act;
  const spec = binary() ? [
    ["Idempotence", "x ⋆ x = x", x => f(x,x) === x, "Combining a point with itself leaves it unchanged."],
    ["Associativity", "(x ⋆ y) ⋆ z = x ⋆ (y ⋆ z)", (x,y,z) => f(f(x,y),z) === f(x,f(y,z)), "Both ways of grouping three inputs give the same point."],
    ["First and last", "(x ⋆ y) ⋆ z = x ⋆ z", (x,y,z) => f(f(x,y),z) === f(x,z), "The middle point can be dropped."],
    ["Selection", "x ⋆ y ∈ {x, y}", (x,y) => [x,y].includes(f(x,y)), "Every result is one of its two inputs."],
    ["Commutativity", "x ⋆ y = y ⋆ x", (x,y) => f(x,y) === f(y,x), "Swapping the inputs preserves the result."]
  ] : [
    ["Idempotence", "f(f(x)) = f(x)", x => f(f(x)) === f(x), "One application has the same effect as two."],
    ["Involution law", "f(f(x)) = x", x => f(f(x)) === x, "Applying the map twice restores the input."],
    ["Reversibility", "f(x) = f(y) ⇒ x = y", (x,y) => x === y || f(x) !== f(y), "Distinct inputs have distinct outputs. On this finite set the map is invertible."],
    ["Homomorphism", "f(x ⋆ y) = f(x) ⋆ f(y)", (x,y) => f(join(x,y)) === join(f(x),f(y)), "Splicing before or after this map gives the same result."],
    ["Anti-homomorphism", "f(x ⋆ y) = f(y) ⋆ f(x)", (x,y) => f(join(x,y)) === join(f(y),f(x)), "This map swaps the two roles in a splice."]
  ];
  if (op[0] === "rotate") spec.unshift(["Period four", "f⁴(x) = x", x => f(f(f(f(x)))) === x, "Four quarter turns restore the original point."]);
  if (op[0] === "partial") {
    spec.unshift(["Right projection", "x ⋆ y = y", (x,y) => f(x,y) === y, "The inner program supplies the result."]);
  } else if (data.elements) {
    spec.splice(2, 2);
    spec.push(["Absorbing zero", "x ⋆ z = z ⋆ x = z", x => f(x,2) === 2 && f(2,x) === 2, "Any product involving z gives z."]);
    spec.unshift(["Closure", "x ⋆ y ∈ {e, a, z}", (x,y) => points.includes(f(x,y)), "Every product stays in the union."],
      ["Two-sided identity", "e ⋆ x = x ⋆ e = x", x => f(0,x) === x && f(x,0) === x, "Both subsets share e."]);
  }
  if (data.models && !data.elements) {
    // Selection and endpoint laws are only shown for the grid operations.
    spec.splice(2, 2);
    spec.unshift(["Closure", "x ⋆ y ∈ {e, a}", (x,y) => points.includes(f(x,y)), "Every product stays in the carrier."],
      ["Two-sided identity", "e ⋆ x = x ⋆ e = x", x => f(0,x) === x && f(x,0) === x, "The identity leaves either input unchanged."]);
    if (op[0] === "group") {
      const g = x => data.models[0].inverse[x];
      spec.push(["Two-sided inverse", "x ⋆ G(x) = G(x) ⋆ x = e", x => f(x,g(x)) === 0 && f(g(x),x) === 0, "Each element is its own inverse."]);
    } else {
      spec.push(["Two-sided inverse", "∀x ∃y : x ⋆ y = y ⋆ x = e", x => points.some(y => f(x,y) === 0 && f(y,x) === 0), "Each element has an inverse."]);
    }
  }
  return spec.map(([name, eq, test, meaning]) => {
    let total = 0, failures = 0, witness;
    function enumerate(args) {
      if (args.length < test.length) { for (const p of points) enumerate([...args, p]); return; }
      total++;
      if (!test(...args)) { failures++; if (!witness) witness = args; }
    }
    enumerate([]);
    const required = data.models && !data.elements && ["Closure", "Associativity", "Two-sided identity",
      op[0] === "group" ? "Two-sided inverse" : "Idempotence"].includes(name);
    return {name, eq, meaning, total, failures, witness, required};
  });
}
function lawText(l) {
  if (!l.failures) return l.meaning + " All " + l.total + " cases pass.";
  const [x,y] = l.witness, f = act;
  if (l.name === "Absorbing zero") return "The left product z ⋆ a is z, but a ⋆ z gives a.";
  if (data.elements && l.name === "Associativity")
    return "The two subsets are each associative. On their union, (a ⋆ a) ⋆ z = e ⋆ z = z, but a ⋆ (a ⋆ z) = a ⋆ a = e.";
  if (op[0] === "idem" && l.name === "Two-sided inverse")
    return "Neither choice works for a. Both a ⋆ e and a ⋆ a give a, so no product with a can give e.";
  const args = l.witness.map((v,i) => "xyz"[i] + " = " + label(v)).join(", ");
  let example;
  if (binary() && l.name === "Idempotence") {
    if (data.models) return "For e, we have e ⋆ e = e. For a, we have a ⋆ a = e ≠ a. This one counterexample disproves idempotence. In fact, only the identity can satisfy x ⋆ x = x in a group. Multiply both sides by the inverse of x to get x = e.";
    example = "Combining " + label(x) + " with itself gives " + label(f(x,x));
  } else if (binary()) {
    example = "The result is " + label(f(x,y)) + (l.name === "Commutativity" ? ". Reversing the inputs gives " + label(f(y,x)) : "");
  } else if (l.name === "Reversibility") example = "Both inputs map to " + label(f(x));
  else if (l.name === "Idempotence" || l.name === "Involution law")
    example = "One step gives " + label(f(x)) + " and two steps give " + label(f(f(x)));
  else example = "The left side gives " + label(f(join(x,y))) + " and the right side gives " +
    label(l.name === "Homomorphism" ? join(f(x),f(y)) : join(f(y),f(x)));
  return l.failures + " of " + l.total + " cases " + (l.failures === 1 ? "fails" : "fail") + ". Try " + args + ". " + example + ".";
}
function lawRows(rows) {
  return rows.map(l => '<details><summary><span class="lawname">' + l.name + '</span><span class="equation">' + l.eq +
      '</span><span class="tag ' + (l.failures ? 'fail' : '') + '">' + (l.failures ? 'Does not hold' : 'Holds') +
      '</span></summary><div class="explain">' + lawText(l) + '</div></details>').join("");
}
function lawsView() {
  if (op[0] === "partial") return '<h2>Reading the inner program</h2>' +
    '<p class="detailnote">Here ⋆ combines the values carried by two programs. It always returns the right value. Set both inputs to the same value to see one program read itself.</p>' +
    lawRows(laws.slice(0, 1)) + '<h2>Additional properties</h2>' + lawRows(laws.slice(1)) +
    '<a class="compare" href="#reader">See the shared multiplication table →</a>';
  if (data.reader) return '<h2>What can the program read?</h2>' +
    '<p class="detailnote">D supplies a term d from outside the carrier. The last column uses only the program and two of its elements. H retrieves the stored value. J always returns e. In fact, no expression built solely from J, e, a, z and application can recover every stored value.</p>' +
    '<h2>Shared multiplication laws</h2>' +
    lawRows(laws.filter(l => !["Idempotence", "Commutativity"].includes(l.name))) +
    '<h2>Additional properties</h2>' + lawRows(laws.filter(l => ["Idempotence", "Commutativity"].includes(l.name))) +
    '<a class="compare" href="#partial">Let one program read another →</a><br>' +
    '<a class="compare" href="#zero">Compare with the group with zero →</a>';
  if (op[0] === "zero") return '<h2>Required on the union</h2>' +
    '<p class="detailnote">The two original subsets keep their tables. Associativity forces a ⋆ z = z because multiplying by a twice must undo itself.</p>' +
    lawRows(laws.filter(l => !["Idempotence", "Commutativity"].includes(l.name))) +
    '<h2>Additional properties</h2>' + lawRows(laws.filter(l => ["Idempotence", "Commutativity"].includes(l.name))) +
    '<a class="compare" href="#carrier">Compare with the original operation →</a>';
  if (data.elements) return '<h2>Two closed subsets</h2>' +
    '<p class="detailnote">On {e, a}, a ⋆ a = e. On {e, z}, z ⋆ z = z. Both operations are associative and commutative on their respective subsets.</p>' +
    '<h2>On the union {e, a, z}</h2><p class="detailnote">The mixed products are a ⋆ z = a and z ⋆ a = z. Expand Associativity to see what breaks.</p>' +
    lawRows(laws) + '<a class="compare" href="#zero">Restore associativity by changing one product →</a>';
  if (data.models) {
    const required = laws.filter(l => l.required);
    const passed = required.filter(l => !l.failures).length;
    const group = op[0] === "group";
    return '<h2>' + (group ? 'Group axioms' : 'Required laws') + ' <span class="tag ' + (passed < required.length ? 'fail' : '') + '">' +
      passed + ' of ' + required.length + ' hold</span></h2>' +
      '<p class="detailnote">Every required law must hold for all inputs. One counterexample rules out a candidate.</p>' +
      lawRows(required) + '<h2>Additional properties</h2>' +
      '<p class="detailnote">These tests describe the result. Neither was required by the search.</p>' +
      lawRows(laws.filter(l => !l.required)) +
      (group ? '<a class="compare" href="#idem">Require idempotence instead of inverses →</a>' :
        '<a class="compare" href="#group">Restore the inverse axiom →</a>');
  }
  const note = binary() ? "Here ⋆ denotes the selected operation." : "Here f denotes this map and ⋆ denotes the color–shape splice.";
  return '<p class="detailnote">Each row is a separate question about all ' + points.length + ' points. One counterexample disproves that law. ' + note + '</p>' + lawRows(laws);
}
function tableView() {
  if (!binary()) return '<p class="detailnote">Choose a mapping to inspect it above. This map has ' + new Set(data.action).size +
    ' distinct outputs.</p><div class="mapping">' + points.map(x => '<button data-args="' + x + '" aria-label="' + label(x) +
      ' becomes ' + label(act(x)) + '" aria-pressed="' + (inputs[0] === x) + '">' + icon(x) + arrow + icon(act(x)) + '</button>').join("") + '</div>';
  const heading = x => '<th title="' + nameOf(x) + '" aria-label="' + label(x) + '">' + icon(x) + '</th>';
  return '<p class="detailnote">Rows give the left input and columns give the right input. Choose any cell to try it.</p>' +
    '<table aria-label="Operation table"><tbody><tr><th>x ⋆ y</th>' + points.map(heading).join("") + '</tr>' +
    points.map(x => '<tr>' + heading(x) + points.map(y => '<td><button data-args="' + x + ',' + y + '" aria-label="' +
      label(x) + ' and ' + label(y) + ' give ' + label(act(x,y)) + '" aria-pressed="' + (inputs[0] === x && inputs[1] === y) + '">' +
      icon(act(x,y)) + '</button></td>').join("") + '</tr>').join("") + '</tbody></table>';
}
function skView() {
  if (op[0] === "partial") {
    const k = index(...inputs);
    return '<p class="detailnote">Write Hₓ = C x. The same reduction works for arbitrary SK terms x and y. The shorter program S K computes the same result directly.</p>' +
      '<pre>L x y →* Hₓ e (Hᵧ a) →* y\nS K x y → K y (x y) → y\n\nL = ' + data.term + '</pre>' +
      '<div class="skstats"><span>L · ' + data.leaves + ' leaves <strong>' + data.steps[k] +
      ' steps</strong></span><span>S K · 2 leaves <strong>' + data.shortSteps[k] +
      ' steps</strong></span></div><p class="detailnote">The programs agree after both arguments are supplied. Their SK trees differ.</p>';
  }
  if (data.reader) {
    const m = data.models[model];
    return '<p class="detailnote">J transforms both arguments before passing them to H. The transformation fixes e, a, z and the external probe d. It changes how partial applications behave.</p>' +
      '<pre>d p r t →* r e\nD H →* ' + "eaz"[m.result] + '\nD J →* ' + "eaz"[m.other.result] + '\n\n' +
      data.elements.map((t,i) => "eaz"[i] + ' = ' + t).join("\n") +
      '\n\nd = ' + data.probe + '\nD = ' + data.reader + '\nH = ' + m.term + '</pre>' +
      '<pre>J = ' + m.other.term + '</pre>' +
      '<p class="detailnote">H has ' + m.leaves + ' leaves and J has ' + m.other.leaves + '. Two reducers checked every product and both ways of reading each program.</p>';
  }
  if (op[0] === "zero") return '<p class="detailnote">The search filled two blanks in H x y = x (P y) (Q y) x. The row for a constrains Q alone. Only six choices for Q survived, leaving 14 compatible pairs to compile.</p>' +
    '<pre>P y = S K y\nQ y = S (y K) (K y)\nH = ' + data.term + '</pre>' +
    '<p class="detailnote">H has ' + data.leaves + ' leaves. This product takes ' + data.steps[index(...inputs)] +
    ' steps. Notice that Q y x reduces to y K x y, exactly the original F with its inputs reversed.</p>';
  if (data.elements) return '<p class="detailnote">This is the multiplication term from representation C of the cyclic group. Only the allowed inputs change.</p>' +
    '<pre>' + data.elements.map((t,i) => "eaz"[i] + ' = ' + t).join("\n") + '\nF = ' + data.term + '</pre>' +
    '<p class="detailnote">The selected product takes ' + data.steps[index(...inputs)] +
    ' steps. All nine products were replayed by two SK reducers.</p>';
  if (data.models) {
    const m = data.models[model];
    if (op[0] === "idem") return '<p class="detailnote">With representation ' + "ABC"[model] +
      ', the search completed ' + m.complete.toLocaleString("en-US") + ' of 11,418 possible terms. It ruled out whole families before filling every blank. ' +
      m.matches + ' terms passed within the reduction budget. A shortest match is shown below.</p>' +
      '<pre>e = ' + m.elements[0] + '\na = ' + m.elements[1] + '\nF = ' + m.term + '</pre>' +
      '<div class="skstats"><span>Leaves in F <strong>' + m.leaves + '</strong></span><span>Selected product <strong>' +
      m.steps[index(...inputs)] + ' steps</strong></span><span>Peak across products <strong>' + m.peak + ' leaves</strong></span></div>';
    return '<p class="detailnote">The search varied the carrier, identity, multiplication F and inverse G together. These are three of 62 solutions within the search bounds.</p>' +
      '<pre>e = ' + m.elements[0] + '\na = ' + m.elements[1] + '\nF = ' + m.term + '\nG = ' + m.g + '</pre>' +
      '<div class="skstats"><span>Leaves in F <strong>' + m.leaves + '</strong></span><span>Selected product <strong>' +
      m.steps[index(...inputs)] + ' steps</strong></span><span>Peak across all products and inverses <strong>' + m.peak +
      ' leaves</strong></span></div><p class="detailnote">Equality means identical normal forms. Two reducers replayed every product and inverse in leftmost outermost order.</p>';
  }
  const legend = data.n === 3 ? "Colors are red, blue, gold. Shapes are circle, square, triangle. Both lists start at 0. The map u sends 0 to 1 and fixes 1 and 2." : "Red and blue have indices 0 and 1. Circle and square use the same indices.";
  return '<p class="detailnote">' + legend + '</p><div class="skstats"><span>SK leaves <strong>' + data.leaves +
    '</strong></span><span>Reduction steps <strong>' + data.steps[index(...inputs)] +
    '</strong></span></div><pre>' + data.term + '</pre><p class="equation">' + inputs.map(pair).join(" , ") + ' → ' + pair(act(...inputs)) +
    '</p><p class="detailnote">The experiment applies this term to encoded pairs in normal form. It rewrites the leftmost outermost matching expression first. Step counts are precomputed for the selected inputs.</p>' +
    '<p class="detailnote">K x y → x<br>S f g x → f x (g x)</p>';
}
function renderTab() {
  document.querySelectorAll("[data-tab]").forEach(b => b.setAttribute("aria-pressed", b.dataset.tab === tab));
  $("detail").dataset.display = op[0] + tab;
  $("detail").innerHTML = tab === "laws" ? lawsView() : tab === "table" ? tableView() : skView();
}
document.querySelectorAll("[data-tab]").forEach(b => b.onclick = () => { tab = b.dataset.tab; renderTab(); });
$("detail").onclick = e => {
  const button = e.target.closest("[data-args]");
  if (!button) return;
  inputs = button.dataset.args.split(",").map(Number);
  render();
  $("detail").querySelector('[data-args="' + button.dataset.args + '"]').focus({preventScroll:true});
  if ($("diagram").getBoundingClientRect().top < 0) document.querySelector(".lab").scrollIntoView({block:"start"});
};
window.addEventListener("hashchange", select);
select();
