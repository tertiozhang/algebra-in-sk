"use strict";

(() => {
  const el = id => document.getElementById(id);
  const terms = Symbolic.numbers(SK_NUMBERS);
  const range = Array.from({length: SK_NUMBERS.limit + 1}, (_, i) => i);
  el("numberDefs").querySelector(".skline").textContent = [
    ...Object.keys(SK_NUMBERS.terms).map(k => k + " := " + Symbolic.write(terms[k])),
    ...range.map(i => i + " := " + Symbolic.write(terms.numeral(i)))
  ].join("\n");
  const left = el("firstNumber"), right = el("secondNumber");
  let mode = "add";
  for (const select of [left, right]) {
    for (const i of range) select.add(new Option(i, i));
    select.onchange = draw;
  }
  left.value = 2;
  right.value = 3;
  for (const button of el("numberModes").querySelectorAll("button")) {
    button.onclick = () => { mode = button.dataset.mode; draw(); };
  }
  for (const button of el("compareMethods").querySelectorAll("button")) {
    button.onclick = () => { mode = button.dataset.method; draw(); };
  }
  el("comparison").addEventListener("openExample", () => {
    left.value = right.value = 5;
    mode = "leq";
    draw();
    el("numberModes").scrollIntoView({block:"start"});
  });

  function draw() {
    const m = +left.value, n = +right.value;
    const run = Symbolic.arithmetic(SK_NUMBERS, mode, m, n);
    const comparing = mode === "leq" || mode === "via";
    const binary = comparing || ["add", "multiply", "subtract"].includes(mode);
    for (const b of el("numberModes").querySelectorAll("button"))
      b.setAttribute("aria-pressed", b.dataset.mode === (comparing ? "leq" : mode));
    el("prefix").textContent = {next:"N", pred:"P", zero:"Z"}[mode] || "";
    right.hidden = el("numberSign").hidden = !binary;
    el("numberSign").textContent = comparing ? "≤" : {add:"+", multiply:"×", subtract:"∸"}[mode] || "";
    el("numericResult").textContent = comparing ? (run.answer ? "Yes" : "No") :
      mode === "read" ? "" : "= " + run.answer;
    el("comparison").hidden = !comparing;
    el("orderDefs").hidden = !comparing && mode !== "subtract";
    if (comparing) {
      const trail = mode === "leq" ?
        Array.from({length:Math.min(m,n)+1}, (_,i) => (m-i) + " ≤ " + (n-i)) :
        Array.from({length:n+1}, (_,i) => Math.max(m-i,0));
      el("pairsLeft").textContent = trail.join("   →   ");
      for (const b of el("compareMethods").querySelectorAll("button")) {
        const key = [b.dataset.method, m, n].join("-");
        b.setAttribute("aria-pressed", b.dataset.method === mode);
        b.querySelector("span").textContent = SK_NUMBERS.cases[key][1] + " steps";
      }
    }
    const [rule, expression, meaning] = {
      read: ["0 := K I     1 := I     2 := N 1     3 := N 2     …", m + " f x",
        m === 0 ? "Zero leaves the starting point x alone." :
          "Count the occurrences of f around x. Each one represents a single action."],
      next: ["N := S B", "N " + m + " f x →* f (" + m + " f x)",
        "The successor adds one more f around the result."],
      zero: ["Z := S I (K 0)", "Z " + m + " f x →* " + m + " 0 f x",
        m === 0 ? "Yes. Zero repetitions leave f alone, so f acts once on x." :
          "No. The first 0 replaces f with I. Further repetitions still give I, so x stays put."],
      pred: ["P n →* n H D I", "P " + m + " f x →* " + m + " H D I f x",
        m === 0 ? "We keep zero at zero. No steps are taken." :
          "The first step changes the state but leaves the count at zero. Each later step adds one."],
      subtract: ["m ∸ n := n P m", n + " P " + m + " f x",
        "Apply the predecessor P " + times(n) + " to " + m + ". Once the count reaches zero it stays there."],
      leq: ["m T 0 (n T D)", m + " T 0 (" + n + " T D) f x",
        "Remove one step from each side until a side runs out. " +
        (m <= n ? "The left reaches zero, so we read 1 for yes." : "Only the right reaches zero, so we read 0 for no.")],
      via: ["Z (n P m)", "Z (" + n + " P " + m + ") f x",
        "Test the remaining count for zero. " + (m <= n ? "Nothing remains, so 1 means yes." :
          "The remainder is " + (m-n) + ", so 0 means no.")],
      add: ["m + n := A m n", "A " + m + " " + n + " f x →* " + m + " f (" + n + " f x)",
        "Start at x. Apply f " + times(n) + ", then apply it " + times(m) + " more."],
      multiply: ["m × n := B m n", "B " + m + " " + n + " f x →* " + m + " (" + n + " f) x",
        "Make one action that applies f " + times(n) + ". Repeat that action " + times(m) + "."]
    }[mode];
    el("numberRule").textContent = rule;
    const result = document.createElement("span");
    result.textContent = "→* " + run.path.at(-1);
    el("working").replaceChildren(expression + " ", result);
    el("countMeaning").textContent = meaning;
    el("stateStrip").hidden = el("predDefs").hidden = mode !== "pred";
    if (mode === "pred") {
      const states = ["D", ...Array.from({length:m}, (_, i) => i === 0 ? "Z" : "T " + i)];
      el("stateStrip").textContent = "States under H    " + states.join("  →  ") +
        "    ·    Read with I to get " + run.answer;
    }
    Symbolic.showSteps(el("numberSteps"), run);
  }
  function times(k) { return k === 1 ? "once" : k + " times"; }
  draw();

  const choiceMode = el("choiceMode"), choiceM = el("choiceM"), choiceN = el("choiceN");
  const probes = el("choiceProbes").querySelectorAll("button");
  let probe = "V6";
  for (const select of [choiceM, choiceN]) {
    for (const i of range) select.add(new Option(i, i));
    select.onchange = choose;
  }
  choiceM.value = 2;
  choiceN.value = 3;
  choiceMode.onchange = choose;
  for (const button of probes) {
    button.onclick = () => { probe = button.dataset.probe; choose(); };
  }
  function choose() {
    const mode = choiceMode.value, m = +choiceM.value, n = +choiceN.value;
    const run = Symbolic.choose(SK_NUMBERS, probe, mode, m, n);
    const place = m < n ? 0 : m === n ? 1 : 2;
    const [slots, expression, note] = {
      order: [[2, 1, 0], "Q " + m + " " + n + " 2", "The code is 2 for less, 1 for equal and 0 for greater."],
      equal: [[0, 1, 0], "Q " + m + " " + n + " 0", "Only a tie gives 1. Both other outcomes give 0."],
      pick: [["a", "b", "c"], "C " + m + " " + n + " a b c", "The letters a, b and c stand for any three terms. Only the chosen one survives."],
      min: [["m", "m", "n"], "C " + m + " " + n + " " + m + " " + m + " " + n, "Choose the left number unless the right one is smaller."],
      max: [["n", "n", "m"], "C " + m + " " + n + " " + n + " " + n + " " + m, "Choose the right number unless the left one is larger."]
    }[mode];
    el("choiceGrid").querySelectorAll("div").forEach((cell, i) => {
      cell.setAttribute("aria-current", i === place);
      cell.querySelector("b").textContent = slots[i];
    });
    const result = expression + (mode === "pick" ? "" : " f x") + " →* " + run.path.at(-1);
    el("choiceResult").textContent = m + [" < ", " = ", " > "][place] + n + "    ·    " + result +
      (mode === "pick" ? "" : "    ·    reads as " + run.answer);
    el("choiceMeaning").textContent = note;
    for (const b of probes) {
      const name = b.dataset.probe;
      b.setAttribute("aria-pressed", name === probe);
      b.querySelector("span").textContent =
        SK_NUMBERS.choice[name].cases[m * range.length + n][mode] + " steps";
    }
    el("choiceCost").textContent = m > n ?
      "The right side runs out first. The left endpoint is discarded, so both counts match." :
      "The left endpoint is used. Here the longer test V₇ saves three reductions.";
    Symbolic.showSteps(el("choiceSteps"), run);
  }
  choose();

  const parityN = el("parityN"), parityMode = el("parityMode");
  const tests = el("parityProbes").querySelectorAll("button");
  let parityProbe = "V6";
  for (let i = 0; i <= SK_NUMBERS.parity.limit; i++) parityN.add(new Option(i, i));
  parityN.value = 5;
  parityN.onchange = parityMode.onchange = parity;
  for (const button of tests) {
    button.onclick = () => { parityProbe = button.dataset.probe; parity(); };
  }
  function parity() {
    const mode = parityMode.value, n = +parityN.value, seed = +(mode === "even");
    const run = Symbolic.parity(SK_NUMBERS, parityProbe, mode, n);
    const readings = Array.from({length:n + 1}, (_, i) => (seed + i) % 2);
    el("parityTrack").textContent = readings.join(" → ");
    el("parityResult").textContent = "Is " + n + " " + mode + "? " + (run.answer ? "Yes" : "No");
    el("parityFormula").textContent = n + (parityProbe === "V6" ? " V₆ " : " V₇ ") +
      seed + " f x →* " + run.path.at(-1) + "   ·   reads as " + run.answer;
    const steps = SK_NUMBERS.parity[mode][n];
    for (const b of tests) {
      b.setAttribute("aria-pressed", b.dataset.probe === parityProbe);
      b.querySelector("span").textContent = steps[b.dataset.probe] + " steps";
    }
    el("parityCost").textContent = n === 0 ? "No flips. The starting number is the answer." :
      "V₇ saves 3 × " + n + " = " + (steps.V6 - steps.V7) + " SK steps.";
    Symbolic.showSteps(el("paritySteps"), run);
  }
  parity();

  const flipN = el("flipN"), flipMode = el("flipMode");
  const orders = el("flipOrders").querySelectorAll("button");
  let order = "inner";
  for (let i = 0; i <= SK_NUMBERS.parity.limit; i++) flipN.add(new Option(i, i));
  flipN.value = 12;
  flipN.onchange = flipMode.onchange = flip;
  for (const button of orders) {
    button.onclick = () => { order = button.dataset.order; flip(); };
  }
  function flip() {
    const mode = flipMode.value, n = +flipN.value;
    const run = Symbolic.flip(SK_NUMBERS, order, mode, n);
    const row = SK_NUMBERS.flip[mode][n];
    el("flipResult").textContent = n + " H " + +(mode === "even") + " f x →* " +
      run.path.at(-1) + "   ·   Is " + n + " " + mode + "? " + (run.answer ? "Yes" : "No");
    for (const b of orders) {
      const name = b.dataset.order;
      b.setAttribute("aria-pressed", name === order);
      b.querySelector("span").textContent = row[name].steps + " steps";
      b.querySelector("small").textContent = "Peak size " + row[name].peak;
    }
    const saved = row.outer.steps - row.inner.steps;
    el("flipCost").textContent = saved ?
      "Starting inside saves " + saved + " steps by finishing each flip before copying its result." :
      "Both orders take the same number of steps for this input.";
    Symbolic.showSteps(el("flipSteps"), run);
  }
  flip();

  const remN = el("remN"), remM = el("remM");
  for (let i = 0; i <= SK_NUMBERS.remainder.limit; i++) remN.add(new Option(i, i));
  for (let i = 1; i <= SK_NUMBERS.remainder.divisors; i++) remM.add(new Option(i, i));
  remN.value = 8;
  remM.value = 3;
  remN.onchange = remM.onchange = remainder;
  function remainder() {
    const n = +remN.value, m = +remM.value;
    const run = Symbolic.remainder(SK_NUMBERS, n, m);
    const r = run.answer, q = (n - r) / m;
    el("remResult").textContent = n + " mod " + m + " = " + r;
    el("remGroups").textContent = q + (q === 1 ? " full group" : " full groups") +
      " of " + m + ", with " + r + " left over.";
    const labels = run.cycle.map(t => t.replaceAll("(S K K)", "I").replace("S K K", "I"));
    el("remCycle").replaceChildren(...labels.map((t, i) => {
      const card = document.createElement("div"), count = document.createElement("b");
      count.textContent = i;
      card.append(count, t);
      card.setAttribute("aria-current", i === r);
      return card;
    }));
    el("remWalk").textContent = "Start at 0. " + run.history.join(" → ");
    el("remRead").textContent = "Rem " + n + " " + m + " f x →* " + run.path.at(-1);
    const options = labels.map((_, j) => {
      const i = m - 1 - j;
      let t = String(i);
      for (let k = 0; k < i; k++) t = "(K " + t + ")";
      return t;
    });
    el("remDecode").textContent = labels[r] + " " + options.join(" ") + " →* " + r;
    el("remTerm").textContent = run.closed;
    Symbolic.showSteps(el("remSteps"), run);
  }
  remainder();

  const divN = el("divN"), divM = el("divM");
  const readers = el("divModes").querySelectorAll("button");
  for (let i = 0; i <= SK_NUMBERS.remainder.limit; i++) divN.add(new Option(i, i));
  for (let i = 1; i <= SK_NUMBERS.remainder.divisors; i++) divM.add(new Option(i, i));
  divN.value = 7;
  divM.value = 3;
  let reader = 0;
  divN.onchange = divM.onchange = divide;
  readers.forEach((b, i) => { b.onclick = () => { reader = i; divide(); }; });
  function divide() {
    const n = +divN.value, m = +divM.value;
    const run = Symbolic.division(SK_NUMBERS, n, m, reader);
    const costs = SK_NUMBERS.division.rows[m-1][n], [a, b] = run.values;
    el("divBeans").replaceChildren();
    for (let i = 0; i < n; i += m) {
      const group = document.createElement("span");
      if (i + m > n) group.className = "partial";
      for (let j = i; j < i + m && j < n; j++) group.append(document.createElement("i"));
      el("divBeans").append(group);
    }
    el("divResult").textContent = reader === 0 ? n + " = " + a + " × " + m + " + " + b :
      (reader === 1 ? "Quotient = " : "Remainder = ") + a;
    readers.forEach((button, i) => {
      button.setAttribute("aria-pressed", reader === i);
      button.querySelector("span").textContent = costs[i] + " steps";
    });
    el("divCost").textContent = reader === 0 ?
      "One run gives both answers. Two separate runs take " + costs[1] + " + " + costs[2] +
      " = " + (costs[1]+costs[2]) + " steps." :
      "The reader discards the " + (reader === 1 ? "remainder" : "quotient") + " before fully reducing it.";
    const count = i => "(N ".repeat(i) + "0" + ")".repeat(i);
    el("divFormula").textContent = "DivMod " + n + " " + m + " " + ["h", "K", "(S K)"][reader] +
      " →* " + (reader ? count(a) : "h " + count(a) + " " + count(b));
    el("divTerm").textContent = run.closed;
    Symbolic.showSteps(el("divSteps"), run);
  }
  divide();

  const testN = el("testN"), testM = el("testM");
  const methods = el("testModes").querySelectorAll("button");
  for (let i = 0; i <= SK_NUMBERS.divisibility.limit; i++) {
    testN.add(new Option(i, i));
    testM.add(new Option(i, i));
  }
  testM.add(new Option("U or V · endless", "U"));
  testN.value = 8;
  testM.value = 12;
  let method = 0;
  testN.onchange = divisibility;
  testM.onchange = () => { method = 0; divisibility(); };
  methods.forEach((b, i) => { b.onclick = () => { method = i; divisibility(); }; });
  el("tryEndless").onclick = () => {
    testM.value = "U";
    method = 0;
    el("endlessInfo").open = false;
    divisibility();
  };
  function layers(depth) {
    el("layerPanel").hidden = !depth;
    const table = el("layerTable");
    table.replaceChildren();
    if (!depth) return;
    for (const name of ["Layer", "U", "V"]) {
      const row = table.insertRow();
      for (let i = 0; i <= depth; i++) {
        const cell = document.createElement(i && name !== "Layer" ? "td" : "th");
        if (!i) cell.scope = "row";
        else if (name === "Layer") cell.scope = "col";
        cell.textContent = !i ? name : name === "Layer" ? i : SK_NUMBERS.blocks[name.toLowerCase()][i-1];
        if (name === "V" && i && !(i & (i-1))) cell.className = "blockStart";
        row.append(cell);
      }
    }
  }
  function divisibility() {
    const n = +testN.value, m = testM.value === "U" ? null : +testM.value;
    const endless = m === null;
    const input = endless ? (method ? "V" : "U") : m;
    const names = endless ? ["U · single layers", "V · doubling blocks"] : ["Direct test", "Via remainder"];
    layers(endless && n ? n+1 : 0);
    const run = Symbolic.divides(SK_NUMBERS, n, m, method);
    const [firstCost, secondCost] = run.costs;
    const yes = run.result === "a";
    el("testResult").textContent = endless ? "The test returns " + run.result + " for " + input :
      "Does " + m + " divide " + n + "? " + (yes ? "Yes" : "No");
    el("testReason").textContent = endless ?
      (n ? "The test sees " + (n+1) + " successor layers and discards the rest. The branch b is the same one chosen for every finite m greater than " + n + "." :
      "Zero selects a without inspecting either input. No layer needs to be opened.") :
      m === 0 ? "Zero times any natural number is zero. This tests multiplication. No division by zero is performed." :
      yes ? n + " = " + m + " × " + (n / m) + ". Nothing remains." :
      m > n ? "Even one full group would need more than " + n + " objects." :
      (n % m) + (n % m === 1 ? " object remains." : " objects remain.");
    methods.forEach((button, i) => {
      button.firstChild.textContent = names[i];
      button.disabled = run.costs[i] == null;
      button.setAttribute("aria-pressed", method === i);
      button.querySelector("span").textContent = button.disabled ? "Unavailable" : run.costs[i] + " steps";
    });
    const winner = firstCost < secondCost ? (endless ? "U" : "The direct test") :
      (endless ? "V" : "The remainder method");
    const delta = Math.abs(firstCost-secondCost);
    el("testCost").textContent = secondCost == null ? "The remainder method needs a positive finite divisor." :
      !delta ? "The step counts are equal." : winner + " saves " + delta + (delta === 1 ? " step." : " steps.");
    el("testFormula").textContent = (method && !endless ? "Rem " + n + " " + m + " (K b) a" :
      "Test " + n + " " + input + " a b") + " →* " + run.result;
    el("testTerm").textContent = run.closed;
    Symbolic.showSteps(el("testSteps"), run);
  }
  divisibility();

  const sixTask = el("sixTask"), sixModes = el("sixModes").querySelectorAll("button");
  for (let n = 1; n < 6; n++) sixTask.add(new Option("Does 6 divide " + n + "?", n));
  let sixIndex = 0;
  sixTask.onchange = showSix;
  sixModes.forEach((b, i) => { b.onclick = () => { sixIndex = i; showSix(); }; });
  function showSix() {
    const task = +sixTask.value, depth = task ? task+1 : 6;
    const run = Symbolic.six(SK_NUMBERS, sixIndex, task);
    const rows = SK_NUMBERS.sixes, current = rows[sixIndex];
    const table = el("sixTable").tBodies[0];
    table.replaceChildren();
    rows.forEach(({factors, gaps, costs}, i) => {
      sixModes[i].setAttribute("aria-pressed", i === sixIndex);
      sixModes[i].querySelector("span").textContent = costs[task] + " steps";
      const tr = table.insertRow(), th = document.createElement("th");
      tr.classList.toggle("selected", i === sixIndex);
      th.scope = "row";
      th.textContent = factors.join(" × ");
      tr.append(th);
      gaps.forEach((gap, j) => {
        const td = tr.insertCell();
        td.textContent = gap;
        if (j >= depth) td.className = "skipped";
      });
    });
    const difference = rows[0].costs[task] - rows[1].costs[task];
    const faster = rows[+(difference > 0)].factors.join(" × ");
    el("sixCost").textContent = (task ? "No. " : "Both give six. ") +
      (difference ? faster + " saves " + Math.abs(difference) + " steps." : "The costs are equal.");
    const spent = current.gaps.slice(0, depth).reduce((a, b) => a+b, 0);
    el("sixReason").textContent = task ?
      "After " + depth + " actions we know the group is too big for " + task +
      ". The highlighted actions take " + spent + " steps in the selected row. The rest of the test adds " +
      (run.rules.length-spent) + " steps for either row." :
      "Each entry counts the steps to reveal one more action. Add the six entries to get the full cost. Try asking whether 6 divides 1.";
    const name = "B " + current.factors.join(" ");
    el("sixFormula").textContent = (task ? "Test " + task + " (" + name + ") a b" : name + " f x") + " →* " + run.answer;
    Symbolic.showSteps(el("sixSteps"), run);
  }
  showSix();

  const fiveTask = el("fiveTask"), fiveModes = el("fiveModes").querySelectorAll("button");
  let fiveIndex = 0;
  fiveTask.onchange = showFive;
  fiveModes.forEach((button, i) => { button.onclick = () => { fiveIndex = i; showFive(); }; });
  function showFive() {
    const task = fiveTask.selectedIndex, base = task+1;
    const run = Symbolic.five(SK_NUMBERS, fiveIndex, task);
    const data = SK_NUMBERS.fives, costs = data.map(row => row.costs[task]);
    const weights = data[0].gaps.map((_, i) => base**i);
    fiveModes.forEach((button, i) => {
      button.setAttribute("aria-pressed", i === fiveIndex);
      button.querySelector("span").textContent = costs[i] + " steps";
    });
    const diff = costs[0]-costs[1], winner = diff > 0 ? "Q" : "P";
    el("fiveCost").textContent = "Both give " + run.answer + ". " + (!diff ? "The costs are equal." :
      winner + " saves " + Math.abs(diff) + (Math.abs(diff) === 1 ? " step." : " steps."));
    const spent = powerTable("fiveTable", ["P", "Q"], data, weights, fiveIndex);
    const name = fiveIndex ? "Q" : "P";
    el("fiveReason").textContent = task ?
      "Each action repeats the remaining work " + (base === 2 ? "twice" : "three times") +
      ". Multiply each entry in row " + name + " by its copy count and add to get " + spent +
      " steps. The base adds " + (costs[fiveIndex]-spent) + " steps to either calculation." :
      "When you read five on its own, each cost is paid once. Each row adds up to 32.";
    el("fiveFormula").textContent = name + (task ? " " + base : "") + " f x →* f^" + run.answer + " x";
    Symbolic.showSteps(el("fiveSteps"), run);
  }
  showFive();

  function powerTable(id, names, data, weights, index) {
    const table = el(id).tBodies[0];
    table.replaceChildren();
    for (const [i, name] of [...names, "Copies"].entries()) {
      const tr = table.insertRow(), th = document.createElement("th");
      tr.classList.toggle("selected", index === i);
      th.scope = "row";
      th.textContent = name;
      tr.append(th);
      const values = i === 2 ? weights : data[i].gaps;
      for (const value of values) tr.insertCell().textContent = value;
    }
    return data[index].gaps.reduce((s, c, i) => s + c*weights[i], 0);
  }

  const nestedTask = el("nestedTask"), nestedModes = el("nestedModes").querySelectorAll("button");
  let nestedIndex = 0;
  nestedTask.onchange = showNested;
  nestedModes.forEach((b, i) => { b.onclick = () => { nestedIndex = i; showNested(); }; });
  function showNested() {
    const task = nestedTask.selectedIndex, data = SK_NUMBERS.nested;
    const run = Symbolic.nested(SK_NUMBERS, nestedIndex, task);
    const weights = [[1, 1, 1], [1, 2, 4], [1, 3, 9], [1, 17, 85]][task];
    const costs = data.map(row => row.costs[task]);
    nestedModes.forEach((button, i) => {
      button.setAttribute("aria-pressed", i === nestedIndex);
      button.querySelector("span").textContent = costs[i] + " steps";
    });
    const diff = costs[1]-costs[0], winner = diff > 0 ? "X" : "Y";
    const name = nestedIndex ? "Y" : "X";
    el("nestedCost").textContent = "Both give " + run.answer + ". " + winner + " saves " +
      Math.abs(diff) + (Math.abs(diff) === 1 ? " step." : " steps.");
    const spent = powerTable("nestedTable", ["X", "Y"], data, weights, nestedIndex);
    el("nestedReason").textContent = task ?
      "Multiply each cost in row " + name + " by its copy count and add to get " + spent +
      " steps. The rest of the calculation adds " + (costs[nestedIndex]-spent) + " steps to either row." :
      "Reading three pays each cost once. Now try a power, then a power of a power.";
    el("nestedFormula").textContent = name + ["", " 2", " 3", " 2 2"][task] +
      " f x →* f^" + run.answer + " x";
    Symbolic.showSteps(el("nestedSteps"), run);
  }
  showNested();

  const prefixTable = el("prefixTable"), prefixRows = SK_NUMBERS.prefixes;
  const prefixModes = el("prefixModes").querySelectorAll("button");
  let stopAt = 5, prefixIndex = 0;
  const stops = prefixRows[0].costs.map((_, j) => {
    const th = document.createElement("th"), button = document.createElement("button");
    th.scope = "col";
    button.textContent = j+1;
    button.setAttribute("aria-label", "Stop at action " + (j+1));
    button.onclick = () => { stopAt = j+1; showPrefix(); };
    th.append(button);
    prefixTable.tHead.rows[0].append(th);
    prefixRows.forEach((row, i) => {
      prefixTable.tBodies[0].rows[i].insertCell().textContent = row.costs[j];
    });
    return button;
  });
  prefixModes.forEach((b, i) => { b.onclick = () => { prefixIndex = i; showPrefix(); }; });
  function showPrefix() {
    const costs = prefixRows.map(row => row.costs[stopAt-1]);
    const gaps = prefixRows.map((row, i) => costs[i] - (row.costs[stopAt-2] || 0));
    stops.forEach((b, j) => b.setAttribute("aria-pressed", stopAt === j+1));
    prefixModes.forEach((button, i) => {
      button.setAttribute("aria-pressed", i === prefixIndex);
      button.querySelector("span").textContent = costs[i] + " steps";
      const cells = prefixTable.tBodies[0].rows[i].cells;
      for (let j = 1; j < cells.length; j++) {
        cells[j].classList.toggle("picked", j === stopAt);
        cells[j].classList.toggle("first", j === stopAt && costs[i] < costs[1-i]);
      }
    });
    const diff = costs[1]-costs[0];
    el("prefixLead").textContent = "Action " + stopAt + " adds " + gaps[0] +
      " steps for P and " + gaps[1] + " for Q. " + (diff === 0 ? "They are tied." :
      (diff > 0 ? "P" : "Q") + " leads by " + Math.abs(diff) + " steps.");
    el("prefixFormula").textContent = (prefixIndex ? "Q" : "P") +
      " 2 f x →* f^" + stopAt + (stopAt === 8 ? " x" : " (…)");
    const run = Symbolic.prefix(SK_NUMBERS, prefixIndex, stopAt);
    Symbolic.showSteps(el("prefixSteps"), run, run.rules.length-1);
  }
  showPrefix();

  const squareTarget = el("squareTarget"), squares = SK_NUMBERS.squares;
  const squareNames = ["Direct", "Gap A", "Gap B"];
  for (const n of squares.inputs) squareTarget.add(new Option(n, n));
  squareTarget.value = 50;
  el("squareTerms").textContent = ["Search D n Read m",
    ...squares.decoders.map((d, i) => "D (" + squareNames[i] + ") := " + d),
    "Read := " + Symbolic.write(squares.observer), "Search := " + squares.search].join("\n\n");
  function solveSquares() {
    const n = +squareTarget.value, table = el("squareRuns").tBodies[0];
    table.replaceChildren();
    const results = squareNames.map((_, i) => Symbolic.squares(SK_NUMBERS, i, n));
    const least = Math.min(...results.map(r => r.steps));
    const equations = new Set();
    results.forEach(({pair, steps}, i) => {
      const tr = table.insertRow(), th = document.createElement("th");
      th.scope = "row";
      th.textContent = squareNames[i];
      tr.append(th);
      tr.insertCell().textContent = pair ? "(" + pair.join(", ") + ")" : "None";
      if (pair) equations.add(pair[0] + "² + " + pair[1] + "² = " + n);
      const cost = tr.insertCell();
      cost.textContent = steps.toLocaleString("en-US");
      cost.classList.toggle("fewest", steps === least);
    });
    el("squareAnswers").textContent = [...equations].join("\n") || "No integer solution";
    el("squareWhy").textContent = (equations.size === 2 ?
      "Direct minimizes x. Gap minimizes the distance between x and y. Here they find different pairs." :
      (equations.size ? "Both coordinate systems find the same pair." :
        "All three searches exhausted the possible pairs. Signs cannot change a square.")) +
      " Gap A and Gap B differ only in how they add.";
  }
  squareTarget.onchange = solveSquares;
  solveSquares();

  const descent = SK_NUMBERS.descent, target = el("descentTarget"), goal = el("descentGoal");
  for (const n of descent.inputs) target.add(new Option(n, n));
  target.value = 50;
  el("descentTerms").textContent = ["k Fused Base a b n Read m", "a, b = Direct and Gap A in the chosen order",
    "Lift := " + descent.lift, "Fused := " + descent.fused, "Split := " + descent.split, "Base := " + descent.base].join("\n\n");
  function showDescent() {
    const n = +target.value, i = goal.selectedIndex;
    const original = Symbolic.squares(SK_NUMBERS, i, n);
    const runs = [original, Symbolic.descent(SK_NUMBERS, i, n, 1, true),
      ...descent.depths.map(k => Symbolic.descent(SK_NUMBERS, i, n, k))];
    const names = ["Original", "Split × 1", ...descent.depths.map(k => "Fused × " + k)];
    const best = Math.min(...runs.map(r => r.steps)), worst = Math.max(...runs.map(r => r.steps));
    const table = el("descentRuns").tBodies[0];
    table.replaceChildren();
    runs.forEach(({pair, steps}, j) => {
      if (String(pair) !== String(original.pair)) throw Error("Unexpected first pair");
      const row = table.insertRow(), th = document.createElement("th");
      th.scope = "row";
      th.textContent = names[j];
      row.append(th);
      const cell = row.insertCell();
      cell.style.setProperty("--length", (100 * steps / worst) + "%");
      cell.textContent = steps.toLocaleString("en-US");
      cell.classList.toggle("fewest", steps === best);
    });
    const pair = original.pair, show = pair => pair ? "(" + pair.join(", ") + ")" : "no solution";
    if (n % 2) {
      el("descentPath").textContent = n + " → " + show(pair);
      el("descentWhy").textContent = "The target is odd. Each extra layer repeats the parity check and passes the same problem on.";
    } else {
      const small = Symbolic.squares(SK_NUMBERS, 1-i, n/2).pair;
      el("descentPath").textContent = n + " → " + n/2 + " → " + show(small) + " → " + show(pair);
      el("descentWhy").textContent = small ?
        "For " + n/2 + ", find the " + (i ? "smallest x" : "closest pair") +
        ". Restore the answer with " + small[1] + " − " + small[0] + " = " + pair[0] +
        " and " + small[1] + " + " + small[0] + " = " + pair[1] + "." :
        "A solution of the original equation would give one for the smaller target.";
    }
    const winner = names[runs.findIndex(r => r.steps === best)];
    el("descentBest").textContent = winner + " uses the fewest steps here. " +
      (best === original.steps ? "Extra layers add work." :
      "It saves " + (original.steps-best).toLocaleString("en-US") + " steps over the original search.");
  }
  target.onchange = goal.onchange = showDescent;
  showDescent();

  const quarterTarget = el("quarterTarget");
  for (const [k] of SK_NUMBERS.quarters.rows) quarterTarget.add(new Option(4**k, k));
  quarterTarget.value = 3;
  el("quarterTerms").textContent = "Quarter (Search d) n Read m\n\nQuarter := " + SK_NUMBERS.quarters.term;
  function showQuarter() {
    const k = +quarterTarget.value, n = 4**k, table = el("quarterRuns").tBodies[0];
    const chain = Array.from({length:k+1}, (_, i) => 4**(k-i));
    el("quarterPath").textContent = chain.join(" → ");
    const runs = [0, 1].map(i => Symbolic.quarters(SK_NUMBERS, i, k));
    const shared = 40*n + k*k + 141*k;
    const predicted = [shared + 50 * 2**k + 554, shared + 146 * 2**k + 1404];
    table.replaceChildren();
    runs.forEach(({steps, pair}, i) => {
      if (!pair || pair[0] !== 0 || pair[1] !== 2**k) throw Error("Unexpected quarter result");
      const row = table.insertRow(), label = document.createElement("th");
      label.scope = "row";
      label.textContent = i ? "Closest pair" : "Smallest x";
      row.append(label);
      row.insertCell().textContent = predicted[i].toLocaleString("en-US");
      row.insertCell().textContent = steps.toLocaleString("en-US");
    });
    el("quarterAnswer").textContent = "Start with (0, 1) at the right. Double both entries " +
      (k === 1 ? "once" : k + " times") + " to get (" + runs[0].pair.join(", ") + ").";
    el("quarterCompare").textContent = runs.every((r, i) => r.steps === predicted[i]) ?
      "Both counts match. The solver receives only the target, with no depth setting." :
      "The observed counts disagree with the prediction.";
  }
  quarterTarget.onchange = showQuarter;
  showQuarter();

  const factors = SK_NUMBERS.guard, fc = el("factorBase"), fk = el("factorPower"), fm = el("factorMode");
  for (const c of factors.bases) fc.add(new Option(c, c));
  for (const k of factors.depths) fk.add(new Option(k, k));
  fc.value = 50;
  fk.value = 4;
  el("factorTerms").textContent = ["p := Pair c k", "j := Search d", "BaseOnly j p (K (K yes)) no",
    "Full j p Read m", "Pair := " + factors.pair, "Value := " + factors.evaluate,
    "BaseOnly := " + factors.baseOnly, "Full := " + factors.full].join("\n\n");
  function showFactors() {
    const c = +fc.value, k = +fk.value, n = c * 4**k;
    const {decision, answer} = Symbolic.factored(SK_NUMBERS, fm.selectedIndex, c, k);
    const fmt = v => v.toLocaleString("en-US");
    el("factorEquation").textContent = "x² + y² = " + c + " × 4" +
      String(k).split("").map(v => "⁰¹²³⁴⁵⁶⁷⁸⁹"[v]).join("") + " = " + fmt(n);
    el("factorYes").textContent = decision.verdict ? "Yes" : "No";
    el("factorDecision").textContent = fmt(decision.steps);
    el("factorPair").textContent = answer.pair ? "(" + answer.pair.join(", ") + ")" : "None";
    el("factorFull").textContent = fmt(answer.steps);
    el("factorReading").textContent = "Multiplying by four preserves solvability. The yes/no program skips k entirely. " +
      (decision.verdict ? "The full program multiplies each entry by " + fmt(2**k) + "." :
        "The full program passes a miss back through each layer.");
    el("factorBound").textContent = "Unary input · at least " + fmt(5*(n-1)+2) +
      " steps just to decide. This is a proved lower bound for a different input format. The table shows measured counts on (c, k).";
  }
  fc.onchange = fk.onchange = fm.onchange = showFactors;
  showFactors();

  const qPreset = el("qPreset"), qBase = el("qBase"), qPower = el("qPower");
  const questions = SK_NUMBERS.questions;
  const qButtons = Array.from({length:12}, (_, r) => {
    const b = document.createElement("button");
    b.type = "button";
    b.textContent = r;
    b.setAttribute("aria-label", "Remainder " + r);
    b.onclick = () => {
      b.setAttribute("aria-pressed", String(b.getAttribute("aria-pressed") !== "true"));
      qPreset.selectedIndex = 4;
      showQuestion();
    };
    el("qBits").append(b);
    return b;
  });
  function showQuestion() {
    const bits = qButtons.map(b => b.getAttribute("aria-pressed") === "true");
    const kind = Symbolic.questionKind(bits), [u, v, w] = questions.counts;
    const count = [u, v-u, w-v, 4096-w][kind];
    el("qClass").textContent = ["Every base can skip k.", "For every base the answer settles by k = 1. Some need that first step.",
      "For every base the answer settles by k = 2. Some need both steps.",
      "Some bases require the whole exponent. Remainders 4 and 8 disagree."][kind] +
      " " + count.toLocaleString("en-US") + " of 4,096 questions share this behavior.";
    const c = +qBase.value, k = +qPower.value;
    const {verdict, steps} = Symbolic.question(SK_NUMBERS, bits, c, k);
    const seq = el("qSequence"), base = Symbolic.squares(SK_NUMBERS, 0, c).pair;
    seq.replaceChildren();
    if (base) {
      for (let i = 0; i < 6; i++) {
        const r = base[1] * 2**i % 12;
        const tile = document.createElement("div");
        const digit = document.createElement("b");
        digit.textContent = r;
        tile.append("k = " + i, digit, bits[r] ? "Yes" : "No");
        if (bits[r]) tile.className = "accepted";
        if (k === i) tile.setAttribute("aria-current", "true");
        seq.append(tile);
      }
    }
    el("qResult").textContent = (verdict ? "Yes" : "No") + " at k = " + k +
      " · " + steps.toLocaleString("en-US") + " SK steps";
    el("qWhy").textContent = base ? "At k = 0 the pair is (" + base.join(", ") +
      "). Each tile shows the next value of y modulo 12." +
      (kind === 3 && c === 9 ? " Here y reaches remainder 0, so the answer settles even though it can alternate for other bases." : "") :
      "The base has no solution. The program skips both the remainder table and the exponent.";
  }
  function setQuestion() {
    const preset = questions.presets[qPreset.selectedIndex];
    qButtons.forEach((b, r) => b.setAttribute("aria-pressed", String(preset.includes(r))));
    showQuestion();
  }
  for (const k of [0, 1, 2, 3, 4, 5, 6, 12, 24]) qPower.add(new Option(k, k));
  qPower.value = 4;
  qPreset.selectedIndex = 2;
  qPreset.onchange = setQuestion;
  qBase.onchange = qPower.onchange = showQuestion;
  setQuestion();

  const ordGrid = el("ordGrid"), ordBits = Array(144).fill(false), ordCells = [];
  const ordLabels = SK_NUMBERS.orders.classes;
  for (let x = -1; x < 12; x++) {
    for (let y = -1; y < 12; y++) {
      if (x < 0 || y < 0) {
        const label = document.createElement("span");
        label.textContent = x === y ? "x/y" : Math.max(x, y);
        ordGrid.append(label);
        continue;
      }
      const i = 12*x+y, button = document.createElement("button");
      button.type = "button";
      button.title = "(" + x + ", " + y + ")";
      button.setAttribute("aria-label", "Pair " + x + ", " + y);
      button.onclick = () => { ordBits[i] = !ordBits[i]; showOrders(); };
      ordGrid.append(button);
      ordCells.push(button);
    }
  }
  function showOrders() {
    const {n, first, results} = Symbolic.compareOrders(SK_NUMBERS, ordBits);
    const selected = new Set(ordLabels.filter((_, i) => ordBits[i]));
    const missing = ordLabels.filter((v, i) => selected.has(v) && !ordBits[i]).length;
    const count = ordBits.filter(Boolean).length;
    ordCells.forEach((b, i) => {
      b.setAttribute("aria-pressed", String(ordBits[i]));
      b.classList.remove("observed");
    });
    const stable = first === null;
    el("ordAnswer").textContent = stable ? "Both orders agree for every n" :
      "First disagreement at n = " + n.toLocaleString("en-US");
    const detail = el("ordDetail");
    detail.replaceChildren();
    if (stable) detail.append("Example at n = " + n.toLocaleString("en-US"));
    results.forEach(({pair, verdict, steps}, i) => {
      const row = document.createElement("div"), title = document.createElement("b");
      const residues = pair.map(v => v % 12);
      ordCells[12*residues[0] + residues[1]].classList.add("observed");
      title.textContent = (i ? "Closest pair" : "Smallest x") + (verdict ? " · Yes" : " · No");
      row.append(title, "(" + pair.join(", ") + ") → (" + residues.join(", ") + ")",
        document.createElement("br"), steps.toLocaleString("en-US") + " SK steps to read");
      detail.append(row);
    });
    el("ordFill").disabled = !missing;
    el("ordPrompt").textContent = count + " of 144 selected. " + (missing ?
      "Complete groups adds " + missing + " more to guarantee agreement." :
      "Only whole groups are selected. Try toggling one square.");
  }
  function chooseOrderCell(i) {
    ordBits.fill(false);
    if (i >= 0) ordBits[i] = true;
    showOrders();
  }
  el("ordClear").onclick = () => chooseOrderCell(-1);
  el("ordEarly").onclick = () => chooseOrderCell(3*12 + 4);
  el("ordLate").onclick = () => chooseOrderCell(9*12 + 2);
  el("ordFill").onclick = () => {
    const active = new Set(ordLabels.filter((_, i) => ordBits[i]));
    ordLabels.forEach((v, i) => { ordBits[i] = active.has(v); });
    showOrders();
  };
  chooseOrderCell(9*12 + 2);

  const pellData = SK_NUMBERS.pell, pellMod = el("pellMod"), pellSeed = el("pellSeed");
  pellData.cutoffs.forEach((_, i) => pellMod.add(new Option(i+1, i+1)));
  pellData.seeds.forEach(([x,y,p,q], i) =>
    pellSeed.add(new Option("(" + x + ", " + y + ") and (" + p + ", " + q + ")", i)));
  pellMod.value = 4;
  pellSeed.value = 2;
  const pellRuns = pellData.rows.map(([i,k]) => ({i, k, ...Symbolic.pellStep(SK_NUMBERS, pellData.seeds[i], k)}));
  el("pellTerms").textContent = ["s = p + q", "w = s + 2y", "(x, y, p, q) → (x, 3y + 2s, p + w, q + w)",
    "Four = " + pellData.four, "Lift = " + pellData.lift].join("\n");
  function showPell() {
    const m = +pellMod.value, groups = m % 2 ? m : 3*m/2, i = +pellSeed.value;
    const fmt = n => n.toLocaleString("en-US");
    el("pellStats").textContent = m === 1 ? "1 cell − 1 group = 0 comparisons" :
      fmt(m*m) + " cells − " + groups + " groups = " +
      fmt(m*m-groups) + (m*m-groups === 1 ? " comparison" : " comparisons");
    el("pellLimit").textContent = m === 1 ? "The only cell forms its own group." :
      "The latest possible first disagreement is at n = " + fmt(pellData.cutoffs[m-1]) +
      ". This target comes from the integer search.";
    const body = el("pellRows").tBodies[0], seed = pellData.seeds[i];
    body.replaceChildren();
    let story = "";
    for (const {k, values, steps} of pellRuns.filter(r => r.i === i)) {
      const [x, y, p, q] = values, row = body.insertRow(), head = document.createElement("th");
      head.scope = "row";
      head.textContent = k;
      row.append(head);
      const same = values.every((v, j) => (v - seed[j]) % m === 0);
      if (same && k) row.className = "returned";
      row.insertCell().textContent = "(" + x + ", " + y + ")";
      row.insertCell().textContent = "(" + p + ", " + q + ")";
      row.insertCell().textContent = fmt(steps);
      story = "At step " + k + ", both sums equal " + fmt(x*x + y*y) + ". The cells modulo " + m +
        " are (" + x%m + ", " + y%m + ") and (" + p%m + ", " + q%m + "). " +
        (same ? "Both starting cells have returned." : "This row differs from the starting cells.");
    }
    el("pellStory").textContent = story + " Green rows mark a simultaneous return.";
  }
  pellMod.onchange = pellSeed.onchange = showPell;
  showPell();

  const starCase = el("starCase"), starCell = a => "(" + a.join(", ") + ")";
  SK_NUMBERS.stars.forEach(({a, b, m}, i) =>
    starCase.add(new Option("Mod " + m + " · " + starCell(a) + " and " + starCell(b), i)));
  function showStar() {
    const {a, b, m, divisor, delta, edges} = Symbolic.starExample(SK_NUMBERS, +starCase.value);
    const direct = edges.length === 1;
    el("starTitle").textContent = ["Different groups", "One equation is enough", "Two equations are necessary"][edges.length];
    el("starReason").textContent = "The sums of squares differ by " + delta +
      ". The direct test uses " + m + " × gcd(" + [m, ...a.map(x => 2*x), ...b.map(x => 2*x)].join(", ") +
      ") = " + divisor + ". " + delta + (direct ? " is" : " is not") + " divisible by " + divisor + ".";
    el("starPath").textContent = edges.length === 2 ?
      starCell(a) + " → " + starCell(edges[0].to) + " ← " + starCell(b) :
      starCell(a) + (direct ? " → " : " ≠ ") + starCell(b);
    const box = el("starExpanded");
    box.replaceChildren();
    for (const {seed, k, n, values, from, to} of edges) {
      const item = document.createElement("div");
      item.className = "skline";
      const [x, y, p, q] = values;
      item.textContent = starCell(from) + " → " + starCell(to) + "\n" +
        "Start " + starCell(seed) + " · " + k + " lifts\n" + x + "² + " + y + "²\n= " +
        p + "² + " + q + "²\n= " + n;
      box.append(item);
    }
    if (!edges.length) box.textContent = "The two norms differ even modulo " + m + ", so no chain can exist.";
    let note = ["Even a chain is impossible. Each link preserves the sum of squares modulo " + m + ".",
      "The displayed construction gives n = " + (edges[0]?.n ?? 0n).toLocaleString("en-US") + ".",
      "Each cell can meet the middle cell directly. Any question that treats both links consistently must give all three cells the same answer."][edges.length];
    if (m === 4) {
      const e = edges[0], sk = Symbolic.pellStep(SK_NUMBERS, e.seed, e.k);
      if (String(sk.values) !== String(e.values)) throw Error("Lift mismatch");
      note += " Reading all four numbers takes " + sk.steps.toLocaleString("en-US") + " SK steps.";
    }
    el("starNote").textContent = note;
  }
  starCase.onchange = showStar;
  const rewindCase = el("rewindCase");
  SK_NUMBERS.rewind.rows.forEach(({m, goal}, i) => rewindCase.add(new Option(
    "Mod " + m + " · " + starCell(goal.slice(0,2)) + " and " + starCell(goal.slice(2)), i)));
  function showRewind() {
    const r = Symbolic.rewindExample(SK_NUMBERS, +rewindCase.value);
    const fmt = n => n.toLocaleString("en-US");
    const count = r.k + (r.k === 1 ? " step" : " steps");
    const [x,y,p,q] = r.forward.values;
    el("rewindBack").textContent = "Back " + count + " from " + starCell(r.goal) +
      " to " + starCell(r.back.values) + " modulo " + r.m + ".";
    el("rewindForward").textContent = "Lift " + starCell(r.start) + " forward by " + count +
      " to get " + starCell(r.forward.values) + ".";
    el("rewindEquation").textContent = x + "² + " + y + "² = " + p + "² + " + q + "² = " + fmt(r.n);
    el("rewindCost").textContent = "SK reductions with readout · Backward " + fmt(r.back.steps) +
      " · Forward " + fmt(r.forward.steps);
    el("rewindOld").textContent = "The original construction gives n = " + fmt(r.previous) +
      ". Planning backward gives n = " + fmt(r.n) + ". " +
      (r.k ? "A smaller target need not take fewer SK steps." : "The starting pairs already win both searches.");
  }
  rewindCase.onchange = showRewind;
  showRewind();
  el("rewindTerm").textContent = "Rewind = " + SK_NUMBERS.rewind.term;

  const winTarget = el("winTarget"), winWidth = el("winWidth"), winCache = new Map();
  SK_NUMBERS.windows.forEach(({n}) => winTarget.add(new Option(n, n)));
  function showWindow() {
    const n = +winTarget.value, width = +winWidth.value;
    if (!winCache.has(n))
      winCache.set(n, [0, 1].map(i => Symbolic.squares(SK_NUMBERS, i, n)));
    const runs = winCache.get(n), tests = Symbolic.squareWindow(n, width);
    tests.forEach(({trials, pair}, i) => {
      if (pair && String(pair) !== String(runs[i].pair)) throw Error("Square check disagrees");
      el("winTrials" + i).textContent = trials.map(({t, y, rest, x, exact}) =>
        t + " − " + y + "² = " + rest + (exact ? " = " + x + "²" : " · no match")).join("\n");
      el("winProof" + i).textContent = pair ? "Certified " + starCell(pair) : "Still open";
      el("winSK" + i).textContent = "SK found " + starCell(runs[i].pair) + " in " +
        runs[i].steps.toLocaleString("en-US") + " steps.";
    });
    el("winNote").textContent = tests.every(t => t.pair) ?
      "Both short checks now agree with the complete searches. The first match wins because each scan starts at the largest possible square." :
      "A short check ran out of room. The SK answers are still valid. Increase the number of squares to see the missing proof.";
  }
  winTarget.onchange = winWidth.onchange = showWindow;
  const gridN = el("gridN"), gridOrder = el("gridOrder");
  SK_NUMBERS.grids.examples.forEach(({n}) => gridN.add(new Option(n, n)));
  function showGrid() {
    const n = +gridN.value, i = gridOrder.selectedIndex;
    const [plain, skip] = [false, true].map(f => Symbolic.gridSearch(SK_NUMBERS, i, n, f));
    if (String(plain.pair) !== String(skip.pair)) throw Error("Different first answers");
    const rules = ["x and the gap must both be even.", "the gap must be odd.",
      "x must be odd and the gap even.", "no two squares can add to this remainder."];
    el("gridRule").textContent = n + " leaves " + n%4 + " on division by 4, so " + rules[n%4];
    const body = el("gridRuns").tBodies[0];
    body.replaceChildren();
    [plain, skip].forEach(({pair, trace, steps}, j) => {
      const row = body.insertRow(), label = document.createElement("th");
      label.scope = "row";
      label.textContent = j ? "Mod 4" : "Original";
      row.append(label);
      row.insertCell().textContent = pair ? starCell(pair) : "None";
      row.insertCell().textContent = trace.length;
      row.insertCell().textContent = steps.toLocaleString("en-US");
      el("gridPath" + j).textContent = trace.map(starCell).join(" → ") || "No point visited";
    });
    el("gridStory").textContent = !skip.trace.length ?
      "The selector discards the search program before it tries a single pair." :
      (skip.steps > plain.steps ? (n ? "Fewer probes, more SK steps. The coordinate arithmetic costs more than the saved probes." :
        "Both programs try the origin. The selector adds work here.") :
        "The first answer stays the same. The new coordinates save " +
        (plain.steps-skip.steps).toLocaleString("en-US") + " SK steps, including selection and readout.");
    el("gridTerm").textContent = "Plan = " + SK_NUMBERS.grids.terms[i];
  }
  gridN.onchange = gridOrder.onchange = showGrid;
  showGrid();
  const bracketN = el("bracketN"), bracketLast = el("bracketLast");
  SK_NUMBERS.brackets.examples.forEach(({n}) => bracketN.add(new Option(n, n)));
  el("bracketTerm").textContent = SK_NUMBERS.brackets.cut;
  function showBrackets() {
    const n = +bracketN.value, open = bracketLast.selectedIndex === 1;
    const runs = [false, true].map(r => Symbolic.brackets(SK_NUMBERS, n, r, open));
    const body = el("bracketRuns").tBodies[0];
    body.replaceChildren();
    runs.forEach(({pending, pair, steps}, i) => {
      const row = body.insertRow(), label = document.createElement("th");
      label.scope = "row";
      label.textContent = i ? "U ⋄ (W ⋄ V)" : "(U ⋄ W) ⋄ V";
      row.append(label);
      row.insertCell().textContent = pending ? "Needs V" : pair ? starCell(pair) : "No solution";
      row.insertCell().textContent = steps.toLocaleString("en-US");
    });
    const [l, r] = runs;
    if (!l.pending && !r.pending && String(l.pair) !== String(r.pair)) throw Error("Answers disagree");
    el("bracketStory").textContent = open ?
      (l.pending ? "Both need V. A missing input leaves the answer open." :
       r.pending ? "Only the left grouping finishes. The right grouping asks for V. Its step count stops at that request." :
       "Both discard V. Neither needs to know what is in the hole.") :
      (l.steps === r.steps ? "The same result in exactly the same number of steps. Try leaving V blank." :
       (l.steps < r.steps ? "The left grouping saves " : "The right grouping saves ") +
       Math.abs(l.steps-r.steps).toLocaleString("en-US") + " SK steps. Leave V blank to see which grouping needs it.");
  }
  bracketN.onchange = bracketLast.onchange = showBrackets;
  showBrackets();
  const permTools = Symbolic.permutationTools(SK_NUMBERS);
  const leftSize = el("routeLeft"), rightSize = el("routeRight"), diagram = el("routeDiagram");
  for (const picker of [leftSize, rightSize]) for (let n = 1; n <= 4; n++) picker.add(new Option(n, n));
  leftSize.value = 2;
  rightSize.value = 3;
  for (const name of ["block", "parity"]) el(name+"SK").textContent = SK_NUMBERS.permutations[name];
  const parityName = odd => odd ? "odd" : "even";
  function showBlocks() {
    const m = +leftSize.value, n = +rightSize.value;
    const {row, inv, odd, product} = permTools.block(m, n);
    diagram.replaceChildren();
    const width = Math.max(row.length, 5)*64;
    const x = i => width/2 + (i-(row.length-1)/2)*64;
    diagram.setAttribute("viewBox", "0 0 " + width + " 188");
    diagram.setAttribute("aria-label", "Labels in increasing order become " + row.join(", ") + ", " + inv + " crossings");
    function draw(name, attrs, text) {
      const node = document.createElementNS("http://www.w3.org/2000/svg", name);
      for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, v);
      if (text !== undefined) node.textContent = text;
      diagram.append(node);
    }
    const color = label => label <= m ? "#5146cf" : "#087663";
    row.forEach((label, i) => {
      draw("line", {x1:x(label-1), y1:25, x2:x(i), y2:163, stroke:color(label), "stroke-width":3, opacity:.78});
    });
    row.forEach((label, i) => {
      for (const [cx, cy] of [[x(label-1), 25], [x(i), 163]]) {
        draw("circle", {cx, cy, r:19, fill:color(label)});
        draw("text", {x:cx, y:cy+6}, label);
      }
    });
    el("routeMath").textContent = "Inv(" + row.join(" ") + ") = " + inv + "   ·   " + parityName(odd) +
      "\nB " + m + " " + n + " reads as " + product + " = " + m + " × " + n;
  }
  leftSize.onchange = rightSize.onchange = showBlocks;
  showBlocks();
  const routeSteps = [], routeButtons = el("routeButtons").querySelectorAll("button");
  function showRoute() {
    const {row, inv, odd} = permTools.swaps(4, routeSteps);
    el("routeHistory").textContent = "Final row   " + row.join("  ") + "\nSwaps       " +
      routeSteps.length + "\nInversions  " + inv + "   ·   " + parityName(odd);
    routeButtons.forEach((button, i) => button.disabled = i < 3 && routeSteps.length >= 12);
  }
  routeButtons.forEach((button, i) => button.onclick = () => {
    if (i === 3) routeSteps.length = 0;
    else routeSteps.push(i);
    showRoute();
  });
  showRoute();

  (()=>{
    const {rank,ones,seek,stop}=Symbolic.factoradicTools(SK_NUMBERS);
    function cards(label,row,highlight) {
      const line=document.createElement("div"), title=document.createElement("span");
      line.className="factLine";
      title.textContent=label;
      line.append(title);
      row.forEach((x,i)=>{
        const tile=document.createElement(highlight(i,x)?"strong":"span");
        tile.textContent=x;
        line.append(tile);
      });
      return line;
    }
    function picker(id,choices,initial,render) {
      const select=el(id);
      for(const name of choices) select.add(new Option(name,name));
      select.value=initial;
      select.onchange=()=>render(select.value);
      select.onchange();
    }
    picker("factRank",Array.from({length:24},(_,i)=>i),17,n=>{
      const {digits,picks,restored,value}=rank(+n);
      el("factEquation").textContent=value+" = "+digits[0]+" × 1 + "+digits[1]+" × 2 + "+
        digits[2]+" × 6. Skip "+[...digits].reverse().join(", ")+", then take the last card.";
      el("factCards").replaceChildren(cards("Deal",picks,()=>true),cards("Undo",restored,()=>false));
    });
    picker("factOnes",Array.from({length:11},(_,i)=>i+1),5,n=>{
      const {picks}=ones(+n);
      el("factShift").replaceChildren(cards("Deal",picks,(_,x)=>x===1));
    });
    picker("factWanted",["123","132","213","231","312","321"],"312",s=>{
      const {m,skips,picks}=seek([...s].map(Number),3);
      el("factAddress").textContent="Skip "+skips.join(", ")+". The digits "+[...skips].reverse().join("")+
        " end at position "+m+" in the three-digit stage, counting from the start of the stream.";
      el("factHead").replaceChildren(cards("Open "+m,[...picks.slice(0,7),"…"],i=>i<3));
    });
    el("factAgain").textContent="Open 102 begins with "+stop(102).slice(0,6).join(", ")+", …";
    el("factTerms").textContent=Object.entries(SK_NUMBERS.factoradic).map(([k,t])=>k+" := "+t).join("\n");
  })();

  (()=>{
    const inspect=Symbolic.fractionDigitTools(SK_NUMBERS);
    const source=el("ffSource"), index=el("ffIndex");
    for(const i of [1,2,3,4,5,6,7,8,14,15,51,1203]) index.add(new Option(i,i));
    index.value="51";
    function display() {
      const [q,a,c]=source.value.split(",").map(Number);
      const target=Number(index.value);
      const {first,n,j,base,step,digit,digits,rank,cards}=inspect(q,a,c,target);
      el("ffStrip").replaceChildren(...digits.map((d,i)=>{
        const tile=document.createElement(i+1===target?"strong":"span");
        tile.textContent=d;
        tile.title="Position "+(i+1)+", weight 1/"+(i+2)+"!";
        return tile;
      }));
      el("ffAlso").textContent="First three digits as a rank: "+rank+
        ". As a deal: "+cards.join(", ")+".";
      el("ffAnswer").textContent="Digit "+target+" is "+digit;
      let explanation="Jumps of "+q+" are safe from position "+first+". ";
      if(j) explanation+="Start at digit "+n+" and add the incoming remainder "+step+
        " for each jump. "+base+" + "+j+" × "+step+" = "+digit+".";
      else explanation+="This digit is read directly.";
      if(!c) explanation+=" All digits from position "+first+" onward are zero.";
      el("ffJump").textContent=explanation;
    }
    el("ffTerms").textContent=Object.entries(SK_NUMBERS.fractionDigits).map(([k,t])=>k+" := "+t).join("\n");
    source.onchange=index.onchange=display;
    display();
  })();

  const countRings = Symbolic.necklaceTools(SK_NUMBERS);
  const beadCount = el("beadCount"), beadShift = el("beadShift");
  for (const key of ["turn", "fix", "neck"]) el(key+"SK").textContent = SK_NUMBERS.necklaces[key];
  for (let i = 2; i <= 6; i++) beadCount.add(new Option(i, i));
  beadCount.value = 4;
  function showRings() {
    const n = +beadCount.value, gallery = el("beadGallery");
    const {positions, counts, total} = countRings(2, n);
    beadShift.replaceChildren();
    positions.forEach((_, j) => beadShift.add(new Option(j, j)));
    beadShift.value = Math.floor(n/2);
    gallery.replaceChildren();
    // Enumerate small drawings independently of the SK count.
    const cards = new Map();
    for (let i = 0; i < 2**n; i++) {
      const word = i.toString(2).padStart(n, "0").replaceAll("0", "A").replaceAll("1", "B");
      const rows = positions.map(p => p.map(k => word[k-1]).join(""));
      if (rows.some(v => v < word)) continue;
      const card = document.createElement("div"), size = new Set(rows).size;
      const ring = document.createElementNS("http://www.w3.org/2000/svg", "svg");
      ring.setAttribute("viewBox", "0 0 100 100");
      ring.setAttribute("aria-hidden", "true");
      function circle(x, y, r, fill, stroke) {
        const c = document.createElementNS(ring.namespaceURI, "circle");
        for (const [k, v] of Object.entries({cx:x, cy:y, r, fill, stroke, "stroke-width":2}))
          c.setAttribute(k, v);
        ring.append(c);
      }
      circle(50, 50, 34, "none", "#b1b9ce");
      Array.from(word).forEach((letter, k) => {
        const angle = 2*Math.PI*k/n;
        circle(50+34*Math.sin(angle), 50-34*Math.cos(angle), 13,
               letter === "A" ? "#5146cf" : "#eea42d", "white");
      });
      const label = document.createElement("b"), status = document.createElement("span");
      label.textContent = word;
      card.append(ring, label, status);
      gallery.append(card);
      cards.set(word, {card, status, size, rows});
    }
    if (cards.size !== total) throw Error("Gallery disagrees with the SK count");
    el("beadMath").textContent = "(" + counts.join(" + ") + ") ÷ " + n + " = " + total +
      " necklaces\nNeck 2 " + n + "  ⇒  quotient " + total + ", remainder 0";
    function highlight() {
      const j = +beadShift.value;
      let fixed = 0;
      for (const [word, {card, status, size, rows}] of cards) {
        const same = rows[j] === word;
        if (same) fixed += size;
        card.classList.toggle("fixedRing", same);
        status.textContent = size + (size === 1 ? " row" : " rows") + (same ? " · fixed" : "");
      }
      if (fixed !== counts[j]) throw Error("Fixed rows disagree with Fix");
      el("beadCaption").textContent = "Shift " + j + " leaves " + fixed + " of " + counts[0] +
        " rows unchanged. Add the row counts on the highlighted cards.";
    }
    beadShift.onchange = highlight;
    highlight();
  }
  beadCount.onchange = showRings;
  showRings();

  const readPascal = Symbolic.pascalTools(SK_NUMBERS);
  const pascalN = el("pascalN");
  for (let i = 2; i <= 9; i++) pascalN.add(new Option(i, i));
  pascalN.value = 6;
  el("pascalSK").textContent = SK_NUMBERS.pascal.pascal;
  el("factorPairSK").textContent = SK_NUMBERS.pascal.split;
  function showPascal() {
    const n = +pascalN.value, {entries, p, r} = readPascal(n);
    const strip = el("pascalStrip"), orbit = el("pascalOrbit");
    strip.replaceChildren();
    entries.forEach(({coefficient, residue}, j) => {
      const col = document.createElement("div");
      col.setAttribute("role", "listitem");
      const label = document.createElement("span"), count = document.createElement("b");
      const rem = document.createElement("span");
      label.textContent = "Col " + j;
      count.textContent = coefficient;
      rem.textContent = j === 0 ? "Skip" : "Rem " + residue;
      if (j === p) col.className = "firstResidue";
      col.append(label, count, rem);
      strip.append(col);
    });
    el("pascalAnswer").textContent = "Column " + p + " × remainder " + r + " = " + n +
      "\nFactor " + n + "  ⇒  (" + p + ", " + r + ")";
    el("pascalWhy").textContent = (p === n
      ? "Only the right edge breaks divisibility. " + n + " is prime."
      : "The first break is inside the row. The least prime factor of " + n + " is " + p + ".") +
      " Choose " + p + " positions out of " + n + ". The purple dots show the chosen positions.";
    orbit.replaceChildren();
    for (let i = 0; i < r; i++) {
      const line = document.createElement("div"), marked = [];
      for (let j = 0; j < n; j++) {
        const dot = document.createElement("span");
        if (j % r === i) {
          dot.className = "marked";
          marked.push(j+1);
        }
        line.append(dot);
      }
      line.setAttribute("role", "img");
      line.setAttribute("aria-label", "Chosen positions " + marked.join(", "));
      orbit.append(line);
    }
  }
  pascalN.onchange = showPascal;
  showPascal();

  const pgPrepare = Symbolic.pascalGcdTools(SK_NUMBERS), pgData = SK_NUMBERS.pascalGcd;
  const pgRow = el("pgRow"), pgGrid = el("pgGrid"), pgTrack = el("pgTrack");
  for (const item of pgData.examples) pgRow.add(new Option(item.n,item.n));
  let pgPlan, pgSet;
  function pgDraw(cols) {
    pgSet = new Set(cols);
    const trace = pgPlan.trace(pgSet), done = trace.at(-1) === pgPlan.end;
    for (const btn of pgGrid.children)
      btn.setAttribute("aria-pressed",String(pgSet.has(+btn.textContent)));
    const count = pgSet.size, best = pgPlan.shortest.length;
    el("pgChain").textContent = "GCD   " + trace.join(" → ") + "   ·   " + count +
      (count === 1 ? " column" : " columns") +
      (done ? (count === best ? " · Shortest possible" : " · Target reached") : " · Keep going");
    el("pgAnswer").classList.toggle("complete",done);
    const picks = pgPlan.columns.filter(c => pgSet.has(c.j));
    el("pgDetail").textContent = "Selected entries   " +
      picks.map(c => "C(" + pgRow.value + ", " + c.j + ") = " + c.entry).join("   ·   ");
  }
  function pgChange() {
    const row = pgData.examples.find(r => r.n === +pgRow.value);
    pgPlan = pgPrepare(row);
    el("pgTarget").textContent = "Whole row GCD   " + pgPlan.end;
    pgGrid.replaceChildren();
    pgTrack.replaceChildren();
    for (const {j,before,g,entry} of pgPlan.columns) {
      if (j === 1 || g !== before) {
        if (j > 1) pgTrack.append("→");
        const tile = document.createElement("div"), label = document.createElement("span");
        const result = document.createElement("b");
        label.textContent = "Column " + j;
        result.textContent = g;
        tile.append(label,result);
        pgTrack.append(tile);
      }
      const btn = document.createElement("button");
      btn.type = "button";
      btn.textContent = j;
      btn.disabled = j === 1;
      btn.setAttribute("aria-label","Column " + j + ", entry " + entry);
      btn.onclick = () => {
        if (pgSet.has(j)) pgSet.delete(j);
        else pgSet.add(j);
        pgDraw(pgSet);
      };
      pgGrid.append(btn);
    }
    el("pgTerms").textContent = "Record = " + row.card + "\n\nPrefix = " + pgData.prefix
      + "\n\nWhole = " + pgData.whole;
    pgDraw(pgPlan.powers);
  }
  pgRow.onchange = pgChange;
  el("pgPowers").onclick = () => pgDraw(pgPlan.powers);
  el("pgFew").onclick = () => pgDraw(pgPlan.shortest);
  el("pgClear").onclick = () => pgDraw([1]);
  pgRow.value = "60";
  pgChange();

  (() => {
    const pc = Symbolic.pascalCoverTools(SK_NUMBERS);
    const pcA = el("pcA"), pcB = el("pcB");
    for (const [select,indices] of [[pcA,pc.options[1]],[pcB,pc.options[3]]])
      for (const i of indices) select.add(new Option(i,i));
    for (const [p,j] of [[2,0],[3,1],[11,3]]) {
      const row = document.createElement("div");
      row.textContent = "Clear "+p+" at "+pc.options[j].join(", ");
      el("pcOptions").append(row);
    }
    function drawPascalCover(solved=false) {
      const cols = [2,+pcA.value,+pcB.value];
      const left = pc.left(cols);
      let g=2145n;
      for (const k of cols.slice(1)) {
        let v=1n;
        for (let i=1n;i<=BigInt(k);i++) v=v*(67n-i)/i;
        while (v) [g,v]=[v,g%v];
      }
      if (g!==left.reduce((a,p)=>a*BigInt(p),1n)) throw Error("Prime tests and GCD disagree");
      el("pcRead").classList.toggle("complete",g===1n);
      el("pcSummary").textContent = (solved ? "Only solution · " : "")+
        "Columns "+cols.sort((a,b)=>a-b).join(", ")+" · GCD "+g;
      el("pcLeft").textContent = g===1n ? "No prime divides all three entries." :
        "Still shared by all three entries · "+left.join(" and ");
      el("pcTests").replaceChildren(...[2,3,5,11,13].map(p=>{
        const cell=document.createElement("span"), stays=left.includes(p);
        cell.textContent=p+(stays ? " stays" : " cleared");
        if (stays) cell.className="pending";
        return cell;
      }));
    }
    pcA.onchange = pcB.onchange = ()=>drawPascalCover();
    el("pcSolve").onclick = ()=>{
      const wins=pc.filter();
      if (wins.length!==1) throw Error("Expected a unique pair");
      pcA.value=wins[0][0];
      pcB.value=wins[0][1];
      drawPascalCover(true);
    };
    el("pcTerms").textContent=pc.term;
    drawPascalCover();
  })();

  const sdData = SK_NUMBERS.strong, sdPrepare = Symbolic.strongTools(SK_NUMBERS);
  const sdSeq = el("sdSeq"), sdStride = el("sdStride"), sdPair = el("sdPair");
  const sdLabels = ["Fibonacci","Pell","Scaled Jacobsthal","Changed second term",
    "Shared factor","A misleading pair of tests"];
  sdLabels.forEach((label,i) => sdSeq.add(new Option(label,i)));
  sdData.indices.forEach(([m,n],i) => sdPair.add(new Option(m + " and " + n,i)));
  sdPair.value = "1";
  el("sdTerms").textContent = Object.entries(sdData.terms).map(([key,t]) => key + " = " + t).join("\n\n");
  function sdShow() {
    const params = sdData.examples[+sdSeq.value], [a,b,c,d] = params;
    const model = sdPrepare(params), k = +sdStride.value;
    const {values,actual,matches} = model.sample(k);
    el("sdRule").textContent = "X(1) = " + c + ", X(2) = " + d +
      "   ·   Next = " + a + " × latest + " + b + " × previous";
    el("sdCells").replaceChildren();
    values.forEach((v,i) => {
      const tile = document.createElement("div"), label = document.createElement("span");
      const value = document.createElement("b");
      label.textContent = "X(" + k*(i+1) + ")";
      value.textContent = v;
      tile.append(label,value);
      el("sdCells").append(tile);
    });
    el("sdChecks").replaceChildren();
    matches.forEach((yes,i) => {
      const line = document.createElement("div");
      line.className = yes ? "sdOk" : "sdBad";
      line.textContent = "gcd(X(" + 2*k + "), X(" + (3+i)*k + ")) = " + actual[i]
        + (yes ? " = " : " ≠ ") + "X(" + (i+1)*k + ")" + (yes ? "   ✓" : " = " + values[i]);
      el("sdChecks").append(line);
    });
    let why = !matches.every(Boolean) ? "This counterexample rules out the general law."
      : k === 1 ? "Both checks pass, but stride 1 cannot certify the rule. Try stride 2."
      : "These two checks prove the GCD rule for every pair of positive indices.";
    if (+sdSeq.value === 5) why += " Testing (4, 5) and (4, 8) would have missed this failure.";
    el("sdReason").textContent = why;
    const [m,n] = sdData.indices[+sdPair.value], answer = model.shortcut(m,n);
    const panel = el("sdResult");
    panel.classList.toggle("sdOff",answer === null);
    if (answer === null) {
      panel.textContent = "SK declined the shortcut. " + (a*c !== d
        ? "The second seed must be " + a + " × " + c + " = " + a*c + "."
        : "The two coefficients have a common factor greater than 1.");
    } else {
      let x = m, y = n;
      while (y) [x,y] = [y,x%y];
      panel.textContent = "gcd(X(" + m + "), X(" + n + ")) = X(gcd(" + m + ", " + n
        + ")) = X(" + x + ") = " + answer + ". SK only needs the smaller index " + x + ".";
    }
  }
  sdSeq.onchange = sdStride.onchange = sdPair.onchange = sdShow;
  sdShow();

  const lcData = SK_NUMBERS.lucasTriangle, lcPrepare = Symbolic.lucasTriangleTools(SK_NUMBERS);
  const lcSeq = el("lcSeq"), lcRow = el("lcRow"), lcCells = el("lcCells");
  const lcLabels = ["Fibonacci","Shared factor","Powers of two","Shifted Fibonacci","Late fraction"];
  lcLabels.forEach((label,i) => lcSeq.add(new Option(label,i)));
  el("lcCode").textContent = "Test = " + lcData.terms.test + "\n\nCell = " + lcData.terms.cell;
  let lcPlan;
  function lcFormat(v) {
    return v.value !== null ? String(v.value) : v.den === 1n ? String(v.num) : v.num + "/" + v.den;
  }
  function lcSelect(m) {
    const s = +lcRow.value, n = s-m, v = lcPlan.entry(s,m);
    for (const [j,btn] of [...lcCells.children].entries())
      btn.setAttribute("aria-pressed",String(j===m));
    const title = document.createElement("strong"), why = document.createElement("p");
    title.textContent = "F(" + s + ") / (F(" + m + ") × F(" + n + ")) = " + lcFormat(v);
    if (lcPlan.kind === "reject") {
      why.textContent = v.den === 1n ? "This cell is integral, even though the whole triangle is not."
        : "After cancellation the denominator is " + v.den + ". This cell rules out an all-integer triangle.";
    } else if (lcPlan.kind === "power") {
      why.textContent = "SK raises 2 to the power " + m + " × " + n + " = " + m*n + ".";
    } else if (m===0 || n===0) {
      why.textContent = "On the boundary the two products cancel. SK returns 1.";
    } else {
      const b = BigInt(lcData.examples[+lcSeq.value][0][1]);
      const l = lcPlan.entry(s-1,m-1), r = lcPlan.entry(s-1,m);
      why.textContent = "From the previous row, SK computes " + lcPlan.x[n+1] + " × " +
        l.value + " + " + b*lcPlan.x[m-1] + " × " + r.value + " = " + v.value + ".";
    }
    el("lcExplain").replaceChildren(title,why);
  }
  function lcShow() {
    const s = +lcRow.value;
    lcCells.replaceChildren();
    for (let j=0; j<=s; j++) {
      const v = lcPlan.entry(s,j), button = document.createElement("button");
      button.type = "button";
      if (v.den !== 1n) button.className = "lcFraction";
      const label = document.createElement("span");
      label.textContent = "Col " + j;
      button.append(label,lcFormat(v));
      button.onclick = () => lcSelect(j);
      lcCells.append(button);
    }
    lcSelect(Math.floor(s/2));
  }
  function lcChange() {
    const example = lcData.examples[+lcSeq.value], [a,b] = example[0];
    lcPlan = lcPrepare(example);
    lcRow.options.length = 0;
    for (let i=0; i<=lcPlan.limit; i++) lcRow.add(new Option(i,i));
    lcRow.value = lcPlan.limit;
    el("lcTerms").textContent = "Next = " + a + " × latest + " + b + " × previous   ·   " +
      lcPlan.x.slice(1).join(", ") + ", …";
    el("lcClass").classList.toggle("lcReject",lcPlan.kind === "reject");
    el("lcClass").textContent = lcPlan.kind === "lucas" ? "Lucas rule · All rows are integral. Select a cell to see its two weights."
      : lcPlan.kind === "power" ? "Geometric rule · Every cell is a power of two."
      : "Counterexample · The all-integer rule fails. Compare row " + (lcPlan.limit-1) + " with row " + lcPlan.limit + ".";
    lcShow();
  }
  lcSeq.onchange = lcChange;
  lcRow.onchange = lcShow;
  lcChange();

  const zrData = SK_NUMBERS.zeroReturns, zrRun = Symbolic.zeroReturnTools(SK_NUMBERS);
  const zrRule = el("zrRule"), zrMark = el("zrMark"), zrStrip = el("zrStrip");
  zrData.examples.forEach(([m,u],i) => zrRule.add(new Option("mod " + m + " · u = " + u,i)));
  el("zrCode").textContent = Object.entries(zrData.terms).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  let zrPlan;
  function zrShow() {
    const {period,d,at,start,size} = zrPlan, c = +zrMark.value, {span,lit} = zrPlan.watch(c);
    zrStrip.replaceChildren();
    for (let i=0; i<30; i+=3) {
      const group = document.createElement("div"), label = document.createElement("small");
      label.textContent = "Steps " + i + "–" + (i+2);
      group.append(label);
      for (let j=i; j<i+3; j++) {
        const lamp = document.createElement("span");
        lamp.textContent = at(j);
        if (lit(j)) lamp.className = "zrOn";
        lamp.setAttribute("aria-label","Step "+j+", remainder "+at(j)+(lit(j)?", lit":", off"));
        group.append(lamp);
      }
      zrStrip.append(group);
    }
    const summary = document.createElement("strong"), why = document.createElement("p");
    summary.textContent = "Light period: " + (span || "none from the start") +
      "   ·   Pair period: " + (period || "none from the start");
    why.textContent = period ? "The first power of u giving remainder 1 has exponent " + d +
      ". SK returns lcm(3, " + d + ") = " + period + ". " +
      (span===period ? "The light reveals the whole cycle." : "The light repeats before the pair returns.")
      : "SK rejects this rule because u and the modulus share a factor. The pair never returns to (0, 1). A cycle of length " + size + " starts at step " + start + ".";
    el("zrResult").replaceChildren(summary,why);
  }
  function zrChange() {
    zrPlan = zrRun(zrData.examples[+zrRule.value]);
    const {a,b,m} = zrPlan;
    el("zrRuleText").textContent = "Next = ("+a+" × latest + "+b+" × previous) mod "+m;
    zrShow();
  }
  zrRule.onchange = zrChange;
  zrMark.onchange = zrShow;
  zrChange();

  const hkData = SK_NUMBERS.diagonalHooks, hkRun = Symbolic.diagonalHookTools(SK_NUMBERS);
  const hkList = el("hkList"), hkPick = el("hkPick"), hkPair = el("hkPair");
  hkData.examples.forEach((h,i) => hkList.add(new Option(h.join(", "),i)));
  el("hkCode").textContent = Object.entries(hkData.terms).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  let hkPlan;
  function hkDiagram(title,item,side) {
    const card = document.createElement("div"), name = document.createElement("strong");
    const board = document.createElement("div"), label = document.createElement("span");
    name.textContent = title + " · #" + item.index;
    board.className = "hkBoard";
    board.style.setProperty("--side",side);
    board.setAttribute("aria-hidden","true");
    item.rows.forEach((width,r) => {
      for (let c=0; c<width; c++) {
        const cell = document.createElement("i");
        cell.style.gridArea = (r+1)+" / "+(c+1);
        cell.className = "hkBand" + Math.min(r,c);
        if (r===c) cell.textContent = "•";
        board.append(cell);
      }
    });
    label.textContent = "Rows  " + item.rows.join(", ");
    card.append(name,board,label);
    return card;
  }
  function hkShow() {
    const {at,w,center} = hkPlan, item = at(+hkPick.value), other = at(item.j);
    const side = Math.max(item.rows.length,other.rows.length);
    hkPair.replaceChildren(hkDiagram("Chosen",item,side),hkDiagram("Transpose",other,side));
    const h = hkData.examples[+hkList.value];
    const factors = h.map((x,i) => i===h.length-1 ? x : x-h[i+1]-1);
    const rule = document.createElement("strong"), note = document.createElement("p");
    rule.textContent = factors.join(" × ") + " = " + w + (w===1 ? " diagram" : " diagrams") +
      "   ·   " + (w-1) + " − " + item.index + " = " + item.j;
    note.textContent = item.index===item.j ? "The rows and columns match. This is the unique symmetric diagram."
      : center ? "Only diagram #" + Math.floor(w/2) + " stays in place."
      : "Every diagram has a different partner. There is no middle number.";
    el("hkNote").replaceChildren(rule,note);
    el("hkMid").disabled = !center || item.index===item.j;
    el("hkSwap").disabled = item.index===item.j;
  }
  function hkChange() {
    hkPlan = hkRun(hkData.examples[+hkList.value]);
    hkPick.options.length = 0;
    for (let i=0; i<hkPlan.w; i++) hkPick.add(new Option(i,i));
    hkPick.value = hkPlan.w>5 ? 2 : 0;
    hkShow();
  }
  hkList.onchange = hkChange;
  hkPick.onchange = hkShow;
  el("hkSwap").onclick = () => { hkPick.value = hkPlan.at(+hkPick.value).j; hkShow(); };
  el("hkMid").onclick = () => { hkPick.value = Math.floor(hkPlan.w/2); hkShow(); };
  hkChange();

  const frData = SK_NUMBERS.franklin, frRun = Symbolic.franklinTools(SK_NUMBERS);
  const frList = el("frList"), frMove = el("frMove");
  frData.examples.forEach((p,i) => frList.add(new Option(p.join(" + "),i)));
  el("frCode").textContent = Object.entries(frData.terms).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  let frCurrent;
  function frDiagram(title,rows,shape,up,count) {
    const card = document.createElement("div"), label = document.createElement("strong");
    const grid = document.createElement("div"), footer = document.createElement("span");
    label.textContent = title + " · " + rows.join(" + ");
    grid.className = "frBoard";
    grid.style.setProperty("--cols",shape[0]);
    grid.style.setProperty("--rows",shape[1]);
    grid.setAttribute("aria-hidden","true");
    rows.forEach((w,i) => {
      for (let j=0; j<w; j++) {
        const cell = document.createElement("i");
        cell.style.gridArea = (i+1)+" / "+(j+1);
        if (up ? i===rows.length-1 : i<count && j===w-1) cell.textContent = "•";
        grid.append(cell);
      }
    });
    footer.textContent = rows.length + (rows.length===1 ? " row" : " rows") +
      (rows.length%2 ? " · odd (−)" : " · even (+)");
    card.append(label,grid,footer);
    return card;
  }
  function frShow(rows) {
    const info = frRun(rows), {partner,b,d,fixed,area,rim} = info;
    frCurrent = info;
    const up = b<=d, shape = [Math.max(rows[0],partner[0]),Math.max(rows.length,partner.length)];
    el("frPair").replaceChildren(
      frDiagram(fixed ? "Bottom" : "Input",rows,shape,fixed || up,Math.min(b,d)),
      frDiagram(fixed ? "Edge" : "Output",partner,shape,!fixed && !up,Math.min(b,d)));
    const rule = document.createElement("strong"), note = document.createElement("p");
    rule.textContent = "Area " + area + " · First hook " + rim + " · Bottom " + b + " · Stair " + d;
    note.textContent = fixed ? (b===d
      ? "Fixed point. Removing the bottom row would leave too few rows to receive its cells."
      : "Fixed point. Removing the edge would make the last two rows equal.")
      : (up ? b===1 ? "Move the bottom cell to the first row." : "Add one cell to each of the first " + b + " rows."
            : d===1 ? "Move the last cell of the first row to a new bottom row." : "Move the last cell of each of the first " + d + " rows to a new bottom row.") +
        " The two signs cancel. Applying the same SK term again restores the input.";
    el("frNote").replaceChildren(rule,note);
    frMove.disabled = fixed;
  }
  frList.onchange = () => frShow(frData.examples[+frList.value]);
  frMove.onclick = () => frShow(frCurrent.partner);
  frList.onchange();

  const gpData = SK_NUMBERS.pathParity, gpRun = Symbolic.pathParityTools(SK_NUMBERS);
  const gpWord = el("gpWord"), gpRule = el("gpRule"), gpMove = el("gpMove");
  const gpText = w => w.map(x=>x===1 ? "E" : "N").join("");
  gpData.examples.forEach((p,i) => gpWord.add(new Option(gpText(p),i)));
  el("gpCode").textContent = Object.entries(gpData.terms).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  let gpCurrent;
  function gpDraw(w,area) {
    const card = document.createElement("div"), label = document.createElement("strong");
    const footer = document.createElement("span");
    const svg = document.createElementNS("http://www.w3.org/2000/svg","svg");
    const a = w.filter(x=>x===1).length, b = w.length-a;
    svg.setAttribute("viewBox",[-.12,-.12,a+.24,b+.24].join(" "));
    svg.setAttribute("aria-hidden","true");
    function path(d,fill,stroke,width) {
      const p = document.createElementNS(svg.namespaceURI,"path");
      for (const [k,v] of Object.entries({d,fill,stroke,"stroke-width":width,"stroke-linejoin":"round"}))
        p.setAttribute(k,v);
      svg.append(p);
    }
    const line = "M0 "+b+w.map(x=>x===1 ? "h1" : "v-1").join("");
    path(line+"V"+b+"Z","#bcb6fb","none",0);
    for (let i=0;i<=a;i++) path("M"+i+" 0V"+b,"none","#a4aac2",.024);
    for (let i=0;i<=b;i++) path("M0 "+i+"H"+a,"none","#a4aac2",.024);
    path(line,"none","#4638ba",.085);
    label.textContent = gpText(w);
    footer.textContent = "Area " + area + (area%2 ? " · odd" : " · even");
    card.append(label,svg,footer);
    return card;
  }
  function gpShow(w) {
    gpRule.disabled = w.length!==4;
    if (gpRule.disabled) gpRule.value = "next";
    const nested = gpRule.value==="nest";
    gpCurrent = gpRun(w,nested);
    const {partner,area,after,fixed,half,tail} = gpCurrent;
    el("gpPair").replaceChildren(gpDraw(w,area),gpDraw(partner,after));
    const pairs = nested ? "1–4, 3–2" :
      Array.from({length:Math.floor(w.length/2)},(_,i)=>(2*i+1)+"–"+(2*i+2)).join(", ");
    const rule = document.createElement("strong"), note = document.createElement("p");
    rule.textContent = "Compare positions " + pairs;
    if (fixed) {
      note.textContent = "Fixed. Keep one letter from each pair in the order shown to get " +
        gpText(half) + (tail.length ? ". Keep the last " + gpText(tail) + " separately" : "") +
        ". The SK terms expand this back to " + gpText(w) + ".";
    } else {
      const changed = w.flatMap((x,i)=>x===partner[i] ? [] : [i+1]);
      const delta = Math.abs(area-after);
      note.textContent = "Swap steps " + changed.join(" and ") + ". The area changes by " +
        delta + (delta===1 ? " square." : " squares.") + " The same swap brings the path back.";
    }
    el("gpNote").replaceChildren(rule,note);
    gpMove.disabled = fixed;
  }
  gpWord.onchange = gpRule.onchange = () => gpShow(gpData.examples[+gpWord.value]);
  gpMove.onclick = () => gpShow(gpCurrent.partner);
  gpWord.onchange();

  const kmData = SK_NUMBERS.kummer, kmRun = Symbolic.kummerTools(SK_NUMBERS);
  const kmCase = el("kmCase"), kmIn = el("kmIn"), kmHigh = el("kmHigh");
  kmData.examples.forEach(([p,r,x,y],i) =>
    kmCase.add(new Option(x+" + "+y+" · base "+p+" · "+r+(r===1?" digit":" digits"),i)));
  el("kmCode").textContent = Object.entries(kmData.terms).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  function kmShow() {
    const args = kmData.examples[+kmCase.value], [p,r,x,y] = args;
    const {u,v,rows} = kmRun(args), d = +kmHigh.value;
    const {steps,total,out,scores} = rows[+kmIn.value];
    const walk = el("kmWalk");
    walk.replaceChildren();
    function column(title,a,b,incoming,carry,extra) {
      const card = document.createElement("div"), head = document.createElement("span");
      const sum = document.createElement("strong"), result = document.createElement("span");
      head.textContent = title;
      sum.textContent = a+" + "+b+" + "+incoming;
      result.textContent = "Carry out "+carry;
      if (carry) card.classList.add("kmSent");
      if (extra) card.classList.add("kmExtra");
      card.append(head,sum,result);
      walk.append(card);
    }
    steps.forEach(({a,b,incoming,carry},i)=>column("Place "+p**i,a,b,incoming,carry,false));
    for (let i=0;i<d;i++) column("Extra "+(i+1),p-1,0,out,out,true);
    const title = document.createElement("strong"), explain = document.createElement("p");
    const check = document.createElement("p");
    title.textContent = "Original block "+total+" · Extra "+(d*out)+" · Total "+scores[d];
    const e = rows[0].total;
    explain.textContent = "With no incoming carry or extra columns, C("+(x+y)+", "+y+
      ") contains "+e+(e===1?" factor":" factors")+" of "+p+".";
    check.textContent = "Two readings (u, v) = ("+u+", "+v+"). The rebuilt SK operation gives "+
      scores[d]+" for the selected settings, matching the original.";
    el("kmResult").replaceChildren(title,explain,check);
  }
  kmCase.onchange = kmIn.onchange = kmHigh.onchange = kmShow;
  kmShow();

  const rdData = SK_NUMBERS.repetends, rdRun = Symbolic.repetendTools(SK_NUMBERS);
  const rdTarget = el("rdTarget"), rdMode = el("rdMode");
  rdData.examples.forEach(({n})=>rdTarget.add(new Option(String(n),n)));
  el("rdCode").textContent = Object.entries(rdData.terms).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  function rdFraction(m,digits) {
    const line = document.createElement("strong"), bar = document.createElement("span");
    line.textContent = "1/"+m+" = 0.";
    bar.className = "rdRepeat";
    bar.textContent = digits;
    line.append(bar);
    return line;
  }
  function rdShow() {
    const n = +rdTarget.value;
    rdMode.disabled = n!==12 && n!==24;
    if (rdMode.disabled) rdMode.value = "min";
    const {pieces,m,digits,period,minimum} = rdRun.measure(n,rdMode.value==="split");
    const cards = el("rdCards");
    cards.replaceChildren();
    for (const part of pieces) {
      const card = document.createElement("div"), count = document.createElement("span");
      count.textContent = "SK long division · Period "+part.period;
      card.append(rdFraction(part.m,part.digits),count);
      cards.append(card);
    }
    const rule = document.createElement("p"), note = document.createElement("p");
    rule.textContent = pieces.length===1 ? "The remainder first returns to 1 after "+period+
      (period===1 ? " step." : " steps.") : "First common return of "+
      pieces.map(p=>p.period).join(" and ")+" at step "+period+". Denominator "+
      pieces.map(p=>p.m).join(" × ")+" = "+m+".";
    note.textContent = m===minimum ? "This is the smallest denominator with period "+n+"." :
      "This also gives period "+n+". Allowing overlapping periods reduces the denominator to "+minimum+".";
    el("rdAnswer").replaceChildren(rdFraction(m,digits),rule,note);
  }
  rdTarget.onchange = rdMode.onchange = rdShow;
  if ("IntersectionObserver" in window) {
    const rdObserver = new IntersectionObserver(entries=>{
      if (entries.some(entry=>entry.isIntersecting)) {
        rdObserver.disconnect();
        rdShow();
      }
    });
    rdObserver.observe(el("repetends"));
  } else rdShow();

  const carryModel = Symbolic.semigroupTools(SK_NUMBERS), carrySteps=el("carrySteps");
  const carryTarget=el("carryTarget"), carryFirst=el("carryFirst"), carrySecond=el("carrySecond");
  function carryOptions(select,last,fallback) {
    const preferred=select.value==="" ? fallback : Number(select.value);
    select.replaceChildren(...Array.from({length:last+1},(_,i)=>new Option(i,i)));
    select.value=String(Math.min(preferred,last));
  }
  function drawCarrySum() {
    const {word,starts,add,m}=carryModel(Number(carrySteps.value));
    const i=Number(carryFirst.value), j=Number(carrySecond.value), {r,carry,total}=add(i,j);
    const window=Array.from({length:i},(_,k)=>word[(j+k)%m]);
    const sumText=a=>a.length?a.join(" + "):"0";
    el("carryWord").textContent="Carry row: ["+word.join(", ")+"]. Window ("+sumText(window)+
      ") minus prefix ("+sumText(word.slice(0,i))+") gives "+carry+".";
    el("carrySum").textContent=starts[i]+" + "+starts[j]+" = "+total+" = "+starts[r]+
      " + "+carry+" × "+m+". The result is in row "+r+".";
  }
  function drawCarryTarget() {
    const {m,starts,last,member}=carryModel(Number(carrySteps.value)), n=Number(carryTarget.value);
    const mirror=last-n, ok=member(n);
    const strip=Array.from({length:last+1},(_,i)=>{
      const cell=document.createElement("span"), hit=member(i);
      cell.textContent=String(i);
      cell.className=hit?"reachable":"gap";
      cell.title=i+(hit?" is reachable":" is a gap");
      if (i===n || i===mirror) cell.classList.add("selected");
      return cell;
    });
    el("carryStrip").replaceChildren(...strip);
    let text=n+(ok?" is reachable":" is a gap")+". Row "+(n%m)+" starts at "+starts[n%m]+".";
    if (mirror>=0) text+=" Its mirror partner, "+last+" − "+n+", is "+mirror+
      (member(mirror)?", which is reachable.":", which is a gap.");
    el("carryDecision").textContent=text;
  }
  function drawCarrySet() {
    const {starts,m,last,limit,member,word,symmetric,rotation}=carryModel(Number(carrySteps.value));
    carryOptions(carryTarget,limit,6);
    carryOptions(carryFirst,m-1,1);
    carryOptions(carrySecond,m-1,2);
    const gaps=Array.from({length:last+1},(_,i)=>i).filter(i=>!member(i));
    el("carryThresholds").textContent="m = "+m+". Row starts in remainder order: "+starts.join(", ")+
      ". Last gap: "+last+". Reachable totals from 0 through "+last+": "+(last+1-gaps.length)+" of "+(last+1)+".";
    const reversed=word.slice().reverse().join(", ");
    el("carryReflection").textContent="Read the carry row backwards: ["+reversed+"]. "+
      (symmetric ? "Rotate it left by "+rotation+" to match the original. Exactly half of the totals are reachable." :
        "No rotation matches the original. Fewer than half of the totals through the last gap are reachable.");
    drawCarryTarget();
    drawCarrySum();
  }
  carrySteps.onchange=drawCarrySet;
  carryTarget.onchange=drawCarryTarget;
  carryFirst.onchange=carrySecond.onchange=drawCarrySum;
  drawCarrySet();

  const ls = Symbolic.lineSumTools(SK_NUMBERS);
  const lsBase = el("lsBase");
  for (let i=2;i<=6;i++) lsBase.add(new Option(i,i));
  const lsLabels=ls.lines.map((_,i)=>"P"+i);
  const lsLines=ls.lines.map((_,i)=>"L"+i);
  const lsKeys=[...ls.points.map(i=>lsLabels[i]), ...ls.kept.map(i=>lsLines[i])];
  let lsStart,lsIndex;
  function lsRow(id,labels,values,prior) {
    const box=el(id);
    box.replaceChildren();
    values.forEach((x,i)=>{
      const cell=document.createElement("div");
      if (prior && x!==prior[i]) cell.className="lsChanged";
      const label=document.createElement("span");
      label.textContent=labels[i];
      cell.append(label,String(x));
      box.append(cell);
    });
  }
  function lsDraw() {
    const m=Number(lsBase.value), layouts=ls.matches(lsStart,m);
    const chosen=layouts[lsIndex], data=ls.run(chosen,m);
    const ref=lsIndex ? ls.run(lsStart,m) : data;
    const count=layouts.length;
    el("lsNext").disabled=count===1;
    el("lsNext").onclick=()=>{lsIndex=(lsIndex+1)%count;lsDraw();};
    el("lsWhich").textContent=count===1 ? "Only one possible layout" :
      "Matching layout "+(lsIndex+1)+" of "+count;
    lsRow("lsAlt",lsLabels,chosen,lsStart);
    const changes=lsLabels.filter((_,i)=>chosen[i]!==lsStart[i]);
    el("lsReason").textContent=changes.length ? "Changed piles · "+changes.join(", ") :
      (count===1 ? "The seven remainders already fix every pile." : "This is the starting layout.");
    el("lsSummary").textContent=count===1 ? "Seven line remainders" :
      "Same seven line remainders for all "+count+" layouts";
    lsRow("lsReport",lsLines,data.reduced);
    lsRow("lsMixed",lsKeys,data.mixed,ref.mixed);
    lsRow("lsDecoded",lsLabels,data.decoded,lsStart);
    el("lsStep").textContent="Line L0 contains P0, P1 and P3. Subtract the first two readings from L0 and wrap around. P3 = "+
      data.mixed[3]+" − "+data.mixed[0]+" − "+data.mixed[1]+" ≡ "+data.decoded[3]+" (mod "+m+").";
    el("lsTwice").textContent="With exact counts, Sweep gives ["+data.sums.join(", ")+
      "]. A second Sweep gives ["+data.twice.join(", ")+
      "]. Each entry counts all the stones once and its own pile twice more.";
    el("lsExact").textContent="Divide the sum of all seven line totals by three to get "+
      data.sums.reduce((a,b)=>a+b,0)/3+". Subtract that from each entry of the second pass and halve. Exact returns ["+
      data.original.join(", ")+"].";
  }
  function lsChange() {
    const m=Number(lsBase.value);
    lsIndex=m===5 ? 0 : m===3 ? 1 : 3;
    Array.from(el("lsPiles").children).forEach((button,i)=>{
      button.lastChild.textContent=String(lsStart[i]);
      button.setAttribute("aria-label",lsLabels[i]+", "+lsStart[i]+". Add one modulo "+m);
    });
    lsDraw();
  }
  lsLabels.forEach((label,i)=>{
    const b=document.createElement("button"), t=document.createElement("span");
    b.type="button";
    t.textContent=label;
    b.append(t,document.createTextNode("0"));
    b.onclick=()=>{lsStart[i]=(lsStart[i]+1)%Number(lsBase.value);lsChange();};
    el("lsPiles").append(b);
    const key=document.createElement("div");
    key.textContent="L"+i+" = "+ls.lines[i].map(x=>lsLabels[x]).join(" + ");
    el("lsKey").append(key);
  });
  function lsReset() { lsStart=[1,0,0,0,0,0,0];lsChange(); }
  lsBase.onchange=()=>{lsStart=lsStart.map(x=>x%Number(lsBase.value));lsChange();};
  el("lsReset").onclick=lsReset;
  lsReset();

  const cp = Symbolic.cyclicPlaneTools(SK_NUMBERS);
  const cpSize = el("cpSize"), cpSelect = [el("cpA"),el("cpB"),el("cpC")];
  for (const row of cp.rows) cpSize.add(new Option(row.v+" ticks",row.v));
  function cpPlot(v, first, second, shared) {
    const svg = el("cpPlot");
    svg.replaceChildren();
    svg.setAttribute("aria-label","Outer ring "+first.join(", ")+". Inner ring "+second.join(", ")+". Shared "+shared.join(", ")+".");
    function draw(type,attrs,txt) {
      const node=document.createElementNS("http://www.w3.org/2000/svg",type);
      for (const [k,value] of Object.entries(attrs)) node.setAttribute(k,value);
      if (txt!==undefined) node.textContent=txt;
      svg.append(node);
    }
    for (const r of [104,79]) draw("circle",{cx:150,cy:150,r,fill:"none",stroke:"#d2d7e6","stroke-width":2});
    for (let i=0;i<v;i++) {
      const a=i*Math.PI*2/v;
      const x=r=>150+r*Math.sin(a), y=r=>150-r*Math.cos(a);
      if (shared.includes(i)) {
        draw("line",{x1:x(79),y1:y(79),x2:x(130),y2:y(130),stroke:"#dbf2e9","stroke-width":23,"stroke-linecap":"round"});
        draw("circle",{cx:x(130),cy:y(130),r:15,fill:"#086650"});
      }
      draw("text",{x:x(130),y:y(130),fill:shared.includes(i)?"white":"#394465"},i);
      for (const [r,xs,color] of [[104,first,"#5142cd"],[79,second,"#a8520d"]]) {
        const hit=xs.includes(i);
        draw("circle",{cx:x(r),cy:y(r),r:hit?8:4,fill:hit?color:"white",stroke:hit?color:"#bec5da","stroke-width":2});
      }
    }
    draw("text",{x:150,y:138,fill:"#47536a","font-size":13},"In common");
    draw("text",{x:150,y:164,fill:"#086650","font-size":18},shared.length===1?"Point "+shared[0]:shared.length+" points");
  }
  function cpDraw() {
    const row=cp.rows[cpSize.selectedIndex], {v,marks}=row;
    const values=cpSelect.map(s=>Number(s.value));
    for (const s of cpSelect) for (const o of s.options)
      o.disabled=!o.selected && values.includes(Number(o.value));
    const [a,b,c]=values;
    const {left:[u],right:[w],points}=cp.meet(row,a,b,c);
    const first=cp.pair(row,u,u), second=cp.pair(row,w,w);
    const labels=xs=>xs.join(", ");
    el("cpIntro").textContent="Choose three points. Each line is a set of points on this dial. Add the point and line numbers, wrapping around after "+(v-1)+". A sum in {"+labels(marks)+"} puts the point on the line.";
    el("cpFirst").textContent="Points "+a+" and "+b+" → Line "+u;
    el("cpFirstSet").textContent="Contains "+labels(first)+".";
    el("cpSecond").textContent="Points "+a+" and "+c+" → Line "+w;
    el("cpSecondSet").textContent="Contains "+labels(second)+".";
    el("cpResult").textContent=u===w?"All of line "+u:"Lines "+u+" and "+w+" → Point "+points[0];
    el("cpWhy").textContent=u===w?"Both calls give the same line. Keep all its points ("+labels(points)+").":"Only point "+points[0]+" appears on both rings.";
    el("cpDemo").textContent=u===w?"Try two different lines":"Try three points on one line";
    el("cpDemo").onclick=()=>cpChoose(u===w?[2,5,6]:[0,1,3]);
    const sum=i=>i+" + "+u+" gives "+((i+u)%v);
    el("cpExample").textContent="Check line "+u+". "+sum(a)+" and "+sum(b)+". Both sums land on marks. Swapping point and line preserves each sum.";
    el("cpCalls").textContent="Cross (Cross ["+a+"] ["+b+"]) (Cross ["+a+"] ["+c+"]) → Cross ["+u+"] ["+w+"] → ["+labels(points)+"]";
    cpPlot(v,first,second,points);
  }
  function cpChoose(values) {
    cpSelect.forEach((s,i)=>{s.value=String(values[i]);});
    cpDraw();
  }
  function cpStart() {
    for (const s of cpSelect) {
      s.replaceChildren();
      for (let i=0;i<Number(cpSize.value);i++) s.add(new Option(i,i));
      s.onchange=cpDraw;
    }
    cpChoose([2,5,6]);
  }
  cpSize.onchange=cpStart;
  cpStart();

  const hg = Symbolic.heronGridTools(SK_NUMBERS);
  const hgShape = el("hgShape"), hgScale = el("hgScale");
  const hgPoint = p => "("+p.join(", ")+")";
  const hgLength = n => Number.isInteger(Math.sqrt(n)) ? String(Math.sqrt(n)) : "√"+n;
  for (const [i,row] of hg.rows.entries())
    hgShape.add(new Option(row.squares.map(hgLength).join(", "),i));
  function hgDraw(points,g) {
    const svg = el("hgPlot");
    svg.replaceChildren();
    function draw(type,attrs,txt) {
      const node = document.createElementNS("http://www.w3.org/2000/svg",type);
      for (const [k,v] of Object.entries(attrs)) node.setAttribute(k,v);
      if (txt) node.textContent = txt;
      svg.append(node);
    }
    const ext = points || [[-2,-2],[2,2]];
    const xs = ext.map(p=>p[0]), ys = ext.map(p=>p[1]);
    const left = Math.min(...xs), right = Math.max(...xs);
    const bottom = Math.min(...ys), top = Math.max(...ys);
    const unit = Math.min(294/(right-left),246/(top-bottom),58);
    const ox = (360-(left+right)*unit)/2, oy = (310+(bottom+top)*unit)/2;
    const X = x=>ox+unit*x, Y = y=>oy-unit*y;
    for (let x=Math.ceil(-ox/unit); X(x)<=360; x++)
      draw("line",{x1:X(x),x2:X(x),y1:0,y2:310,stroke:x ? "#dfe3ef" : "#9ca6bd"});
    for (let y=Math.ceil((oy-310)/unit); Y(y)>=0; y++)
      draw("line",{y1:Y(y),y2:Y(y),x1:0,x2:360,stroke:y ? "#dfe3ef" : "#9ca6bd"});
    if (!points) {
      svg.setAttribute("aria-label","Circle of radius "+hgLength(g)+" through no grid points");
      draw("circle",{cx:ox,cy:oy,r:unit*Math.sqrt(g),stroke:"#ad4c1a","stroke-width":2.5,fill:"none"});
      for (let i=-2;i<=2;i++) for (let j=-2;j<=2;j++)
        draw("circle",{cx:X(i),cy:Y(j),r:4,fill:"#45427c"});
      return;
    }
    svg.setAttribute("aria-label","Triangle with vertices "+points.map(hgPoint).join(", "));
    draw("polygon",{points:points.map(([x,y])=>[X(x),Y(y)]).join(" "),fill:"#7c74e6",
      "fill-opacity":.21,stroke:"#5142cd","stroke-width":2.3,"stroke-linejoin":"round"});
    const coords=points.map(([x,y])=>[X(x),Y(y)]);
    const cx=coords.reduce((s,p)=>s+p[0],0)/3, cy=coords.reduce((s,p)=>s+p[1],0)/3;
    coords.forEach(([x,y],i)=>{
      const r = Math.hypot(x-cx,y-cy);
      draw("circle",{cx:x,cy:y,r:5,fill:"#5142cd",stroke:"white","stroke-width":1.5});
      draw("text",{x:x+17*(x-cx)/r,y:y+17*(y-cy)/r},"OUV"[i]);
    });
  }
  function hgChoose() {
    const row = hg.rows[+hgShape.value];
    hgScale.replaceChildren(...row.scales.map(g=>new Option(g,g)));
    hgScale.disabled = row.scales.length===1;
    hgRefresh();
  }
  function hgRefresh() {
    const row = hg.rows[+hgShape.value], g = +hgScale.value;
    const roots = hg.options(row,g), lengths = row.squares.map(x=>x*g);
    el("hgChallenge").textContent = "Squared lengths  "+lengths.join(", ")+"   ·   Greatest common divisor "+g;
    el("hgVerdict").textContent = roots.length ? roots.length+" grid placement"+(roots.length===1 ? "" : "s") :
      "No grid placement";
    el("hgDiagram").hidden = !row.qs;
    el("hgDetails").hidden = !roots.length;
    const reason=el("hgReason"), buttons=el("hgFactors"), checks=el("hgChecks");
    buttons.replaceChildren();
    checks.replaceChildren();
    if (!row.qs) {
      reason.textContent = "Four times the area is √3. On a grid, twice the area must be an integer.";
      return;
    }
    if (!roots.length) {
      reason.textContent = g+" cannot be written as a sum of two integer squares.";
      hgDraw(null,g);
      checks.textContent = "The only squares below "+g+" are 0 and 1. No grid point lies on the circle of radius "+hgLength(g)+".";
      return;
    }
    reason.textContent = "The area is rational. Each pair (x, y) with x > 0, y ≥ 0 and x² + y² = "+g+" gives one placement.";
    function select(i) {
      const {u,v,cols,squares,twice,dot} = hg.run(row,g,i);
      for (const [j,node] of [...buttons.children].entries())
        node.setAttribute("aria-pressed",String(i===j));
      hgDraw([[0,0],u,v],g);
      checks.replaceChildren();
      for (const text of ["O = (0, 0)","U = "+hgPoint(u),"V = "+hgPoint(v),
                          "OU², OV², UV² = "+squares.join(", "),"Area = "+twice+" ÷ 2 = "+twice/2]) {
        const div = document.createElement("div");
        div.textContent = text;
        checks.append(div);
      }
      el("hgReplay").textContent = "Start with (1, 0) and (0, 0). The Gaussian quotients in reverse order are "+
        [...row.qs].reverse().map(hgPoint).join(" → ")+". Each q sends (u, v) to (q × u + v, u). Then multiply both points by "+hgPoint(roots[i])+".";
      el("hgQuads").textContent = "U = ["+cols[0].join(", ")+"]   V = ["+cols[1].join(", ")+"]"+
        "   ·   Dot product "+dot+"   ·   Determinant "+twice;
    }
    roots.forEach(([x,y],i)=>{
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = x+"² + "+y+"²";
      button.onclick = ()=>select(i);
      buttons.append(button);
    });
    select(0);
  }
  hgShape.onchange = hgChoose;
  hgScale.onchange = hgRefresh;
  hgChoose();

  const itp = Symbolic.trianglePathTools(SK_NUMBERS);
  const itpMiddle = el("itpMiddle"), itpMod = el("itpMod");
  for (let n=4; n<itp.limit; n+=2) itpMiddle.add(new Option(n,n));
  for (let m=2; m<=8; m++) itpMod.add(new Option(m,m));
  itpMiddle.value = 10;
  let itpSeries, itpOffset;
  function itpShow() {
    const {rows,index} = itpSeries;
    const [a,b,c] = rows[index], n = a+b+c;
    for (const button of el("itpBoard").querySelectorAll("button")) {
      button.setAttribute("aria-pressed",String(button.dataset.sides===rows[index].join()));
    }
    const x = (a*a+c*c-b*b)*100/(c*c);
    const height = Math.sqrt((200*a/c)**2-x*x), top = 108-height/2, base = top+height;
    el("itpShape").setAttribute("points",[[22,base],[22+x,top],[222,base]].join(" "));
    function label(id,value,left,y) {
      const node = el("itpSide"+id);
      node.textContent = value;
      node.setAttribute("x",left);
      node.setAttribute("y",y);
    }
    // Place each length outside its side, including nearly flat triangles.
    const leftScale = 15*c/(200*a), rightScale = 15*c/(200*b);
    el("itpShape").ownerSVGElement.setAttribute("viewBox",[0,top-24,244,height+57].join(" "));
    label("A",a,22+x/2-leftScale*height,108-leftScale*x);
    label("B",b,122+x/2+rightScale*height,108-rightScale*(200-x));
    label("C",c,122,base+19);
    el("itpAlt").textContent = "Triangle with sides "+[a,b,c].join(", ");
    el("itpCurrent").textContent = a+" + "+b+" + "+c+" = "+n;
    const action = rows.length===1 ? "All sides are equal. This path has just one triangle." :
      index===rows.length-1 ? "The two shortest sides are equal. This path ends here." :
      n%2 ? "Add one to the shortest side to move right." :
            "Add one to the longest side to move right.";
    el("itpStory").textContent = "Position "+(index+1)+" of "+rows.length+". "+action;
    el("itpBack").disabled = index===0;
    el("itpForward").disabled = index===rows.length-1;
  }
  function itpLayers() {
    const n = +itpMiddle.value;
    const {lines,starts,ends} = itp.neighbors(n);
    const board = el("itpBoard");
    board.replaceChildren();
    const counts = [n-1,n,n+1].map(k=>itp.layer(k).length);
    el("itpCounts").textContent = "Counts  "+counts.join("  →  ");
    function cell(tag,title,style) {
      const node = document.createElement(tag);
      node.textContent = title;
      node.className = style;
      board.append(node);
      return node;
    }
    for (const k of [n-1,n,n+1]) cell("strong","P = "+k,"itpHead");
    function pick(row,style) {
      const node = cell("button","("+row.join(", ")+")",style);
      node.type = "button";
      node.dataset.sides = row.join();
      node.setAttribute("aria-label","Sides "+row.join(", ")+" at perimeter "+row.reduce((a,b)=>a+b));
      node.onclick = () => {
        itpSeries = itp.path(row);
        itpShow();
      };
    }
    for (const line of lines) for (const row of line) pick(row,"itpMatch");
    cell("small","End here","itpEnd");
    cell("small","","");
    cell("small","Start here","itpStart");
    for (let i=0; i<Math.max(ends.length,starts.length); i++) {
      if (ends[i]) pick(ends[i],"itpEnd"); else cell("span","","");
      cell("span","","");
      if (starts[i]) pick(starts[i],"itpStart"); else cell("span","","");
    }
    el("itpChanges").textContent = "At "+(n-1)+", "+ends.length+
      (ends.length===1 ? " path ends" : " paths end")+" with two equal short sides. At "+(n+1)+", "+starts.length+
      (starts.length===1 ? " path begins" : " paths begin")+" with two equal long sides.";
    itpSeries = itp.path(lines.length ? lines[0][1] : ends[0]);
    itpShow();
  }
  itpMiddle.onchange = itpLayers;
  el("itpBack").onclick = () => { itpSeries.index--; itpShow(); };
  el("itpForward").onclick = () => { itpSeries.index++; itpShow(); };
  itpLayers();

  function itpWindows(reset) {
    const m = +itpMod.value, p = 12*m, seq = itp.cycle(m);
    itpOffset = reset ? p-5 : (itpOffset+1)%p;
    el("itpPeriod").textContent = "Cycle length "+p;
    const pair = el("itpPair");
    pair.replaceChildren();
    for (let n of [itpOffset,(itpOffset+1)%p]) {
      const window = seq.slice(n,n+8);
      const row = document.createElement("div");
      const start = document.createElement("small");
      start.textContent = "From "+n;
      row.append(start);
      for (const x of [...window,"→",itp.forecast(m,window)]) {
        const box = document.createElement("span");
        box.textContent = x;
        row.append(box);
      }
      pair.append(row);
    }
    el("itpHint").textContent = itpOffset===p-5 ?
      "Seven zeros can lead to 0 or 1. The eighth reading breaks the tie. Green shows the prediction." :
      "Each row starts at the indicated perimeter. After "+(p-1)+", wrap back to 0.";
  }
  itpMod.onchange = el("itpPuzzle").onclick = () => itpWindows(true);
  el("itpSlide").onclick = () => itpWindows(false);
  itpWindows(true);

  const ivTools = Symbolic.inverseTotientTools(SK_NUMBERS);
  const ivTarget = el("ivTarget"), ivA = el("ivA"), ivB = el("ivB");
  for (const {t} of ivTools.rows) ivTarget.add(new Option(t,t));
  for (let b = 1; b <= 5; b++) ivB.add(new Option(b,b));
  ivB.value = "5";
  function ivChoose() {
    const row = ivTools.rows[ivTarget.selectedIndex];
    const allowed = new Set(row.ps);
    el("ivPrimes").replaceChildren("Allow");
    for (const p of row.ps) {
      const label = document.createElement("label"), input = document.createElement("input");
      input.type = "checkbox";
      input.checked = true;
      input.onchange = () => {
        if (input.checked) allowed.add(p);
        else allowed.delete(p);
        render();
      };
      label.append(input,String(p));
      el("ivPrimes").append(label);
    }
    function render() {
      const {values,count,sum} = ivTools.read(row,allowed);
      const buttons = el("ivValues");
      buttons.replaceChildren();
      el("ivTotal").textContent = count+" solution"+(count===1 ? "" : "s")+" · Sum "+sum;
      const partners = el("ivPartners");
      if (!count) {
        partners.textContent = row.t===14 || row.t===7 ?
          "Neither 8 nor 15 is prime. A repeated 7 would need a factor of 6 in the target. No prime power can supply the 7." :
          "No solution with these prime factors. Allow more primes to try again.";
        return;
      }
      function gcd(x,y) { return y ? gcd(y,x%y) : x; }
      function select(n) {
        const xs = Array.from({length:n},(_,i)=>i+1).filter(x=>gcd(x,n)===1);
        partners.textContent = "φ("+n+") = "+xs.length+"   ·   "+xs.join(", ");
        for (const button of buttons.children)
          button.setAttribute("aria-pressed",String(+button.textContent===n));
      }
      for (const n of values) {
        const button = document.createElement("button");
        button.type = "button";
        button.textContent = n;
        button.onclick = () => select(n);
        buttons.append(button);
      }
      select(values[0]);
    }
    render();
  }
  function ivLarge() {
    const a = +ivA.value, b = +ivB.value;
    const {first,target,divisor,answers,factors} = ivTools.report(b,a);
    el("ivExponent").textContent = a;
    el("ivFirst").textContent = first===undefined ? "No solution for any exponent a" :
      (answers.length ? "Possible" : "No solution")+" · First possible at a = "+first;
    const explanation = [
      "", "One prime would have to supply p on its own. The repeating divisors rule out every candidate.",
      "One prime can supply both copies of p. It needs at least 12 factors of 2.",
      "All three copies of p must come from one prime. Its lowest cost is 46.",
      "Using the same prime twice would introduce an unwanted factor. A single prime needs 40 factors of 2. Two distinct primes need at least 56.",
      "Split five copies of p into two and three. The cheapest primes need 12 + 46 = 58 factors of 2."
    ];
    el("ivReason").textContent = (divisor ? "The target plus 1 is divisible by "+divisor+". " : "")+explanation[b];
    const results = el("ivWitness");
    results.replaceChildren();
    function line(text) {
      const part = document.createElement("div");
      part.textContent = text;
      results.append(part);
    }
    line("Target = "+target);
    if (answers.length) {
      if (factors.length>1) line("Prime pair = "+factors.join(" × "));
      line(answers.length===2 ? "Both solutions" : "One example");
      for (const n of answers) line("n = "+n);
    }
  }
  ivTarget.onchange = ivChoose;
  ivA.oninput = ivB.onchange = ivLarge;
  ivChoose();
  ivLarge();

  const pmTools = Symbolic.primitiveMoveTools(SK_NUMBERS);
  const pmSize = el("pmSize"), pmNext = el("pmNext"), pmReset = el("pmReset");
  pmTools.rows.forEach((r,i)=>pmSize.add(new Option("1 to "+2*r.n,i)));
  function initPrimitiveMoves() {
    const row = pmTools.rows[Number(pmSize.value)], all = new Set(row.tasks);
    let done = new Set(), rounds = 0;
    const controls = el("pmActions");
    controls.replaceChildren();
    function take(request) {
      done = pmTools.nextRound(row,done,request);
      rounds++;
      drawMoves();
    }
    const buttons = row.tasks.map(x=>{
      const btn = document.createElement("button");
      btn.type = "button";
      btn.onclick = ()=>take(new Set([x]));
      controls.append(btn);
      return btn;
    });
    function drawMoves() {
      const cards = pmTools.selection(row,done), ready = pmTools.nextRound(row,done,all);
      const selected = new Set(cards), panel = el("pmCards");
      panel.replaceChildren();
      for (let i=1;i<=2*row.n;i++) {
        const slot = document.createElement("span");
        slot.textContent = i;
        if (selected.has(i)) slot.className = "pmChosen";
        slot.title = selected.has(i) ? "Selected" : "Outside the selection";
        panel.append(slot);
      }
      panel.setAttribute("aria-label","Selected cards: "+[...cards].sort((a,b)=>a-b).join(", "));
      el("pmNote").textContent = "Round "+rounds+" · "+row.n+" cards selected · "+
        (done.size===all.size ? "All halvings complete" : (ready.size-done.size)+" ready");
      row.tasks.forEach((x,i)=>{
        const btn = buttons[i], used = done.has(x), available = ready.has(x);
        const state = document.createElement("small");
        const blockers = row.needs[i].filter(y=>!done.has(y)).map(y=>2*y+" → "+y);
        state.textContent = used ? "Done" : available ? "Ready" : "After "+blockers.join(", ");
        btn.textContent = 2*x+" → "+x;
        btn.append(state);
        btn.disabled = used || !available;
        btn.className = used ? "pmUsed" : "";
      });
      pmNext.disabled = done.size===all.size;
      pmReset.disabled = !done.size;
    }
    pmNext.onclick = ()=>take(all);
    pmReset.onclick = ()=>{ done = new Set(); rounds = 0; drawMoves(); };
    el("pmCount").textContent = row.ways+" maximum selections. From the initial set, "+
      "all "+row.tasks.length+" moves take "+row.depth+(row.depth===1 ? " round" : " rounds")+
      " if we always take every ready move.";
    const path = [];
    for (let i=0;i<=row.depth;i++) {
      const state = pmTools.run(row,i,all);
      path.push(pmTools.selection(row,state)[0]);
    }
    el("pmPath").textContent = "Card on the first chain by round\n"+path.join(" → ");
    drawMoves();
  }
  pmSize.onchange = initPrimitiveMoves;
  initPrimitiveMoves();
  function showPrimitiveCounts() {
    const value = el("pmN").value.trim(), result = el("pmResult");
    if (!/^[1-9][0-9]{0,25}$/.test(value)) {
      result.textContent = "Use a positive integer of up to 26 digits, with no leading zeros.";
      return;
    }
    const n = BigInt(value), {rounds,moves} = pmTools.counts(n);
    const plural = (m,s)=>m.toLocaleString("en-US")+" "+s+(m===1 || m===1n ? "" : "s");
    result.textContent = plural(n+n,"card")+" · "+plural(moves,"halving")+" · "+plural(rounds,"parallel round")+
      "\nn in base three: "+n.toString(3);
  }
  el("pmN").oninput = showPrimitiveCounts;
  showPrimitiveCounts();

  const lyTools = Symbolic.divisorLayerTools(SK_NUMBERS);
  const lySelects = ["lyFirst","lySecond","lyThird"].map(el);
  lySelects.forEach((select,i)=>{
    if (i===2) select.add(new Option("None",""));
    lyTools.hands.forEach((hand,j)=>select.add(new Option(hand.join(" · "),j)));
    select.value = ["2","3",""][i];
    select.onchange = showDivisorLayers;
  });
  function showDivisorLayers() {
    const ids = lySelects.filter(s=>s.value!=="").map(s=>Number(s.value));
    const {size,columns,ordered,fixed} = lyTools.combine(ids);
    el("lyColumns").replaceChildren(...columns.map((col,j)=>{
      const box = document.createElement("div"), label = document.createElement("small");
      label.textContent = "From "+(2*j+1);
      const kept = document.createElement("strong");
      kept.textContent = col.join(" · ");
      box.append(label,ids.map(i=>lyTools.hands[i][j]).join(" · ")," ↓ ",kept);
      return box;
    }));
    const kept = new Set(columns.flat());
    el("lyCaption").textContent = "SK chose "+kept.size+" cards in purple. The "+fixed.length+
      " cards in green fill every shorter column.";
    el("lyCards").replaceChildren(...Array.from({length:size},(_,i)=>{
      const v = i+1, tag = document.createElement("span");
      tag.textContent = v;
      const status = kept.has(v) ? "chosen" : fixed.includes(v) ? "fixed" : "omitted";
      tag.className = status;
      tag.setAttribute("aria-label",v+" "+status);
      return tag;
    }));
    const missing = Array.from({length:size},(_,i)=>i+1).filter(v=>!kept.has(v) && !fixed.includes(v));
    el("lyKept").textContent = "Keep "+(size-missing.length)+" of "+size+
      ". Leave out "+missing.join(", ")+". No chain of "+(ids.length+1)+" remains.";
    el("lyOrder").disabled = ids.every((id,i)=>ordered[i]===id);
    el("lyOrder").onclick = ()=>{
      ordered.forEach((id,i)=>{ lySelects[i].value = id; });
      showDivisorLayers();
    };
  }
  el("lySwap").onclick = ()=>{
    const [a,b] = lySelects;
    [a.value,b.value] = [b.value,a.value];
    showDivisorLayers();
  };
  el("lyTerm").textContent = "Push = "+lyTools.term;
  showDivisorLayers();

  const cuRows=Symbolic.cubeProductTools(SK_NUMBERS), cuHand=el("cuHand");
  cuRows.forEach((row,i)=>cuHand.add(new Option(row.values.join(", "),i)));
  function loadCubes() {
    const row=cuRows[Number(cuHand.value)], {values,blocks,rank,low,total}=row;
    const high=Math.ceil(5*low/4)-1;
    el("cuLow").textContent=low;
    el("cuGap").textContent=high===low?"—":high===low+1?high:(low+1)+"–"+high;
    el("cuTotal").textContent=total;
    el("cuGuide").textContent=values.length+" cards, "+rank+" independent "+
      (rank===1?"check. ":"checks. ")+(total-1)+" nonempty "+(total===2?"choice":"choices")+
      " give"+(total===2?"s":"")+" a cube. Tap a card to change the product.";
    const cards=el("cuCards"), groups=el("cuBlocks");
    const inBlock=(b,i)=>Boolean(b & (1<<i));
    let take=values.map((_,i)=>i<3);
    if (blocks) take=row.generate(blocks.map((_,i)=>i===0));
    const flags=()=>blocks.map(b=>take.every((x,i)=>x || !inBlock(b,i)));
    function show() {
      const picks=values.filter((_,i)=>take[i]), p=picks.reduce((a,b)=>a*b,1);
      const root=Math.round(Math.cbrt(p)), ok=row.count(take)===1;
      if (ok!==(root**3===p)) throw Error("SK and the product disagree");
      const residues=[0,1].map(j=>row.cols.reduce((s,c,i)=>take[i]?(s+c[j])%3:s,0));
      Array.from(cards.children).forEach((button,i)=>button.setAttribute("aria-pressed",take[i]));
      if (blocks) flags().forEach((f,i)=>groups.children[i].setAttribute("aria-pressed",f));
      el("cuEquation").textContent=(picks.length?picks.join(" × "):"Empty product")+
        " = "+p+(ok?" = "+root+"³":" · not a cube");
      el("cuPowers").textContent="Exponents modulo 3    ·    2 → "+residues[0]+"    ·    3 → "+residues[1];
    }
    cards.replaceChildren(...values.map((v,i)=>{
      const b=document.createElement("button");
      b.type="button";
      b.textContent=v;
      b.onclick=()=>{take[i]=!take[i];show();};
      return b;
    }));
    el("cuHint").textContent=blocks===null?
      "This hand exceeds the minimum. Try removing a card from a cube, then adding another." :
      blocks.length===0?"Only the empty choice works. Try the next hand to see what one more card changes." :
      "At the minimum, switches generate every cube exactly once. A switch keeps only complete groups.";
    groups.replaceChildren(...(blocks||[]).map((mask,i)=>{
      const b=document.createElement("button");
      b.type="button";
      b.textContent="Toggle "+values.filter((_,j)=>inBlock(mask,j)).join(" × ");
      b.onclick=()=>{
        const f=flags();
        f[i]=!f[i];
        take=row.generate(f);
        show();
      };
      return b;
    }));
    show();
  }
  cuHand.addEventListener("change",loadCubes);
  loadCubes();

  const qsTools = Symbolic.squareSubsetTools(SK_NUMBERS), qsCuts = [];
  const qsExample = el("qsExample"), qsEmpty = el("qsEmpty");
  const qsDecimal = n=>n.toLocaleString("en-US");
  const qsSet = (row,m)=>row.values.filter((_,i)=>m & (1<<i));
  qsTools.rows.forEach((row,i)=>qsExample.add(new Option(row.values.join(", "),i)));
  function drawSquareSelections() {
    const row = qsTools.rows[Number(qsExample.value)];
    const flags = [...el("qsMoves").children].map(btn=>btn.getAttribute("aria-pressed")==="true");
    const {mode,take,accepted,root} = qsTools.generate(row,flags,qsEmpty.checked);
    const chosen = row.values.filter((_,i)=>take[i]);
    const items = el("qsPicked");
    items.replaceChildren();
    row.values.forEach((n,i)=>{
      const span = document.createElement("span");
      span.textContent = n;
      const touched = row.moves.some((m,j)=>flags[j] && (m & (1<<i)));
      span.className = take[i] ? "qsIn" : touched ? "qsOut" : "";
      span.title = take[i] ? "Selected" : touched ? "Canceled" : "Unused";
      items.append(span);
    });
    const count = 2**flags.length-Number(mode.nonempty);
    el("qsEquation").textContent = chosen.length ?
      chosen.join(" × ")+" = "+qsDecimal(root**2)+" = "+qsDecimal(root)+"²" : "Empty product = 1 = 1²";
    el("qsStatus").textContent = (accepted ? "Included" : "Empty selection excluded")+
      " · "+count+" valid "+(count===1 ? "selection" : "selections")+" in total";
    el("qsBlocks").textContent = row.values.map((n,i)=>{
      const parts = row.blocks.filter(([,m])=>m & (1<<i)).map(([d])=>d);
      if (row.roots[i]>1) parts.unshift(row.roots[i]+"²");
      return n+" = "+(parts.join(" × ") || "1");
    }).join("\n");
    const charts = el("qsCharts");
    charts.replaceChildren();
    const peaks = mode.options.map(opt=>Math.max(...opt.graph.map(layer=>layer.length)));
    mode.options.forEach((plan,j)=>{
      const {seq,graph} = plan;
      const label = document.createElement("div");
      label.textContent = (j===0 ? "Best order" : "Mixed order")+" · Peak "+peaks[j];
      const bars = document.createElement("div");
      bars.className = "qsBars";
      const explain = document.createElement("p");
      explain.className = "qsFinish";
      function focusCut(cut) {
        qsCuts[j] = cut;
        [...bars.children].forEach((btn,i)=>btn.setAttribute("aria-pressed",String(i===cut)));
        const prefix = seq.slice(0,cut).filter(i=>take[i]).map(i=>row.values[i]);
        const tails = qsTools.finish(plan,take,cut);
        const ways = tails.map(xs=>xs.length ? "{"+xs.map(i=>row.values[i]).join(", ")+"}" : "∅");
        explain.textContent = "Kept so far "+(prefix.length ? "{"+prefix.join(", ")+"}" : "∅")+
          ". Possible additions "+(ways.length ? ways.join(" or ") : "none")+".";
      }
      graph.forEach((layer,i)=>{
        const col = document.createElement("button"), num = document.createElement("b");
        const caption = document.createElement("span");
        col.type = "button";
        const h = layer.length;
        num.textContent = h;
        num.style.height = (16*h)+"px";
        caption.textContent = i ? row.values[seq[i-1]] : "Start";
        col.setAttribute("aria-label",(i ? "After "+caption.textContent : "At start")+
          ", "+h+" live "+(h===1 ? "state" : "states"));
        col.onclick = ()=>focusCut(i);
        col.append(num,caption);
        bars.append(col);
      });
      charts.append(label,bars,explain);
      focusCut(qsCuts[j] ?? Math.floor(seq.length/2));
    });
    el("qsPeak").textContent = peaks.length>1 ?
      "The same selections work in both orders. Changing the order reduces the peak from "+peaks[1]+" to "+peaks[0]+" live states." :
      "Try switching the empty selection on or off. This changes which partial selections can still finish.";
  }
  function initSquareSelections() {
    qsCuts.length = 0;
    const row = qsTools.rows[Number(qsExample.value)], moves = el("qsMoves");
    moves.replaceChildren();
    row.moves.forEach((m,i)=>{
      const btn = document.createElement("button");
      btn.type = "button";
      btn.textContent = qsSet(row,m).join(" · ");
      btn.setAttribute("aria-pressed",String(i<2));
      btn.onclick = ()=>{
        btn.setAttribute("aria-pressed",String(btn.getAttribute("aria-pressed")!=="true"));
        drawSquareSelections();
      };
      moves.append(btn);
    });
    drawSquareSelections();
  }
  qsExample.onchange = initSquareSelections;
  qsEmpty.onchange = drawSquareSelections;
  initSquareSelections();

  const spTools = Symbolic.smoothPairTools(SK_NUMBERS);
  const spPrimes = [...el("spPrimes").querySelectorAll("input")];
  function spFactor(exponents) {
    return exponents.flatMap((e,i)=>e ? [String([2,3,5][i])+(e===1 ? "" : "⁰¹²³⁴"[e])] : []).join(" × ") || "1";
  }
  function spExpression(a) {
    const {parents} = spTools.graph.get(a);
    return parents.length ? "(Fuse "+parents.map(spExpression).join(" ")+")" : "P"+"₀₁₂₃₄₅₆₇₈₉"[a];
  }
  function drawSmoothPairs() {
    const primes = spPrimes.filter(input=>input.checked).map(input=>Number(input.value));
    const rows = spTools.report(primes);
    const roots = el("spRoots"), joins = el("spJoins");
    roots.replaceChildren();
    joins.replaceChildren();
    el("spRows").hidden = el("spWork").hidden = el("spTerm").hidden = !rows.length;
    el("spSummary").textContent = rows.length ?
      rows.length+(rows.length===1 ? " pair. " : " pairs. ")+
      "Select a pair to see its factors and how it was built." :
      "No pairs. One of any two neighbors is even, so we need 2.";
    if (!rows.length) return;
    const buttons = new Map();
    const pairName = a=>"("+a+", "+(a+1)+")";
    function show(r) {
      const {a,b,parents} = r;
      for (const [n,btn] of buttons) btn.setAttribute("aria-pressed",String(n===a));
      const [left,right] = parents;
      el("spOrigin").textContent = parents.length ?
        "Join "+pairName(left)+" and "+pairName(right)+" at "+right : "Starting pair "+pairName(a);
      const powers = spTools.factors(a);
      const eq = [a,b].map((n,i)=>{
        const lhs = !parents.length ? "" : i ? right+" × "+right+" = " : left+" × "+(right+1)+" = ";
        const factors = spFactor(powers.map(p=>p[i]));
        if (n===1) return "1  (empty product)";
        return lhs+n+(factors===String(n) ? "  (prime)" : " = "+factors);
      });
      el("spProducts").textContent = eq.join("\n");
      el("spReason").textContent = parents.length ?
        "Multiply the outer numbers. Square the shared number. The products differ by one." :
        b+" is not a square, so this pair cannot come from a join.";
      el("spTerm").textContent = "Pₙ denotes the starting pair (n, n + 1).\n"+
        "Value "+spExpression(a)+"  ⇒  "+pairName(a);
    }
    for (const r of rows) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.textContent = pairName(r.a);
      btn.onclick = ()=>show(r);
      buttons.set(r.a,btn);
      (r.parents.length ? joins : roots).append(btn);
    }
    for (const [box,title] of [[roots,"Starting"],[joins,"Joined"]]) {
      box.hidden = !box.childElementCount;
      if (!box.hidden) {
        const label = document.createElement("span");
        label.textContent = title;
        box.prepend(label);
      }
    }
    show(rows[rows.length-1]);
  }
  for (const input of spPrimes) input.onchange = drawSmoothPairs;
  drawSmoothPairs();

  const cmTools = Symbolic.fullMultipleTools(SK_NUMBERS);
  const cmK = el("cmK"), cmBase = el("cmBase"), cmThird = el("cmThird");
  const cmDecimal = x=>x.toLocaleString("en-US");
  function drawMultiples() {
    const k = Number(cmK.value), base = Number(cmBase.value), z = Number(cmThird.value);
    const {first,last,early,left,right,choices} = cmTools.run(k,z);
    const power = e=>cmDecimal(base**e);
    const [a,b,c] = [k,k+1,z].map(power);
    el("cmLeft").textContent = "("+a+" ⋄ "+b+") ⋄ "+c;
    el("cmRight").textContent = a+" ⋄ ("+b+" ⋄ "+c+")";
    el("cmLeftResult").textContent = power(first[0])+" ⋄ "+c+" = "+power(early[0]);
    el("cmRightResult").textContent = a+" ⋄ "+power(last[0])+" = "+power(early[1]);
    el("cmReason").textContent = early[0]===early[1] ?
      "Here both orders agree. The third input is already a common multiple of the first two." :
      "Both "+power(first[0])+" and "+power(first[0]+1)+" work for "+a+" and "+b+
      ". Keeping only "+power(first[0])+" loses "+power(first[0]+1)+
      " because their quotient is "+base+".";
    const answers = base===2 ? choices.map(e=>[e]) : choices.flatMap(e=>choices.map(f=>[e,f]));
    const powerText = n=>String(n).replace(/\d/g,d=>"⁰¹²³⁴⁵⁶⁷⁸⁹"[d]);
    const factors = es=>es.flatMap((e,i)=>e ? [String([2,3][i])+powerText(e)] : []).join(" · ") || "1";
    const value = ([e,f=0])=>2**e * 3**f;
    el("cmCount").textContent = answers.length===1 ? "One least common multiple" :
      answers.length+" minimal common multiples, no least one";
    el("cmGuide").textContent = base===6 && choices.length>1 ?
      "Each row fixes the exponent of 2. Each column fixes the exponent of 3. Select a product to check its three quotients." :
      "Select an answer to check all three quotients.";
    const list = el("cmAnswers");
    list.replaceChildren();
    list.style.gridTemplateColumns = "repeat("+choices.length+",minmax(0,1fr))";
    function check(target,es) {
      for (const btn of list.children) btn.setAttribute("aria-pressed",String(btn===target));
      const n = value(es);
      el("cmCertificate").textContent = [k,k+1,z].map(e=>
        cmDecimal(n)+" ÷ "+power(e)+" = "+cmDecimal(n/base**e)+
        (n===base**e ? "" : " = "+factors(es.map(t=>t-e)))).join("\n");
    }
    for (const es of answers) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.textContent = base===2 ? cmDecimal(value(es)) : factors(es);
      btn.onclick = ()=>check(btn,es);
      list.append(btn);
    }
    check(list.firstChild,answers[0]);
    el("cmTrace").textContent = "Start "+k+" on exponents "+[k,k+1,z].join(", ")+"\n"+
      "Meet (Meet A B) C  ⇒  ("+left.join(", ")+")\n"+
      "Meet A (Meet B C)  ⇒  ("+right.join(", ")+")\n"+
      "Pick per prime     ⇒  "+choices.join(", ");
  }
  function initMultiples() {
    const k = Number(cmK.value), base = Number(cmBase.value);
    const index = Math.max(0,cmThird.selectedIndex);
    cmThird.replaceChildren();
    for (const e of [k+2,2*k+1,2*k+2]) cmThird.add(new Option(cmDecimal(base**e),e));
    cmThird.selectedIndex = index;
    drawMultiples();
  }
  cmK.onchange = cmBase.onchange = initMultiples;
  cmThird.onchange = drawMultiples;
  initMultiples();

  const fullTools = Symbolic.fullProductTools(SK_NUMBERS);
  const fullK = el("fullK"), fullLeft = el("fullLeft"), fullRight = el("fullRight");
  const fullPower = e=>"²³⁴⁵⁶⁷⁸⁹"[e-2];
  function drawFullProduct() {
    const k = Number(fullK.value), i = Number(fullLeft.value), j = Number(fullRight.value);
    const {keys,shared,answer} = fullTools.run(k,i,j);
    const table = el("fullTable");
    table.replaceChildren();
    function row(label,values,heading=false) {
      const tr = table.insertRow();
      for (const [pos,v] of [label,...values].entries()) {
        const cell = document.createElement(heading || !pos ? "th" : "td");
        if (heading || !pos) cell.scope = !pos ? "row" : "col";
        cell.textContent = v;
        if (!heading && label!=="Power" && pos && v!==1) cell.className = "fullActive";
        tr.append(cell);
      }
    }
    const range = Array.from({length:k},(_,t)=>t);
    row("Slot",range,true);
    row("Power",range.map(t=>k+t));
    row("Left",range.map(t=>t===i ? 2 : 1));
    row("Right",range.map(t=>t===j ? 2 : 1));
    row("Product",answer);
    el("fullCount").textContent = (k-1)**2+" individual "+((k-1)**2===1 ? "test" : "tests")+" · "+keys.length+
      (keys.length===1 ? " grouped test" : " grouped tests")+" at minimum";
    const groups = el("fullGroups");
    groups.replaceChildren();
    keys.forEach((s,t)=>{
      const b = document.createElement("span");
      b.textContent = "{"+s.join(", ")+"} → "+shared[t];
      if (shared[t]!==1) b.className="fullHit";
      groups.append(b);
    });
    const e = 2*k+i+j, r = e%k;
    el("fullExplain").textContent = r ?
      "The exponents add to "+e+". Put one 2 in slot "+r+" for power "+(k+r)+
      ". The remaining exponent "+(e-k-r)+" is a multiple of "+k+" and goes into slot 0." :
      "The exponents add to "+e+", a multiple of "+k+". Slot 0 holds 2 cubed. The other slots are empty.";
    const formula = answer.flatMap((x,t)=>x===1 ? [] : [x+fullPower(k+t)]).join(" × ");
    el("fullEquation").textContent = "2"+fullPower(k+i)+" × 2"+fullPower(k+j)+" = "+formula+
      " = "+(2**(2*k+i+j)).toLocaleString("en-US");
  }
  function initFullSlots() {
    const k = Number(fullK.value);
    for (const select of [fullLeft,fullRight]) {
      select.replaceChildren();
      for (let t=1;t<k;t++) select.add(new Option(t+" (power "+(k+t)+")",t));
      select.value = String(Math.min(2,k-1));
    }
    drawFullProduct();
  }
  fullK.onchange = initFullSlots;
  fullLeft.onchange = fullRight.onchange = drawFullProduct;
  initFullSlots();
  const fullPair = fullTools.direct(3,2,1,6);
  el("fullDirect").textContent = "72 × 216 = (3² × 2³) × (1² × 6³)\n"+
    "gcd(2, 6) = 2\nProduct = "+fullPair[0]+"² × "+fullPair[1]+"³ = 15,552";

  const triPairs = Symbolic.triangularPairTools(SK_NUMBERS);
  const triChoices = [[0,0],[1,0],[1,1],[2,0],[2,1],[3,0],[2,2],[3,1]];
  const triLeft = el("triLeft"), triRight = el("triRight");
  for (const select of [triLeft,triRight]) {
    triChoices.forEach((p,i)=>select.add(new Option(triPairs.parts(p).join(" + "),i)));
  }
  function drawTriDots(id,p,scale) {
    const svg = el(id);
    svg.setAttribute("viewBox","0 0 280 108");
    svg.replaceChildren();
    const gap = 20, width = (p[0]+p[1])*scale + gap;
    let x = (280-width)/2;
    p.forEach((n,j)=>{
      for (let row=0; row<n; row++) for (let i=0; i<=row; i++) {
        const dot = document.createElementNS("http://www.w3.org/2000/svg","circle");
        dot.setAttribute("cx",x+(n-row+2*i)*scale/2);
        dot.setAttribute("cy",100-(n-row-0.5)*scale);
        dot.setAttribute("r",scale*0.365);
        dot.setAttribute("fill",j ? "#087a69" : "#5748cc");
        svg.append(dot);
      }
      x += n*scale+gap;
    });
  }
  function drawTriPairs() {
    const p = triChoices[Number(triLeft.value)], q = triChoices[Number(triRight.value)];
    const a = triPairs.times(p,q), b = triPairs.times(p,q,true);
    const scale = 96/Math.max(5,...a.indices,...b.indices);
    const pair = t=>"("+t.join(", ")+")";
    const combine = t=>"Rows "+pair(p)+" ⋄ "+pair(t);
    const sum = t=>t.parts.join(" + ")+" = "+t.total;
    const rows = t=>"Rows "+pair(t.indices);
    el("triBefore").textContent = combine(q);
    el("triAfter").textContent = combine([...q].reverse());
    drawTriDots("triDotsA",a.indices,scale);
    drawTriDots("triDotsB",b.indices,scale);
    el("triFirst").textContent = sum(a);
    el("triSecond").textContent = sum(b);
    el("triRowsA").textContent = rows(a);
    el("triRowsB").textContent = rows(b);
    const same = b.parts.includes(a.parts[0]);
    el("triConclusion").textContent = same ?
      "Same split up to order. At least one input has equal parts." :
      "Two different splits of "+a.total+". Neither input has equal parts.";
    const m = triPairs.parts(p).reduce((x,y)=>x+y), n = triPairs.parts(q).reduce((x,y)=>x+y);
    el("triTrace").textContent = m+" + "+n+" + 4 × "+m+" × "+n+" = "+a.total;
    el("triExample").textContent = same ? "Try two splits" : "Try equal parts";
  }
  function setTriPairs(left,right) {
    triLeft.value = String(left);
    triRight.value = String(right);
    drawTriPairs();
  }
  triLeft.onchange = triRight.onchange = drawTriPairs;
  el("triExample").onclick = ()=>{
    const same = [triLeft,triRight].some(s=>{
      const [a,b] = triChoices[Number(s.value)];
      return a===b;
    });
    setTriPairs(same ? 1 : 2,3);
  };
  setTriPairs(1,3);

  const forestInverse = Symbolic.forestInverseTools(SK_NUMBERS);
  const forestLayers = el("forestLayers"), forestSwitch = el("forestSwitch");
  function drawForestInverse() {
    const d = Number(forestLayers.value);
    const {forward,separate,grouped,first,second,stages} = forestInverse(d);
    const rows = el("forestRows");
    rows.replaceChildren();
    function row(label, values) {
      const tr = rows.insertRow();
      const th = document.createElement("th");
      th.scope = "row";
      th.textContent = label;
      tr.append(th);
      for (const value of values) tr.insertCell().textContent = value;
    }
    const diff = pair=>pair.join(" − ");
    row("Output",forward);
    row("Undo one by one",separate.map(diff));
    row("Undo "+stages.join(" then "),grouped.map(diff));
    forestSwitch.textContent = d===6 ? "Try 5 layers" : "Try 6 layers";
    el("forestWeights").textContent = "To clear entry 1, the first weight must be "+first+
      ". At entry 2 we already subtract "+first+" × "+first+
      ". The next weight is "+[forward[2],"−",first*first,"=",String(second).replace("-","−")].join("\u00a0")+".";
    el("forestLimit").textContent = second<0 ?
      "A negative weight rules out a single subtraction. Undo five layers, then one more." :
      "One subtraction works. All later weights can also be chosen nonnegative.";
  }
  forestLayers.onchange = drawForestInverse;
  forestSwitch.onclick = ()=>{
    forestLayers.value = forestLayers.value==="6" ? "5" : "6";
    drawForestInverse();
  };
  drawForestInverse();

  const productWindows = Symbolic.productWindowTools(SK_NUMBERS);
  const windowTarget = el("windowTarget"), windowPower = el("windowPower");
  function drawProductWindows() {
    const n = Number(windowTarget.value), r = Number(windowPower.value);
    const {prefix,m,w,center,residues,possible} = productWindows.test(n,r);
    el("windowLocal").textContent = "With c = "+center+", the product leaves "+n+
      " when divided by "+m+".";
    el("windowPass").textContent = possible ? "Possible" : "Ruled out";
    el("windowPass").classList.toggle("ruledOut",!possible);
    el("windowOther").textContent = "For c from 0 to 4, the remainders are "+residues.join(", ")+
      ". The target leaves "+(n%5)+".";
    let c = 2;
    const value = z=>z**3-z;
    while (value(c)<n) c++;
    el("windowExact").textContent = value(c)===n ?
      "Exact product found. "+(c-1)+" × "+c+" × "+(c+1)+" = "+n+"." :
      "No exact product. "+n+" lies between "+value(c-1)+" and "+value(c)+
      ", the products for consecutive centers "+(c-1)+" and "+c+".";
    const powers = ["","³","⁵","⁷","⁹","¹¹"];
    const terms = prefix.map((a,i)=>(a===1 ? "" : a+"·")+n+powers[i]);
    el("windowFormula").textContent = "SK coefficients  "+prefix.join(", ")+"\nW = "+
      terms.join(" + ")+(r===1 ? "" : " = "+w)+"\nc = −W mod "+m+" = "+center;
  }
  windowTarget.onchange = windowPower.onchange = drawProductWindows;
  drawProductWindows();

  const ds = Symbolic.distinctSquareTools(SK_NUMBERS);
  const dsK = el("dsK"), dsX = el("dsX"), dsAgain = el("dsAgain");
  for (let j=1; j<=12; j++) dsK.add(new Option(j+"²", j));
  dsK.value = "8";
  function drawDistinctSquares() {
    const k = Number(dsK.value), x = dsX.valueAsNumber;
    const valid = Number.isInteger(x) && x >= 0 && x <= ds.total(k);
    dsAgain.textContent = k === 9 && x === 97 ? "Try 97 with 8²" : "Try 97 with 9²";
    dsX.setAttribute("aria-invalid",String(!valid));
    el("dsOutput").hidden = !valid;
    el("dsError").hidden = valid;
    if (!valid) {
      el("dsError").textContent = "Enter a whole number from 0 to "+ds.total(k)+".";
      return;
    }
    const {labels,d,roots} = ds.split(k,x);
    el("dsTiles").replaceChildren(...Array.from({length:k},(_,i) => {
      const tile = document.createElement("span");
      tile.textContent = (i+1)**2;
      if (roots && roots.includes(i+1)) tile.className = "dsPicked";
      return tile;
    }));
    el("dsTarget").textContent = x+" → "+labels[0];
    el("dsRest").textContent = d+" → "+labels[1];
    el("dsResult").textContent = roots === null ? "No split of "+ds.total(k)+" into "+x+" and "+d :
      x === 0 ? "Yes. Take no squares." : x+" = "+roots.map(j=>j+"²").join(" + ");
    const why = el("dsWhy");
    if (roots) why.textContent = "The squares left over add up to "+ds.total(k)+" − "+x+" = "+d+".";
    else if (labels[0] === "Gap") why.textContent = "No set of distinct squares adds up to "+x+", even with a larger last square.";
    else if (labels[1] === "Gap") why.textContent = "The leftover squares would have to make "+d+", which is impossible. Changing the last square changes this remainder.";
    else why.textContent = "Both need 9² or a larger square. With only 1² through 8², neither can be made.";
    el("dsRun").textContent = labels.join(" ")+" (S K) yes no →* "+(roots ? "yes" : "no");
  }
  function changeLastSquare() {
    dsX.max = ds.total(Number(dsK.value));
    if (dsX.valueAsNumber > Number(dsX.max)) dsX.value = dsX.max;
    drawDistinctSquares();
  }
  dsK.onchange = changeLastSquare;
  dsX.oninput = drawDistinctSquares;
  dsAgain.onclick = () => {
    dsK.value = dsK.value === "9" && dsX.valueAsNumber === 97 ? "8" : "9";
    dsX.value = "97";
    changeLastSquare();
  };
  changeLastSquare();

  const coinPairs = Symbolic.coinPairTools(SK_NUMBERS);
  const coinA = el("coinPairA"), coinB = el("coinPairB");
  for (const control of [coinA,coinB]) {
    for (let i=1;i<=8;i++) control.add(new Option(String(i),String(i)));
    control.addEventListener("change",renderCoinPairs);
  }
  coinA.value = "4";
  coinB.value = "6";
  function renderCoinPairs() {
    const {g,w,t,trace,direct,binary} = coinPairs.inspect(+coinA.value,+coinB.value);
    el("coinPairTwo").textContent = binary===null ?
      `Impossible · common divisor ${g}` : `Only totals · ${binary-1} and ${binary}`;
    el("coinPairThree").textContent = `First totals · ${t-1} and ${t}`;
    el("coinPairCode").textContent = `Read ${t} in base three · ${w}`;
    el("coinPairTrace").replaceChildren(...trace.map(([a,b],i)=>{
      const step = document.createElement("div"), digit = document.createElement("strong");
      digit.textContent = w[i];
      if (w[i]==="2") step.className = "copy";
      step.append(digit,`(${a}, ${b})`);
      return step;
    }));
    const raw = parseInt(direct,3);
    el("coinPairCompare").textContent = raw===t ?
      "The direct construction also finds the first occurrence." :
      `Direct construction · ${direct} in base three gives ${raw-1} and ${raw}. The earlier prefix brings the first occurrence forward by ${raw-t}.`;
  }
  el("coinPairTerms").textContent = coinPairs.term;
  renderCoinPairs();

  const gaps = Symbolic.coinGapTools(SK_NUMBERS);
  const gapSeeds = {18:[0,2,0],60:[0,0,3],72:[2,0,3],90:[5,0,3],108:[8,0,3],120:[0,0,6]};
  let gapTarget;
  function showBag(bag) {
    const [a,b,c] = bag, n = a+b+c;
    const tile = document.createElement("div"), title = document.createElement("strong");
    title.textContent = n+" coins";
    tile.append(title, a+" × 6 + "+b+" × 9 + "+c+" × 20");
    el("gapBags").append(tile);
    gapTarget = gaps.advance(bag);
    el("gapNext").disabled = !gapTarget;
    el("gapReason").textContent = gapTarget ?
      "Next increase · +"+(gapTarget.reduce((x,y)=>x+y)-n)+(b>=2 ?
        " by trading two 9s for three 6s." :
        " by trading three 20s"+(gapTarget[0]<a ? " and "+(a-gapTarget[0])+" sixes." : ".")) :
      "This is the longest possible way to make "+el("gapAmount").value+".";
  }
  function resetGaps() {
    el("gapBags").replaceChildren();
    showBag(gapSeeds[el("gapAmount").value]);
  }
  el("gapTerm").textContent = gaps.term;
  el("gapAmount").addEventListener("change",resetGaps);
  el("gapNext").addEventListener("click",()=>showBag(gapTarget));
  el("gapStart").addEventListener("click",resetGaps);
  resetGaps();

  const dpOpt = Symbolic.distinctProductTools(SK_NUMBERS), dpInput = el("dpOptInput");
  function renderDistinctProduct() {
    const n = dpInput.valueAsNumber;
    const winner = el("dpOptWinner"), others = el("dpOptOthers");
    winner.replaceChildren();
    others.replaceChildren();
    el("dpOptLabel").textContent = "";
    if (!Number.isInteger(n) || n<1 || n>500) {
      el("dpOptStatus").textContent = "Enter a whole number from 1 to 500.";
      return;
    }
    el("dpOptStatus").textContent = "";
    const {parts,score,candidates} = dpOpt.inspect(n);
    function row(title,terms,product,kind) {
      const item = document.createElement("div"), label = document.createElement("strong");
      const factors = document.createElement("span"), value = document.createElement("b");
      item.className = kind;
      label.textContent = title;
      factors.textContent = terms.join(" + ");
      value.textContent = "Product · "+product.toLocaleString("en-US");
      item.append(label,factors,value);
      return item;
    }
    winner.append(row("Maximum",parts,score,"best"));
    el("dpOptLabel").textContent = candidates.length ?
      `One move back · ${candidates.length} candidate${candidates.length===1?"":"s"}` :
      "Only one partition. There is no second place.";
    for (const item of candidates) {
      const second = item.score===candidates[0].score;
      others.append(row(second?"Runner-up":"Lower product",item.parts,item.score,second?"second":"lower"));
    }
  }
  dpInput.addEventListener("input",renderDistinctProduct);
  for (const button of document.querySelectorAll("#dpOptControls button")) {
    button.onclick = ()=>{dpInput.value = button.dataset.total; renderDistinctProduct();};
  }
  el("dpOptTerms").textContent = dpOpt.term;
  renderDistinctProduct();

  const decTail = Symbolic.decimalTailTools(SK_NUMBERS);
  const decTailSuffix = el("decTailSuffix");
  function renderDecTail() {
    const s = decTailSuffix.value, rows = el("decTailRows"), verdict = el("decTailVerdict");
    rows.replaceChildren();
    if (!/^[0-9]{0,7}$/.test(s)) {
      verdict.textContent = "Use decimal digits only.";
      return;
    }
    const answers = ["141","891"].map(prefix=>{
      const {digits,last} = decTail.inspect(Number(prefix+s));
      const card = document.createElement("div");
      const n = document.createElement("strong"), suffix = document.createElement("span");
      n.textContent = prefix;
      suffix.textContent = s;
      n.append(suffix);
      const basis = document.createElement("small"), result = document.createElement("b");
      basis.textContent = "Base five · "+digits;
      result.textContent = "Last nonzero digit · "+last;
      card.append(n,basis,result);
      rows.append(card);
      return last;
    });
    verdict.textContent = answers[0]===answers[1] ?
      `Same answer · both give ${answers[0]}` : `Different answers · ${answers[0]} and ${answers[1]}`;
  }
  decTailSuffix.addEventListener("input",renderDecTail);
  for (const [name,k] of [["Six",6],["Seven",7],["Clear",0]]) {
    el("decTail"+name).onclick = ()=>{decTailSuffix.value = "0".repeat(k); renderDecTail();};
  }
  el("decTailTerms").textContent = decTail.term;
  renderDecTail();

  const factorialUnit = Symbolic.factorialUnitTools(SK_NUMBERS);
  const fuBlock = el("fuBlock"), fuPrefix = el("fuPrefix");
  function renderFactorialUnit() {
    const w = fuBlock.value, prefix = fuPrefix.value;
    const trace = el("fuTrace");
    trace.replaceChildren();
    el("fuResult").textContent = "";
    if (!/^[0-4]{1,24}$/.test(w)) {
      el("fuAnswer").textContent = "Enter one to 24 base-five digits.";
      return;
    }
    const {short,start,once,compressed,four} = factorialUnit.inspect(w,prefix);
    el("fuAnswer").textContent = "Shortest equivalent block · "+(short || "empty (skip it)");
    for (const [name,values] of [["Start",start],["Once",once],["Shortest",compressed],["Four times",four]]) {
      const item = document.createElement("div");
      const pair = document.createElement("strong");
      pair.textContent = values.join(" , ");
      item.append(name,pair);
      trace.append(item);
    }
    const n = [...prefix+w].reduce((x,c)=>5n*x+BigInt(c),0n);
    el("fuResult").textContent = `n = ${n} in decimal · Last nonzero base-five digit of n! = ${once[0]}`;
  }
  for (const w of ["0","12","21","31420","1234".repeat(4)]) {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = w.length>5 ? "1234 × 4 copies" : w;
    button.onclick = ()=>{ fuBlock.value = w; renderFactorialUnit(); };
    el("fuChoices").append(button);
  }
  fuBlock.addEventListener("input",renderFactorialUnit);
  fuPrefix.addEventListener("change",renderFactorialUnit);
  el("fuTerms").textContent = factorialUnit.term;
  renderFactorialUnit();

  const hookLayers = Symbolic.hookLayerTools(SK_NUMBERS);
  const hlShape = el("hlShape"), hlPrime = el("hlPrime");
  hookLayers.samples.forEach(({rows},i)=>hlShape.add(new Option(rows.join(" + "),i)));
  function renderHooks() {
    const p = +hlPrime.value;
    const {rows,word,count,size,levels,exponent} = hookLayers.inspect(+hlShape.value,p);
    const powers = el("hlPowers");
    function show(level) {
      for (const b of powers.children) b.setAttribute("aria-pressed",String(+b.value===level?.d));
      el("hlDiagram").replaceChildren(...rows.map((width,i)=>{
        const row = document.createElement("div");
        for (let j=0;j<width;j++) {
          const h = width-j+rows.slice(i+1).filter(r=>r>j).length;
          const cell = document.createElement("span");
          cell.textContent = h;
          if (level && h%level.d===0) cell.className = "hit";
          row.append(cell);
        }
        return row;
      }));
      el("hlReading").textContent = level ?
        `Multiples of ${level.d} from 1 to ${size}, minus highlighted hooks · ${level.total} − ${level.hits} = ${level.gap}` :
        `No positive power of ${p} fits in ${size} squares.`;
    }
    powers.replaceChildren(...levels.map(level=>{
      const button = document.createElement("button");
      button.type = "button";
      button.value = button.textContent = level.d;
      button.onclick = ()=>show(level);
      return button;
    }));
    show(levels[levels.length-1]);
    const sum = levels.map(x=>x.gap).join(" + ") || "0";
    el("hlResult").textContent = `${count} legal shuffles · Exponent of ${p} = ${sum}`+
      (levels.length>1 ? ` = ${exponent}` : "");
    el("hlBoundary").textContent = "Boundary · "+word;
  }
  for (const control of [hlShape,hlPrime]) control.addEventListener("change",renderHooks);
  el("hlTerm").textContent = hookLayers.term;
  renderHooks();

  const shuffleProbe = Symbolic.shuffleTools(SK_NUMBERS);
  const shfSample = el("shfSample"), shfCopies = el("shfCopies");
  shuffleProbe.samples.forEach(([w,l],i)=>shfSample.add(new Option(w+" · "+l,i)));
  shfSample.value = "7";
  shfCopies.value = "2";
  function renderShuffle() {
    const {l,rows,answer} = shuffleProbe.inspect(+shfSample.value);
    const r = +shfCopies.value;
    const {top,count} = rows.find(row=>row.r===r);
    el("shfCards").replaceChildren(...rows.map(row=>{
      const card = document.createElement("div");
      const head = document.createElement("span"), value = document.createElement("strong");
      const result = document.createElement("span");
      head.textContent = row.r===1 ? "1 copy" : row.r+" copies";
      value.textContent = row.count===1 ? "1 deal" : row.count+" deals";
      result.textContent = row.count%2 ? "Odd · skip" : "Even · add "+row.r;
      card.className = row.count%2 ? "skip" : "take";
      card.append(head,value,result);
      return card;
    }));
    const sum = rows.filter(row=>row.count%2===0).map(row=>row.r).join(" + ") || "0";
    el("shfAnswer").textContent = `${sum} = ${answer} · ${l} occurs ${answer} ${answer===1?"time":"times"} in the first factorization.`;
    el("shfTop").textContent = top.join(" | ");
    el("shfExplain").textContent = `Choose ${r} of the ${answer+r} places for ${l} from packet two. ${count} ${count===1?"choice":"choices"}.`;
  }
  for (const control of [shfSample,shfCopies]) control.addEventListener("change",renderShuffle);
  el("shfTerm").textContent = shuffleProbe.term;
  renderShuffle();

  const lyndon = Symbolic.lyndonTools(SK_NUMBERS);
  const lfU = el("lfU"), lfV = el("lfV"), lfMode = el("lfMode");
  for (const control of [lfU,lfV]) {
    for (const w of ["K","S","KK","KS","SK","SS"]) control.add(new Option(w,w));
  }
  lfV.value = "KK";
  function renderLyndon() {
    const u = lfU.value, v = lfV.value;
    const {canonical,unrestricted,factors,initial,separate,fused} = lyndon.inspect(u,v,lfMode.value);
    el("lfCanonical").textContent = canonical ? "Yes" : "No";
    el("lfRaw").textContent = unrestricted ? "Yes" : "No";
    const show = parts=>parts.join(" | ") || "empty";
    el("lfStart").textContent = "Factors of "+u+v+" = "+show(factors)+". Start with "+show(initial)+".";
    el("lfTwo").textContent = show(separate);
    el("lfOne").textContent = show(fused);
    el("lfResult").textContent = show(separate)===show(fused) ?
      "Same boundaries on this input." : "Different boundaries on this input.";
  }
  for (const control of [lfU,lfV,lfMode]) control.addEventListener("change",renderLyndon);
  el("lfTerm").textContent = lyndon.term;
  renderLyndon();

  const cyclicBoxes = Symbolic.cyclicBoxTools(SK_NUMBERS);
  const cbMode = el("cbMode"), cbShift = el("cbShift"), cbTarget = el("cbTarget");
  for (let i=0;i<72;i++) {
    if (i) cbShift.add(new Option("+"+i,i));
    cbTarget.add(new Option(i,i));
  }
  cbShift.value = "24";
  cbTarget.value = "3";
  function renderCyclic() {
    const {box,left,right,periods} = cyclicBoxes.inspect(cbMode.value==="mixed");
    const h = +cbShift.value, n = +cbTarget.value;
    for (const parity of [0,1]) {
      const nodes = box.filter(b=>b%2===parity).map(b=>{
        const chip = document.createElement("span"), dest = (b+h)%72;
        const hit = box.includes(dest);
        chip.textContent = `${b} → ${dest} ${hit?"✓":"×"}`;
        chip.className = hit ? "inside" : "outside";
        return chip;
      });
      el(parity ? "cbOdd" : "cbEven").replaceChildren(...nodes);
    }
    const hits = box.filter(b=>box.includes((b+h)%72)).length;
    el("cbReport").textContent = `${hits} of 12 land in B. ` +
      (periods.length ? "Only +24 and +48 preserve B." : "None of the 71 shifts preserves B.");
    const a = left[n], b = right[n];
    el("cbRead").textContent = `F(${n}) = ${a}   ·   ${a} + ${b} = ${a+b}` +
      (a+b>=72 ? ` → ${n}` : "");
  }
  for (const control of [cbMode,cbShift,cbTarget]) control.addEventListener("change",renderCyclic);
  el("cbTerms").textContent = `R = ${cyclicBoxes.row}\nC = ${cyclicBoxes.column}`;
  renderCyclic();

  const twoReadings = Symbolic.twoReadingTools(SK_NUMBERS);
  const trRule = el("trRule"), trTarget = el("trTarget");
  for (let i=0;i<twoReadings.count;i++) trRule.add(new Option(i+1,i));
  for (let x=0;x<24;x++) trTarget.add(new Option(x,x));
  trTarget.value="11";
  function drawReadings() {
    const x = +trTarget.value;
    const {boxes,u,v,end,predicted,actual,remaining,endpoint} = twoReadings.inspect(+trRule.value,x);
    el("trFirst").textContent = "F(7) = "+u;
    el("trSecond").textContent = "F(15) = "+v;
    el("trRemain").textContent = remaining+(remaining===1 ? " rule fits" : " rules fit")+" so far";
    el("trPredict").textContent = "Recover "+u+" "+v+" "+x+"  ⇒  "+predicted;
    el("trCompare").textContent = "Checked against the hidden rule. "+x+" = "+actual+" + "+(x-actual)+".";
    el("trEnd").textContent = "At the last total, F(23) = "+end+". "+
      (endpoint===1 ? "Only this rule gives that answer." : endpoint+" rules give that same answer.");
    el("trBoxes").textContent = "Left  {"+boxes[0].join(", ")+"}\nRight {"+boxes[1].join(", ")+"}";
  }
  trRule.onchange = trTarget.onchange = drawReadings;
  el("trTerm").textContent = twoReadings.term;
  drawReadings();

  const sumBoxes = Symbolic.sumBoxTools(SK_NUMBERS);
  const sbSize = el("sbSize"), sbAB = el("sbAB"), sbCD = el("sbCD"), sbInput = el("sbInput");
  let sbPaths, sbModel;
  function drawBoxInput() {
    const x = Number(sbInput.value), n = Number(sbSize.value);
    const {parts,orders} = sbModel.at(x);
    el("sbSplit").textContent = x + " = " + parts[0] + " + " + parts[1] +
      " = " + parts[2] + " + " + parts[3];
    el("sbRows").replaceChildren(...orders.map(([forward,reverse],i) => {
      const tr = document.createElement("tr"), [a,b] = ["AC","AD","BC","BD"][i];
      const show = (p,q,y) => p + "(" + q + "(" + x + ")) = " + y;
      const first = sbModel.first[i];
      const cells = [show(a,b,forward),show(b,a,reverse),first===n ? "None" : "x = " + first];
      for (const label of cells) {
        const td = document.createElement("td");
        td.textContent = label;
        tr.append(td);
      }
      if (first === n) tr.classList.add("sbAlways");
      return tr;
    }));
  }
  function drawBoxRules() {
    const n = Number(sbSize.value);
    sbModel = sumBoxes.compare(n,sbPaths[+sbAB.value],sbPaths[+sbCD.value]);
    el("sbSets").replaceChildren(...sbModel.boxes.map((box,i) => {
      const div = document.createElement("div"), title = document.createElement("strong");
      title.textContent = "ABCD"[i];
      div.append(title,"  {" + box.join(", ") + "}");
      return div;
    }));
    const count = sbModel.first.filter(i => i === n).length;
    const verdict = count===4 ? "All four pairs commute." : count===1 ?
      "Only one pair commutes." : "No pair commutes.";
    el("sbVerdict").textContent = verdict + " A pair commutes when both orders agree for every total. " +
      "If any two pairs commute, all four must commute.";
    sbInput.value = String(Math.min(n-1,...sbModel.first));
    drawBoxInput();
  }
  function changeBoxSize() {
    const n = Number(sbSize.value);
    sbPaths = sumBoxes.paths(n);
    const examples = {6:[[2,3],[3,2]],12:[[2,3,2],[6,2]],20:[[2,2,5],[5,2,2]],24:[[2,3,4],[3,2,4]]};
    [sbAB,sbCD].forEach((select,i) => {
      select.replaceChildren(...sbPaths.map((path,j)=>new Option(path.join(" × "),j)));
      select.selectedIndex = sbPaths.findIndex(path=>path.join()===examples[n][i].join());
    });
    sbInput.replaceChildren(...Array.from({length:n},(_,i)=>new Option(i,i)));
    drawBoxRules();
  }
  sbSize.onchange = changeBoxSize;
  sbAB.onchange = sbCD.onchange = drawBoxRules;
  sbInput.onchange = drawBoxInput;
  changeBoxSize();

  const pairSums = Symbolic.pairSumTools(SK_NUMBERS), pairReadings = el("pairReadings");
  pairSums.examples.forEach(([m,...low],i) => pairReadings.add(new Option(low.join(", ") + " · " + m,i)));
  function drawPairs() {
    const index = Number(pairReadings.value), [,p] = pairSums.examples[index];
    const {gaps,rows,sums} = pairSums.inspect(index);
    el("pairGapRule").textContent = "The three gaps are " + gaps.join(", ") +
      ". Try each as the first gap. The smallest number must be (" + p +
      " − first gap) ÷ 2, a nonnegative integer. The other two gaps must differ.";
    el("pairCount").textContent = rows.length === 1 ? "One possible original set" :
      rows.length + " different sets give exactly the same sums";
    el("pairOriginals").textContent = rows.map(row => "Gap " + (row[1]-row[0]) +
      "  →  " + row.join(", ")).join("\n");
    el("pairTable").textContent = sums.join(", ");
  }
  pairReadings.onchange = drawPairs;
  drawPairs();

  const entry = Symbolic.fibonacciEntryTools(SK_NUMBERS);
  const entryIndex = el("entryIndex"), entryModulus = el("entryModulus");
  function drawEntry() {
    const n = Number(entryIndex.value), m = Number(entryModulus.value);
    const {first,rank,basis,indices} = entry.inspect(n,m);
    const term = i => "F(" + i + ") = " + entry.fibonacci(i);
    let verdict = m + " does not divide this term.";
    if (first) verdict = "This is the first multiple of " + m + ".";
    else if (rank) verdict = "The first multiple of " + m + " occurs earlier, at position " + rank + ".";
    const proof = rank ? " Earlier checks: " + indices.map(term).join(", ") + "." : "";
    el("entryCheck").textContent = term(n) + ". " + verdict + proof;
    el("entryBasis").textContent = "Among the divisors of F(" + n +
      "), the ones first appearing here are the multiples of at least one of these numbers: " + basis.join(", ") + ".";
  }
  function changeEntry() {
    const examples = {6:[4,2,3,8],8:[7,3,5,21],10:[11,5,6,55],12:[6,4,9,11,16],15:[10,2,5,61]};
    entryModulus.replaceChildren(...examples[entryIndex.value].map(m => new Option(m,m)));
    drawEntry();
  }
  entryIndex.onchange = changeEntry;
  entryModulus.onchange = drawEntry;
  changeEntry();

  const entryBoxes = entry.labels.map(([p,d]) => {
    const label = document.createElement("label"), box = document.createElement("input");
    box.type = "checkbox";
    box.checked = d === 15 || d === 21;
    box.onchange = drawEntryCover;
    label.append(box," " + p.toLocaleString("en-US") + " (position " + d + ")");
    el("entryChoices").append(label);
    return box;
  });
  function drawEntryCover() {
    const chosen = entry.labels.filter((_,i) => entryBoxes[i].checked);
    const product = chosen.reduce((x,[p]) => x * BigInt(p),1n);
    const ranks = chosen.map(([,d]) => d);
    let result;
    if (entry.together(ranks)) {
      const extra = chosen.findIndex((_,i) => entry.together(ranks.filter((_,j) => j !== i)));
      result = extra < 0 ? "First appears at 105. Each selected prime is necessary." :
        "First appears at 105. You can remove " + chosen[extra][0].toLocaleString("en-US") + " and still get 105.";
    } else {
      const missing = [3,5,7].filter(q => !ranks.some(d => d % q === 0));
      result = "Appears earlier. Missing from the positions: " + missing.join(", ") + ".";
    }
    el("entryCover").textContent = "Product: " + product.toLocaleString("en-US") + ". " + result;
  }
  drawEntryCover();

  const gapReader = Symbolic.coprimeGapTools(SK_NUMBERS);
  const gapCase = el("coprimeGapCase");
  function drawCoprimeGap() {
    const [m,q] = gapCase.value.split(",").map(Number);
    // For 70, display the old cyclic word generated in the verified dataset.
    const gaps = m === 70 ? SK_NUMBERS.coprimeGapsBase70 : undefined;
    const {width,copies,left,right} = gapReader.inspect(m,q,gaps);
    el("coprimeGapRun").textContent = "From " + (left+1) + " through " + (right-1) +
      ", all " + (width-1) + " integers share a factor with " + m*q + ". Both endpoints " +
      left + " and " + right + " are coprime to " + m*q + ".";
    el("coprimeGapBound").textContent = "The greatest distance between consecutive survivors is " +
      width + ". It occurs " + copies + " times per period of " + m*q + ".";
  }
  gapCase.onchange = drawCoprimeGap;
  drawCoprimeGap();

  const alphabet = Symbolic.partitionAlphabetTools(SK_NUMBERS);
  const alphabetSource = el("alphabetSource"), alphabetLimit = el("alphabetLimit"), alphabetEnd = el("alphabetEnd");
  function drawAlphabet() {
    const parts = alphabetSource.value.split(",").map(Number);
    const n = Number(alphabetEnd.value), r = Number(alphabetLimit.value);
    const counts = alphabet.counts(parts,n);
    const [accepted,...fields] = alphabet.decode(r,counts);
    el("alphabetCounts").textContent = "Partition counts for totals 0 through " + n + ": " + counts.join(", ") + ".";
    if (accepted) {
      el("alphabetDecoded").textContent = "Forced sizes through " + n + ": " + (fields.join(", ") || "none") + ".";
    } else {
      const [d,low,high,actual] = fields;
      el("alphabetDecoded").textContent = "First impossible total: " + d + ". Smaller sizes give " + low +
        " ways. Adding size " + d + " gives " + high + ". The source requires " + actual + ".";
    }
    const pair = r ? alphabet.clash(r,parts) : [];
    let message = "With unlimited copies the original sizes are uniquely determined by all the counts.";
    if (pair.length) {
      message = "No set of sizes works for every total. Multiplying " + pair[0] + " by " + r +
        " one or more times reaches the other source size " + pair[1] + ". The first conflict is at total " + pair[1] + ".";
    } else if (r) {
      const example = alphabet.reaches(r,parts,12) ? "includes" : "excludes";
      message = "All totals can match. Take each source size and all its products with powers of " + r +
        ". This infinite set " + example + " size 12.";
    }
    el("alphabetTheorem").textContent = message;
  }
  alphabetSource.onchange = alphabetLimit.onchange = alphabetEnd.onchange = drawAlphabet;
  drawAlphabet();

  const divisorMinimum = Symbolic.leastDivisorTools(SK_NUMBERS);
  const divisorCount = el("leastDivisorCount");
  function drawDivisorMinimum() {
    const d = Number(divisorCount.value);
    const candidates = d <= 9 ? divisorMinimum.candidates(d) : [];
    let amount, explanation = "";
    if (d === 1) {
      amount = divisorMinimum.least(d);
      explanation = "The empty product is 1. Its only positive divisor is 1.";
    } else {
      for (const p of [2,3]) {
        let k = 0, remaining = d;
        while (remaining % p === 0) { k++; remaining /= p; }
        if (remaining !== 1) continue;
        const items = divisorMinimum.prefix(p,k);
        const product = items.reduce((a,b) => a*b,1);
        amount = product ** (p-1);
        explanation = "For " + p + "^" + k + " divisors the SK stream supplies " +
          items.join(", ") + ". " + (p === 2 ? "Their product" : "The square of their product") +
          " is " + amount.toLocaleString("en-US") + ".";
        break;
      }
      if (candidates.length) amount = divisorMinimum.least(d);
    }
    el("leastDivisorResult").textContent = "Smallest integer: " + amount.toLocaleString("en-US") + ".";
    el("leastDivisorPlans").textContent = candidates.length ?
      "Assign larger exponents to smaller primes. The remaining candidates are " + candidates.join(", ") + "." : "";
    el("leastDivisorPlans").hidden = !candidates.length;
    el("leastDivisorOffers").textContent = explanation;
    el("leastDivisorOffers").hidden = !explanation;
  }
  divisorCount.onchange = drawDivisorMinimum;
  drawDivisorMinimum();

  const rowLcm = Symbolic.pascalLcmTools(SK_NUMBERS);
  const lcmRow = el("lcmRow"), lcmPrime = el("lcmPrime"), lcmRank = el("lcmRank");
  function drawRowLcm() {
    const n = Number(lcmRow.value), p = Number(lcmPrime.value);
    const {count,exponent,pick} = rowLcm.inspect(n,p);
    const factors = rowLcm.factors(n);
    const total = factors.reduce((x,factor) => x * factor, 1);
    el("lcmFactors").textContent = "Row LCM = " + total.toLocaleString("en-US") +
      (factors.length > 1 ? " = " + factors.join(" × ") : "") + ".";
    const columns = Array.from({length:count}, (_,j) => pick(j));
    const largestPower = p**exponent;
    el("lcmPeak").textContent = "The largest power of " + p + " dividing an entry is " +
      p + "^" + exponent + " = " + largestPower + ". " + count +
      (count === 1 ? " entry attains it." : " entries attain it.");
    const coefficients = [1];
    for (let k = 0; k < n; k++) coefficients.push(coefficients[k] * (n-k) / (k+1));
    const cells = coefficients.map((coefficient,k) => {
      const cell = document.createElement("span"), index = document.createElement("small");
      index.textContent = "k=" + k;
      const maximal = columns.includes(k);
      if (maximal) cell.className = "lcmMax";
      cell.setAttribute("role","group");
      cell.setAttribute("aria-label","Column " + k + ", coefficient " + coefficient +
        (maximal ? ", maximal exponent of " + p : ""));
      cell.append(index, String(coefficient));
      return cell;
    });
    el("lcmEntries").replaceChildren(...cells);
    lcmRank.replaceChildren(...Array.from({length:count+1}, (_,j) => new Option(String(j),String(j))));
    function readRank() {
      const j = Number(lcmRank.value), k = j === count ? pick(j) : columns[j];
      el("lcmReading").textContent = k === null ? "No column at rank " + j + ". The list is exhausted." :
        "Rank " + j + " gives column k = " + k + ", with coefficient " + coefficients[k] + ".";
    }
    lcmRank.onchange = readRank;
    readRank();
  }
  lcmRow.onchange = lcmPrime.onchange = drawRowLcm;
  drawRowLcm();

  const inspectGcdAssignment = Symbolic.gcdAssignmentTools(SK_NUMBERS);
  const gcdBoardSize = el("gcdBoardSize"), gcdPermissions = el("gcdPermissions");
  const gcdAllowed = Array.from({length:9}, (_,i) => {
    const label = document.createElement("label"), input = document.createElement("input");
    input.type = "checkbox";
    input.checked = i === 0;
    input.setAttribute("aria-label", "Allow gcd " + (i+1));
    label.append(input, String(i+1));
    gcdPermissions.append(label);
    input.onchange = drawGcdAssignments;
    return input;
  });
  function drawGcdAssignments() {
    const size = Number(gcdBoardSize.value);
    gcdAllowed.forEach((input,i) => { input.parentElement.hidden = i >= size; });
    const rule = gcdAllowed.slice(0,size).map(input => input.checked);
    const {count,odd,fault} = inspectGcdAssignment(rule);
    el("gcdAssignmentTotal").textContent = count.toLocaleString("en-US") +
      (count === 1 ? " assignment" : " assignments") + " · " + (odd ? "odd" : "even") + ".";
    el("gcdAssignmentReason").textContent = fault
      ? "The rule first differs from the squares at " + fault + ". Keeping choices 1 through " +
        fault + " fixes an even count at every size from " + fault + " onward."
      : "Exactly the squares through " + size + " are checked. Every size from 1 through " +
        size + " has an odd count.";
  }
  gcdBoardSize.onchange = drawGcdAssignments;
  drawGcdAssignments();

  (()=>{
    const scan=Symbolic.primeRunTools(SK_NUMBERS);
    const span=el("runSpan"), mode=el("runMode");
    function render() {
      const [a,b]=span.value.split(",").map(Number);
      const {rows,kept,raw,picks}=scan(a,b,mode.value);
      const reverse=raw[0]===2;
      el("runResult").textContent=picks?
        (reverse?(mode.value==="auto"?"Restarted from the right":"Right to left works"):"Left to right works"):
        "This pass got stuck";
      const note={
        24:"All first choices are distinct. No rows need a decision.",
        140:"Both ends want 7. The one that chooses second can take another prime.",
        2184:"From the left, 2184 takes 13. That leaves 2197 = 13³ with no choice. Starting from the right gives 2184 its next choice, 2.",
        3740:"From the right, 3757 takes 17, 3751 takes 11, 3750 takes 5 and 3744 takes 2. That leaves 3740 with nothing."
      };
      el("runExplain").textContent=note[a]+(kept.length?
        " Remaining lists in order of preference."+(picks?" Bold primes are the final choices.":" Try the other direction."):"");
      el("runRows").replaceChildren(...kept.map(i=>{
        const line=document.createElement("div");
        const n=document.createElement("span");
        n.textContent=a+i;
        line.append(n);
        for(const p of rows[i]) {
          const item=document.createElement(picks && picks[i]===p?"strong":"span");
          item.textContent=p;
          line.append(item);
        }
        return line;
      }));
      el("runFull").textContent=picks?picks.map((p,i)=>(a+i)+" → "+p).join(" · "):
        "No complete assignment in this order. This alone cannot rule out a solution.";
      el("runRaw").textContent="SK returned ["+raw.join(", ")+
        "]. The first entry gives the direction (1 forward, 2 backward), followed by the chosen labels in reverse visit order. An empty list means the pass failed.";
    }
    el("runTerms").textContent=Object.entries(SK_NUMBERS.primeRun).map(([k,t])=>k+" := "+t).join("\n");
    span.onchange=mode.onchange=render;
    render();
  })();

  const readMatching = Symbolic.representativeTools(SK_NUMBERS);
  const slotNames = ["A","B","C"];
  const slotInputs = [[0,1],[1,2],[0]].map((allowed, i) => {
    const row = document.createElement("tr");
    const header = document.createElement("th");
    header.scope = "row"; header.textContent = String(i+1); row.append(header);
    const inputs = slotNames.map((name, j) => {
      const input = document.createElement("input"), label = document.createElement("label");
      input.type = "checkbox"; input.checked = allowed.includes(j);
      input.setAttribute("aria-label", "Person " + (i+1) + " may take " + name);
      label.append(input); row.insertCell().append(label);
      input.onchange = drawMatching;
      return input;
    });
    el("slotChoices").append(row);
    return inputs;
  });
  function drawMatching() {
    const rows = slotInputs.map(row => row.flatMap((input, j) => input.checked ? [j] : []));
    const [success, ...answer] = readMatching(rows, [0,1,2]);
    if (success) {
      el("slotAnswer").textContent = "Assignment: " + answer.map((person, j) =>
        slotNames[j] + " → person " + person).join(", ") + ".";
      return;
    }
    const people = answer.sort((a,b) => a-b);
    const names = Array.from(new Set(people.flatMap(i => rows[i-1]))).sort().map(j => slotNames[j]);
    const group = people.length === 1 ? "Person " : "People ";
    el("slotAnswer").textContent = group + people.join(", ") + " can use " +
      (names.length ? "only " + names.join(", ") : "no slots") + ". " + people.length +
      (people.length === 1 ? " person needs " : " people need ") + people.length +
      (people.length === 1 ? " slot" : " distinct slots") + ". Through person " +
      people.at(-1) + ", removing any one of the listed people restores a complete assignment.";
  }
  drawMatching();

  const ruRun=Symbolic.repunitTools(SK_NUMBERS);
  const ruPair=el("ruPair"), ruLength=el("ruLength");
  for (let k=4;k<=13;k++) ruLength.add(new Option(k,k));
  function loadRepunits() {
    const c=Number(ruPair.value), d=c-2;
    const {values,residues,other,right,entry,period}=ruRun(c);
    ruLength.value=String(c===90 ? 13 : c===5 ? 5 : 7);
    el("ruRule").textContent="Start at 0. Double the remainder and add 1, then take the remainder modulo "+
      d+" ("+c+" − 2). Each tile shows the length above its remainder.";
    el("ruExplain").textContent="The first repeat is "+residues[entry]+" at lengths "+entry+
      " and "+(entry+period)+". The cycle starts at length "+entry+" and repeats every "+
      period+(period===1 ? " step." : " steps.");
    function draw() {
      const k=Number(ruLength.value);
      function card(b,n,v,r) {
        const box=document.createElement("div"), title=document.createElement("strong");
        const value=document.createElement("span");
        title.textContent="1".repeat(n)+" in base "+b;
        value.textContent="Value "+v+" · Remainder "+r;
        box.append(title,value);
        return box;
      }
      el("ruValues").replaceChildren(card(2,k,values[k],residues[k]),card(c,3,other,right));
      el("ruVerdict").textContent=values[k]===other ?
        "Exact match. Both strings give "+other+"." : residues[k]===right ?
        "Same remainder, different numbers. Check the full values above." :
        "Different remainders rule out a match.";
      el("ruOrbit").replaceChildren(...residues.map((r,i)=>{
        const tile=document.createElement("div"), index=document.createElement("span");
        const value=document.createElement("strong");
        tile.setAttribute("role","listitem");
        tile.setAttribute("aria-label","Length "+i+", remainder "+r);
        index.textContent=i;
        value.textContent=r;
        if (i===3 || i===k) tile.className="ruSelected";
        tile.append(index,value);
        return tile;
      }));
    }
    ruLength.onchange=draw;
    draw();
  }
  ruPair.addEventListener("change",loadRepunits);
  loadRepunits();

  const sxRun=Symbolic.suffixTools(SK_NUMBERS);
  function loadSuffixTests() {
    const n=Number(el("sxDivisor").value);
    const {words,members,best,full,multiple}=sxRun(n);
    const stat=(title,value)=>{
      const box=document.createElement("div"), label=document.createElement("span");
      const strong=document.createElement("strong");
      label.textContent=title;
      strong.textContent=value;
      box.append(label,strong);
      return box;
    };
    el("sxStats").replaceChildren(stat("Least 0–1 multiple",multiple),
      stat("States",words.length),stat("Fixed tests",words.length-1),
      stat("Adaptive · worst case",best(full).depth));
    function group(title,pool) {
      const row=document.createElement("div"), label=document.createElement("b");
      label.textContent=title;
      row.append(label);
      for (const w of members(pool)) {
        const tile=document.createElement("span");
        tile.textContent=w;
        row.append(tile);
      }
      return row;
    }
    function show(pool,used) {
      const {depth,yes,no,suffix}=best(pool);
      el("sxChoice").hidden=!depth;
      if (!depth) {
        el("sxQuestion").textContent="State identified in "+used+(used===1?" question.":" questions.");
        el("sxGroups").replaceChildren(group("Example",pool));
        el("sxCount").textContent="Other prefixes in this state give the same answers for every ending.";
        el("sxReset").focus({preventScroll:true});
        return;
      }
      el("sxQuestion").textContent="Question "+(used+1)+". "+(suffix ?
        "Append "+suffix+". Is the result divisible by "+n+"?" :
        "Is the original number already divisible by "+n+"?");
      el("sxGroups").replaceChildren(group("Yes",yes),group("No",no));
      el("sxCount").textContent=members(pool).length+" states left · At most "+depth+
        (depth===1?" question":" questions")+" including this one.";
      el("sxYes").onclick=()=>show(yes,used+1);
      el("sxNo").onclick=()=>show(no,used+1);
    }
    el("sxReset").onclick=()=>show(full,0);
    show(full,0);
  }
  el("sxDivisor").addEventListener("change",loadSuffixTests);
  loadSuffixTests();

  const wd=Symbolic.weirdTools(SK_NUMBERS);
  const wdSelect=el("wdSelect");
  for (const {n} of wd.examples) wdSelect.add(new Option(String(n),String(n)));
  function loadWeird() {
    const {n,k,p,q,m,excess,tries,first,endToEnd}=wd.solve(Number(wdSelect.value));
    el("wdFactors").textContent=n+" = 2^"+k+" × "+p+" × "+q+"    ·    M = "+m;
    const parts=[];
    for (let i=0;i<=k;i++) {
      parts.push(2**i,2**i*p,2**i*q);
      if (i<k) parts.push(2**i*p*q);
    }
    el("wdParts").textContent="Proper divisors · "+parts.sort((a,b)=>a-b).join(", ");
    el("wdBalance").textContent=(n+excess)+" − "+n+" = "+excess+" to leave out";
    const verdict=el("wdDecision");
    verdict.textContent=(first<0 ? "Impossible. This is a weird number. " :
      "Possible. The first fit uses "+first+" × "+q+". ")+
      (endToEnd ? "SK starts from the exponent and both primes." :
        "JavaScript supplies the excess to the SK test.");
    el("wdGuide").textContent="Each tile shows units of "+q+" above the remainder after taking as many units of "+
      p+" as possible. A remainder from 0 to "+m+" fits. Select a tile to check it.";
    const tiles=el("wdTiles");
    function pick(index) {
      const {j,b,r,omit}=tries[index];
      Array.from(tiles.children).forEach((tile,i)=>tile.setAttribute("aria-pressed",i===index));
      const line=document.createElement("strong"), note=document.createElement("span");
      line.textContent=excess+" = "+j+" × "+q+" + "+b+" × "+p+" + "+r;
      note.textContent=omit.length ? "Leave out "+omit.join(" + ")+". The remaining divisors add up to "+n+"." :
        "The powers of two add up to "+m+". They cannot cover "+r+".";
      el("wdExplain").replaceChildren(line,note);
    }
    tiles.replaceChildren(...tries.map(({j,r})=>{
      const btn=document.createElement("button"), label=document.createElement("span");
      const value=document.createElement("strong");
      btn.type="button";
      label.textContent=j+" × "+q;
      value.textContent=r+(r<=m?" fits":" over");
      btn.append(label,value);
      btn.onclick=()=>pick(j);
      return btn;
    }));
    pick(Math.max(first,0));
  }
  wdSelect.addEventListener("change",loadWeird);
  loadWeird();

  const dh=Symbolic.halvesTools(SK_NUMBERS);
  const dhSelect=el("dhSelect");
  for (const {n} of dh.examples) dhSelect.add(new Option(String(n),String(n)));
  function loadHalves() {
    const {n,k,m,p,q,t,whole,halves,splits}=dh.solve(Number(dhSelect.value));
    const r0=whole[0].r;
    el("dhFactors").textContent=n+" = 2^"+k+" × "+p+" × "+q+"    ·    M = "+m;
    el("dhMove").textContent="Left starts at "+n+". Right starts at "+(n+t)+
      ". The difference is "+t+", so move "+(t/2)+" to the left.";
    if (splits===null) {
      el("dhCount").textContent="The shortcut does not apply";
      el("dhRule").textContent="SK can make the full difference of "+t+". Checking each choice separately gives "+
        halves.filter(x=>x.r<=m).length+" splits from "+halves.length+" choices.";
    } else {
      el("dhCount").textContent="SK finds "+splits+" equal "+(splits===1?"split":"splits");
      el("dhRule").textContent="The smaller divisors cannot make "+t+". Dividing "+t+" by "+p+
        " leaves "+r0+". "+(r0%2 ? "Odd, so no choice works." : "Even, so every choice works.");
    }
    el("dhGuide").textContent="Choose how many units of "+q+" to move. Then take as many units of "+p+
      " as you can. The powers of two cover any remainder up to "+m+".";
    const parts=[];
    for (let i=0;i<=k;i++) parts.push(2**i,2**i*p,2**i*q,2**i*p*q);
    parts.sort((a,b)=>a-b);
    const choices=el("dhChoices");
    function show(index) {
      Array.from(choices.children).forEach((btn,i)=>btn.setAttribute("aria-pressed",i===index));
      const {j,b,r,omit}=halves[index];
      el("dhCalculation").textContent=(t/2)+" = "+j+" × "+q+" + "+b+" × "+p+" + "+r+
        (r>m ? ". The remainder exceeds "+m+"." : "");
      el("dhSides").hidden=r>m;
      if (r>m) return;
      const left=[n,...omit], right=parts.filter(x=>!left.includes(x));
      const side=(label,values)=>{
        el("dh"+label).textContent=label+" = "+values.reduce((s,x)=>s+x,0);
        el("dh"+label+"Sum").textContent=values.join(" + ");
      };
      side("Left",left);
      side("Right",right);
    }
    choices.replaceChildren(...halves.map(({j,r})=>{
      const btn=document.createElement("button"), units=document.createElement("strong");
      btn.type="button";
      units.textContent=j+" × "+q;
      btn.append(units,r<=m?"Fits":"Too much left");
      btn.onclick=()=>show(j);
      return btn;
    }));
    show(0);
  }
  dhSelect.addEventListener("change",loadHalves);
  loadHalves();

  const aliquot=Symbolic.amicableTools(SK_NUMBERS);
  const aqStart=el("aqStart");
  const aqPresets=[220,284,6,28,36,49,12,13,1];
  for (const n of [...aqPresets,...Array.from({length:300},(_,i)=>i+1).filter(i=>!aqPresets.includes(i))])
    aqStart.add(new Option(n,n));
  function drawAliquot() {
    const n=Number(aqStart.value), [a,b]=aliquot(n);
    el("aqPath").textContent=[n,a,b].join(" → ");
    el("aqKind").textContent=a===n ? "Perfect. One step already returns to the start." :
      b===n ? "Amicable. Two different numbers return to each other." :
      b===0 ? "The chain reaches 0. We keep it at 0." :
      "No return to "+n+" in these two steps.";
    function check(v,total) {
      const card=document.createElement("div"), title=document.createElement("strong");
      const expression=document.createElement("span");
      title.textContent="Sum "+v+" = "+total;
      const groups=[];
      let s=0;
      if (v>1) {groups.push("1"); s=1;}
      for (let d=2;d*d<=v;d++) if (v%d===0) {
        const q=v/d;
        groups.push(q===d ? String(d) : "("+d+" + "+q+")");
        s+=q===d ? d : d+q;
      }
      if (s!==total) throw Error("Divisors disagree with the SK result");
      expression.textContent=groups.length ? groups.join(" + ") :
        v===0 ? "0 by convention" : "No proper divisors";
      card.append(title,expression);
      return card;
    }
    el("aqRows").replaceChildren(check(n,a),check(a,b));
    const next=n===220 ? 284 : 220;
    el("aqSwap").textContent="Start at "+next;
    el("aqSwap").onclick=()=>{ aqStart.value=next; drawAliquot(); };
  }
  aqStart.addEventListener("change",drawAliquot);
  drawAliquot();

  const splitFraction = Symbolic.oppositeTools(SK_NUMBERS);
  const odNum=el("odNum"), odDenom=el("odDenom");
  for (let i=3;i<=30;i++) odNum.add(new Option(i,i));
  for (let i=1;i<=64;i++) odDenom.add(new Option(i,i));
  function drawOpposite() {
    const a=Number(odNum.value), n=Number(odDenom.value), key=a+"/"+n;
    const status=el("odStatus"), rows=el("odPairs"), reason=el("odWhy");
    const gcd=(x,y)=>y ? gcd(y,x%y) : x;
    rows.replaceChildren();
    const c=gcd(a,n);
    if (c>1) {
      status.textContent = "Reduce "+key+" to "+a/c+"/"+n/c+" first.";
      reason.textContent = "This test uses coprime inputs and a numerator of at least 3. The fractions 1/m and 2/m always split into two equal parts.";
      return;
    }
    const {ds,pair}=splitFraction(a,n);
    const [x,y]=pair;
    status.textContent = pair.length ? key+" = 1/"+x+" + 1/"+y :
      key+" has no split into two unit fractions.";
    function add(fields,type) {
      const row=document.createElement("div");
      row.className=type;
      for (const field of fields) {
        const val=document.createElement("span");
        val.textContent=field;
        row.append(val);
      }
      rows.append(row);
    }
    add(["Divisor","Partner","Remainder mod "+a],"odHead");
    const d=ds.find(i=>ds.some(j=>(i+j)%a===0)), e=ds.find(j=>(d+j)%a===0);
    for (const i of ds) add([i,n/i,i%a],i===d || i===e ? "odHit" : "");
    if (pair.length) {
      const q=(d+e)/a;
      reason.textContent = "Use "+d+" and "+e+". Their sum divided by "+a+" is "+q+
        ". Multiply the partners "+n/e+" and "+n/d+" by "+q+" to get "+x+" and "+y+".";
    } else {
      reason.textContent = "The last column contains every possible remainder among the divisors of "+n+
        ". No two add to "+a+"."+(a===15 && (n&(n-1))===0 ?
          " Powers of 2 cycle through 1, 2, 4 and 8 modulo 15. Even a larger power cannot help." : "");
    }
  }
  function tryOpposite(label) {
    [odNum.value,odDenom.value]=label.split("/");
    drawOpposite();
  }
  for (const button of el("odExamples").querySelectorAll("button"))
    button.addEventListener("click",()=>tryOpposite(button.textContent));
  odNum.addEventListener("change",drawOpposite);
  odDenom.addEventListener("change",drawOpposite);
  tryOpposite("15/16");

  const labelPrograms = Symbolic.lateLabelTools(SK_NUMBERS);
  const ltInputs = [el("ltFirst"),el("ltSecond"),el("ltLast")];
  function drawLateLabels() {
    const [a,b,x] = ltInputs.map(s=>Number(s.value));
    const rows = el("ltRows");
    rows.replaceChildren();
    const compare = (run,title)=>{
      const plays = [run(a,b,x),run(1,3,x)], shared = plays[0].state===plays[1].state;
      const heading = document.createElement("strong");
      heading.textContent = title+" · "+plays[0].size+" programs";
      rows.append(heading);
      plays.forEach(({state,report},i)=>{
        const row = document.createElement("div"), cards = document.createElement("span");
        const program = document.createElement("b"), result = document.createElement("span");
        const [d,...primes] = report;
        cards.textContent = "("+(i ? [1,3,x] : [a,b,x]).join(", ")+")";
        program.textContent = "Program "+state;
        result.textContent = "× "+d+" → labels "+primes.join(", ");
        if (shared) row.className = "ltShared";
        row.append(cards,program,result);
        rows.append(row);
      });
      if (shared) return "one shared program for all eight endings";
      return plays[0].report.every((v,i)=>v===plays[1].report[i]) ?
        "different programs that agree on this last card" : "different programs and answers";
    };
    const fixed = compare(labelPrograms.fixed,"Smallest labels first");
    const delayed = compare(labelPrograms.delayed,"Any optimal labels");
    el("ltNote").textContent = "With fixed choices, "+fixed+". With flexible choices, "+delayed+".";
  }
  ltInputs.forEach((select,i)=>{
    for (let n=1;n<=8;n++) select.add(new Option(n,n));
    select.value = [3,3,2][i];
    select.addEventListener("change",drawLateLabels);
  });
  drawLateLabels();

  const inspectRatios = Symbolic.ratioTools(SK_NUMBERS);
  const gpTarget = el("gpTarget");
  const examples = [36,32,288,800,900,8,12,72];
  for (const n of [...examples,...Array.from({length:128},(_,i)=>i+1).filter(n=>!examples.includes(n))])
    gpTarget.add(new Option(n,n));
  function showRatios() {
    const n = Number(gpTarget.value), whole = el("gpScope").value==="whole";
    const {keep,a,b,r,count,strict,earlier,factors} = inspectRatios(n);
    const display = factors.map(([p,e])=>p+"^"+e).join(" × ");
    const ternary = factors.map(([,e])=>e.toString(3)).join(", ");
    el("gpPowers").textContent = n===1 ? "1 has no prime factors." :
      n+" = "+display+"   ·   Exponents in base three: "+ternary;
    const rows = earlier.filter(([u,v])=>!whole || v%u===0);
    el("gpStatus").textContent = keep ? "Keep "+n+". No earlier pair completes a progression." :
      "Skip "+n+". "+rows.length+" earlier "+(rows.length===1 ? "pair works." : "pairs work.");
    const gcd = (s,t)=>t ? gcd(t,s%t) : s;
    el("gpRows").replaceChildren(...rows.map(([u,v])=>{
      const row = document.createElement("div"), triple = document.createElement("strong");
      const ratio = document.createElement("span"), choice = document.createElement("small");
      const d=gcd(u,v);
      triple.textContent = u+" → "+v+" → "+n;
      ratio.textContent = "× "+(v/d)+(u===d ? "" : "/"+(u/d));
      if (a===u && b===v) {
        row.className="gpChoice";
        choice.textContent = "SK choice";
        ratio.textContent = "× "+r;
      }
      row.append(triple,ratio,choice);
      return row;
    }));
    el("gpTotal").textContent = "SK count before checking order or ratio: "+count+
      ". SK count of earlier pairs with an integer ratio: "+strict+".";
  }
  el("gpScope").onchange = gpTarget.onchange = showRatios;
  showRatios();

  const inspectComplexity = Symbolic.complexityTools(SK_NUMBERS);
  function showComplexity() {
    const n = Number(el("icLevel").value), mode = el("icMode").value;
    const rows = inspectComplexity(n,mode);
    const comment = n===11 ? "Three different polynomials use eight ones each." :
      "Six polynomials use eleven ones each. Three come from 11 and three from 32 + 1.";
    el("icNote").textContent = comment+" "+({
      one:"All rows agree at x = 1.",
      two:"At x = 2 every result is different.",
      cost:"Replace multiplication with addition and use x = 1."
    })[mode];
    const cards = rows.map(({coefficients,formula,fromTriple,result})=>{
      const item = document.createElement("details");
      const line = document.createElement("summary"), answer = document.createElement("strong");
      const origin = document.createElement("small"), expr = document.createElement("span");
      const full = document.createElement("p");
      origin.textContent = n===11 ? "From 11" : fromTriple ? "Triple 11" : "32 + 1";
      const powers = ["","²","³","⁴","⁵"];
      expr.textContent = coefficients.map((v,i)=>v ? (v===1 ? "" : v)+"x"+powers[i] : "")
        .filter(Boolean).join(" + ");
      answer.textContent = mode==="cost" ? result+" ones" : "= "+result;
      if (n===33 && !fromTriple) item.className = "icExtra";
      line.append(origin,expr,answer);
      full.textContent = formula;
      item.append(line,full);
      return item;
    });
    el("icRows").replaceChildren(...cards);
  }
  el("icMode").onchange = el("icLevel").onchange = showComplexity;
  showComplexity();

  const productSum = Symbolic.productSumTools(SK_NUMBERS);
  const psLevel = el("psLevel");
  for (let i=0;i<=10;i++) psLevel.add(new Option(i,i));
  function showProductSum(r) {
    const {k,p,min,shown,smaller} = productSum(r);
    psLevel.value = r;
    el("psNext").disabled = r===10;
    el("psHeadline").textContent = k+" numbers · minimum "+min;
    el("psVerdict").textContent = smaller ?
      "Both rows give "+p+". A smaller value works. Use "+smaller.join(", ")+" and "+
        (k-smaller.length)+" ones to get "+min+"." :
      shown.length+" different lists attain the minimum. Reordering a list does not count.";
    el("psForms").replaceChildren(...shown.map(({xs,ones,j})=>{
      const line = document.createElement("div"), a = document.createElement("strong");
      const b = document.createElement("span");
      a.textContent = xs.join(" × ")+" = "+p;
      b.textContent = xs.join(" + ")+" + "+ones+" ones = "+p;
      if (r && j===r+2) {
        const badge = document.createElement("small");
        badge.textContent = "New at this step";
        line.append(badge);
      }
      line.append(a,b);
      return line;
    }));
  }
  psLevel.onchange = ()=>showProductSum(Number(psLevel.value));
  el("psStart").onclick = ()=>showProductSum(0);
  el("psNext").onclick = ()=>showProductSum(Number(psLevel.value)+1);
  el("psFive").onclick = ()=>showProductSum(6);
  showProductSum(1);

  const priceCards = Symbolic.primeMultiplierTools(SK_NUMBERS);
  const priceInputs = Array.from("ABCD",name=>{
    const label = document.createElement("label"), box = document.createElement("select");
    for (const x of [1,2,3,4,5,6,7,8,10,14,15,21,30,35,42,70,105,210])
      box.add(new Option(x,x));
    label.append("Card "+name+" ",box);
    el("pxInputs").append(label);
    box.onchange = showPrice;
    return box;
  });
  function showPrice() {
    const cards = priceInputs.map(s=>Number(s.value));
    const {price,assigned,cuts} = priceCards(cards);
    el("pxPrice").textContent = price===1 ? "No multiplier needed. Each card already has a distinct label." :
      "Smallest multiplier  ·  "+(cuts.length>1 ? cuts.map(c=>c.p).join(" × ")+" = " : "")+price;
    el("pxProof").replaceChildren(...assigned.map((p,i)=>{
      const tile = document.createElement("div"), title = document.createElement("strong");
      const status = document.createElement("small");
      title.textContent = "ABCD"[i]+" → "+p;
      status.textContent = cards[i]%p ? "From multiplier" : "Already divides";
      if (cards[i]%p) tile.className = "pxSupplied";
      tile.append(title,cards[i]+" × "+price+" = "+(cards[i]*price),status);
      return tile;
    }));
    el("pxWhy").textContent = price===1 ? "The smallest positive integer is 1." : "Why can’t we pay less?";
    el("pxBounds").replaceChildren(...cuts.map(({p,need,ids,possible})=>{
      const line = document.createElement("p");
      const pool = possible.length ? possible.join(", ") : "none";
      line.textContent = "For "+ids.map(i=>"ABCD"[i]).join(", ")+
        ", count all original prime options plus every prime below "+p+" ("+pool+"). "+
        ids.length+" − "+possible.length+" = "+need+". The multiplier must supply at least "+
        need+" "+(need===1 ? "prime" : "distinct primes")+" of size "+p+" or larger.";
      return line;
    }));
  }
  function setPrice(cards) {
    priceInputs.forEach((s,i)=>{ s.value = cards[i]; });
    showPrice();
  }
  el("pxReuse").onclick = ()=>setPrice([2,4,8,15]);
  el("pxMove").onclick = ()=>setPrice([15,5,6,7]);
  el("pxClear").onclick = ()=>setPrice([1,1,1,1]);
  setPrice([2,4,8,15]);

  const readWordRing = Symbolic.wordRingTools(SK_NUMBERS);
  const spell = (value, width) => value.toString(2).padStart(width, "0").replaceAll("0","A").replaceAll("1","B");
  const wordChoices = Array.from({length:4}, (_,i) => {
    const label = document.createElement("label"), select = document.createElement("select");
    label.append("After " + spell(i,2) + " ", select);
    select.add(new Option("A first", "0")); select.add(new Option("B first", "1", true, true));
    el("wordRingChoices").appendChild(label);
    return select;
  });
  function drawWordRing() {
    const {letters, windows, trap} = readWordRing(wordChoices.map(select => Number(select.value)));
    const word = letters.map(x => x ? "B" : "A").join("");
    el("wordRingVerdict").textContent = windows.length === 8
      ? word + " is a complete ring. All 8 words occur once."
      : "The walk emitted " + word + " and stopped at AA after " + windows.length + " of 8 words.";
    el("wordRingWindows").replaceChildren(...windows.map(w => {
      const item = document.createElement("code"); item.textContent = spell(w,3); return item;
    }));
    el("wordRingReason").textContent = trap
      ? "These last exits form a cycle away from AA: " + trap.map(v => spell(v,2)).join(" → ") + "."
      : "Following the last exit from any other ending leads back to AA.";
  }
  wordChoices.forEach(select => { select.onchange = drawWordRing; });
  drawWordRing();

  const degreeTool = Symbolic.degreeListTools(SK_NUMBERS);
  const degreeChoice = el("degreeChoice"), degreeSwitch = el("degreeSwitch");
  for (const [i, example] of SK_NUMBERS.degreeLists.examples.entries()) {
    degreeChoice.add(new Option(example.degrees.join(", "), i));
  }
  let firstGraph, otherGraph, showOther;
  function drawDegreeGraph() {
    const {degrees, rows} = SK_NUMBERS.degreeLists.examples[Number(degreeChoice.value)];
    const edges = showOther ? otherGraph : firstGraph;
    const canvas = el("degreePlot");
    degreeSwitch.disabled = !otherGraph;
    degreeSwitch.textContent = showOther ? "Restore the first graph" : "Switch two edges";
    canvas.hidden = edges === null;
    el("degreeRows").textContent = "Largest-first reduction: " + rows.map(r => "(" + r.join(", ") + ")").join(" → ");
    if (edges === null) {
      const [d, ...rest] = rows[rows.length-1];
      const count = rest.filter(x => x > 0).length;
      el("degreeVerdict").textContent = "Impossible. A remaining vertex needs " + d +
        " distinct neighbors, but only " + count + (count === 1 ? " other vertex has" : " other vertices have") + " capacity.";
      el("degreeEdges").textContent = "";
      return;
    }
    el("degreeVerdict").textContent = showOther ? "Two edges switched. Every person keeps the same count." :
      "Possible. The SK term returns a graph with these degrees.";
    const labels = edges.map(([a,b]) => a + "–" + b).join(", ");
    el("degreeEdges").textContent = "Edges: " + (labels || "none") + ".";
    canvas.setAttribute("aria-label", "Friendship graph. Edges: " + (labels || "none"));
    const ctx = canvas.getContext("2d"), n = degrees.length;
    const points = degrees.map((_,i) => {
      const angle = 2*Math.PI*i/n - Math.PI/2;
      return [canvas.width/2 + 86*Math.cos(angle), canvas.height/2 + 86*Math.sin(angle)];
    });
    ctx.clearRect(0,0,canvas.width,canvas.height);
    ctx.strokeStyle = "#396854"; ctx.lineWidth = 2;
    for (const [a,b] of edges) {
      ctx.beginPath(); ctx.moveTo(...points[a-1]); ctx.lineTo(...points[b-1]); ctx.stroke();
    }
    ctx.font = "15px sans-serif"; ctx.textAlign = "center"; ctx.textBaseline = "middle";
    points.forEach(([x,y],i) => {
      ctx.beginPath(); ctx.arc(x,y,13,0,2*Math.PI); ctx.fillStyle = "#e2efe6"; ctx.fill(); ctx.stroke();
      ctx.fillStyle = "#172f25"; ctx.fillText(String(i+1),x,y);
    });
  }
  degreeChoice.onchange = () => {
    firstGraph = degreeTool.witness(SK_NUMBERS.degreeLists.examples[Number(degreeChoice.value)].degrees);
    otherGraph = firstGraph && degreeTool.alternative(firstGraph);
    showOther = false;
    drawDegreeGraph();
  };
  degreeSwitch.onclick = () => { showOther = !showOther; drawDegreeGraph(); };
  degreeChoice.onchange();

  const measurePolygon = Symbolic.latticeAreaTools(SK_NUMBERS);
  const polygonSelect = el("polygonShape"), polygonScale = el("polygonScale");
  for (const [i, shape] of SK_NUMBERS.latticeArea.examples.entries()) {
    polygonSelect.add(new Option(shape.label, i, false, shape.label === "Square frame"));
  }
  function drawLatticePolygon() {
    const index = Number(polygonSelect.value), n = Number(polygonScale.value);
    const result = measurePolygon(index), {rings} = SK_NUMBERS.latticeArea.examples[index];
    const {interior, total} = result.scales[n-1];
    const canvas = el("latticePolygonPlot"), ctx = canvas.getContext("2d");
    const scaled = rings.map(r => r.map(([x,y]) => [n*x,n*y]));
    const all = scaled.flat(), maxX = Math.max(...all.map(v=>v[0])), maxY = Math.max(...all.map(v=>v[1]));
    const unit = Math.min((canvas.width-40)/maxX, (canvas.height-40)/maxY);
    const px = x => (canvas.width-unit*maxX)/2 + x*unit;
    const py = y => (canvas.height+unit*maxY)/2 - y*unit;
    ctx.clearRect(0,0,canvas.width,canvas.height);
    const outline = new Path2D();
    for (const r of scaled) {
      r.forEach(([x,y],i) => i ? outline.lineTo(px(x),py(y)) : outline.moveTo(px(x),py(y)));
      outline.closePath();
    }
    ctx.fillStyle = "#e1f3e8"; ctx.fill(outline,"evenodd");
    ctx.strokeStyle = "#246547"; ctx.lineWidth = 3; ctx.stroke(outline);
    for (let x=0; x<=maxX; x++) for (let y=0; y<=maxY; y++) {
      const a = px(x), b = py(y);
      const counted = ctx.isPointInPath(outline,a,b,"evenodd") || ctx.isPointInStroke(outline,a,b);
      ctx.beginPath(); ctx.arc(a,b,counted ? 3 : 2,0,2*Math.PI);
      ctx.fillStyle = counted ? "#3b4351" : "#c7cbd0"; ctx.fill();
    }
    const area = n*n*result.doubleArea/2;
    el("polygonCounts").textContent = "Scale " + n + ": area " + area + ", " + (total-interior) +
      " boundary points and " + interior + " interior points. Total: " + total + ".";
    canvas.setAttribute("aria-label", SK_NUMBERS.latticeArea.examples[index].label + ", " + el("polygonCounts").textContent);
    el("polygonRecovery").textContent = "Totals at scales 1, 2, 3: " +
      result.scales.map(s=>s.total).join(", ") + ". Their second difference is " + result.recovered +
      ", twice the original area.";
  }
  polygonSelect.onchange = polygonScale.onchange = drawLatticePolygon;
  drawLatticePolygon();

  const patchTool = Symbolic.visiblePatchTools(SK_NUMBERS);
  const patchButtons = [];
  let patchMask = 0;
  for (const k of [2,3,0,1]) {
    const button = document.createElement("button");
    button.type = "button";
    button.onclick = () => { patchMask ^= 1 << k; drawVisiblePatch(); };
    el("visiblePatchGrid").appendChild(button);
    patchButtons[k] = button;
  }
  function drawVisiblePatch() {
    const result = patchTool.inspect(patchMask);
    patchButtons.forEach((button, k) => {
      const light = Boolean(patchMask & (1 << k));
      const label = "(" + (k % 2) + ", " + Math.floor(k / 2) + ") " + (light ? "visible" : "hidden");
      button.textContent = label;
      button.setAttribute("aria-pressed", String(light));
      button.setAttribute("aria-label", "Offset " + label);
    });
    el("visiblePatchVerdict").textContent = result.allowed
      ? "This pattern occurs. Place offset (0, 0) at (" + result.x + ", " + result.y + ")."
      : "This pattern is impossible. One of the four points has two even coordinates at every translation.";
    const reading = el("visiblePatchReadings");
    reading.replaceChildren();
    if (result.allowed) {
      for (const [k, cell] of result.readings.entries()) {
        const li = document.createElement("li");
        li.textContent = "(" + (result.x + k % 2) + ", " + (result.y + Math.floor(k / 2)) + ") — " +
          (cell.visible ? "visible" : cell.between + (cell.between === 1 ? " point" : " points") + " in the way");
        reading.appendChild(li);
      }
    }
  }
  drawVisiblePatch();

  const liftPrime = el("permutationLiftPrime");
  const liftExpression = el("permutationLiftExpression");
  const inspectPermutationLift = Symbolic.permutationLiftTools(SK_NUMBERS);
  for (const {key, label} of SK_NUMBERS.permutationLifts.examples) {
    liftExpression.add(new Option(label, key, false, key === "cube"));
  }
  function drawPermutationLift() {
    const p = Number(liftPrime.value);
    const {probes, table, low, slopes, lifts} = inspectPermutationLift(p, liftExpression.value);
    const rows = el("permutationLiftRows");
    rows.replaceChildren();
    low.forEach((b, a) => {
      const tr = document.createElement("tr");
      for (const n of [a, b, probes[a], probes[a+p], slopes[a]]) {
        const td = document.createElement("td");
        td.textContent = String(n);
        tr.appendChild(td);
      }
      rows.appendChild(tr);
    });
    el("permutationLiftTable").textContent = "Outputs mod " + p*p + " in input order: " + table.join(", ") + ".";
    const lowPermutes = new Set(low).size === p;
    const prefix = lowPermutes ? "Each output occurs once mod " + p + ". " : "Outputs already repeat mod " + p + ". ";
    const zero = slopes.indexOf(0);
    let explanation = "Every slope is nonzero, so this polynomial permutes the residues at every power of " + p + ".";
    if (!lifts) {
      explanation = zero >= 0 ? "Inputs " + zero + " and " + (zero+p) + " both give " + probes[zero] +
        " mod " + p*p + ". This polynomial fails to permute the residues at every exponent from 2 onward." :
        "The repeated low digits prevent a permutation at every higher power.";
    }
    el("permutationLiftVerdict").textContent = prefix + explanation;
  }
  liftPrime.onchange = liftExpression.onchange = drawPermutationLift;
  drawPermutationLift();

  const fixedChoice = el("fixedChoice");
  const inspectDivisor = Symbolic.fixedDivisorTools(SK_NUMBERS);
  for (const [i, example] of SK_NUMBERS.fixedDivisors.examples.entries()) {
    fixedChoice.add(new Option(example.label, i, false, i === 1));
  }
  function drawFixedDivisor() {
    const example = SK_NUMBERS.fixedDivisors.examples[Number(fixedChoice.value)];
    const {magnitudes, samples, weights, monic} = inspectDivisor(example);
    const degree = example.coefficients.length - 1;
    const end = example.start + degree;
    el("fixedSamples").textContent = "At x = " + magnitudes.map((_, i) => example.start + i).join(", ") +
      " the absolute values are " + magnitudes.join(", ") + ". Their gcd is " + samples + ".";
    el("fixedWeights").textContent = "The SK calculation from the coefficients also gives " + weights + "." +
      (samples === 0 ? " For the zero polynomial the gcd is defined to be zero." : " This divides every value, including those at negative integers.");
    el("fixedMonic").hidden = monic === null;
    if (monic !== null) {
      const cap = Array.from({length:degree}, (_, i) => i + 1).reduce((a, b) => a * b, 1);
      el("fixedMonic").textContent = "The leading coefficient is 1. Start the gcd at " + degree + "! = " + cap +
        " and omit x = " + end + ". The SK calculation gives " + monic + ".";
    }
  }
  fixedChoice.onchange = drawFixedDivisor;
  drawFixedDivisor();

  const inspectCover = Symbolic.exactCoverTools(SK_NUMBERS);
  const coverSelect = el("coverSelect");
  for (const [i, example] of SK_NUMBERS.exactCovers.examples.entries()) {
    const option = document.createElement("option");
    option.value = String(i);
    option.textContent = example.name;
    option.selected = i === 1;
    coverSelect.appendChild(option);
  }
  function drawCover() {
    const example = SK_NUMBERS.exactCovers.examples[Number(coverSelect.value)];
    const {counts, bound, difference} = inspectCover(example);
    el("coverRows").textContent = "Classes: " + example.rows.map(([a,m]) => a + " mod " + m).join("; ") + ".";
    el("coverCounts").textContent = "Counts from position 0: " + counts.join(", ") + ".";
    let verdict = "Exact cover. Every nonnegative integer belongs to exactly one class.";
    if (difference) {
      const [position, count] = difference;
      verdict = count === 0 ? "First gap at position " + position + ". No class contains it."
        : "First overlap at position " + position + ". It belongs to " + count + " classes.";
    }
    el("coverVerdict").textContent = verdict;
    el("coverWidth").textContent = "The periods give a sufficient test of " + example.width +
      " positions. The SK construction also computes a bound of " + bound + " directly from the rows.";
    const merges = el("coverMerges");
    merges.hidden = example.merges.length === 0;
    merges.textContent = example.merges.map(({m, h, phases, bases}) =>
      phases.map(a => a + " mod " + m).join(" and ") + " together give " +
      bases.map(a => a + " mod " + h).join(" and ") + ".").join(" ");
  }
  coverSelect.onchange = drawCover;
  drawCover();

  const readCyclotomic = Symbolic.cyclotomicTools(SK_NUMBERS);
  const cyclotomicChoice = el("cyclotomicChoice");
  for (const [index, example] of SK_NUMBERS.cyclotomic.examples.entries()) {
    const option = document.createElement("option");
    option.value = String(index);
    option.textContent = "n = " + example.n.toLocaleString("en-US") + ", degree " + example.k;
    option.selected = example.n === 105 && example.k === 7;
    cyclotomicChoice.appendChild(option);
  }
  function drawCyclotomic() {
    const example = SK_NUMBERS.cyclotomic.examples[Number(cyclotomicChoice.value)];
    const [positive, negative] = readCyclotomic(example);
    const factor = d => "(1 − t" + (d === 1 ? "" : "^" + d) + ")";
    const product = sign => example.plan.filter(([, s]) => s === sign)
      .map(([d]) => factor(d)).join(" ") || "1";
    const sign = example.n === 1 ? "−" : "";
    el("cyclotomicFactors").textContent = "Through degree " + example.k + ", use " + sign +
      product(1) + " / [" + product(-1) + "].";
    el("cyclotomicCount").textContent = "At degree " + example.k + ", the two SK streams give " +
      positive + " − " + negative + " = " + (positive - negative) + ".";
  }
  cyclotomicChoice.onchange = drawCyclotomic;
  drawCyclotomic();

  const markov = Symbolic.markovTools(SK_NUMBERS), markovRoute = el("markovRoute");
  function drawMarkov() {
    const choice = markovRoute.value;
    const run = choice === "invalid" ? null : markov.run(choice);
    const t = run ? run.scalar : [1,4,10];
    const show = values => "(" + values.join(", ") + ")";
    const back = markov.recover(t);
    el("markovNumbers").textContent = run ? "Coordinate replacement gives " + show(t) + "." :
      "Candidate " + show(t) + " fails the equation: the sum of squares is 117 and three times the product is 120.";
    if (run) {
      const [u,v] = run.columns;
      el("markovMatrices").textContent = "Function composition gives " + show(run.lifted) +
        ". The product sends (1, 0) to " + show(u) + " and (0, 1) to " + show(v) +
        ". Its diagonal sum is " + u[0] + " + " + v[1] + " = " + (u[0]+v[1]) +
        ", three times the largest number.";
    } else {
      el("markovMatrices").textContent = "";
    }
    el("markovParents").textContent = "Descent: " + back.parents.map(show).join(" → ") +
      (back.root === null ? ". Rejected here. No route reaches this candidate." :
        ". Recovered route: " + (back.path || "empty") + ". The starting triple descends once more to (1, 1, 1).");
  }
  markovRoute.onchange = drawMarkov;
  drawMarkov();

  const powerArrival = Symbolic.powerArrivalTools(SK_NUMBERS);
  const arrivalModulus = el("arrivalModulus"), arrivalStride = el("arrivalStride");
  function drawArrival() {
    const n = Number(arrivalModulus.value), a = n === 15 ? 6 : 2, d = Number(arrivalStride.value);
    const r = powerArrival(n, a, d);
    el("arrivalFirst").textContent = "Among all positive powers, the first idempotent is " +
      a + "^" + r.first + " ≡ " + r.target + " (mod " + n + "). The gcd divisions give " +
      r.layers.join(" → ") + ". The order on the surviving factor is " + r.period + ".";
    let x = a;
    const path = [x];
    for (let i = 0; i < r.tail + r.cycle; i++) {
      let next = 1;
      for (let j = 0; j < d; j++) next = next*x % n;
      x = next;
      path.push(x);
    }
    const outcome = r.residual === 1 ? "First hit at step " + r.tail + " (the starting residue is step 0)." :
      "The orbit misses " + r.target + ". The part of the order coprime to " + d + " is " + r.residual + ".";
    el("arrivalPath").textContent = "Direct residue check: " + path.join(" → ") + ". " + outcome +
      " The cycle starts at step " + r.tail + " and has length " + r.cycle + ".";
    el("arrivalCommon").textContent = "For all bases modulo " + n + ", the least common idempotent exponent is " +
      r.universal + ". The unit group has exponent " + r.groupExponent + ".";
  }
  arrivalModulus.onchange = arrivalStride.onchange = drawArrival;
  drawArrival();

  (()=>{
    const tool=Symbolic.powerMeetingTools(SK_NUMBERS);
    const stride=el("pmtStride"), power=el("pmtPower");
    function picture(svg,mid) {
      const full=stride.value==="1", same=mid[0]===mid[1];
      svg.replaceChildren();
      function add(tag,attrs,text) {
        const node=document.createElementNS(svg.namespaceURI,tag);
        for(const [k,v] of Object.entries(attrs)) node.setAttribute(k,v);
        if(text!==undefined) node.textContent=text;
        svg.append(node);
      }
      function point(x,y,label) {
        add("rect",{x:x-32,y:y-18,width:64,height:36,rx:12,fill:"white",stroke:"#a6adc1"});
        add("text",{x,y:y+5,fill:"#242f47","text-anchor":"middle","font-size":16},label);
      }
      function arrow(x1,y1,x2,y2) {
        add("line",{x1,y1,x2,y2,stroke:"#616aa0","stroke-width":2});
        add("path",{d:"M0 0 L-9 -5 L-9 5Z",fill:"#616aa0",
          transform:"translate("+x2+" "+y2+") rotate("+Math.atan2(y2-y1,x2-x1)*180/Math.PI+")"});
      }
      [30,98].forEach((y,i)=>{
        point(36,y,2+i*4);
        if(!full) arrow(69,y,230,64);
        else {
          arrow(69,y,116,same?64:y);
          if(!same||!i) {
            point(150,same?64:y,mid[i]);
            arrow(183,same?64:y,230,64);
          }
        }
      });
      point(264,64,0);
      svg.setAttribute("aria-label",[2,6].map((x,i)=>x+" to "+(full?mid[i]+" to ":"")+"0").join(". "));
    }
    function draw() {
      picture(el("pmtSix"),tool.six);
      picture(el("pmtTen"),tool.ten);
      el("pmtResult").textContent=stride.value==="1"?
        "Power 6 keeps the paths apart for one more step. Power 10 sends both to 1024 immediately.":
        "Both pictures now look identical. The missing step held the only difference for this pair.";
    }
    function solve() {
      const {tests,rank}=tool.inspect(+power.value);
      el("pmtQueries").replaceChildren(...tests.map(({b,hit})=>{
        const li=document.createElement("li");
        li.textContent="b = "+b+". Do 2 and "+(2*(2**b-1)).toLocaleString("en-US")+" meet? "+(hit==="yes"?"Yes.":"No.");
        return li;
      }));
      el("pmtRank").textContent="Diagram "+rank+" of 8 · Power "+tool.exponents[rank-1];
    }
    tool.exponents.forEach(d=>power.add(new Option(d,d)));
    el("pmtTerms").textContent=Object.entries(SK_NUMBERS.powerMeetings.terms).map(([k,v])=>k+" := "+v).join("\n");
    stride.onchange=draw;
    power.onchange=solve;
    draw();
    solve();
  })();

  (() => {
    const tool=Symbolic.missingStepTools(SK_NUMBERS), menu=el("msExample");
    const slots=["msA","msB"].map((id,j)=>Array.from({length:5},(_,x)=>{
      const pick=document.createElement("select");
      pick.setAttribute("aria-label","From "+x+" after "+(j+2)+" steps");
      for(let i=0;i<5;i++) pick.add(new Option(i,i));
      pick.onchange=()=>{ menu.value=""; draw(); };
      el(id).insertCell().append(pick);
      return pick;
    }));
    const output=slots[0].map(()=>el("msF").insertCell());
    function draw(){
      const [a,b]=slots.map(row=>row.map(s=>Number(s.value)));
      const answer=el("msAnswer");
      output.forEach(td=>td.textContent="–");
      try {
        const f=tool.recover(a,b);
        if(f) output.forEach((td,i)=>td.textContent=f[i]);
        let note=f?"One valid move is shown. Both rows check out.":"No move fits both rows.";
        if(a.join("")==="00012" && b.join("")==="00000")
          note+=" Points 0, 1 and 2 must all go to 0. Neither 3 nor 4 can serve as a first stop on a trip ending at 1 or 2. Change the last entry of Three to 1.";
        if(a.join("")==="00012" && b.join("")==="00001")
          note+=" Follow 4 → 3 → 2 → 1. The new entry lets 2 go to 1.";
        if(a.join("")==="00001" && b.join("")==="00000")
          note+=" Try swapping the roles of 2 and 3. The two observed rows stay the same.";
        answer.textContent=note;
      } catch(err) {
        answer.textContent="Undecided. "+err.message;
      }
    }
    menu.onchange=()=>{
      const example=tool.examples[Number(menu.value)];
      slots.forEach((row,j)=>row.forEach((s,i)=>s.value=example[j][i]));
      draw();
    };
    el("msTerms").textContent=Object.entries(SK_NUMBERS.missingStep.terms).map(([k,v])=>k+" := "+v).join("\n");
    menu.onchange();
  })();

  (() => {
    const tool=Symbolic.stepNumeralTools(SK_NUMBERS);
    const left=el("snLeft"), right=el("snRight"), start=el("snStart");
    for(let i=0;i<=8;i++){
      left.add(new Option(i,i));
      right.add(new Option(i,i));
      start.add(new Option(i?"X"+(i-1):"T",i-1));
    }
    left.value="3";
    right.value="4";
    start.value="1";
    function draw(){
      const label=start.selectedOptions[0].text;
      const body=el("snPaths"), list=el("snRead"), note=el("snExplain");
      body.replaceChildren();
      list.replaceChildren();
      try {
        const rows=tool.compare(Number(left.value),Number(right.value),Number(start.value));
        rows.forEach((r,i)=>{
          const tr=body.insertRow();
          const heading=document.createElement("th");
          heading.scope="row";
          heading.textContent=["Left ","Right ","Sum "][i]+r.value;
          tr.append(heading);
          for(const s of [label,...r.path]) tr.insertCell().textContent=s;
          const line=document.createElement("li");
          line.textContent=(r.first==="Z"?"T → Z":"T → "+r.first+", then X"+r.first.slice(1)+" → "+r.next)
            +". Read "+r.value+".";
          list.append(line);
        });
        const different=new Set(rows.map(r=>r.path[0])).size>1;
        note.textContent=different
          ?"Different first stops. All three reach "+rows[0].path[1]+" after two moves and Z after three."
          :rows[2].value===0?"All three moves represent zero."
          :label==="T"?"Try X"+rows[0].first.slice(1)+" to see the other route."
          :"All three took the same route here. Try starting at T.";
      } catch(err) {
        note.textContent="Undecided. "+err.message;
      }
    }
    el("snTerms").textContent=Object.entries(SK_NUMBERS.stepNumerals).map(([k,v])=>k+" := "+v).join("\n");
    left.onchange=right.onchange=start.onchange=draw;
    draw();
  })();

  (() => {
    const tool=Symbolic.alternatingZeroTools(SK_NUMBERS);
    let word="UVUV";
    function draw(){
      const path=el("azPath"), note=el("azNote");
      path.replaceChildren();
      el("azU").disabled=el("azV").disabled=word.length>=14;
      el("azUndo").disabled=el("azReset").disabled=!word;
      try {
        const states=tool.run(word,el("azRule").value);
        states.forEach((s,i)=>{
          const item=document.createElement("li");
          const key=document.createElement("span");
          key.textContent=i?word[i-1]:"Start";
          item.append(key,s==="empty"?"Empty":s);
          item.className=s==="empty"?"lost":"";
          path.append(item);
        });
        const last=states[states.length-1];
        note.textContent=last==="empty"?"The value is gone. Subsequent moves keep both sides empty."
          :word.length===14?"Seven complete rounds.":"Try "+(last[0]==="L"?"U":"V")+" to continue, or "+(last[0]==="L"?"V":"U")+" to clear the value.";
      } catch(err) {
        note.textContent="Undecided. "+err.message;
      }
    }
    for(const c of ["U","V"]) el("az"+c).onclick=()=>{word+=c;draw();};
    el("azReset").onclick=()=>{word="";draw();};
    el("azUndo").onclick=()=>{word=word.slice(0,-1);draw();};
    el("azRule").onchange=draw;
    el("azTerms").textContent=Object.entries(SK_NUMBERS.alternatingZeros).map(([k,v])=>k+" := "+v).join("\n");
    draw();
  })();

  (() => {
    const model=Symbolic.eraserSpaceTools(SK_NUMBERS);
    const picker=el("msCase"), start=el("msStart"), ledger=el("msLedger");
    function line(parent,tag,text,style="") {
      const node=document.createElement(tag);
      node.textContent=text;
      if(style) node.className=style;
      parent.append(node);
      return node;
    }
    function draw(change) {
      const id=picker.selectedIndex, trace=el("msTrace"), note=el("msText");
      for(const node of [trace,ledger,el("msWhy"),el("msGoal"),el("mirrorSpaceTerms")]) node.replaceChildren();
      try {
        const m=model(id);
        if(change) {
          const prev=start.value, sameTask=start.options.length===m.inputs.length;
          start.replaceChildren(...m.inputs.map(s=>new Option(s,s)));
          start.value=sameTask&&m.inputs.includes(prev)?prev:id<2?"A":"D5";
        }
        const {path,middle}=m.run(start.selectedIndex);
        el("msGoal").textContent="Target    "+path[0]+" → "+path[2];
        for(const [name,mid,steps] of [["Moves",path[1],["U","V"]],["Half steps",middle,["h","h"]]]) {
          const row=line(trace,"div","");
          line(row,"span",name);
          line(row,"b",path[0]);
          line(row,"small",steps[0]+" →");
          line(row,"b",mid);
          line(row,"small",steps[1]+" →");
          line(row,"b",path[2]);
        }
        note.textContent="Reflect "+path[1]+" to get "+middle+". "+(m.extra.includes(middle)
          ?"This half step needs a place outside the original set."
          :"This half step stays inside the original set.");
        const total=m.extra.length+m.copies.length;
        line(ledger,"strong",total+" extra places");
        for(const [label,places] of [["Borrowed",m.extra],["Copies",m.copies]]) {
          const row=line(ledger,"div","");
          line(row,"span",label+" ("+places.length+")");
          for(const p of places) line(row,"b",p,p===middle||p===path[1]?"msUsed":"");
        }
        el("msWhy").textContent=[
          "A single swap needs two partners X and Y. Try the second task to see what can replace them.",
          "A → C → B → D → A. Take two steps around this loop to perform both swaps. No borrowed points.",
          "A and B stay fixed after two steps. Each L goes to A, each C to B and each D to its matching C. All half steps stay inside, but twelve outputs need copies.",
          "The targets stay the same on all 17 inputs. Borrow X for D5 and the copy count drops from twelve to ten. That saves one place overall."
        ][id];
        const data=SK_NUMBERS.eraserSpace;
        el("mirrorSpaceTerms").textContent=Object.entries({...data.terms,half:data.examples[id].half})
          .map(([k,v])=>k+" := "+v).join("\n");
      } catch(err) {
        note.textContent="Undecided. "+err.message;
      }
    }
    picker.onchange=()=>draw(true);
    start.onchange=()=>draw(false);
    draw(true);
  })();

  (() => {
    const compare=Symbolic.identityWordTools(SK_NUMBERS);
    const menu=el("iwMenu"), a=el("iwA"), b=el("iwB");
    SK_NUMBERS.identityWords.forEach(row=>menu.add(new Option(row.laws.join(" and "))));
    const name=w=>w||"empty";
    function draw(reset) {
      const id=menu.selectedIndex, row=SK_NUMBERS.identityWords[id];
      if(reset) {
        a.value=row.left;
        b.value=row.right;
        el("iwTerms").textContent=Object.entries({...row.ops,emptyStack:row.nil})
          .map(([k,v])=>k+" := "+v).join("\n");
        el("iwHint").textContent="Use "+row.alphabet.join(", ")+". A blank means no move. You can erase "+row.erase.join(", ")+".";
        el("iwNote").textContent=row.note;
      }
      const trace=el("iwTrace"), result=el("iwResult"), detail=el("iwDetail");
      trace.replaceChildren();
      detail.textContent="";
      try {
        const r=compare(id,a.value.toUpperCase(),b.value.toUpperCase());
        result.textContent=r.forced?"Must agree":"Can differ";
        for(const side of [r.left,r.right]){
          const line=document.createElement("div");
          line.textContent=side.trace.map(name).join(" → ");
          trace.append(line);
        }
        detail.textContent=r.forced?"Both reduce to the same word. Every solution gives the same action for these two words."
          :"A verified SK example returns two different stacks, "+name(r.left.value)+" and "+name(r.right.value)+".";
      } catch(err) {
        result.textContent="No verdict";
        detail.textContent=err.message;
      }
    }
    menu.onchange=()=>draw(true);
    a.oninput=b.oninput=()=>draw(false);
    draw(true);
  })();

  (() => {
    const tool=Symbolic.primeColorTools(SK_NUMBERS);
    const switches=el("pclrSwitches"), rows=el("pclrRows");
    const bits=tool.initial.slice(), buttons=[];
    const power=(p,e)=>String(p)+(e===1?"":Array.from(String(e),d=>"⁰¹²³⁴⁵⁶⁷⁸⁹"[d]).join(""));
    function draw() {
      buttons.forEach((button,i)=>{
        button.setAttribute("aria-pressed",String(!!bits[i]));
        button.textContent=power(...tool.keys[i])+"   "+(bits[i]?"On":"Off");
      });
      rows.replaceChildren();
      try {
        const {prime,composite}=tool.run(bits);
        for(const [title,v] of [["Prime",prime],["Composite",composite]]) {
          const line=document.createElement("div"), label=document.createElement("b");
          label.textContent=title+" "+v.n;
          const expanded=v.factors.map(([p,e])=>power(p,e)).join(" × ");
          line.append(label,v.n+" × "+(v.n+1)+" = "+expanded);
          rows.append(line);
        }
        el("pclrMatch").textContent="Same lights on in both rows · "+(prime.word.join(", ") || "none");
      } catch(err) {
        el("pclrMatch").textContent="Undecided. "+err.message;
      }
    }
    tool.keys.forEach(([p,e],i)=>{
      const b=document.createElement("button");
      b.type="button";
      b.setAttribute("aria-label","Light for "+p+" at count "+e);
      b.onclick=()=>{ bits[i]^=1; draw(); };
      switches.append(b);
      buttons.push(b);
    });
    el("pclrReset").onclick=()=>{ bits.splice(0,bits.length,...tool.initial); draw(); };
    el("pclrTerm").textContent="Choose = "+SK_NUMBERS.primeColors.operator;
    draw();
  })();

  (() => {
    const tool=Symbolic.primeStreamTools(SK_NUMBERS), menu=el("psqMenu");
    const button=el("psqDecode"), cards=el("psqCards"), back=el("psqBack");
    let reading;
    for(const n of tool.examples) menu.add(new Option(String(n),String(n)));
    menu.value="8";
    function draw() {
      reading=null;
      button.disabled=true;
      cards.replaceChildren();
      for(const id of ["psqCode","psqTest","psqResult","psqBack"]) el(id).textContent="";
      try {
        reading=tool.run(+menu.value);
        const {report,p,c,product,prime}=reading;
        for(const [q,label] of report) {
          const tile=document.createElement("span");
          tile.textContent=q+" · "+(label===1?"odd":"positive even");
          if(label===2) tile.className="psqEven";
          cards.append(tile);
        }
        const parts=report.map(([q,label])=>q+(label===2?"²":""));
        el("psqCode").textContent="C = "+parts.join(" × ")+" = "+product;
        const j=Math.floor(Math.sqrt((p+1)/c));
        el("psqTest").textContent="Largest prime "+p+". "+
          (p===3 && c===2?"Special case C = 6. Only n = 2 gives this record.":
           j*j*c===p+1?(p+1)+" = "+c+" × "+j+"².":
           (p+1)+" is not "+c+" times a positive square.");
        el("psqResult").textContent=prime?"Prime":"Not prime";
        button.disabled=false;
      } catch(err) { el("psqResult").textContent="Undecided. "+err.message; }
    }
    button.onclick=()=>{
      try {
        const m=reading.recover(), k=Math.sqrt(m*(m+1)/reading.product);
        back.textContent="First match at "+m+" · "+m+" × "+(m+1)+" = "+reading.product+" × "+k+"²";
      } catch(err) { back.textContent="Undecided. "+err.message; }
    };
    menu.onchange=draw;
    el("psqTerm").textContent=Object.entries(SK_NUMBERS.primeStreams.terms).map(([k,v])=>k+" := "+v).join("\n");
    draw();
  })();

  (() => {
    const tool=Symbolic.primeQuestionTools(SK_NUMBERS);
    const menu=el("pqSet"), mode=el("pqMode"), odd=el("pqOdd"), even=el("pqEven");
    tool.examples.forEach(({support},i)=>menu.add(new Option(support.join(", "),String(i))));
    const answers=[];
    function draw() {
      const i=Number(menu.value), goal=Number(mode.value);
      odd.disabled=even.disabled=true;
      el("pqList").replaceChildren();
      for(const id of ["pqScore","pqPath","pqTerm","pqHelp"]) el(id).textContent="";
      try {
        const r=tool.inspect(i,goal,answers);
        el("pqScore").textContent="Worst case · Fixed questions "+r.fixed.length+" · Adaptive questions "+r.depth;
        for(const n of tool.examples[i].cases) {
          const card=document.createElement("span");
          card.textContent=n;
          if(!r.remaining.includes(n)) card.className="pqOut";
          el("pqList").append(card);
        }
        el("pqPath").textContent=r.history.map(([p,b])=>p+(b?" odd":" even")).join(" → ");
        el("pqAsk").textContent=r.next?"Is the exponent of "+r.next+" odd or even?":
          (goal?r.answer:"n = "+r.answer);
        if(r.next) {
          odd.disabled=even.disabled=false;
          el("pqHelp").textContent=r.remaining.map(n=>{
            let m=n*(n+1), e=0;
            while(m%r.next===0) { m/=r.next; e++; }
            return n+" → "+e+(e===1?" copy":" copies")+" of "+r.next;
          }).join(" · ");
        }
        el("pqTerm").textContent="Inputs in order · "+tool.examples[i].support.join(", ")+"\n"+r.term;
      } catch(err) { el("pqAsk").textContent="Undecided. "+err.message; }
    }
    odd.onclick=()=>{ answers.push(true); draw(); };
    even.onclick=()=>{ answers.push(false); draw(); };
    menu.onchange=mode.onchange=el("pqReset").onclick=()=>{ answers.length=0; draw(); };
    draw();
  })();

  (() => {
    const tool=Symbolic.primeBranchTools(SK_NUMBERS), input=el("pbIndex");
    const examples=[2,3,6,42,5334,229362,608622,1000000,1797558];
    const rows=el("pbRows"), result=el("pbResult"), pair=el("pbPair"), reason=el("pbReason");
    function draw() {
      const k=input.valueAsNumber;
      rows.replaceChildren();
      reason.textContent=pair.textContent="";
      try {
        const r=tool.inspect(k);
        if(k<=20) {
          const x=2**k-2, y=x*2**k;
          pair.textContent=x+" × "+(x+1)+"   and   "+y+" × "+(y+1);
        } else pair.textContent="Ratio of the products · 2^"+k+" × (2^"+k+" − 1)";
        for(const {p,change} of r.rows) {
          const card=document.createElement("span");
          if(change%2) card.className="pbChanged";
          const tag=document.createElement("b");
          tag.textContent=p;
          card.append(tag,"+"+change+" · "+(change%2?"odd":"even"));
          rows.append(card);
        }
        result.textContent=r.answer?"SK picks "+r.answer:"All five miss this pair";
        reason.textContent=r.answer?"An odd increase changes parity. SK stops at the first such prime.":
          "The two products still differ. At k = 1,797,558 every selected exponent changes by an even number.";
      } catch(err) { result.textContent=err.message; }
    }
    input.oninput=draw;
    el("pbNext").onclick=()=>{
      input.value=String(examples.find(n=>n>input.valueAsNumber)??examples[0]);
      draw();
    };
    el("pbMiss").onclick=()=>{ input.value="1797558"; draw(); };
    el("pbTerm").textContent=Object.entries(tool.terms).map(([k,t])=>k+" := "+t).join("\n");
    draw();
  })();

  (() => {
    const tool=Symbolic.primeMemoryTools(SK_NUMBERS);
    const controls=el("primeMemControls"), flags=el("primeMemFlags");
    const word=[2,3,7,127];
    function draw() {
      flags.replaceChildren();
      el("primeMemProduct").textContent="";
      el("primeMemBack").disabled=!word.length;
      for(const btn of controls.children) btn.disabled=word.length>=12;
      el("primeMemHint").textContent=word.length===12?"Display limit reached. Undo or start again.":word.length+" of 12 displayed factors";
      try {
        const r=tool.inspect(word);
        el("primeMemProduct").textContent=word.length?"k = "+word.join(" × ")+" = "+r.k:"k = 1 (empty product)";
        tool.probes.forEach((p,i)=>{
          const tile=document.createElement("span"), label=document.createElement("b");
          if(r.bits[i]) tile.className="primeMemMet";
          label.textContent=p;
          tile.append(label,p===2?(r.bits[i]?"present":"absent"):(r.bits[i]?"odd":"even"));
          flags.append(tile);
        });
        el("primeMemResult").textContent=r.k===1n?"Initial state · pairs start at k = 2":
          r.answer?"First difference at "+r.answer:"All five questions miss this pair";
      } catch(err) { el("primeMemResult").textContent="Undecided. "+err.message; }
    }
    for(const p of tool.inputs) {
      const btn=document.createElement("button");
      btn.type="button";
      btn.textContent="×"+p;
      btn.onclick=()=>{ word.push(p); draw(); };
      controls.append(btn);
    }
    el("primeMemBack").onclick=()=>{ word.pop(); draw(); };
    el("primeMemClear").onclick=()=>{ word.length=0; draw(); };
    el("primeMemReset").onclick=()=>{ word.splice(0,word.length,2,3,7,127); draw(); };
    el("primeMemTerm").textContent=tool.inputs.map(p=>"×"+p+" := "+tool.actions[p]).join("\n")+"\nRead := "+tool.read;
    draw();
  })();

  (() => {
    const {terms,inspect,examples}=Symbolic.necklaceRootTools(SK_NUMBERS);
    const prime=el("nrPrime"), mult=el("nrMult"), grid=el("nrGrid");
    for(const p of Object.keys(examples)) prime.add(new Option(p,p));
    function show(){
      const p=Number(prime.value), m=Number(mult.value);
      grid.replaceChildren();
      try{
        const {n,count,exponent,input,refs,hits}=inspect(p,m);
        el("nrAnswer").textContent=n.toLocaleString("en-US")+" beads · "+(2*p)+" black · exactly "+exponent+" factors of "+p;
        el("nrRule").textContent="Read base "+p+" from the smallest place on the left. Compare each row with m. Stop at the first mismatch.";
        const labels=["m","Zero","One","Root"];
        [input,...refs].forEach((digits,i)=>{
          const label=document.createElement("span");
          label.textContent=labels[i];
          grid.append(label);
          digits.forEach((d,j)=>{
            const cell=document.createElement("b");
            cell.textContent=String(d);
            cell.className=!i?"given":j<hits[i-1]?"hit":j===hits[i-1]?"stop":"";
            grid.append(cell);
          });
        });
        el("nrFormula").textContent="SK adds 2 + "+hits.join(" + ")+" = "+exponent+" factors (base + Zero + One + Root).";
        el("nrCheck").textContent="Full-period necklaces: "+count.toLocaleString("en-US")+". Dividing by "+p+" exactly "+exponent+" times leaves "+(count/BigInt(p)**BigInt(exponent)).toLocaleString("en-US")+".";
      }catch(err){
        el("nrAnswer").textContent=err.message;
        el("nrRule").textContent=el("nrFormula").textContent=el("nrCheck").textContent="";
      }
    }
    function setup(){
      mult.replaceChildren();
      for(const m of examples[prime.value]) mult.add(new Option(m,m));
      mult.value=prime.value==="5"?"14":prime.value==="7"?"22":"114";
      show();
    }
    el("nrCode").textContent="Cons := "+terms.cons+"\nDepth := "+terms.depth;
    prime.onchange=setup;
    mult.onchange=show;
    setup();
  })();

  (() => {
    const {terms,inspect,lengths}=Symbolic.necklaceLayerTools(SK_NUMBERS);
    const menu=el("nlLength"), board=el("nlChart");
    const black=k=>k===1?"1 black bead":k+" black beads";
    const power=(p,e)=>String(p)+Array.from(String(e),digit=>"⁰¹²³⁴⁵⁶⁷⁸⁹"[digit]).join("");
    lengths.forEach(([p,e],i)=>menu.add(new Option(String(p**e),String(i))));
    const fmt=x=>x.toLocaleString("en-US");
    function show(r){
      Array.from(board.children).forEach((b,j)=>b.setAttribute("aria-pressed",String(j+1===r.k)));
      el("nlAnswer").textContent=black(r.k)+" · "+fmt(r.count)+(r.count===1n?" necklace":" necklaces");
      el("nlCount").textContent="("+fmt(r.all)+" rows − "+fmt(r.repeated)+" repeating rows) ÷ "+r.n+" = "+fmt(r.count);
      el("nlFactor").textContent="SK predicts exponent "+r.depth+". We get "+fmt(r.count)+" = "+power(r.p,r.depth)+" × "+fmt(r.unit)+
        ". The last factor is not divisible by "+r.p+".";
    }
    function draw(){
      const i=Number(menu.value), [p,e]=lengths[i], n=p**e;
      board.replaceChildren();
      el("nlPrime").textContent=n+" = "+power(p,e)+"   ·   Prime "+p;
      el("nlKey").textContent="Bottom numbers show black beads. Bars show how many factors of "+p+" survive. Swapping the colors gives the same count, so we stop halfway.";
      try{
        const rows=Array.from({length:Math.floor(n/2)},(_,j)=>inspect(i,j+1));
        const high=Math.max(...rows.map(r=>r.depth),1);
        rows.forEach(r=>{
          const b=document.createElement("button"), top=document.createElement("span"), bar=document.createElement("i");
          b.type="button";
          b.setAttribute("aria-label",black(r.k)+", exponent "+r.depth);
          top.textContent=r.depth;
          bar.style.height=(3+54*r.depth/high)+"px";
          b.append(top,bar,String(r.k));
          b.onclick=()=>show(r);
          board.append(b);
        });
        show(rows[p-1]);
      } catch(err){
        board.replaceChildren();
        el("nlAnswer").textContent=err.message;
        el("nlCount").textContent=el("nlFactor").textContent="";
      }
    }
    el("nlCode").textContent="Order := "+terms.order+"\nLayer := "+terms.layer;
    menu.onchange=draw;
    draw();
  })();

  (() => {
    const {terms,inspect}=Symbolic.countingCellTools(SK_NUMBERS);
    const choice=el("cellsChoice"), next=el("cellsNext"), reset=el("cellsReset");
    let n=0;
    terms.forEach((t,i)=>choice.add(new Option((t.cycle?"Quartic · ":"Quadratic · ")+t.samples.join(", "),String(i))));
    choice.value=String(terms.length-1);
    function render(target,values,labels){
      values.forEach((value,j)=>{
        const tile=document.createElement("div"), digit=document.createElement("strong");
        digit.textContent=String(value);
        tile.append(digit,labels[j]);
        target.append(tile);
      });
    }
    function draw(){
      const i=Number(choice.value), t=terms[i];
      el("cellsRow").replaceChildren();
      el("cellsLoop").replaceChildren();
      el("cellsChainLabel").textContent="";
      el("cellsLoopLabel").textContent="";
      next.disabled=n>=12;
      reset.disabled=n===0;
      el("cellsCode").textContent="Run := "+t.run+"\nRead first := "+t.readers[0]+
        (t.cycle?"\nLoop := "+t.cycle.run+"\nRead first in loop := "+t.cycle.readers[0]:"");
      try{
        const state=inspect(i,n), count=state.length;
        const loop=t.cycle&&inspect(i,n,true);
        if(loop&&loop[0]!==state[0]) throw Error("The two SK programs disagree.");
        el("cellsCount").textContent="Step "+n+" of 12   ·   Output "+state[0];
        el("cellsChainLabel").textContent=(loop?"One-way chain":"Shortest chain")+" · "+count+" cells";
        render(el("cellsRow"),state,state.map((_,j)=>j===count-1?"Stay":j<count-t.samples.length?"Copy":"Add"));
        if(loop){
          el("cellsLoopLabel").textContent="With feedback · 6 cells";
          render(el("cellsLoop"),loop,["Copy","Mix","Add","Add","Add","Stay"]);
          el("cellsRule").textContent="Mix takes the old first cell plus 16 copies of the old third cell. This sends the first value back into the second cell.";
        } else {
          const [x,y,z]=t.samples;
          el("cellsRule").textContent="Initial change "+(y-x)+" · Change per step +"+(z-2*y+x)+
            (count===3?". No copy cells needed.":". The first "+(count-3)+" cells let the output fall before it rises.");
        }
      } catch(e){
        el("cellsCount").textContent=e.message;
        el("cellsRule").textContent="";
      }
    }
    choice.onchange=reset.onclick=()=>{n=0;draw();};
    next.onclick=()=>{if(n<12){n++;draw();}};
    draw();
  })();

  (() => {
    const {terms,inspect}=Symbolic.productStrideTools(SK_NUMBERS);
    const sum=el("strideSum"), board=el("stridePicks"), answer=el("strideAnswer");
    let current, selected=new Set();
    function mark(){
      const {d,size,rows,step}=current;
      const chosen=rows.filter(x=>selected.has(x));
      Array.from(board.children).forEach((b,i)=>b.setAttribute("aria-pressed",String(selected.has(rows[i]))));
      if(size===1){
        answer.textContent="The only product is "+rows[0].p+". There are no nonzero differences, so the step is recorded as 0.";
      } else if(chosen.length<2){
        answer.textContent="Pick "+(chosen.length?"one more product.":"two products to see their difference.");
      } else {
        const g=step(chosen), first=chosen[0].p;
        const diffs=chosen.slice(1).map(x=>x.p-first);
        const note=g!==d?"Try adding a product to bring the step down.":
          chosen.length===size?"You found a shortest proof.":"The step matches. Try fewer products.";
        answer.textContent="Differences from "+first+" · "+diffs.join(", ")+". Your step is "+g+". "+note;
      }
    }
    function draw(){
      board.replaceChildren();
      selected.clear();
      current=null;
      el("strideInfo").textContent="";
      try{
        current=inspect(Number(sum.value));
        const {d,size,rows}=current;
        el("strideInfo").textContent="SK step = "+d+"   ·   Minimum = "+size+(size===1?" product":" products");
        rows.forEach(row=>{
          const b=document.createElement("button");
          b.type="button";
          b.textContent=row.a+" × "+row.b+" = "+row.p;
          b.onclick=()=>{
            if(selected.has(row)) selected.delete(row);
            else selected.add(row);
            mark();
          };
          board.append(b);
        });
        mark();
      } catch(e){answer.textContent=e.message;}
    }
    for(let m=2;m<=120;m++) sum.add(new Option(String(m),String(m)));
    sum.value="14";
    sum.onchange=draw;
    el("strideProof").onclick=()=>{if(current){selected=new Set(current.proof);mark();}};
    el("strideClear").onclick=()=>{if(current){selected.clear();mark();}};
    el("strideCode").textContent="Step := "+terms.stride+"\nMinimum := "+terms.need;
    draw();
  })();

  (() => {
    const {terms,inspect}=Symbolic.gcdSumTools(SK_NUMBERS);
    const buttons=Array.from(el("gsButtons").querySelectorAll("button"));
    const explain=[
      "Replace each pick x by 6 − x. This pairs every way to reach 6 with a way to reach 12. The first count is M / 2.",
      "Both rows have two ways to reach a multiple of 6. Only the second reaches 6 itself, with 3 + 1 + 1 + 1. For four terms the first count is H / 8.",
      "Both rows have ten ways to reach a multiple of 6. Only the second reaches 6, with 2 + 1 + 1 + 1 + 1. For five terms the first count is (H − M) / 16.",
      "Even M and H agree. The first row needs at least 10, while the second can use six ones. These two statistics no longer tell us the first count."
    ];
    function show(i){
      buttons.forEach((b,j)=>b.setAttribute("aria-pressed",String(i===j)));
      const board=el("gsRows");
      board.replaceChildren();
      try {
        for (const ds of terms.examples.filter(ds=>ds.length===i+3)){
          const {counts,mass,moment}=inspect(ds);
          const row=document.createElement("div");
          const label=document.createElement("strong");
          label.textContent="GCDs · "+ds.join(", ");
          const totals=document.createElement("span");
          totals.textContent="M = "+mass+"   H = "+moment;
          const grid=document.createElement("div");
          grid.className="gsCounts";
          counts.forEach((c,j)=>{
            const cell=document.createElement("div");
            const value=document.createElement("strong");
            value.textContent=String(c);
            cell.append("Sum "+6*(j+1),value);
            grid.append(cell);
          });
          row.append(label,totals,grid);
          board.append(row);
        }
        el("gsWhy").textContent=explain[i];
      } catch(e) {
        board.replaceChildren();
        el("gsWhy").textContent=e.message;
      }
    }
    buttons.forEach((b,i)=>b.addEventListener("click",()=>show(i)));
    el("gsCode").textContent=["Unit := "+terms.unit,"Pick := "+terms.pick,"At := "+terms.at,
      ...Object.entries(terms.lists).map(([d,t])=>"Choices("+d+") := "+t)].join("\n");
    show(1);
  })();

  (() => {
    const {terms,inspect,divisors}=Symbolic.multipleQuestionTools(SK_NUMBERS);
    const hands=[[6,10,15],[6,10,30],[1,6,10,15],[2,3,5,30]];
    const buttons=Array.from(el("mqHands").querySelectorAll("button"));
    function show(i){
      const cards=hands[i], board=el("mqReports");
      buttons.forEach((b,j)=>b.setAttribute("aria-pressed",String(i===j)));
      board.replaceChildren();
      el("mqSize").textContent=cards.length+" cards · Counts of multiples";
      try{
        const {low,high,counts}=inspect(cards);
        divisors.forEach((d,j)=>{
          const box=document.createElement("div"),title=document.createElement("span");
          const count=document.createElement("strong");
          title.textContent="Of "+d;
          count.textContent=counts[j];
          box.append(title,count); board.append(box);
        });
        el("mqVerdict").textContent=low===high?
          (low===1?"Exactly one multiple of 30":"No multiple of 30"):
          "The count could be "+low+" or "+high;
        el("mqWhy").textContent=[
          "Each pair occurs once. A shared card would leave three single-prime counts to fill with only two cards.",
          "Two cards are multiples of 6 and two are multiples of 10. With only three cards, they must overlap.",
          "There is no 30 here. Try the last hand. All six counts will stay the same.",
          "There is a 30 here. The previous hand has none, yet even asking about every other divisor cannot distinguish them."
        ][i];
      }catch(error){
        el("mqVerdict").textContent="Unknown";
        el("mqWhy").textContent=error.message;
      }
    }
    buttons.forEach((b,i)=>{ b.onclick=()=>show(i); });
    el("mqCode").textContent="Lower := "+terms.low+"\nUpper := "+terms.high;
    show(0);
  })();

  (() => {
    const {run,repair}=Symbolic.skChoices(SK_NUMBERS),src=SK_NUMBERS.skChoices;
    const menu=el("sc34Rule"),cards=el("sc34Cards"),tests=el("sc34Tests");
    const names=["No neighbors","First pair only","Rule C","Rule D","Rule E"];
    src.cases.forEach(({table},i)=>{
      const label=i<5?"Fibonacci "+String.fromCharCode(65+i)+" · "+names[i]:
        "Rule "+(i+1)+" · "+table.length+" live state"+(table.length===1?"":"s");
      menu.add(new Option(label,String(i)));
    });
    menu.value="1";
    let picks="1011".padEnd(12,"0");
    function draw(){
      const i=+menu.value,{weights,expressions}=src.cases[i];
      const {frames,cost,total,bits}=run(i,picks,true);
      const end=frames.length-1;
      for(const [j,button] of [...cards.children].entries()){
        button.textContent=weights[j];
        button.setAttribute("aria-label","Card "+(j+1)+", value "+weights[j]);
        button.setAttribute("aria-pressed",String(picks[j]==="1"));
      }
      const chosen=weights.filter((_,j)=>picks[j]==="1");
      el("sc34Result").textContent=total===null?"Rejected · terms merge at card "+end:
        "Allowed · "+(chosen.join(" + ")||"0")+" = "+total;
      el("sc34Readout").textContent=picks+" · "+(total===null?"Stopped at first merge":"Terms remain distinct");
      el("sc34Cost").textContent=cost+" SK steps across both terms";
      const fix=repair(i,picks),proof=src.analysis.repairs[i];
      const positions=fix?[...picks].flatMap((d,j)=>d==="0"&&fix.path[j]==="1"?[j+1]:[]):[];
      el("sc34Need").textContent=!fix?"No legal completion can keep all these picks.":
        fix.cost?"Fewest extra picks · "+fix.cost+"  (positions "+positions.join(", ")+")":"No extra picks needed.";
      el("sc34Fix").disabled=!positions.length;
      el("sc34Fix").onclick=()=>{if(fix){picks=fix.path;draw();}};
      el("sc34Limit").textContent=proof.bound===null?
        "No fixed limit. Start with "+(proof.prefix||"an empty row")+", then repeat "+proof.block+
        ". Each repeat adds "+proof.delta+" to the minimum, starting at "+proof.base+".":
        proof.bound===0?"Removing picks always preserves legality.":"Every repairable selection needs at most one extra pick.";
      el("sc34Eight").hidden=i!==7;
      el("sc34Bits").textContent="Final pair · "+bits.left+" and "+bits.right+
        (bits.different?" · SK detects a difference.":total===null?" · Both terms merged.":" · Different forms, same behavior on all three tests.")+
        (src.analysis.exceptions.includes(i+1)?" This rule has pairs these tests cannot distinguish.":"");
      el("sc34Instructions").textContent="Skip = "+expressions[2]+" · Take = "+expressions[3];
      el("sc34Trace").replaceChildren(...frames.map(({left,right},j)=>{
        const row=document.createElement("li");
        row.textContent=(j?(picks[j-1]==="1"?"Take":"Skip")+" "+j:"Start")+" · "+left+
          (left===right?" = ":" ≠ ")+right;
        return row;
      }));
      [...tests.children].forEach((button,j)=>{
        const word=src.tests[j];
        button.textContent=word+(run(i,word).total===null?" · No":" · Yes");
      });
    }
    for(let j=0;j<12;j++){
      const b=document.createElement("button");
      b.type="button";
      b.onclick=()=>{picks=picks.slice(0,j)+(picks[j]==="1"?"0":"1")+picks.slice(j+1);draw();};
      cards.append(b);
    }
    el("sc34Observe").onclick=()=>{
      menu.value="7";
      picks="11".padEnd(12,"0");
      el("sc34Bits").closest("details").open=true;
      draw();
    };
    el("sc34Pattern").onclick=()=>{picks="001100110011";draw();};
    for(const word of src.tests){
      const b=document.createElement("button");
      b.type="button";
      b.onclick=()=>{picks=word.padEnd(12,"0");draw();};
      tests.append(b);
    }
    menu.onchange=draw;
    draw();
  })();

  (() => {
    const {run}=Symbolic.gapSums(SK_NUMBERS);
    const menu=el("gs33Rule");
    SK_NUMBERS.gapSums.cases.forEach(({k},i)=>{
      menu.add(new Option((k-1)+" or at least "+(k+1),String(i)));
    });
    menu.value="3";
    let side=0;
    function draw(){
      const index=+menu.value;
      const {i,j,first,second,x,y,z,value,cost}=run(index,side);
      el("gs33Sum").textContent=first+" + "+second+" = "+value;
      el("gs33Gap").textContent="Positions "+i+" and "+j+" are "+(j-i)+" places apart.";
      el("gs33Steps").textContent=side?"("+z+" + "+y+") + "+x:""+z+" + ("+y+" + "+x+")";
      el("gs33Cost").textContent=cost+" SK steps · "+value+" applications of f";
      el("gs33Weights").textContent="Weights in order · "+SK_NUMBERS.gapSums.cases[index].weights.join(", ");
    }
    menu.onchange=()=>{side=0;draw();};
    el("gs33Flip").onclick=()=>{side=1-side;draw();};
    draw();
  })();

  (() => {
    const {run}=Symbolic.prefixMeet(SK_NUMBERS);
    const menu=el("pm32Choice"),next=el("pm32Next"),reset=el("pm32Reset");
    SK_NUMBERS.prefixMeet.cases.forEach(({p,q,x,y},i)=>{
      menu.add(new Option("Bases "+p+" and "+q+" · "+x+" and "+y,String(i)));
    });
    menu.value="1";
    let index,data;
    function draw(){
      const {p,q,frames,answer,cost}=data;
      const frame=frames[index], done=index===frames.length-1;
      el("pm32Step").textContent="Step "+index+" of "+(frames.length-1);
      for(const [s,b] of [p,q].entries()){
        const a=frame.lo[s],z=frame.hi[s];
        el(s?"pm32Right":"pm32Left").textContent="Base "+b+" · "+a.toString(b)+" to "+z.toString(b)+
          " (decimal "+a+" to "+z+")";
      }
      const {a,b,t,w,base,take}=frame;
      el("pm32Why").textContent=index===0?
        "Try the largest remaining place first. Some integers inside these ranges are forbidden.":
        "Base "+base+" · "+(take?"Add ":"Skip ")+w+". Without it, "+a+" + "+t+
        " = "+(a+t)+(take?" falls short of ":" reaches ")+b+".";
      el("pm32Result").textContent=done?"First shared number · "+answer+
        " · "+cost.toLocaleString("en")+" SK steps for the complete term.":"The two ranges still overlap.";
      next.disabled=done;
      reset.disabled=index===0;
    }
    menu.onchange=()=>{data=run(+menu.value);index=0;draw();};
    next.onclick=()=>{index++;draw();};
    reset.onclick=()=>{index=0;draw();};
    menu.onchange();
  })();

  (() => {
    const {run}=Symbolic.digitNeighbors(SK_NUMBERS);
    const prime=el("dn31Prime"),high=el("dn31High"),low=el("dn31Low");
    function show(){
      const p=+prime.value,a=+high.value,b=+low.value;
      const {n,ok,first,next,steps,value,cost}=run(p,a,b);
      el("dn31Answer").textContent="n = "+a+" × "+p+" + "+b+" = "+n+" · "+
        (ok?"Not divisible by ":"Divisible by ")+p;
      function line(i,j,pass){
        return "D("+i+") applied to D("+j+") · "+(pass?"pass":"reject");
      }
      el("dn31First").textContent=line(b,0,first);
      el("dn31Next").textContent=line(a,b,next);
      el("dn31Value").textContent="Remainder modulo "+p+" · "+value;
      el("dn31Steps").textContent=steps+" SK steps for divisibility and "+cost+" for the remainder.";
    }
    function reset(){
      for(const [sel,init] of [[high,1],[low,3]]){
        const old=sel.value===""?init:+sel.value;
        sel.replaceChildren();
        for(let i=0;i<+prime.value;i++)sel.add(new Option(String(i),String(i)));
        sel.value=String(old<+prime.value?old:0);
      }
      show();
    }
    prime.onchange=reset;
    high.onchange=low.onchange=show;
    el("dn31Swap").onclick=()=>{[high.value,low.value]=[low.value,high.value];show();};
    reset();
  })();

  (() => {
    const {run}=Symbolic.factorialTests(SK_NUMBERS), menu=el("ft30Test");
    SK_NUMBERS.factorialTests.tests.forEach(({label,n},i)=>{
      menu.add(new Option("Row "+label+" · n = "+n,String(i)));
    });
    menu.value="8";
    function show(){
      const {n,p,row,excess,steps}=run(+menu.value);
      el("ft30Answer").textContent=excess<0?"Rejected · 43 remains in the denominator":
        "This row passes · the formula still fails at n = 29";
      el("ft30Floor").textContent="Whole parts of k × "+n+" / "+p+" for k = 1 to 7 · "+row.join(", ");
      el("ft30Why").textContent="Factors of 43 above · "+row[6]+
        ". Below · "+row[1]+" + 2 × "+row[2]+" = "+(row[1]+2*row[2])+".";
      el("ft30Steps").textContent=steps.toLocaleString("en")+" SK steps for this row.";
    }
    menu.onchange=show;
    show();
  })();

  (() => {
    const {run}=Symbolic.primeSpacing(SK_NUMBERS), menu=el("ps29Pair");
    const primes=SK_NUMBERS.primeSpacing.primes;
    let turns=0;
    function show(){
      const {left,right,total,cuts,steps}=run(+menu.value,turns);
      const [,b,c]=cuts;
      const middle=primes.slice(Math.min(b,c),Math.max(b,c));
      el("ps29Total").textContent="Both sums equal "+total;
      el("ps29Left").textContent=left.join(" + ")+" = "+total;
      el("ps29Right").textContent=right.join(" + ")+" = "+total;
      el("ps29Gap").textContent=b===c?"The blocks touch. Both inner cuts are "+b+".":
        (b<c?"Between the blocks · ":"Shared by both blocks · ")+middle.join(" + ");
      el("ps29Steps").textContent="Cuts ("+cuts.join(", ")+") · "+steps+" SK steps";
    }
    menu.onchange=()=>{turns=0;show();};
    el("ps29Swap").onclick=()=>{turns=turns===1?2:1;show();};
    show();
  })();

  (() => {
    const {run}=Symbolic.pairClues(SK_NUMBERS), menu=el("pc27Case");
    function show(){
      const i=+menu.value,{pairs,start,steps}=run(i);
      const {primes}=SK_NUMBERS.pairClues.examples[i];
      el("pc27Answer").textContent=start===null?"No starting number works":"One solution · x = "+start;
      el("pc27List").replaceChildren(...pairs.map(([a,b])=>{
        const entry=document.createElement("span");
        const opts=primes.filter(p=>(b-a)%p===0);
        entry.textContent=start===null?
          "x + "+a+" and x + "+b+" · try "+opts.join(" or "):
          (start+a)+" and "+(start+b)+" · share "+opts.find(p=>(start+a)%p===0);
        return entry;
      }));
      el("pc27Why").textContent=[
        "The first three pairs force x to be a multiple of 6.",
        "Now x + 5 and x + 11 must share 2 or 3. Neither divides x + 5 when x is a multiple of 6.",
        "35 and 65 share 5. This extra option leaves the first three pairs intact."
      ][i];
      el("pc27Cost").textContent=steps+" SK steps to return the search result.";
    }
    menu.onchange=show;
    show();
  })();

  (() => {
    const {run}=Symbolic.primeReserve(SK_NUMBERS);
    const menu=el("prv26Run"),ban=el("prv26Ban");
    function show(){
      const {assignments,changed,steps}=run(+menu.value,+ban.value);
      const root=SK_NUMBERS.primeReserve.examples[+menu.value].labels[0];
      el("prv26Answer").textContent=changed.length+" changed · "+root+" initially in reserve";
      el("prv26Path").textContent=changed.length?"Path · "+[root,...changed.map(x=>x.old)].join(" → "):
        "The unavailable prime was already unused.";
      el("prv26List").replaceChildren(...assignments.map(({number,old,now})=>{
        const cell=document.createElement(old===now?"span":"strong");
        cell.textContent=number+" · "+old+(old===now?"":" → "+now);
        return cell;
      }));
      el("prv26Cost").textContent="Reassigned in "+steps+" SK steps.";
    }
    function reset(){
      const labels=SK_NUMBERS.primeReserve.examples[+menu.value].labels;
      ban.replaceChildren(...labels.map(p=>new Option(String(p),String(p))));
      ban.value=String(+menu.value===0?13:labels[2]);
      show();
    }
    menu.onchange=reset;
    ban.onchange=show;
    reset();
  })();

  (() => {
    const {run}=Symbolic.divisorMoves(SK_NUMBERS);
    const menu=el("dvm25Case"),reverse=el("dvm25Reverse");
    SK_NUMBERS.divisorMoves.examples.forEach((_,i)=>{
      const {n,total}=run(i,false);
      menu.add(new Option("Divisors of "+n+" · sum "+total,String(i)));
    });
    function show(){
      const {p,total,distance,directions,moves,rows,cards,steps}=run(+menu.value,reverse.checked);
      el("dvm25Answer").textContent=distance+" carry move"+(distance===1?"":"s")+" · p = "+p;
      el("dvm25Trace").textContent="Boundary directions · "+directions.slice(0,-1).join(", ");
      el("dvm25Rows").replaceChildren(...rows.map((row,i)=>{
        const cell=document.createElement("p"),title=document.createElement("b");
        const j=moves[i-1];
        title.textContent=i?"Move "+i+" · "+directions[j]+" at boundary "+(j+1):"Start";
        cell.append(title,document.createElement("br"),"("+row.join(", ")+") · "+cards[i].join(" + ")+" = "+total);
        return cell;
      }));
      el("dvm25Cost").textContent="Directions and distance · "+steps+" SK steps across both readings";
    }
    menu.onchange=reverse.onchange=show;
    show();
  })();

  (() => {
    const {run}=Symbolic.divisorGaps(SK_NUMBERS);
    const menu=el("dvg24Case"),miss=el("dvg24Miss");
    SK_NUMBERS.divisorGaps.examples.forEach(({n},i)=>menu.add(new Option(n,String(i))));
    menu.value="7";
    function show(){
      const {a,b,prefix,extra,steps}=run(+menu.value,+miss.value+1);
      const size=b-a-1;
      el("dvg24Answer").textContent=!size?"No missing sums":size===1?"Only one sum per gap · first at "+(a+1):
        "Widest gap · "+(a+1)+" to "+(b-1)+" ("+size+" missing)";
      el("dvg24Proof").textContent=prefix.length?
        prefix.join(" + ")+" = "+a+". The next divisor is "+b+".":"Every sum from zero to the total is reachable.";
      el("dvg24Extra").textContent=extra.length?"Add "+extra.join(" + ")+" · "+extra.length+
        (extra.length===1?" card":" cards")+" · total "+extra.reduce((s,d)=>s+d,0):"No extra cards needed.";
      el("dvg24Cost").textContent="Original endpoints computed in "+steps+" SK steps.";
    }
    function reset(){
      const {a,b}=run(+menu.value,1);
      miss.replaceChildren();
      for(let i=0;i<b-a;i++)miss.add(new Option(i?String(i):"0 (fill every gap)",String(i)));
      show();
    }
    menu.onchange=reset;
    miss.onchange=show;
    reset();
  })();

  (() => {
    const {run}=Symbolic.shortPacks(SK_NUMBERS),src=SK_NUMBERS.shortPacks;
    const cap=el("pk24Cap"),pair=el("pk24Pair");
    src.caps.forEach((row,i)=>cap.add(new Option(row.join(", "),String(i))));
    src.points.forEach((p,i)=>pair.add(new Option(p+" and "+src.partners[i],String(i))));
    function show(){
      const {values,groups,products,steps}=run(+cap.value,+pair.value);
      el("pk24Answer").textContent=groups.length===2?"Break the pair · two triples":"Keep the pair · one group";
      el("pk24Input").textContent="Six primes · "+values.join(", ");
      el("pk24Groups").replaceChildren(...groups.map((g,i)=>{
        const cell=document.createElement("span");
        cell.textContent=g.join(" × ")+" = 24 × "+((products[i]-1)/24)+" + 1";
        return cell;
      }));
      el("pk24Cost").textContent="Rearrangement selected in "+steps+" SK steps.";
    }
    cap.onchange=pair.onchange=show;
    show();
  })();

  (()=>{
    const inputs=el("dmInputs"), rev=el("dmReverse");
    function show(){
      const result=Symbolic.divisorMedian(SK_NUMBERS,inputs.value.split(",").map(Number),rev.checked);
      el("dmAnswer").textContent="Median = "+result.value;
      el("dmTrace").textContent=result.rows.join("\n");
    }
    inputs.onchange=rev.onchange=show;
    el("dmTerm").textContent=SK_NUMBERS.divisorMedian;
    show();
  })();

  (()=>{
    const panel=el("fsPanel"), select=el("fsMode"), run=Symbolic.fourStateTools(SK_NUMBERS);
    function show(){
      if(!panel.open) return;
      const rows=["00","01","10","11"].map(start=>{
        const {flags,row}=run(start,"100000001",select.value);
        return start+"     "+flags+"     "+row;
      });
      el("fsRows").textContent=["Start  End    Final parity row",...rows].join("\n");
      el("fsTerm").textContent=SK_NUMBERS.fourStates.a;
    }
    panel.ontoggle=select.onchange=show;
  })();

  (()=>{
    const run=Symbolic.splitSwitchTools(SK_NUMBERS), select=el("swMode");
    function show(){
      const mode=select.value, rows=run(mode);
      const names=mode==="undo"?["Start","Once","Twice"]:["1 then "+mode,mode+" then 1"];
      el("swRows").textContent=rows.map((row,i)=>names[i]+"   "+row.join("  ")).join("\n");
      el("swNote").textContent=mode==="undo"?
        "Two size-1 blocks already give a count of 1 at position 2. Flip removes their contribution on a working copy before deciding to add a size-2 block. Applying the same term again removes it.":
        "The count at position 1 is the multiplicity here. The two orders finish at "+rows[0][1]+" and "+rows[1][1]+".";
    }
    select.onchange=show;
    el("swTerm").textContent=SK_NUMBERS.splitSwitch.flip;
    show();
  })();

  (()=>{
    const run=Symbolic.splitResidueTools(SK_NUMBERS), pick=el("srCase");
    function refresh(){
      const {m,same,total,rows}=run(Number(pick.value));
      el("srRows").textContent=rows.map(({shape,counts,residues})=>
        "Exponents ("+shape.join(", ")+")\nSK counts: "+counts.join(" ")+"\nMod "+m+": "+residues.join(" ")).join("\n\n");
      el("srNote").textContent="First ambiguity at "+total+" prime factors with repetition. "+
        (same?"Both shapes also have the same number of distinct primes.":"Counting distinct primes would separate this pair.");
    }
    pick.onchange=refresh;
    el("srTerm").textContent=SK_NUMBERS.splitResidues.terms.block;
    refresh();
  })();

  (() => {
    const {run}=Symbolic.splitCounts(SK_NUMBERS);
    const menu=el("sctCase"),empty=el("sctEmpty");
    SK_NUMBERS.splitCounts.cases.forEach(({m,blocks},i)=>{
      const n=blocks.reduce((x,y)=>x*y);
      menu.add(new Option(n+" · divisor "+m,String(i)));
    });
    function show(){
      const {k,hits,steps,total,m,dimension}=run(+menu.value,empty.checked);
      el("sctAnswer").textContent=k+" of "+total+" sums divisible by "+m;
      el("sctHits").replaceChildren(...hits.map(s=>{
        const cell=document.createElement("span");
        cell.textContent=s;
        return cell;
      }));
      el("sctSpace").textContent="Minimum linear counters for divisor "+m+" · "+dimension;
      const blocks=SK_NUMBERS.splitCounts.cases[+menu.value].blocks;
      el("sctCost").textContent=blocks.join(" × ")+" · "+steps+" SK steps";
    }
    menu.onchange=empty.onchange=show;
    show();
  })();

  (() => {
    const {run}=Symbolic.splitSums(SK_NUMBERS);
    const menu=el("ssmCase"),mod=el("ssmMod");
    function show(){
      const {all,single,probes,last,steps,answer}=run(+menu.value,+mod.value);
      el("ssmAnswer").textContent=(answer==="yes"?"Yes":"No")+" · "+mod.value+
        (answer==="yes"?" divides every sum.":" misses at least one sum.");
      el("ssmProbes").replaceChildren(...probes.map(s=>{
        const cell=document.createElement("span");
        cell.textContent=s;
        return cell;
      }));
      el("ssmCompare").textContent="Greatest common divisor with one block alone: "+single+
        ". With the "+probes.length+" sums above: "+all+". With all "+last+" sums: "+all+".";
      el("ssmCost").textContent="Divisibility checked in "+steps+" SK steps.";
    }
    menu.onchange=mod.onchange=show;
    show();
  })();

  (() => {
    const {run}=Symbolic.fourSplits(SK_NUMBERS);
    const menu=el("fspMode"),bits=el("fspBits");
    const name=n=>[0,1,2,3].map(i=>n&(1<<i)?"L":"R").join("");
    let mask=0;
    function show(){
      const {totals,records,steps}=run(+menu.value,mask);
      Array.from(bits.children).forEach((b,i)=>{
        const left=Boolean(mask&(1<<i));
        b.setAttribute("aria-pressed",String(left));
        b.textContent="ABCD"[i]+" · "+(left?"Left":"Right");
      });
      el("fspTotal").textContent=(+menu.value===0?"Add ":"Double, then subtract ")+name(mask)+" · "+totals[0]+" whole blocks";
      el("fspOut").textContent="One solution · "+records.map(name).join(", ");
      el("fspCounts").replaceChildren(...totals.slice(1).map((n,i)=>{
        const cell=document.createElement("span");
        cell.textContent=["A","B","C","D","AB","AC","AD","BC","BD","CD"][i]+" · "+n;
        return cell;
      }));
      el("fspCost").textContent="SK verified all 11 counts in "+steps+" steps.";
    }
    for(let i=0;i<4;i++){
      const b=document.createElement("button");
      b.type="button";
      b.onclick=()=>{mask^=1<<i;show();};
      bits.append(b);
    }
    menu.onchange=show;
    show();
  })();

  (() => {
    const {run}=Symbolic.splitOverlaps(SK_NUMBERS);
    const menu=el("sovChoice"),ask=el("sovAsk");
    function show(reveal){
      const {counts,lo,hi,triple,bins,steps}=run(+menu.value,reveal);
      el("sovPair").replaceChildren(...counts.map((n,j)=>{
        const cell=document.createElement("span");
        cell.textContent=["A","B","C","AB","AC","BC"][j]+" · "+n;
        return cell;
      }));
      const forced=lo===hi;
      ask.disabled=forced;
      ask.textContent=forced?"No extra question needed":reveal?"Hide the triple answer":"Ask about A, B and C together";
      el("sovVerdict").textContent=triple===null?"Two possible triple counts · 0 or 1":
        (forced?"Forced by the first six answers":"Measured by SK")+" · ABC = "+triple;
      el("sovWords").textContent=bins?"Recovered records · "+bins.flatMap((n,j)=>
        Array(n).fill(j.toString(2).padStart(3,"0").replaceAll("0","R").replaceAll("1","L"))).join(", "):
        "Try the other split of 210. All six answers stay the same.";
      el("sovSteps").textContent=(reveal&&!forced?7:6)+" questions · "+steps+" SK steps";
      ask.onclick=()=>show(!reveal);
    }
    menu.onchange=()=>show(false);
    show(false);
  })();

  (() => {
    const {run}=Symbolic.unitaryLamps(SK_NUMBERS);
    const menu=el("utyMode"),candidate=el("utyNumber");
    function show(){
      const z=+candidate.value;
      const {rows,records,proxy,steps}=run(+menu.value,z);
      const table=el("utyTable");
      table.style.gridTemplateColumns="auto repeat("+records.length+",minmax(0,1fr))";
      table.replaceChildren();
      function cell(text,on=false){
        const item=document.createElement("span");
        item.textContent=text;
        if(on)item.className="utyDark";
        table.append(item);
      }
      cell("a");
      records.forEach(({t})=>cell(t));
      for(const {a,bits} of rows){
        cell(a);
        bits.forEach(b=>cell(b?"●":"○",b));
      }
      el("utyLegend").textContent="Columns show multipliers t. Each row is a number a. A filled dot means the lamp at a × t is off.";
      el("utyStatus").textContent=(proxy?"Fits these tests · "+proxy[0]+" matches 5 and "+proxy[1]+" matches "+z+
        ". Other answers may also fit.":"No match · Neither coprime pair works for "+z+".")+" · "+steps+" SK steps";
    }
    menu.onchange=candidate.onchange=show;
    show();
  })();

  (() => {
    const {run}=Symbolic.finiteViews(SK_NUMBERS);
    const menu=el("vwsMenu");
    function show(){
      const {cap,z,left,right,rows,ok,steps}=run(+menu.value);
      el("vwsX").textContent="Visible divisors of label 2 · "+left.join(", ");
      el("vwsZ").textContent="Visible divisors of label "+z+" · "+right.join(", ");
      el("vwsRows").replaceChildren(...rows.map(([a,b,c])=>{
        const chip=document.createElement("span");
        chip.textContent=a+" + "+b+(a+b===c?" = ":" ≠ ")+c;
        if(a+b!==c)chip.className="vwsBad";
        return chip;
      }));
      el("vwsGuess").textContent=(ok?"Fits this view":"Fails in this view")+" · "+steps+" SK steps";
      el("vwsHint").textContent=cap===4?"Try revealing label 7. A divisor is still hidden.":
        cap===7?"Now 7 divides label 2. One apparent level has split into two.":
        cap<112?"The visible counts can still change.":
        z===4?"The two lists are complete here. Try the actual square, label 784.":
        "Both lists are complete. Each count doubles, as required for a square.";
    }
    menu.onchange=show;
    show();
  })();

  (() => {
    const {run}=Symbolic.lampMatching(SK_NUMBERS);
    const buttons=Array.from(el("lmtGrid").querySelectorAll("button"));
    let mask;
    function show(value){
      mask=value;
      const {c,cells,ok,steps}=run(mask);
      buttons.forEach((b,i)=>{
        const {on,factor,value}=cells[i];
        const why=document.createElement("small");
        why.textContent=on?"On · squarefree":"Off · multiple of "+factor+"²";
        b.replaceChildren(String(value),why);
        b.setAttribute("aria-pressed",String(on));
        b.setAttribute("aria-label","Row "+(i<2?2:4)+", tag "+(i%2?13:11)+", "+value+" · "+why.textContent);
      });
      el("lmtCode").textContent="c = "+c+(ok?" · Perfect matching":" · Not a matching")+
        " · "+steps+" SK steps. Each row and column needs exactly one light.";
    }
    buttons.forEach((b,i)=>{b.onclick=()=>show(mask^(8>>i));});
    el("lmtDiag").onclick=()=>show(9);
    el("lmtFlip").onclick=()=>show(6);
    el("lmtAll").onclick=()=>show(15);
    show(9);
  })();

  (() => {
    const {cover,trial}=Symbolic.successorLamps(SK_NUMBERS);
    const ui=name=>el("slp"+name),menu=ui("Case"),grid=ui("Grid");
    let index,model,chosen;
    function check(t){
      const rows=trial(index,chosen.a,t),bad=rows.filter(r=>r.factor);
      ui("First").setAttribute("aria-pressed",String(t===chosen.t&&chosen.t!==chosen.w));
      ui("Good").setAttribute("aria-pressed",String(t===chosen.w));
      ui("Status").textContent="t = "+t+" · "+(bad.length?
        bad.length+(bad.length===1?" lamp is off. ":" lamps still off. ")+bad[0].value+" is divisible by "+bad[0].factor**model.k+".":
        (rows.length===1?"The remaining lamp is on.":"All "+rows.length+" remaining lamps are on."));
      ui("Values").replaceChildren(...rows.map(r=>{
        const cell=document.createElement("span");
        cell.textContent=r.a+" × "+t+" + 1 = "+r.value;
        if(r.factor)cell.className="slpBad";
        return cell;
      }));
    }
    function remove(cell){
      chosen=cell;
      const {a,t,w}=cell;
      Array.from(grid.children).forEach((b,i)=>b.setAttribute("aria-pressed",String(model.cells[i]===cell)));
      ui("Hit").textContent="Remove a = "+a+" · "+a+" × "+t+" + 1 = "+(a*t+1)+" was divisible by "+model.q+".";
      ui("Path").textContent="Only t = "+t+", "+(t+model.q)+", "+(t+2*model.q)+", … can work. "+
        (w===t?"The first one works.":"Other primes can still block the way.");
      ui("First").disabled=w===t;
      check(t);
    }
    function show(){
      index=+menu.value;
      model=cover(index);
      const {q,p,k,cells}=model;
      ui("Rule").textContent="Exclude "+(k===2?"squares":"cubes")+" · "+p+(k===2?"²":"³")+" = "+q+
        ". Exactly "+cells.length+" multipliers are needed to block all "+cells.length+" possible remainders. Select a tile to remove it.";
      grid.replaceChildren(...cells.map(cell=>{
        const b=document.createElement("button");
        b.type="button";
        const label=document.createElement("strong"),detail=document.createElement("span");
        label.textContent="a = "+cell.a;
        detail.textContent="t ≡ "+cell.t;
        b.append(label,detail);
        b.onclick=()=>remove(cell);
        return b;
      }));
      remove(cells.find(c=>c.a===5)||cells[0]);
    }
    ui("First").onclick=()=>check(chosen.t);
    ui("Good").onclick=()=>check(chosen.w);
    menu.onchange=show;
    show();
  })();

  (() => {
    const {run,cases,bound}=Symbolic.responsePeriod(SK_NUMBERS);
    const ui=name=>el("rpd"+name),menu=ui("Case");
    cases.forEach((c,i)=>menu.add(new Option(c.xs.join(", "),String(i))));
    function draw(id,positions){
      const area=ui(id);
      area.replaceChildren();
      area.setAttribute("aria-label",positions.length?"Marked positions "+positions.join(", "):"No marked positions");
      for(let i=1;i<=bound;i++){
        const cell=document.createElement("span");
        cell.title=String(i);
        if(positions.includes(i))cell.className="rpdOn";
        area.append(cell);
      }
    }
    function forecast(){
      const y=+ui("Add").value;
      ui("Forecast").textContent=Number.isInteger(y)&&y>=1&&y<=20000?
        "Predicted coefficient at the new LCM = "+run(+menu.value,y).value:
        "Enter an integer from 1 to 20000.";
    }
    function show(){
      const i=+menu.value,{marked,m,base}=run(i,1);
      ui("Undo").hidden=i<3;
      ui("Undo").textContent=i<5?"Remove 8":"Restore 8";
      draw("Bits",cases[i].bits.flatMap((b,j)=>b?[j+1]:[]));
      draw("Marks",marked);
      ui("Note").textContent="Read each row from left to right. "+(marked.length?
        "Remaining positions · "+marked.join(", "):"No positions remain.");
      ui("Top").textContent=m?"Recovered LCM "+m+" · Coefficient "+base:"All future coefficients are zero";
      ui("Detail").textContent=!m?"The observations cannot identify the LCM in this case.":
        (i===3||i===4)?"Both lists starting with 8 give this same pattern. Try removing 8.":
        "The last remaining position gives the LCM. SK recovers the signed coefficient from parity alone.";
      forecast();
    }
    ui("Undo").onclick=()=>{menu.value=String(+menu.value+(+menu.value<5?2:-2));show();};
    menu.onchange=show;
    ui("Add").oninput=forecast;
    show();
  })();

  (() => {
    const {run,count,depth,fixed}=Symbolic.adaptiveProbe(SK_NUMBERS);
    const ui=name=>el("adp"+name),menu=ui("Case"),sign=n=>n>0?"+"+n:String(n);
    let result,pos;
    function show(){
      const {trace,xs,steps}=result,step=trace[pos],left=step?step.before:1;
      ui("Count").textContent=(left===1?"One matching list":left+" of "+count+" lists remain")+
        " · "+pos+(pos===1?" test used":" tests used");
      ui("Bar").style.setProperty("--remaining",(100*left/count)+"%");
      ui("Question").textContent=step?
        "Test "+(pos+1)+" · Add "+step.divisor+". How much does the coefficient change?":
        "Identified the divisors {"+xs.join(", ")+"} in "+pos+" tests.";
      ui("Split").textContent=step?
        "Possible changes · "+step.sizes.map((n,i)=>n?sign(i-1)+" ("+n+(n===1?" list)":" lists)"):"").filter(Boolean).join(" · "):
        "SK replay verified · "+steps+" reductions";
      ui("Next").disabled=!step;
      ui("Back").disabled=ui("Reset").disabled=pos===0;
      ui("History").replaceChildren(...trace.slice(0,pos).map(s=>{
        const li=document.createElement("li");
        li.textContent="Add "+s.divisor+" · Change "+sign(s.delta)+" · "+s.before+" → "+s.left;
        return li;
      }));
    }
    function select(i){
      menu.value=String(i);
      result=run(i);
      pos=0;
      show();
    }
    for(let i=0;i<count;i++)menu.add(new Option("List "+(i+1),String(i)));
    menu.onchange=()=>select(+menu.value);
    ui("Fast").onclick=()=>select(22);
    ui("Long").onclick=()=>select(1);
    ui("Next").onclick=()=>{pos++;show();};
    ui("Back").onclick=()=>{pos--;show();};
    ui("Reset").onclick=()=>{pos=0;show();};
    ui("Fixed").textContent="One optimal fixed list adds each of "+fixed.join(", ")+
      " separately. No smaller fixed set works for all 38 cases. Choosing each question after the previous answer needs at most "+depth+" tests.";
    select(1);
  })();

  (() => {
    const {check}=Symbolic.peakProbe(SK_NUMBERS);
    const top=el("ppTop"),grid=el("ppGrid"),buttons=[],primes=[2,3,5];
    const missing=a=>primes.filter((_,i)=>a&(1<<i));
    const divisor=a=>missing(a).reduce((d,p)=>d/p,+top.value);
    let hidden=[1,2,4];
    function show(){
      const m=+top.value;
      buttons.forEach((b,i)=>{
        const a=i+1,on=!hidden.includes(a);
        b.setAttribute("aria-pressed",String(on));
        b.firstChild.textContent=(on?"On":"Off")+" · Add "+divisor(a);
        b.lastChild.textContent="Misses "+missing(a).join(" and ");
      });
      const {total,seen,witness}=check(m,hidden);
      el("ppScore").textContent=(6-hidden.length)+" of 6 tests · "+seen+" of "+total+" distinct outcomes";
      el("ppWhy").textContent=m===900?"All three primes occur squared. Every test is necessary.":
        m===180?"Two primes occur squared. Only the tests missing just 2 or just 3 can be skipped.":
        "The skipped tests must have disjoint sets of missing primes. A prime can appear in at most one skipped test.";
      let story="All classes are distinguished. Every SK result also passed the reverse calculation.";
      if(witness){
        const {a,prev,row}=witness;
        story="The lists {"+prev.xs.join(", ")+"} and {"+row.xs.join(", ")+"} both start at "+row.base+
          " and agree on all active tests. Adding "+divisor(a)+" gives final coefficients "+
          (prev.base+prev.results[a])+" and "+(row.base+row.results[a])+".";
      }
      el("ppWitness").textContent=story;
      el("ppReport").classList.toggle("ppCollision",!!witness);
    }
    for(let a=1;a<=6;a++){
      const b=document.createElement("button");
      b.type="button";
      b.append(document.createElement("strong"),document.createElement("span"));
      b.onclick=()=>{hidden=hidden.includes(a)?hidden.filter(x=>x!==a):[...hidden,a];show();};
      grid.append(b);
      buttons.push(b);
    }
    el("ppBest").onclick=()=>{hidden=+top.value===900?[]:+top.value===180?[1,2]:[1,2,4];show();};
    el("ppAll").onclick=()=>{hidden=[];show();};
    top.onchange=show;
    show();
  })();

  (() => {
    const {run}=Symbolic.branchRing(SK_NUMBERS);
    const board=el("rcBoard"),size=el("rcSize"),buttons=[];
    let word="BACA";
    function show(){
      const {value,probes,steps}=run(word);
      buttons.forEach((b,i)=>{
        b.dataset.state=b.textContent=word[i];
        b.setAttribute("aria-label","Point "+(i+1)+", state "+word[i]+". Change state");
      });
      el("rcScore").textContent=word+" · Coefficient "+value;
      el("rcStory").textContent=word==="BACA"?"The branches at 2 and 5 are opposite. Multiples of 510510 get one extra count.":
        word==="BCAA"?"Move the same branch from 5 to 3. All terms for 510510 now cancel.":
        word.includes("G")?"G erases every incoming state. Both readings vanish.":
        /[^AD]/.test(word)?"A branch outside A and D limits the magnitude to one.":
        word.length%3?"With only A and D, a ring of this length gives magnitude one.":
        "Every three turns return to the same direction. Each D reverses the sign.";
      el("rcProbes").textContent=probes.map(({tag,entry},i)=>
        (i?"E":"F")+" → "+tag+"    ·    "+(i?"second":"first")+" entry "+entry).join("\n");
      el("rcCheck").textContent="−("+probes[0].entry+") − ("+probes[1].entry+") = "+value+" · "+steps+" SK reductions";
    }
    function set(next){
      word=next;
      size.value=String(word.length);
      for(const b of buttons)b.remove();
      buttons.length=0;
      const points=[];
      for(let i=0;i<word.length;i++){
        const a=2*Math.PI*i/word.length;
        const x=50+40*Math.sin(a),y=50-40*Math.cos(a);
        points.push(x+","+y);
        const b=document.createElement("button");
        b.type="button";
        b.style.left=x+"%";
        b.style.top=y+"%";
        b.onclick=()=>{
          word=word.slice(0,i)+"BCDEFGA"["ABCDEFG".indexOf(word[i])]+word.slice(i+1);
          show();
        };
        board.append(b);
        buttons.push(b);
      }
      el("rcEdges").setAttribute("points",points.join(" "));
      show();
    }
    for(let i=3;i<=9;i++)size.add(new Option(String(i),String(i)));
    size.onchange=()=>set(word.slice(0,+size.value).padEnd(+size.value,"A"));
    el("rcControls").querySelectorAll("button").forEach(b=>b.onclick=()=>set(b.dataset.ring));
    set(word);
  })();

  (() => {
    const {solve,guardPlan}=Symbolic.treePairs(SK_NUMBERS);
    const ui=id=>el("gx"+id),grid=ui("Grid"),cells=[];
    let mask=273;
    function showFilters(reason){
      const keepY=ui("Keep").value==="y",side=keepY?"Y":"X";
      const plan=guardPlan(mask,keepY),steps=ui("Steps");
      steps.replaceChildren();
      ui("Status").textContent=plan?
        plan.length+(plan.length===1?" filter":" filters")+" from the 42 basic filters · All 49 outputs verified in SK":
        "Cannot keep "+side+" for this pattern";
      if(!plan){
        ui("Note").textContent=reason?"The survival pattern itself is impossible.":
          "A full "+(keepY?"column":"row")+" would have to return a fixed direction while the other input varies over all three directions. Grafting cannot do this.";
        return;
      }
      let remaining=511;
      plan.forEach((m,k)=>{
        remaining&=m;
        const stage=document.createElement("div"),label=document.createElement("strong");
        label.textContent="Filter "+(k+1);
        stage.append(label);
        const grid=document.createElement("div");
        grid.className="gxMini";
        for(let i=0;i<9;i++){
          const cell=document.createElement("span"),bit=1<<i;
          cell.textContent=m&bit?side:"G";
          cell.className=remaining&bit?"gxLive":m&bit?"gxLost":"";
          grid.append(cell);
        }
        stage.append(grid);
        steps.append(stage);
      });
      ui("Note").textContent="Read each grid with the same X rows and Y columns. "+side+" passes the state through, including its sign. G blocks it permanently. Purple cells survive so far.";
    }
    function show(){
      cells.forEach((cell,i)=>{
        const on=!!(mask&(1<<i));
        cell.textContent=on?"On":"Off";
        cell.setAttribute("aria-pressed",String(on));
      });
      const {reason,expr,cost,peak}=solve(mask);
      showFilters(reason);
      ui("Expr").hidden=!!reason;
      ui("Expr").textContent=expr||"";
      ui("Result").textContent=reason?"Impossible for any graft expression":"Shortest graft · "+cost+" leaves";
      ui("Check").textContent=reason==="collision"?
        "The first meeting of X and Y must lose two cells on the same wrapping diagonal running down and left. The pattern forbids this.":
        reason==="cross"?"A complete row and column force seven cells to stay on. This pattern removes at least one of the forced cells.":
        "All 49 state pairs verified in SK · At most "+peak+" reductions per pair";
    }
    for(let r=-1;r<3;r++)for(let c=-1;c<3;c++){
      if(r<0||c<0){
        const label=document.createElement("span");
        label.textContent=r<0&&c<0?"X / Y":"ABC"[Math.max(r,c)];
        grid.append(label);
        continue;
      }
      const i=3*r+c,button=document.createElement("button");
      button.type="button";
      button.setAttribute("aria-label","X "+"ABC"[r]+", Y "+"ABC"[c]);
      button.onclick=()=>{mask^=1<<i;show();};
      cells.push(button);
      grid.append(button);
    }
    ui("Keep").onchange=show;
    ui("Left").onclick=()=>{mask=219;ui("Keep").value="x";show();};
    ui("Three").onclick=()=>{mask=6;ui("Keep").value="x";show();};
    ui("Same").onclick=()=>{mask=273;show();};
    ui("Flip").onclick=()=>{mask^=511;show();};
    ui("Cross").onclick=()=>{mask=79;show();};
    ui("Hard").onclick=()=>{mask=110;show();};
    show();
  })();

  (() => {
    const {solve}=Symbolic.treeCopies(SK_NUMBERS);
    const ui=id=>el("tc"+id),labels=Array.from("ABCDEFG");
    const picks=labels.slice(0,3).map(x=>{
      const label=document.createElement("label"),pick=document.createElement("select");
      label.textContent=x+" → ";
      pick.setAttribute("aria-label","Output for "+x);
      labels.forEach(y=>pick.add(new Option(y,y)));
      pick.onchange=show;
      label.append(pick);
      ui("Choices").append(label);
      return pick;
    });
    function show(){
      const res=solve(picks.map(p=>p.value).join(""),ui("Sign").value);
      ui("Solution").hidden=!res;
      if(!res){
        ui("Result").textContent="Impossible at every copy count. Without a G output on A, B or C, the three pairs must rotate together. They cannot be swapped or merged.";
        return;
      }
      ui("Result").textContent="Fewest uses with this parity · "+res.k;
      ui("Expr").textContent=res.expr;
      ui("Replay").replaceChildren(...labels.map((s,i)=>{
        const mark=document.createElement("span");
        mark.textContent=s+" → "+res.outputs[i];
        return mark;
      }));
      ui("Steps").textContent="All seven inputs verified · "+res.steps+" S/K reductions";
    }
    function preset(key,sign){
      picks.forEach((p,i)=>{p.value=key[i];});
      ui("Sign").value=sign;
      show();
    }
    ui("Sign").onchange=show;
    ui("Fold").onclick=()=>preset("ABC","even");
    ui("Double").onclick=()=>preset("BGC","even");
    ui("Swap").onclick=()=>preset("ACB","odd");
    preset("ABC","even");
  })();

  (() => {
    const {run,graft,read}=Symbolic.treeStates(SK_NUMBERS);
    const ui=id=>el("ts"+id),row=ui("Row"),svg=ui("Graph");
    const trees=[
      ["C · Chain, root at end",[[[]]],[2,3,5]],
      ["E · Chain, root in middle",[[],[]],[3,2,5]],
      ["A · Single point",[],[2]],
      ["B · One edge",[[]],[2,3]],
      ["D · Fork with two parents",[[[[],[]]]],[2,3,5,7,11]],
      ["F · Fork with one parent",[[[],[]]],[2,3,5,7]],
      ["G · Unequal arms",[[],[[]]],[2,3,5,7]]
    ];
    trees.forEach(([name],i)=>row.add(new Option(name,String(i))));
    let depth=0;
    function draw(type,attrs,text){
      const node=document.createElementNS(svg.namespaceURI,type);
      for(const [k,v] of Object.entries(attrs))node.setAttribute(k,v);
      if(text!==undefined)node.textContent=text;
      svg.append(node);
    }
    function show(){
      const [name,tree,labels]=trees[Number(row.value)],trail=[];
      const primes=labels.slice();
      let t=tree;
      for(let i=0;i<=depth;i++){
        if(i){
          t=[t];
          primes.unshift([2,3,5,7,11,13,17,19][primes.length]);
        }
        trail.push(run(t));
      }
      const points=[],edges=[];
      let leaves=0;
      function layout(branch,level){
        const point={prime:primes[points.length],level};
        points.push(point);
        const kids=branch.map(x=>layout(x,level+1));
        point.column=kids.length?kids.reduce((a,b)=>a+b.column,0)/kids.length:leaves++;
        for(const child of kids)edges.push([point,child]);
        return point;
      }
      layout(t,0);
      const height=Math.max(...points.map(p=>p.level));
      svg.replaceChildren();
      svg.setAttribute("aria-label",name+" with "+depth+" added parents. Root "+primes[0]);
      for(const p of points){
        p.x=300*(p.column+.5)/leaves;
        p.y=height?24+210*p.level/height:129;
      }
      for(const [a,b] of edges)draw("line",{x1:a.x,y1:a.y,x2:b.x,y2:b.y});
      for(const p of points){
        draw("circle",{cx:p.x,cy:p.y,r:15,fill:p.level?"#4942aa":"#ae4014"});
        draw("text",{x:p.x,y:p.y+5,"text-anchor":"middle"},p.prime);
      }
      const {tag,value,steps}=trail[depth];
      ui("Rules").textContent=edges.length?"Divisors · "+edges.map(([a,b])=>a.prime*b.prime).sort((a,b)=>a-b).join(", "):"No divisors yet";
      ui("Result").textContent="State "+tag+" · Score "+value;
      ui("Trail").textContent="Scores · "+trail.map(x=>x.value).join(" → ");
      ui("Hint").textContent=depth===3?"Three parents restore the initial state.":steps+" S/K reductions to read state and score";
      ui("Add").disabled=depth===3;
    }
    ui("Code").textContent="Graft := "+graft+"\nTreeRead := "+read;
    ui("Add").onclick=()=>{if(depth<3){depth++;show();}};
    row.onchange=ui("Reset").onclick=()=>{depth=0;show();};
    show();
  })();

  (() => {
    const {run,cases}=Symbolic.edgeBound(SK_NUMBERS);
    const ui=id=>el("eb"+id),row=ui("Row"),svg=ui("Graph");
    cases.forEach(({name},i)=>row.add(new Option(name,String(i))));
    const triangles=[[35,35],[35,145],[117,90],[203,90],[285,35],[285,145]];
    const ring=Array.from({length:6},(_,i)=>[160+112*Math.cos(i*Math.PI/3),90+73*Math.sin(i*Math.PI/3)]);
    const layouts=[triangles,[[92,29],[228,29],[228,151],[92,151]],ring,[[160,90],...ring],
      Array.from({length:7},(_,i)=>[25+45*i,i%2?125:55]),triangles,
      [[160,25],[160,155],[52,90],[268,90]]];
    function draw(type,attrs,label){
      const node=document.createElementNS(svg.namespaceURI,type);
      for(const [k,v] of Object.entries(attrs))node.setAttribute(k,v);
      if(label!==undefined)node.textContent=label;
      svg.append(node);
    }
    function show(){
      const i=Number(row.value),{name,primes,edges,program}=cases[i],points=layouts[i];
      const {value,bound,steps}=run(i);
      svg.replaceChildren();
      svg.setAttribute("aria-label",name+" on primes "+primes.join(", "));
      for(const [a,b] of edges){
        const [x1,y1]=points[a],[x2,y2]=points[b];
        draw("line",{x1,y1,x2,y2});
      }
      points.forEach(([x,y],j)=>{
        draw("circle",{cx:x,cy:y,r:16});
        draw("text",{x,y:y+5,"text-anchor":"middle"},primes[j]);
      });
      ui("Rules").textContent=edges.length+" divisors · "+edges.map(([a,b])=>primes[a]*primes[b]).join(", ");
      ui("Result").textContent="Coefficient at "+primes.reduce((a,b)=>a*b,1)+" · "+value;
      ui("Gap").textContent="Magnitude "+Math.abs(value)+" of a possible "+bound+" · "+steps+" S/K reductions";
      ui("Code").textContent="Coefficient := "+program;
    }
    row.onchange=show;
    show();
  })();

  (() => {
    const {run,cases,leaf,fork}=Symbolic.overlapWeight(SK_NUMBERS);
    const ui=id=>el("ow"+id),row=ui("Row");
    cases.forEach(({xs},i)=>row.add(new Option(xs.join(", "),String(i))));
    function show(){
      const i=Number(row.value),{groups,target,total,steps}=run(i);
      ui("Target").textContent="Groups with LCM "+target+" · "+groups.length+" matching "+(groups.length===1?"group":"groups");
      ui("Word").replaceChildren(...groups.map(({sign,values})=>{
        const mark=document.createElement("span");
        mark.textContent=(sign>0?"+":"−")+" ("+values.join(", ")+")";
        if(sign<0)mark.className="owMinus";
        return mark;
      }));
      const add=groups.filter(g=>g.sign>0).length;
      ui("Result").textContent="Coefficient of multiples of "+target+" · "+add+" − "+(groups.length-add)+" = "+total+" · "+steps+" S/K reductions";
      ui("Code").textContent="SignLeaf := "+leaf+"\nSignFork := "+fork+"\nHit := "+cases[i].hit;
    }
    row.onchange=show;
    show();
  })();

  (() => {
    const {run,reader}=Symbolic.mixedMoments(SK_NUMBERS);
    const ui=id=>el("mix"+id),row=ui("Row");
    function show(){
      const xs=row.value.split(",").map(Number);
      const sum=k=>xs.reduce((v,x)=>(v+Number(BigInt(x)**BigInt(k)%27n))%27,0);
      const n=xs.length%3,r=sum(2),t=sum(20);
      const {result,shown,steps}=run(n,r,t,ui("All").checked);
      const grid=ui("Digits");
      grid.replaceChildren();
      for(const [label,values] of [["Length",shown.slice(0,1)],["Sum of squares",shown.slice(1,4)],["Sum of 20th powers",shown.slice(4)]]){
        const line=document.createElement("div"),text=document.createElement("span");
        text.textContent=label;
        line.append(text);
        for(const v of values){
          const cell=document.createElement("b");
          cell.textContent=v===null?"?":v;
          if(v===null)cell.className="mixOpen";
          line.append(cell);
        }
        grid.append(line);
      }
      const count=xs.filter(x=>x%9===0).length;
      ui("Result").textContent="SK remainder "+result+" · Direct count "+count+" · "+steps+" S/K reductions";
    }
    ui("Code").textContent="ReadNine := "+reader;
    row.onchange=ui("All").onchange=show;
    show();
  })();

  (() => {
    const {run,check}=Symbolic.momentGate(SK_NUMBERS);
    const ui=id=>el("mg"+id),row=ui("Row");
    function show(){
      const xs=row.value.split(",").map(Number);
      const sums=[0,1,2,3].map(j=>xs.reduce((total,x)=>total+x**j,0));
      ui("Sums").replaceChildren(...["Length","Sum","Squares","Cubes"].map((label,i)=>{
        const box=document.createElement("div"),dt=document.createElement("dt"),dd=document.createElement("dd");
        dt.textContent=label;
        dd.textContent=sums[i];
        box.append(dt,dd);
        return box;
      }));
      const args=[0,1,3].map(i=>sums[i]%4);
      const {result,steps}=run(...args);
      if(!["odd","even"].includes(result))throw Error("Inconsistent moments");
      ui("Status").textContent="SK receives remainders only · GateFour "+args.join(" ")+" → "+result+" · "+steps+" S/K reductions";
      ui("Result").textContent="SK predicts an "+result+" count. Direct count: "+xs.filter(x=>x%4===0).length+".";
    }
    ui("Code").textContent="GateFour := "+check;
    row.onchange=show;
    show();
  })();

  (() => {
    const {run,five}=Symbolic.knownDegree(SK_NUMBERS);
    const ui=id=>el("kd"+id),cards=ui("Cards"),row=ui("Row");
    function reset(){
      const seen=[];
      cards.replaceChildren();
      function update(){
        const {result,steps}=run(seen);
        ui("Status").textContent=(seen.length?seen.join(" → "):"No cards read")+" · "+steps+" S/K reductions";
        ui("Result").textContent=result===null?"Both grids still fit. Choose another card.":
          result===4?"Four sevens · Prime exponents (7, 11, 11, 17)":"No sevens · Prime exponents (8, 8, 15, 15)";
        if(result!==null)for(const button of cards.children)button.disabled=true;
      }
      Array.from(row.value).forEach((v,i)=>{
        const b=document.createElement("button");
        b.type="button";
        b.textContent="?";
        b.setAttribute("aria-label","Card "+(i+1));
        b.onclick=()=>{
          b.textContent=v;
          b.className="kdRead";
          b.setAttribute("aria-label","Card "+(i+1)+": "+v);
          b.disabled=true;
          seen.push(Number(v));
          update();
        };
        cards.append(b);
      });
      update();
    }
    ui("Code").textContent="CheckFive := "+five;
    row.onchange=ui("Reset").onclick=reset;
    reset();
  })();

  (() => {
    const {run,repair}=Symbolic.lostGrid(SK_NUMBERS);
    const ui=id=>el("lostGrid"+id);
    function show(){
      const choice=ui("Six").value,six=choice==="6";
      const result=choice?run(six):null;
      ["Four","Five","Full"].forEach((key,i)=>ui(key).textContent=result?result.row[i]:"?");
      ui("Answer").textContent=result?
        "Prime exponents: "+(six?"6, 8, 19":"5, 13, 14")+" · "+result.steps.toLocaleString("en-US")+" S/K reductions":
        "Two possibilities remain: exponents (5, 13, 14) or (6, 8, 19).";
      ui("Why").textContent=!result?"Both grids have 1,260 divisors. After the loss, 1,259 remain.":
        six?"Put back one six-neighbour divisor. Six others move from five neighbours to six.":
        "Put back one five-neighbour divisor. Four others move from four to five neighbours and one moves from five to six.";
    }
    ui("Code").textContent="Repair := "+repair;
    ui("Six").onchange=show;
    show();
  })();

  (() => {
    const {run,plan}=Symbolic.rotationPaths(SK_NUMBERS);
    const ui=id=>el("rp"+id),size=ui("Size"),slider=ui("Step"),ring=ui("Ring");
    const six=[[],[0],[0,3],[0,2,4],[0,1,3,4],[0,1,2,3,4],[0,1,2,3,4,5]];
    let shift=0;
    function show(){
      const n=Number(size.value),k=Number(slider.value),info=n===6?null:run(n);
      const picked=info?info.order.slice(0,k):six[k];
      const choices=new Set(Array.from({length:n},(_,t)=>picked.map(x=>(x+t)%n).sort().join(",")));
      const selected=new Set(picked.map(x=>(x+shift)%n));
      ui("Count").textContent=k+" of "+n;
      ui("Result").textContent=choices.size+" distinct "+(choices.size===1?"set":"sets")+" · minimum";
      ui("Reason").textContent=info?
        "Moving the slider forward adds one position without losing any earlier choice.":
        "Try 2 then 3. No opposite pair fits inside an alternating triple. These separate minima cannot form one path.";
      ui("Order").textContent=info?
        "Plan "+info.p+" "+info.e+" → "+info.order.join(", ")+" · "+info.steps.toLocaleString("en-US")+" S/K reductions before rotation":
        "Six positions · individual examples only";
      ui("Code").textContent="Plan := "+plan;
      ring.replaceChildren();
      function draw(tag,attrs){
        const v=document.createElementNS("http://www.w3.org/2000/svg",tag);
        for(const [a,b] of Object.entries(attrs))v.setAttribute(a,b);
        ring.append(v);
        return v;
      }
      draw("circle",{cx:140,cy:140,r:114,fill:"none",stroke:"#d6d9ed","stroke-width":2});
      for(let i=0;i<n;i++){
        const a=2*Math.PI*i/n,x=140+114*Math.sin(a),y=140-114*Math.cos(a);
        draw("circle",{cx:x,cy:y,r:n>16?13:17,fill:selected.has(i)?"#5146c7":"#eef0fa"});
        draw("text",{x,y:y+5,"text-anchor":"middle",fill:selected.has(i)?"white":"#30385b","font-size":n>16?12:15}).textContent=i;
      }
      ring.setAttribute("aria-label","Selected positions: "+([...selected].join(", ")||"none"));
    }
    size.onchange=()=>{slider.max=size.value;slider.value=Math.floor(Number(size.value)/2);shift=0;show();};
    slider.oninput=show;
    ui("Rotate").onclick=()=>{shift=(shift+1)%Number(size.value);show();};
    show();
  })();

  (() => {
    const {run,shift,picks}=Symbolic.primeSymmetry(SK_NUMBERS);
    const primes=[2,3,5,7,11,13,17,19,23],ui=id=>el("sym"+id);
    const start=ui("Start"),prime=ui("Prime"),turns=ui("Turns");
    function show(){
      const i=Number(prime.value),n=Number(turns.value),{index,steps}=run(i,n);
      ui("Cycle").replaceChildren(...primes.slice(2).map((p,j)=>{
        const tile=document.createElement("span");
        tile.textContent=p;
        if(index===j+2)tile.className="currentPrime";
        return tile;
      }));
      ui("Count").textContent=n;
      ui("Answer").textContent=primes[i]+" → "+primes[index]+" · "+
        (index===i?"Same choice":"Different choice")+" · "+steps+" S/K reductions";
      ui("Explain").textContent=start.value==="9"?
        "1,152 = 2⁷ × 3² has used every 2 and 3. All seven legal moves change under one turn. The original choice returns after seven turns.":
        "Here the divisor itself stays fixed. Multiplying by 2 or 3 keeps the choice fixed under one turn. The central edge of the long chain must use 2.";
      ui("Code").textContent="Pick "+primes[i]+" := "+picks[i]+"\nTurn := "+shift;
    }
    function reset(){
      prime.replaceChildren();
      primes.forEach((p,i)=>{if(start.value==="11"||i>=2)prime.add(new Option(p,i));});
      turns.value=1;
      show();
    }
    start.onchange=reset;
    prime.onchange=turns.oninput=show;
    reset();
  })();

  (() => {
    const {run,label}=Symbolic.chainTickets(SK_NUMBERS);
    const ui=id=>el("ticket"+id),size=ui("N"),slider=ui("Order");
    for(let h=1;h<=3;h++)size.add(new Option((2*15**(2*h)).toLocaleString("en-US"),h));
    function show(){
      const {order,rows,steps,size:count}=run(Number(size.value),Number(slider.value));
      slider.max=count;
      ui("Index").textContent=slider.value+" of "+count;
      ui("Word").textContent=order.join("   ");
      ui("Rows").replaceChildren();
      rows.forEach((chain,i)=>{
        const row=document.createElement("div"),level=document.createElement("strong");
        level.textContent=Math.ceil(i/2);
        row.append(level,chain.map(d=>d.toLocaleString("en-US")).join(" → "));
        ui("Rows").append(row);
      });
      ui("Info").textContent=rows.length+" chains · Each label on the left gives the starting level. "+steps.toLocaleString("en-US")+" S/K reductions.";
    }
    size.onchange=()=>{slider.value=1;show();};
    slider.oninput=show;
    ui("Code").textContent="Label := "+label;
    show();
  })();

  (() => {
    const {run,rank}=Symbolic.mirrorChains(SK_NUMBERS);
    const ui=id=>el("mchain"+id),size=ui("N"),divisor=ui("D");
    let grid;
    for(let h=1;h<=3;h++)size.add(new Option((2*15**(2*h)).toLocaleString("en-US"),h));
    function show(){
      const {n,rows,groups}=grid,d=Number(divisor.value);
      const {key,steps}=rows.find(r=>r.d===d);
      const fmt=v=>v.toLocaleString("en-US");
      ui("Summary").textContent=fmt(n)+" / "+fmt(d)+" = "+fmt(n/d)+(key?" · paired chains":" · one self-paired chain");
      const lines=ui("Lines");
      lines.replaceChildren();
      for(const k of key?[key,-key]:[0]){
        const line=document.createElement("div");
        groups.get(k).forEach(({d:v},i)=>{
          const item=document.createElement("span");
          item.textContent=fmt(v);
          if(v===d)item.className="chosen";
          else if(v===n/d)item.className="partner";
          if(i)line.append(" → ");
          line.append(item);
        });
        lines.append(line);
      }
      ui("Steps").textContent=rows.length+" divisors in "+groups.size+" chains. This chain starts on level "+Math.abs(key)+". SK used "+fmt(steps)+" reductions for "+fmt(d)+".";
    }
    function choose(){
      grid=run(Number(size.value));
      divisor.replaceChildren();
      grid.rows.forEach(({d})=>divisor.add(new Option(d.toLocaleString("en-US"),d)));
      divisor.value="9";
      show();
    }
    size.onchange=choose;
    divisor.onchange=show;
    ui("Code").textContent="StartLevel := "+rank;
    choose();
  })();

  (() => {
    const {run,cases,mirror}=Symbolic.seamCounts(SK_NUMBERS);
    const ui=id=>el("seam"+id),select=ui("Case"),slider=ui("Index");
    let record,peak;
    cases.forEach(({side,j,p,slack},i)=>select.add(new Option(
      side+" · "+p.toLocaleString("en-US")+" · "+(slack?"extra overlap":"greedy"),i)));
    function show(){
      const i=Number(slider.value),{p,row,counts}=record,j=row.length-1-i;
      ui("Target").textContent=(p+i).toLocaleString("en-US");
      for(const [key,value] of [["Take",row[i]],["Skip",row[j]],["Total",counts[i]]]){
        ui(key).textContent=value;
        ui(key+"Bar").style.width=(100*value/peak)+"%";
      }
      ui("Explain").textContent="Take the new prime and make "+i+" with old cards. Skip it and leave out old cards totaling "+j+".";
    }
    function change(){
      record=run(Number(select.value));
      const {counts,before,j,cost}=record;
      peak=Math.max(...counts);
      slider.max=counts.length-1;
      slider.value=counts.indexOf(peak);
      ui("Summary").textContent="Round "+j+" · "+counts.length+" overlap positions · record "+before+" → "+Math.max(before,peak)+" · "+cost.toLocaleString("en-US")+" S/K reductions";
      show();
    }
    ui("Code").textContent="Mirror := "+mirror;
    select.value="2";
    select.onchange=change;
    slider.oninput=show;
    change();
  })();

  (() => {
    const {run,sides,extend}=Symbolic.thinPalettes(SK_NUMBERS);
    const n=el("thinPalN"),hands=el("thinPalHands");
    function show(){
      const target=Number(n.value),result=run(target);
      el("thinPalValue").textContent=target;
      hands.replaceChildren();
      result.forEach(({cards},i)=>{
        const box=document.createElement("div"),sum=document.createElement("strong");
        sum.textContent=(i?"B":"A")+" · "+cards.join(" + ")+" = "+target;
        box.append(sum);
        for(const p of sides[i].base.concat(sides[i].tail)){
          const item=document.createElement("span");
          item.textContent=p;
          if(cards.includes(p))item.className="thinPalUsed";
          box.append(item);
        }
        hands.append(box);
      });
      el("thinPalSteps").textContent=result.map(r=>r.steps.toLocaleString("en-US")).join(" and ")+" S/K reductions. Highlighted primes appear in the sums.";
    }
    el("thinPalCode").textContent="Extend := "+extend;
    n.oninput=show;
    show();
  })();

  (() => {
    const {run,targets,both}=Symbolic.twoPalettes(SK_NUMBERS);
    const boxes=targets.map(t=>{
      const label=document.createElement("label"),box=document.createElement("input");
      box.type="checkbox";
      box.checked=true;
      label.append(box," "+t);
      el("palInputs").append(label);
      return box;
    });
    function show(){
      const mask=boxes.reduce((m,b,i)=>b.checked?m|(1<<i):m,0);
      boxes.forEach(b=>b.disabled=b.checked&&(mask&(mask-1))===0);
      const {split,steps}=run(mask),area=el("palWitness");
      el("palResult").textContent=split?"One split works":"No shared split";
      area.replaceChildren();
      if(split)split.forEach((xs,j)=>{
        const sums=new Map([[0,[]]]);
        for(const p of xs)for(const [n,used] of [...sums]){
          if(!sums.has(n+p))sums.set(n+p,[...used,p]);
        }
        const group=document.createElement("div"),name=document.createElement("strong");
        name.textContent=(j?"B":"A")+" · "+xs.join(", ");
        group.append(name);
        targets.forEach((t,i)=>{
          if(mask>>i&1){
            const row=document.createElement("div");
            row.textContent=t+" = "+sums.get(t).join(" + ");
            group.append(row);
          }
        });
        area.append(group);
      });
      el("palCost").textContent=steps.toLocaleString("en-US")+" S/K reductions. "+
        (split?"The groups stay fixed across the selected totals.":"Every three of these four totals admit a shared split.");
    }
    boxes.forEach(b=>b.onchange=show);
    el("palCode").textContent="Both := "+both;
    show();
  })();

  (() => {
    const {run,cases,scan}=Symbolic.uniqueSums(SK_NUMBERS);
    const ui=id=>el("uqsum"+id),size=ui("Size"),pos=ui("Pos"),add=ui("Add");
    cases.forEach((c,i)=>size.add(new Option(i+1,i+1)));
    function show(){
      const r=run(Number(size.value),Number(pos.value)-1,add.checked);
      ui("Count").textContent=pos.value+" of "+r.length;
      ui("List").textContent=r.primes.join(", ");
      const sums=[];
      if(r.kind==="unique")sums.push(r.pair.join(" + "));
      else r.primes.forEach((x,j)=>r.primes.slice(j).forEach(y=>{
        if(x+y===r.target)sums.push(x+" + "+y);
      }));
      ui("Answer").textContent=(r.kind==="unique"?"Unique":r.kind==="many"?"Collision":"Missing")+" · "+[r.target,...sums].join(" = ");
      ui("Steps").textContent=r.steps.toLocaleString("en-US")+" S/K reductions. "+(size.value==="8"?"Toggle 179 at stop 5.":"This is a longest progression for this set size.");
    }
    function choose(){
      pos.max=cases[Number(size.value)-1][0];
      pos.value=size.value==="8"?5:1;
      pos.disabled=size.value==="1";
      add.checked=false;
      add.disabled=size.value!=="8";
      show();
    }
    ui("Code").textContent="Scan := "+scan;
    size.onchange=choose;
    pos.oninput=add.onchange=show;
    size.value="8";
    choose();
  })();

  (() => {
    const {run,find,prune,proof}=Symbolic.primeCoins(SK_NUMBERS);
    const ui=id=>el("pcash"+id);
    function draw(){
      const {p,f,core,targets,steps,extra,bags}=run(Number(ui("Index").value),Number(ui("Cost").value));
      ui("Core").textContent="Last gap · "+f+". Required coins · "+core.join(", ")+".";
      ui("Answer").textContent=extra?"SK adds "+extra.join(", ")+" · "+(core.length+extra.length)+" denominations in all.":"No selection fits. Increase the allowance.";
      ui("Check").hidden=!extra;
      const guided=run(Number(ui("Index").value),Number(ui("Cost").value),true);
      ui("Steps").textContent="S/K reductions for "+targets.length+" totals · Plain "+steps.toLocaleString("en-US")+" · With pruning "+guided.steps.toLocaleString("en-US");
      ui("Rule").textContent="Make every amount from "+(f+1)+" to "+(f+p)+". Adding "+p+" repeatedly then covers every larger amount. Removing coins cannot fill the gap at "+f+".";
      if(!extra)return;
      const slider=ui("Amount");
      slider.min=f+1;
      slider.max=f+p;
      slider.value=targets[0];
      function show(){
        ui("Value").textContent=slider.value;
        ui("Bag").textContent=slider.value+" = "+bags[Number(slider.value)].join(" + ");
      }
      slider.oninput=show;
      show();
    }
    ui("Code").textContent="Find := "+find+"\nPrune := "+prune;
    ui("Index").onchange=ui("Cost").onchange=draw;
    draw();
    const {rows,triples}=proof();
    const slider=ui("Triple");
    slider.max=triples.length;
    function selectTriple(){
      const coins=triples[Number(slider.value)-1];
      ui("Chosen").textContent=coins.join(", ");
      ui("Objections").replaceChildren(...rows.map(({target,missing})=>{
        const line=document.createElement("li");
        const refuted=missing.every(q=>!coins.includes(q));
        line.classList.toggle("refuted",refuted);
        line.textContent=target+" needs one of "+missing.join(", ")+(refuted?" · None selected":"");
        return line;
      }));
    }
    slider.oninput=selectTriple;
    selectTriple();
  })();

  (() => {
    const {run,width,limit,build}=Symbolic.threeReciprocals(SK_NUMBERS);
    const ui=id=>el("recip"+id),band=ui("Band"),size=ui("Size");
    for(let m=4;m<=12;m++)band.add(new Option(limit(m-1)+" < p ≤ "+limit(m),String(m)));
    function draw(){
      const m=Number(band.value),j=Number(size.value);
      const {a,b,p,x,y,z,prime,steps}=run(m,j);
      ui("Rule").textContent="Lower bound · "+m+"p. At "+b+"p the only candidate is "+limit(m)+" − "+4*j*(j+1)+" = "+p+".";
      ui("Sum").textContent="4/"+p+" = 1/"+x+" + 1/"+y+" + 1/"+z;
      ui("Result").textContent=prime?p+" is prime. This is its unique solution with the smallest possible largest denominator.":p+" is composite. The identity holds, but no prime in this band reaches this size.";
      ui("Calc").textContent="With a = "+a+" and b = "+b+", the term returns 4ab − a − b = "+p+" and ab = "+x+" in "+steps+" S/K reductions.";
    }
    function change(){
      const m=Number(band.value);
      size.replaceChildren();
      for(let j=0;j<=width(m);j++)size.add(new Option((m+j)+"p",String(j)));
      draw();
    }
    ui("Code").textContent="Build := "+build;
    band.onchange=change;
    size.onchange=draw;
    band.value="6";
    change();
    size.value="1";
    draw();
  })();

  (() => {
    const {run,block}=Symbolic.sieveCutoff(SK_NUMBERS);
    const ui=id=>el("gap"+id);
    function draw(){
      const args=[Number(ui("Job").value),Number(ui("Time").value),ui("Query").value];
      const a=run(...args,false),b=run(...args,true);
      const live=a.now&&!a.before;
      ui("Event").textContent="Prime "+a.p+" · "+(a.before?"Finished earlier":a.now?"First finish":"Still running at this step");
      ui("Marks").textContent="Added marks · "+(a.xs.join(", ")||"none");
      for(const [id,label,r] of [["Fixed","Assigned gaps",a],["Moving","Last gaps",b]]){
        const line=ui(id);
        const title=document.createElement("strong");
        title.textContent=label+" · "+(r.blocked?"Full":"Open");
        line.replaceChildren(title,document.createElement("br"),
          live?r.holes.join(", "):"1 through "+(a.p-1));
        line.classList.toggle("covered",r.blocked);
      }
      ui("Steps").textContent=(a.steps+b.steps)+" S/K reductions across the two local checks.";
    }
    ui("Code").textContent="Block := "+block;
    for(const id of ["Job","Time","Query"])ui(id).onchange=draw;
    draw();
  })();

  (() => {
    const {run,raw}=Symbolic.sieveLimit(SK_NUMBERS);
    const ui=id=>el("lim"+id);
    function draw(){
      const {rows,witness,period,d,steps}=run(Number(ui("Depth").value),Number(ui("Op").value));
      ui("Size").textContent=rows.length;
      ui("Rows").replaceChildren(...rows.map(({p,value})=>{
        const cell=document.createElement("span");
        cell.textContent="mod "+p+" → "+value;
        return cell;
      }));
      ui("Match").textContent="One match · "+witness+" modulo "+period;
      ui("Cost").textContent=steps+" S/K reductions. Compare E with E × E, then try E × F.";
      ui("Half").textContent="Both 0 and "+period+" leave remainder 0 at every prime shown. Their halves are 0 and "+d+". One is even and the other is odd.";
    }
    ui("Code").textContent=["e","f","add","mul"].map(k=>k.toUpperCase()+" := "+raw[k]).join("\n");
    ui("Depth").oninput=ui("Op").onchange=draw;
    draw();
  })();

  (() => {
    const {run,search,mods}=Symbolic.tupleExtensions(SK_NUMBERS);
    const ui=id=>el("ext"+id);
    function draw(){
      const {a,b,p,count,holes,added,steps}=run(Number(ui("Case").value),ui("Swap").checked);
      const slider=ui("Stage");
      slider.max=count;
      slider.value=count;
      ui("Goal").textContent="Minimum · "+count+" new position"+(count===1?"":"s")+" · Compare remainders modulo "+p;
      ui("Steps").textContent=steps.toLocaleString("en-US")+" S/K reductions. Try moving the slider back one step.";
      ui("Holes").textContent="SK chose the prime "+p+" and the missing remainders "+holes.join(", ")+".";
      function frame(){
        const kept=added.slice(0,Number(slider.value));
        ui("Count").textContent=kept.length+" of "+count;
        ui("Add").textContent=kept.length?"Add to both · "+kept.join(", "):"No additions yet";
        for(const [key,row] of [["First",a],["Second",b]]){
          const used=mods([...row,...kept],p),failed=used.size===p;
          const free=Array.from({length:p},(_,i)=>i).filter(x=>!used.has(x));
          ui(key).textContent="{"+row.join(", ")+"} · "+(failed?"Blocked · all remainders covered":"Still admissible · missing "+free.join(", "));
          ui(key).classList.toggle("blocked",failed);
        }
      }
      slider.oninput=frame;
      frame();
    }
    ui("Case").onchange=ui("Swap").onchange=draw;
    ui("Code").textContent="Search := "+search;
    draw();
  })();

  (() => {
    const {run,cases,fork}=Symbolic.nestedTuples(SK_NUMBERS);
    const ui=id=>el("grow"+id);
    cases.forEach(({xs},i)=>ui("Case").add(new Option(xs.length+" points"+([" · A"," · B",""," · A"," · B"][i]),i)));
    ui("Case").value="3";
    function draw(){
      const {xs,order,steps,excess}=run(Number(ui("Case").value),Number(ui("Slack").value));
      const slider=ui("Step");
      slider.max=xs.length;
      slider.value=xs.length-1;
      ui("Controls").hidden=!order;
      ui("Answer").classList.toggle("pass",!!order);
      ui("Answer").textContent=order?"Add in order · "+order.join(" → "):
        "No order fits. Try allowing 2 extra units of span.";
      ui("Cost").textContent=steps.toLocaleString("en-US")+" S/K reductions for this final pattern.";
      function frame(){
        const count=Number(slider.value),seen=order?order.slice(0,count):xs;
        ui("Count").textContent=count;
        ui("Line").replaceChildren();
        for(let i=0;i<=xs[xs.length-1];i+=2){
          const mark=document.createElement("span");
          mark.textContent=i;
          if(xs.includes(i))mark.className=seen.includes(i)?"placed":"later";
          ui("Line").append(mark);
        }
        const span=Math.max(...seen)-Math.min(...seen);
        ui("Span").textContent=order?"Span "+span+" · Minimum "+(span-excess[count-1])+" · Extra "+excess[count-1]:
          "Final span "+span+". Every six-point subset spans at least "+Math.min(xs[6]-xs[1],xs[5]-xs[0])+" units. Six points can fit in 16.";
      }
      slider.oninput=frame;
      frame();
    }
    ui("Case").onchange=ui("Slack").onchange=draw;
    ui("Code").textContent="Fork := "+fork;
    draw();
  })();

  (() => {
    const {run,cases}=Symbolic.sieveStates(SK_NUMBERS);
    const ui=id=>el("wheel"+id);
    cases.forEach(({offsets},i)=>ui("Case").add(new Option(offsets.map(x=>x?"n + "+x:"n").join(", "),i)));
    ui("Case").value="1";
    function draw(){
      const n=Number(ui("N").value),low=ui("Order").value==="1";
      const {bits,trace,pass,values,steps,phases,op,counts}=run(Number(ui("Case").value),n,low);
      ui("Value").textContent=n;
      for(const [i,id] of ["High","Low"].entries()){
        ui(id).textContent=counts[i]+" states";
        ui(id).parentElement.classList.toggle("active",i===Number(low));
      }
      ui("Why").textContent=phases===1?
        "Doubling the offsets modulo 7 gives a shifted copy of the same pattern. One family of seven shifts plus two states suffices.":
        "Repeated doubling modulo 7 gives three different patterns up to shifts. The low-bit reader needs 3 × 7 + 2 states.";
      ui("Answer").textContent=values.join(", ")+" · "+(pass?"All pass":"Rejected by the sieve");
      ui("Answer").classList.toggle("pass",pass);
      ui("Read").textContent="Digits in reading order · "+bits+" · "+steps+" S/K reductions";
      ui("Trace").textContent="State path · "+trace.join(" → ");
      ui("Code").textContent="Run := "+op;
    }
    ui("Case").onchange=ui("Order").onchange=ui("N").oninput=draw;
    draw();
  })();

  (() => {
    const {run,link}=Symbolic.primeLinks(SK_NUMBERS);
    const ui=id=>el("link"+id);
    function draw(){
      const k=Number(ui("Rank").value),next=ui("Next").value==="1";
      const {ok,p,q,threshold,steps,previous}=run(k,next);
      const inside=previous.filter(n=>8*n>7*q);
      ui("Claim").textContent="Every y > "+threshold+" guarantees at least "+k+(k===1?" prime.":" primes.");
      ui("Result").classList.toggle("enough",ok);
      ui("Count").textContent=(ok?"Enough":"One short")+" · "+inside.length+" in ("+7*q/8+", "+q+")";
      ui("Primes").textContent=inside.length?"Inside · "+inside.join(", "):"No primes inside.";
      ui("Check").textContent="SK checks 8 × "+p+" > 7 × "+q+". The prime "+p+(ok?" is inside.":" falls outside.");
      ui("Cost").textContent=steps.toLocaleString("en-US")+" S/K reductions. The endpoint "+q+" is excluded.";
    }
    ui("Rank").onchange=ui("Next").onchange=draw;
    ui("Code").textContent="Link := "+link;
    draw();
  })();

  (() => {
    const {run,solver}=Symbolic.dualGoals(SK_NUMBERS);
    const ui=id=>el("dual"+id),choice=ui("Coefficient"),extra=ui("Extra");
    function draw(){
      const k=Number(choice.value),result=run(k,extra.checked);
      ui("Goal").textContent="420p ≤ 360X + 1260Y + 112B + "+k+"D";
      ui("Six").hidden=!extra.checked;
      const proof=result.kind==="proof";
      ui("Answer").classList.toggle("proof",proof);
      ui("Kind").textContent=proof?"Proof found":"Counterexample found";
      if(proof){
        ui("Values").textContent="Multipliers · "+result.weights.join(", ");
        ui("Why").textContent="Multiply the premises in order and add. The intermediate terms cancel and every coefficient matches.";
      }else{
        ui("Values").textContent=["p","t","v","w","z","X","Y","B","D"].map((name,i)=>name+" = "+result.point[i]).join(", ");
        ui("Why").textContent="All premises hold. The left side exceeds the right by "+result.deficit.toLocaleString("en-US")+".";
      }
      ui("Steps").textContent=result.steps.toLocaleString("en-US")+" S/K reductions. The result was checked against the original inequalities.";
    }
    ui("Code").textContent="Solver := "+solver;
    choice.onchange=extra.onchange=draw;
    draw();
  })();

  (() => {
    const {code,test,search}=Symbolic.linearCheck(SK_NUMBERS);
    const ui=id=>el("linear"+id),choice=ui("Case");
    function draw(){
      const kind=choice.value,short=kind==="short";
      const weights=short?[390,390,32,55,13]:[420,420,35,60,14];
      const rows=["p ≤ t + v − w + z","t ≤ X + 2Y","12v ≤ 2B + 5D",
        kind==="reverse"?"7w ≤ X − 7Y":"7w ≥ X − 7Y","30z ≤ 3B + 10D"];
      ui("Lines").replaceChildren(...rows.map((line,i)=>{
        const row=document.createElement("div"),name=document.createElement("strong");
        name.textContent=weights[i]+" ×";
        row.append(name,document.createTextNode(line));
        return row;
      }));
      ui("Goal").textContent="Goal · 420p ≤ 360X + 1260Y + 112B + "+(kind==="typo"?105:315)+"D";
      const {value,steps}=test(kind);
      const reason={typo:"The D terms add to 315.",reverse:"The w terms now add instead of canceling.",short:"The p coefficient is 390. The intermediate terms also fail to cancel."};
      ui("Decision").textContent=(value?"Verified. Every column balances.":"Rejected. "+reason[kind])+
        " SK used "+steps.toLocaleString("en-US")+" reductions.";
    }
    function find(h){
      const {values,steps}=search(h);
      const [a,b,c,d]=values;
      ui("Result").textContent=(values.length?"The two ratios are "+a+"/"+b+" and "+c+"/"+d+
        ". They reduce to 90/77 and 12. The second gives an error coefficient of 5 × 12 = 60.":
        "No match through "+(30*h)+". A longer search may succeed.")+
        " SK used "+steps.toLocaleString("en-US")+" reductions.";
    }
    ui("Less").onclick=()=>find(13);
    ui("More").onclick=()=>find(14);
    ui("Code").textContent="Check := "+code.check+"\nSolve := "+code.solve;
    choice.onchange=draw;
    draw();
  })();

  (() => {
    const {run,code}=Symbolic.primeCover(SK_NUMBERS);
    const ui=id=>el("cover"+id),choice=ui("Family");
    let view,chosen;
    function draw(message=""){
      const score=view.score([...chosen]);
      for(const btn of ui("Gaps").children)btn.setAttribute("aria-pressed",String(chosen.has(Number(btn.value))));
      ui("Result").textContent="Margin "+score.value.toFixed(6)+" · "+
        (score.positive?"Positive. A linear term survives for large inputs.":"Too low to guarantee a prime with this estimate.");
      ui("Cost").textContent=message;
      ui("Exact").textContent="Exact margin: "+score.fraction;
    }
    function reset(){
      view=run(Number(choice.value));
      chosen=new Set();
      ui("Legend").textContent="Select ranges to leave out. Of "+view.total+" gaps in a period, "+
        view.gaps.length+" remain after a width bound. The labels include both endpoints.";
      ui("Gaps").replaceChildren(...view.gaps.map(([b,w])=>{
        const btn=document.createElement("button");
        btn.type="button";
        btn.value=b;
        btn.textContent=b+"–"+(b+w-1);
        btn.onclick=()=>{if(chosen.has(b))chosen.delete(b);else chosen.add(b);draw();};
        return btn;
      }));
      draw();
    }
    ui("Run").onclick=()=>{
      const {selected,steps}=view.solve();
      chosen=new Set(selected);
      draw("SK selected "+chosen.size+" gaps in "+steps.toLocaleString("en-US")+" reductions.");
    };
    ui("Clear").onclick=()=>{chosen.clear();draw();};
    ui("Code").textContent="Plan := "+code.plan;
    choice.onchange=reset;
    reset();
  })();

  (() => {
    const {run}=Symbolic.primeFilter(SK_NUMBERS);
    const ui=id=>el("filter"+id),family=ui("Family"),period=ui("Period"),slider=ui("Row");
    let view;
    function draw(){
      const row=view.rows[Number(slider.value)-Number(slider.min)];
      ui("Now").textContent=row.j;
      ui("Readout").textContent="Row "+row.j+" · "+row.left+" − "+row.right+" = "+(row.left-row.right)+". "+
        (row.hit?"This row contributes positively.":"This row can be dropped from an upper bound.");
      for(const cell of ui("Track").children)cell.classList.toggle("now",Number(cell.dataset.row)===row.j);
    }
    function reset(){
      const d=Number(family.value);
      view=run(Number(period.value),d);
      const [a,b,e]=view.edges;
      ui("Legend").textContent="Green · target row "+(d-1)+". Orange · positive rows "+a+"–"+(b-1)+
        ". The next positive row is "+e+".";
      ui("Track").replaceChildren(...view.rows.map(({j,hit})=>{
        const cell=document.createElement("span");
        cell.dataset.row=j;
        cell.className=j===d-1?"target":hit?"extra":"";
        return cell;
      }));
      slider.min=d-1;
      slider.max=e;
      slider.value=a;
      ui("Result").textContent="Margin "+view.margin+". "+(view.positive?
        "Enough for the proof, together with a finite check for small inputs.":
        "This estimate is too weak to guarantee a prime.");
      ui("Code").textContent="Edge := "+view.edge;
      ui("Cost").textContent="";
      draw();
    }
    ui("Run").onclick=()=>{
      const steps=view.replay();
      ui("Cost").textContent="SK returns "+view.edges.join(", ")+" in "+
        steps.reduce((a,b)=>a+b,0).toLocaleString("en-US")+" reductions across three searches.";
    };
    family.onchange=period.onchange=reset;
    slider.oninput=draw;
    reset();
  })();

  (() => {
    const {run,terms}=Symbolic.intervalCarries(SK_NUMBERS);
    const ui=id=>el("interval"+id),choice=ui("Family");
    const interval=d=>"("+ (d===2?"n":(d-1)+"n")+", "+d+"n]";
    function reset(){
      const d=Number(choice.value),{first,steps,at}=run(d);
      const primes=[];
      for(let n=10*(d-1)+1;n<=10*d;n++){
        let p=2;
        while(p*p<=n&&n%p)p++;
        if(p*p>n)primes.push(n);
      }
      ui("Sample").textContent="At n = 10 the primes in ("+10*(d-1)+", "+10*d+"] are "+primes.join(", ")+".";
      const group=ui("Rows");
      function select(btn,row){
        for(const b of group.children)b.setAttribute("aria-pressed",String(b===btn));
        const {j,a,r,scales}=row;
        ui("Readout").textContent="Row "+j+" · "+(!r?"No contribution here.":
          scales.length?"Covered by "+scales.map(m=>"the 1/"+m+" copy").join(" and ")+".":"Neither copy covers this row.");
        ui("Rule").textContent=j+" = "+d+" × "+a+" + "+r+". "+
          (r?[2,3].map(m=>"Modulo "+m+", compare "+j%m+" with "+a%m+".").join(" "):"Skip this row.");
      }
      group.replaceChildren();
      for(let j=2;j<=first;j++){
        const row=at(j),btn=document.createElement("button");
        btn.type="button";
        btn.textContent=j;
        btn.className=row.decision?"uncovered":row.r?"covered":"empty";
        btn.setAttribute("aria-label","Row "+j+", "+btn.className);
        btn.onclick=()=>select(btn,row);
        group.append(btn);
        if(j===first)select(btn,row);
      }
      ui("Result").textContent="SK finds the first uncovered row at "+first+" in "+steps.toLocaleString("en-US")+
        " reductions. "+(d===6?"The estimate stops too early. This leaves the prime question open for this method.":
        "That leaves a small enough remainder to prove the interval contains a prime for every n ≥ 3, with a finite check for small n.");
    }
    choice.replaceChildren(...[5,2,3,4,6].map(d=>new Option(interval(d),d)));
    choice.onchange=reset;
    ui("Code").textContent="Limit := "+terms.limit+"\nOpen := "+terms.open;
    reset();
  })();

  (() => {
    const {run,cases,drop}=Symbolic.clockChains(SK_NUMBERS);
    const ui=id=>el("chain"+id),choice=ui("Case"),part=ui("Part");
    function draw(){
      const id=Number(choice.value),{es}=cases[id];
      const [i,j]=part.value.split("-").map(Number);
      const {m,k,counts,lo,hi,at}=run(id,i,j);
      ui("Rule").textContent="Skip these positions in turn, counting from 1 each time: "+
        es.slice(i,j).map((e,r)=>(e+1)+" of "+(m-r)).join(" → ")+".";
      function row(name,values){
        const line=document.createElement("div"),title=document.createElement("strong");
        title.textContent=name;
        line.append(title);
        values.forEach((v,n)=>{
          const cell=document.createElement("span");
          cell.textContent=v;
          if(n&&counts[n]>counts[n-1])cell.classList.add("pulse");
          line.append(cell);
        });
        return line;
      }
      ui("Strip").replaceChildren(row("Input",counts.map((_,n)=>n)),row("Total",counts));
      ui("Decision").textContent=lo<=hi?
        "One clock fits. Use floor(("+k+"n + "+lo+") / "+m+").":
        "No phase fits. It would need to be at least "+lo+" and at most "+hi+".";
      const n=counts.indexOf(1),result=at(n);
      ui("Cost").textContent="Green columns mark ticks. The chain in SK reaches its first tick at input "+
        n+" ("+result.steps.toLocaleString("en-US")+" reductions at this input).";
      const error=counts.map((y,x)=>m*y-k*x);
      ui("Bounds").textContent="Input "+error.indexOf(lo)+" requires h ≥ "+lo+
        ". Input "+error.indexOf(hi-m+1)+" requires h ≤ "+hi+".";
    }
    function reset(){
      const len=cases[Number(choice.value)].es.length;
      const options=[];
      for(let r=len;r>=2;r--)for(let i=0;i+r<=len;i++)
        options.push(new Option((r===len?"All · ":"")+(i+1)+"–"+(i+r),i+"-"+(i+r)));
      part.replaceChildren(...options);
      draw();
    }
    choice.replaceChildren(...cases.map(({p,b},i)=>new Option(p+" → "+b,i)));
    choice.onchange=reset;
    part.onchange=draw;
    ui("Code").textContent="Drop m e = Rate (Pred m) m e\nDrop := "+drop;
    reset();
  })();

  (() => {
    const {run,cases,terms}=Symbolic.primeClocks(SK_NUMBERS);
    const ui=id=>el("clockFuse"+id),choice=ui("Case"),slider=ui("Step");
    let view;
    function draw(){
      const n=Number(slider.value),{table,p,at,total,mismatch}=view;
      const {two,result}=at(n);
      ui("Now").textContent=n;
      function strip(label,key){
        const line=document.createElement("div"),name=document.createElement("strong");
        name.textContent=label+" · "+table[n][key];
        const track=document.createElement("span");
        track.setAttribute("aria-hidden","true");
        for(let i=1;i<=p;i++){
          const tick=document.createElement("i");
          if(table[i][key]!==table[i-1][key])tick.classList.add("pulse");
          if(i===n)tick.classList.add("now");
          if(key!=="first"&&table[i].two!==table[i].one)tick.classList.add("apart");
          track.append(tick);
        }
        line.append(name,track);
        return line;
      }
      ui("Rows").replaceChildren(strip("First","first"),strip("Two clocks","two"),strip("One clock","one"));
      ui("Decision").textContent=(total?"Use one clock. The totals agree at every step.":
        "Keep both clocks. The first mismatch is at step "+mismatch+".")+" SK returns "+result.value+".";
      ui("Cost").textContent="S/K steps at this input · original "+two.steps.toLocaleString("en-US")+
        " · with test "+result.steps.toLocaleString("en-US")+".";
    }
    function reset(){
      view=run(Number(choice.value));
      const {p,d,b,total,mismatch}=view;
      slider.max=p;
      slider.value=mismatch<0?p-1:mismatch;
      ui("Rule").textContent="Compare floor(("+b+" × floor("+d+"n / "+p+") + "+(b-1)+") / "+d+
        ") with floor(("+b+"n + "+(b-1)+") / "+p+"). Green marks show ticks. Orange marks a mismatch.";
      ui("Math").textContent="The number of valid phase pairs is "+total+". "+
        ((p-d)%b?"The difference p − d is not divisible by b.":
          "Here c = (p − d) / b = "+((p-d)/b)+". Count returns max(0, d − (b − 1)c).");
      draw();
    }
    choice.replaceChildren(...cases.map((xs,i)=>new Option(xs.join(" → "),i)));
    choice.onchange=reset;
    slider.oninput=draw;
    ui("Code").textContent=["Rate","Count","Chain","Compile"].map(key=>key+" := "+terms[key.toLowerCase()]).join("\n");
    reset();
  })();

  (() => {
    const {run,terms}=Symbolic.adaptiveCarries(SK_NUMBERS);
    const ui=id=>el("carryTree"+id);
    const prime=ui("Prime"),hidden=ui("Start");
    let path,at=0;
    function draw(){
      const {k,r,sizes,next}=path.steps[at],p=Number(prime.value);
      ui("Question").textContent="Question "+(at+1)+" · Add "+k+" to the hidden number in base "+p+".";
      ui("Forks").replaceChildren(...sizes.map((count,i)=>{
        const cell=document.createElement("div");
        const title=document.createElement("strong"),size=document.createElement("span"),action=document.createElement("span");
        title.textContent=i+(i===1?" carry":" carries");
        size.textContent=count+(count===1?" start":" starts");
        action.textContent=!count?"Impossible":count===1?"Solved":"Next +"+next[i];
        if(i===r)cell.className="taken";
        cell.append(title,size,action);
        return cell;
      }));
      ui("Prev").disabled=at===0;
      ui("Next").disabled=at===path.steps.length-1;
      ui("Answer").textContent="Answer = "+r+". "+(sizes[r]===1?"SK recovers "+path.result+".":sizes[r]+" starts remain. Ask about length "+next[r]+" next.");
      ui("Count").textContent="Worst case for all "+p**3+" starts · "+({2:3,3:4,5:7})[p]+" fixed questions or "+({2:2,3:3,5:5})[p]+" adaptive questions.";
    }
    function start(){
      path=run(Number(prime.value),Number(hidden.value));
      at=0;
      draw();
    }
    function reset(){
      const p=Number(prime.value);
      hidden.replaceChildren(...Array.from({length:p**3},(_,i)=>new Option(i,i)));
      hidden.value=String(Math.floor(p**3/2));
      start();
    }
    prime.onchange=reset;
    hidden.onchange=start;
    ui("Prev").onclick=()=>{if(at>0){at--;draw();}};
    ui("Next").onclick=()=>{if(at+1<path.steps.length){at++;draw();}};
    ui("Code").textContent=["Turn","First","Query","Node","Oracle"].map(key=>key+" := "+terms[key.toLowerCase()]).join("\n");
    reset();
  })();

  (() => {
    const {run,terms}=Symbolic.carryQueries(SK_NUMBERS);
    const base=el("cqBase"),hidden=el("cqNumber"),cut=el("cqCut");
    function draw(){
      const p=Number(base.value),h=Number(cut.value);
      const {lengths,raw,adjusted,u,v,result}=run(p,h,Number(hidden.value));
      el("cqDesign").textContent="Start with multiples of "+(p-1)+". Add 1 to each length after the first "+h+". "+
        (h===0?"For this cut only, add 1 to the first answer before decoding.":"");
      function row(label,values,mark){
        const line=document.createElement("div"),title=document.createElement("strong");
        title.textContent=label;
        line.style.gridTemplateColumns="5rem repeat("+p+", minmax(0,1fr))";
        line.append(title);
        values.forEach(x=>{
          const cell=document.createElement("span");
          cell.textContent=x;
          if(mark&&x!==1)cell.className="cqBlock";
          line.append(cell);
        });
        return line;
      }
      const rows=[row("Length",lengths,false),row("Carries",raw,h!==0)];
      if(h===0)rows.push(row("Adjusted",adjusted,true));
      el("cqRows").replaceChildren(...rows);
      const zeros=adjusted[u]===0,a=zeros?v:p-1-u,c=zeros?u:p-v,b=c-Number(c>h);
      el("cqResult").textContent="The block of "+adjusted[u]+"s has "+u+" leading and "+v+
        " trailing ones. Recovered number = "+a+" × "+p+" + "+b+" = "+result+".";
      el("cqMath").textContent=(zeros?"For a block of zeros, the high digit is the trailing count. The leading count gives c.":
        "For a block of twos, subtract the leading count from p − 1 for the high digit. Subtract the trailing count from p for c.")+
        " Here c = "+c+". To get the low digit, subtract 1 if c exceeds the cut.";
    }
    function reset(){
      const p=Number(base.value),options=n=>Array.from({length:n},(_,i)=>new Option(i,i));
      hidden.replaceChildren(...options(p*p));
      cut.replaceChildren(...options(p+1));
      hidden.value=String(p===5?18:p+1);
      cut.value=String(p);
      draw();
    }
    base.onchange=reset;
    cut.onchange=hidden.onchange=draw;
    el("cqCode").textContent="Probe := "+terms.probe+"\nCons := "+terms.cons+"\nDecode := "+terms.decode;
    reset();
  })();

  (() => {
    const {run,cases,win,mark}=Symbolic.phaseWindows(SK_NUMBERS);
    const choice=el("sieveCase"),slider=el("sieveWidth");
    choice.replaceChildren(...cases.map(({r,p},i)=>new Option(r+" × "+p,i)));
    let view;
    function draw(){
      const w=Number(slider.value), {count,last}=view.inspect(w);
      const different=last[0]!==last[1];
      el("sieveRead").textContent=w;
      el("sieveLines").replaceChildren(...view.lines.map((row,i)=>{
        const line=document.createElement("div"),start=document.createElement("strong");
        start.textContent=view.pair[i];
        line.append(start);
        for(let j=Math.max(0,w-8);j<w;j++){
          const cell=document.createElement("span");
          cell.textContent=Number(row[j]);
          cell.title="Number "+(view.pair[i]+j);
          if(j===w-1)cell.className=different?"split":"last";
          line.append(cell);
        }
        return line;
      }));
      el("sieveCount").textContent=count+" distinct patterns for "+view.period+" starts. "+
        (different?"The final answers differ. Every start is now identifiable.":"The two rows still agree from the beginning.");
    }
    function reset(){
      view=run(choice.selectedIndex);
      const {r,p,k,low,factors,period,heads,j}=view;
      slider.min=low;slider.max=k;slider.value=Math.max(low,k-1);
      el("sieveInfo").textContent="Primes "+factors.join(", ")+"  ·  Period "+period+"  ·  Minimum "+k+" answers";
      el("sieveExplain").textContent="The longest base gaps have length "+j+
        " and start at "+heads.join(", ")+". After multiplying those starts by "+p+
        " modulo "+r+", the smallest circular spacing is "+(p*j-k)+". The minimum is "+
        p+" × "+j+" − "+(p*j-k)+" = "+k+".";
      draw();
    }
    el("sieveCode").textContent="Window = "+win+"\nMark = "+mark;
    choice.addEventListener("change",reset);
    slider.addEventListener("input",draw);
    reset();
  })();

  function primeGate(prefix,initial,{run,logic}){
    const body=el(prefix+"Rows"),presets=el(prefix+"Presets");
    let id=initial;
    const buttons=[];
    const size=run(initial).rows.length;
    for(let i=0;i<size;i++){
      const row=body.insertRow();
      for(let col=0;col<(size===8?3:4);col++)row.insertCell();
      const button=document.createElement("button");
      button.type="button";
      const inputs=i.toString(2).padStart(Math.log2(size),"0").split("").join(" ");
      button.setAttribute("aria-label","Toggle output for inputs "+inputs);
      button.addEventListener("click",()=>draw(id^(1<<(size-1-i))));
      row.insertCell().append(button);
      buttons.push(button);
    }
    function draw(next){
      const {n,rows,name,d}=run(next);
      id=next;
      for(const button of presets.querySelectorAll("button"))
        button.setAttribute("aria-pressed",String(Number(button.dataset.table)===id));
      el(prefix+"Result").textContent=size===8?"Start at "+n+"   ·   Step "+d:name+"   ·   n = "+n;
      rows.forEach(({a,b,c,x,sum,yes},i)=>{
        const label=yes?"prime":"composite";
        const values=size===8?[[a,b,c].join(" "),sum,label]:[a,b,n+" + "+x,sum+" "+label];
        values.forEach((s,j)=>{body.rows[i].cells[j].textContent=s;});
        buttons[i].textContent=Number(yes);
        buttons[i].setAttribute("aria-pressed",String(yes));
      });
      const steps=rows.reduce((s,r)=>s+r.steps,0);
      el(prefix+"Cost").textContent=(size===8?"Eight":"Four")+" SK checks  ·  "+
        steps.toLocaleString("en-US")+" reduction steps";
    }
    for(const button of presets.querySelectorAll("button"))
      button.addEventListener("click",()=>draw(Number(button.dataset.table)));
    el(prefix+"Code").textContent=(size===8?"Logic3":"Logic")+" = "+logic;
    draw(id);
  }
  primeGate("ps",23,Symbolic.primeSteps(SK_NUMBERS));
  primeGate("pt",6,Symbolic.primeTables(SK_NUMBERS));

  (() => {
    const {solve,local}=Symbolic.goldbachWords(SK_NUMBERS);
    const inputs=[3,3,3,7,5].map((p,i)=>{
      const label=document.createElement("label"),select=document.createElement("select");
      for(const q of [3,5,7])select.add(new Option(q,q,false,q===p));
      label.append("Place "+(i+1),select);
      el("goldInputs").append(label);
      select.addEventListener("change",draw);
      return select;
    });
    function draw(){
      const ps=inputs.map(s=>Number(s.value)), {grid,example,ok,steps}=solve(ps);
      el("goldVerdict").textContent=(ok?"Possible.":"Impossible from 16 onward. Try changing one label.")+
        "  ·  Local returned "+Number(ok)+" in "+steps.toLocaleString("en-US")+" SK steps.";
      el("goldRows").replaceChildren(...grid.map((row,d)=>{
        const tr=document.createElement("tr"),th=document.createElement("th");
        th.scope="row";th.textContent=d;tr.append(th);
        for(const i of row){
          const cell=tr.insertCell();
          cell.textContent=i<0?"Pass":i+1;
          if(i<0)cell.className="pass";
        }
        return tr;
      }));
      const panel=el("goldExample");
      if(!ok){panel.textContent="Every start and step fails somewhere.";return;}
      const [a,d]=example;
      panel.textContent="Start at "+a+" and add "+d+" each time.\n"+
        ps.map((p,i)=>(a+i*d)+" = "+p+" + "+(a+i*d-p)).join("\n");
    }
    el("goldCode").textContent="Local = "+local;
    draw();
  })();

  (() => {
    const {run,cases,find,cost}=Symbolic.sumProbes(SK_NUMBERS);
    const power=el("probeSumPower"),secret=el("probeSumSecret"),schedule=el("probeSumMode");
    power.replaceChildren(...cases.map(({p,k},i)=>new Option(p+"^"+k+" = "+p**k,String(i))));
    power.value=String(cases.findIndex(s=>s.p===3&&s.k===3));
    function draw(){
      const x=Number(secret.value),mode=schedule.selectedIndex;
      const {p,k,size,w,log,costs}=run(Number(power.value),x,mode);
      el("probeSumCosts").textContent="Minimum probes in the worst case  ·  "+
        costs[0]+" all at once, "+costs[1]+" in two batches, "+costs[2]+" one at a time.";
      const area=el("probeSumLog");
      area.replaceChildren();
      let count=0;
      for(const [i,{q,replies,remaining}] of log.entries()){
        const title=document.createElement("strong"),pairs=document.createElement("p");
        title.textContent="Batch "+(i+1)+"  ·  "+remaining+(remaining===1?" possibility":" possibilities")+" left";
        pairs.textContent=q.map((z,h)=>{
          let s=replies[h],r=0;
          if(s===0)return z+" → ≥"+k;
          while(s>1){s/=p;r++;}
          return z+" → "+r;
        }).join("     ");
        area.append(title,pairs);
        count+=q.length;
      }
      el("probeSumResult").textContent=count+(count===1?" probe":" probes")+"  ·  x + "+w+" = "+size+"  ·  x = "+(size-w);
    }
    function reset(){
      const {p,k}=cases[Number(power.value)];
      secret.replaceChildren(...Array.from({length:p**k},(_,i)=>new Option(String(i+1),String(i+1))));
      secret.value=String(Math.min(10,p**k-1));
      draw();
    }
    el("probeSumCode").textContent="Find = "+find+"\n\nCost = "+cost;
    power.addEventListener("change",reset);
    secret.addEventListener("change",draw);
    schedule.addEventListener("change",draw);
    reset();
  })();

  (() => {
    const {run,branch}=Symbolic.wideSplits(SK_NUMBERS);
    const length=el("wideLength"),index=el("wideIndex"),grid=el("wideTable");
    function draw(){
      const m=Number(length.value),j=Number(index.value),{cells,a,b,head,steps}=run(m,j);
      const table=document.createElement("table");
      for(const [r,label] of ["i","A","B"].entries()){
        const row=table.insertRow();
        const th=document.createElement("th");
        th.scope="row";th.textContent=label;row.append(th);
        for(const values of cells){
          const td=row.insertCell();
          td.textContent=values[r];
          if(r===2&&values[0]===j)td.className="wideExtra";
        }
      }
      grid.replaceChildren(table);
      const name=(head==="left"?"A":"B")+(m+1);
      el("wideResult").textContent="A total "+a+"    ·    B total "+b+"\n"+
        (head==="left"?"B does not exceed A":"B exceeds A")+"    →    "+name+" ≥ "+(m+2);
      el("wideReason").textContent="Branch used "+steps.toLocaleString("en-US")+
        " SK steps. The same program reads every row length.";
      el("wideProof").textContent="Write U for B total minus A total. Replace the last B entry by E = "+
        (2*m+2)+" and take A total minus that modified sum to get V. The rules imply U + V ≥ 1, "+
        "B"+(m+1)+" ≥ "+m+" + 2U and A"+(m+1)+" ≥ "+m+" + 2V. Either U or V must be at least 1.";
    }
    function reset(){
      const m=Number(length.value);
      index.replaceChildren(new Option("None","0"),...Array.from({length:m},(_,i)=>new Option("B"+(i+2),String(i+2))));
      draw();
    }
    el("wideCode").textContent="Branch = "+branch;
    index.addEventListener("change",draw);
    length.addEventListener("change",reset);
    reset();
  })();

  (() => {
    const {run,sums,filter}=Symbolic.splitSearch(SK_NUMBERS);
    const length=el("splitLength"), pair=el("splitPair");
    let tests;
    const gap=t=>t.q+" < "+t.expr+" < "+(t.q+1);
    function inspect(){
      const t=tests[Number(pair.value)], [a,b,c,d,e,f]=t.args;
      const why=t.ok?"The difference stays inside the gap. Both integer branches are impossible below the target.":
                a<=b?"The starting point misses this open gap. The reverse order is tested separately.":
                c<d?"The difference crosses the lower edge before the target height.":
                    "The difference crosses the upper edge before the target height.";
      el("splitReason").textContent=gap(t)+"  ·  "+why;
      el("splitTrace").textContent="Filter "+t.args.join(" ")+" yes no →* "+(t.ok?"yes":"no")+
        "  ("+t.steps+" SK steps)\nRequired tests in order\n"+a+" > "+b+"     "+c+" ≥ "+d+"     "+e+" ≤ "+f;
    }
    function refresh(){
      const five=length.value==="sums",data=five?sums():run(Number(length.value));
      el("splitProblem").textContent=five?
        "Use 2A ≥ B + 1, 2B ≥ C + 1, 2C ≥ B + D + 1, D ≥ E + 1 and 2E ≥ 2A + 1. Can all five counts stay below 4? No single count or pair settles this in one split. Six fractional examples leave 18 candidates, counting reversed branches once.":
        "Use the two chains in the next experiment. Test each ordered pair of counts for a gap.";
      tests=data.tests;
      pair.replaceChildren(...tests.map((t,i)=>new Option(t.expr,String(i))));
      pair.value=String(tests.findIndex(t=>t.ok));
      const good=tests.filter(t=>t.ok);
      el("splitDecision").textContent="Below height "+data.height+"  ·  "+good.length+" of "+tests.length+
        (five?" comparisons work\n":" ordered differences work\n")+good.map(gap).join("\n");
      inspect();
    }
    length.addEventListener("change",refresh);
    pair.addEventListener("change",inspect);
    el("splitCode").textContent="Filter = "+filter;
    refresh();
  })();

  (() => {
    const {run}=Symbolic.deepCuts(SK_NUMBERS), pick=el("cutLength"), slider=el("cutRound");
    let proof;
    function draw(){
      const {weights,layers,steps}=proof, L=weights.length, r=Number(slider.value), s=L-r;
      const [a,b]=layers[r], height=layers.at(-1)[0]+1;
      el("cutFormula").textContent=(2*Number(pick.value)+1)+" inputs. Let d = Y − X, the difference of two prime counts. The last count T must exceed X.";
      el("cutResult").textContent="Round "+r+" of "+L+"\n"+
        (s?"X − "+s+"d ≥ "+a+"     ·     X + "+(s+1)+"d ≥ "+b:"X ≥ "+a+"     ·     Y ≥ "+b+"\nMinimum largest input = 2^"+height+" = "+(2n**BigInt(height)).toLocaleString("en-US"));
      el("cutWitness").textContent=s?
        "A fractional assignment still survives with d = ½, X = "+((3*L+r)/2)+" and T = "+((3*L+r)/2+1)+". That is below "+height+". Next, mix "+weights[r]+" copies of one row with one copy of the other, then swap their roles.":
        "The two rows now force T ≥ "+height+". Counts attaining this bound exist. Splitting on whether Y exceeds X gives a shorter proof under different rules.";
      el("cutDetails").textContent="SK emits the multipliers and computes each rounded pair. The browser passes counts between rounds and formats the inequalities. "+steps.toLocaleString("en-US")+" S and K steps for the full schedule.";
      el("cutTrace").textContent=layers.map(([u,v],j)=>"Round "+j+"    ("+u+", "+v+")"+(j?"    weight "+weights[j-1]:"")).join("\n");
    }
    function reset(){
      proof=run(Number(pick.value));
      slider.max=proof.weights.length;
      slider.value=0;
      draw();
    }
    pick.onchange=reset;
    slider.oninput=draw;
    reset();
  })();

  (() => {
    const {run}=Symbolic.strictMeans(SK_NUMBERS);
    const pick=el("meanRuleSet");
    function show(){
      const i=pick.selectedIndex,{history,steps,bound,mask}=run(i);
      const rows=[i===0?"2X > 0":"2X > Z","2Y > X + Z",i===2?"2Z > Y + Y":"2Z > Y + Z"];
      if(i===3)rows.push("2X > Y + Z");
      el("meanRuleRows").textContent="Required prime counts    "+rows.join("    ·    ");
      const w=history[history.length-1];
      el("meanRuleAnswer").textContent=w?
        "Least counts     "+w.join(", ")+"\nLeast inputs     "+w.map(a=>2**a).join(", "):
        "No counterexample     ·     trapped counts "+[..."XYZ"].filter((_,j)=>mask[j]).join(", ");
      el("meanRuleReason").textContent=[
        "X can start at one. The loop between Y and Z survives, but both counts can rise until all three conditions hold.",
        "The largest count reaches "+bound+", the sharp upper bound for three variables and two slots. Use twice G as the common divisor at these inputs.",
        "The last rule says Z must beat Y. Over the reals, a margin of one in each doubled inequality allows (3, 4.5, 5). For integer counts it forces Z ≥ Y + 1. This pushes the other two counts up too.",
        "Choose the smallest of X, Y and Z. One of its rules requires it to beat the average of two counts at least as large. This is impossible."
      ][i];
      el("meanRuleSteps").textContent=steps.toLocaleString("en-US")+" S and K steps. SK tests for a trapped set first. The browser passes the output counts back into the next SK round.";
      el("meanRuleTrace").textContent=history.length?history.map((v,j)=>j+"    ( "+v.join(", ")+" )").join("\n"):"Trap membership    "+mask.join(", ");
    }
    pick.onchange=show;
    show();
  })();

  (() => {
    const {run}=Symbolic.proofWords(SK_NUMBERS);
    const pick=el("wordProofCount"), letters="ABCDE", vars="xyz";
    const rules=["A = Gx","B = y³z²","C = xyz³","D = x²z³","E = x³y²z"];
    function show(){
      const n=Number(pick.value), {walk,words,steps,code}=run(n);
      el("wordProofRules").textContent=rules.slice(0,n).join("    ·    ");
      if(walk){
        const route=walk.map(i=>i<n?"xyzzx"[i]:vars[i-n]);
        el("wordProofResult").textContent="Always divides G\n"+route.join(" → ")+"     ·     "+walk.slice(0,2).map(i=>letters[i]).join(" × ");
        el("wordProofExplain").textContent="E requires more copies of the missing prime in x than in z. C requires more in z than in x. No counts can do both.";
        el("wordProofRead").textContent="The first return to x gives a short proof. E × C × y = G². If d divides E and C, then d² divides G², so d divides G.";
      }else{
        const w=words.map(p=>p.length), xs=w.map(a=>2**a);
        el("wordProofResult").textContent=words.map((p,i)=>vars[i]+"    "+p.map(j=>letters[j]).join(" ")+"    →    "+xs[i]).join("\n")+
          "\nMinimum largest input = "+Math.max(...xs);
        el("wordProofExplain").textContent="Count the letters in each line to get the least possible prime counts ("+w.join(", ")+"). Choose powers of 2 with these counts. Twice G divides every selected expression and misses G.";
        el("wordProofRead").textContent="Each letter adds one required copy. A starts x at one. B needs two x bounds for y. "+
          (n===3?"C combines one x and one y bound for z.":"D needs two y bounds for z. It wins over C, so its proof uses B twice.")+" The same SK word can count letters or name the premises it used.";
      }
      el("wordProofSteps").textContent=steps.toLocaleString("en-US")+" S and K steps, including the labels. The browser formats the result.";
      el("wordProofTerm").textContent=code;
    }
    pick.onchange=show;
    show();
  })();

  (() => {
    const {terms,run}=Symbolic.hiddenProofTools(SK_NUMBERS);
    const g=el("hiddenG"), l=el("hiddenL");
    function show(){
      const {proof,steps}=run(Number(g.value),Number(l.value));
      const cost=steps.toLocaleString("en-US")+" S and K steps";
      if(!proof){
        el("hiddenResult").textContent="No certificate in the search range · "+cost;
        el("hiddenExplain").textContent="The search has a coefficient limit of 4. This leaves the mathematical question open for this run.";
        el("hiddenCert").textContent="";
        return;
      }
      const {a,b,u,v,h,m,r,c,d}=proof;
      const formula=c===0&&d===m?"n":
        (m===1?"":"(")+(c===1?"":c+" × ")+r+"^n"+(d?" + "+d+" × n":"")+" − "+c+(m===1?"":")/"+m);
      let w=0;
      const weights=Array.from({length:5},()=>w=a*w+b);
      el("hiddenResult").textContent="Checked certificate · "+cost+
        "\nW(0) = 0     W(i + 1) = "+a+" × W(i) + "+b+
        "\nW(n) = "+formula+"\nMinimum largest input = 2^("+formula+")";
      el("hiddenExplain").textContent="The first five exponents are "+weights.join(", ")+
        ". Use powers of 2 with these exponents to attain the minimum. At n = 5 the largest input is "+
        (2n**BigInt(w)).toLocaleString("en-US")+".";
      el("hiddenCert").textContent="Proof weights (u, v, h) = ("+[u,v,h].join(", ")+
        "). Invariant   "+m+" × W(n) + "+c+" = "+c+" × "+r+"^n + "+d+" × n.";
    }
    function choose(){
      l.replaceChildren(...Array.from({length:Number(g.value)},(_,i)=>new Option(String(i))));
      show();
    }
    g.onchange=choose;
    l.onchange=show;
    el("hiddenTerms").textContent="Search = "+terms.search+"\nCheck = "+terms.check;
    choose();
  })();

  (() => {
    const {terms,run}=Symbolic.primeMonomialTools(SK_NUMBERS);
    const power=el("monoPower"), point=el("monoPoint");
    function show(){
      const r=Number(power.value), y=Number(point.value);
      const {d,a,b,result,steps}=run(r,y);
      const product=a**(r-1)*b, target=2**(r-1)*y;
      el("monoGiven").textContent="With d = "+d+", the quotients are a = "+2**r+"/"+d+" = "+a+
        " and b = "+y**r+"/"+d+" = "+b+".";
      el("monoSteps").textContent="SK inputs   r − 1 = "+(r-1)+", a = "+a+", b = "+b+
        "\nProduct   "+[...Array(r-1).fill(a),b].join(" × ")+" = "+product+
        "\nSK output   "+result+"     Check   "+result+"^"+r+" = "+product+
        "\n"+steps.toLocaleString("en-US")+" S and K steps";
      el("monoWhy").textContent="Multiply back by d to check the target. "+d+" × "+result+" = "+target+
        ". The program never sees x, y or d. The product is an exact power because the two quotients have the same divisor.";
    }
    power.onchange=point.onchange=show;
    el("monoCode").textContent="Root = "+terms.root+"\nMix = "+terms.mix;
    show();
  })();

  (() => {
    const {terms,run}=Symbolic.primeAffineTools(SK_NUMBERS);
    const power=el("affinePower"), prime=el("affinePrime");
    function show(){
      const m=Number(power.value), p=Number(prime.value), c=2**m;
      const {x,y,a,d,result,steps}=run(m,p);
      const cross=y*a-x*d;
      el("affineLaw").textContent="For p = "+p+" choose x = "+x+", y = "+y+
        ". The input quotients are "+(8*x+c)+"/"+p+" = "+a+" and 24/"+p+" = "+d+".";
      el("affineSteps").textContent="Cancel x     "+y+" × "+a+" − "+x+" × "+d+" = "+cross+
        "\nBuild     "+[cross,...Array(m-1).fill(y)].join(" × ")+" = "+cross*y**(m-1)+" = 6^"+m+"/"+p+
        "\nDescend     6^"+m+"/"+p+" → 6/"+p+" = "+result+
        "\nSK output     "+result+" in "+steps.toLocaleString("en-US")+" steps";
      el("affineBound").textContent="The same iterator runs "+(m-1)+" extra step"+(m===2?"":"s")+
        " in each direction. "+(m===1?"The first power already works.":
        "Why not fewer? At x = 0, y = 1 the common divisor "+c+" does not divide 2^"+(m-1)+".");
      el("affineCode").textContent="Iterator = "+terms["n"+m]+"\nProgram = "+terms.bridge;
    }
    power.onchange=prime.onchange=show;
    show();
  })();

  (() => {
    const {terms,cases,run}=Symbolic.primeBridgeTools(SK_NUMBERS);
    const proof=el("bridgeProof"), input=el("bridgeInput");
    function show() {
      const key=proof.value, pair=key==="pair";
      const {n,p,a,b,result,steps}=run(key,input.selectedIndex);
      const t=n*(n+1)/2, g=pair?n:2*t;
      el("bridgeLaw").textContent=pair?
        "F = x(x² + x + 1), H = x(x² + x + 3), G = x. Put T = x(x + 1)/2. Then (1 + T)F − TH = G.":
        "F = H = 2x², G = x(x + 1). Multiply H by x(x + 1)³/2 to get G³.";
      const line=pair?(t+1)+" × "+a+" − "+t+" × "+b+" = "+result:
        n*(n+1)**3/2+" × "+b+" = "+g**3/p+" (G³/p)";
      el("bridgeSteps").textContent="SK inputs   "+n+", "+a+", "+b+"\n"+line+
        "\nSK output   "+result+"     Check   "+p+" × "+result+" = "+g+
        "\n"+steps.toLocaleString("en-US")+" S and K steps";
      el("bridgeWhy").textContent=pair?
        "The fraction is safe. One of two consecutive integers is even. This proof works for any common divisor.":
        "The SK term goes from G³/p to G/p internally. This step uses primality. At x = 2, the divisor 8 divides 6³ but does not divide 6.";
      el("bridgeCode").textContent=terms[key];
    }
    function choose(){
      input.replaceChildren(...cases[proof.value].map(([x,p])=>new Option("x = "+x+", p = "+p)));
      show();
    }
    input.onchange=show;
    proof.onchange=choose;
    choose();
  })();

  (() => {
    const {terms,rows,paths,shared,run}=Symbolic.transferLibraryTools(SK_NUMBERS);
    const labels=["First","Middle","Last"], group=el("tlRows"), branch=el("tlBranch");
    const buttons=rows.map((row,i)=>{
      const b=document.createElement("button");
      b.type="button";
      b.textContent=row[0]+" × ("+row[1]+" × "+row[2]+")";
      b.setAttribute("aria-pressed",String(i<2));
      b.onclick=()=>{
        b.setAttribute("aria-pressed",String(b.getAttribute("aria-pressed")!=="true"));
        show();
      };
      group.append(b);
      return b;
    });
    function show(){
      const mask=buttons.reduce((s,b,i)=>s+(b.getAttribute("aria-pressed")==="true"?1<<i:0),0);
      const valid=mask?shared(mask):[];
      el("tlRoutes").textContent=!mask?"Select at least one product.":!valid.length?
        "No common route. Deselect any product to see the remaining pair’s proof.":
        valid.map(code=>{
          const {result,steps}=run(code);
          return labels[paths.indexOf(code)]+" position → "+result+" · "+steps+" steps";
        }).join("\n");
      el("tlCode").textContent=(valid.length?valid:paths).map(c=>c+" := "+terms[c]).join("\n");
    }
    function compare(){
      el("tlCosts").textContent=["LQII","QLIRLI"].map((c,i)=>{
        const {leaves,result,steps}=run(c,branch.value);
        return (i?"Library reference · 7 bits":"Literal · 9 bits")+"\n"+c+" · "+leaves+" SK leaves · "+steps+" steps → "+result;
      }).join("\n\n");
    }
    branch.onchange=compare;
    el("tlCompare").textContent="LQII := "+terms.LQII+"\nQLIRLI := "+terms.QLIRLI;
    show();
    compare();
  })();

  (() => {
    const tool=Symbolic.proofPairTools(SK_NUMBERS);
    const select=el("pairCase"), program=el("pairProgram"), status=el("pairStatus");
    for(const [key,item] of Object.entries(tool.cases)) select.add(new Option(item.name,key));
    const fmt=n=>n.toLocaleString("en-US");
    const word=s=>s.replace(/(.)\1\1/g,"$1³").replace(/(.)\1/g,"$1²")||"1";
    let lesson, ranks=[], proof=null;
    function term(){
      const key=program.value;
      el("pairTerm").textContent=key==="input"?lesson.item.input:lesson.code[key];
    }
    function render(){
      const {plus,minus,label}=lesson.item, pool=minus.slice();
      const trace=el("pairTrace"), tags=el("pairRanks"), result=el("pairLabel");
      const costs=el("pairCosts"), pos=el("pairPlus"), neg=el("pairMinus");
      for(const box of [trace,tags,pos,neg]) box.replaceChildren();
      const done=ranks.length===plus.length, mismatch=proof&&!proof.valid;
      el("pairInstruction").textContent=done||mismatch?"Negative terms":"Choose a negative term";
      el("pairEquation").textContent=label;
      el("pairUndo").disabled=!ranks.length;
      el("pairReset").disabled=!ranks.length&&!proof;
      for(const [j,u] of plus.entries()){
        const chip=document.createElement("span");
        chip.textContent="+"+word(u);
        chip.className=mismatch ? (u===proof.word?"unmatched":"") :
          j<ranks.length?"used":j===ranks.length?"next":"";
        pos.append(chip);
      }
      for(const [j,i] of ranks.entries()){
        const line=document.createElement("li"), tag=document.createElement("span");
        const u=pool.splice(i,1)[0];
        tag.textContent=i; tags.append(tag);
        line.textContent="+"+word(plus[j])+" pairs with −"+word(u)+" at position "+i+".";
        trace.append(line);
      }
      pool.forEach((u,i)=>{
        const button=document.createElement("button");
        button.type="button"; button.disabled=done||!!proof;
        button.textContent="−"+word(u);
        if(mismatch&&u===proof.word) button.className="unmatched";
        button.setAttribute("aria-label","Position "+i+", minus "+word(u));
        button.onclick=()=>safely(()=>{
          const next=[...ranks,i], trial=lesson.check(next,true);
          if(!trial.accepted) {
            status.textContent="−"+word(u)+" cannot cancel +"+word(plus[ranks.length])+". Try another term.";
            el("pairReset").disabled=false;
            return;
          }
          proof=null; ranks=next;
          render();
          const nextButton=neg.querySelector("button:not(:disabled)");
          (nextButton||el("pairUndo")).focus({preventScroll:true});
        });
        neg.append(button);
      });
      if(!pool.length) neg.textContent="Empty";
      const complete=done&&!pool.length;
      const checked=complete?lesson.check(ranks):null;
      if(mismatch){
        const u=word(proof.word);
        status.textContent="Not an identity. The counts of "+u+" disagree.";
        result.textContent="Evidence for "+u;
        tags.textContent=proof.positive+" positive · "+proof.negative+" negative";
        if(select.value==="binary") tags.append(" · Try x = 2. Then 4 ≠ 2.");
      }else{
        result.textContent=complete?"Verified proof":ranks.length?"Positions so far":"";
        if(complete){
          if(!checked.accepted) throw Error("Pairing rejected");
          status.textContent="Identity verified. Every term has a partner.";
        }else if(!pool.length||done) status.textContent="One list still has terms. Let SK find the imbalance.";
        else status.textContent="Which term cancels +"+word(plus[ranks.length])+"?";
      }
      el("pairEvidence").hidden=!ranks.length&&!proof;
      costs.textContent=proof?fmt(proof.steps)+" SK steps to find and check the evidence. Reading it for display takes "+fmt(proof.readSteps)+" separate steps.":
        complete?fmt(checked.steps)+" SK steps to verify your proof.":
        ranks.length?"Positions start at 0 and change after each removal.":"";
    }
    function safely(action){
      try { action(); }
      catch(error) {
        status.textContent="Unknown. No verdict was verified. "+error.message;
        el("pairEvidence").hidden=true;
        el("pairReset").disabled=false;
      }
    }
    function reset(){
      lesson=tool.lesson(select.value); ranks=[]; proof=null; term(); render();
    }
    el("pairGenerate").onclick=()=>safely(()=>{
      proof=lesson.generate(); ranks=proof.valid?proof.ranks.slice():[]; render();
    });
    el("pairUndo").onclick=()=>safely(()=>{ ranks.pop(); proof=null; render(); });
    el("pairReset").onclick=select.onchange=()=>safely(reset);
    program.onchange=term;
    safely(reset);
  })();

  (() => {
    const tool=Symbolic.primeRotationTools(SK_NUMBERS);
    const input=el("rotInput"), select=el("rotWhich");
    const labels={direct:"36 slots",short:"4 then 9",fast:"9 then 4"};
    const format=n=>n.toLocaleString("en-US");
    const svg=(tag,attributes,text="")=>{
      const node=document.createElementNS("http://www.w3.org/2000/svg",tag);
      for(const [name,value] of Object.entries(attributes)) node.setAttribute(name,value);
      node.textContent=text;
      return node;
    };
    function wheel(id,n,t,green){
      const circle=el(id), at=t%n;
      const point=(i,r)=>[100+r*Math.sin(i*2*Math.PI/n),100-r*Math.cos(i*2*Math.PI/n)];
      const [x,y]=point(at,57);
      circle.replaceChildren(svg("circle",{cx:100,cy:100,r:76,class:"rim"}),
        svg("line",{x1:100,y1:100,x2:x,y2:y,class:"hand"}),
        svg("circle",{cx:100,cy:100,r:6,class:"hub"}));
      for(let i=0;i<n;i++){
        const [cx,cy]=point(i,76);
        const node=svg("g",{class:(green.includes(i)?"hit":"skip")+(i===at?" chosen":"")});
        node.append(svg("circle",{cx,cy,r:17}),svg("text",{x:cx,y:cy,dy:"0.35em"},i));
        circle.append(node);
      }
      const ok=green.includes(at);
      el(id+"Text").textContent=n+" slots · "+at+" · "+(ok?"Yes":"No");
      return ok;
    }
    function primes(n){
      const result=[];
      for(let p=2;p*p<=n;p++) if(n%p===0){
        result.push(p);
        while(n%p===0) n/=p;
      }
      if(n>1) result.push(n);
      return result;
    }
    function card(formula,num,den){
      const box=document.createElement("div"), title=document.createElement("b");
      box.append(formula,title);
      el("rotCards").append(box);
      const x=num/den;
      if(!Number.isInteger(x)){
        title.textContent=format(num)+" / "+den;
        box.append("Not a whole number");
        return null;
      }
      title.textContent=format(x)+" × "+format(x+1);
      const list=primes(x*(x+1));
      list.forEach(p=>{
        const token=document.createElement("span");
        token.textContent=p;
        token.dataset.prime=p;
        box.append(token);
      });
      return list;
    }
    function draw(){
      const t=Number(input.value);
      el("rotValue").textContent=t;
      el("rotPeriod").disabled=t+36>Number(input.max);
      el("rotCards").replaceChildren();
      el("rotCosts").replaceChildren();
      el("rotTerm").textContent="";
      const four=wheel("rotFour",4,t,[1,2,3]),nine=wheel("rotNine",9,t,[1,2,7,8]);
      const left=card("x = (t² − 4) / 3",t*t-4,3);
      const right=card("y = (t³ − 3t − 2) / 4",t**3-3*t-2,4);
      const whole=left!==null&&right!==null;
      const equal=whole&&left.join(",")===right.join(",");
      if(whole&&!equal) el("rotCards").querySelectorAll("span").forEach(token=>{
        const p=Number(token.dataset.prime);
        if(!left.includes(p)||!right.includes(p)) token.className="missing";
      });
      try {
        const readings=tool.inspect(t);
        if(readings[0].accepted!==equal||equal!==(four&&nine))
          throw Error("The calculation and the prime lists disagree.");
        el("rotResult").textContent=equal?"Same prime list":
          whole?"Only the second product contains 3":"Both starts must be whole numbers";
        for(const {key,size,term,steps} of readings){
          const row=el("rotCosts").insertRow();
          for(const text of [labels[key],format(size),format(steps)]) row.insertCell().textContent=text;
          if(key===select.value) el("rotTerm").textContent=term;
        }
      } catch(error) { el("rotResult").textContent="No verified result. "+error.message; }
    }
    function set(t){ input.value=t; draw(); }
    input.oninput=select.onchange=draw;
    el("rotPeriod").onclick=()=>set(Number(input.value)+36);
    el("rotYes").onclick=()=>set(7);
    el("rotNo").onclick=()=>set(13);
    el("rotFraction").onclick=()=>set(12);
    draw();
  })();

  (() => {
    const tool=Symbolic.powerSupportTools(SK_NUMBERS);
    const fields=["Base","First","Second"].map(id=>el("powerNames"+id));
    function row(b,n) {
      const value=b**n-1, names=[];
      let rest=value;
      for(let q=2;q<=rest/q;q++) if(rest%q===0) {
        names.push(q);
        while(rest%q===0) rest/=q;
      }
      if(rest>1) names.push(rest);
      const card=document.createElement("div"), heading=document.createElement("b");
      const power=document.createElement("sup");
      power.textContent=n;
      heading.append(String(b),power," − 1 = "+value.toLocaleString("en-US"));
      card.append(heading);
      if(!names.length) card.append("Empty list");
      el("powerNamesRows").append(card);
      return {card,names};
    }
    function draw() {
      const [b,n,m]=fields.map(f=>Number(f.value));
      const result=el("powerNamesResult"),why=el("powerNamesWhy");
      el("powerNamesRows").replaceChildren();
      why.textContent="";
      const first=row(b,n),second=row(b,m);
      const missing=first.names.filter(q=>!second.names.includes(q));
      for(const {card,names} of [first,second]) for(const q of names) {
        const badge=document.createElement("span");
        badge.textContent=q;
        if(missing.includes(q)) badge.className="missing";
        card.append(badge);
      }
      try {
        const yes=tool.inspect(b,n,m);
        if(yes!==(missing.length===0)) throw Error("The prime lists disagree with the SK result.");
        result.textContent=yes?"SK says yes. Every prime carries over.":"SK says no. Missing from the second list — "+missing.join(", ")+".";
        why.textContent=m%n===0?n+" divides "+m+", so the first value divides the second.":
          yes?n+" does not divide "+m+". The extra factor "+(b+1)+" is a power of two, and 2 already occurs in "+(b-1)+".":
          n+" does not divide "+m+" and the exception does not apply.";
      } catch(error) { result.textContent="No verified result. "+error.message; }
    }
    fields.forEach((field,i)=>{
      for(let n=i?1:2;n<=8;n++) field.add(new Option(n,n));
      field.onchange=draw;
    });
    function set(b,n,m) {
      fields.forEach((field,i)=>field.value=String([b,n,m][i]));
      draw();
    }
    el("powerNamesYes").onclick=()=>set(2,2,6);
    el("powerNamesNo").onclick=()=>set(2,6,3);
    el("powerNamesOdd").onclick=()=>set(3,2,1);
    el("powerNamesTerm").textContent="Included b n m\n\nIncluded := "+tool.term;
    set(2,2,6);
  })();

  (() => {
    const tool=Symbolic.primeWitnessTools(SK_NUMBERS);
    const x=el("euclidWitnessX"),d=el("euclidWitnessD"),p=el("euclidWitnessPrime");
    for(let i=1;i<=16;i++) for(const choice of [x,d]) choice.add(new Option(i,i));
    for(const q of [2,3,5,7,11,13,17,19]) p.add(new Option(q,q));
    p.value="7";
    function draw() {
      const a=Number(x.value),b=Number(d.value);
      el("euclidWitnessSetup").textContent=a+" × y = p × "+b;
      el("euclidWitnessChoices").hidden=true;
      for(const id of ["euclidWitnessReason","euclidWitnessCheck","euclidWitnessRatio"]) el(id).textContent="";
      try {
        const out=tool.inspect(b,a);
        el("euclidWitnessRatio").textContent="d / x = "+b+" / "+a+" = "+(out.b===1?out.a:out.a+" / "+out.b)+" = y / p";
        if(out.kind==="none") {
          el("euclidWitnessResult").textContent="No prime fits these inputs.";
          el("euclidWitnessReason").textContent="The reduced denominator "+out.b+" is composite. It cannot divide a prime. The SK program was not run.";
          return;
        }
        const many=out.kind==="many",prime=many?Number(p.value):out.b;
        const y=many?out.a*prime:out.a, left=out.tag==="left";
        if((left?a:y)!==prime*out.quotient) throw Error("Incorrect quotient");
        el("euclidWitnessChoices").hidden=!many;
        el("euclidWitnessResult").textContent="SK returns "+out.tag+" with quotient "+out.quotient+".";
        el("euclidWitnessReason").textContent=many?
          "Any prime works. Change p below. Only the hidden factor y needs to change.":
          "Only one prime works. The denominator "+out.b+" must be the prime, so y is "+y+".";
        el("euclidWitnessCheck").textContent=a+" × "+y+" = "+prime+" × "+b+".  Check the "+out.tag+" factor — "+(left?a:y)+" ÷ "+prime+" = "+out.quotient+".";
      } catch(error) {
        el("euclidWitnessResult").textContent="No verified SK result. "+error.message;
      }
    }
    function setPair(n) { x.value=String(n); d.value="6"; draw(); }
    for(const [id,n] of [["euclidWitnessMany",3],["euclidWitnessOne",14],["euclidWitnessNone",8]]) el(id).onclick=()=>setPair(n);
    x.onchange=d.onchange=p.onchange=draw;
    el("euclidWitnessTerm").textContent="Run d x left right\n\nRun := "+tool.term;
    setPair(3);
  })();

  (() => {
    const tool=Symbolic.primeChecksumTools(SK_NUMBERS);
    const choose=el("primeScorePair"), reverse=el("primeScoreReverse"), result=el("primeScoreResult");
    tool.examples.forEach((ex,i)=>choose.add(new Option(ex.title,String(i))));
    let step=0;
    function size() {
      return Math.max(...tool.examples[choose.selectedIndex].words.map(w=>w.length));
    }
    function draw() {
      const {names,words}=tool.examples[choose.selectedIndex];
      el("primeScoreNext").disabled=el("primeScoreFinish").disabled=step===size();
      el("primeScoreReset").disabled=!step;
      el("primeScoreRows").replaceChildren();
      try {
        const totals=words.map((raw,i)=>{
          const word=reverse.checked?[...raw].reverse():raw;
          const used=word.slice(0,step), pos=tool.inspect(used);
          const row=document.createElement("article"), title=document.createElement("strong");
          title.textContent=(i?"Composite":"Prime")+" · "+BigInt(names[i]).toLocaleString("en-US");
          const dial=document.createElement("ol");
          dial.setAttribute("aria-label","Position "+pos);
          for(let j=0;j<4;j++) {
            const slot=document.createElement("li");
            slot.textContent=String(j);
            if(j===pos) slot.setAttribute("aria-current","true");
            dial.append(slot);
          }
          const note=document.createElement("small");
          const next=word[step];
          note.textContent=used.length+" of "+word.length+" factors · "+
            (next?"Next "+next+" (+"+tool.weight(next)+")":"Complete");
          const detail=document.createElement("div");
          if(!used.length) detail.textContent="No factors read yet";
          for(let j=0;j<used.length;) {
            const begin=j;
            while(used[j]===used[begin]) j++;
            detail.append((begin?" × ":"Read ")+used[begin]);
            if(j>begin+1) {
              const exponent=document.createElement("sup");
              exponent.textContent=String(j-begin);
              detail.append(exponent);
            }
          }
          row.append(title,dial,note,detail);
          el("primeScoreRows").append(row);
          return pos;
        });
        const summary=step<size()?"Keep going until both lists end.":
          totals[0]===totals[1]?"Same position. This pair defeats the test.":"Different positions. The test separates this pair.";
        result.textContent=totals.join(" and ")+" · "+summary;
      } catch(err) { result.textContent="Undecided. "+err.message; }
    }
    choose.onchange=el("primeScoreReset").onclick=()=>{ step=0; draw(); };
    reverse.onchange=draw;
    el("primeScoreNext").onclick=()=>{ step++; draw(); };
    el("primeScoreFinish").onclick=()=>{ step=size(); draw(); };
    el("primeScoreTerms").textContent=tool.actions.map((t,i)=>"Move "+i+" := "+t).join("\n");
    draw();
  })();

  (() => {
    const hints=Symbolic.towerHintTools(SK_NUMBERS);
    const first=el("thFirst"), second=el("thSecond");
    for(const n of hints.heights) for(const field of [first,second])
      field.add(new Option(String(n),String(n)));
    first.value="7";
    second.value="11";
    function draw() {
      const grid=el("thSlots");
      grid.replaceChildren();
      for(const id of ["thRead","thSum","thNext","thBound"]) el(id).textContent="";
      try {
        const {a,b,t,bound,output,hint}=hints.run(Number(first.value),Number(second.value));
        el("thBound").textContent="Safe bound    2 × "+t+"² = "+bound+". Prepare positions 0 through "+bound+".";
        for(let i=0;i<=bound;i++){
          const card=document.createElement("li");
          card.textContent=String(i);
          const state=i<a?"discarded":i===a?"selected":"unused";
          card.className=state;
          card.setAttribute("aria-label",i+" "+state);
          grid.append(card);
        }
        el("thRead").textContent="The first tower drops "+a+" arguments. I picks position "+a+
          ", whose wrappers discard the remaining "+(bound-a)+".";
        el("thSum").textContent=a+" + "+b+" = "+output;
        el("thNext").textContent="New hint    φ("+(output+1)+") = "+hint;
      } catch(err) {
        el("thRead").textContent="Undecided. "+err.message;
      }
    }
    first.onchange=second.onchange=draw;
    el("thTerms").textContent=Object.entries(SK_NUMBERS.towerHints).map(([k,v])=>k+" := "+v).join("\n");
    draw();
  })();

  const splitTool = Symbolic.idempotentTools(SK_NUMBERS);
  const splitFirst = el("splitFirst"), splitSecond = el("splitSecond");
  function drawSplits() {
    const probes = [Number(splitFirst.value), Number(splitSecond.value)];
    const pairs = probes.map(e => splitTool.split(30, e));
    const failed = pairs.indexOf(null);
    if (failed >= 0) {
      const e = probes[failed];
      el("splitResult").textContent = e + " squared leaves " + (e*e % 30) + " modulo 30. This residue fails the idempotence test.";
      el("splitCells").textContent = "";
      return;
    }
    const [a,b] = pairs[0];
    const [e] = splitTool.make(a,b);
    el("splitResult").textContent = "Split(30, " + probes[0] + ") gives " + a + " and " + b +
      ". Asking for remainder 0 modulo " + a + " and remainder 1 modulo " + b +
      " recovers " + e + " modulo 30.";
    const cells = splitTool.blocks(30, probes);
    const occupied = cells.filter(b => b > 1).length;
    el("splitCells").textContent = "Products for the four answer pairs (0,0), (0,1), (1,0), (1,1): " +
      cells.join(", ") + ". A 1 marks an empty group. By taking groups together or leaving them out, " +
      "these probes can select " + 2**occupied + " of the 8 possible subsets of {2, 3, 5}.";
  }
  splitFirst.onchange = splitSecond.onchange = drawSplits;
  drawSplits();

  const perfect = Symbolic.perfectTools(SK_NUMBERS);
  const perfectFactor = el("perfectFactor"), perfectTarget = el("perfectTarget");
  function choosePerfect() {
    const q = Number(perfectFactor.value), n = perfect.build(q);
    el("perfectSums").hidden = !n;
    if (!n) {
      el("perfectNumber").textContent = q===15 ? "Rejected: 15 is divisible by 3." :
        "Rejected: 11 + 1 is 12, which is not a power of two.";
      return;
    }
    const h = n/q, recovered = perfect.back(n);
    el("perfectNumber").textContent = "Build(" + q + ") gives " + h + " × " + q + " = " + n +
      ". Reading the odd factor back from " + n + " gives " + recovered + ".";
    perfectTarget.max = n+1;
    perfectTarget.value = h===2 ? q : 2*q;
    const sum = xs => xs.length ? xs.join(" + ") : "0 (empty selection)";
    function draw() {
      const x = perfectTarget.valueAsNumber;
      if (!Number.isInteger(x) || x<0 || x>n+1) {
        el("perfectSelections").textContent = "Choose a whole number from 0 through " + (n+1) + ".";
        el("perfectExchange").textContent = "";
        return;
      }
      const sets = perfect.selections(h,q,x);
      el("perfectSelections").textContent = sets.length ? "Ways to make " + x + ": " + sets.map(sum).join(" or ") + "." :
        "No selection reaches " + x + ". The entire deck adds up to " + n + ".";
      if (sets.length===2) {
        let j = x/q, t = 0;
        while (j%2===0) { j/=2; t++; }
        const rule = perfect.exchange(q,t);
        el("perfectExchange").textContent = "After cancelling shared divisors: " +
          rule.single + " = " + sum(rule.cards) + ".";
      } else {
        el("perfectExchange").textContent = sets.length ? "This selection is unique." : "";
      }
    }
    perfectTarget.oninput = draw;
    el("perfectNext").onclick = () => {
      const next = Math.floor((perfectTarget.valueAsNumber || 0)/q)+1;
      perfectTarget.value = (next>=1 && next<h ? next : 1)*q;
      draw();
    };
    draw();
  }
  perfectFactor.onchange = choosePerfect;
  choosePerfect();

  (() => {
    const tool = Symbolic.factorialFiberTools(SK_NUMBERS);
    const a=el("fiberA"), b=el("fiberB"), n=el("fiberIndex");
    for (const i of tool.layer) for (const sel of [a,b]) sel.add(new Option(i,i));
    for (let m=3;m<=33;m++) n.add(new Option(m,m));
    b.value="10";
    n.value="16";
    function tile(label,text,style) {
      const cell=document.createElement("div"), title=document.createElement("strong");
      title.textContent=label;
      cell.append(title,text);
      cell.className=style;
      return cell;
    }
    function compare() {
      const x=+a.value, y=+b.value, {t,trace}=tool.compare(x,y);
      el("fiberAnswer").textContent=t ? "First difference at ×"+t : "Identical inputs · always equal";
      el("fiberTrace").replaceChildren(...trace.map(([i,l,r])=>
        tile("×"+i,l+"! and "+r+"!",l===r ? "" : "different")));
      el("fiberWhy").textContent=t ?
        "At ×"+t+", "+x*t+" first divides "+trace.at(-1)[1]+"! and "+y*t+
        " first divides "+trace.at(-1)[2]+"!. Only one still divides 120." :
        "Both products are equal for every multiplier. The first eight are shown.";
    }
    function hardest() {
      const m=+n.value, cells=[];
      for (let i=Math.max(3,m-1);i<=Math.min(33,m+1);i++) {
        const {p,e,value}=tool.last(i);
        cells.push(tile("m = "+i,p+"^"+e+" = "+value.toLocaleString("en-US"),i===m ? "selected" : ""));
      }
      el("fiberLast").replaceChildren(...cells);
    }
    a.onchange=b.onchange=compare;
    n.onchange=hardest;
    el("fiberTerms").textContent=tool.terms;
    compare();
    hardest();
  })();

  const zeroTool = Symbolic.factorialZeroTools(SK_NUMBERS);
  const zerosBase = el("zerosBase"), zerosTarget = el("zerosTarget");
  for (const b of [2,3,4,5,6,8,10,12,15,20,30,40,60,120]) zerosBase.add(new Option(b,b));
  for (let t=0; t<=8; t++) zerosTarget.add(new Option(t,t));
  zerosBase.value = "10";
  zerosTarget.value = "5";
  function drawZeros() {
    const base = Number(zerosBase.value), target = Number(zerosTarget.value);
    const {lo,hi,before,at,rows,prime,first} = zeroTool.inspect(base,target);
    el("zerosAnswer").textContent = lo===hi ? "No factorial has exactly " + target + " trailing zeros in this base." :
      lo+1===hi ? "Only " + lo + "! has the requested count." :
      "Every factorial from " + lo + "! through " + (hi-1) + "! has the requested count.";
    const reading = (n,z) => n + "! has " + z + " trailing " + (z===1 ? "zero" : "zeros");
    el("zerosJump").textContent = (lo ? reading(lo-1,before) + ". " : "") + reading(lo,at) + ".";
    el("zerosFactors").replaceChildren(...rows.map(row=>{
      const li = document.createElement("li");
      li.textContent = "Prime power " + row.p + "^" + row.a + ": first indices " + row.lo + " and " + row.hi +
        ". Greedy digits for " + (row.a*target) + " factors of " + row.p + ": [" + row.digits.join(", ") + "].";
      return li;
    }));
    el("zerosClass").textContent = prime ?
      "The first trailing zero appears at " + first + "!, with prime index " + prime +
      ". This base gives exactly the same count as base " + prime + " on every factorial." :
      "The first trailing zero appears at " + first + "!, whose index is composite. No prime base has this same sequence of counts.";
  }
  zerosBase.onchange = zerosTarget.onchange = drawZeros;
  drawZeros();

  const patience = Symbolic.patienceTools(SK_NUMBERS);
  const patienceExample = el("patienceExample");
  function showPatience(deck) {
    const {ranks,positions,fewest,most} = patience.deal(deck);
    const piles = [];
    ranks.forEach((r,i) => (piles[r-1] ??= []).push(deck[i]));
    el("patienceDeck").textContent = "Cards: [" + deck.join(", ") + "]. Pile numbers: [" + ranks.join(", ") + "].";
    el("patiencePiles").textContent = piles.length ? piles.map((p,i) =>
      "Pile " + (i+1) + ": [" + p.join(", ") + "]").join(" · ") + ". A strictly increasing selection can use each pile at most once." : "There are no piles.";
    el("patienceWitness").textContent = "Positions [" + positions.join(", ") + "] give values [" +
      positions.map(i=>deck[i-1]).join(", ") + "], reaching the upper bound of " + piles.length + ".";
    el("patienceBounds").textContent = "Minimum number of longest selections: " + fewest +
      ". Maximum: " + most + ". Different choices of positions count separately.";
    const selections = [];
    function collect(start, chosen) {
      if (chosen.length === positions.length) {
        selections.push("[" + chosen.join(", ") + "]");
        return;
      }
      for (let i=start; i<deck.length; i++) {
        if (ranks[i] === chosen.length+1 && (!chosen.length || deck[chosen.at(-1)-1] < deck[i]))
          collect(i+1,[...chosen,i+1]);
      }
    }
    collect(0,[]);
    el("patienceChoices").textContent = "On this deck: " + selections.length +
      (selections.length===1 ? " selection. Positions: " : " selections. Positions: ") + selections.join(" · ") + ".";
    el("patienceFew").onclick = () => showPatience(patience.sparse(ranks));
    el("patienceMany").onclick = () => showPatience(ranks);
  }
  patienceExample.onchange = () => showPatience(patienceExample.value ? patienceExample.value.split(",").map(Number) : []);
  patienceExample.onchange();

  const parking = Symbolic.parkingTools(SK_NUMBERS);
  function parkingInputs(ids, lo, hi, initial, draw) {
    const inputs = ids.map(el);
    inputs.forEach((input,i) => {
      for (let x=lo; x<=hi; x++) input.add(new Option(x,x));
      input.value = initial[i];
      input.onchange = render;
    });
    function render() { draw(inputs.map(input=>Number(input.value))); }
    render();
  }
  parkingInputs(["parkFirst","parkSecond","parkThird"],1,3,[2,2,2],prefs => {
    const lost = parking.losses(prefs);
    if (!lost) {
      el("parkLosses").textContent = "All three cars park.";
      return;
    }
    const first = [1,2,3].find(j => prefs.filter(x=>x>=j).length-(4-j)===lost);
    const cars = prefs.filter(x=>x>=first).length;
    el("parkLosses").textContent = "Cars left without a space: " + lost + ". From space " + first +
      " to the end, " + cars + " cars compete for " + (4-first) + ((4-first)===1 ? " space." : " spaces.");
  });
  parkingInputs(["parkOffsetTwo","parkOffsetThree"],0,3,[3,3],digits => {
    const prefs = parking.decode(digits), check = parking.code(prefs);
    el("parkDecoded").textContent = "Successful preferences: [" + prefs.join(", ") +
      "]. Reading their offsets back gives [" + check.join(", ") + "].";
  });

  const colex = Symbolic.colexTools(SK_NUMBERS);
  const colexLayer = el("colexLayer"), colexBudget = el("colexBudget");
  const colexTriples = Array.from({length:10},(_,i) => colex.decode(5,3,i));
  const colexBoxes = colexTriples.map(xs => {
    const label = document.createElement("label"), box = document.createElement("input");
    box.type = "checkbox";
    label.append(box," {" + xs.join(", ") + "}");
    el("colexSets").append(label);
    box.onchange = drawColex;
    return box;
  });
  function drawColex() {
    const q = Number(colexLayer.value), name = q === 2 ? "pairs" : "single labels";
    const selected = colexTriples.filter((_,i)=>colexBoxes[i].checked), faces = new Set();
    for (const xs of selected) {
      for (let j=0; j<3; j++) faces.add(q === 1 ? String(xs[j]) : xs.filter((_,i)=>i!==j).join(","));
    }
    const m = selected.length, result = colex.minimum(6,3,q,m);
    el("colexCount").textContent = "Selected triples: " + m + ". Distinct " + name + ": " + faces.size +
      ". Minimum for this many triples: " + result.size + ".";
    const faceName = q === 2 ? "pair" : "label";
    el("colexFrontier").textContent = "Adding {" + result.nextSet.join(", ") +
      "} after the colex prefix of length " + m + " introduces " + result.gain + " new " + faceName +
      (result.gain === 1 ? "." : "s.") +
      (m === 10 ? " This next triple needs a sixth label." : "");
  }
  function drawColexBudget() {
    const q = Number(colexLayer.value), allowed = Number(colexBudget.value);
    el("colexCapacity").textContent = "Greatest possible number of triples: " + colex.capacity(6,3,q,allowed) + ".";
  }
  function chooseColexLayer() {
    const pairs = colexLayer.value === "2";
    el("colexUnit").textContent = pairs ? "pairs" : "single labels";
    colexBudget.replaceChildren();
    for (let s=0; s<=(pairs ? 10 : 5); s++) colexBudget.add(new Option(s,s));
    colexBudget.value = pairs ? "7" : "4";
    drawColex();
    drawColexBudget();
  }
  el("colexCompact").onclick = () => {
    const m = colexBoxes.filter(box=>box.checked).length;
    colexBoxes.forEach((box,i)=>box.checked = i<m);
    drawColex();
  };
  function chooseColexFan() {
    colexBoxes.forEach((box,i)=>box.checked = colexTriples[i][0]===0 && colexTriples[i][1]===1);
    drawColex();
  }
  el("colexFan").onclick = chooseColexFan;
  colexBudget.onchange = drawColexBudget;
  colexLayer.onchange = chooseColexLayer;
  chooseColexFan();
  chooseColexLayer();

  const chipTools = Symbolic.chipPathTools(SK_NUMBERS);
  const chipStart = Array.from(el("chipStart").querySelectorAll("input"));
  const chipSite = el("chipSite"), chipCount = el("chipCount");
  for (let i=0; i<=16; i++) chipCount.add(new Option(i + (i === 1 ? " chip" : " chips"), i));
  chipCount.value = "6";

  function chipTrace(source, rightFirst) {
    const row = source.slice(), moves = [];
    while (row.some(count => count >= 2)) {
      const i = rightFirst ? row.length-1-row.slice().reverse().findIndex(x => x >= 2) :
        row.findIndex(x => x >= 2);
      row[i] -= 2;
      if (i > 0) row[i-1]++;
      if (i < row.length-1) row[i+1]++;
      moves.push(i+1);
    }
    return (moves.join(" → ") || "no firings") + ". Ending [" + row.join(", ") + "].";
  }

  function compareChipPrograms() {
    if (!el("chipPrograms").open) return;
    const pairs = [[[1,1],[2]], [[2,2],[1,3]], [[1,2],[3]]];
    const holes = chipStart.flatMap((box,j) => box.checked ? [] : [j+1]);
    const [a,b] = pairs[Number(el("chipPair").value)].map(word => chipTools.inspect(chipStart.length,word,holes));
    const boardText = empty => "[" + chipStart.map((_,j) => Number(!empty.includes(j+1))).join(", ") + "]";
    el("chipOnStart").textContent = "On the chosen starting board: " + boardText(a.onStart) + " and " + boardText(b.onStart) + ".";
    el("chipOnEmpty").textContent = "On the empty board: " + boardText(a.onEmpty) + " and " + boardText(b.onEmpty) + ". " +
      (String(a.onEmpty) === String(b.onEmpty) ? "The programs agree on every stable board." : "These programs are distinguishable.");
  }
  el("chipPair").onchange = compareChipPrograms;
  el("chipPrograms").ontoggle = compareChipPrograms;
  function drawChips() {
    const n = chipStart.length, i = Number(chipSite.value), t = Number(chipCount.value);
    const source = chipStart.map(box => Number(box.checked));
    const holes = source.flatMap((v,j) => v ? [] : [j+1]);
    const afterDrop = i ? chipTools.drop(n,i,holes) : holes;
    const ending = chipTools.skip(n,t,afterDrop), delay = chipTools.wait(afterDrop);
    const row = source.map((_,j) => Number(!ending.includes(j+1)));
    el("chipEnding").textContent = "Stable board   [" + row.join(", ") + "]";
    el("chipTime").textContent = "After the optional first drop, this board needs " + delay +
      " more left-end drops to have at most one empty cell. " +
      (t < delay ? "It still has " + ending.length + " empty cells." :
        ending.length ? "Its empty cell is now " + ending[0] + "." : "All four cells are now full.");
    const threshold = n*(n-1)/2, least = chipTools.canonical(threshold,n,t);
    el("chipCycle").textContent = t === least ?
      t + " is the shortest number of left-end drops with this effect on every four-cell board." :
      t + " left-end drops have the same effect as " + least + " on every four-cell board.";
    if (i) source[i-1]++;
    source[0] += t;
    el("chipLeftTrace").textContent = "Leftmost first: " + chipTrace(source,false);
    el("chipRightTrace").textContent = "Rightmost first: " + chipTrace(source,true);
    compareChipPrograms();
  }
  for (const control of [...chipStart, chipSite, chipCount]) control.onchange = drawChips;
  drawChips();

  const twins = Symbolic.powerTwinTools(SK_NUMBERS);
  const pwExample = el("pwExample"), pwDegree = el("pwDegree"), pwCancel = el("pwCancel");
  let pwRaw, pwPolynomial, pwGap, pwRows;
  function probeTwins() {
    const [left,right] = twins.moments(pwRows, Number(pwDegree.value));
    const label = pwDegree.options[pwDegree.selectedIndex].text;
    el("pwResult").textContent = label + ": " + left + " on the left and " + right + " on the right. " +
      (left === right ? "This reading agrees." : "The readings differ by " + Math.abs(left-right) + ".");
  }
  function showTwinRows() {
    pwRows = pwCancel.checked ? [1,-1].map(sign => pwPolynomial.flatMap((v,i) =>
      Array(Math.max(sign*v,0)).fill(i))) : pwRaw;
    el("pwLeft").textContent = "Left   [" + pwRows[0].join(", ") + "]";
    el("pwRight").textContent = "Right  [" + pwRows[1].join(", ") + "]";
    probeTwins();
  }
  function chooseTwins() {
    if (pwExample.value === "other") {
      pwRaw = [[0,6,11],[2,3,12]];
      pwGap = "These triples agree on count, sum and squares. Their first different reading is the sum of cubes.";
    } else {
      const shifts = pwExample.value.split(",").map(Number);
      const made = twins.make(shifts);
      pwRaw = made.rows;
      pwGap = "Computed from the shifts alone: the first separating power is " + made.order +
        ", with a difference of " + made.difference + ".";
    }
    pwPolynomial = twins.coefficients(pwRaw);
    const found = twins.recover(pwPolynomial);
    el("pwRecovered").textContent = found === null ?
      "No multiset of positive shifts from the stated seed produces this difference. The equal-square identity still holds." :
      "Reading just the excess copies on each side recovers the shifts " + found.join(", ") + ", up to order.";
    el("pwGap").textContent = pwGap;
    showTwinRows();
  }
  pwExample.onchange = chooseTwins;
  pwCancel.onchange = showTwinRows;
  pwDegree.onchange = probeTwins;
  chooseTwins();

  const windows = Symbolic.windowFiberTools(SK_NUMBERS);
  const wfLayout = el("wfLayout"), wfStart = el("wfStart"), wfLength = el("wfLength"), wfValue = el("wfValue");
  windows.layouts.forEach(({n, widths}, i) => {
    wfLayout.add(new Option(n + " places · " + (widths.length === 1 ? "width " : "widths ") + widths.join(" and "), i));
  });
  wfLayout.value = "2";
  let wfInputs, wfSolution, wfRange;
  function setRange(select, low, high, selected) {
    select.replaceChildren();
    for (let i = low; i <= high; i++) select.add(new Option(i, i));
    select.value = String(Math.max(low, Math.min(high, selected)));
  }
  function showWindowTotal() {
    const x = Number(wfValue.value);
    let matches;
    try {
      matches = wfRange.matches(x);
    } catch (error) {
      if (!String(error.message).startsWith("Unknown:")) throw error;
      el("wfPrediction").textContent = "The conditional count exceeded the SK reduction budget.";
      return;
    }
    el("wfPrediction").textContent = (wfRange.low === wfRange.high ? "Only " + wfRange.low + " is possible. " :
      "Every integer from " + wfRange.low + " to " + wfRange.high + " is possible. ") +
      matches + (matches === 1 ? " circle gives " : " circles give ") + "the proposed total " + x + ".";
  }
  function chooseWindow() {
    wfRange = wfSolution.predict(Number(wfStart.value)-1, Number(wfLength.value));
    setRange(wfValue, Math.max(0, wfRange.low-1), wfRange.high+1, wfRange.low);
    showWindowTotal();
  }
  function readWindows() {
    const layout = windows.layouts[Number(wfLayout.value)];
    const rows = wfInputs.map(row => row.map(input => Number(input.value)));
    try {
      wfSolution = windows.run(layout, rows);
    } catch (error) {
      if (!String(error.message).startsWith("Unknown:")) throw error;
      wfSolution = null;
      el("wfMore").hidden = true;
      el("wfAnswer").textContent = "Undetermined within the SK reduction budget.";
      return;
    }
    el("wfMore").hidden = !wfSolution;
    if (!wfSolution) {
      el("wfAnswer").textContent = "No circle of nonnegative whole numbers gives these readings.";
      return;
    }
    const {base, count, slack} = wfSolution, d = layout.classes;
    const example = base.map((b, i) => b + (i%d === 0 ? slack : 0));
    el("wfAnswer").textContent = count === 1 ? "One circle fits: [" + example.join(", ") + "]." :
      count + " circles fit. One example: [" + example.join(", ") + "].";
    el("wfFamily").textContent = "Base: [" + base.join(", ") + "]. " + (d === 1 ?
      "Add " + slack + " to every position." :
      "Choose " + d + " nonnegative offsets adding up to " + slack +
      ". Repeat these offsets around the circle and add them to the base.");
    chooseWindow();
  }
  function resetWindowReadings() {
    const {n, widths} = windows.layouts[Number(wfLayout.value)], panel = el("wfRows");
    panel.replaceChildren();
    wfInputs = widths.map(k => {
      const group = document.createElement("fieldset"), legend = document.createElement("legend");
      legend.textContent = "Width " + k + " · sum starting at each position";
      const line = document.createElement("div");
      line.className = "logicInputs";
      group.append(legend, line);
      panel.append(group);
      return Array.from({length:n}, (_, i) => {
        const label = document.createElement("label"), input = document.createElement("select");
        label.append(String(i+1), input);
        input.setAttribute("aria-label", "Width " + k + ", position " + (i+1));
        const initial = n === 3 ? 1 : n === 4 ? [1,2,3,2][i] : k === 2 ? 3 : 4 + i%2;
        setRange(input, 0, 6, initial);
        input.onchange = readWindows;
        line.append(label);
        return input;
      });
    });
    setRange(wfStart, 1, n, 1);
    setRange(wfLength, 1, n, n === 6 ? 3 : 1);
    readWindows();
  }
  wfLayout.onchange = el("wfReset").onclick = resetWindowReadings;
  wfStart.onchange = wfLength.onchange = chooseWindow;
  wfValue.onchange = showWindowTotal;
  resetWindowReadings();

  const domino = Symbolic.dominoStripTools(SK_NUMBERS);
  const dtBoard = el("dtBoard"), dtWidth = el("dtWidth"), dtLeft = el("dtLeft"), dtRight = el("dtRight");
  let dtHoles, dtStrip;
  const endNames = ["Neither square", "Top square", "Bottom square", "Both squares"];
  for (const input of [dtLeft, dtRight]) {
    endNames.forEach((name, index) => input.add(new Option(name, index)));
    input.value = "0";
  }
  function showDominoBoundary() {
    const count = dtStrip.entry(Number(dtLeft.value), Number(dtRight.value));
    el("dtBoundary").textContent = count + (count === 1 ? " tiling fits" : " tilings fit") + " the reserved ends.";
  }
  function countDominoStrip() {
    dtStrip = domino.inspect(dtHoles);
    el("dtCounts").textContent = "Open strip: " + dtStrip.open + "   Cylinder: " + dtStrip.ring +
      "   Half-twist: " + dtStrip.twist;
    el("dtRestore").disabled = dtHoles.every(mask => mask === 0);
    showDominoBoundary();
  }
  function makeDominoBoard() {
    const n = Number(dtWidth.value);
    dtHoles = Array(n).fill(0);
    dtBoard.replaceChildren();
    dtBoard.style.gridTemplateColumns = "repeat(" + n + ", minmax(0, 1fr))";
    for (let row = 0; row < 2; row++) for (let col = 0; col < n; col++) {
      const square = document.createElement("button"), bit = 1 << row;
      square.type = "button";
      square.setAttribute("aria-label", (row === 0 ? "Top" : "Bottom") + " square in column " + (col + 1));
      square.setAttribute("aria-pressed", "false");
      square.textContent = "·";
      square.onclick = () => {
        dtHoles[col] ^= bit;
        const removed = Boolean(dtHoles[col] & bit);
        square.setAttribute("aria-pressed", String(removed));
        square.textContent = removed ? "×" : "·";
        countDominoStrip();
      };
      dtBoard.append(square);
    }
    countDominoStrip();
  }
  dtWidth.onchange = el("dtRestore").onclick = makeDominoBoard;
  dtLeft.onchange = dtRight.onchange = showDominoBoundary;
  makeDominoBoard();

  const balance = Symbolic.balanceWeightTools(SK_NUMBERS);
  const bwKit = el("bwKit"), bwLoss = el("bwLoss"), bwTarget = el("bwTarget");
  const selectedWeights = () => bwKit.value.split(",").map(Number);
  const availableWeights = () => selectedWeights().filter((_, i) => i !== Number(bwLoss.value));
  function showPlacement() {
    const x = Number(bwTarget.value), plan = balance.placement(availableWeights(), x);
    if (plan === null) {
      el("bwPlan").textContent = "No placement balances an object of weight " + x + ".";
      return;
    }
    const pan = sign => plan.filter(([side]) => side === sign).map(([, w]) => w).join(" + ") || "0";
    el("bwPlan").textContent = "Left: object (" + x + ") + " + pan("left") +
      ". Right: " + pan("right") + ". Unused weights: " + (pan("off") === "0" ? "none" : pan("off")) + ".";
  }
  function showAvailable() {
    const weights = availableWeights(), sum = weights.reduce((a, b) => a + b, 0);
    const current = bwTarget.value === "" ? 2 : Number(bwTarget.value);
    bwTarget.replaceChildren();
    for (let i = 0; i <= sum + 1; i++) bwTarget.add(new Option(i, i));
    bwTarget.value = String(Math.min(current, sum + 1));
    const here = balance.complete(weights, 0), robust = balance.complete(selectedWeights(), 1);
    el("bwCoverage").textContent = (here ? "Available pieces cover every integer from 0 to " + sum :
      "Available pieces skip at least one integer between 0 and " + sum) +
      ". " + (robust ? "Every single loss leaves full coverage through the surviving total." :
        "Some single loss leaves a gap below the surviving total.");
    showPlacement();
  }
  function changeWeightKit() {
    const weights = selectedWeights();
    bwLoss.replaceChildren(new Option("None", -1));
    weights.forEach((w, i) => bwLoss.add(new Option("Piece " + (i + 1) + " · weight " + w, i)));
    bwLoss.value = "0";
    showAvailable();
  }
  bwKit.onchange = changeWeightKit;
  bwLoss.onchange = showAvailable;
  bwTarget.onchange = showPlacement;
  changeWeightKit();

  const jc=Symbolic.circleOrderTools(SK_NUMBERS);
  const jcSize=el("jcSize"), jcMode=el("jcMode"), jcInput=el("jcInput");
  const jcTarget=el("jcTarget"), jcAfter=el("jcAfter");
  function circleOptions(input,first,last,selected) {
    input.replaceChildren();
    for (let i=first;i<=last;i++) input.add(new Option(i,i));
    input.value=String(selected);
  }
  function showCircleQuery() {
    const n=Number(jcSize.value), i=Number(jcInput.value);
    const givenTurn=jcMode.value==="turn";
    const j=givenTurn?i:jc.when(n,i), x=givenTurn?jc.pick(n,i):i;
    el("jcAnswer").textContent="Turn "+j+" marks label "+x+
      (j===n?" (the survivor).":".");
    const backward=n-j, odd=2*backward+1, reflected=2*n+1-x;
    let d=odd;
    const chain=[d];
    while (d<=n) { d*=2; chain.push(d); }
    el("jcMirror").textContent=givenTurn?
      backward+" later marks give the odd number "+odd+". Double until above "+n+": "+
        chain.join(" → ")+". Reflect: "+(2*n+1)+" − "+d+" = "+x+".":
      "Reflect: "+(2*n+1)+" − "+x+" = "+reflected+". Remove factors of two: "+
        chain.reverse().join(" → ")+". The odd result "+odd+" means "+backward+" later marks.";
    const live=Array.from({length:n},(_,k)=>k+1), order=[];
    while (live.length) { live.push(live.shift()); order.push(live.shift()); }
    el("jcOrder").textContent="Circle replay: "+order.join(" → ")+".";
  }
  function setCircleSize() {
    const n=Number(jcSize.value);
    circleOptions(jcInput,1,n,Math.min(n,Number(jcInput.value)||4));
    showCircleQuery();
  }
  function showCircleSizes() {
    const r=Number(jcAfter.value), x=Number(jcTarget.value), found=jc.sizes(r,x,4);
    el("jcSizes").textContent=found.length===0?"No circle size fits.":
      found.length===1?"Only circle size "+found[0]+" fits.":
      "Infinitely many circle sizes. First four: "+found.join(", ")+", …";
  }
  circleOptions(jcSize,1,8,7); circleOptions(jcTarget,1,11,5); circleOptions(jcAfter,0,4,2);
  jcSize.onchange=setCircleSize;
  jcMode.onchange=jcInput.onchange=showCircleQuery;
  jcTarget.onchange=jcAfter.onchange=showCircleSizes;
  setCircleSize(); showCircleSizes();

  const ptTools=Symbolic.pruferTreeTools(SK_NUMBERS);
  const ptDigits=["ptFirst","ptSecond","ptThird"].map(el), ptEdge=el("ptEdge");
  for (const input of ptDigits) for (let i=1;i<=5;i++) input.add(new Option(i,i));
  ptDigits[2].value="2";
  for (let a=1;a<=5;a++) for (let b=a+1;b<=5;b++) ptEdge.add(new Option(a+"–"+b,[a,b].join(",")));
  ptEdge.value="1,3";
  let ptTree;
  function markTreeEdge() {
    const [a,b]=ptEdge.value.split(",").map(Number);
    const has=ptTree.edges.some(([u,v])=>(a===u && b===v)||(a===v && b===u));
    const family=ptTree.family, hits=ptTree.edgeCount(a,b);
    el("ptShare").textContent="Edge "+a+"–"+b+(has?" is present. ":" is absent. ")+
      "Keeping all five degrees, "+hits+" of "+family+" possible trees contain this edge.";
    const canvas=el("ptDrawing"), ctx=canvas.getContext("2d");
    // Subtrees occupy consecutive arcs, so two drawn edges never cross.
    const points=[], neighbors=Array.from({length:6},()=>[]);
    for (const [u,v] of ptTree.edges) { neighbors[u].push(v); neighbors[v].push(u); }
    let placed=0;
    function place(v,parent) {
      const angle=(placed++*2/5-.5)*Math.PI;
      points[v-1]=[320+220*Math.cos(angle),180+135*Math.sin(angle)];
      for (const child of neighbors[v]) if (child!==parent) place(child,v);
    }
    place(1,0);
    ctx.clearRect(0,0,canvas.width,canvas.height);
    for (const [u,v] of ptTree.edges) {
      ctx.beginPath();
      ctx.moveTo(...points[u-1]);
      ctx.lineTo(...points[v-1]);
      const marked=Math.min(u,v)===a && Math.max(u,v)===b;
      ctx.strokeStyle=marked?"#5045ba":"#7d879c";
      ctx.lineWidth=marked?9:4;
      ctx.stroke();
    }
    for (const [i,[x,y]] of points.entries()) {
      ctx.beginPath(); ctx.arc(x,y,27,0,Math.PI*2);
      ctx.fillStyle="#fff"; ctx.fill();
      ctx.strokeStyle="#475569"; ctx.lineWidth=3; ctx.stroke();
      ctx.font="bold 32px system-ui"; ctx.fillStyle="#25304a";
      ctx.textAlign="center"; ctx.textBaseline="middle"; ctx.fillText(i+1,x,y);
    }
  }
  function drawPruferWord() {
    ptTree=ptTools.inspect(ptDigits.map(d=>Number(d.value)));
    el("ptEdges").textContent="Edges in decoding order: "+ptTree.edges.map(e=>e.join("–")).join(", ")+".";
    el("ptReading").textContent="Read the edges back in SK: ["+ptTree.recovered.join(", ")+
      "]. Degrees of labels 1 through 5: "+ptTree.degrees.join(", ")+".";
    markTreeEdge();
  }
  for (const digit of ptDigits) digit.onchange=drawPruferWord;
  ptEdge.onchange=markTreeEdge;
  drawPruferWord();

  const hilbert=Symbolic.hilbertFactorTools(SK_NUMBERS);
  const hfCase=el("hfCase"), hfA=el("hfA"), hfB=el("hfB");
  const hfExamples=[[4,3,7,2],[5,2,3,4],[7,2,11,3]];
  hfExamples.forEach(([m,p,q],i)=>hfCase.add(new Option("1 mod "+m+" · primes "+p+", "+q,i)));
  for (const input of [hfA,hfB]) for (let i=0;i<=8;i++) input.add(new Option(i,i));
  function drawHilbertFactors() {
    const [m,p,q]=hfExamples[Number(hfCase.value)], a=Number(hfA.value), b=Number(hfB.value);
    const {period,rows}=hilbert.inspect(m,p,a,b), atoms=[p**period,q**period,p*q];
    const n=p**a*q**b;
    el("hfSummary").textContent=p+"^"+a+" × "+q+"^"+b+" = "+n.toLocaleString("en-US")+
      ". "+p+" has order "+period+" modulo "+m+". "+(rows.length?
      "The possible atom types on these two primes are "+atoms.join(", ")+".":
      "This number leaves remainder "+(n%m)+" and is outside the selected system.");
    el("hfBody").replaceChildren(...rows.map(row=>{
      const tr=document.createElement("tr");
      const product=row.length?row.map(i=>atoms[i]).join(" × "):"1 (empty product)";
      for (const text of [product,row.length]) {
        const td=document.createElement("td"); td.textContent=text; tr.append(td);
      }
      return tr;
    }));
  }
  hfCase.onchange=()=>{
    hfA.value=hfB.value=String(hfExamples[Number(hfCase.value)][3]);
    drawHilbertFactors();
  };
  hfA.onchange=hfB.onchange=drawHilbertFactors;
  hfCase.onchange();

  const lampTools=Symbolic.divisorLampTools(SK_NUMBERS);
  const lampBoard=el("lampBoard"), lampExample=Array.from({length:16},(_,i)=>[2,3,4].includes(i+1));
  let lamps=lampExample.slice();
  const lampButtons=lamps.map((_,i)=>{
    const button=document.createElement("button");
    button.type="button";
    button.textContent=String(i+1);
    button.setAttribute("aria-label","Lamp "+(i+1));
    button.onclick=()=>{lamps[i]=!lamps[i]; showLamps();};
    lampBoard.append(button);
    return button;
  });
  const lampChain=el("lampChain");
  function showChain() {
    if(!lampChain.open) return;
    const rows=[lamps,...lampTools.chains(lamps)];
    const names=["Original", "Changed", "Local step", "Changed back"];
    el("lampSteps").textContent=rows.map((row,i)=>
      names[i]+"   "+(row.flatMap((v,j)=>v?[j+1]:[]).join(", ")||"none")).join("\n");
  }
  lampChain.ontoggle=showChain;
  const lampCuts=el("lampCuts"), lampPrime=el("lampPrime");
  function showCuts() {
    if(!lampCuts.open) return;
    const p=Number(lampPrime.value);
    const rows=[lamps,...lampTools.cutoff(lamps,p)];
    const names=["Input","Encoded","Step × "+p,"Decoded"];
    el("lampCutRows").textContent=rows.map((row,i)=>
      names[i]+"   "+(row.flatMap((v,j)=>v?[j+1]:[]).join(", ")||"none")).join("\n");
  }
  lampCuts.ontoggle=lampPrime.onchange=showCuts;
  function showLamps() {
    showCuts();
    showChain();
    lampButtons.forEach((button,i)=>button.setAttribute("aria-pressed",String(lamps[i])));
    const labels=lamps.flatMap((on,i)=>on?[i+1]:[]);
    const period=lampTools.period(lamps);
    el("lampResult").textContent=(labels.length?"Lit: "+labels.join(", ")+".":"All lamps are dark.")+
      " First return after "+period+(period===1?" pass.":" passes.");
  }
  el("lampForward").onclick=()=>{lamps=lampTools.pass(lamps); showLamps();};
  el("lampUndo").onclick=()=>{lamps=lampTools.pass(lamps,true); showLamps();};
  el("lampClear").onclick=()=>{lamps.fill(false); showLamps();};
  el("lampReset").onclick=()=>{lamps=lampExample.slice(); showLamps();};
  showLamps();

  const fairDraw=Symbolic.fairDrawTools(SK_NUMBERS), tape=el("fdTape");
  function showDraws() {
    const record=tape.value.trim().toUpperCase();
    const valid=/^[HT]*$/.test(record);
    el("fdMessage").textContent=valid?"":"Enter H or T for each toss.";
    const rows=[];
    if (valid) for (const [mode,label] of [["one","One draw"],["twice","Two separate draws"],["joint","One joint pair"]]) {
      const result=fairDraw.draw(mode,record);
      const tr=document.createElement("tr");
      for (const value of [label,result?result.value.join(", "):"More tosses needed",
                           result?record.length-result.unused.length:record.length,result?.unused||"None"]) {
        const td=document.createElement("td");
        td.textContent=value;
        tr.append(td);
      }
      rows.push(tr);
    }
    el("fdRows").replaceChildren(...rows);
  }
  tape.oninput=showDraws;
  showDraws();

  const pathLab=Symbolic.prefixPathTools(SK_NUMBERS), pfLengths=el("pfLengths");
  const pfMode=el("pfMode"), pfCount=el("pfCount");
  pathLab.examples.forEach((ds,i)=>pfLengths.add(new Option(ds.length?ds.join(", "):"Empty list",i)));
  function drawPaths() {
    const ds=pathLab.examples[Number(pfLengths.value)].slice(0,Number(pfCount.value));
    const ordered=pfMode.value==="1", scale=2**Math.max(0,...ds);
    const weight=ds.reduce((v,d)=>v+scale/(2**d),0);
    let prefix=ds.length, rows=pathLab.inspect(ds,ordered);
    while (rows===null) rows=pathLab.inspect(ds.slice(0,--prefix),ordered);
    let text="Requested capacity: "+weight+" of "+scale+". ";
    if (prefix<ds.length) {
      text+="Request "+(prefix+1)+" cannot fit"+(ordered?" in left-to-right order.":".");
    } else {
      text+=prefix ? "All requested paths fit." : "The whole tree is available.";
    }
    el("pfResult").textContent=text;
    el("pfRows").replaceChildren(...ds.map((d,i)=>{
      const tr=document.createElement("tr"), hit=rows[i];
      for (const v of [i+1,d,hit ? (hit.path||"Root") : i===prefix?"Cannot fit":"Unassigned",hit ? hit.n : "—"]) {
        const td=document.createElement("td"); td.textContent=v; tr.append(td);
      }
      return tr;
    }));
  }
  function resetPathCount() {
    const n=pathLab.examples[Number(pfLengths.value)].length;
    pfCount.replaceChildren(...Array.from({length:n+1},(_,k)=>new Option(k,k)));
    pfCount.value=String(n);
    drawPaths();
  }
  pfLengths.onchange=resetPathCount;
  pfMode.onchange=pfCount.onchange=drawPaths;
  resetPathCount();

  const twin=Symbolic.tripleProductTools(SK_NUMBERS), tpSum=el("tpSum");
  const tpChoice=el("tpChoice"), tpRead=el("tpRead");
  [12,13,14,15,16,17,18,19,42,43,85,169].forEach(n=>tpSum.add(new Option(n,n)));
  tpSum.value="13";
  function drawTriples() {
    const n=Number(tpSum.value), i=Number(tpChoice.value), raised=tpRead.value==="1";
    const rows=twin.inspect(n,i,raised), choice=twin.options(n)[i];
    el("tpRows").textContent=rows.map(r=>r.join(" × ")+" = "+r.reduce((a,b)=>a*b,1)).join("\n");
    el("tpResult").textContent=rows.length
      ? (raised?"After adding one, both sums are "+(n+3)+". The products separate the triples.":
        "Both triples sum to "+n+" and have the same product.")
      : "At sum "+n+", every unordered triple has a different product.";
    el("tpSource").textContent=choice
      ? n+" = 6 × "+choice.u+" + 7 × "+choice.t+". Each positive solution here gives a different shared product."
      : "All triples at this small sum were checked in increasing order.";
    tpRead.disabled=!rows.length;
  }
  function selectTripleSum() {
    const choices=twin.options(Number(tpSum.value));
    tpChoice.replaceChildren(...(choices.length
      ? choices.map(({u,t},i)=>new Option("u = "+u+", t = "+t,i))
      : [new Option("Small-sum check",0)]));
    tpChoice.value=String(Math.max(0,choices.length-1));
    tpChoice.disabled=choices.length<2;
    tpRead.value="0";
    drawTriples();
  }
  tpSum.onchange=selectTripleSum;
  tpChoice.onchange=tpRead.onchange=drawTriples;
  selectTripleSum();

  const inspectHooks=Symbolic.coreHookTools(SK_NUMBERS);
  const coreSteps=el("coreSteps"), coreTarget=el("coreTarget");
  for (let i=1;i<=9;i++) coreTarget.add(new Option(i,i));
  coreTarget.value="5";
  function drawCoreHooks() {
    const steps=coreSteps.value.split(", ").map(Number), h=Number(coreTarget.value);
    const {ways,summands,beads,cells}=inspectHooks(steps,h);
    el("coreVerdict").textContent=ways
      ? h+" is forced to be missing. "+h+" = "+summands.join(" + ")+"."
      : h+" can occur. This diagram avoids "+steps.join(" and ")+".";
    el("coreDiagram").replaceChildren(...cells.map(row=>{
      const line=document.createElement("div");
      row.forEach(length=>{
        const cell=document.createElement("span");
        cell.textContent=length;
        if (length===h) cell.className="coreTarget";
        line.append(cell);
      });
      return line;
    }));
    el("coreDetail").textContent=ways
      ? "Every diagram avoiding these lengths also avoids their sums."
      : "First column: "+beads.join(", ")+". Each cell shows its hook length.";
  }
  coreSteps.onchange=coreTarget.onchange=drawCoreHooks;
  drawCoreHooks();

  const rulerReader = Symbolic.rulerTools(SK_NUMBERS);
  const rulerSet = el("rulerSet"), rulerMode = el("rulerMode"), rulerD = el("rulerD");
  function drawRulers() {
    const mode = rulerMode.value, d = Number(rulerD.value);
    const rows = rulerReader.measure(Number(rulerSet.value),mode,d);
    el("rulerTracks").replaceChildren(...rows.map(({marks,hits,count},side) => {
      const row = document.createElement("div"), title = document.createElement("p");
      title.textContent = "Ruler " + (side ? "B" : "A") + " · " + marks.join(", ") +
        " · count " + count;
      const track = document.createElement("div");
      track.className="rulerTrack";
      track.setAttribute("aria-hidden","true");
      track.style.gridTemplateColumns="repeat("+(marks.at(-1)+1)+", minmax(0, 1fr))";
      for (let i=0; i<=marks.at(-1); i++) {
        const tick=document.createElement("span");
        tick.textContent=String(i);
        if (marks.includes(i)) tick.className=hits.includes(i) ? "hit" : "marked";
        track.append(tick);
      }
      row.append(title,track);
      return row;
    }));
    const what = mode==="ends" ? "occupied end positions" : mode==="pair" ? "pair starts" : "triple starts";
    el("rulerResult").textContent="Highlighted "+what+" at d = "+d+". The counts "+
      (rows[0].count === rows[1].count ? "agree." : "distinguish these rulers.");
  }
  function rulerChoices() {
    const width = rulerReader.examples[Number(rulerSet.value)][0].at(-1);
    const limit = rulerMode.value==="pair" ? width : Math.floor(width/2);
    const d = Math.min(Number(rulerD.value)||3,limit);
    rulerD.replaceChildren(...Array.from({length:limit},(_,i)=>new Option(i+1,i+1)));
    rulerD.value=String(d);
    drawRulers();
  }
  rulerSet.onchange = rulerMode.onchange = rulerChoices;
  rulerD.onchange = drawRulers;
  rulerChoices();

  const gameReader = Symbolic.heapProbeTools(SK_NUMBERS), gameInput = el("heapGame");
  const heapChoices = Array.from(el("heapMenu").querySelectorAll("input"));
  function showHeapMenu() {
    const index = Number(gameInput.value);
    const offered = heapChoices.filter(input => input.checked).map(input => Number(input.value));
    const rank = gameReader.rank(index), wins = gameReader.hit(index,offered);
    const yesNo = choices => gameReader.hit(index,choices) ? "yes" : "no";
    el("heapRank").textContent = "The matching single heap has size " + rank +
      ". Adding that heap leaves the next player without a winning strategy.";
    el("heapOutcome").textContent = !offered.length ? "No opening move. The first player loses." :
      wins ? "First player wins: choose heap " + rank + " and pass the losing position to the opponent." :
      "First player loses: every offered heap gives the opponent a winning position.";
    el("heapQuestions").textContent = "Offer {2, 3}: " + yesNo([2,3]) + ". Offer {1, 3}: " +
      yesNo([1,3]) + ". Together the answers identify " + rank + ".";
  }
  gameInput.onchange = showHeapMenu;
  for (const input of heapChoices) input.onchange = showHeapMenu;
  showHeapMenu();

  const liftRun=Symbolic.rootLiftTools(SK_NUMBERS), liftCase=el("liftCase");
  const liftInput=[0,0,0,0,0,1];
  const liftTiles=Array.from({length:8},(_,j)=>{
    const tile=document.createElement(j<6?"button":"output");
    if (j<6) {
      tile.type="button";
      tile.setAttribute("aria-label","Stop roots at residue "+j);
      tile.onclick=()=>{liftInput[j]^=1; drawLiftWord();};
    }
    el("liftGrid").append(tile);
    return tile;
  });
  function drawLiftWord() {
    const {bits,coeff}=liftRun.complete(liftInput);
    liftTiles.forEach((tile,j)=>{
      const stopped=!!bits[j], title=document.createElement("strong"), state=document.createElement("small");
      title.textContent="x = "+j;
      state.textContent=(j>=6?"Inferred · ":"")+(stopped?"both stop":"both lift");
      tile.classList.toggle("stopped",stopped);
      if (j<6) tile.setAttribute("aria-pressed",String(stopped));
      tile.replaceChildren(title,state);
    });
    const terms=coeff.flatMap((c,j)=>c ? [j===0?String(c):(c===1?"":String(c))+(j===1?"x":"(x)"+["","","₂","₃","₄","₅"][j])] : []);
    el("liftPolynomial").textContent="H(x) = "+(terms.join(" + ")||"0")+". At x = 0 through 7 its remainders modulo 16 are "+bits.map(b=>8*b).join(", ")+".";
  }
  function drawLiftCase() {
    const {p,m,a,u,v,roots,candidates}=liftRun.lift(+liftCase.value);
    const outcome=roots.length===p ? "All "+p+" candidates are roots." :
      roots.length ? "Only "+roots[0]+" is a root." : "No candidate is a root.";
    el("liftLocalResult").textContent="Candidates modulo "+(p*m)+" are "+candidates.join(", ")+". "+outcome;
    el("liftSamples").textContent="After dividing by "+m+", the values at "+a+" and "+(a+m)+
      " give digits "+u+" and "+v+" modulo "+p+". Each step adds "+((v-u+p)%p)+" modulo "+p+".";
  }
  liftCase.onchange=drawLiftCase;
  drawLiftCase();
  drawLiftWord();

  const primRoot=Symbolic.primitiveRootTools(SK_NUMBERS);
  const primRootCase=el("primRootCase"), primRootMode=el("primRootMode");
  function showPrimitiveRoot() {
    const {p,a,b,m,n,rows,k,result,cycle,probes,passed}=primRoot.solve(+primRootCase.value,+primRootMode.value);
    const ties=rows.filter(([,i,j])=>i===j).map(([q])=>q);
    el("primRootRule").textContent="Multiplying by "+a+" has period "+m+" and multiplying by "+b+
      " has period "+n+". "+(ties.length ? "Matching positive exponents occur at "+ties.join(", ")+". " :
      "The two periods share no prime with matching positive exponents. ")+"The guaranteed choice is k = "+k+".";
    el("primRootResult").textContent="Multiplying by "+result+" visits "+cycle.length+" of "+(p-1)+
      " nonzero residues modulo "+p+". "+(passed ? "It is a primitive root." : "The orbit closes early.");
    el("primRootCycle").replaceChildren(...[...cycle,1].map((v,j)=>{
      const cell=document.createElement("span");
      cell.textContent=j===cycle.length ? "↩ 1" : String(v);
      if (v===1) cell.className="unit";
      return cell;
    }));
    el("primRootChecks").replaceChildren(...probes.map(([e,r],j)=>{
      const li=document.createElement("li");
      const power=document.createElement("sup");
      power.textContent=e;
      li.append(String(result),power," ≡ "+r+" (mod "+p+"). "+
        (j===0 ? "Returns after a full round." : r===1 ? "Returns early at this exponent." :
          "Rules out every period dividing "+e+"."));
      return li;
    }));
  }
  primRootCase.onchange=primRootMode.onchange=showPrimitiveRoot;
  if ("IntersectionObserver" in window) {
    const watchPrimitiveRoot=new IntersectionObserver(entries=>{
      if (entries.some(e=>e.isIntersecting)) {showPrimitiveRoot();watchPrimitiveRoot.disconnect();}
    });
    watchPrimitiveRoot.observe(el("primitive-roots"));
  } else showPrimitiveRoot();

  const sharedPickRun = Symbolic.sharedPickTools(SK_NUMBERS);
  const sharedPickSize = el("sharedPickSize"), sharedPickLast = el("sharedPickLast");
  for (let x=0;x<=24;x++) sharedPickLast.add(new Option(String(x),String(x)));
  sharedPickLast.value="2";
  function drawSharedPick() {
    const i=sharedPickSize.selectedIndex, x=Number(sharedPickLast.value);
    const {n,term}=SK_NUMBERS.sharedPicks[i], h=n/2;
    const {ids,rows}=sharedPickRun(i,x);
    const table=el("sharedPickTable");
    table.style.setProperty("--sp-cols",2*n-1);
    table.replaceChildren();
    const checks=[];
    for (const [j,{xs,chosen,sum,mean}] of rows.entries()) {
      const name=j===0 ? "A" : "B", label=document.createElement("strong");
      label.textContent=name;
      table.append(label);
      xs.forEach((v,k)=>{
        const cell=document.createElement("span"), pos=document.createElement("small");
        const chosen=ids.includes(k+1);
        pos.textContent=k===xs.length-1 ? "last" : "#"+(k+1);
        if (chosen) cell.className="sharedPickChosen";
        cell.setAttribute("aria-label","Row "+name+", position "+(k+1)+", value "+v+(chosen?", selected":""));
        cell.append(pos,document.createTextNode(String(v)));
        table.append(cell);
      });
      const check=document.createElement("div");
      check.textContent=name+"   ("+chosen.join(" + ")+") / "+n+" = "+sum+" / "+n+" = "+mean;
      checks.push(check);
    }
    el("sharedPickPositions").textContent="SK returns positions "+ids.join(", ")+".";
    el("sharedPickChecks").replaceChildren(...checks);
    const k=(n-x%n)%n;
    el("sharedPickReason").textContent="To cancel "+x+" modulo "+n+", row A needs "+k+
      " of its ones. Row B needs "+(k+h)%n+" copies of "+(h+1)+
      ". The counts are half a turn apart. A single choice of columns achieves both.";
    el("sharedPickCode").textContent="Pick"+n+" = "+term;
    el("sharedPickNext").disabled=x===24;
  }
  sharedPickSize.onchange=sharedPickLast.onchange=drawSharedPick;
  el("sharedPickNext").onclick=()=>{sharedPickLast.selectedIndex++; drawSharedPick();};
  drawSharedPick();

  const intMean = Symbolic.integerMeanTools(SK_NUMBERS);
  const intMeanCase = el("intMeanCase"), intMeanInput = el("intMeanInput");
  intMeanInput.replaceChildren(...Array.from({length:16},(_,i)=>new Option(String(i),String(i))));
  intMeanInput.value = "3";
  function intMeanShow() {
    const i = +intMeanCase.value, x = +intMeanInput.value;
    const {xs,ids,mean,path,slots} = intMean.solve(i,x);
    const pos = [...ids].sort((a,b)=>a-b);
    el("intMeanRow").replaceChildren(...xs.map((v,j)=>{
      const cell=document.createElement("span"), label=document.createElement("small");
      const chosen=pos.includes(j+1), last=j===xs.length-1;
      cell.className = chosen ? "chosen" : "";
      cell.setAttribute("aria-label","Position "+(j+1)+", value "+v+(last?", last":"")+(chosen?", selected":""));
      label.textContent = (last?"last ":"")+"#"+(j+1);
      cell.append(label,document.createTextNode((chosen?"✓ ":"")+v));
      return cell;
    }));
    el("intMeanAnswer").textContent = "Positions "+pos.join(", ")+" give ("+
      pos.map(j=>xs[j-1]).join(" + ")+") / "+ids.length+" = "+mean+".";
    el("intMeanTrace").replaceChildren(...path.map(({old,p,r,c,value,ids:w})=>{
      const li=document.createElement("li");
      li.textContent = (r===null ? "Fixed group. Ignore the incoming "+old+" and send "+value :
        "Divide "+old+" by "+p+". Remainder "+r+" selects an offset of "+c+
        ", giving "+Math.floor(old/p)+" + "+c+" = "+value)+". Carry positions "+w.join(", ")+".";
      return li;
    }));
    el("intMeanCost").textContent = "Stored earlier position labels: "+slots+
      ". Each appearance counts once. This excludes the arithmetic and SK syntax.";
    el("intMeanCode").textContent = intMean.examples[i].term;
  }
  intMeanCase.onchange = intMeanInput.onchange = intMeanShow;
  intMeanShow();

  const harmSum = Symbolic.harmonicTools(SK_NUMBERS), harmSumCase = el("harmSumCase"), harmSumPower = el("harmSumPower");
  el("harmSumCode").textContent = Object.entries(SK_NUMBERS.harmonic).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  function harmSumDraw() {
    const {xs,e,odd,c,value,p,q,count,rest} = harmSum.score(+harmSumCase.value,+harmSumPower.value);
    const exponent = ["","","²","³"][e], n = Math.abs(value);
    el("harmSumSum").textContent = xs.map(x=>"1/"+x+exponent).join(" + ")+" = "+p+"/"+q;
    el("harmSumStrip").replaceChildren(...Array.from({length:n},(_,j)=>{
      const tile = document.createElement("span");
      tile.textContent = "2";
      tile.className = odd ? (j<2 ? "" : "mid") : "den";
      return tile;
    }));
    el("harmSumResult").textContent = (odd ? "Numerator " : "Denominator ")+(odd ? p : q)+
      " = "+Array(n).fill("2").join(" × ")+" × "+rest+".";
    el("harmSumReason").textContent = odd
      ? "The four terms contribute two factors of 2. "+(e%2
          ? "The odd exponent adds the factors of 2 in the midpoint "+c+", giving "+n+" in all."
          : "The exponent is even, so the midpoint "+c+" contributes nothing.")
      : "Only "+xs.find(x=>x%2**count===0)+" contains "+count+" factors of 2. "+
        "Raising it to power "+e+" leaves "+count+" × "+e+" = "+n+" factors of 2 below the fraction bar.";
  }
  harmSumCase.onchange = harmSumPower.onchange = harmSumDraw;
  harmSumDraw();

  const fsRun = Symbolic.fourSquareTools(SK_NUMBERS), fsCase = el("fsCase"), fsOrder = el("fsOrder");
  const fsVec = x => "("+x.join(", ")+")";
  const fsTerm = a => (a<0 ? "("+a+")" : a)+"²";
  el("fsCode").textContent = Object.entries(SK_NUMBERS.fourSquares).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  function fsDraw() {
    const i = +fsCase.value, reverse = fsOrder.getAttribute("aria-pressed")==="true";
    fsOrder.textContent = reverse ? "Restore the order" : "Reverse the product";
    const list = el("fsSteps");
    list.replaceChildren();
    let result;
    if (i<3) {
      const [x,y] = fsRun.examples[i];
      result = fsRun.multiply(x,y,reverse);
      const [first,second] = reverse ? [y,x] : [x,y];
      el("fsInputs").textContent = fsVec(first)+" × "+fsVec(second)+" = "+fsVec(result);
      el("fsNote").textContent = [
        "The inputs both represent 3. Reverse them to switch between three nonzero squares and one.",
        "Both orders give 18. One uses two nonzero squares and the other uses four.",
        "Here reversing the inputs changes a sign. The four square areas stay the same."
      ][i];
    } else {
      const {start,steps,out} = fsRun.descend(i,reverse);
      result = out;
      el("fsInputs").textContent = "Start with "+fsVec(start)+", worth "+fsRun.norm(start)+" = "+
        steps[0].m+" × "+i+". Multipliers: "+[steps[0].m,...steps.map(s=>s.k)].join(" → ")+".";
      for (const {m,x,r,z,k,y} of steps) {
        const li = document.createElement("li");
        const bar = r.map((u,j)=>j ? -u : u);
        const [a,b] = reverse ? [bar,x] : [x,bar];
        li.textContent = "Nearest residues modulo "+m+" give "+fsVec(r)+". Flip the last three signs. "+
          fsVec(a)+" × "+fsVec(b)+" = "+fsVec(z)+". Divide by "+m+" to get "+fsVec(y)+", worth "+k+" × "+i+".";
        list.append(li);
      }
      el("fsNote").textContent = "Each step removes part of the multiplier. The two orders here can differ only in the last sign.";
    }
    const scale = Math.sqrt(fsRun.norm(result));
    el("fsAreas").replaceChildren(...result.map(a=>{
      const cell = document.createElement("div"), tile = document.createElement("span"), label = document.createElement("b");
      tile.style.width = "min("+Math.abs(a)*100/scale+"%, "+Math.abs(a)*84/scale+"px)";
      label.textContent = fsTerm(a)+" = "+a*a;
      cell.append(tile,label);
      return cell;
    }));
    el("fsAnswer").textContent = result.map(fsTerm).join(" + ")+" = "+fsRun.norm(result);
  }
  fsCase.onchange = () => { fsOrder.setAttribute("aria-pressed","false"); fsDraw(); };
  fsOrder.onclick = () => {
    fsOrder.setAttribute("aria-pressed",String(fsOrder.getAttribute("aria-pressed")!=="true"));
    fsDraw();
  };
  fsDraw();

  const wiRun = Symbolic.wilsonTools(SK_NUMBERS), wiStart = el("wiStart"), wiToggle = el("wiToggle");
  wiStart.replaceChildren(...wiRun.us.map(x=>new Option(x,x)));
  el("wiCode").textContent = Object.entries(SK_NUMBERS.wilson).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  function wiDraw() {
    const x = +wiStart.value, y = wiRun.pi.get(x);
    const extra = wiToggle.getAttribute("aria-pressed")==="true";
    wiToggle.textContent = extra ? "Remove inversion" : "Add inversion";
    const output = el("wiResult");
    output.replaceChildren();
    for (const [side,blocks,start,b] of [["Left",wiRun.left,x,8],["Right",wiRun.right,y,7]]) {
      el("wi"+side).replaceChildren(...blocks.map(block=>{
        const box = document.createElement("div");
        box.className = "wiBox";
        box.setAttribute("role","img");
        box.setAttribute("aria-label","Top row "+block.slice(0,2).join(" and ")+", bottom row "+block.slice(2).join(" and "));
        for (const v of block) {
          const dot = document.createElement("span");
          dot.textContent = String(v);
          if (start===v) dot.className = "wiPick";
          box.append(dot);
        }
        return box;
      }));
      const row = document.createElement("p");
      if (extra) {
        const {path,end} = wiRun.walk(b,start);
        row.textContent = side+" · "+path.join(" → ")+"   "+(path.at(-1)===end ? "=" : "≠")+"   B("+start+") = "+end;
      } else {
        row.textContent = side+" · Start at "+start+". Across to "+wiRun.step(2,start)+", vertically to "+wiRun.step(b,start)+".";
      }
      output.append(row);
    }
    el("wiExplain").textContent = extra ?
      "Add the same rule R on both sides. It pairs numbers whose product leaves 1. Follow R → A → R. On the left this always lands where B does. On the right it never does." :
      "The highlighted points correspond. Try adding one more rule to both systems.";
  }
  wiStart.onchange = wiDraw;
  wiToggle.onclick = () => {
    wiToggle.setAttribute("aria-pressed",String(wiToggle.getAttribute("aria-pressed")!=="true"));
    wiDraw();
  };
  wiDraw();

  const cmRun = Symbolic.carmichaelTools(SK_NUMBERS);
  const cmNumber = el("cmNumber"), cmPlan = el("cmPlan"), cmPrime = el("cmPrime");
  let cmData;
  el("cmCode").textContent = Object.entries(SK_NUMBERS.carmichael).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  function cmPreview() {
    const k = +cmPrime.value;
    el("cmResult").textContent = "For "+cmData.primes[k]+", the divisors give ["+cmData.rows[k].join(", ")+
      "]. A 1 means the prime divides g. Check the same answers using its return time.";
  }
  function cmDisplay() {
    const i = +cmNumber.value, j = +cmPlan.value;
    cmData = cmRun.inspect(i,j);
    const {primes,exps,cuts,history,blocks} = cmData;
    el("cmSteps").replaceChildren(...exps.map((e,k)=>{
      const row = document.createElement("tr");
      for (const v of [e,cuts[k],history[k].length]) row.insertCell().textContent = String(v);
      return row;
    }));
    el("cmGroups").textContent = blocks.length+" of "+primes.length+" groups · "+blocks.join(" × ");
    el("cmWhy").textContent = j===0 ? "Every prime gives the same answer at n − 1. Try a different plan." :
      i===2 ? (j===1 ? "At base 2 even the best divisibility chain gives five groups. Once a prime enters, it never leaves. Try three separate exponents." :
      "Each test doubles the group count. Three yes-or-no answers distinguish eight primes, the most possible. Compare the best chain at base 2.") :
      j===1 ? "Doubling never separates primes that first appear together here. Try a mixed chain." :
      "Every prime first appears at a different step. Each exponent divides the next.";
    cmPreview();
  }
  function cmReset() {
    const i = +cmNumber.value;
    const labels = i===2 ? ["Final exponent","Best chain at base 2","Three separate exponents","Other optimal triple"]
      : ["Final exponent","Repeated squaring","Mixed chain"];
    cmPlan.replaceChildren(...labels.map((s,k)=>new Option(s,k)));
    cmPlan.value = "2";
    cmPrime.replaceChildren(...cmRun.plans[i].primes.map((p,k)=>new Option(p,k)));
    cmDisplay();
  }
  cmNumber.onchange = cmReset;
  cmPlan.onchange = cmDisplay;
  cmPrime.onchange = cmPreview;
  el("cmCheck").onclick = () => {
    const k = +cmPrime.value, {t,hits,small} = cmData.replay(k);
    el("cmResult").textContent = "First return modulo "+cmData.primes[k]+" at t = "+t+". "+
      (String(small)===String(cmData.exps) ? "" : "Exponents reduced modulo "+cmData.period+". ")+
      "Mask (Back "+t+") ["+small.join(", ")+"] → ["+hits.join(", ")+"] · agrees with every divisor.";
  };
  cmReset();

  const ctRun = Symbolic.catalanTools(SK_NUMBERS);
  const ctSize = el("ctSize"), ctShape = el("ctShape"), ctEdge = el("ctEdge"), ctQuery = el("ctQuery");
  let ctTrees, ctState, ctBefore;
  const ctLetters = a => a.map(i=>"abcdef"[i]).join("");
  el("ctCode").textContent = Object.entries(SK_NUMBERS.catalan).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  function ctDraw() {
    const n = +ctSize.value;
    const points = Array.from({length:n+1},(_,i)=>{
      const angle = Math.PI/2+(2*i+1)*Math.PI/(n+1);
      return [Math.cos(angle),Math.sin(angle)];
    });
    const pos = (i,r) => points[i].map(x=>120+r*x);
    function tag(name,attrs) {
      const node = document.createElementNS("http://www.w3.org/2000/svg",name);
      for (const [k,v] of Object.entries(attrs)) node.setAttribute(k,v);
      return node;
    }
    const svg = tag("svg",{viewBox:"0 0 240 240",role:"img",
      "aria-label":"Diagonals "+ctState.edges.map(e=>e.join(" to ")).join(", ")});
    svg.append(tag("polygon",{points:points.map((_,i)=>pos(i,89).join(",")).join(" "),
      fill:"#e8e6ff",stroke:"#5c54b5","stroke-width":2}));
    for (const [idx,[a,b]] of ctState.edges.entries()) {
      const [x1,y1]=pos(a,89), [x2,y2]=pos(b,89), selected = idx===+ctEdge.value;
      svg.append(tag("line",{x1,y1,x2,y2,stroke:selected ? "#bd4e12" : "#7066cb","stroke-width":selected ? 4 : 2}));
    }
    points.forEach((_,i)=>{
      const [cx,cy]=pos(i,89), [x,y]=pos(i,107);
      svg.append(tag("circle",{cx,cy,r:3.4,fill:"#392d86"}));
      const label = tag("text",{x,y,"text-anchor":"middle","dominant-baseline":"central",
        fill:"#2e3654","font-size":14,"font-weight":600});
      label.textContent = i;
      svg.append(label);
    });
    el("ctPolygon").replaceChildren(svg);
  }
  function ctAsk() {
    const q = ctQuery.value.split(",").map(Number), [a,b,c] = ctLetters(q);
    const bit = ctState.ask(...q), pattern = bit ? a+"("+b+c+")" : "("+a+b+")"+c;
    const old = ctBefore ? ctBefore.ask(...q) : null;
    el("ctAnswer").textContent = pattern+" gives "+bit+"."+(old===null ? "" : old===bit ?
      " This test cannot see the flip." : " Before the flip it gave "+old+". This test sees the flip.");
  }
  function ctShow(before=null) {
    const n = +ctSize.value;
    ctBefore = before;
    ctState = ctRun.inspect(ctTrees[+ctShape.value],n);
    const {word,fans,edges,recovered,trace} = ctState;
    el("ctWord").textContent = word.map(x=>x ? "(" : ")").join("");
    el("ctCounts").textContent = "["+fans.join(", ")+"]";
    ctEdge.replaceChildren(...edges.map((e,i)=>new Option(e.join("–"),i)));
    if (before) {
      const index = edges.findIndex(e=>!before.edges.some(b=>String(e)===String(b)));
      ctEdge.value = String(index);
      const from = fans.findIndex((v,i)=>v<before.fans[i]), to = fans.findIndex((v,i)=>v>before.fans[i]);
      el("ctChange").textContent = before.recovered+" → "+recovered+". One triangle count moved from vertex "+from+" to vertex "+to+".";
    } else el("ctChange").textContent = ctTrees.length+" groupings. The selected diagonal is orange.";
    ctDraw();
    ctAsk();
    const fixed = (n-1)*(n-2)/2;
    el("ctWhy").textContent = "A fixed test list needs "+fixed+(fixed===1 ? " question" : " questions")+" to distinguish all "+ctTrees.length+
      " groupings. Choosing the next test from earlier answers recovered "+recovered+" in "+trace.length+
      (trace.length===1 ? " question." : " questions.")+" This strategy uses at most "+(2*n-5)+" for this size.";
    el("ctTrace").replaceChildren(...trace.map(([i,j,k,v])=>{
      const item = document.createElement("li");
      item.textContent = ctLetters([i,j,k])+" → "+v+(v ? " · keep the split open" : " · close the group");
      return item;
    }));
  }
  function ctChoose() {
    const n = +ctSize.value;
    ctTrees = ctRun.trees(n);
    ctShape.replaceChildren(...ctTrees.map((t,i)=>new Option(ctRun.name(t),i)));
    ctQuery.replaceChildren();
    for (let k=2;k<n;k++) for (let i=0;i<k;i++) for (let j=i+1;j<k;j++)
      ctQuery.add(new Option(ctLetters([i,j,k]),[i,j,k].join()));
    ctShow();
  }
  ctSize.onchange = ctChoose;
  ctShape.onchange = () => ctShow();
  ctEdge.onchange = ctDraw;
  ctQuery.onchange = ctAsk;
  el("ctFlip").onclick = () => {
    ctShape.value = String(ctRun.flip(ctTrees,+ctSize.value,+ctShape.value,ctState.edges[+ctEdge.value]));
    ctShow(ctState);
  };
  ctChoose();

  const dfRun = Symbolic.differenceTools(SK_NUMBERS);
  const dfPattern = el("dfPattern"), dfMod = el("dfMod");
  let dfData, dfStep = 0;
  el("dfCode").textContent = Object.entries(SK_NUMBERS.differenceClocks).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  function dfPaint() {
    const {states,outputs} = dfData, state = states[dfStep];
    el("dfLights").replaceChildren(...outputs.map((x,i)=>{
      const v = document.createElement("span");
      v.textContent = x;
      v.classList.toggle("dfOn",!!x);
      v.classList.toggle("dfNow",i===dfStep);
      return v;
    }));
    el("dfPhase").textContent = "Step "+dfStep+" of "+outputs.length+" · Light "+(state[0] ? "on" : "off");
    el("dfState").textContent = "State ["+state.join(", ")+"]";
  }
  function dfShow() {
    const word = dfPattern.value, m = +dfMod.value;
    dfData = dfRun(word,m);
    dfStep = 0;
    const {rows,c,repeat} = dfData;
    const box = el("dfResult"), title = document.createElement("strong"), body = document.createElement("p");
    box.classList.toggle("dfRejected",!c);
    el("dfPlayback").hidden = !c;
    if (c) {
      title.textContent = "Least polynomial degree "+(c.length-1)+" · Modulo "+m;
      body.textContent = "Start with ["+c.join(", ")+"]. Add each entry to its right neighbor, using 0 beyond the end. Keep remainders modulo "+m+". The first entry controls the light.";
      dfPaint();
    } else {
      title.textContent = "No integer-valued polynomial for this signal";
      body.textContent = "Row "+repeat+" repeats without ever reaching zero. This rules out every finite polynomial degree. A general SK clock can still play this pattern.";
    }
    box.replaceChildren(title,body);
    el("dfRows").replaceChildren(...rows.map((row,i)=>{
      const line = document.createElement("div"), first = document.createElement("strong");
      first.textContent = row[0];
      line.append(String(i).padStart(2," ")+"  ·  ",first," "+row.slice(1).join(" "));
      return line;
    }));
  }
  function dfChoose() {
    const word = dfPattern.value;
    const mods = word==="01" ? [2,4,6] : word.length===9 ? [3,9] : [2,4];
    const m = mods.includes(+dfMod.value) ? +dfMod.value : mods[0];
    dfMod.replaceChildren(...mods.map(v=>new Option(String(v),v)));
    dfMod.value = String(m);
    dfShow();
  }
  el("dfNext").onclick = () => {
    dfStep = (dfStep+1)%dfData.states.length;
    dfPaint();
  };
  dfPattern.onchange = dfChoose;
  dfMod.onchange = dfShow;
  dfChoose();

  const wyRun = Symbolic.wythoffTools(SK_NUMBERS);
  const wyRow = el("wyRow"), wyTest = el("wyTest"), wyEdit = el("wyEdit");
  const wyList = a => "["+a.indices.join(", ")+"]";
  for (const n of [...Array.from({length:20},(_,i)=>i+1),100,1000,12346])
    wyRow.add(new Option(String(n),n));
  wyRow.value = "8";
  el("wyCode").textContent = Object.entries(SK_NUMBERS.wythoff.terms).map(([k,s]) =>
    k[0].toUpperCase()+k.slice(1)+" = "+s).join("\n\n");
  function wyShow() {
    const n = +wyRow.value, {input,left,right} = wyRun.pair(n);
    const card = (name,a,style) => {
      const box = document.createElement("div"), label = document.createElement("span");
      const num = document.createElement("strong"), indices = document.createElement("code");
      label.textContent = name;
      num.textContent = a.value;
      indices.textContent = wyList(a);
      box.className = style;
      box.append(label,num,indices);
      return box;
    };
    el("wyPair").replaceChildren(card("Row − 1",input,"wyInput"),
      card("First",left,"wyFirst"),card("Second",right,"wySecond"));
    el("wyWhy").textContent = "Positions 0, 1, 2, 3, … stand for 1, 2, 3, 5, and so on. Shift the starting positions up once and add 1 to get "+left.value+
      ". Shift its positions up once more to get "+right.value+". The gap is "+n+".";
  }
  function wyCheck() {
    const z = +wyTest.value, policy = wyEdit.value;
    const {t,original,y,twice,holds} = wyRun.test(z,policy);
    const box = el("wyResult"), title = document.createElement("strong"), body = document.createElement("p");
    box.classList.toggle("wyRejected",!holds);
    title.textContent = "U("+t+") = "+original+" · F("+t+") = "+y;
    body.textContent = (holds ? "Compatible alternative. " : "Rejected candidate. ")+
      "F(F("+t+")) = "+twice+(holds ? " = " : " ≠ ")+t+" + "+y+
      (holds ? "." : " = "+(t+y)+".")+(original===y ? " This label is outside the first column." : "");
    box.replaceChildren(title,body);
  }
  wyRow.onchange = wyShow;
  wyShow();
  wyTest.onchange = wyEdit.onchange = wyCheck;
  wyTest.closest("details").addEventListener("toggle",()=>{
    if (wyTest.options.length) return;
    for (let z=1;z<=12;z++) {
      const {t} = wyRun.test(z,"single");
      wyTest.add(new Option(t+" · label "+z,z));
    }
    wyCheck();
  });

  const readClock = Symbolic.clockTools(SK_NUMBERS);
  const clockCase = el("clockCase"), clockA = el("clockA"), clockB = el("clockB");
  for (const [picker, period, start] of [[clockA, 4, 1], [clockB, 6, 3]]) {
    for (let i = 0; i < period; i++) picker.add(new Option(i, i));
    picker.value = start;
    picker.onchange = showClocks;
  }
  el("clockSK").textContent = SK_NUMBERS.clockMeet.clock;
  el("meetSK").textContent = SK_NUMBERS.clockMeet.meet;
  function showClocks() {
    const pair = clockCase.value === "pair";
    el("clockInputs").hidden = !pair;
    const inputs = pair ? [[+clockA.value, 4], [+clockB.value, 6]] :
      clockCase.value === "three" ? [[1, 2], [2, 3], [1, 4]] : [[1, 2], [0, 2], [1, 3]];
    const answer = readClock(inputs);
    const name = c => c ? "Clock " + c.join(" ") : "Never";
    const ticks = el("clockTicks");
    ticks.replaceChildren();
    for (const offset of [0, 12]) {
      const table = document.createElement("table");
      table.setAttribute("aria-label", "Ticks " + offset + " through " + (offset+11));
      for (const c of [null, ...inputs]) {
        const tr = table.insertRow();
        const label = document.createElement("th");
        label.scope = "row";
        label.textContent = c ? name(c) : "Time";
        tr.append(label);
        for (let t = offset; t < offset+12; t++) {
          const cell = document.createElement(c ? "td" : "th");
          if (!c) cell.scope = "col";
          const hit = c && t % c[1] === c[0];
          const together = answer && t % answer[1] === answer[0];
          cell.textContent = c ? (hit ? "●" : "·") : t;
          if (c) cell.setAttribute("aria-label", hit ? "Rings" : "Silent");
          if (together) cell.className = "together";
          else if (hit) cell.className = "ringing";
          tr.append(cell);
        }
      }
      ticks.append(table);
    }
    const definitions = inputs.map((c, i) => "XYZ"[i] + " = " + name(c)).join("   ");
    const forms = pair ? ["Meet X Y"] : ["Meet (Meet X Y) Z", "B (Meet X) (Meet Y) Z"];
    el("clockAnswer").textContent = definitions + "\n" +
      forms.map(f => f + "  ⇒  " + name(answer)).join("\n") +
      (answer ? "\nFirst " + answer[0] + " · period " + answer[1] : "");
    el("clockWhy").textContent = pair
      ? (answer ? "The two starts have the same parity. The joint schedule repeats every 12 ticks."
                : "One clock rings only on even ticks and the other only on odd ticks. They can never coincide.")
      : (answer ? "Combining the first two clocks gives Clock 5 6. Combining that result with Clock 1 4 gives Clock 5 12."
                : "The first two clocks require opposite parities. Adding a third condition cannot restore a missing tick.");
  }
  clockCase.onchange = showClocks;
  showClocks();

  const fractions = Symbolic.rationalTools(SK_NUMBERS);
  const ratX = el("ratX"), ratY = el("ratY");
  for (const picker of [ratX, ratY]) {
    for (const name of ["1/1", "1/2", "2/1", "2/3", "4/6", "3/2", "3/5", "5/3"])
      picker.add(new Option(name, name));
    picker.onchange = showFractions;
  }
  ratX.value = "1/2";
  ratY.value = "2/1";
  el("ratPathSK").textContent = SK_NUMBERS.rationals.path;
  el("ratJoinSK").textContent = SK_NUMBERS.rationals.join;
  function showFractions() {
    const [x, y] = [ratX, ratY].map(picker => picker.value.split("/").map(Number));
    const u = fractions.inspect(x), v = fractions.inspect(y);
    const walk = el("ratWalk");
    walk.replaceChildren();
    for (const [label, result] of [["X", u], ["Y", v]]) {
      const row = document.createElement("div");
      row.textContent = label + "   1/1";
      let a = 1, b = 1;
      for (const letter of result.word) {
        const arrow = document.createElement("span");
        arrow.textContent = letter + " →";
        if (letter === "L") b += a;
        else a += b;
        row.append(arrow, a + "/" + b);
      }
      if (!result.word) row.append("  (empty path)");
      walk.append(row);
    }
    el("ratRead").textContent = "X in lowest terms gives " + u.reduced.join("/") +
      ". Swap L and R to get " + u.flipped.join("/") +
      ". Count each step instead and you get " + u.depth + ".";
    const joined = (a, b, word) => (word || "empty") + "  →  " + fractions.combine(a, b).join("/");
    el("ratJoin").textContent = "X then Y    " + joined(x, y, u.word + v.word) +
      "\nY then X    " + joined(y, x, v.word + u.word);
    el("ratWhy").textContent = !u.word || !v.word ? "Joining an empty path leaves the other path unchanged."
      : u.word + v.word === v.word + u.word ? "Both orders give the same path here. Try 1/2 and 2/1."
      : "Order changes the result. Ordinary multiplication of fractions would give the same answer both ways.";
  }
  showFractions();

  const readRoot = Symbolic.rootTools(SK_NUMBERS);
  const rootRounds = el("rootRounds");
  el("rootJumpSK").textContent = SK_NUMBERS.rootTwo.jump;
  el("rootTermSK").textContent = SK_NUMBERS.rootTwo.root;
  function showRoot() {
    const {a, b, c, d, e} = readRoot(+rootRounds.value);
    el("rootLo").textContent = a + "/" + b;
    el("rootHi").textContent = c + "/" + d;
    el("rootMinus").textContent = a + "² − 2 × " + b + "² = −1";
    el("rootPlus").textContent = c + "² − 2 × " + d + "² = +1";
    el("rootWidth").textContent = "The gap is exactly 1/" + (b*d) +
      ". Either endpoint is closer than that to √2.";
    el("rootOrder").textContent = "LR first    " + c + "/" + d + "   →   √2\n" +
      "LR last     " + e + "/" + d + "   →   3 − √2\n" +
      c + "/" + d + " + " + e + "/" + d + " = 3";
    el("rootInside").textContent = "No denominator below " + (b+d) +
      " works. Add the top numbers and the bottom numbers separately to get " +
      (a+c) + "/" + (b+d) + ". Its denominator is the smallest possible, " + b + " + " + d + ".";
  }
  rootRounds.onchange = showRoot;
  showRoot();

  const quad = Symbolic.quadraticTools(SK_NUMBERS);
  const quadStart = el("quadStart"), quadFirst = el("quadFirst"), quadSecond = el("quadSecond");
  const quadPairs = [[0,0], [1,0], [0,1], [1,1], [2,1], [3,2], [2,3]];
  function quadName([a,b]) {
    if (!b) return String(a);
    return (a ? a + " + " : "") + (b === 1 ? "" : b) + "√2";
  }
  const quadPair = p => "(" + p.join(", ") + ")";
  quadPairs.forEach((p,i) => {
    if (p[0] && p[1]) quadStart.add(new Option(quadPair(p), i));
    for (const select of [quadFirst, quadSecond]) select.add(new Option(quadName(p), i));
  });
  quadStart.value = "6";
  quadFirst.value = quadSecond.value = "2";
  el("quadTurnSK").textContent = SK_NUMBERS.quadratic.turn;
  el("quadActSK").textContent = SK_NUMBERS.quadratic.act;
  function showTurn() {
    const start = quadPairs[quadStart.value];
    const path = [start, ...quad.twice(start)];
    const route = el("quadRoute");
    route.replaceChildren();
    for (const [label, format] of [["Pair", quadPair], ["Fraction", p => p.join("/")], ["Number a + b√2", quadName]]) {
      const row = document.createElement("div");
      const title = document.createElement("strong");
      title.textContent = label;
      row.append(title, path.map(format).join("   →   "));
      route.append(row);
    }
    el("quadExplain").textContent = "The fraction stays the same after two steps. Both coefficients double, so " +
      quadName(path[2]) + " is twice (" + quadName(start) + ").";
  }
  function showProduct() {
    const p = quadPairs[quadFirst.value], q = quadPairs[quadSecond.value];
    const {sum, product} = quad.combine(p,q);
    const wrap = z => z[0] && z[1] ? "(" + quadName(z) + ")" : quadName(z);
    el("quadAnswer").textContent = wrap(p) + " × " + wrap(q) + " = " + quadName(product) +
      "\nB (Act P) (Act Q) E   ⇒   " + quadPair(product) +
      "\n" + wrap(p) + " + " + wrap(q) + " = " + quadName(sum);
  }
  quadStart.onchange = showTurn;
  quadFirst.onchange = quadSecond.onchange = showProduct;
  showTurn();
  showProduct();

  const qpSelect = el("qpSelect");
  el("qpStays").textContent = SK_NUMBERS.quadraticPrimes.stays;
  el("qpSeek").textContent = SK_NUMBERS.quadraticPrimes.seek;
  function showPrimeChange() {
    const p = +qpSelect.value, result = quad.classify(p);
    const strip = el("qpStrip");
    strip.replaceChildren();
    for (let i = 0; i < 8; i++) {
      const cell = document.createElement("span");
      cell.textContent = i;
      if (i === 3 || i === 5) cell.className = "survives";
      if (i === p%8) cell.setAttribute("aria-current", "true");
      strip.append(cell);
    }
    el("qpRule").textContent = p + " leaves remainder " + (p%8) +
      " on division by 8. Only remainders 3 and 5 preserve primality.";
    el("qpTitle").textContent = result.prime ? p + " remains prime" :
      p === 2 ? "2 splits into two equal factors" : p + " is irreducible but no longer prime";
    el("qpIdentity").hidden = result.prime;
    if (result.prime) {
      el("qpExplain").textContent = "No square leaves remainder 2 on division by " + p +
        ". If a product has both coefficients divisible by " + p +
        ", at least one factor must have both coefficients divisible by " + p + ".";
      return;
    }
    const {x, y, xy, other} = result;
    el("qpIdentity").textContent = p === 2 ? "√2 × √2 = 2" :
      "(" + quadName(x) + ") × (" + quadName(y) + ")\n= " + quadName(xy) +
      "\n= " + p + " × (" + quadName(other) + ")";
    el("qpExplain").textContent = p === 2 ?
      "2 divides the product but neither copy of √2. The new factor √2 is itself prime." :
      "Both coefficients of the product are divisible by " + p +
      ". Each factor on the first line has a coefficient of 1, so neither is divisible by " +
      p + ". All four factors are irreducible.";
  }
  const qpSquare = quad.combine([2,3], [2,3]).product;
  const qpMultiple = quad.combine([1,1], [2,10]).product;
  if (String(qpSquare) !== String(qpMultiple)) throw Error("Square witness failed");
  el("qpSquare").textContent = "(2 + 3√2)² = " + quadName(qpSquare) + " = (1 + √2) × (2 + 10√2)";
  qpSelect.onchange = showPrimeChange;
  showPrimeChange();

  const signedProduct = Symbolic.signedTools(SK_NUMBERS);
  const sqCases = [
    [[1,0,1,0],[0,1,1,0],"A number with a multiplicative inverse is called a unit. Multiplying by √2 − 1 undoes multiplication by 1 + √2."],
    [[1,0,2,0],[0,1,1,0],"Dividing by 1 + √2 means multiplying by its inverse. This exposes the missing factor of 7."],
    [[3,0,1,0],[3,0,0,1],"The two √2 contributions cancel. Both factors are prime when coefficients can be negative."],
    [[3,0,2,0],[3,0,0,2],"The interval step multiplies by 3 + 2√2. Its inverse needs the negative coefficient −2."],
    [[3,0,1,0],[1,0,2,0],"This is 7 × (1 + √2). The second factor is now a unit. Choose the division example to remove it."]
  ];
  const sqRaw = ([a,b,c,d]) => "(" + a + " − " + b + ") + (" + c + " − " + d + ")√2";
  function sqName([a,b,c,d]) {
    const x = a-b, y = c-d;
    if (!y) return String(x);
    const root = (Math.abs(y) === 1 ? "" : Math.abs(y)) + "√2";
    if (!x) return (y < 0 ? "−" : "") + root;
    if (x < 0 && y > 0) return root + " − " + (-x);
    return x + (y < 0 ? " − " : " + ") + root;
  }
  function showSigned() {
    const [p,q,note] = sqCases[el("sqCase").value];
    const extra = Number(el("sqExtra").checked);
    const x = [p[0]+extra,p[1]+extra,p[2],p[3]];
    const {left,right,trimmed} = signedProduct(x,q);
    el("sqInput").textContent = "[" + sqRaw(x) + "] × (" + sqName(q) + ")";
    el("sqFirst").textContent = sqRaw(left);
    el("sqOther").textContent = sqRaw(right);
    el("sqValue").textContent = "(" + sqName(p) + ") × (" + sqName(q) + ") = " + sqName(trimmed);
    el("sqMeaning").textContent = note;
  }
  el("sqMix").textContent = SK_NUMBERS.signed.mix;
  el("sqFlip").textContent = SK_NUMBERS.signed.flip;
  el("sqCase").onchange = el("sqExtra").onchange = showSigned;
  showSigned();

  const countBoxes = Symbolic.boxTools(SK_NUMBERS);
  function showBoxes() {
    const n = +el("boxItems").value, k = +el("boxRequired").value, r = 3-k;
    const {rows,total,old,fewer} = countBoxes(n,k,r);
    const names = el("boxNames"), triangle = el("boxTriangle");
    names.replaceChildren();
    triangle.replaceChildren();
    for (let i = 0; i < 3; i++) {
      const label = document.createElement("span");
      label.textContent = "ABC"[i] + (i < k ? " · required" : " · optional");
      if (i < k) label.className = "required";
      names.append(label);
    }
    const sizes = rows[0].map((_,i) => r+i);
    el("boxStart").textContent = k ?
      "Start with unrestricted counts for " + sizes.join(", ") +
        " boxes, in that order. Each lower entry is the right number above it minus the left." :
      "All three boxes are optional. Each item has three choices.";
    for (const row of rows) {
      const line = document.createElement("div");
      for (const cell of row) {
        const span = document.createElement("span");
        span.textContent = cell.net;
        line.append(span);
      }
      triangle.append(line);
    }
    const {plus,minus} = rows[k][0];
    el("boxHow").textContent = n === 0 ? "There is one empty assignment. It uses no boxes." :
      n < k ? "There are fewer items than required boxes. No assignment can fill them all." :
      "The bottom number counts the assignments that meet every requirement.";
    el("boxSigned").textContent = plus + " − " + minus + " = " + total;
    el("boxLast").textContent = n ? "3 × " + old + " + " + k + " × " + fewer + " = " + total :
      (k ? "Required boxes remain empty → 0" : "No requirements → 1");
    el("boxReason").textContent = !n ? "The recurrence starts here." : !k ?
      "There is no required box to fill for the first time. The last item can go anywhere." :
      "If all required boxes were already used, the last item has 3 choices. Otherwise it must fill the only missing box. Choose which required box that is and keep it out of the earlier assignments.";
  }
  el("boxDiff").textContent = SK_NUMBERS.surjections.diff;
  el("boxFill").textContent = SK_NUMBERS.surjections.fill;
  el("boxItems").onchange = el("boxRequired").onchange = showBoxes;
  showBoxes();

  const periodRows = Symbolic.periodTools(SK_NUMBERS);
  const peNotes = {
    binary:"Shift a repeating two-color sequence by one place. A return after n shifts is determined by the first n colors, so there are 2ⁿ returning states.",
    two:"Each of the six states alternates with a partner. All six return at even steps.",
    three:"Each state belongs to a group of three. All six return at multiples of three.",
    larger:"Take the larger count at each step from the length-2 and length-3 systems. The proposal gives six returns at every multiple of 2 or 3, including step 6.",
    sum:"Keep the systems separate and add their counts. At step 6 all twelve states return. None is returning for the first time."
  };
  function showPeriods() {
    const name = el("peSource").value, n = +el("peStep").value;
    const rows = periodRows(name), row = rows[n-1];
    const earlier = rows.filter(d => d.n < n && n%d.n === 0);
    const invalid = d => d.first < 0 || d.first%d.n !== 0;
    const bad = rows.find(invalid);
    el("peIntro").textContent = peNotes[name];
    const table = el("peTable");
    table.replaceChildren();
    for (const [key,label] of [["n","Step"],["fixed","All returns"],["first","First only"]]) {
      const tr = table.insertRow();
      const title = document.createElement("th");
      title.scope = "row";
      title.textContent = label;
      tr.append(title);
      for (const d of rows) {
        const cell = document.createElement(key === "n" ? "th" : "td");
        if (key === "n") cell.scope = "col";
        cell.textContent = String(d[key]).replace("-", "−");
        if (d.n === n) cell.classList.add("chosen");
        if (key === "first" && invalid(d)) cell.classList.add("impossible");
        tr.append(cell);
      }
    }
    const equation = row.fixed + earlier.map(d => " − " + d.first).join("") + " = " +
      String(row.first).replace("-", "−");
    el("peReadout").textContent = "Step " + n + "     " + equation +
      (invalid(row) ? "     impossible" : "     (" + row.first/n + (row.first === n ? " cycle)" : " cycles)"));
    el("peVerdict").classList.toggle("rejected",Boolean(bad));
    el("peVerdict").textContent = bad ?
      "Rejected at step " + bad.n + ". Six states first return at step 2 and six others at step 3. Step 6 must include all twelve. Taking the larger count leaves room for only six." :
      "Realized by this system. Each cycle of length " + n + " accounts for " + n +
      (n === 1 ? " state." : " states.");
  }
  el("peExact").textContent = SK_NUMBERS.periods.exact;
  el("peTotal").textContent = SK_NUMBERS.periods.total;
  el("peSource").onchange = el("peStep").onchange = showPeriods;
  showPeriods();

  const rootOf = Symbolic.permutationRootTools(SK_NUMBERS);
  const rootData = SK_NUMBERS.permutationRoots;
  const hrTarget = el("hrTarget"), hrChoice = el("hrChoice"), hrMore = el("hrMore");
  const hrLetter = i => String.fromCharCode(65+i);
  function hrCycles(p) {
    const seen = new Set(), parts = [];
    for (let i = 0; i < p.length; i++) {
      if (seen.has(i)) continue;
      const part = [];
      for (let j = i; !seen.has(j); j = p[j]) {
        seen.add(j);
        part.push(hrLetter(j));
      }
      parts.push("(" + part.join(" ") + ")");
    }
    return parts.join(" ");
  }
  function showPermutationRoot() {
    const ex = rootData.examples[+hrTarget.value], count = ex.roots.length;
    const extra = ex.missing.reduce((a,b) => a+b,0);
    const {target,goal,source,root,result,renamed} = rootOf(+hrTarget.value,+hrChoice.value,hrMore.checked);
    el("hrCount").classList.toggle("noRoot",!count);
    el("hrCount").textContent = count ?
      count + (count === 1 ? " square root" : " square roots") + " on the original letters." :
      "No square root on the original letters. At least " + extra + " new states are needed.";
    const routes = el("hrRoutes");
    routes.replaceChildren();
    function line(label,value,style) {
      const block = document.createElement("div"), title = document.createElement("strong");
      if (style) block.className = style;
      title.textContent = label;
      block.append(title,value);
      routes.append(block);
    }
    line("Target T",hrCycles(target));
    el("hrWitness").hidden = !source;
    el("hrRenamed").hidden = !renamed;
    el("hrRenamed").textContent = renamed ? "Exchange the names A and B. The target stays the same, but R becomes " +
      hrCycles(renamed) + ", the other root. Neither choice respects every renaming." : "";
    el("hrTerm").textContent = source || "";
    if (!source) {
      el("hrReason").textContent = "Every even length needs an even number of cycles of that length. " +
        (ex.missing.length === 1 ? "The swap has no partner." :
        "A 2-cycle cannot pair with a 4-cycle, even though the permutation has even parity.");
      return;
    }
    if (hrMore.checked) line("Extended target",hrCycles(goal));
    line("One step R",hrCycles(root),"hrRoot");
    line("Two steps R²",hrCycles(result),"hrResult");
    line("Follow A",["A",hrLetter(root[0]),hrLetter(result[0])].join(" → "),"hrPath");
    el("hrReason").textContent = hrMore.checked ?
      "Each unpaired even cycle now has a partner. The first step may leave the original set. The second step returns every original letter to its prescribed destination." :
      "The second step matches the target on all " + target.length + " letters." +
      (count > 1 ? " Change the root to see which intermediate moves are possible." : "");
  }
  function choosePermutationTarget() {
    const count = rootData.examples[+hrTarget.value].roots.length;
    hrChoice.replaceChildren();
    for (let i = 0; i < count; i++) hrChoice.add(new Option((i+1)+" of "+count,i));
    el("hrChoiceLabel").hidden = count < 2;
    el("hrMoreLabel").hidden = count !== 0;
    hrMore.checked = false;
    showPermutationRoot();
  }
  el("hrSquare").textContent = rootData.square;
  el("hrHalf").textContent = rootData.half;
  hrChoice.onchange = hrMore.onchange = showPermutationRoot;
  hrTarget.onchange = choosePermutationTarget;
  choosePermutationTarget();

  const runMix = Symbolic.mixingRoot(SK_NUMBERS);
  const mixFlags = Array.from("abcd", (name,i) => {
    const label = document.createElement("label"), box = document.createElement("input");
    box.type = "checkbox";
    box.checked = i === 1 || i === 2;
    box.onchange = showMixingRoot;
    label.append(box," " + name);
    el("mixFlags").append(label);
    return box;
  });
  function showMixingRoot() {
    const input = mixFlags.map(box => Number(box.checked));
    const rows = [input,...runMix(input)];
    el("mixTrace").textContent = rows.map(row => "(" + row.join(" ") + ")").join(" → ");
  }
  el("mixTerm").textContent = SK_NUMBERS.subtractionRoots.wire;
  showMixingRoot();

  const drSolve = Symbolic.subtractionRootTools(SK_NUMBERS);
  function showSubtractionRoot() {
    const d = +el("drD").value, m = +el("drM").value, n = +el("drN").value;
    const {path,target,lost,again,bound} = drSolve(d,m,n);
    const cutoff = 2*d - d%m, works = path.length > 1;
    el("drStatus").classList.toggle("noRoot",!works);
    el("drStatus").textContent = (works ? "A move exists. " : "No such move exists. ") +
      (d%m ? "The largest possible N is " + cutoff + "." :
        "Subtracting " + d/m + " at each step works for every N.");
    const table = el("drTable");
    table.replaceChildren();
    function row(label,values) {
      const tr = table.insertRow(), th = document.createElement("th");
      th.scope = "row";
      th.textContent = label;
      tr.append(th);
      for (const x of values) {
        const cell = document.createElement(label === "Input" ? "th" : "td");
        if (label === "Input") cell.scope = "col";
        cell.textContent = x;
        tr.append(cell);
      }
    }
    path.forEach((values,j) => row(j ? "Step " + j : "Input",values));
    row("Target",target);
    el("drLoss").textContent = "Possible outputs after applying the target twice in succession: " +
      (n+1) + " → " + (n+1-lost) + " → " + (n+1-lost-again) + ". The first block of " +
      m + " moves loses " + lost + ", so the next can lose at most " + bound +
      ". The target requires " + again + (works ? "." : ", which exceeds that limit.");
  }
  for (const [id,min,max,start] of [["drD",1,5,3],["drM",2,4,2],["drN",0,10,5]]) {
    const box = el(id);
    for (let i = min; i <= max; i++) box.add(new Option(i,i));
    box.value = String(start);
    box.onchange = showSubtractionRoot;
  }
  el("drTest").textContent = SK_NUMBERS.subtractionRoots.test;
  el("drRoot").textContent = SK_NUMBERS.subtractionRoots.root;
  showSubtractionRoot();

  const olRun = Symbolic.oneLawTools(SK_NUMBERS), olSets = SK_NUMBERS.oneLaw.examples;
  const olLetters = Array.from("UVWX"), olSet = el("olSet");
  const olZero = el("olZero"), olStep = el("olStep");
  for (const type of ["C4","V4"]) {
    let count = 0;
    for (let i = olSets.length-1; i >= 0; i--) {
      if (olSets[i].kind === type)
        olSet.add(new Option((type === "C4" ? "Cycle" : "Pairs") + " · " + (++count),i));
    }
  }
  olLetters.forEach((s,i) => {
    olZero.add(new Option(s,i));
    olStep.add(new Option(s,i));
  });
  olStep.value = "1";
  function showOneLaw() {
    const o = +olZero.value, step = +olStep.value;
    const {table,inverse,rename,slots,kind} = olRun(+olSet.value,o);
    const path = [o];
    for (let j = 0; j < 4 && (j === 0 || path[j] !== o); j++) path.push(table[path[j]][step]);
    const len = path.length-1;
    el("olWalk").textContent = path.map(x => olLetters[x]).join(" → ") +
      "   ·   " + len + (len === 1 ? " step" : " steps") + " back to zero";
    const grid = el("olTable");
    grid.replaceChildren();
    for (let i = -1; i < 4; i++) {
      const tr = grid.insertRow();
      for (let j = -1; j < 4; j++) {
        const cell = document.createElement(i < 0 || j < 0 ? "th" : "td");
        if (i < 0 || j < 0) cell.scope = i < 0 ? "col" : "row";
        cell.textContent = i < 0 ? (j < 0 ? "+" : olLetters[j]) :
          olLetters[j < 0 ? i : table[i][j]];
        if (j === step) cell.classList.add("olChosen");
        if (i >= 0 && j >= 0 && table[i][j] === o) cell.classList.add("olOrigin");
        tr.append(cell);
      }
    }
    el("olMeaning").textContent = "The highlighted column adds " + olLetters[step] +
      ". Green cells give zero. " + olLetters[step] + " + " + olLetters[inverse[step]] +
      " = " + olLetters[o] + ". " + (kind === "C4" ?
        "Two moves visit all four letters by repeated addition." :
        "Every move added to itself gives zero.");
    el("olShift").textContent = o === 0 ? "Choose a different zero to see how the names change." :
      "To preserve every sum when moving zero from U to " + olLetters[o] + ", rename " +
      rename.map((x,i) => olLetters[i]+" → "+olLetters[x]).join(", ") + ".";
    el("olCodes").textContent = slots.map((s,i) => olLetters[i]+" = "+s).join("    ");
  }
  el("olM").textContent = SK_NUMBERS.oneLaw.op;
  olZero.onchange = olStep.onchange = olSet.onchange = showOneLaw;
  showOneLaw();

  const mdRun = Symbolic.midpointTools(SK_NUMBERS);
  function showMeanDepth() {
    const [n,m] = el("mdArity").value.split("/").map(Number);
    const d = mdRun.means(n,m);
    el("mdDepth").textContent = d === null ?
      "Impossible at any depth. No power of " + n + " is divisible by " + m + "." :
      "Minimum depth " + d + ". Use " + n + "^" + d + " = " + n**d +
      " slots, with " + n**d/m + (n**d/m === 1 ? " copy" : " copies") + " of each input.";
  }
  el("mdArity").onchange = showMeanDepth;
  showMeanDepth();
  const mdN = el("mdN"), mdX = el("mdX"), mdY = el("mdY");
  function showMidpoints() {
    const n = +mdN.value, x = +mdX.value, y = +mdY.value;
    const {hits,ends} = mdRun.clock(n,x,y);
    el("mdAnswer").textContent = hits.length ?
      (hits.length === 1 ? "One midpoint" : "Two midpoints") + "   ·   " +
        hits.map(t => [x,t,y].join(" → ")).join("   or   ") :
      "No midpoint. None of the equal steps can reach " + y + " from " + x + ".";
    const table = el("mdTable");
    table.replaceChildren();
    for (const [name,values] of [["Try t",ends.map((_,i) => i)],["Finish",ends]]) {
      const tr = table.insertRow(), th = document.createElement("th");
      th.scope = "row";
      th.textContent = name;
      tr.append(th);
      values.forEach((v,i) => {
        const cell = document.createElement(name === "Try t" ? "th" : "td");
        if (name === "Try t") cell.scope = "col";
        if (hits.includes(i)) cell.className = "mdHit";
        cell.textContent = v;
        tr.append(cell);
      });
    }
    const count = (n-1)/2;
    el("mdReason").textContent = n%2 ?
      "Every finish appears once. A formula for all pairs on this clock needs at least " +
        count + (count === 1 ? " use" : " uses") + " of M. Both SK constructions agree." :
      "The second row repeats after " + n/2 + " columns. Each possible finish occurs twice. " +
        "The other marks cannot be reached by two equal steps from " + x + ".";
  }
  function changeMidClock() {
    for (const box of [mdX,mdY]) {
      const old = +box.value;
      box.replaceChildren();
      for (let j = 0; j < +mdN.value; j++) box.add(new Option(j,j));
      box.value = String(old % +mdN.value);
    }
    showMidpoints();
  }
  for (let n = 3; n <= 7; n++) mdN.add(new Option(n,n));
  mdN.value = "5";
  mdY.add(new Option(1,1));
  mdN.onchange = changeMidClock;
  mdX.onchange = mdY.onchange = showMidpoints;
  el("mdIter").textContent = SK_NUMBERS.midpoints.repeat;
  el("mdCompare").ontoggle = () => {
    if (!el("mdCompare").open || el("mdForward").textContent) return;
    const [trialH,trueH,trialM,trueM] = mdRun.compare().map(s => s.replace("-", "−"));
    el("mdForward").textContent = "On the five-mark clock both give 3. On the line the formula gives " +
      trialH + ", while the midpoint is " + trueH + ".";
    el("mdBackward").textContent = "On the five-mark clock both give 4. On the line the formula gives " +
      trialM + ", while M gives " + trueM + ".";
  };
  changeMidClock();

  const dlRun = Symbolic.divisorLevelTools(SK_NUMBERS);
  const dlCase = el("dlCase"), dlThrough = el("dlThrough");
  const dlCases = Object.entries(SK_NUMBERS.divisorLevels.examples);
  const dlName = i => String.fromCharCode(65+i);
  function showLevels() {
    const [n,levels] = dlCases[+dlCase.value], d = levels.length-1, j = +dlThrough.value;
    const widths = levels.slice(0,j+1).map(a => a.length);
    const {first,second,steps,square} = dlRun(d,widths);
    el("dlLevels").replaceChildren();
    levels.forEach((_,i) => {
      const row = document.createElement("div"), bar = document.createElement("span");
      const value = document.createElement("strong");
      row.append("Level " + i,bar,value);
      for (let k = 0; k < widths[i]; k++) bar.append(document.createElement("i"));
      value.textContent = i <= j ? widths[i] : "?";
      if (i > j) row.className = "dlHidden";
      el("dlLevels").append(row);
    });
    const list = a => "(" + a.join(", ") + ")";
    el("dlResult").textContent = second ?
      "Still possible   " + list(first) + "  or  " + list(second) :
      "Only one list   " + list(first) + "   ·   Divisors of the square   " + square;
    const reasons = steps.map(({i,prediction,count}) =>
      "Level " + i + " has " + widths[i] + " of " + prediction + " predicted choices. " +
      (count === 0 ? "No prime" : count === 1 ? "One prime" : count + " primes") +
      " with exponent " + (i-1) + ".");
    el("dlWhy").textContent = ["The " + widths[1] + " exponents add up to " + d + "."].concat(
      reasons, second ? "Reveal one more level." : "The visible counts already settle the question.").join(" ");
    el("dlGroups").textContent = dlName(+dlCase.value) + " = " + n + "\n" +
      levels.map((a,i) => "Level " + i + "   " + a.join(", ")).join("\n");
    el("dlReveal").open = false;
  }
  function changeLevels() {
    const stop = Math.floor((dlCases[+dlCase.value][1].length-1)/2);
    const j = Math.min(+dlThrough.value || 1,stop);
    dlThrough.replaceChildren();
    for (let i = 1; i <= stop; i++) dlThrough.add(new Option(i,i));
    dlThrough.value = String(j);
    showLevels();
  }
  dlCases.forEach((_,i) => dlCase.add(new Option(dlName(i),i)));
  dlCase.value = "2";
  dlCase.onchange = changeLevels;
  dlThrough.onchange = showLevels;
  el("dlTerm").textContent = SK_NUMBERS.divisorLevels.terms.recover;
  changeLevels();

  (()=>{
    const run=Symbolic.divisorLabelTools(SK_NUMBERS), limit=el("dcLimit"), reveal=el("dcNext");
    function render(){
      const k=Number(limit.value), rows=run(k,reveal.checked);
      el("dcCards").textContent=rows[0].cards+" proper divisors in each deck. Hidden labels still count as cards.";
      el("dcData").textContent=rows.map(({shape,counts,tails})=>
        "Exponents ("+shape.join(", ")+")\nLabels: "+counts.join(" · ")+"\nSK: "+tails.join(" · ")).join("\n\n");
      const same=rows[0].tails.every((v,i)=>rows[1].tails[i]===v);
      el("dcResult").textContent=same?"Both shapes fit. Reveal one more label to separate them.":
        "The last SK count differs. It counts exponents of at least "+k+".";
      el("dcTerm").textContent=SK_NUMBERS.divisorLabels.terms[reveal.checked?k+1:k].sk;
    }
    limit.onchange=reveal.onchange=render;
    render();
  })();

  const opRun = Symbolic.orderProductTools(SK_NUMBERS);
  const opGoal = el("opGoal"), opX = el("opX"), opY = el("opY");
  function showOrderProduct() {
    const m = +opGoal.value, x = +opX.value, y = +opY.value;
    const row = SK_NUMBERS.orderProduct[m];
    const {axis,mixed,flags,result} = opRun(m,x,y);
    el("opDecision").textContent = m + " divides " + x + " × " + y + "?   " + (axis.answer ? "Yes" : "No");
    for (const [id,run,bound] of [["opAxis",axis,row.separate],["opJoint",mixed,row.joint]]) {
      el(id+"Cost").textContent = run.path.length + " here   ·   " + bound + " worst case";
      el(id).replaceChildren();
      for (const {side,q,hit} of run.path) {
        const li = document.createElement("li");
        li.textContent = q + " divides " + side + "?  " + (hit ? "Yes" : "No");
        el(id).append(li);
      }
    }
    const total = Object.keys(row.axis.cards).length;
    el("opReason").textContent = m === 900 ?
      "The 27 boundary pairs give a lower bound of 6. Searching all possible next questions rules out 6. Seven suffice." :
      "There are " + total + " pairs with product exactly " + m + ". Each must be distinguished before the last question. This forces at least " +
      row.lower + " questions in the worst case. The second plan reaches that bound.";
    el("opCard").textContent = row.axis.slots.map((q,i) => q + " divides xy?  " +
      (flags[i] ? "Yes" : "No")).join("\n") + "\nCard of " + result;
    el("opTerm").textContent = row.mul;
  }
  function changeOrderGoal() {
    const row = SK_NUMBERS.orderProduct[opGoal.value];
    for (const box of [opX,opY]) {
      box.replaceChildren();
      for (const d of Object.keys(row.axis.cards)) box.add(new Option(d,d));
    }
    opX.value = "1";
    opY.value = opGoal.value;
    showOrderProduct();
  }
  for (const m of Object.keys(SK_NUMBERS.orderProduct)) opGoal.add(new Option(m,m));
  opGoal.value = "30";
  opGoal.onchange = changeOrderGoal;
  opX.onchange = opY.onchange = showOrderProduct;
  changeOrderGoal();

  (()=>{
    const inspect=Symbolic.primeAdditionTools(SK_NUMBERS);
    const picker=el("paTarget");
    for(let i=0;i<=35;i++) picker.add(new Option(i,i));
    const power=(x,i)=>i?x+["","","²","³","⁴"][i]:"";
    const show=terms=>terms.map(([i,j])=>power("X",i)+power("Y",j)||"1").join(" + ")||"0";
    function display(n) {
      picker.value=n;
      const result=inspect(n);
      el("paExample").hidden=Boolean(result.obstruction);
      if(result.obstruction) {
        const p=result.obstruction, other=6/p;
        el("paResult").textContent="Impossible under these laws";
        el("paExplain").textContent="Each number cancels itself. This would force "+other+
          " = "+p+" ⊕ "+n+" = "+p+" × (1 ⊕ "+(n/p)+"). But "+p+" does not divide "+other+".";
        return;
      }
      const {factors,three,sum,six,square,triple}=result;
      el("paResult").textContent="Possible. Multiplication still gives 2 × 3 = 6.";
      el("paExplain").textContent="Use X for 2 and "+show(three)+" for 3. In their sum the two copies of X cancel.";
      el("paTags").textContent=factors.length?
        "Prime names for this target: "+factors.map((p,i)=>p+" ↦ "+(i?"Y + 1":"Y")).join(", ")+".":"The empty product represents 1.";
      el("paRows").replaceChildren(...[
        ["2 ⊕ 3",sum,n],["2 × 3",six,6],["4 ⊕ 9",square,n*n],["6 ⊕ 9",triple,3*n]
      ].map(([label,poly,value])=>{
        const row=document.createElement("div");
        for(const text of [label,show(poly),String(value)]) {
          const cell=document.createElement("span");
          cell.textContent=text;
          row.append(cell);
        }
        return row;
      }));
    }
    el("paTerms").textContent=Object.entries(SK_NUMBERS.primeAddition).map(([k,t])=>k+" := "+t).join("\n");
    picker.onchange=()=>display(Number(picker.value));
    el("paBlocked").onclick=()=>display(10);
    el("paProduct").onclick=()=>display(35);
    display(25);
  })();

  (()=>{
    const run=Symbolic.forcedSums(SK_NUMBERS), pick=el("fsPair");
    function refresh(){
      const [a,b]=pick.value.split(",").map(Number), {value,path}=run(a,b);
      el("fsValue").textContent=value===null?"Undetermined. Ordinary addition gives 5. Swapping the labels 5 and 7 throughout multiplication and transporting addition gives 7.":a+" ⊕ "+b+" = "+value+" in every model";
      el("fsPath").textContent=path?path.map(row=>row.join(" ⊕ ")).join("  =  "):"Both models satisfy the two clues.";
    }
    el("fsTerm").textContent=SK_NUMBERS.forcedSums.terms.solve;
    pick.onchange=refresh;
    refresh();
  })();

  (()=>{
    const {inspect}=Symbolic.recoverSumTools(SK_NUMBERS);
    const model=el("rsModel"), stage=el("rsStage");
    function show() {
      const {answer,trials,rows}=inspect(+model.value,+stage.value);
      el("rsAnswer").textContent=answer===null?"More information needed":"2 ⊕ 3 = "+answer;
      el("rsTrials").replaceChildren(...trials.map(({z,missing,a,b,c})=>{
        const line=document.createElement("div");
        const guess=document.createElement("span"), check=document.createElement("span");
        guess.textContent="z = "+z;
        if(missing!==undefined) check.textContent="Waiting for T("+missing+")";
        else {
          check.textContent=a+" × "+b+(a*b===c?" = ":" ≠ ")+c;
          if(a*b===c) line.className="rsMatch";
        }
        line.append(guess,check);
        return line;
      }));
      el("rsTable").replaceChildren(...rows.map(([i,v])=>{
        const cell=document.createElement("span");
        cell.textContent="T("+i+") = "+v;
        return cell;
      }));
    }
    model.onchange=stage.onchange=show;
    el("rsTerms").textContent=Object.entries(SK_NUMBERS.recoverSum.terms).map(([k,t])=>k+" := "+t).join("\n");
    show();
  })();

  (()=>{
    const inspect=Symbolic.orderedSumTools(SK_NUMBERS);
    const model=el("osModel"), pair=el("osPair");
    function show() {
      const [x,y]=pair.value.split(",").map(Number);
      const {diagonal,choice,direct,rebuilt,left,right}=inspect(model.value,x,y);
      const rejected=left!==right;
      el("osReport").classList.toggle("osRejected",rejected);
      el("osChoice").textContent=(rejected?"Rejected · ":"")+"1 ⊕ 1 = "+diagonal+
        (rejected?" would suggest ":" identifies ")+(choice==="add"?"addition":"maximum");
      el("osCheck").textContent=x+" ⊕ "+y+" gives "+direct+". The selected rule gives "+rebuilt+".";
      el("osLaw").textContent="(1 ⊕ 1) ⊕ 2 = "+left+" and 1 ⊕ (1 ⊕ 2) = "+right+
        (rejected?". This breaks associativity, even if the selected pair agrees.":
          ". This example illustrates the law. The proof covers all inputs.");
    }
    model.onchange=pair.onchange=show;
    el("osTerms").textContent=Object.entries(SK_NUMBERS.orderedSum).map(([k,t])=>k+" := "+t).join("\n");
    show();
  })();

  (()=>{
    const measure=Symbolic.oneSidedTools(SK_NUMBERS), picker=el("osOrbit");
    function refresh(){
      const n=Number(picker.value);
      const row=[1,2,3,4,7,6,5,8].slice(0,n);
      const [a,b]=measure(row);
      el("osTrace").textContent=row.join(" → ");
      el("osLoss").textContent="SK product "+a+"/"+b+" · log(product) / "+n+" = "+(Math.log(a/b)/n).toFixed(4);
    }
    picker.onchange=refresh;
    el("osStep").textContent=SK_NUMBERS.oneSided.step;
    refresh();
  })();

  (()=>{
    const inspect=Symbolic.sharedPrimeTools(SK_NUMBERS), pair=el("shpPair");
    function show() {
      const [x,y]=pair.value.split(",").map(Number);
      const {base,stride,q,rows,low,high,answer}=inspect(x,y);
      el("shpFirst").textContent="1. "+x+" × "+y+" has "+base+(base===1n?" divisor.":" divisors.");
      el("shpSecond").textContent=base===1n?"Both numbers must be 1. No second count is needed.":
        "2. "+x+"^"+base+" × "+y+"^"+stride+" has "+q+" divisors. Read in base "+base+", units first.";
      el("shpDigits").replaceChildren(...rows.map((row,i)=>{
        const line=document.createElement("div");
        const name=i===0?(rows.length===1?"Only":"First"):i===rows.length-1?"Last":"";
        const label=document.createElement("span");
        label.textContent=name;
        line.append(label);
        for (const digit of row) {
          const cell=document.createElement("span");
          cell.textContent=digit;
          if (name && digit) cell.className="shpOn";
          line.append(cell);
        }
        return line;
      }));
      el("shpResult").textContent=(rows.length?low+" − "+high+" = ":"")+answer+
        (answer===1?" shared prime":" shared primes");
    }
    pair.onchange=show;
    el("shpTerms").textContent=Object.entries(SK_NUMBERS.sharedPrimes).map(([k,t])=>k+" := "+t).join("\n");
    show();
  })();

  (()=>{
    const {count,solve}=Symbolic.commonPrimeTools(SK_NUMBERS);
    const pair=el("cprPair"), powers=el("cprPowers");
    function show() {
      const ij=[0,0,0], pos=Array.from(pair.value,Number);
      const [i,j]=powers.value.split(",").map(Number);
      ij[pos[0]]=i;
      ij[pos[1]]=j;
      for(const [key,id,z] of [["triangle","cprTriangle",15],["star","cprStar",14]]) {
        const ns=[6,10,z];
        el(id).textContent=ns[pos[0]]+"^"+i+" × "+ns[pos[1]]+"^"+j+" has "+count(key,...ij)+" divisors.";
      }
    }
    pair.onchange=powers.onchange=show;
    show();
    for(const [key,label] of [["triangle","A"],["star","B"]]) {
      const {divisors,shared}=solve(key);
      el("cpr"+label).textContent=label+" · "+divisors+" divisors → "+shared+" shared prime"+(shared===1?"":"s");
    }
    el("cprLimit").textContent="Rejected input · (4, 1, 2) gives "+count("rejected",1,1,2)+
      " divisors but shares no prime. The factor 2 occurs twice in 4, breaking the squarefree condition.";
    el("cprTerms").textContent=Object.entries(SK_NUMBERS.commonPrimes).map(([k,t])=>k+" := "+t).join("\n");
  })();

  (()=>{
    const {solve,examples,markers}=Symbolic.primeScanTools(SK_NUMBERS);
    const input=el("pscInput"), groups=el("pscGroups");
    const names=["x only","y only","x and y only","z only","x and z only","y and z only","all three"];
    examples.forEach(({xs},i)=>input.add(new Option(xs.join(", "),i)));
    function show() {
      const {answer,counts}=solve(+input.value);
      const parts=[];
      groups.replaceChildren(...counts.map((count,i)=>{
        const card=document.createElement("div");
        const label=document.createElement("strong");
        label.textContent=names[i];
        card.append(label,document.createTextNode("Marker "+markers[i]+" · "+count+(count===1?" prime":" primes")));
        if(count) {
          card.className="pscUsed";
          for(let j=0;j<count;j++) parts.push(markers[i]);
        }
        return card;
      }));
      el("pscAnswer").textContent="Divisor count  ·  "+answer+(parts.length>1?" = "+parts.join(" × "):"");
      el("pscExplain").textContent=parts.length?
        "Each copy of a marker stands for one distinct prime in exactly that group.":
        "The product is 1. Its only divisor is 1, and all seven groups are empty.";
    }
    input.onchange=show;
    show();
    el("pscTerms").textContent=Object.entries(SK_NUMBERS.primeScan.terms).map(([k,t])=>k+" := "+t).join("\n");
  })();

  (()=>{
    const {compare,examples}=Symbolic.primeScanTools(SK_NUMBERS);
    const input=el("pspInput"), format=n=>n.toLocaleString("en-US");
    examples.forEach(({xs},i)=>input.add(new Option(xs.join(", "),i)));
    function show() {
      const {counts,rows}=compare(+input.value);
      el("pspCounts").textContent="All four plans agree. Counts for x, y, xy, z, xz, yz, xyz (exact groups): "+counts.join(", ")+".";
      const best=Math.min(...rows.map(row=>row.steps));
      el("pspPlans").replaceChildren(...rows.map(({weights,answers,steps,peak})=>{
        const card=document.createElement("div"), title=document.createElement("strong");
        const k=weights.length;
        title.textContent=k+(k===1?" question":" questions")+(steps===best?" · Fewest steps":"");
        if(steps===best) card.className="pspBest";
        const costs=document.createElement("p"), lines=document.createElement("p");
        costs.textContent=format(steps)+" steps · Peak of "+format(peak)+" leaves";
        lines.textContent=weights.map((w,j)=>"("+w.join(", ")+") → "+format(answers[j])).join("\n");
        card.append(title,costs,lines);
        return card;
      }));
      const [one,,three]=rows;
      el("pspResult").textContent="Compared with one question, three take "+
        (three.steps<one.steps?"fewer":"more")+" steps and reach a "+
        (three.peak<one.peak?"smaller":"larger")+" peak on this input.";
    }
    input.onchange=show;
    show();
  })();

  (()=>{
    const {recover,examples}=Symbolic.divisorMomentTools(SK_NUMBERS);
    const input=el("dmoInput");
    examples.forEach(({n},i)=>input.add(new Option(n,i)));
    function show() {
      const i=+input.value, {b,k,q,n,squares,powerSum}=recover(i);
      const ds=Array.from({length:examples[i].n},(_,j)=>j+1).filter(d=>examples[i].n%d===0);
      const exp=String(k).replace(/\d/g,d=>"⁰¹²³⁴⁵⁶⁷⁸⁹"[d]);
      el("dmoFirst").textContent=ds.join(" + ")+" = "+b;
      el("dmoPick").textContent="Pick "+b+" → "+k+(k===2?" · squares":k===3?" · cubes":"");
      el("dmoNext").textContent=ds.map(d=>d+exp).join(" + ")+" = "+q;
      el("dmoBounds").textContent=n+exp+" ≤ "+q+" < "+(n+1)+exp;
      el("dmoResult").textContent="Recovered number · "+n;
      el("dmoCompare").textContent="Squaring each divisor of "+n+" and adding gives "+squares+
        ". Adding the divisors of "+n+"² gives "+powerSum+".";
    }
    input.onchange=show;
    show();
    el("dmoTerms").textContent=Object.entries(SK_NUMBERS.divisorMoments.terms).map(([k,t])=>k+" := "+t).join("\n");
  })();

  (()=>{
    const {compare,readings}=Symbolic.stepBalanceTools(SK_NUMBERS);
    const names="ABCDEF", inputs=Array.from(el("stbQuestion").querySelectorAll("select"));
    const presets=[[4,4,3,5],[2,4,1,5],[0,1,4,5]];
    const cards=Array.from(names,(name,i)=>{
      const btn=document.createElement("button");
      btn.type="button";
      btn.onclick=()=>{ root=i; show(); };
      btn.setAttribute("aria-label","Make "+name+" the unit");
      el("stbMap").append(btn);
      return btn;
    });
    let root=0;
    function preset(ids) {
      inputs.forEach((input,i)=>input.value=ids[i]);
      show();
    }
    function show() {
      const ids=inputs.map(input=>+input.value);
      const {left,right,box,ideal}=compare(...ids);
      const [x,y,z,w]=ids.map(i=>readings[root][i]);
      cards.forEach((btn,i)=>{
        btn.textContent=names[i]+" · "+readings[root][i];
        btn.setAttribute("aria-pressed",i===root?"true":"false");
      });
      el("stbOrigin").textContent=root%3===1?"Two horizontal primes · only the second assumption applies":"Corner · all divisors of 12";
      el("stbArithmetic").textContent=x+" × "+y+" = "+x*y+(x*y===z*w?"  =  ":"  ≠  ")+z*w+" = "+z+" × "+w;
      function answer({equal,missing}) {
        return (equal?"Always equal. ":"Not guaranteed. ")+
          (missing===null?"No fourth card works in every reading.":"For the last card use "+names[missing]+".");
      }
      el("stbBox").textContent=answer(box);
      el("stbIdeal").textContent=answer(ideal);
      const table=document.createElement("table");
      for(const [label,values] of [["To",names],[names[ids[0]]+names[ids[1]],left],[names[ids[2]]+names[ids[3]],right]]) {
        const tr=table.insertRow();
        for(const [i,v] of [label,...values].entries()) {
          const cell=document.createElement(i && values!==names?"td":"th");
          cell.textContent=v;
          if(i && left[i-1]!==right[i-1]) cell.className="stbDiff";
          tr.append(cell);
        }
      }
      el("stbReadings").replaceChildren(table);
    }
    for(const input of inputs) {
      Array.from(names).forEach((name,i)=>input.add(new Option(name,i)));
      input.onchange=show;
    }
    Array.from(el("stbExamples").children).forEach((btn,i)=>btn.onclick=()=>preset(presets[i]));
    preset(presets[0]);
    el("stbTerms").textContent=Object.entries(SK_NUMBERS.stepBalance.terms).filter(([k])=>k!=="deck")
      .map(([k,t])=>k+" := "+t).join("\n");
  })();

  (()=>{
    const compare=Symbolic.stepRelationTools(SK_NUMBERS);
    const names="ABCDEF", count=el("strCount"), x=el("strX"), y=el("strY");
    const positions=[[60,42],[156,42],[60,122],[252,42],[156,122],[60,202]];
    SK_NUMBERS.stepRelations.forEach(({edges},j)=>{
      const ns="http://www.w3.org/2000/svg", svg=document.createElementNS(ns,"svg");
      function put(kind,attrs,label) {
        const t=document.createElementNS(ns,kind);
        for(const [k,v] of Object.entries(attrs)) t.setAttribute(k,v);
        if(label) t.textContent=label;
        svg.append(t);
      }
      svg.setAttribute("viewBox","0 0 310 244");
      svg.setAttribute("role","img");
      svg.setAttribute("aria-label","Edges "+edges.map(([a,b])=>names[a]+names[b]).join(", "));
      const points=j===0?positions:[[155,122],[250,122],[155,45],[60,122],[250,45],[155,199]];
      for(const [a,b] of edges) {
        const [x1,y1]=points[a], [x2,y2]=points[b];
        put("line",{x1,y1,x2,y2,stroke:"#92a2bc","stroke-width":3});
      }
      points.forEach(([x,y],i)=>{
        const root=i===0||(!j&&i===4);
        put("circle",{cx:x,cy:y,r:25,fill:root?"#463cc1":"white",stroke:"#a1acc4"});
        put("text",{x,y:y+7,"text-anchor":"middle",fill:root?"white":"#28234e","font-size":21},names[i]);
      });
      el(j?"strSecond":"strFirst").append(svg);
    });
    function show() {
      const ids=t=>Array.from(t,c=>names.indexOf(c));
      const [first,second]=compare(ids(x.value),ids(y.value));
      const label=ok=>ok?"Always equal":"Not guaranteed";
      el("strLeft").textContent=label(first);
      el("strRight").textContent=label(second);
      el("strVerdict").textContent=x.value+" = "+y.value+" · "+
        (first!==second?"The decks disagree.":first?"Equal in both decks.":"Neither deck guarantees it.");
    }
    function reset() {
      x.replaceChildren();
      y.replaceChildren();
      function grow(prefix,lo) {
        if(prefix.length===+count.value) {
          for(const input of [x,y]) input.add(new Option(prefix,prefix));
          return;
        }
        for(let i=lo;i<6;i++) grow(prefix+names[i],i);
      }
      grow("",0);
      [x.value,y.value]=+count.value===2?["AE","BC"]:["BBF","CCD"];
      show();
    }
    count.onchange=reset;
    x.onchange=y.onchange=show;
    el("strReset").onclick=()=>{ count.value="3"; reset(); };
    reset();
  })();

  (()=>{
    const run=Symbolic.divisorDegreeTools(SK_NUMBERS);
    const {decks,degree,missing}=SK_NUMBERS.divisorDegrees;
    const deck=el("ddDeck"), gone=el("ddGone");
    const options=xs=>xs.map(x=>new Option(x,x));
    deck.replaceChildren(...options(Object.keys(decks)));
    function show() {
      const {counts,answers}=run(+deck.value,+gone.value);
      el("ddCounts").textContent=counts.join(" · ");
      el("ddVerdict").textContent=answers.length===1 ? "One possible pattern" : "Two possible patterns";
      el("ddAnswers").replaceChildren(...answers.map(({powers,hit,d})=>{
        const card=document.createElement("div"), title=document.createElement("strong");
        const left=hit.slice(), factors=[];
        title.textContent="N = "+powers.map((a,i)=>{
          const name="pqr"[i], j=left.indexOf(a);
          if(j>=0) { factors.push(name); left.splice(j,1); }
          return name+(a===1?"":"⁰¹²³⁴⁵⁶⁷⁸⁹"[a]);
        }).join(" × ");
        const info=document.createElement("p");
        info.textContent=(hit.length ? "Primes on the missing card: "+factors.join(", ") : "The missing card is 1")+
          ". It had "+d+" coprime "+(d===1?"partner.":"partners.");
        card.append(title,info);
        return card;
      }));
    }
    function choose(x) {
      gone.replaceChildren(...options(decks[deck.value]));
      gone.value=x;
      show();
    }
    deck.onchange=()=>choose(1);
    gone.onchange=show;
    el("ddSwap").onclick=()=>{
      const swap=deck.value==="12"&&gone.value==="3";
      deck.value=swap?"32":"12";
      choose(swap?16:3);
    };
    el("ddTerms").textContent="Degree := "+degree+"\nMissing := "+missing;
    deck.value="12";
    choose(3);
  })();

  (()=>{
    const {solve,edges}=Symbolic.primeEdgeTools(SK_NUMBERS);
    const names="ABCDE", points=[[52,112],[400,112],[226,42],[332,233],[120,233]];
    const svg=el("pegGraph");
    let graph=126, last;
    function draw(type,attrs,text) {
      const node=document.createElementNS(svg.namespaceURI,type);
      for(const [k,v] of Object.entries(attrs)) node.setAttribute(k,v);
      if(text!==undefined) node.textContent=text;
      svg.append(node);
    }
    const buttons=edges.map(([a,b],i)=>{
      const button=document.createElement("button");
      button.type="button";
      button.textContent=names[a]+names[b];
      button.onclick=()=>{graph^=1<<i;show(i);};
      el("pegButtons").append(button);
      return button;
    });
    function show(changed) {
      const {cost,labels}=solve(graph);
      svg.replaceChildren();
      edges.forEach(([a,b],i)=>{
        const on=!!(graph>>i&1);
        buttons[i].setAttribute("aria-pressed",String(on));
        const [x1,y1]=points[a], [x2,y2]=points[b];
        if(on) draw("line",{x1,y1,x2,y2,stroke:i===0?"#b54a18":"#5148cd","stroke-width":5});
      });
      points.forEach(([x,y],i)=>{
        draw("circle",{cx:x,cy:y,r:38,fill:"#fff",stroke:"#4035ad","stroke-width":3});
        draw("text",{x,y:y-6},names[i]);
        draw("text",{x,y:y+20},labels[i]);
      });
      svg.setAttribute("aria-label",labels.map((n,i)=>names[i]+" = "+n).join(", "));
      el("pegCost").textContent="Minimum · "+cost+(cost===1?" prime":" primes");
      const delta=cost-last;
      el("pegChange").textContent=changed===undefined?"Try adding AB.":
        ((graph>>changed&1)?"Added ":"Removed ")+buttons[changed].textContent+
        (delta===0?" · no change":" · "+last+" → "+cost);
      last=cost;
      el("pegGroups").replaceChildren(...[2,3,5,7,11,13].slice(0,cost).map(p=>{
        const tag=document.createElement("span");
        tag.textContent=p+" · "+Array.from(names).filter((_,i)=>labels[i]%p===0).join("");
        return tag;
      }));
    }
    el("pegReset").onclick=()=>{graph=126;show();};
    el("pegTerms").textContent=Object.entries(SK_NUMBERS.primeEdges.terms).map(([k,t])=>k+" := "+t).join("\n");
    show();
  })();

  (()=>{
    const {inspect,ways,rim,hubs}=Symbolic.primeFamilyTools(SK_NUMBERS);
    const square=el("pfmSquare"), names="ABCDH";
    const points=[[48,46],[272,46],[272,250],[48,250],[160,148]];
    const letters=mask=>Array.from(names).filter((_,i)=>mask>>i&1).join("");
    const sideMasks=[3,6,12,9], primes=[2,5,7,3];
    function draw(parent,type,attrs,text) {
      const node=document.createElementNS(square.namespaceURI,type);
      for(const [k,v] of Object.entries(attrs)) node.setAttribute(k,v);
      if(text!==undefined) node.textContent=text;
      parent.append(node);
    }
    const buttons=hubs.map(h=>{
      const button=document.createElement("button");
      button.type="button";
      button.textContent=h;
      button.onclick=()=>show(h);
      el("pfmHubs").append(button);
      return button;
    });
    function show(h) {
      const {groups,rows,triples}=inspect(h);
      buttons.forEach((b,i)=>b.setAttribute("aria-pressed",String(hubs[i]===h)));
      const sides=el("pfmSides"), vertices=el("pfmCorners");
      sides.replaceChildren();
      vertices.replaceChildren();
      const labels=[...rim,h], selected=[];
      const tags=sideMasks.map((mask,i)=>{
        const group=groups.find(c=>(mask&c)===mask);
        const on=!!(group&16);
        if(on) selected.push(letters(mask));
        const [x1,y1]=points[i],[x2,y2]=points[(i+1)%4];
        const x=(x1+x2)/2,y=(y1+y2)/2,color=on?"#08795c":"#686d88";
        draw(sides,"line",{x1,y1,x2,y2,stroke:color,"stroke-width":on?8:3});
        draw(sides,"circle",{cx:x,cy:y,r:17,fill:color});
        draw(sides,"text",{x,y:y+6,fill:"white"},primes[i]);
        const tag=document.createElement("span");
        tag.textContent=primes[i]+" · "+letters(group);
        if(on) tag.className="pfmOn";
        return tag;
      });
      points.forEach(([x,y],i)=>{
        const hub=i===4, color=hub?"white":"#352f73";
        draw(vertices,"circle",{cx:x,cy:y,r:34,fill:hub?"#5148cd":"white",stroke:"#5148cd","stroke-width":2});
        draw(vertices,"text",{x,y:y-4,fill:color},names[i]);
        draw(vertices,"text",{x,y:y+18,fill:color},labels[i]);
      });
      square.setAttribute("aria-label","A 6, B 10, C 35, D 21. Hub "+h+" uses "+selected.join(", "));
      el("pfmChoice").textContent="H = "+h+" · "+selected.join(", ");
      const result=triples.find(t=>t.mask===19);
      el("pfmProbe").textContent="6 × 10 × "+h+"² has "+result.q+" divisors. "+
        (result.common?"A, B and H share 2.":"A, B and H share no prime.");
      el("pfmGroups").replaceChildren(...tags);
      el("pfmRows").replaceChildren(...Array.from(rows,([pair,row])=>{
        const cell=document.createElement("span");
        cell.textContent=letters(pair)+" → "+letters(row);
        if(groups.includes(row)) cell.className="pfmOn";
        return cell;
      }));
    }
    show(14);
    const m=el("pfmSize"), r=el("pfmCount");
    function update() {
      r.options[3].disabled=+m.value>5;
      if(r.options[3].disabled && r.value==="3") r.value="2";
      el("pfmTotal").textContent="SK counts "+ways(+m.value,+r.value)+
        " minimum "+(r.value==="0"?"realization":"realizations")+" using "+m.value+" primes.";
    }
    m.onchange=r.onchange=update;
    update();
    el("pfmTerms").textContent=Object.entries(SK_NUMBERS.primeFamilies.terms).map(([k,t])=>k+" := "+t).join("\n");
  })();

  {
    const {bases,marks,term} = SK_NUMBERS.abundantMarks;
    const test = Symbolic.abundantPanel(SK_NUMBERS);
    const fault = el("abFault");
    marks.forEach((_,i)=>fault.add(new Option("Flip "+bases[i>>1]+" × "+(i%2?"Y":"X"),i)));
    fault.onchange = () => {
      const bits = marks.map((b,i)=>i===Number(fault.value)?1-b:b);
      el("abRows").textContent = bases.map((m,i)=>m+" × (X, Y) → ("+bits.slice(2*i,2*i+2).join(", ")+")").join("\n");
      el("abResult").textContent = test(bits) ? "Certified by SK: X < Y" : "No certificate";
    };
    el("abTerm").textContent = term;
    fault.onchange();
  }
  const fmRun = Symbolic.factorialTools(SK_NUMBERS);
  const fmMarks = el("fmMarks"), fmPair = el("fmPair");
  const fmLetters = "ABCD";
  function showMarks() {
    const mask = +fmMarks.value, [a,b] = fmPair.value.split(",").map(Number);
    const {rows,labels,ranks,separate,sum,product} = fmRun(mask,a,b);
    const table = el("fmTable");
    table.replaceChildren();
    const titles = ["I","II","III"].filter((_,j) => mask & (1<<j));
    const totals = rows.map(r => r.reduce((u,v) => u+v,0));
    const head = table.insertRow();
    for (const title of ["Axis",...titles,"Total","Rank","Prime"]) {
      const th = document.createElement("th");
      th.scope = "col";
      th.textContent = title;
      head.append(th);
    }
    rows.forEach((row,i) => {
      const tr = table.insertRow(), th = document.createElement("th");
      th.scope = "row";
      th.textContent = fmLetters[i];
      tr.append(th);
      if (i === a || i === b) tr.className = "fmChosen";
      for (const v of [...row,totals[i],ranks[i],labels[i]]) tr.insertCell().textContent = v ?? "?";
    });
    el("fmSeparate").textContent = separate === null ? "Unknown" : labels[a]+" + "+labels[b]+" = "+separate;
    el("fmJoint").textContent = sum === null ? "Unknown" : fmLetters[a]+" + "+fmLetters[b]+" = "+sum;
    let why;
    if (sum === null) {
      why = !totals[a] || !totals[b] ? "At least one selected prime is absent from every visible mark. Its name can change the sum." :
        "A selected prime can trade names with a prime outside the pair. This changes the sum.";
    } else if (separate === null) {
      const rank = 1+totals.filter(v => v > totals[a]).length;
      why = "The selected primes tie for ranks "+rank+" and "+(rank+1)+
        ". Swapping those two names leaves the sum unchanged.";
    } else {
      why = "Both selected primes now have unique positive totals. Both ways of adding agree.";
    }
    el("fmWhy").textContent = why;
    el("fmProduct").textContent = "B × B × D = "+(product ?? "unknown");
  }
  for (let i = 0; i < 4; i++) for (let j = i+1; j < 4; j++) {
    fmPair.add(new Option(fmLetters[i]+" + "+fmLetters[j],i+","+j));
  }
  fmPair.value = "0,2";
  fmPair.onchange = fmMarks.onchange = showMarks;
  el("fmTerm").textContent = SK_NUMBERS.factorialMarks.terms.joint;
  showMarks();

  const scRun = Symbolic.symmetricTools(SK_NUMBERS);
  const scPair = el("scPair"), scN = el("scN");
  function showSymmetric() {
    const [x,y] = scPair.value.split(",").map(Number);
    const u = x+y, p = x*y, n = +scN.value;
    const {d,next} = scRun(u,p,n);
    el("scPrep").textContent = "Squared gap = "+u+"² − 4 × "+p+" = "+d;
    const body = el("scTable").tBodies[0];
    body.replaceChildren();
    ["Sum","Product","Squared gap"].forEach((field,i) => {
      const tr = body.insertRow(), th = document.createElement("th");
      th.scope = "row";
      th.textContent = field;
      tr.append(th);
      tr.insertCell().textContent = [u,p,d][i];
      tr.insertCell().textContent = next[i];
    });
    el("scResult").textContent = "After "+n+" updates the sum is "+next[0]+". The last column can be used as a new input.";
    el("scCheck").textContent = x+"^"+n+" + "+y+"^"+n+" = "+x**n+" + "+y**n+" = "+next[0]+".";
  }
  function changeSymmetricPair() {
    const last = +scPair.value.split(",")[2], n = scN.value || "2";
    scN.replaceChildren();
    for (let i = 0; i <= last; i++) scN.add(new Option(i,i));
    scN.value = Math.min(+n,last);
    showSymmetric();
  }
  scPair.onchange = changeSymmetricPair;
  scN.onchange = showSymmetric;
  el("scTerm").textContent = SK_NUMBERS.symmetricCard.raiseTo;
  changeSymmetricPair();

  const rp = Symbolic.residuePairTools(SK_NUMBERS);
  const rpMod = el("rpMod"), rpKey = el("rpKey");
  let rpGroups;
  function showResiduePairs() {
    const m = +rpMod.value, [key,pairs] = rpGroups[+rpKey.value];
    const table = el("rpTable"), parts = rp.components(m);
    table.replaceChildren();
    const head = table.insertRow();
    for (const label of ["Pair",...parts.map(c => "Pick mod "+c.q),"Minimum"]) {
      const th = document.createElement("th");
      th.scope = "col";
      th.textContent = label;
      head.append(th);
    }
    const classes = new Map();
    for (const [x,y] of pairs) {
      const {sum,product,picks,minimum} = rp.observe(m,x,y);
      if ([sum,product].join(",") !== key) throw Error("Unexpected SK residue");
      const tr = table.insertRow(), th = document.createElement("th");
      th.scope = "row";
      th.textContent = "("+x+", "+y+")";
      tr.append(th);
      for (const v of [...picks,minimum]) tr.insertCell().textContent = v;
      const id = picks.join(",");
      if (!classes.has(id)) classes.set(id,[]);
      classes.get(id).push(th.textContent);
    }
    const [s,p] = key.split(",");
    el("rpInfo").textContent = "Sum ≡ "+s+" and product ≡ "+p+" modulo "+m+".";
    const ties = [...classes.values()].filter(rows => rows.length > 1);
    el("rpWhy").textContent = pairs.length === 1
      ? "The sum and product already determine this pair."
      : ties.length
        ? "Still tied after all local choices: "+ties.map(rows => rows.join(" and ")).join(" / ")+". The minimum separates every row."
        : "The local choices separate every row, even though no symmetric polynomial can.";
  }
  function changeResidueModulus() {
    const m = +rpMod.value;
    rpGroups = rp.groups(m);
    rpKey.replaceChildren();
    rpGroups.forEach(([key,pairs],i) => {
      const label = key.replace(",",", ")+" · "+pairs.length+(pairs.length === 1 ? " pair" : " pairs");
      rpKey.add(new Option(label,i));
    });
    const example = {5:"0,4",6:"5,0",8:"6,0",12:"7,0",18:"3,0"}[m];
    rpKey.value = rpGroups.findIndex(([key]) => key === example);
    showResiduePairs();
  }
  rpMod.onchange = changeResidueModulus;
  rpKey.onchange = showResiduePairs;
  el("rpTerm").textContent = SK_NUMBERS.residuePairs.pick;
  changeResidueModulus();

  const cs = Symbolic.consecutiveTools(SK_NUMBERS);
  const csPuzzle = el("csPuzzle"), csNext = el("csNext");
  const csTotals = [40,15,20,80,25,10,45,1];
  const doubles = [], triples = [];
  let tripling = false;
  function measureRun() {
    const n = csTotals[+csPuzzle.value];
    const multiplier = tripling ? 3**(triples.length+1) : 2**doubles.length;
    const length = cs.longest(n*multiplier);
    (tripling ? triples : doubles).push(length);
    const row = el("csTable").insertRow();
    for (const cell of [tripling ? "Triple" : "Double",multiplier+" × hidden",length]) {
      row.insertCell().textContent = cell;
    }
    const first = cs.decode(doubles);
    const answer = cs.decode(doubles,triples);
    const clue = el("csClue");
    if (answer) {
      csNext.disabled = true;
      clue.textContent = tripling
        ? "The length fell short of tripling. Multiply "+doubles[0]+" by half of "+length+"."
        : "The final reading gives the largest odd divisor. Double it once for each repeat at the end.";
      el("csAnswer").textContent = "The hidden number is "+answer.n+".";
      const list = el("csList");
      list.replaceChildren();
      for (const {d,a,k,q} of cs.runs(answer.n)) {
        const li = document.createElement("li");
        li.textContent = d+" × "+q+" → "+Array.from({length:k},(_,i) => a+i).join(" + ");
        list.append(li);
      }
      el("csReveal").hidden = false;
    } else if (first) {
      tripling = true;
      clue.textContent = triples.length
        ? "The length tripled to "+length+". Triple the total again."
        : "Doubling leaves "+first.n+", "+2*first.n+", "+4*first.n+", … possible. Start again at the hidden number and triple it.";
    } else {
      clue.textContent = "The reading is at least "+2*multiplier+". Double the total and read again.";
    }
  }
  function startRun() {
    doubles.length = triples.length = 0;
    tripling = false;
    csNext.disabled = false;
    el("csReveal").hidden = true;
    const table = el("csTable");
    table.replaceChildren();
    const head = table.insertRow();
    for (const label of ["Series","Total","Longest run"]) {
      const th = document.createElement("th");
      th.scope = "col";
      th.textContent = label;
      head.append(th);
    }
    measureRun();
  }
  csTotals.forEach((_,i) => csPuzzle.add(new Option("ABCDEFGH"[i],i)));
  csPuzzle.onchange = el("csReset").onclick = startRun;
  csNext.onclick = measureRun;
  el("csTerm").textContent = SK_NUMBERS.consecutiveRuns.solve;
  startRun();

  const cfCreate = Symbolic.coinTools(SK_NUMBERS);
  const cfSet = el("cfSet"), cfSlots = el("cfSlots"), cfTarget = el("cfTarget");
  let cfModel, cfCoins, cfFlip = false;
  function showCoinQuery() {
    const n = +cfTarget.value, h = +cfSlots.value, b = cfModel.b;
    const {d,cost,other,relevant,fit} = cfModel.query(n,h,cfFlip);
    const left = cfFlip ? cfModel.dual : cfCoins, right = cfFlip ? cfCoins : cfModel.dual;
    const status = v => v === null ? "Unreachable" : "Minimum: "+v+(v === 1 ? " piece" : " pieces");
    el("cfCapacity").textContent = h+" × "+b+" = "+n+" used + "+d+" unused";
    el("cfLeft").textContent = "Make "+n+" with "+left.join(", ");
    el("cfRight").textContent = "Make "+d+" with "+right.join(", ");
    el("cfCost").textContent = status(cost);
    el("cfOther").textContent = status(other);
    el("cfVerdict").textContent = fit
      ? "Fits. One arrangement realizes both amounts."
      : cost === null || other === null
        ? "No fit. At least one amount is impossible even with unlimited pieces."
        : "No fit. Both amounts are possible separately, but no single arrangement fits this many slots.";
    el("cfRow").textContent = "Remainder "+n%b+" modulo "+b+" · "+relevant.length+" of "+cfModel.size+
      " retained pairs. Both entries must fit their corresponding amounts.";
    const table = el("cfTable");
    table.replaceChildren();
    const head = table.insertRow();
    for (const name of ["Used ≤ "+n,"Unused ≤ "+d,"Fits both"]) {
      const th = document.createElement("th");
      th.scope = "col";
      th.textContent = name;
      head.append(th);
    }
    for (const [x,y] of relevant) {
      const tr = table.insertRow(), ok = x <= n && y <= d;
      if (ok) tr.className = "cfHit";
      for (const v of [x,y,ok ? "Yes" : "No"]) tr.insertCell().textContent = v;
    }
    if (!relevant.length) {
      const cell = table.insertRow().insertCell();
      cell.colSpan = 3;
      cell.textContent = "No sum reaches this remainder.";
    }
  }
  function changeSlots() {
    const last = +cfSlots.value*cfModel.b;
    const desired = cfTarget.value === "" ? 12 : +cfTarget.value;
    cfTarget.replaceChildren();
    for (let i=0; i<=last; i++) cfTarget.add(new Option(i,i));
    cfTarget.value = Math.min(desired,last);
    showCoinQuery();
  }
  function changePieces() {
    cfCoins = cfSet.value.split(",").map(Number);
    cfModel = cfCreate(cfCoins);
    cfFlip = false;
    changeSlots();
  }
  el("cfSwap").onclick = () => {
    cfFlip = !cfFlip;
    cfTarget.value = +cfSlots.value*cfModel.b - +cfTarget.value;
    showCoinQuery();
  };
  cfSet.onchange = changePieces;
  cfSlots.onchange = changeSlots;
  cfTarget.onchange = showCoinQuery;
  el("cfTerm").textContent = SK_NUMBERS.coinFrontier.ask;
  changePieces();

  const zfRun = Symbolic.fibonacciTools(SK_NUMBERS);
  const zfX = el("zfX"), zfY = el("zfY");
  for (const n of [...Array(28).keys(),89,116,377]) {
    zfX.add(new Option(n,n));
    zfY.add(new Option(n,n));
  }
  function showFibonacci() {
    const x = +zfX.value, y = +zfY.value;
    const {a,b,weights,z,ways,rows} = zfRun(x,y);
    const sum = t => t.length ? t.map(i => weights[i]).join(" + ") : "0";
    el("zfInput").textContent = "Add (" + sum(a) + ") + (" + sum(b) + ")";
    el("zfOutput").textContent = (x+y) + " = " + sum(z);
    el("zfPositions").textContent = "SK positions   [" + a + "] + [" + b + "] → [" + z + "]";
    el("zfAnswer").textContent = ways + (ways === 1 ? " shortest sum" : " shortest sums")
      + " · " + z.length + (z.length === 1 ? " term" : " terms");
    el("zfList").replaceChildren(...rows.map((r,i) => {
      const li = document.createElement("li");
      li.textContent = (r.length ? sum(r) : "Empty sum") + (i ? "" : "  ·  standard");
      return li;
    }));
    const j = z.findIndex((v,i) => i && (v-z[i-1] === 3 || (z[i-1] === 0 && v === 2)));
    el("zfReason").textContent = j < 0
      ? "No pair in the standard sum can change into two equal terms. The shortest sum is unique."
      : "One possible change is " + sum(z.slice(j-1,j+1)) + " → " + sum([z[j]-1,z[j]-1])
        + ". The total and the number of terms stay the same.";
  }
  const zfExamples = [[27,89],[6,13],[12,12],[2,2],[116,377]];
  let zfIndex = 0;
  function zfExample() {
    [zfX.value,zfY.value] = zfExamples[zfIndex];
    zfIndex = (zfIndex+1) % zfExamples.length;
    showFibonacci();
  }
  el("zfNext").onclick = zfExample;
  zfX.onchange = zfY.onchange = showFibonacci;
  el("zfAdd").textContent = SK_NUMBERS.zeckendorf.add;
  el("zfCount").textContent = SK_NUMBERS.zeckendorf.count;
  zfExample();

  const acRun = Symbolic.chainTools(SK_NUMBERS);
  const acTarget = el("acTarget"), acMode = el("acMode");
  for (const n of Object.keys(SK_NUMBERS.chains.examples)) acTarget.add(new Option(n,n));
  acTarget.value = "395";
  let acStep = 4, acPlan;
  function acDisplay() {
    const {rows} = acPlan, row = rows[acStep], end = rows.length-1;
    el("acPrev").disabled = acStep === 0;
    el("acNext").disabled = el("acEnd").disabled = acStep === end;
    el("acAction").textContent = acStep
      ? "Step " + acStep + " of " + end + "   ·   " + row.dest + " ← " + row.x + " + " + row.y
        + "   ·   " + row.a + " + " + row.b + " = " + row.state[row.d]
      : "Start   ·   Each slot contains one copy of f.";
    el("acSlots").replaceChildren(...row.state.map((v,i) => {
      const cell = document.createElement("div");
      const label = document.createElement("strong"), value = document.createElement("span");
      label.textContent = "ABC"[i];
      value.textContent = v;
      cell.classList.toggle("acLive",row.live[i]);
      cell.append(label,value,document.createTextNode(row.live[i]
        ? (acStep === end ? "Result" : "Needed later") : "Can discard"));
      return cell;
    }));
    el("acExplain").textContent = acStep === 4 && acTarget.value === "395" && acMode.selectedIndex === 2
      ? "All three matter. Step 5 needs 16, step 8 needs 1, and step 11 needs 8."
      : acStep === end ? "The final addition reaches the target."
      : "Green slots will be read before they are overwritten in this schedule.";
  }
  function acChange() {
    const n = +acTarget.value, m = acMode.selectedIndex;
    const sizes = SK_NUMBERS.chains.examples[n].map(w => w.length-1);
    el("acCompare").textContent = "Fewest additions   ·   Use both " + sizes[0]
      + "   ·   Allow doubling " + sizes[1] + "   ·   Add a third slot " + sizes[2];
    acPlan = acRun(n,m);
    acStep = Math.min(4,acPlan.rows.length-1);
    el("acRead").textContent = "Full SK replay   ·   The result applies f to x " + acPlan.result + " times.";
    el("acTerm").textContent = acPlan.program;
    acDisplay();
  }
  acTarget.onchange = acMode.onchange = acChange;
  el("acNext").onclick = () => { acStep++; acDisplay(); };
  el("acPrev").onclick = () => { acStep--; acDisplay(); };
  el("acEnd").onclick = () => { acStep = acPlan.rows.length-1; acDisplay(); };
  acChange();

  const generatorLab = Symbolic.divisorGeneratorTools(SK_NUMBERS);
  const dgExtra = el("dgExtra"), dgGrid = el("dgGrid");
  for (const d of generatorLab.values) {
    if (!generatorLab.deck.includes(d)) dgExtra.add(new Option(d,d));
  }
  let dgTarget = 9, dgCase;
  function explainGenerator() {
    const {x,result,parts} = dgCase.rows.find(row=>row.x===dgTarget);
    for (const b of dgGrid.children) b.setAttribute("aria-pressed",String(+b.value === x));
    el("dgResult").textContent = result === x ? x+" is reachable." :
      x+" is missing. Its least reachable multiple is "+result+".";
    const trace = el("dgTrace");
    trace.replaceChildren();
    function line(text) {
      const div=document.createElement("div");
      div.textContent=text;
      trace.append(div);
    }
    if (x === 1) line("gcd("+dgCase.hand.join(", ")+") = 1");
    for (const p of parts) line("Multiples of "+p.v+" → "+(p.cards.length===1 ?
      p.result+" alone" : "gcd("+p.cards.join(", ")+") = "+p.result));
    if (parts.length>1) line("lcm("+parts.map(p=>p.result).join(", ")+") = "+result);
    el("dgWhy").textContent = result!==x ?
      "Every starting multiple of 9 is even. Both operations preserve this implication. The target is odd." :
      x===1 ? "All the starting cards together have no common factor greater than 1." :
      "For each required prime power, take the gcd of all starting cards that contain it. Combine the results by lcm.";
  }
  function drawGenerators() {
    dgCase = generatorLab.inspect(+dgExtra.value);
    dgGrid.replaceChildren();
    let reached=0;
    for (const {x,result} of dgCase.rows) {
      const b=document.createElement("button");
      b.type="button";
      b.value=x;
      b.textContent=x;
      if (x===result) reached++;
      b.className=dgCase.hand.includes(x) ? "dgGiven" : x===result ? "dgMade" : "dgMissing";
      b.setAttribute("aria-label",x+(b.className==="dgGiven" ? ", given" : x===result ? ", reachable" : ", missing"));
      b.onclick=()=>{dgTarget=x; explainGenerator();};
      dgGrid.append(b);
    }
    el("dgScore").textContent = reached+" of "+dgCase.rows.length+" reachable";
    explainGenerator();
  }
  dgExtra.onchange=drawGenerators;
  el("dgTerm").textContent=generatorLab.term;
  drawGenerators();

  const powerRead = Symbolic.signedPowerTools(SK_NUMBERS);
  const powerTarget = el("powTarget"), powerFilter = el("powFilter");
  for (const n of [...Array.from({length:63},(_,i)=>i+1),107,179,717,2867])
    powerTarget.add(new Option(n,n));
  powerTarget.value = "11";
  function drawPowers() {
    const n = +powerTarget.value, mode = powerFilter.value;
    const {sums,count,cost,sign,value,halvings,term} = powerRead(n);
    el("powRule").textContent = value === null ? "Even targets leave 1 out." :
      "3 × "+n+(value>3*n ? " + 1" : " − 1")+" = "+value+". Halve "+halvings+
      " times to reach "+(value/2**halvings)+". "+(sign === "yes" ?
        "The count is odd, so both signs of 1 win." :
        "The count is even, so only one sign of 1 wins.");
    el("powSummary").textContent = count + (count === 1 ? " shortest sum" : " shortest sums")
      + " · " + cost + (cost === 1 ? " term" : " terms") + (count === 1 ? "" : " each");
    const list = el("powSums");
    list.replaceChildren();
    for (const row of sums) {
      if (mode !== "all" && !row.includes(+mode)) continue;
      const line = document.createElement("div");
      line.append(n+" = ");
      row.forEach((value,i)=>{
        const part = document.createElement("span");
        part.textContent = (i === 0 ? "" : value > 0 ? "+ " : "− ")+Math.abs(value);
        if (Math.abs(value) === 1) part.className = value > 0 ? "powPlus" : "powMinus";
        line.append(part);
      });
      list.append(line);
    }
    if (!list.childElementCount)
      list.textContent = n%2 ? "No shortest sum uses this sign for 1." : "Even targets always leave 1 out.";
    el("powTerm").textContent = term;
  }
  powerTarget.onchange = powerFilter.onchange = drawPowers;
  drawPowers();

  const schur = Symbolic.schurTools(SK_NUMBERS);
  const schurK = el("schurK"), schurPattern = el("schurPattern");
  let schurCase, schurRow, schurAttempt;
  function schurExplain() {
    const {block,n} = schurCase;
    const [a,b] = block(schurRow,schurAttempt);
    for (const button of el("schurChoices").children)
      button.setAttribute("aria-pressed",String(button.dataset.color === schurAttempt));
    Array.from(el("schurGrid").children).forEach((item,i) =>
      item.classList.toggle("schurPair",i+1 === a || i+1 === b));
    el("schurConflict").textContent = a+" + "+b+" = "+(n+1)+". All three would have color "+schurAttempt+".";
  }
  function schurDraw() {
    schurCase = schur.examine(+schurK.value,schurPattern.selectedIndex);
    const {cells,n,colors,count,checks} = schurCase;
    schurAttempt = colors[0];
    schurRow = cells.map(col=>col[0]);
    el("schurGrid").replaceChildren(...cells.map((col,i)=>{
      const flexible = col.length > 1;
      const cell = document.createElement(flexible ? "button" : "div");
      const refresh = () => {
        cell.dataset.color = schurRow[i];
        cell.textContent = (i+1)+" "+schurRow[i];
        if (flexible) cell.setAttribute("aria-label","Position "+(i+1)+", color "+schurRow[i]+". Cycle through "+Array.from(col).join(", "));
      };
      refresh();
      if (flexible) cell.onclick = () => {
        schurRow[i] = col[(col.indexOf(schurRow[i])+1)%col.length];
        refresh();
        schurExplain();
      };
      return cell;
    }));
    el("schurInfo").textContent = count === 1 ? "One fixed coloring." :
      count+" colorings. Click any outlined number to cycle through its allowed colors.";
    el("schurChecks").textContent = checks+" tests for this pattern, using the eight possible rows of the SK truth table.";
    el("schurPrompt").textContent = "Try a color for "+(n+1);
    el("schurChoices").replaceChildren(...colors.map(c=>{
      const button = document.createElement("button");
      button.dataset.color = c;
      button.textContent = c;
      button.onclick = () => {schurAttempt=c; schurExplain();};
      return button;
    }));
    schurExplain();
  }
  function schurSetup() {
    const boxes = SK_NUMBERS.schur.cases[schurK.value].boxes;
    schurPattern.replaceChildren(...boxes.map((_,i)=>new Option((i+1)+" of "+boxes.length,i)));
    schurPattern.disabled = boxes.length === 1;
    schurDraw();
  }
  el("schurTerm").textContent = "Safe = "+schur.term;
  schurK.onchange = schurSetup;
  schurPattern.onchange = schurDraw;
  schurSetup();

  const siRun = Symbolic.intervalTools(SK_NUMBERS);
  const siNumber = el("siNumber"), siLength = el("siLength");
  let siFrames, siIndex;
  function siDraw() {
    const {text,term} = siFrames[siIndex];
    const last = siIndex === siFrames.length-1;
    el("siProgress").textContent = "Step " + siIndex + " of " + siLength.value;
    const tree = el("siTree");
    if (last) {
      tree.textContent = text;
      el("siHint").textContent = "Normal form reached. The SK reader confirms " + text + ".";
    } else {
      const [left,focus,right] = text.split(/[\[\]]/);
      const mark = document.createElement("mark");
      mark.textContent = focus;
      tree.replaceChildren(left, mark, right);
      el("siHint").textContent = focus.slice(1).includes("D")
        ? "This step copies unfinished work."
        : "Both copies will already be in normal form.";
    }
    el("siRaw").textContent = term;
    el("siPrev").disabled = el("siReset").disabled = siIndex === 0;
    el("siNext").disabled = last;
  }
  function siStart() {
    siFrames = siRun(+siNumber.value, +siLength.value);
    siIndex = 0;
    siDraw();
  }
  function siOptions() {
    const keys = Object.keys(SK_NUMBERS.stepIntervals.examples[siNumber.value].paths);
    siLength.replaceChildren(...keys.map(k => new Option(k,k)));
    siLength.selectedIndex = Math.floor(keys.length/2);
    siStart();
  }
  for (const n of Object.keys(SK_NUMBERS.stepIntervals.examples)) siNumber.add(new Option(n,n));
  siNumber.value = "8";
  siNumber.onchange = siOptions;
  siLength.onchange = siStart;
  el("siNext").onclick = () => { siIndex++; siDraw(); };
  el("siPrev").onclick = () => { siIndex--; siDraw(); };
  el("siReset").onclick = () => { siIndex=0; siDraw(); };
  siOptions();

  const uf = SK_NUMBERS.unitFractions, ufRead = Symbolic.fractionTools(SK_NUMBERS);
  const ufN = el("ufN"), ufPair = el("ufPair"), ufTarget = el("ufTarget");
  for (const n of Object.keys(uf.samples)) ufN.add(new Option(n,n));
  for (const h of Object.keys(uf.targets)) ufTarget.add(new Option(h,h));
  function ufShow() {
    const n = ufN.value, {es,ratios} = uf.samples[n];
    const [c,a,b] = ratios[ufPair.selectedIndex];
    const x = ufRead.side(c,a,b), y = ufRead.side(c,b,a);
    el("ufEquation").textContent = "1/" + n + " = 1/" + x + " + 1/" + y;
    el("ufRatio").textContent = "Pair " + (ufPair.selectedIndex+1) + " of " + ufRead.count(es)
      + ". The reduced ratio is " + a + " ∶ " + b + ". With " + n + " = " + [c,a,b].join(" × ")
      + ", Side " + [c,a,b].join(" ") + " gives " + x + " and Side " + [c,b,a].join(" ") + " gives " + y + ".";
  }
  function ufChange() {
    ufPair.options.length = 0;
    for (const [i,[,a,b]] of uf.samples[ufN.value].ratios.entries()) {
      ufPair.add(new Option((i+1) + " · ratio " + a + " ∶ " + b,i));
    }
    if (ufN.value === "12") ufPair.value = "5";
    ufShow();
  }
  function ufInverse() {
    const h = +ufTarget.value, {n,es} = uf.targets[h];
    const product = es.map((e,i) => [2,3,5,7,11][i] + (e === 1 ? "" : "^" + e)).join(" × ") || "1";
    const factors = es.map(e => 2*e+1).join(" × ") || "1";
    el("ufLeast").textContent = "Least n = " + product + (product === n ? "" : " = " + n);
    el("ufReason").textContent = "2 × " + h + " − 1 = " + (2*h-1)
      + (String(2*h-1) === factors ? "" : " = " + factors)
      + ". SK check   ·   Count [" + es.join(", ") + "] gives " + ufRead.count(es) + ".";
    el("ufSwap").textContent = h === 121 ? "Try 122 pairs" : "Try 121 pairs";
  }
  ufN.onchange = ufChange;
  ufPair.onchange = ufShow;
  ufTarget.onchange = ufInverse;
  el("ufSwap").onclick = () => { ufTarget.value = +ufTarget.value === 121 ? "122" : "121"; ufInverse(); };
  el("ufTerms").textContent = "Side = " + uf.side + "\n\nCount = " + uf.count;
  ufN.value = "12";
  ufTarget.value = "121";
  ufChange();
  ufInverse();

  const pyData = SK_NUMBERS.pythagorean, pyRun = Symbolic.triangleTools(SK_NUMBERS);
  const pyTarget = el("pyTarget");
  const pyRules = {L:"u, u + v", M:"u + 2v, u + v", R:"u + 2v, v", D:"u, 2v",
                   A:"u, u + 2v", Q:"u + 2v, u", T:"u + 2v, 2v"};
  let pyTree = 1, pyStep = 0;
  const pyRow = () => pyData.examples[pyTarget.selectedIndex];
  const pyWord = () => pyRow().words[pyTree];
  for (const row of pyData.examples) pyTarget.add(new Option(row.sides.join(", "),row.sides.join("-")));
  const pyButtons = pyData.trees.map((name,i) => {
    const button = document.createElement("button");
    button.type = "button";
    button.onclick = () => { pyTree = i; pyStep = 0; pyDraw(); };
    el("pyTrees").append(button);
    return button;
  });
  function pyDraw() {
    const word = pyWord(), tree = pyData.trees[pyTree], prefix = word.slice(0,pyStep);
    pyButtons.forEach((b,i) => {
      const w = pyRow().words[i], length = pyRun.depth(w);
      b.textContent = pyData.trees[i] + "\n" + (w || "root") + "\n" + length + (length === 1 ? " move" : " moves");
      b.setAttribute("aria-pressed",String(i === pyTree));
    });
    const {pair:[u,v], sides:[x,y,z]} = pyRun.run(tree,prefix);
    el("pyProgress").textContent = tree + (word ? " · Move " + pyStep + " of " + word.length : " · Root");
    el("pyChange").textContent = (pyStep ? "Move " + tree[+prefix.at(-1)-1] : "Start") + " → (" + u + ", " + v + ")";
    el("pyEquation").textContent = x + "² + " + y + "² = " + z + "²";
    const a = Math.max(x,y), b = Math.min(x,y), scale = Math.min(196/a,126/b);
    const w = scale*a, h = scale*b, l = (220-w)/2, base = (150+h)/2, r = Math.min(10,h/3);
    el("pyOutline").setAttribute("d","M"+l+" "+base+"h"+w+"l-"+w+" -"+h+"Z");
    el("pyCorner").setAttribute("d","M"+l+" "+(base-r)+"h"+r+"v"+r);
    el("pyPrev").disabled = !pyStep;
    el("pyNext").disabled = el("pyFinish").disabled = pyStep === word.length;
    el("pyRule").textContent = Array.from(tree,(k,i) => (i+1) + " · " + k + " → (" + pyRules[k] + ")").join("     ");
    el("pyTerms").textContent = ["Route = " + pyData.routes[prefix],...Array.from(tree,k => k + " = " + pyData.ops[k]),
      "Shape = " + pyData.shape].join("\n\n");
  }
  pyTarget.onchange = () => { pyStep = 0; pyDraw(); };
  el("pyPrev").onclick = () => { pyStep--; pyDraw(); };
  el("pyNext").onclick = () => { pyStep++; pyDraw(); };
  el("pyFinish").onclick = () => { pyStep = pyWord().length; pyDraw(); };
  pyTarget.value = "17-144-145";
  pyStep = pyWord().length;
  pyDraw();

  const sg = Symbolic.sigmaTools(SK_NUMBERS), sgTarget = el("sgTarget");
  for (const key of Object.keys(SK_NUMBERS.sigma.examples)) sgTarget.add(new Option(key,key));
  function sgDraw() {
    const rows = SK_NUMBERS.sigma.examples[sgTarget.value];
    el("sgRows").replaceChildren();
    for (const row of rows) {
      const {n,sum} = sg.inspect(row);
      const powers = Array.from(row.factors,([p,e]) => e === 1 ? String(p) : p + "^" + e).join(" × ");
      const line = document.createElement("div");
      line.textContent = "n = " + n + (powers && powers !== String(n) ? " = " + powers : "")
        + "     ·     σ(" + n + ") = " + sum;
      el("sgRows").append(line);
    }
    const notes = {
      5:"No solution. For n from 1 to 5 the sums are 1, 3, 4, 7 and 6. A larger n already exceeds 5.",
      21:"No solution. Multiplying σ(2) by σ(4) gives 21, but both powers use the same prime. In fact σ(8) = 15.",
      31:"1 + 2 + 4 + 8 + 16 and 1 + 5 + 25 both give 31."
    };
    el("sgNote").textContent = notes[sgTarget.value] || "Each row reads the same SK record two ways, once for n and once for its divisor sum σ(n).";
  }
  sgTarget.value = "31";
  sgTarget.onchange = sgDraw;
  sgDraw();
  const sgPrimes = [3,5,17,257,65537];
  const sgCounts = sgPrimes.map(p => {
    const label = document.createElement("label"), select = document.createElement("select");
    label.textContent = p;
    for (const i of [0,1,2]) select.add(new Option(i,i));
    select.onchange = sgCheck;
    label.append(select);
    el("sgInputs").append(label);
    return select;
  });
  function sgCheck() {
    const counts = sgCounts.map(box => +box.value);
    const sum = sgPrimes.reduce((m,p,i) => m*BigInt(p)**BigInt(counts[i]),1n);
    const e = sg.exponent([...counts,0]);
    el("sgSum").textContent = "Target sum = " + sum.toLocaleString("en-US");
    el("sgPolygon").textContent = sum === 1n ? "One side cannot form a polygon."
      : counts.includes(2) ? "A repeated prime also rules out straightedge and compass construction."
      : "A regular polygon with this many sides can be constructed with straightedge and compass.";
    el("sgAnswer").textContent = e === null
      ? "No solution. " + (counts.includes(2) ? "A prime occurs twice." : "A prime is missing before a later one.")
      : "Unique solution   ·   n = 2^" + e + " = " + (2**e).toLocaleString("en-US") + ".";
  }
  function sgSet(counts) {
    sgCounts.forEach((box,i) => { box.value = counts[i]; });
    sgCheck();
  }
  el("sgAll").onclick = () => sgSet([1,1,1,1,1]);
  el("sgGap").onclick = () => sgSet([1,1,0,1,1]);
  el("sgRepeat").onclick = () => sgSet([2,1,1,1,1]);
  el("sgClear").onclick = () => sgSet([0,0,0,0,0]);
  el("sgTerms").textContent = ["value","block","inverse"].map(key =>
    key + " = " + SK_NUMBERS.sigma.terms[key]).join("\n\n");
  sgSet([1,1,1,1,1]);

  const prTools = Symbolic.practicalTools(SK_NUMBERS);
  const prN = el("prN"), prCopies = el("prCopies"), prTarget = el("prTarget");
  for (const n of Object.keys(SK_NUMBERS.practical.examples)) prN.add(new Option(n,n));
  let prPlan;
  function prDraw() {
    const x = +prTarget.value, n = +prN.value, r = +prCopies.value;
    const {u,total,scales} = prPlan, result = prPlan.solve(x);
    const taken = result ? result.items.slice() : [];
    el("prCoins").replaceChildren();
    for (let d=1; d<=n; d++) if (n%d === 0) for (let i=0; i<r; i++) {
      const chip = document.createElement("span"), j = taken.indexOf(d);
      chip.textContent = d;
      if (j >= 0) { chip.className = "prTaken"; taken.splice(j,1); }
      el("prCoins").append(chip);
    }
    el("prReach").textContent = "Total " + total + "   ·   All sums from 0 through " + u
      + (u === total ? " are possible. No gaps." : " are possible. First gap at " + (u+1) + ".");
    for (const button of el("prStrip").children) button.setAttribute("aria-pressed",String(+button.textContent === x));
    el("prAnswer").textContent = !result ? x + " cannot be made."
      : !x ? "0 · Take no divisors." : x + " = " + result.items.join(" + ");
    let why;
    if (x <= u) why = "The SK program constructs this sum inside the continuous range.";
    else if (x === u+1) why = "The smaller divisors add up to " + u + ". The next one is " + scales.at(-2) + ".";
    else if (!result) why = "No combination of the scaled groups reaches this target.";
    else why = "Beyond the first gap, combine groups as " + result.parts.map(([d,c]) => d + " × " + c).join(" + ")
      + ". Each unscaled sum lies between 0 and " + u + ".";
    el("prWhy").textContent = why;
  }
  function prChange() {
    const previous = prTarget.value || "4";
    prPlan = prTools.prepare(+prN.value,+prCopies.value);
    prTarget.options.length = 0;
    el("prStrip").replaceChildren();
    for (let i=0; i<=prPlan.total; i++) {
      prTarget.add(new Option(i,i));
      if (i>20) continue;
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = i;
      if (!prPlan.can(i)) button.className = "prGap";
      button.setAttribute("aria-label","Target " + i + (prPlan.can(i) ? ", possible" : ", gap"));
      button.onclick = () => { prTarget.value = i; prDraw(); };
      el("prStrip").append(button);
    }
    prTarget.value = Math.min(+previous,prPlan.total);
    el("prTerms").textContent = "Record = " + SK_NUMBERS.practical.examples[prN.value].card
      + "\n\nLimit = " + SK_NUMBERS.practical.terms.limit + "\n\nPick = " + SK_NUMBERS.practical.terms.pick;
    prDraw();
  }
  prN.onchange = prCopies.onchange = prChange;
  prTarget.onchange = prDraw;
  prN.value = "70";
  prChange();

  const partTools = Symbolic.partitionTools(SK_NUMBERS);
  const partTotal = el("partTotal"), partStart = el("partStart");
  const partText = p => p.length ? p.join(" + ") : "∅";
  for (const key of ["part", "pack", "odd"]) el(key+"Term").textContent = SK_NUMBERS.partitions[key];
  for (let n = 0; n <= 10; n++) partTotal.add(new Option(n, n));
  partTotal.value = 9;
  function showPartitions() {
    const n = +partTotal.value, total = partTools.total(n);
    const rows = new Map(), inputs = [], body = el("partTable").tBodies[0];
    partStart.replaceChildren();
    body.replaceChildren();
    function visit(left, bound, parts) {
      if (!left) {
        const odd = partText(partTools.transform(parts, "odd"));
        const packed = partText(partTools.transform(parts, "pack"));
        if (!rows.has(odd)) rows.set(odd, {odd, packed, count:0});
        const row = rows.get(odd);
        if (row.packed !== packed) throw Error("Inconsistent partition family");
        row.count++;
        partStart.add(new Option(partText(parts), inputs.length));
        inputs.push({parts, row});
      }
      for (let i = Math.min(left, bound); i > 0; i--) visit(left-i, i, [...parts, i]);
    }
    visit(n, n, []);
    if (inputs.length !== total) throw Error("Wrong partition count");
    for (const row of rows.values()) {
      row.tr = body.insertRow();
      for (const value of [row.odd, row.packed, row.count]) row.tr.insertCell().textContent = value;
    }
    function selectPartition() {
      const {parts, row} = inputs[partStart.selectedIndex];
      const packed = partText(partTools.transform(parts, "odd", "pack"));
      const odd = partText(partTools.transform(parts, "pack", "odd"));
      if (packed !== row.packed || odd !== row.odd) throw Error("Composition failed");
      for (const r of rows.values()) r.tr.setAttribute("aria-current", r === row);
      el("partResult").textContent = "Pack(P) = Pack(OddParts(P)) = " + packed +
        "\nOddParts(P) = OddParts(Pack(P)) = " + odd;
    }
    el("partSummary").textContent = n ? "Part(" + n + ") = " + total +
      ". Odd and distinct partitions pair up in the " + rows.size + (rows.size === 1 ? " row below." : " rows below.") :
      "Zero has one partition, the empty list ∅. It satisfies both conditions.";
    if (n === 9) partStart.selectedIndex = inputs.findIndex(r => String(r.parts) === "3,3,2,1");
    partStart.onchange = selectPartition;
    selectPartition();
  }
  partTotal.onchange = showPartitions;
  showPartitions();

  const forwardPick = el("forwardPick"), forwardGrid = el("forwardGrid");
  const forwardCases = [[[5, 8], 27, 13], [[5, 8], 67, 27], [[3, 4], 5, 1], [[3, 4, 5], 2, 1]];
  el("forwardTerm").textContent = SK_NUMBERS.forward.allow;
  function showForward() {
    const [weights, last, initial] = forwardCases[forwardPick.selectedIndex];
    const rows = Array.from({length:last+1}, () => []);
    function collect(i, total, moves) {
      if (i === weights.length) {
        rows[total].push("(" + moves.join(", ") + ")");
        return;
      }
      for (let c = 0; total+c*weights[i] <= last; c++)
        collect(i+1, total+c*weights[i], [...moves, c]);
    }
    collect(0, 0, []);
    function pick(n) {
      const m = last-n;
      const read = i => {
        const value = Symbolic.forward(SK_NUMBERS, weights, i);
        if (value !== rows[i].length) throw Error("Coefficient and enumeration disagree");
        return value;
      };
      const x = read(n), y = read(m);
      Array.from(forwardGrid.children).forEach((button, i) => {
        button.setAttribute("aria-pressed", i === n);
        button.toggleAttribute("data-pair", i === m);
      });
      const line = (i, v) => "R(" + i + ") = " + v + "   " + (v ? rows[i].join(" or ") : "unreachable");
      el("forwardPair").textContent = line(n, x) + "\n" + line(m, y) +
        "\n" + n + " + " + m + " = " + last + "     " + x + " + " + y + " = " + (x+y);
      el("forwardWhy").textContent = weights.length === 3 ?
        "The rule breaks here. At 1 the partner is also 1, and both counts are zero. At 0 and 2 the counts add to one." :
        (last === 67 ? "The counts always add to two. A gap faces a double solution. A single solution faces another single solution." :
        "The counts always add to one. Exactly one position in each pair is reachable.");
    }
    forwardGrid.replaceChildren();
    rows.forEach((row, n) => {
      const button = document.createElement("button"), count = document.createElement("b");
      button.setAttribute("aria-label", "Position " + n + ", solutions " + row.length);
      button.toggleAttribute("data-gap", !row.length);
      count.textContent = row.length;
      button.append(String(n), count);
      button.onclick = () => pick(n);
      forwardGrid.append(button);
    });
    pick(initial);
  }
  forwardPick.onchange = showForward;
  showForward();

  const ea = el("euclidA"), eb = el("euclidB"), ec = el("euclidC"), shift = el("euclidShift");
  for (const select of [ea, eb, ec, shift]) {
    const lo = select === shift ? -12 : 0;
    const hi = select === shift ? 12 : select === ec ? 31 : SK_NUMBERS.euclid.limit;
    for (let i = lo; i <= hi; i++) select.add(new Option(i, i));
  }
  ea.value = 8;
  eb.value = 5;
  ec.value = 1;
  el("euclidTerm").textContent = SK_NUMBERS.euclid.euclid;
  el("solveTerm").textContent = SK_NUMBERS.euclid.solve;
  function showEuclid() {
    const a = +ea.value, b = +eb.value, c = +ec.value;
    const {d, x, y} = Symbolic.euclid(SK_NUMBERS, a, b);
    const answer = Symbolic.euclid(SK_NUMBERS, a, b, c);
    const equation = (u, v) => a + " × " + (u < 0 ? "(" + u + ")" : u) +
      (v < 0 ? " − " : " + ") + b + " × " + Math.abs(v);
    el("euclidCertificate").textContent = "gcd(" + a + ", " + b + ") = " + d +
      (d ? "\n" + equation(x, y) + " = " + d : " by convention");
    el("euclidFamily").hidden = !answer || !d;
    const result = el("euclidResult");
    if (!d) {
      result.textContent = c ? "Both steps are zero. Only zero is reachable." :
        "Every integer pair works. Both steps are zero.";
      return;
    }
    if (!answer) {
      result.textContent = "No integer solution. Both steps are multiples of " + d +
        ", but " + c + " is not.";
      return;
    }
    result.textContent = "SK found (x, y) = (" + answer.x + ", " + answer.y + "). " +
      equation(answer.x, answer.y) + " = " + c + ".";
    shift.value = 0;
    shift.onchange = () => {
      const u = answer.x + (b/d)*Number(shift.value), v = answer.y - (a/d)*Number(shift.value);
      el("euclidLine").textContent = "(x, y) = (" + u + ", " + v + ")\n" + equation(u, v) + " = " + c;
    };
    shift.onchange();
  }
  ea.onchange = eb.onchange = ec.onchange = showEuclid;
  showEuclid();

  const primePick = el("primePick"), primeMode = el("primeMode");
  for (const {blocks, value} of SK_NUMBERS.primes.examples) {
    const label = blocks.map(([p, e]) => p + (e === 2 ? "²" : "")).join(" × ");
    primePick.add(new Option(label && (blocks.length > 1 || blocks[0][1] > 1) ? label + " = " + value : label || "1 (empty product)", value));
  }
  function showPrimeReading() {
    const i = primePick.selectedIndex, mode = primeMode.selectedIndex;
    const {blocks, value, need, pair: [x, y]} = SK_NUMBERS.primes.examples[i];
    const run = Symbolic.primeReading(SK_NUMBERS, i, mode);
    const args = blocks.map(([p, e]) => "(h " + p + " " + e + ")");
    const body = args.reduceRight((r, a) => r ? "(B " + a + " " + r + ")" : a, "");
    el("primeLine").textContent = "F := [h] " + (body || "1") + "\nF " +
      (mode ? "Need" : "Value") + "  reads as  " + run.answer + "  (using f and x)";
    const kept = blocks.filter(([p, e]) => p % 4 === 3 && e % 2).map(([p]) => p);
    el("primeReason").textContent = !mode ? "Raise each prime to its exponent and multiply." :
      kept.length ? "Keep " + kept.join(" and ") + ". The least positive multiplier is " + need + "." :
      "No prime needs another copy. The least positive multiplier is 1.";
    el("primeExample").textContent = "Check: " + value + " × " + need + " = " +
      (value * need) + " = " + x + "² + " + y + "².";
    Symbolic.showSteps(el("primeSteps"), run);
  }
  primePick.onchange = primeMode.onchange = showPrimeReading;
  showPrimeReading();

  const tiesPick = el("tiesPick");
  function showTies() {
    const i = tiesPick.selectedIndex;
    const [size, steps, left, right] = Symbolic.tiedOne(SK_NUMBERS, i);
    el("tiesSolo").textContent = size + " S and K symbols. Reading 1 alone takes " + steps + " SK steps.";
    const body = el("tiesRuns").tBodies[0];
    body.replaceChildren();
    [left, right].forEach((cost, side) => {
      const row = body.insertRow(), label = document.createElement("th");
      label.scope = "row";
      label.textContent = side ? "A ⋄ (B ⋄ C)" : "(A ⋄ B) ⋄ C";
      row.append(label);
      row.insertCell().textContent = starCell(SK_NUMBERS.ties.pairs[0]);
      row.insertCell().textContent = cost.toLocaleString("en-US");
      if (cost === Math.min(left, right)) row.classList.add("fewest");
    });
    el("tiesStory").textContent = (left < right ? "Left" : "Right") + " grouping saves " +
      Math.abs(left-right) + " steps. Switch the term for 1 to reverse the result.";
    el("tiesTerm").textContent = SK_NUMBERS.ties.terms[i];
  }
  tiesPick.onchange = showTies;
  showTies();
  const uses = el("tiesUses");
  function showUses() {
    const k = +uses.value;
    const [early, late] = [0, 1].map(i => Symbolic.reuseOne(SK_NUMBERS, i, k));
    const body = el("usesRuns").tBodies[0];
    body.replaceChildren();
    ["Repeat the whole call", "Repeat its argument"].forEach((name, i) => {
      const row = body.insertRow(), label = document.createElement("th");
      label.scope = "row";
      label.textContent = name;
      row.append(label);
      [early[i], late[i]].forEach(cost => {
        const cell = row.insertCell();
        cell.textContent = cost;
        if (cost < Math.max(early[i], late[i])) cell.classList.add("fewest");
      });
    });
  }
  uses.onchange = showUses;
  showUses();
  showWindow();
  showStar();

  const labels = {
    "1110":"NAND", "0001":"AND", "0111":"OR", "0110":"Exclusive OR",
    "1001":"Equivalence", "1000":"NOR", "1101":"m implies n", "1011":"n implies m",
    "0010":"m and not n", "0100":"n and not m", "0011":"m is positive", "0101":"n is positive",
    "1100":"m is zero", "1010":"n is zero", "0000":"Always false", "1111":"Always true"
  };
  const test = el("logicTest"), a = el("logicM"), b = el("logicN");
  for (const [bits, name] of Object.entries(labels)) test.add(new Option(name, bits));
  test.value = "1110";
  for (const select of [a, b]) for (const i of range) select.add(new Option(i, i));
  a.value = 2;
  b.value = 3;
  for (const select of [test, a, b]) select.onchange = decide;
  function decide() {
    const bits = test.value, m = +a.value, n = +b.value;
    const row = SK_NUMBERS.tests[bits];
    const run = Symbolic.logic(SK_NUMBERS, bits, m, n);
    const name = Symbolic.write(row.tree);
    const actual = name.replaceAll("m", m).replaceAll("n", n);
    el("logicFormula").textContent = name + "   ·   " + actual + "   reads as " + run.answer;
    el("logicMeaning").textContent = "Shortest with " + row.cost +
      (row.cost === 1 ? " symbol" : " symbols") + " from m, n and 0. Parentheses are free.";
    const grid = el("truthGrid");
    grid.replaceChildren();
    for (let i = 0; i < 4; i++) {
      const cell = document.createElement("div");
      cell.textContent = (i < 2 ? "m = 0" : "m > 0") + (i % 2 ? ", n > 0" : ", n = 0");
      const value = document.createElement("b");
      value.textContent = bits[i];
      cell.append(value);
      if (i === 2 * (m > 0) + (n > 0)) cell.setAttribute("aria-current", "true");
      grid.append(cell);
    }
    Symbolic.showSteps(el("logicSteps"), run);
  }
  decide();
})();
