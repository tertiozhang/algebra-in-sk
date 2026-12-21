"use strict";
// Grid indices use row-major order. The group uses the abstract names e and a.
const catalog = [
  ["Changing the axioms", [
    ["group", "C₂", "Cyclic group", "The inverse operator G is itself a group element in A and B. Switch between them to see it change from identity to generator. C uses a different pair with the same multiplication table.", "e ⋆ x = x ⋆ e = x,   a ⋆ a = e", "joint_groups", 1, 1],
    ["idem", "∨", "Semilattice", "Keep the same elements and identity. Replace the inverse axiom with idempotence. The search finds a new operation where a combined with itself gives a. It also turns out to be commutative.", "e ⋆ x = x ⋆ e = x,   a ⋆ a = a", "require_idempotence", 1, 1]
  ]],
  ["Changing the carrier", [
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
  ]],
  ["Archive", [
    ["carrier", "F", "One term, two laws", "Keep F and e fixed. On {e, a} the operation forms a group. On {e, z} it forms a semilattice. Try mixing a and z, then reverse the inputs.", "F x y →* x K y x", "carrier_change", 1, 2]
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
const directory = '<div class="group">Start here</div><a class="operator" href="#numbers"><i>ℕ</i>Natural numbers</a>' +
  catalog.map(([group, rows]) =>
  '<div class="group">' + group + '</div>' + rows.map(([key, symbol, title]) =>
    '<a class="operator" href="#' + key + '"><i>' + symbol + '</i>' + title + '</a>').join("")).join("");
$("rail").innerHTML = '<div class="railHead">Topics <span>' + (ops.size + 1) + '</span></div>' + directory;
$("mobileRail").innerHTML = directory;
$("browse").querySelector("span").textContent = ops.size + 1;
$("browse").onclick = () => $("drawer").showModal();
$("close").onclick = () => $("drawer").close();
$("drawer").onclick = e => { if (e.target === $("drawer") || e.target.closest("a")) $("drawer").close(); };
function select() {
  const [key, view] = location.hash.slice(1).split("/");
  const intro = !key || key === "numbers";
  $("numberPage").hidden = !intro;
  $("operatorPage").hidden = intro;
  if (intro) {
    document.title = "Natural numbers · Algebra in SK";
    document.querySelectorAll(".operator").forEach(a => a.setAttribute("aria-current", a.hash === "#numbers"));
    window.scrollTo(0, 0);
    if (view === "sk-choices") $("sk-choices").scrollIntoView({block:"start"});
    if (view === "gap-sums") $("gap-sums").scrollIntoView({block:"start"});
    if (view === "prefix-meet") $("prefix-meet").scrollIntoView({block:"start"});
    if (view === "digit-neighbors") $("digit-neighbors").scrollIntoView({block:"start"});
    if (view === "factorial-tests") $("factorial-tests").scrollIntoView({block:"start"});
    if (view === "prime-spacing") $("prime-spacing").scrollIntoView({block:"start"});
    if (view === "pair-clues") $("pair-clues").scrollIntoView({block:"start"});
    if (view === "compare") $("comparison").dispatchEvent(new Event("openExample"));
    if (view === "choose") $("threeWay").scrollIntoView({block:"start"});
    if (view === "parity") $("parity").scrollIntoView({block:"start"});
    if (view === "flip") $("flip").scrollIntoView({block:"start"});
    if (view === "remainder") $("remainder").scrollIntoView({block:"start"});
    if (view === "division") $("division").scrollIntoView({block:"start"});
    if (view === "divides") $("divides").scrollIntoView({block:"start"});
    if (view === "sixes") $("sixes").scrollIntoView({block:"start"});
    if (view === "fives") $("fives").scrollIntoView({block:"start"});
    if (view === "prefixes") $("prefixes").scrollIntoView({block:"start"});
    if (view === "squares") $("squares").scrollIntoView({block:"start"});
    if (view === "descent") $("descent").scrollIntoView({block:"start"});
    if (view === "quarters") $("quarters").scrollIntoView({block:"start"});
    if (view === "factors") $("factors").scrollIntoView({block:"start"});
    if (view === "questions") $("questions").scrollIntoView({block:"start"});
    if (view === "orders") $("orders").scrollIntoView({block:"start"});
    if (view === "pell") $("pell").scrollIntoView({block:"start"});
    if (view === "stars") $("stars").scrollIntoView({block:"start"});
    if (view === "rewind") $("rewind").scrollIntoView({block:"start"});
    if (view === "windows") $("windows").scrollIntoView({block:"start"});
    if (view === "grids") $("grids").scrollIntoView({block:"start"});
    if (view === "brackets") $("brackets").scrollIntoView({block:"start"});
    if (view === "ties") $("ties").scrollIntoView({block:"start"});
    if (view === "primes") $("primes").scrollIntoView({block:"start"});
    if (view === "euclid") $("euclid").scrollIntoView({block:"start"});
    if (view === "forward") $("forward").scrollIntoView({block:"start"});
    if (view === "partitions") $("partitions").scrollIntoView({block:"start"});
    if (view === "permutations") $("permutations").scrollIntoView({block:"start"});
    if (view === "factoradic") $("factoradic").scrollIntoView({block:"start"});
    if (view === "factorial-fraction") $("factorial-fraction").scrollIntoView({block:"start"});
    if (view === "necklaces") $("necklaces").scrollIntoView({block:"start"});
    if (view === "pascal") $("pascal").scrollIntoView({block:"start"});
    if (view === "pascal-cover") $("pascal-cover").scrollIntoView({block:"start"});
    if (view === "pascal-gcd") $("pascal-gcd").scrollIntoView({block:"start"});
    if (view === "strong") $("strong").scrollIntoView({block:"start"});
    if (view === "lucas-triangle") $("lucas-triangle").scrollIntoView({block:"start"});
    if (view === "zero-returns") $("zero-returns").scrollIntoView({block:"start"});
    if (view === "diagonal-hooks") $("diagonal-hooks").scrollIntoView({block:"start"});
    if (view === "franklin") $("franklin").scrollIntoView({block:"start"});
    if (view === "path-parity") $("path-parity").scrollIntoView({block:"start"});
    if (view === "kummer") $("kummer").scrollIntoView({block:"start"});
    if (view === "repetends") $("repetends").scrollIntoView({block:"start"});
    if (view === "wythoff") $("wythoff").scrollIntoView({block:"start"});
    if (view === "differences") $("differences").scrollIntoView({block:"start"});
    if (view === "catalan") $("catalan").scrollIntoView({block:"start"});
    if (view === "carmichael") $("carmichael").scrollIntoView({block:"start"});
    if (view === "wilson") $("wilson").scrollIntoView({block:"start"});
    if (view === "four-squares") $("four-squares").scrollIntoView({block:"start"});
    if (view === "harmonic") $("harmonic").scrollIntoView({block:"start"});
    if (view === "shared-picks") $("shared-picks").scrollIntoView({block:"start"});
    if (view === "integer-mean") $("integer-mean").scrollIntoView({block:"start"});
    if (view === "primitive-roots") $("primitive-roots").scrollIntoView({block:"start"});
    if (view === "root-lifts") $("root-lifts").scrollIntoView({block:"start"});
    if (view === "heap-probes") $("heap-probes").scrollIntoView({block:"start"});
    if (view === "rulers") $("rulers").scrollIntoView({block:"start"});
    if (view === "semigroup-carries") $("semigroup-carries").scrollIntoView({block:"start"});
    if (view === "core-hooks") $("core-hooks").scrollIntoView({block:"start"});
    if (view === "triple-products") $("triple-products").scrollIntoView({block:"start"});
    if (view === "prefix-paths") $("prefix-paths").scrollIntoView({block:"start"});
    if (view === "fair-draws") $("fair-draws").scrollIntoView({block:"start"});
    if (view === "divisor-lamps") $("divisor-lamps").scrollIntoView({block:"start"});
    if (view === "line-sums") $("line-sums").scrollIntoView({block:"start"});
    if (view === "cyclic-plane") $("cyclic-plane").scrollIntoView({block:"start"});
    if (view === "heron-grid") $("heron-grid").scrollIntoView({block:"start"});
    if (view === "triangle-paths") $("triangle-paths").scrollIntoView({block:"start"});
    if (view === "inverse-totients") $("inverse-totients").scrollIntoView({block:"start"});
    if (view === "primitive-moves") $("primitive-moves").scrollIntoView({block:"start"});
    if (view === "divisor-layers") $("divisor-layers").scrollIntoView({block:"start"});
    if (view === "square-subsets") $("square-subsets").scrollIntoView({block:"start"});
    if (view === "cube-products") $("cube-products").scrollIntoView({block:"start"});
    if (view === "smooth-pairs") $("smooth-pairs").scrollIntoView({block:"start"});
    if (view === "full-multiples") $("full-multiples").scrollIntoView({block:"start"});
    if (view === "full-products") $("full-products").scrollIntoView({block:"start"});
    if (view === "triangular-pairs") $("triangular-pairs").scrollIntoView({block:"start"});
    if (view === "forest-inverse") $("forest-inverse").scrollIntoView({block:"start"});
    if (view === "product-windows") $("product-windows").scrollIntoView({block:"start"});
    if (view === "distinct-squares") $("distinct-squares").scrollIntoView({block:"start"});
    if (view === "sum-boxes") $("sum-boxes").scrollIntoView({block:"start"});
    if (view === "coin-gaps") $("coin-gaps").scrollIntoView({block:"start"});
    if (view === "coin-pairs") $("coin-pairs").scrollIntoView({block:"start"});
    if (view === "distinct-product") $("distinct-product").scrollIntoView({block:"start"});
    if (view === "decimal-tail") $("decimal-tail").scrollIntoView({block:"start"});
    if (view === "factorial-unit") $("factorial-unit").scrollIntoView({block:"start"});
    if (view === "hook-layers") $("hook-layers").scrollIntoView({block:"start"});
    if (view === "shuffle-probe") $("shuffle-probe").scrollIntoView({block:"start"});
    if (view === "lyndon") $("lyndon").scrollIntoView({block:"start"});
    if (view === "cyclic-boxes") $("cyclic-boxes").scrollIntoView({block:"start"});
    if (view === "two-readings") $("two-readings").scrollIntoView({block:"start"});
    if (view === "pair-sums") $("pair-sums").scrollIntoView({block:"start"});
    if (view === "fibonacci-entry") $("fibonacci-entry").scrollIntoView({block:"start"});
    if (view === "coprime-gaps") $("coprime-gaps").scrollIntoView({block:"start"});
    if (view === "partition-alphabets") $("partition-alphabets").scrollIntoView({block:"start"});
    if (view === "least-divisor-counts") $("least-divisor-counts").scrollIntoView({block:"start"});
    if (view === "pascal-lcm") $("pascal-lcm").scrollIntoView({block:"start"});
    if (view === "gcd-assignments") $("gcd-assignments").scrollIntoView({block:"start"});
    if (view === "representatives") $("representatives").scrollIntoView({block:"start"});
    if (view === "prime-run") $("prime-run").scrollIntoView({block:"start"});
    if (view === "prime-multiplier") $("prime-multiplier").scrollIntoView({block:"start"});
    if (view === "product-sum") $("product-sum").scrollIntoView({block:"start"});
    if (view === "weird-numbers") $("weird-numbers").scrollIntoView({block:"start"});
    if (view === "divisor-halves") $("divisor-halves").scrollIntoView({block:"start"});
    if (view === "suffix-tests") $("suffix-tests").scrollIntoView({block:"start"});
    if (view === "repunits") $("repunits").scrollIntoView({block:"start"});
    if (view === "amicable") $("amicable").scrollIntoView({block:"start"});
    if (view === "opposite-divisors") $("opposite-divisors").scrollIntoView({block:"start"});
    if (view === "late-labels") $("late-labels").scrollIntoView({block:"start"});
    if (view === "greedy-ratios") $("greedy-ratios").scrollIntoView({block:"start"});
    if (view === "integer-complexity") $("integer-complexity").scrollIntoView({block:"start"});
    if (view === "word-rings") $("word-rings").scrollIntoView({block:"start"});
    if (view === "degree-lists") $("degree-lists").scrollIntoView({block:"start"});
    if (view === "lattice-area") $("lattice-area").scrollIntoView({block:"start"});
    if (view === "visible-patches") $("visible-patches").scrollIntoView({block:"start"});
    if (view === "permutation-lifts") $("permutation-lifts").scrollIntoView({block:"start"});
    if (view === "fixed-divisors") $("fixed-divisors").scrollIntoView({block:"start"});
    if (view === "exact-covers") $("exact-covers").scrollIntoView({block:"start"});
    if (view === "cyclotomic") $("cyclotomic").scrollIntoView({block:"start"});
    if (view === "markov-routes") $("markov-routes").scrollIntoView({block:"start"});
    if (view === "power-meetings") $("power-meetings").scrollIntoView({block:"start"});
    if (view === "missing-step") $("missing-step").scrollIntoView({block:"start"});
    if (view === "step-numerals") $("step-numerals").scrollIntoView({block:"start"});
    if (view === "alternating-zeros") $("alternating-zeros").scrollIntoView({block:"start"});
    if (view === "mirror-space") $("mirror-space").scrollIntoView({block:"start"});
    if (view === "identity-words") $("identity-words").scrollIntoView({block:"start"});
    if (view === "prime-colors") $("prime-colors").scrollIntoView({block:"start"});
    if (view === "prime-memory") $("prime-memory").scrollIntoView({block:"start"});
    if (view === "necklace-roots") $("necklace-roots").scrollIntoView({block:"start"});
    if (view === "necklace-layers") $("necklace-layers").scrollIntoView({block:"start"});
    if (view === "counting-cells") $("counting-cells").scrollIntoView({block:"start"});
    if (view === "product-stride") $("product-stride").scrollIntoView({block:"start"});
    if (view === "gcd-sums") $("gcd-sums").scrollIntoView({block:"start"});
    if (view === "multiple-questions") $("multiple-questions").scrollIntoView({block:"start"});
    if (view === "successor-lamps") $("successor-lamps").scrollIntoView({block:"start"});
    if (view === "response-period") $("response-period").scrollIntoView({block:"start"});
    if (view === "adaptive-probe") $("adaptive-probe").scrollIntoView({block:"start"});
    if (view === "peak-probe") $("peak-probe").scrollIntoView({block:"start"});
    if (view === "branch-ring") $("branch-ring").scrollIntoView({block:"start"});
    if (view === "tree-pairs" || view === "tree-guards") $("tree-pairs").scrollIntoView({block:"start"});
    if (view === "tree-copies") $("tree-copies").scrollIntoView({block:"start"});
    if (view === "tree-states") $("tree-states").scrollIntoView({block:"start"});
    if (view === "edge-bound") $("edge-bound").scrollIntoView({block:"start"});
    if (view === "overlap-weight") $("overlap-weight").scrollIntoView({block:"start"});
    if (view === "mixed-moments") $("mixed-moments").scrollIntoView({block:"start"});
    if (view === "moment-gate") $("moment-gate").scrollIntoView({block:"start"});
    if (view === "known-degree") $("known-degree").scrollIntoView({block:"start"});
    if (view === "lost-grid") $("lost-grid").scrollIntoView({block:"start"});
    if (view === "rotation-paths") $("rotation-paths").scrollIntoView({block:"start"});
    if (view === "prime-symmetry") $("prime-symmetry").scrollIntoView({block:"start"});
    if (view === "chain-tickets") $("chain-tickets").scrollIntoView({block:"start"});
    if (view === "mirror-chains") $("mirror-chains").scrollIntoView({block:"start"});
    if (view === "seam-counts") $("seam-counts").scrollIntoView({block:"start"});
    if (view === "thin-palettes") $("thin-palettes").scrollIntoView({block:"start"});
    if (view === "two-palettes") $("two-palettes").scrollIntoView({block:"start"});
    if (view === "unique-sums") $("unique-sums").scrollIntoView({block:"start"});
    if (view === "prime-prune") $("prime-prune").scrollIntoView({block:"start"});
    if (view === "prime-coins") $("prime-coins").scrollIntoView({block:"start"});
    if (view === "three-reciprocals") $("three-reciprocals").scrollIntoView({block:"start"});
    if (view === "sieve-cutoff") $("sieve-cutoff").scrollIntoView({block:"start"});
    if (view === "sieve-limit") $("sieve-limit").scrollIntoView({block:"start"});
    if (view === "tuple-extensions") $("tuple-extensions").scrollIntoView({block:"start"});
    if (view === "nested-tuples") $("nested-tuples").scrollIntoView({block:"start"});
    if (view === "sieve-states") $("sieve-states").scrollIntoView({block:"start"});
    if (view === "prime-links") $("prime-links").scrollIntoView({block:"start"});
    if (view === "dual-goals") $("dual-goals").scrollIntoView({block:"start"});
    if (view === "linear-check") $("linear-check").scrollIntoView({block:"start"});
    if (view === "prime-cover") $("prime-cover").scrollIntoView({block:"start"});
    if (view === "prime-filter") $("prime-filter").scrollIntoView({block:"start"});
    if (view === "interval-carries") $("interval-carries").scrollIntoView({block:"start"});
    if (view === "clock-chains") $("clock-chains").scrollIntoView({block:"start"});
    if (view === "prime-clocks") $("prime-clocks").scrollIntoView({block:"start"});
    if (view === "adaptive-carries") $("adaptive-carries").scrollIntoView({block:"start"});
    if (view === "carry-queries") $("carry-queries").scrollIntoView({block:"start"});
    if (view === "phase-windows") $("phase-windows").scrollIntoView({block:"start"});
    if (view === "prime-steps") $("prime-steps").scrollIntoView({block:"start"});
    if (view === "prime-tables") $("prime-tables").scrollIntoView({block:"start"});
    if (view === "goldbach-words") $("goldbach-words").scrollIntoView({block:"start"});
    if (view === "sum-probes") $("sum-probes").scrollIntoView({block:"start"});
    if (view === "wide-splits") $("wide-splits").scrollIntoView({block:"start"});
    if (view === "split-search") $("split-search").scrollIntoView({block:"start"});
    if (view === "deep-cuts") $("deep-cuts").scrollIntoView({block:"start"});
    if (view === "strict-means") $("strict-means").scrollIntoView({block:"start"});
    if (view === "proof-words") $("proof-words").scrollIntoView({block:"start"});
    if (view === "hidden-proof") $("hidden-proof").scrollIntoView({block:"start"});
    if (view === "prime-monomials") $("prime-monomials").scrollIntoView({block:"start"});
    if (view === "prime-affine") $("prime-affine").scrollIntoView({block:"start"});
    if (view === "prime-bridge") $("prime-bridge").scrollIntoView({block:"start"});
    if (view === "transfer-library") $("transfer-library").scrollIntoView({block:"start"});
    if (view === "proof-pairs") $("proof-pairs").scrollIntoView({block:"start"});
    if (view === "prime-rotations") $("prime-rotations").scrollIntoView({block:"start"});
    if (view === "power-support") $("power-support").scrollIntoView({block:"start"});
    if (view === "prime-witness") $("prime-witness").scrollIntoView({block:"start"});
    if (view === "prime-checksum") $("prime-checksum").scrollIntoView({block:"start"});
    if (view === "prime-branches") $("prime-branches").scrollIntoView({block:"start"});
    if (view === "prime-questions") $("prime-questions").scrollIntoView({block:"start"});
    if (view === "prime-streams") $("prime-streams").scrollIntoView({block:"start"});
    if (view === "tower-hints") $("tower-hints").scrollIntoView({block:"start"});
    if (view === "power-arrivals") $("power-arrivals").scrollIntoView({block:"start"});
    if (view === "idempotent-splits") $("idempotent-splits").scrollIntoView({block:"start"});
    if (view === "perfect-divisors") $("perfect-divisors").scrollIntoView({block:"start"});
    if (view === "factorial-fiber") $("factorial-fiber").scrollIntoView({block:"start"});
    if (view === "factorial-zeros") $("factorial-zeros").scrollIntoView({block:"start"});
    if (view === "patience-ranks") $("patience-ranks").scrollIntoView({block:"start"});
    if (view === "parking-flow") $("parking-flow").scrollIntoView({block:"start"});
    if (view === "colex-faces") $("colex-faces").scrollIntoView({block:"start"});
    if (view === "chip-path") $("chip-path").scrollIntoView({block:"start"});
    if (view === "power-twins") $("power-twins").scrollIntoView({block:"start"});
    if (view === "window-fibers") $("window-fibers").scrollIntoView({block:"start"});
    if (view === "domino-strips") $("domino-strips").scrollIntoView({block:"start"});
    if (view === "balance-weights") $("balance-weights").scrollIntoView({block:"start"});
    if (view === "circle-order") $("circle-order").scrollIntoView({block:"start"});
    if (view === "prufer-trees") $("prufer-trees").scrollIntoView({block:"start"});
    if (view === "hilbert-factors") $("hilbert-factors").scrollIntoView({block:"start"});
    if (view === "clocks") $("clocks").scrollIntoView({block:"start"});
    if (view === "rationals") $("rationals").scrollIntoView({block:"start"});
    if (view === "root-two") $("root-two").scrollIntoView({block:"start"});
    if (view === "quadratic-actions") $("quadratic-actions").scrollIntoView({block:"start"});
    if (view === "quadratic-primes") $("quadratic-primes").scrollIntoView({block:"start"});
    if (view === "signed") $("signed").scrollIntoView({block:"start"});
    if (view === "boxes") $("boxes").scrollIntoView({block:"start"});
    if (view === "periods") $("periods").scrollIntoView({block:"start"});
    if (view === "half-steps") $("half-steps").scrollIntoView({block:"start"});
    if (view === "subtract-steps") $("subtract-steps").scrollIntoView({block:"start"});
    if (view === "one-law") $("one-law").scrollIntoView({block:"start"});
    if (view === "midpoints") $("midpoints").scrollIntoView({block:"start"});
    if (view === "divisor-median") $("divisor-median").scrollIntoView({block:"start"});
    if (view === "divisor-levels") $("divisor-levels").scrollIntoView({block:"start"});
    if (view === "order-product") $("order-product").scrollIntoView({block:"start"});
    if (view === "prime-addition") $("prime-addition").scrollIntoView({block:"start"});
    if (view === "recover-sum") $("recover-sum").scrollIntoView({block:"start"});
    if (view === "ordered-sum") $("ordered-sum").scrollIntoView({block:"start"});
    if (view === "shared-primes") $("shared-primes").scrollIntoView({block:"start"});
    if (view === "common-primes") $("common-primes").scrollIntoView({block:"start"});
    if (view === "prime-scan") $("prime-scan").scrollIntoView({block:"start"});
    if (view === "prime-split") $("prime-split").scrollIntoView({block:"start"});
    if (view === "divisor-moments") $("divisor-moments").scrollIntoView({block:"start"});
    if (view === "prime-families") $("prime-families").scrollIntoView({block:"start"});
    if (view === "step-balance") $("step-balance").scrollIntoView({block:"start"});
    if (view === "step-relations") $("step-relations").scrollIntoView({block:"start"});
    if (view === "divisor-degrees") $("divisor-degrees").scrollIntoView({block:"start"});
    if (view === "prime-edges") $("prime-edges").scrollIntoView({block:"start"});
    if (view === "factorial-marks") $("factorial-marks").scrollIntoView({block:"start"});
    if (view === "symmetric-card") $("symmetric-card").scrollIntoView({block:"start"});
    if (view === "residue-pairs") $("residue-pairs").scrollIntoView({block:"start"});
    if (view === "consecutive-runs") $("consecutive-runs").scrollIntoView({block:"start"});
    if (view === "coin-frontier") $("coin-frontier").scrollIntoView({block:"start"});
    if (view === "fibonacci") $("fibonacci").scrollIntoView({block:"start"});
    if (view === "addition-chains") $("addition-chains").scrollIntoView({block:"start"});
    if (view === "divisor-generators") $("divisor-generators").scrollIntoView({block:"start"});
    if (view === "signed-powers") $("signed-powers").scrollIntoView({block:"start"});
    if (view === "schur-boxes") $("schur-boxes").scrollIntoView({block:"start"});
    if (view === "step-intervals") $("step-intervals").scrollIntoView({block:"start"});
    if (view === "unit-fractions") $("unit-fractions").scrollIntoView({block:"start"});
    if (view === "pythagorean") $("pythagorean").scrollIntoView({block:"start"});
    if (view === "divisor-sums") $("divisor-sums").scrollIntoView({block:"start"});
    if (view === "practical") $("practical").scrollIntoView({block:"start"});
    if (view === "nested") {
      $("nestedTask").selectedIndex = 3;
      $("nestedTask").dispatchEvent(new Event("change"));
      $("nested").scrollIntoView({block:"start"});
    }
    if (view === "endless" || view === "blocks") {
      $("testN").value = view === "blocks" ? 12 : 8;
      $("tryEndless").click();
      if (view === "blocks") $("testModes").querySelector("button:last-child").click();
      $("endlessInfo").open = view === "endless";
      $("divides").scrollIntoView({block:"start"});
    }
    return;
  }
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
  const rejected = laws.some(l => l.required && l.failures);
  $("kind").classList.toggle("archived", rejected);
  if (rejected) $("kind").textContent = "Archived";
  document.querySelector('[data-tab="laws"]').hidden = rejected;
  if (rejected || view === "archive") tab = "archive";
  else if (tab === "archive") tab = "laws";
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
function showMath() {
  const run = Symbolic.calculate(data, model, inputs);
  const name = i => run.coords ? pair(i) : "eaz"[i];
  const symbol = ({left:"L", right:"R", splice:"J", zero:"H", reader:"H", partial:"L"})[op[0]] ||
    (binary() ? "F" : op[1]);
  const defs = (run.coords || run.points).map((t, i) =>
    (run.coords ? i : name(i)) + " := " + Symbolic.write(t));
  if (run.coords) defs.push("(u, v) := S (S (S K K) (K u)) (K v)");
  defs.push(symbol + " := " + Symbolic.write(run.operator));
  $("operatorDefs").textContent = defs.join("\n");
  const args = inputs.map(name);
  const infix = binary() && !["left", "right"].includes(op[0]) ? args.join(" ⋆ ") + " := " : "";
  $("operatorSum").textContent = infix + symbol + " " + args.join(" ") + " →* " + name(run.output);
  Symbolic.showSteps($("operatorSteps"), run);
}
function render() {
  const [a, b] = inputs;
  const out = act(a, b);
  showMath();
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
  if (data.symmetry) {
    spec.unshift(["Splice in either order", "f(x ⋆ y) ∈ {f(x) ⋆ f(y), f(y) ⋆ f(x)}",
      (x,y) => [join(f(x),f(y)), join(f(y),f(x))].includes(f(join(x,y))),
      "Each pair may preserve or reverse the order of the color–shape splice."]);
  }
  if (data.target) {
    spec.unshift(["Definition", op[4], binary() ? (x,y) => f(x,y) === data.target[index(x,y)] :
      x => f(x) === data.target[x], "The SK program returns the specified output for every input."]);
  }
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
    const required = name === "Definition" ||
      (op[0] === "partial" && name === "Right projection") ||
      (data.elements && op[0] !== "partial" &&
        ["Closure", "Two-sided identity", "Associativity", "Absorbing zero"].includes(name)) ||
      (data.symmetry && ["Reversibility", "Splice in either order"].includes(name)) ||
      (data.models && !data.elements && ["Closure", "Associativity", "Two-sided identity",
        op[0] === "group" ? "Two-sided inverse" : "Idempotence"].includes(name));
    return {name, eq, meaning, total, failures, witness, required};
  });
}
function lawText(l) {
  if (!l.failures) return l.meaning + " All " + l.total + " cases pass.";
  const [x,y] = l.witness, f = act;
  if (l.name === "Definition") return "Rejected. For " + l.witness.map(label).join(" and ") +
    ", the expected output is " + label(data.target[index(x,y)]) + " but this term gives " + label(f(x,y)) + ".";
  if (l.name === "Splice in either order") return "Rejected. For " + label(x) + " and " + label(y) +
    ", neither order produces " + label(f(join(x,y))) + ".";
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
  let text = l.failures + " of " + l.total + " cases " + (l.failures === 1 ? "fails" : "fail") + ". Try " + args + ". " + example + ".";
  const kept = data.symmetry?.remaining[l.name];
  if (kept !== undefined) {
    text += " If required, this law would rule out the current map. " + kept + " of " + data.symmetry.total +
      " square symmetries " + (kept === 1 ? "would remain, the identity map S K K." : "would remain.");
  }
  return text;
}
function lawRows(rows) {
  return rows.map(l => '<details><summary><span class="lawname">' + l.name + '</span><span class="equation">' + l.eq +
      '</span><span class="tag ' + (l.failures ? 'fail' : '') + '">' + (l.failures ? 'Does not hold' : 'Holds') +
      '</span></summary><div class="explain">' + lawText(l) + '</div></details>').join("");
}
function archiveView() {
  const failed = laws.filter(l => l.failures);
  if (!failed.length) return '<h2>Archive</h2><p>No rejected checks for this operator.</p>';
  const rejected = failed.some(l => l.required);
  let note = rejected ? '<h2>Rejected candidate</h2>' :
    '<h2>Counterexamples to extra properties</h2><p class="detailnote">All original requirements passed. Each example below rules out an extra property for this operator.</p>';
  if (op[0] === "carrier") note = '<h2>Associativity on the union <span class="tag fail">Rejected</span></h2>' +
    '<p class="detailnote">Both subsets are associative separately. A single mixed triple rejects this candidate on all three elements.</p>';
  const experiment = data.fiveLaws ? '<a class="compare" href="compatibility.html">Separate experiment · Which laws can coexist? →</a>' : '';
  return note + lawRows(failed) + experiment + (op[0] === "carrier" ? '<a class="compare" href="#zero">See the corrected operation →</a>' : '');
}
function lawsView() {
  const required = laws.filter(l => l.required);
  if (required.some(l => l.failures)) return archiveView();
  const extra = laws.filter(l => !l.required && !l.failures);
  let title = "Required checks", note = "The SK program must match its definition on every input.", links = "";
  if (data.symmetry) {
    title = "Square symmetry";
    note = "The search recovered all " + data.symmetry.total + " symmetries of the square. Each map is reversible and preserves the splice in either order. The definition checks the specific SK program shown here.";
    links = '<h2>Symmetry group of the square (D₄)</h2><p class="detailnote">The ' +
      '<a href="#rotate"><u>quarter turn ρ</u></a> and <a href="#swap"><u>reflection σ</u></a> generate all eight maps. ' +
      'On all four points, ρ⁴ = σ² = id and σρσ = ρ⁻¹.</p>' +
      '<a class="compare" href="square.html">Compose and invert the eight programs →</a>';
  } else if (op[0] === "right") {
    links = '<a class="compare" href="cycle.html">What can one mark on a cycle reveal? →</a>';
  } else if (op[0] === "splice") {
    links = '<a class="compare" href="groups.html">Explore two groups behind one splice →</a>';
  } else if (op[0] === "partial") {
    title = "Reading the inner program";
    note = "Here ⋆ combines the values carried by two programs. Set both inputs to the same value to see a program read itself.";
    links = '<a class="compare" href="#reader">See the shared multiplication table →</a>';
  } else if (data.reader) {
    title = "Shared multiplication laws";
    note = "D supplies a term d from outside the carrier. The last column uses only the program and two of its elements. H retrieves the stored value. J always returns e.";
    links = '<a class="compare" href="integers.html">How do two stream operations give the integers? →</a><br><a class="compare" href="streams.html">Can identical infinite sequences hide different programs? →</a><br><a class="compare" href="#partial">Let one program read another →</a><br><a class="compare" href="#zero">Compare with the group with zero →</a>';
  } else if (op[0] === "zero") {
    title = "Group with zero";
    note = "The two subsets keep their tables. Associativity forces a ⋆ z = z because multiplying by a twice must undo itself.";
    links = '<a class="compare" href="#carrier">Inspect the rejected candidate →</a>';
  } else if (data.models) {
    const group = op[0] === "group";
    title = group ? "Group axioms" : "Semilattice with identity";
    note = "All required laws must hold for every input. A single counterexample rejects the entire candidate.";
    links = group ? '<a class="compare" href="#idem">Require idempotence instead of inverses →</a>' :
      '<a class="compare" href="#group">Restore the inverse axiom →</a>';
  }
  return '<h2>' + title + ' <span class="tag">' + required.length + ' of ' + required.length + ' hold</span></h2>' +
    '<p class="detailnote">' + note + '</p>' + lawRows(required) +
    (extra.length ? '<h2>Other verified properties</h2>' + lawRows(extra) : '') +
    links;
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
  $("detail").innerHTML = tab === "archive" ? archiveView() : tab === "laws" ? lawsView() : tab === "table" ? tableView() : skView();
}
document.querySelectorAll("[data-tab]").forEach(b => b.onclick = () => {
  tab = b.dataset.tab;
  history.replaceState(null, "", "#" + op[0] + (tab === "archive" ? "/archive" : ""));
  renderTab();
});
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
