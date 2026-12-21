"use strict";

// The atlas exports fully parenthesized applications. Keep the tree intact.
const Symbolic = (() => {
  function parse(source) {
    const tokens = source.replace(/\s/g, "");
    let i = 0;
    function read() {
      const c = tokens[i++];
      if (c === "K" || c === "S") return c;
      if (c !== "(") throw Error("Expected a closed SK expression");
      const node = [read(), read()];
      if (tokens[i++] !== ")") throw Error("Unclosed SK application");
      return node;
    }
    const term = read();
    if (i !== tokens.length) throw Error("Trailing terms");
    return term;
  }

  function write(t, argument = false) {
    if (typeof t === "string") return t;
    const text = write(t[0]) + " " + write(t[1], true);
    return argument ? "(" + text + ")" : text;
  }

  function contract(t) {
    const [f, x] = t;
    if (Array.isArray(f)) {
      const [g, y] = f;
      if (g === "K") return {rule: "K", term: y};
      if (Array.isArray(g) && g[0] === "S")
        return {rule: "S", term: [[g[1], x], [y, x]]};
    }
    return null;
  }

  function next(t, inside = false) {
    if (typeof t === "string") return null;
    if (!inside) {
      const root = contract(t);
      if (root) return root;
    }
    const [f, x] = t;
    const left = next(f, inside);
    if (left) return {rule: left.rule, term: [left.term, x]};
    const right = next(x, inside);
    if (right) return {rule: right.rule, term: [f, right.term]};
    return inside ? contract(t) : null;
  }

  function pair(u, v) {
    const identity = [["S", "K"], "K"];
    return [["S", [["S", identity], ["K", u]]], ["K", v]];
  }

  function trace(term, goal, steps, inside = false) {
    const path = [write(term)];
    const rules = [];
    for (let i = 0; i < steps; i++) {
      const change = next(term, inside);
      if (!change) throw Error("Stopped before the recorded step count");
      term = change.term;
      rules.push(change.rule);
      path.push(write(term));
    }
    if (next(term) || write(term) !== write(goal))
      throw Error("The SK result does not match the named output");
    return {path, rules};
  }

  function calculate(data, model, inputs) {
    const row = data.models ? data.models[model] : data;
    const elements = row.elements || data.elements;
    const coords = data.coordinates?.map(parse);
    const points = elements ? elements.map(parse) : coords.flatMap(u => coords.map(v => pair(u, v)));
    const index = inputs.length === 2 ? inputs[0] * points.length + inputs[1] : inputs[0];
    const output = data.action[index];
    const operator = parse(row.term);
    const term = inputs.reduce((f, i) => [f, points[i]], operator);
    return {coords, points, operator, output, ...trace(term, points[output], row.steps[index])};
  }

  function numbers(data) {
    const terms = Object.fromEntries(Object.entries(data.terms).map(([k, t]) => [k, parse(t)]));
    const {I, N} = terms;
    function numeral(k) {
      if (k === 0) return ["K", I];
      let t = I;
      for (let i = 1; i < k; i++) t = [N, t];
      return t;
    }
    return {...terms, numeral};
  }

  function arithmetic(data, mode, m, n) {
    const {B, N, A, Z, P, T, D, numeral} = numbers(data);
    const binary = ["add", "multiply", "subtract", "leq", "via"].includes(mode);
    const key = [mode, m, ...(binary ? [n] : [])].join("-");
    const [answer, steps] = data.cases[key];
    const a = numeral(m), b = binary && numeral(n);
    let term;
    switch (mode) {
      case "read": term = a; break;
      case "subtract": term = [[b, P], a]; break;
      case "via": term = [Z, [[b, P], a]]; break;
      case "leq": term = [[[a, T], numeral(0)], [[b, T], D]]; break;
      case "add": case "multiply": term = [[mode === "add" ? A : B, a], b]; break;
      default: term = [{next:N, zero:Z, pred:P}[mode], a];
    }
    let goal = "x";
    for (let i = 0; i < answer; i++) goal = ["f", goal];
    return {answer, ...trace([[term, "f"], "x"], goal, steps)};
  }

  function choose(data, probe, mode, m, n) {
    const {numeral, T, D} = numbers(data);
    const row = data.choice[probe];
    const v = parse(row.term);
    const steps = row.cases[m * (data.limit + 1) + n][mode];
    const a = numeral(m), b = numeral(n);
    const constant = x => ["K", x];
    const compare = u => [[[a, T], [["S", v], constant(u)]], [[b, T], D]];
    const branch = (p, q, r) => [[compare(constant(constant(p))), constant(q)], r];
    if (mode === "pick") {
      const goal = m < n ? "a" : m === n ? "b" : "c";
      return {answer:goal, ...trace(branch("a", "b", "c"), goal, steps)};
    }
    const [term, answer] = {
      order: [compare(numeral(2)), m < n ? 2 : m === n ? 1 : 0],
      equal: [compare(numeral(0)), +(m === n)],
      min: [branch(a, a, b), Math.min(m, n)],
      max: [branch(b, b, a), Math.max(m, n)]
    }[mode];
    let goal = "x";
    for (let i = 0; i < answer; i++) goal = ["f", goal];
    return {answer, ...trace([[term, "f"], "x"], goal, steps)};
  }

  function parity(data, probe, mode, n) {
    const {numeral} = numbers(data);
    const seed = +(mode === "even");
    const answer = (n + seed) % 2;
    const term = [[numeral(n), parse(data.choice[probe].term)], numeral(seed)];
    return {answer, ...trace([[term, "f"], "x"], answer ? ["f", "x"] : "x",
      data.parity[mode][n][probe])};
  }

  function flip(data, order, mode, n) {
    const {numeral} = numbers(data);
    const seed = +(mode === "even"), answer = (seed + n) % 2;
    const term = [[numeral(n), parse(data.flip.term)], numeral(seed)];
    const row = data.flip[mode][n][order];
    return {answer, ...trace([[term, "f"], "x"], answer ? ["f", "x"] : "x",
      row.steps, order === "inner")};
  }

  const apply = (t, ...args) => args.reduce((f, a) => [f, a], t);

  function remainderTerm(data, a, b) {
    const {I, numeral} = numbers(data);
    const p = apply(b, "K", I, "K");
    const t = apply(a, apply("S", I, ["K", p]), p);
    return apply(b, parse(data.remainder.c), ["K", t], numeral(0));
  }

  function remainder(data, n, m) {
    const {I, numeral} = numbers(data), row = data.remainder;
    const expand = (a, b) => remainderTerm(data, a, b);
    const closed = parse(row.term);
    trace(apply(closed, "n", "m"), expand("n", "m"), 48);
    // Display the cycle by reducing the actual state applied to its starting term.
    function normal(t) {
      for (let i = 0; i <= 500; i++) {
        const change = next(t);
        if (!change) return t;
        t = change.term;
      }
      throw Error("Unresolved remainder state");
    }
    const start = normal(apply(numeral(m), "K", I, "K"));
    const cycle = [];
    let state = start;
    for (let i = 0; i < m; i++) {
      cycle.push(write(state));
      state = normal([state, start]);
    }
    if (new Set(cycle).size !== m || write(state) !== cycle[0])
      throw Error("Unexpected cycle length");
    const history = [0];
    for (let i = 0; i < n; i++) {
      state = normal([state, start]);
      history.push(cycle.indexOf(write(state)));
    }
    const answer = history.at(-1);
    let goal = "x";
    for (let i = 0; i < answer; i++) goal = ["f", goal];
    const t = expand(numeral(n), numeral(m));
    return {answer, cycle, history, closed:write(closed),
      ...trace(apply(t, "f", "x"), goal, row.rows[m-1][n])};
  }

  // Retain immutable terms. Only format the two lines the reader is viewing.
  function record(t, steps) {
    const history = [t], rules = [];
    for (let i = 0; i < steps; i++) {
      const change = next(t);
      if (!change) throw Error("Stopped before the recorded step count");
      t = change.term;
      history.push(t);
      rules.push(change.rule);
    }
    if (next(t)) throw Error("The result still reduces");
    return {result:t, rules, line:i => write(history[i])};
  }

  function division(data, n, m, mode) {
    const {I, T, N, numeral} = numbers(data), row = data.division;
    const send = a => apply("S", I, ["K", a]);
    function expand(a, b) {
      const start = apply(b, "K", send(numeral(0)), "K");
      const carry = apply("S", apply("S", ["K", [b, "K"]], apply("S", ["K", T], N)), ["K", "K"]);
      const state = apply(a, send(carry), start);
      return apply(b, parse(row.load), ["K", state], numeral(0));
    }
    const closed = parse(row.term);
    trace(apply(closed, "n", "m"), expand("n", "m"), 54);
    const reader = ["h", "K", ["S", "K"]][mode];
    const run = record([expand(numeral(n), numeral(m)), reader], row.rows[m-1][n][mode]);
    const t = run.result;
    if (!mode && t[0][0] !== "h") throw Error("Unexpected division result");
    function read(a) {
      let i = 0;
      while (Array.isArray(a) && write(a[0]) === write(N)) {
        i++;
        a = a[1];
      }
      if (write(a) !== write(numeral(0))) throw Error("Expected successors of zero");
      return i;
    }
    const values = mode ? [read(t)] : [read(t[0][1]), read(t[1])];
    return {values, ...run, closed:write(closed)};
  }

  function directTest(data, x, y) {
    const {I, T} = numbers(data);
    const p = apply(y, parse(data.divisibility.cell), "K", T, I);
    const step = apply("S", apply("S", I, ["K", p]), ["K", I]);
    return apply(x, step, "K", "a", ["K", "b"]);
  }

  function six(data, index, task) {
    const {B, numeral} = numbers(data), row = data.sixes[index];
    const term = apply(B, ...row.factors.map(numeral));
    const input = task ? directTest(data, numeral(task), term) : apply(term, "f", "x");
    const run = record(input, row.costs[task]);
    let goal = "x";
    for (let i = 0; i < 6; i++) goal = ["f", goal];
    if (write(run.result) !== (task ? "b" : write(goal))) throw Error("Unexpected result for six");
    return {...run, answer:write(run.result), term:write(term)};
  }

  function five(data, index, task) {
    return readPower(data, data.fives[index], task, task ? [task+1] : []);
  }

  function nested(data, index, task) {
    return readPower(data, data.nested[index], task, [[], [2], [3], [2, 2]][task]);
  }

  function readPower(data, row, task, bases) {
    const term = parse(row.term);
    const number = apply(term, ...bases.map(numbers(data).numeral));
    const run = record(apply(number, "f", "x"), row.costs[task]);
    let tail = run.result, answer = 0;
    while (Array.isArray(tail) && tail[0] === "f") {
      answer++;
      tail = tail[1];
    }
    const expected = bases.reduce((exponent, base) => base**exponent, row.gaps.length);
    if (tail !== "x" || answer !== expected) throw Error("Unexpected power");
    return {...run, answer, term:write(term)};
  }

  function divides(data, n, m, mode) {
    const {numeral} = numbers(data), row = data.divisibility;
    const direct = (x, y) => directTest(data, x, y);
    const closed = parse(row.term);
    trace(apply(closed, "n", "m", "a", "b"), direct("n", "m"), 56);
    const costs = m === null ? [row.rows[row.limit+1][n][0], data.blocks.costs[n]] : row.rows[m][n];
    if (costs[mode] == null) throw Error("Remainder needs a positive finite divisor");
    const x = numeral(n), y = m === null ? parse(mode ? data.blocks.term : row.more) : numeral(m);
    const term = mode && m !== null ? apply(remainderTerm(data, x, y), ["K", "b"], "a") : direct(x, y);
    const run = record(term, costs[mode]);
    if (!["a", "b"].includes(run.result)) throw Error("Expected one of two branches");
    return {...run, costs, closed:write(closed)};
  }

  function logic(data, bits, m, n) {
    const {numeral} = numbers(data);
    const row = data.tests[bits];
    const values = {m:numeral(m), n:numeral(n), 0:numeral(0)};
    const fill = t => Array.isArray(t) ? t.map(fill) : values[t];
    const answer = +bits[2 * (m > 0) + (n > 0)];
    const steps = row.steps[m * (data.limit + 1) + n];
    return {answer, ...trace([[fill(row.tree), "f"], "x"], answer ? ["f", "x"] : "x", steps)};
  }

  function prefix(data, index, stop) {
    const row = data.prefixes[index], term = parse(row.term);
    let t = apply(term, numbers(data).numeral(2), "f", "x");
    const path = [write(t)], rules = [];
    for (;;) {
      let count = 0, tail = t;
      while (Array.isArray(tail) && tail[0] === "f") {
        count++;
        tail = tail[1];
      }
      if (count === stop) {
        if (rules.length !== row.costs[stop-1] || (stop === 8 && tail !== "x"))
          throw Error("Unexpected prefix cost or result");
        return {path, rules, term:write(term)};
      }
      const change = next(t);
      if (!change || rules.length >= row.costs[stop-1]) throw Error("Missing action");
      t = change.term;
      rules.push(change.rule);
      path.push(write(t));
    }
  }

  function squares(data, index, n) {
    const {search, decoders, observer} = data.squares;
    return readSolution(apply(parse(search), parse(decoders[index]), numbers(data).numeral(n), observer, "m"));
  }

  function partitionTools(data, listObserver) {
    const {numeral} = numbers(data);
    const terms = Object.fromEntries(Object.entries(data.partitions).map(([k, s]) => [k, parse(s)]));
    function observe(t) {
      for (let i = 0; i <= 500000; i++) {
        const change = next(t);
        if (!change) return t;
        t = change.term;
      }
      throw Error("Unknown: list observation budget exhausted");
    }
    function read(t) {
      let n = 0;
      while (Array.isArray(t) && t[0] === "f") {
        n++;
        t = t[1];
      }
      if (t !== "x") throw Error("Malformed numeral");
      return n;
    }
    function total(n) {
      return read(observe(apply(terms.part, numeral(n), "f", "x")));
    }
    function transform(parts, ...actions) {
      let t = parts.reduceRight((rest, p) => apply(terms.cons, numeral(p), rest), terms.nil);
      for (const action of actions) t = [terms[action], t];
      return values(t).sort((a, b) => b-a);
    }
    function values(t) {
      t = (listObserver || observe)(apply(terms.fold, apply(terms.read, "pair", "f", "x"), "end", t));
      const result = [];
      while (t !== "end") {
        if (t[0][0] !== "pair") throw Error("Malformed list");
        result.push(read(t[0][1]));
        t = t[1];
      }
      return result;
    }
    return {total, transform, values, observe, read, value:t => read(observe(apply(t, "f", "x")))};
  }

  function permutationTools(data) {
    const {B, I, numeral} = numbers(data);
    const {value, values} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.permutations).map(([k, s]) => [k, parse(s)]));
    function inspect(n, p) {
      const len = numeral(n);
      return {row:values(apply(ops.row, len, p)), inv:value(apply(ops.inv, len, p)),
              odd:value(apply(ops.parity, len, p))};
    }
    function block(m, n) {
      const a = numeral(m), b = numeral(n);
      const result = inspect(m+n, apply(ops.block, a, b));
      const product = value(apply(B, a, b));
      if (result.inv !== product || result.odd !== product % 2)
        throw Error("Block crossings and multiplication disagree");
      return {...result, product};
    }
    function swaps(n, indices) {
      let p = I;
      for (const i of indices) p = apply(B, p, apply(numeral(i), B, ops.swap));
      return inspect(n, p);
    }
    return {block, swaps};
  }

  function factoradicTools(data) {
    const {B,I,numeral} = numbers(data);
    const {values,read} = partitionTools(data,normalizeList);
    const ops=Object.fromEntries(Object.entries(data.factoradic).map(([k,s])=>[k,parse(s)]));
    const row=parse(data.permutations.row), cons=parse(data.partitions.cons), nil=parse(data.partitions.nil);
    function inspect(m,w) {
      const order=p=>values(apply(row,numeral(m+1),p));
      const draw=[ops.deal,w], back=[ops.undo,w];
      return {digits:values(apply(w,cons,nil)), picks:order(draw),
              restored:order(apply(B,draw,back))};
    }
    function rank(n) {
      const w=apply(ops.digits,numeral(3),numeral(n));
      return {...inspect(3,w),value:read(normalizeList(apply(ops.value,w,"f","x")))};
    }
    const ones=m=>inspect(m,apply(ops.prefix,numeral(m),[ops.repeat,I]));
    function stop(m) {
      return values(apply(row,numeral(m+1),[ops.open,numeral(m)]));
    }
    function seek(target,b) {
      const skips=target.map((x,i)=>x-1-target.slice(0,i).filter(y=>y<x).length);
      const index=skips.reduce((s,d,i)=>s+d*b**i,0);
      let m=b*(index+1);
      for(let j=1;j<b;j++) m+=j**(j+1);
      return {m,skips,picks:stop(m)};
    }
    return {rank,ones,stop,seek};
  }

  function fractionDigitTools(data) {
    const {numeral}=numbers(data), {read,values}=partitionTools(data,normalizeList);
    const word=parse(data.fractionDigits.word), at=parse(data.fractionDigits.at);
    const cons=parse(data.partitions.cons), nil=parse(data.partitions.nil);
    const value=t=>read(normalizeList(apply(t,"f","x")));
    const rank=parse(data.factoradic.value), deal=parse(data.factoradic.deal);
    const row=parse(data.permutations.row);
    return (q,a,c,index)=>{
      if(![q,a,c,index].every(Number.isSafeInteger) || q<1 || q>12 ||
         a<0 || a>=q || (c!==0 && c!==1) || index<1 || index>1203)
        throw Error("Outside the factorial fraction demo range");
      // Compute the first legal column modulo q.
      let first=1, residue=(a-2*c)%q;
      while(residue) residue=(residue*(++first))%q;
      const j=Math.max(0,Math.floor((index-first)/q)), n=index-j*q;
      const args=[q,a,c].map(numeral);
      const prefix=m=>apply(word,...args,numeral(m));
      const w=prefix(3);
      const digit=k=>value(apply(at,...args,numeral(n-1),numeral(k)));
      const base=digit(0), step=n<first?null:digit(1)-base;
      return {first,n,j,base,step,digit:digit(j),digits:values(apply(prefix(8),cons,nil)),
              rank:value([rank,w]), cards:values(apply(row,numeral(4),[deal,w]))};
    };
  }

  function primeAdditionTools(data) {
    const {numeral}=numbers(data);
    const {one,x,y,add,mul,coeff}=Object.fromEntries(
      Object.entries(data.primeAddition).map(([k,t])=>[k,parse(t)]));
    const plus=(a,b)=>apply(add,a,b), times=(a,b)=>apply(mul,a,b);
    function support(t,bound) {
      const terms=[];
      for(let d=bound;d>=0;d--) for(let j=0;j<=d;j++) {
        const bit=normalizeList(apply(coeff,t,numeral(d-j),numeral(j),"yes","no"));
        if(bit==="yes") terms.push([d-j,j]);
        else if(bit!=="no") throw Error("Expected a coefficient");
      }
      return terms;
    }
    return n=>{
      if(!Number.isInteger(n) || n<0 || n>35) throw Error("Outside the prime addition demo");
      if(n%2===0 || n%3===0) return {obstruction:n%2===0?2:3};
      // At most two distinct prime factors in this range. Reserve Y and Y+1.
      const factors=[];
      let r=n, m=one, degree=0;
      for(let p=5;p<=r;p++) if(r%p===0) {
        const tag=factors.length?plus(y,one):y;
        factors.push(p);
        while(r%p===0) { r/=p; degree++; m=times(m,tag); }
      }
      const three=plus(x,m), six=times(x,three), nine=times(three,three);
      const bound=Math.max(degree,1);
      return {factors,three:support(three,bound),sum:support(plus(x,three),bound),
              six:support(six,bound+1),square:support(plus(times(x,x),nine),2*bound),
              triple:support(plus(six,nine),2*bound)};
    };
  }

  function recoverSumTools(data) {
    const {numeral,I}=numbers(data), {read}=partitionTools(data);
    const {terms,tables}=data.recoverSum;
    const {miss,entry,pair,sum}=Object.fromEntries(Object.entries(terms).map(([k,s])=>[k,parse(s)]));
    function solve(rows,inputs) {
      const t=rows.reduceRight((r,[x,y])=>apply(entry,numeral(x),numeral(y),r),miss);
      const term=inputs?apply(sum,t,...inputs.map(numeral)):[pair,t];
      const result=normalizeList(apply(term,I,apply("K",["K","missing"]),"f","x"));
      return result==="missing"?null:read(result);
    }
    function inspect(model,stage) {
      const keys=[17,10,15,425,14,21,833].slice(0,Math.max(0,3*stage-2));
      const rows=tables[model].filter(([i])=>i<10 || keys.includes(i));
      const answer=solve(rows);
      const t=new Map(rows), trials=[];
      for(const z of [1,5,7]) {
        const inputs=[2*z,3*z,z*z*t.get(6)];
        const missing=inputs.find(x=>!t.has(x));
        if(missing!==undefined) {
          trials.push({z,missing});
          break;
        }
        const [a,b,c]=inputs.map(x=>t.get(x));
        trials.push({z,a,b,c});
        if(a*b===c) break;
      }
      const found=trials.find(t=>t.a*t.b===t.c);
      if(answer!==(found?found.z:null)) throw Error("SK and the displayed trial disagree");
      return {answer,trials,rows};
    }
    return {inspect,solve};
  }

  function oneSidedTools(data) {
    const {numeral,I}=numbers(data), {read}=partitionTools(data);
    const step=parse(data.oneSided.step), end=parse(data.oneSided.end);
    return row=>{
      if(!row.length||row[0]!==1||row.length>8||row.some(x=>!Number.isInteger(x)||x<1||x>8)) throw Error("Invalid orbit sample");
      const chain=row.reduceRight((k,x)=>apply(step,numeral(x),k),end);
      const pair=normalizeList(apply(chain,I,I,I,"pair"));
      if(pair[0][0]!=="pair") throw Error("Expected a product pair");
      const value=t=>read(normalizeList(apply(t,"f","x")));
      return [value(pair[0][1]),value(pair[1])];
    };
  }

  function orderedSumTools(data) {
    const {numeral,I}=numbers(data), {read}=partitionTools(data);
    const ops=Object.fromEntries(Object.entries(data.orderedSum).map(([k,s])=>[k,parse(s)]));
    const value=t=>read(normalizeList(apply(t,"f","x")));
    return (key,x,y)=>{
      const op=ops[key], a=numeral(x), b=numeral(y);
      const one=apply(op,I,I), two=numeral(2);
      return {
        diagonal:value(one),
        choice:normalizeList(apply(ops.decode,op,"add","max")),
        direct:value(apply(op,a,b)),
        rebuilt:value(apply(ops.rebuild,op,a,b)),
        left:value(apply(op,one,two)),
        right:value(apply(op,I,apply(op,I,two)))
      };
    };
  }

  function sharedPrimeTools(data) {
    const {numeral}=numbers(data), {read}=partitionTools(data);
    const {packed,run,head,last}=Object.fromEntries(Object.entries(data.sharedPrimes).map(([k,s])=>[k,parse(s)]));
    const cons=parse(data.partitions.cons), nil=parse(data.partitions.nil);
    const list=xs=>xs.reduceRight((tail,x)=>apply(cons,x,tail),nil);
    const value=t=>read(normalizeList(apply(t,"f","x")));
    function inspect(x,y) {
      if (![x,y].every(n=>Number.isInteger(n)&&n>=1&&n<=100)) throw RangeError("Use 1 through 100");
      // Simulate the count oracle without building x^i y^j.
      const powers=[];
      for (let p=2;p<=Math.max(x,y);p++) {
        let a=0,b=0;
        while(x%p===0){x/=p;a++;}
        while(y%p===0){y/=p;b++;}
        if(a+b) powers.push([BigInt(a),BigInt(b)]);
      }
      const count=(i,j)=>powers.reduce((v,[a,b])=>v*(1n+a*i+b*j),1n);
      const base=count(1n,1n);
      if(base===1n) return {base,answer:0,rows:[]};
      const width=base.toString(2).length, stride=base**BigInt(width);
      const q=count(base,stride), rows=[];
      let rest=q;
      while(rest) {
        const row=[];
        for(let i=0;i<width;i++){row.push(Number(rest%base));rest/=base;}
        rows.push(row);
      }
      const input=list(rows.map(row=>list(row.map(numeral))));
      return {base,width,stride,q,rows,low:value(apply(run,[head,input])),
        high:value(apply(run,[last,input])),answer:value([packed,input])};
    }
    return inspect;
  }

  function commonPrimeTools(data) {
    const {numeral}=numbers(data), {read}=partitionTools(data);
    const terms=Object.fromEntries(Object.entries(data.commonPrimes).map(([k,s])=>[k,parse(s)]));
    const value=t=>read(normalizeList(apply(t,"f","x")));
    const count=(key,i,j,h)=>value(apply(terms[key],...[i,j,h].map(numeral)));
    function solve(key) {
      if(!["triangle","star","double"].includes(key)) throw RangeError("Squarefree examples only");
      return {divisors:count(key,1,1,2),shared:value([terms.triple,terms[key]])};
    }
    function general(key) {
      if(!["triangle","star","double"].includes(key)) throw RangeError("Squarefree examples only");
      return value(apply(terms.common,numeral(3),apply(terms[key],numeral(1),numeral(1))));
    }
    return {count,solve,general};
  }

  function primeScanTools(data) {
    const {terms,examples,markers}=data.primeScan, {read}=partitionTools(data);
    const ask=parse(terms.ask), scan=parse(terms.scan), show=parse(terms.show);
    function unpack(term) {
      let out=normalizeWithin(apply(term,apply(show,"emit","f","x")),2500000);
      const counts=[];
      for(let j=0;j<markers.length;j++) {
        counts.unshift(read(out[1]));
        out=out[0];
      }
      if(out!=="emit") throw Error("Malformed SK scan");
      return counts;
    }
    function solve(i) {
      if(!Number.isInteger(i)||!examples[i]) throw RangeError("Choose a squarefree triple");
      const {term,xs}=examples[i];
      const counts=unpack([scan,[ask,parse(term)]]);
      const answer=counts.reduce((v,c,j)=>v*markers[j]**c,1);
      return {xs,counts,answer};
    }
    function compare(i) {
      if(!Number.isInteger(i)||!examples[i]) throw RangeError("Choose a squarefree triple");
      const {macros,plans}=data.primeSplit, d=parse(examples[i].term);
      let reference;
      const rows=plans.map(({weights,asks,decoder,costs})=>{
        const questions=asks.map(q=>[parse(q),d]);
        const sk=decoder.replace(/[ODA]/g,key=>macros[key]);
        const counts=unpack(apply(parse(sk),...questions));
        if(!reference) reference=counts;
        if(counts.some((x,j)=>x!==reference[j])) throw Error("The SK plans disagree");
        const {steps,peak,answers}=costs[i];
        return {weights,answers,steps,peak};
      });
      return {counts:reference,rows};
    }
    return {solve,compare,examples,markers};
  }

  function divisorMomentTools(data) {
    const {read}=partitionTools(data), {numeral}=numbers(data);
    const {terms,examples}=data.divisorMoments;
    const {moment,power,pick,solve}=Object.fromEntries(
      Object.entries(terms).map(([name,t])=>[name,parse(t)]));
    const value=t=>read(normalizeList(apply(t,"f","x")));
    const choose=b=>value([pick,numeral(b)]);
    function recover(i) {
      if(!Number.isInteger(i)||!examples[i]) throw RangeError("Choose a divisor example");
      const row=parse(examples[i].term), d=[moment,row];
      const b=value([d,numeral(1)]), k=choose(b);
      return {b,k,q:value([d,numeral(k)]),n:value(apply(solve,pick,d)),
              squares:value([d,numeral(2)]),powerSum:value(apply(power,row,numeral(2)))};
    }
    return {recover,examples,choose};
  }

  function divisorDegreeTools(data) {
    const {decks,lookup,degree,missing}=data.divisorDegrees;
    const {numeral}=numbers(data), {read}=partitionTools(data);
    const count=parse(degree), lost=parse(missing);
    const cons=parse(data.partitions.cons), nil=parse(data.partitions.nil);
    const list=xs=>xs.reduceRight((tail,x)=>apply(cons,numeral(x),tail),nil);
    const value=t=>read(normalizeList(apply(t,"f","x")));
    return (n,gone)=>{
      const deck=decks[n];
      if(!deck?.includes(gone)) throw RangeError("Choose one divisor to erase");
      const cards=deck.filter(x=>x!==gone);
      const counts=cards.map(x=>value(apply(count,numeral(x),list(cards.filter(y=>x!==y)))));
      counts.sort((a,b)=>b-a);
      const rows=lookup[counts.join(",")];
      if(!rows) throw Error("Unrecognized degree list");
      const answers=rows.map(([widths,hit])=>{
        const d=value(apply(lost,list(widths),list(counts)));
        const expected=hit.length ? deck.length/hit.reduce((a,b)=>a*b,1) : deck.length-1;
        if(d!==expected) throw Error("Inconsistent missing degree");
        return {powers:widths.map(t=>t-1),hit:hit.map(t=>t-1),d};
      });
      return {counts,answers};
    };
  }

  function stepRelationTools(data) {
    const {same,merge}=data.stepBalance.terms;
    const eq=parse(same), add=parse(merge);
    const decks=data.stepRelations.map(({cards,every})=>({cards:cards.map(parse),v:parse(every)}));
    return (left,right)=>{
      if(![2,3].includes(left.length)||left.length!==right.length||
          [...left,...right].some(i=>!Number.isInteger(i)||i<0||i>5))
        throw RangeError("Choose two or three cards per product");
      return decks.map(({cards,v})=>{
        const row=xs=>xs.map(i=>cards[i]).reduce((a,b)=>apply(add,a,b));
        const out=normalizeList(apply(eq,v,row(left),row(right),"yes","no"));
        if(out!=="yes" && out!=="no") throw Error("Expected a product comparison");
        return out==="yes";
      });
    };
  }

  function stepBalanceTools(data) {
    const {read}=partitionTools(data);
    const {terms,cards,selectors,edges,readings}=data.stepBalance;
    const {balance,fill,deck,corners,all,merge}=Object.fromEntries(
      Object.entries(terms).map(([k,t])=>[k,parse(t)]));
    const points=cards.map(parse), probes=selectors.map(parse);
    const sample=t=>probes.map(p=>read(normalizeList(apply(t,p,"f","x"))));
    const rows=points.map(sample);
    // Check all encoded distances against the unlabelled graph.
    rows.forEach((row,i)=>{
      const dist=rows.map(()=>-1), queue=[i];
      dist[i]=0;
      for(const j of queue) for(const [a,b] of edges) {
        const k=j===a?b:j===b?a:-1;
        if(k>=0 && dist[k]<0) { dist[k]=dist[j]+1; queue.push(k); }
      }
      if(dist.some((d,j)=>d!==row[j])) throw Error("Wrong distance card");
    });
    function compare(x,y,z,w) {
      const args=[x,y,z,w].map(i=>{
        if(!Number.isInteger(i)||!points[i]) throw RangeError("Choose cards A through F");
        return points[i];
      });
      function check(v) {
        const ok=normalizeList(apply(balance,v,...args,"yes","no"));
        if(ok!=="yes" && ok!=="no") throw Error("Expected a Boolean");
        const out=normalizeList(apply(fill,v,deck,...args.slice(0,3),"emit","none"));
        let missing=null;
        if(out!=="none") {
          if(out[0]!=="emit") throw Error("Expected an optional card");
          const sig=sample(out[1]);
          missing=rows.findIndex(row=>row.every((d,i)=>d===sig[i]));
          if(missing<0) throw Error("Unknown distance card");
        }
        return {equal:ok==="yes",missing};
      }
      return {box:check(corners),ideal:check(all),
              left:sample(apply(merge,args[0],args[1])),right:sample(apply(merge,args[2],args[3]))};
    }
    return {compare,edges,readings,rows};
  }

  function primeEdgeTools(data) {
    const {read}=partitionTools(data);
    const {terms,columns,selectors}=data.primeEdges;
    const {empty,take,fork,count,label,supply}=Object.fromEntries(Object.entries(terms).map(([k,s])=>[k,parse(s)]));
    const cols=columns.map(parse), vertices=selectors.map(parse), edges=[];
    for(let a=0;a<5;a++) for(let b=a+1;b<5;b++) edges.push([a,b]);
    const blocks=cols.map((col,m)=>{
      const pairs=edges.reduce((g,[a,b],i)=>g|(((m>>a)&(m>>b)&1)<<i),0);
      return {col,m,pairs};
    }).filter(b=>b.pairs);
    const value=t=>read(normalizeList(apply(t,"f","x")));
    function solve(graph) {
      if(!Number.isInteger(graph)||graph<0||graph>=1024) throw RangeError("Invalid five-vertex graph");
      const legal=blocks.filter(b=>!(b.pairs & ~graph));
      const maximal=legal.filter(b=>!legal.some(d=>b!==d && (b.m & d.m)===b.m));
      const options=edges.map((_,i)=>maximal.filter(b=>b.pairs>>i&1));
      function plan(todo) {
        if(!todo) return empty;
        let choices=null;
        options.forEach((opts,i)=>{
          if((todo>>i&1) && (!choices||opts.length<choices.length)) choices=opts;
        });
        const seen=new Set();
        let out=null;
        for(const {col,pairs} of choices) {
          const rest=todo & ~pairs;
          if(seen.has(rest)) continue;
          seen.add(rest);
          const pick=apply(take,col,plan(rest));
          out=out?apply(fork,out,pick):pick;
        }
        return out;
      }
      const d=plan(graph);
      return {cost:value([count,d]),labels:vertices.map(v=>value(apply(label,d,supply,v)))};
    }
    return {solve,edges};
  }

  function primeFamilyTools(data) {
    const {numeral}=numbers(data), {read}=partitionTools(data);
    const {terms,rim,hubs}=data.primeFamilies;
    const {ring,recover,fives,vertices}=Object.fromEntries(Object.entries(terms).map(([k,s])=>[k,parse(s)]));
    const cols=data.primeEdges.columns.map(parse), points=data.primeEdges.selectors.map(parse);
    const cons=parse(data.partitions.cons), nil=parse(data.partitions.nil);
    const value=t=>read(normalizeList(apply(t,"f","x")));
    const ways=(m,r)=>value(apply(ring,numeral(m),numeral(r)));
    const gcd=(x,y)=>y?gcd(y,x%y):x;
    function inspect(hub) {
      if(!hubs.includes(hub)) throw RangeError("Use one of the seven hub labels");
      const xs=[...rim,hub], rows=new Map(), triples=[];
      for(let i=0;i<5;i++) for(let j=i+1;j<5;j++) {
        const pair=(1<<i)|(1<<j);
        if(gcd(xs[i],xs[j])>1) rows.set(pair,pair);
      }
      // The host counts divisors directly. SK counts factors of five in each answer.
      for(let i=0;i<5;i++) for(let j=i+1;j<5;j++) for(let k=j+1;k<5;k++) {
        const n=xs[i]*xs[j]*xs[k]**2, mask=(1<<i)|(1<<j)|(1<<k);
        let q=0;
        for(let d=1;d*d<=n;d++) if(n%d===0) q+=d*d===n?1:2;
        const common=value([fives,numeral(q)]);
        triples.push({mask,q,common});
        if(common) for(const [pair,row] of rows) if((pair&mask)===pair) rows.set(pair,row|mask);
      }
      const list=Array.from(rows.values()).reduceRight((t,x)=>apply(cons,cols[x],t),nil);
      let out=normalizeList(apply(recover,vertices,list,"emit","end"));
      const groups=[];
      while(out!=="end") {
        if(out[0][0]!=="emit") throw Error("Invalid recovered list");
        const predicate=out[0][1];
        let support=0;
        points.forEach((point,i)=>{
          const bit=normalizeList(apply(predicate,point,"yes","no"));
          if(bit!=="yes"&&bit!=="no") throw Error("Invalid membership test");
          if(bit==="yes") support|=1<<i;
        });
        groups.push(support);
        out=out[1];
      }
      const present=mask=>groups.some(group=>(group&mask)===mask);
      for(let i=0;i<5;i++) for(let j=i+1;j<5;j++) {
        const pair=(1<<i)|(1<<j);
        if(present(pair)!==rows.has(pair)) throw Error("Pair mismatch");
      }
      if(triples.some(t=>present(t.mask)!==Boolean(t.common))) throw Error("Triple mismatch");
      return {groups,triples,rows};
    }
    return {inspect,ways,rim,hubs};
  }

  function necklaceTools(data) {
    const {numeral} = numbers(data);
    const {value, values} = partitionTools(data);
    const row = parse(data.permutations.row);
    const {turn, fix, neck} = Object.fromEntries(Object.entries(data.necklaces).map(([k, s]) => [k, parse(s)]));
    return (q, n) => {
      const a = numeral(q), b = numeral(n);
      const shifts = Array.from({length:n}, (_, j) => numeral(j));
      const positions = shifts.map(j => values(apply(row, b, apply(turn, b, j))));
      const counts = shifts.map(j => value(apply(fix, a, b, j)));
      const answer = apply(neck, a, b);
      const total = value([answer, "K"]), remainder = value([answer, ["S", "K"]]);
      if (remainder || total*n !== counts.reduce((x, y) => x+y, 0))
        throw Error("Fixed counts disagree with the quotient or remainder");
      return {positions, counts, total};
    };
  }

  function pascalTools(data) {
    const {numeral} = numbers(data);
    const {value} = partitionTools(data);
    const at = parse(data.forward.at), rem = parse(data.remainder.term);
    const row = parse(data.pascal.pascal), split = parse(data.pascal.split);
    return n => {
      const b = numeral(n), stream = [row, b], pair = [split, b];
      const entries = Array.from({length:n+1}, (_, j) => {
        const t = apply(at, numeral(j), stream);
        return {coefficient:value(t), residue:value(apply(rem, t, b))};
      });
      const p = value([pair, "K"]), r = value([pair, ["S", "K"]]);
      const first = entries.findIndex((entry, j) => j > 0 && entry.residue !== 0);
      if (first !== p || entries[p].residue !== r || p*r !== n)
        throw Error("Pascal row and factor pair disagree");
      return {entries, p, r};
    };
  }

  function pascalCoverTools(data) {
    const {digit,both,either,keep} = Object.fromEntries(
      Object.entries(data.pascalCover).map(([k,t])=>[k,parse(t)]));
    const {numeral} = numbers(data);
    const primes = [2,3,5,11,13], yes = "K", no = numeral(0);
    function clear(i,p) {
      let t = yes;
      for (let n=66;n;n=Math.floor(n/p),i=Math.floor(i/p))
        t = apply(both,apply(digit,numeral(i%p),numeral(n%p)),t);
      return t;
    }
    const holds = t=>normalizeList(apply(t,"hit","miss"))==="hit";
    const options = primes.map(p=>Array.from({length:33},(_,i)=>i+1)
      .filter(i=>holds(clear(i,p))));
    function check(cols,p) {
      return cols.reduceRight((t,i)=>apply(either,clear(i,p),t),no);
    }
    function left(cols) {
      return primes.filter(p=>!holds(check(cols,p)));
    }
    function filter() {
      let t = "end";
      for (const i of options[1]) for (const j of options[3]) {
        const ok = primes.reduceRight((u,p)=>apply(both,check([2,i,j],p),u),yes);
        t = apply(keep,ok,[["pair",i],j],t);
      }
      let out = normalizeList(t);
      const wins = [];
      while(out!=="end") {
        const [[[tag,i],j],tail] = out;
        if (tag!=="pair") throw Error("Bad column pair");
        wins.push([i,j]);
        out=tail;
      }
      return wins;
    }
    return {left,filter,options,term:"Digit = "+write(digit)+"\\nKeep = "+write(keep)};
  }

  function pascalGcdTools(data) {
    const {numeral} = numbers(data), {value} = partitionTools(data);
    const src = data.pascalGcd, prefix = parse(src.prefix), whole = parse(src.whole);
    function gcd(a,b) {
      while (b) [a,b] = [b,a%b];
      return a;
    }
    return example => {
      const {n,card,blocks,shortest} = example, record = parse(card);
      const end = value([whole,record]), columns = [];
      let entry = 1n, g = n;
      for (let j=1; j<=Math.floor(n/2); j++) {
        entry = entry*BigInt(n-j+1)/BigInt(j);
        const before = g, residue = Number(entry%BigInt(n));
        g = value(apply(prefix,record,numeral(j)));
        if (g !== gcd(before,residue)) throw Error("Prefix differs from the row");
        columns.push({j,entry,residue,before,g});
      }
      if (g !== end) throw Error("Endpoint differs from the final prefix");
      const powers = [1,...blocks.filter(([p]) => p<n).map(([p,e]) =>
        p**e === n ? p**(e-1) : p**e)].sort((a,b) => a-b);
      function trace(chosen) {
        let d = n;
        return columns.filter(c => chosen.has(c.j)).map(c => {
          d = gcd(d,c.residue);
          return d;
        });
      }
      return {columns,end,powers,shortest,trace};
    };
  }

  function strongTools(data) {
    const {numeral} = numbers(data), {observe,read,value} = partitionTools(data);
    const {at,check,guard} = Object.fromEntries(
      Object.entries(data.strong.terms).map(([name,s]) => [name,parse(s)]));
    function gcd(a,b) {
      while (b) [a,b] = [b,a%b];
      return a;
    }
    return params => {
      const args = params.map(numeral), [a,b,c,d] = params.map(BigInt);
      const verdict = observe(apply(check,...args,"yes","no"));
      if (verdict !== "yes" && verdict !== "no") throw Error("Invalid family verdict");
      const valid = verdict === "yes", u = [0n,c,d];
      function term(i) {
        while (u.length<=i) u.push(a*u.at(-1)+b*u.at(-2));
        return u[i];
      }
      function sample(k) {
        const values = [k,2*k,3*k,4*k].map(term);
        const actual = [gcd(values[1],values[2]),gcd(values[1],values[3])];
        const matches = actual.map((x,i) => x === values[i]);
        if (k >= 2 && matches.every(Boolean) !== valid) throw Error("Sample and SK disagree");
        return {values,actual,matches};
      }
      function shortcut(m,n) {
        const t = observe(apply(guard,...args,numeral(m),numeral(n),"skip","f","x"));
        if (Array.isArray(t) && t[0][0] === "skip") return null;
        return read(t);
      }
      return {valid,sample,shortcut,term,direct:i => value(apply(at,...args,numeral(i)))};
    };
  }

  function lucasTriangleTools(data) {
    const {numeral} = numbers(data), {observe,read} = partitionTools(data);
    const {test,cell} = Object.fromEntries(
      Object.entries(data.lucasTriangle.terms).map(([name,s]) => [name,parse(s)]));
    function gcd(a,b) {
      while (b) [a,b] = [b,a%b];
      return a;
    }
    return ([params,limit]) => {
      const args = params.map(numeral), [a,b,c,d] = params.map(BigInt);
      const kind = observe(apply(test,...args,"lucas","power","reject"));
      if (!["lucas","power","reject"].includes(kind)) throw Error("Unknown triangle class");
      const x = [0n,c,d], f = [1n];
      for (let i=3; i<=limit; i++) x.push(a*x[i-1]+b*x[i-2]);
      for (let i=1; i<=limit; i++) f.push(f.at(-1)*x[i]);
      const cache = new Map();
      function entry(s,m) {
        const n = s-m, top = f[s], bottom = f[m]*f[n], h = gcd(top,bottom);
        const key = s + "," + m;
        if (!cache.has(key)) {
          const t = observe(apply(cell,...args,numeral(m),numeral(n),"outside","f","x"));
          const outside = Array.isArray(t) && t[0][0] === "outside";
          if ((kind === "reject") !== outside) throw Error("Unexpected triangle branch");
          const value = outside ? null : read(t);
          if (!outside && BigInt(value)*bottom !== top) throw Error("Triangle mismatch");
          cache.set(key,{top,bottom,num:top/h,den:bottom/h,value});
        }
        return cache.get(key);
      }
      return {x,kind,limit,entry};
    };
  }

  function zeroReturnTools(data) {
    const {numeral} = numbers(data), {observe,value,read} = partitionTools(data);
    const terms = Object.fromEntries(
      Object.entries(data.zeroReturns.terms).map(([name,s]) => [name,parse(s)]));
    return ([m,u]) => {
      const args = [numeral(m),numeral(u)], a = (m-u)%m, b = (m-u*u%m)%m;
      const result = observe(apply(terms.period,...args,"skip","f","x"));
      const missing = Array.isArray(result) && result[0][0] === "skip";
      const d = missing ? null : value(apply(terms.order,...args));
      const period = missing ? null : value([terms.join,numeral(d)]);
      // Compare the shortcut to a direct walk, including a possible transient.
      const seen = new Map(), xs = [];
      let x = 0, y = 1;
      while (!seen.has(m*x+y)) {
        seen.set(m*x+y,xs.length);
        xs.push(x);
        [x,y] = [y,(a*y+b*x)%m];
      }
      const start = seen.get(m*x+y), size = xs.length-start;
      if (period !== (start ? null : size) ||
          (!missing && read(result) !== period))
        throw Error("Pair walk and SK period differ");
      function at(i) {
        return i<start ? xs[i] : xs[start+(i-start)%size];
      }
      function watch(c) {
        const bits = xs.map(v => observe(apply(terms.mark,numeral(c),numeral(v),"yes","no")));
        if (bits.some((v,i) => v !== (xs[i]===c ? "yes" : "no"))) throw Error("Wrong marker");
        const lit = i => bits[i<start ? i : start+(i-start)%size] === "yes";
        // A shift agrees forever if it agrees on the prefix and one cycle.
        let span = null;
        for (let k=1; k<=size; k++) {
          if (bits.every((_,i) => lit(i) === lit(i+k))) { span = k; break; }
        }
        return {lit,span};
      }
      return {m,u,a,b,d,period,start,size,at,watch};
    };
  }

  function diagonalHookTools(data) {
    const {numeral} = numbers(data), {value,values,observe} = partitionTools(data);
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    const encode = xs => xs.reduceRight((tail,x) => apply(cons,numeral(x),tail),nil);
    const terms = Object.fromEntries(
      Object.entries(data.diagonalHooks.terms).map(([key,t]) => [key,parse(t)]));
    return h => {
      const input = encode(h), w = value([terms.ways,input]), cache = new Map();
      const mid = apply(terms.middle,input,"none");
      const center = w%2 ? values(mid) : null;
      if (!center && observe(mid) !== "none") throw Error("Unexpected fixed diagram");
      function at(i) {
        if (!Number.isInteger(i) || i<0 || i>=w) throw RangeError("No such diagram");
        if (!cache.has(i)) {
          const n = numeral(i), rows = values(apply(terms.draw,input,n,"outside"));
          const p = encode(rows), index = value([terms.index,p]);
          const back = values([terms.hooks,p]), j = value(apply(terms.flip,numeral(w),n));
          if (index!==i || back.join()!==h.join() || j!==w-1-i)
            throw Error("Hook index failed to round-trip");
          if (i===j && rows.join()!==center?.join()) throw Error("Wrong center");
          cache.set(i,{rows,index,j});
        }
        return cache.get(i);
      }
      function outside(i) {
        return observe(apply(terms.draw,input,numeral(i),"outside")) === "outside";
      }
      return {w,center,at,outside};
    };
  }

  function franklinTools(data) {
    const {numeral} = numbers(data), {value,values} = partitionTools(data);
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    const encode = xs => xs.reduceRight((t,x) => apply(cons,numeral(x),t),nil);
    const terms = Object.fromEntries(
      Object.entries(data.franklin.terms).map(([key,t]) => [key,parse(t)]));
    const cache = new Map();
    return rows => {
      const key = rows.join();
      if (!cache.has(key)) {
        const t = encode(rows), output = [terms.pair,t];
        const b = value([terms.last,t]), d = value([terms.stair,t]), rim = value([terms.rim,t]);
        const partner = values(output), back = values([terms.pair,output]);
        const sum = xs => xs.reduce((s,x) => s+x,0);
        const fixed = key === partner.join();
        if (back.join()!==key || sum(rows)!==sum(partner) ||
            rim!==partner[0]+partner.length-1 || rim!==rows[0]+rows.length-1 ||
            (!fixed && Math.abs(partner.length-rows.length)!==1))
          throw Error("Franklin pair failed verification");
        cache.set(key,{rows,partner,b,d,rim,fixed,area:sum(rows)});
      }
      return cache.get(key);
    };
  }

  function pathParityTools(data) {
    const {numeral} = numbers(data), {value,values,observe} = partitionTools(data);
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    const terms = Object.fromEntries(
      Object.entries(data.pathParity.terms).map(([key,t]) => [key,parse(t)]));
    const cache = new Map();
    return (word,nested=false) => {
      if (nested && word.length!==4) throw Error("Nested example requires four steps");
      const key = nested + "/" + word.join();
      if (!cache.has(key)) {
        const t = word.reduceRight((tail,x) => apply(cons,numeral(x),tail),nil);
        const op = nested ? terms.nest : terms.match, output = [op,t];
        const partner = values(output), back = values([op,output]);
        const area = value([terms.area,t]), after = value([terms.area,output]);
        const fixed = partner.join()===word.join();
        const grouped = nested ? [terms.perm,t] : t;
        const cut = h => apply(terms.half,grouped,h,"miss");
        let half,tail;
        if (fixed) {
          half = values(cut(parse("K")));
          tail = values(cut(numeral(0)));
          const rebuilt = cut(terms.expand);
          if (values(nested ? [terms.perm,rebuilt] : rebuilt).join()!==word.join() || area%2)
            throw Error("Path did not expand back to an even fixed point");
        } else if (observe(cut("h"))!=="miss" || (area+after)%2!==1) {
          throw Error("Invalid parity pair");
        }
        if (back.join()!==word.join()) throw Error("Path swap did not reverse");
        cache.set(key,{word,partner,area,after,fixed,half,tail});
      }
      return cache.get(key);
    };
  }

  function kummerTools(data) {
    const {B,I,numeral} = numbers(data), {value} = partitionTools(data);
    const {digit,stop,left,right,restore} = Object.fromEntries(
      Object.entries(data.kummer.terms).map(([key,t]) => [key,parse(t)]));
    const cache = new Map();
    return ([p,r,x,y]) => {
      const key = [p,r,x,y].join();
      if (!cache.has(key)) {
        const cols = Array.from({length:r},(_,i) => {
          const a = Math.floor(x/p**i)%p, b = Math.floor(y/p**i)%p;
          return {a,b,term:apply(digit,numeral(p),numeral(a),numeral(b))};
        });
        const f = cols.map(d=>d.term).reduceRight((hi,lo)=>apply(B,lo,hi));
        const u = value(apply(left,numeral(r),f)), v = value([right,f]);
        const copy = apply(restore,numeral(r),numeral(u),numeral(v));
        const rows = [0,1].map(start=>{
          let carry = start;
          const steps = cols.map(({a,b,term})=>{
            const incoming = carry;
            carry = value(apply(term,stop,numeral(incoming)));
            return {a,b,incoming,carry};
          });
          const total = value(apply(f,stop,numeral(start)));
          const out = value(apply(f,I,numeral(start)))-total;
          const measure = (op,d) => value(apply(op,[B,numeral(d)],numeral(start)));
          const scores = [0,1,2,3].map(d=>{
            const actual = measure(f,d), rebuilt = measure(copy,d);
            if (actual!==rebuilt || actual!==total+d*out) throw Error("Carry reconstruction failed");
            return actual;
          });
          if (carry!==out || steps.reduce((s,t)=>s+t.carry,0)!==total)
            throw Error("Column and block carries disagree");
          return {steps,total,out,scores};
        });
        cache.set(key,{u,v,rows});
      }
      return cache.get(key);
    };
  }

  function repetendTools(data) {
    const {numeral} = numbers(data), {value,values,observe} = partitionTools(data);
    const {safe,join} = Object.fromEntries(
      Object.entries(data.repetends.terms).map(([k,t]) => [k,parse(t)]));
    const cache = new Map(), table = new Map(data.repetends.examples.map(row=>[row.n,row]));
    function component(m) {
      if (!cache.has(m)) {
        const digits = values(apply(safe,numeral(m),"outside"));
        cache.set(m,{m,digits:digits.join(""),period:digits.length});
      }
      return cache.get(m);
    }
    function measure(n,separate=false) {
      const row = table.get(n);
      const parts = separate && (n===12 || n===24)
        ? [table.get(3).m,row.parts.find(m=>m!==7)] : row.parts;
      const pieces = parts.map(component), m = parts.reduce((a,b)=>a*b,1);
      const period = pieces.map(p=>p.period).reduce((a,b)=>value(apply(join,numeral(a),numeral(b))));
      let digits = "", r = 1;
      for (let i=0; i<n; i++) {
        digits += Math.floor(10*r/m);
        r = 10*r%m;
        if (r===1) break;
      }
      if (r!==1 || digits.length!==n || period!==n || (!separate && m!==row.m))
        throw Error("Decimal period or denominator failed verification");
      return {pieces,m,period,digits,minimum:row.m};
    }
    function rejected(m) {
      return observe(apply(safe,numeral(m),"outside")) === "outside";
    }
    return {measure,rejected};
  }

  function wythoffTools(data) {
    const {numeral} = numbers(data), {values} = partitionTools(data);
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    const ops = Object.fromEntries(Object.entries(data.wythoff.terms).map(([k,t])=>[k,parse(t)]));
    const weights = [1,2];
    function encode(n) {
      while (weights.at(-1)<=n) weights.push(weights.at(-1)+weights.at(-2));
      let t = nil;
      for (let j=weights.length-1;j>=0;j--) if (weights[j]<=n) {
        t = apply(cons,numeral(j),t);
        n -= weights[j];
      }
      return t;
    }
    function read(t) {
      const indices = values(t);
      while (weights.length<=indices.at(-1)) weights.push(weights.at(-1)+weights.at(-2));
      return {indices,value:indices.reduce((s,i)=>s+weights[i],0)};
    }
    function pair(n) {
      const input = encode(n-1), a = [ops.left,input], b = [ops.right,input];
      const left = read(a), right = read(b);
      if (right.value-left.value!==n || read([ops.mate,a]).value!==right.value ||
          read([ops.mate,b]).value!==left.value) throw Error("Wythoff pairing failed");
      return {input:read(input),left,right};
    }
    function test(z,policy) {
      const tag = encode(z), point = [ops.test,tag], t = read(point).value;
      const pred = policy==="single" ? [ops.single,tag] : ops[policy];
      const f = [ops.edit,pred], y = read([f,point]).value;
      const twice = read([f,[f,point]]).value, original = read([ops.up,point]).value;
      return {t,y,twice,original,holds:twice===t+y};
    }
    return {pair,test};
  }

  function differenceTools(data) {
    const {numeral} = numbers(data), {values} = partitionTools(data);
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    const encode = row => row.reduceRight((tail,x)=>apply(cons,numeral(x),tail),nil);
    const ops = Object.fromEntries(Object.entries(data.differenceClocks).map(([k,v])=>[k,parse(v)]));
    return (word,m) => {
      const mod = numeral(m), rows = [], outputs = [], c = [], states = [];
      const nextRow = (op,row) => values(apply(op,mod,encode(row)));
      let row = Array.from(word,Number);
      while (row.some(Boolean)) {
        const repeat = rows.findIndex(v=>String(v)===String(row));
        if (repeat >= 0) return {rows:[...rows,row],repeat};
        if (rows.length >= 48) throw Error("Unknown after 48 difference rows");
        rows.push(row);
        c.push(row[0]);
        row = nextRow(ops.diff,row);
      }
      rows.push(row);
      row = c;
      for (let i=0;i<word.length;i++) {
        states.push(row);
        outputs.push(row[0]);
        row = nextRow(ops.clock,row);
      }
      if (outputs.join("")!==word || String(row)!==String(c)) throw Error("Clock replay failed");
      if (c.length<=5 && String(values(apply(ops.take,mod,numeral(c.length),encode(rows[0]))))!==String(c))
        throw Error("Coefficient extraction failed");
      return {rows,c,states,outputs};
    };
  }

  function catalanTools(data) {
    const {I,numeral} = numbers(data), {value,values} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.catalan).map(([k,v])=>[k,parse(v)]));
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    const list = row => row.reduceRight((t,x)=>apply(cons,x,t),nil);
    const leaf = t => typeof t==="number";
    const term = t => leaf(t) ? ops.leaf : apply(ops.fork,term(t[0]),term(t[1]));
    const name = t => leaf(t) ? "abcdef"[t] : "("+name(t[0])+name(t[1])+")";
    function trees(n,start=0) {
      if (n===1) return [start];
      const ans = [];
      for (let i=n-1;i>0;i--) for (const a of trees(i,start))
        for (const b of trees(n-i,start+i)) ans.push([a,b]);
      return ans;
    }
    function diagonals(t,n) {
      const edges = [];
      function visit(u) {
        if (leaf(u)) return [u,u+1];
        const [i] = visit(u[0]), [,j] = visit(u[1]);
        if (j-i<n) edges.push([i,j]);
        return [i,j];
      }
      visit(t);
      return edges;
    }
    function flip(ts,n,index,edge) {
      const from = diagonals(ts[index],n).map(String);
      if (!from.includes(String(edge))) throw Error("Missing diagonal");
      const keep = from.filter(s=>s!==String(edge));
      const choices = [];
      ts.forEach((t,i)=>{
        const to = diagonals(t,n).map(String);
        if (i!==index && keep.every(e=>to.includes(e))) choices.push(i);
      });
      if (choices.length!==1) throw Error("Expected one other triangulation");
      return choices[0];
    }
    function inspect(t,n) {
      const u = term(t), w = [ops.word,u], v = [ops.fans,w];
      const word = values(w), fans = values(v);
      const restored = [ops.parse,[ops.unfans,v]];
      if (String(values([ops.word,restored]))!==String(word)) throw Error("Shape round trip failed");
      const cache = new Map();
      function ask(i,j,k) {
        const key = [i,j,k].join();
        if (!cache.has(key)) {
          const args = Array.from({length:n},(_,x)=>x===i || x===j ? [ops.lit,numeral(0)] :
            x===k ? [ops.lit,I] : ops.blank);
          cache.set(key,value(apply(ops.ask,u,list(args),I,"empty")));
        }
        return cache.get(key);
      }
      const stack = [], trace = [];
      let tree = 0;
      for (let k=1;k<n;k++) {
        while (stack.length) {
          const [i,left] = stack.at(-1), answer = ask(i,i+1,k);
          trace.push([i,i+1,k,answer]);
          if (answer) break;
          stack.pop();
          tree = [left,tree];
        }
        stack.push([k-1,tree]);
        tree = k;
      }
      while (stack.length) tree = [stack.pop()[1],tree];
      if (name(tree)!==name(t)) throw Error("Probe reconstruction failed");
      return {word,fans,trace,ask,edges:diagonals(t,n),recovered:name(tree)};
    }
    return {trees,name,inspect,diagonals,flip};
  }


  // Read a long list in normal order without revisiting the completed prefix
  // after every contraction. The stack holds the arguments in reverse order.
  function normalizeList(term) {
    return normalizeWithin(term,500000);
  }

  function normalizeWithin(term,limit,record) {
    let steps = 0;
    function normal(t) {
      const args = [];
      for (;;) {
        while (Array.isArray(t)) {
          args.push(t[1]);
          t = t[0];
        }
        if (t === "K" && args.length >= 2) {
          t = args.pop();
          args.pop();
        } else if (t === "S" && args.length >= 3) {
          const x = args.pop(), y = args.pop(), z = args.pop();
          t = x;
          args.push([y,z],z);
        } else {
          while (args.length) t = [t,normal(args.pop())];
          return t;
        }
        if (++steps > limit) throw Error("Unknown: list observation budget exhausted");
      }
    }
    const result=normal(term);
    if(record) record.steps=steps;
    return result;
  }

  function lineSumTools(data) {
    const {terms,slots,lines,points,kept}=data.lineSums;
    const {numeral}=numbers(data);
    const {vec,sweep,mix,mod,restore,exact}=
      Object.fromEntries(Object.entries(terms).map(([k,t])=>[k,parse(t)]));
    const selectors=slots.map(parse);
    function read(t) {
      return selectors.map(s=>{
        let x=normalizeList(apply(t,s,"f","x")), n=0;
        while (x[0]==="f") { n++; x=x[1]; }
        if (x!=="x") throw Error("Expected a stone count");
        return n;
      });
    }
    function check(xs,m) {
      if (!Number.isInteger(m) || m<2 || m>6 || xs.length!==7 ||
          xs.some(x=>!Number.isInteger(x) || x<0 || x>=m))
        throw Error("Choose seven residues for a displayed modulus");
    }
    // Closed form for all layouts with the same modular report on this plane.
    function matches(xs,m) {
      check(xs,m);
      const out=[];
      for (let c=0;c<m;c++) if (3*c%m===0) {
        for (const row of m%2===0 ? [null,...lines] : [null])
          out.push(xs.map((x,j)=>(x+c+(row && !row.includes(j) ? m/2 : 0))%m));
      }
      return out;
    }
    function run(xs,m) {
      check(xs,m);
      const input=apply(vec,...xs.map(numeral)), n=numeral(m);
      const sums=[sweep,input], report=apply(mod,n,[mix,input]);
      return {sums:read(sums),twice:read([sweep,sums]),original:read([exact,sums]),
        reduced:read(apply(mod,n,sums)), mixed:read(report),
        decoded:read(apply(restore,n,report))};
    }
    return {lines,points,kept,matches,run};
  }

  function cyclicPlaneTools(data) {
    const {tag,rows} = data.cyclicPlane;
    const {numeral} = numbers(data);
    const wrap = parse(tag);
    const ops = new Map(rows.map(row=>[row,parse(row.cross)]));
    function label(row,x) {
      if (!Number.isInteger(x) || x<0 || x>=row.v) throw Error("Unknown label");
      return [wrap,numeral(x)];
    }
    function read(term) {
      const out=[];
      let t=normalizeList(apply(term,"pair","nil"));
      while (t!=="nil") {
        if (t[0][0]!=="pair") throw Error("Expected a list of labels");
        let u=normalizeList(apply(t[0][1],"f","x")), i=0;
        while (u[0]==="f") { i++; u=u[1]; }
        if (u!=="x") throw Error("Expected a natural number");
        out.push(i);
        t=t[1];
      }
      return out;
    }
    function cross(row,x,y) {
      return apply(ops.get(row),label(row,x),label(row,y));
    }
    function pair(row,x,y) { return read(cross(row,x,y)); }
    function meet(row,x,y,z) {
      if (x===y || x===z) throw Error("Each pair needs two distinct points");
      const left=cross(row,x,y), right=cross(row,x,z);
      // The outer operation consumes both SK lists before any decoding.
      const points=read(apply(ops.get(row),left,right));
      return {left:read(left),right:read(right),points};
    }
    return {rows,pair,meet};
  }

  // Consume an inert f as soon as it is exposed. Large unary outputs
  // need no recursive traversal of the already final prefix.
  function readCounter(t) {
    const args = ["x","f"];
    let n=0, steps=0;
    for (;;) {
      while (Array.isArray(t)) { args.push(t[1]); t=t[0]; }
      if (t==="x" && !args.length) return n;
      if (t==="f" && args.length===1) { n++; t=args.pop(); continue; }
      if (++steps>500000) throw Error("Unknown: numeral observation budget exceeded");
      if (t==="K" && args.length>=2) { t=args.pop(); args.pop(); }
      else if (t==="S" && args.length>=3) {
        const x=args.pop(), y=args.pop(), z=args.pop();
        t=[[x,z],[y,z]];
      } else throw Error("Expected a Church numeral");
    }
  }

  function heronGridTools(data) {
    const {rows,terms,slots} = data.heronGrid;
    const {numeral} = numbers(data);
    const {quad,pair,seed,prepend,place,gram,first,second} =
      Object.fromEntries(Object.entries(terms).map(([k,t])=>[k,parse(t)]));
    const select = slots.map(parse);
    const pack = xs=>apply(quad,...xs.map(numeral));
    const point = ([x,y])=>pack([x,y,-x,-y].map(v=>Math.max(0,v)));
    const decode = ([a,b,c,d])=>[a-c,b-d];
    const read=readCounter;
    const counters = t=>select.map(s=>read([t,s]));
    const cache = new Map();
    function options(row,g) {
      if (!row.scales.includes(g)) throw Error("Undisplayed scale");
      const ws=[];
      if (row.qs) for (let x=1;x*x<=g;x++) {
        const y=Math.sqrt(g-x*x);
        if (Number.isInteger(y)) ws.push([x,y]);
      }
      return ws;
    }
    function run(row,g,index) {
      const w=options(row,g)[index];
      if (!w) throw Error("No grid placement selected");
      const key=[...row.squares,g,index].join();
      if (cache.has(key)) return cache.get(key);
      const base=row.qs.reduceRight((t,q)=>apply(prepend,point(q),t),seed);
      const t=apply(place,point(w),base);
      const cols=[first,second].map(k=>counters([t,k]));
      const [u,v]=cols.map(decode);
      // Reuse all eight counts unchanged, before subtracting opposite slots.
      const grid=apply(pair,...cols.map(pack));
      const measures=select.map(s=>decode(counters(apply(gram,grid,s))));
      if (measures.slice(0,3).some(([a,b],i)=>a!==g*row.squares[i] || b!==0) ||
          measures[3][1]<=0) throw Error("Invalid grid certificate");
      const result={u,v,w,cols,squares:measures.slice(0,3).map(q=>q[0]),
                    dot:measures[3][0],twice:measures[3][1]};
      cache.set(key,result);
      return result;
    }
    return {rows,options,run};
  }

  function trianglePathTools(data) {
    const {numeral} = numbers(data);
    const {count,triangles,predict,emit,limit} = data.trianglePaths;
    const list = parse(triangles), size = parse(count), next = parse(predict);
    const show = apply(parse(emit),"tri","item","f","x");
    const cache = new Map(), cycles = new Map();
    function decode(t) {
      let n = 0;
      while (Array.isArray(t) && t[0]==="f") { n++; t=t[1]; }
      if (t!=="x") throw Error("Invalid side or count");
      return n;
    }
    function read(t) {
      return decode(normalizeList(apply(t,"f","x")));
    }
    function layer(n) {
      if (!Number.isInteger(n) || n<0 || n>limit) throw Error("Perimeter outside display");
      if (cache.has(n)) return cache.get(n);
      let u = normalizeList(apply(list,numeral(n),show,"nil"));
      const rows = [];
      while (Array.isArray(u) && u[0][0]==="item") {
        const v = u[0][1];
        if (v[0][0][0]!=="tri") throw Error("Expected a triple");
        rows.push([decode(v[0][0][1]),decode(v[0][1]),decode(v[1])]);
        u = u[1];
      }
      if (u!=="nil" || rows.length!==read([size,numeral(n)]))
        throw Error("Inconsistent triangle count");
      rows.sort((x,y)=>x[0]-y[0] || x[1]-y[1]);
      cache.set(n,rows);
      return rows;
    }
    function neighbors(n) {
      if (n%2!==0 || n<4) throw Error("Use an even middle perimeter");
      const lines = layer(n).map(([a,b,c])=>[[a-1,b,c],[a,b,c],[a,b,c+1]]);
      const ends = layer(n-1).filter(([a,b])=>a===b);
      const starts = layer(n+1).filter(([,b,c])=>b===c);
      return {lines,ends,starts};
    }
    function path([a,b,c]) {
      const even = (a+b+c)%2===0 ? 1 : 0;
      const q = a+b-c-even, d = c-a+even, index = 2*(c-b)+even;
      const rows = Array.from({length:2*d+1},(_,k)=>
        [q+Math.ceil(k/2),q+d,q+d+Math.floor(k/2)]);
      return {q,d,index,rows};
    }
    function forecast(m,w) {
      if (!Number.isInteger(m) || m<2 || m>8 || w.length!==8 ||
          w.some(x=>!Number.isInteger(x) || x<0 || x>=m))
        throw Error("Expected eight displayed residues");
      return read(apply(next,numeral(m-1),...w.map(numeral)));
    }
    function cycle(m) {
      if (!cycles.has(m)) {
        const xs = Array.from({length:8},(_,n)=>layer(n).length%m);
        for (let i=0; i<12*m; i++) xs.push(forecast(m,xs.slice(i)));
        if (xs.slice(-8).join()!==xs.slice(0,8).join()) throw Error("Incomplete cycle");
        cycles.set(m,xs);
      }
      return cycles.get(m);
    }
    return {limit,layer,neighbors,path,forecast,cycle};
  }

  function inverseTotientTools(data) {
    const {I,B,A,numeral} = numbers(data);
    const source = data.inverseTotients;
    const {empty,single,union,cross,wheel,bundles} = Object.fromEntries(
      Object.entries(source.terms).map(([k,t])=>[k,parse(t)]));
    const rows = source.rows.map(r=>({...r,term:parse(r.term),slots:r.slots.map(parse)}));
    function natural(t) {
      let u = normalizeList(apply(t,"f","x")), v = 0;
      while (Array.isArray(u) && u[0]==="f") { v++; u=u[1]; }
      if (u!=="x") throw Error("Expected a Church numeral");
      return v;
    }
    function collect(t) {
      let u = normalizeList(apply(t,"item","nil"));
      const out = [];
      while (Array.isArray(u) && Array.isArray(u[0]) && u[0][0]==="item") {
        out.push(natural(u[0][1]));
        u = u[1];
      }
      if (u!=="nil") throw Error("Expected a list");
      return out.sort((a,b)=>a-b);
    }
    function read(row,allowed,d=row.t) {
      const slot = row.slots[row.ds.indexOf(d)];
      if (!slot) throw Error("Index must divide the target");
      const weights = row.ps.map(p=>allowed.has(p) ? numeral(p) : null);
      const table = apply(row.term,union,[cross,B],empty,[single,I],
        ...weights.map(x=>x ? [single,x] : empty));
      const values = collect([table,slot]);
      const score = xs=>natural(apply(row.term,A,B,numeral(0),I,...xs,slot));
      const count = score(weights.map(x=>x ? I : numeral(0)));
      const sum = score(weights.map(x=>x || numeral(0)));
      if (count!==values.length || sum!==values.reduce((a,b)=>a+b,0))
        throw Error("Inconsistent inverse totient readings");
      return {values,count,sum};
    }
    const costs = apply(bundles,union,[cross,A],empty,[single,numeral(0)],
      ...source.items.map(([,a])=>[single,numeral(a)]));
    const totals = source.slots.map(slot=>collect([costs,parse(slot)]));
    const p = BigInt(source.prime);
    function report(b,a) {
      const available = totals[b].filter(cost=>cost<=58);
      const first = available[0], target = p**BigInt(b) << BigInt(a);
      const divisor = b===1 || b===5 ? natural(apply(wheel,numeral(b),numeral(a))) : null;
      const factors = [], answers = [];
      if (a>=first) {
        // Recover one cheapest subset from the same four certified prime offers.
        for (let mask=1;mask<2**source.items.length;mask++) {
          const group = source.items.filter((_,i)=>mask>>i & 1);
          if (group.reduce((t,[j])=>t+j,0)!==b || group.reduce((t,[,e])=>t+e,0)!==first) continue;
          for (const [j,e] of group) factors.push((p**BigInt(j) << BigInt(e))+1n);
          break;
        }
        if (!factors.length) throw Error("Missing minimum witness");
        const product = factors.reduce((m,q)=>m*q,1n);
        if (a===first) answers.push(product,2n*product);
        else answers.push(product << BigInt(a-first+1));
      }
      return {first,target,divisor,factors,answers,available};
    }
    return {rows,read,report};
  }

  function primitiveMoveTools(data) {
    const {numeral} = numbers(data), no = numeral(0), yes = "K";
    const source = data.primitiveMoves, ds = source.digits.map(parse);
    const span = parse(source.span), empty = parse(source.end);
    function readNumber(cell) {
      let t = normalizeList(apply(cell,"f","x")), k = 0;
      while (Array.isArray(t) && t[0]==="f") { k++; t=t[1]; }
      if (t!=="x") throw Error("Expected a natural number");
      return k;
    }
    function bound(n) {
      if (n<1n) throw Error("A deck must have at least two cards");
      const word = Array.from(n.toString(3)).reduceRight((t,c)=>[ds[Number(c)],t],empty);
      return [span,word];
    }
    function counts(n) {
      // SK computes the parallel bound. Ordinary arithmetic counts individual moves.
      let x = n, sum = 0n;
      while (x>0n) {
        sum += (x+1n)%3n-1n;
        x = (x+1n)/3n;
      }
      return {rounds:readNumber(bound(n)), moves:(n+sum)/2n};
    }
    const rows = source.rows.map(row=>({
      ...row, step:parse(row.step), read:parse(row.read), run:parse(row.run)
    }));
    // [h] h b1 ... bk with each flag already closed.
    const flags = (row,picks)=>row.tasks.reduce((t,x)=>
      apply("S",t,["K",picks.has(x) ? yes : no]),numeral(1));
    function collect(term) {
      let t = normalizeList([term,"report"]);
      const cells = [];
      while (Array.isArray(t)) {
        cells.unshift(t[1]);
        t = t[0];
      }
      if (t!=="report") throw Error("Expected a tuple");
      return cells;
    }
    function observe(row,term) {
      const cells = collect(term), out = new Set();
      if (cells.length!==row.tasks.length) throw Error("Wrong number of moves");
      cells.forEach((cell,i)=>{
        const flag = normalizeList(apply(cell,"yes","no"));
        if (flag==="yes") out.add(row.tasks[i]);
        else if (flag!=="no") throw Error("Bad move flag");
      });
      return out;
    }
    function nextRound(row,done,request) {
      return observe(row,apply(row.step,flags(row,request),flags(row,done)));
    }
    function run(row,rounds,request) {
      return observe(row,apply(row.run,numeral(rounds),flags(row,request)));
    }
    function selection(row,done) {
      return collect([row.read,flags(row,done)]).map(readNumber);
    }
    return {rows,nextRound,run,selection,counts};
  }

  function divisorLayerTools(data) {
    const {numeral} = numbers(data);
    const {hands, push, read} = data.divisorLayers;
    const put = parse(push), display = apply(parse(read),"cell","f","x");
    function combine(ids) {
      const rows = ids.map(i=>hands[i]);
      const columns = rows[0].map((_,j)=>{
        let t = numeral(0);
        for (const row of rows) t = apply(put,numeral(row[j]),t);
        // Read once, after all inserts. No host sorting inside the SK fold.
        t = normalizeList(apply(t,display,"nil"));
        const out = [];
        while (Array.isArray(t)) {
          const [cell,tail] = t;
          if (cell[0]!=="cell") throw Error("Expected a list of cards");
          let v = cell[1], n = 0;
          while (Array.isArray(v) && v[0]==="f") { n++; v=v[1]; }
          if (v!=="x") throw Error("Expected a card number");
          out.push(n);
          t = tail;
        }
        if (t!=="nil" || out.length!==rows.length) throw Error("Incomplete column");
        return out;
      });
      const size = 8 * 2**(rows.length-1), fixed = [];
      for (let m=9; m<=size; m+=2)
        for (let v=m; v<=size; v*=2) fixed.push(v);
      const ordered = rows.map((_,r)=>hands.findIndex(hand=>
        hand.every((v,j)=>v*2**r===columns[j][r])));
      if (ordered.includes(-1)) throw Error("Missing primitive hand");
      return {columns,fixed,size,ordered};
    }
    return {hands,combine,term:write(put)};
  }

  function cubeProductTools(data) {
    const d=data.cubeProducts, {I}=numbers(data);
    const home=parse(d.home), start=parse(d.start), either=parse(d.either);
    const moves=d.moves.map(parse);
    const cases=d.cases.map(row=>{
      const ops=row.cols.map(([a,b])=>moves[3*a+b]);
      const tied=row.tied===null ? null : parse(row.tied);
      function count(take) {
        let f=start;
        for (let i=0;i<ops.length;i++) {
          if (take===undefined) f=apply(either,ops[i],f);
          else if (take[i]) f=apply(ops[i],f);
        }
        return readCounter(apply(f,home,home));
      }
      function generate(flags) {
        if (!tied || flags.length!==row.blocks.length) throw Error("No such cube switches");
        const bits=flags.map(x=>x?"K":["K",I]);
        let t=normalizeList(apply(tied,...bits,"collect"));
        const take=[];
        while (Array.isArray(t)) {
          const flag=normalizeList(apply(t[1],"yes","no"));
          if (flag!=="yes" && flag!=="no") throw Error("Bad cube flag");
          take.unshift(flag==="yes");
          t=t[0];
        }
        if (t!=="collect" || take.length!==ops.length) throw Error("Bad cube selection");
        return take;
      }
      const total=count(), low=2**(row.values.length-2*row.rank);
      if ((total===low)!==(tied!==null) || (total!==low && 4*total<5*low))
        throw Error("Cube count and bound disagree");
      return {...row,count,generate,total,low};
    });
    return cases;
  }

  function squareSubsetTools(data) {
    const {numeral} = numbers(data), no = numeral(0);
    const terms = new Map();
    function term(s) {
      if (!terms.has(s)) terms.set(s,parse(s));
      return terms.get(s);
    }
    const bit = b=>b ? "K" : no;
    function observe(u) {
      const result = normalizeList(apply(u,"yes","no"));
      if (result!=="yes" && result!=="no") throw Error("Expected a Boolean");
      return result==="yes";
    }
    function accepts(plan,take) {
      return observe(apply(term(plan.term),...plan.seq.map(i=>bit(take[i]))));
    }
    function generate(row,flags,includeEmpty) {
      const mode = row.ways.find(r=>r.nonempty!==includeEmpty);
      let t = normalizeList(apply(term(row.make),...flags.map(bit),"collect"));
      const take = [];
      while (Array.isArray(t)) {
        take.unshift(observe(t[1]));
        t = t[0];
      }
      if (t!=="collect" || take.length!==row.values.length) throw Error("Bad selection");
      const accepted = accepts(mode.options[0],take);
      let root = row.roots.reduce((s,n,i)=>take[i] ? s*n : s,1);
      for (const [d,mask] of row.blocks) {
        const hits = take.filter((v,i)=>v && (mask & (1<<i))).length;
        if (hits%2) throw Error("Unpaired factor in a generated product");
        root *= d**(hits/2);
      }
      return {mode,take,accepted,root};
    }
    function finish(plan,take,cut) {
      const {seq,graph} = plan;
      let state = 0;
      for (let i=0;i<cut && state>=0;i++) state = graph[i][state][Number(take[seq[i]])];
      const tails = [];
      function extend(i,s,selected) {
        if (s<0) return;
        if (i===seq.length) {
          tails.push(selected);
          return;
        }
        const [skip,pick] = graph[i][s];
        extend(i+1,skip,selected);
        extend(i+1,pick,[...selected,seq[i]]);
      }
      extend(cut,state,[]);
      return tails;
    }
    return {rows:data.squareSubsets,accepts,generate,finish};
  }

  function smoothPairTools(data) {
    const {numeral} = numbers(data), {read} = partitionTools(data,normalizeList);
    const {ops,roots} = data.smoothPairs;
    const t = Object.fromEntries(Object.entries(ops).map(([key,term])=>[key,parse(term)]));
    const observe = u=>read(normalizeList(apply(u,"f","x")));
    const selectors = ["K",numeral(0)];
    const asBit = u=>observe(apply(u,numeral(1),numeral(0)));
    const flags = primes=>[2,3,5].map(p=>selectors[primes.includes(p) ? 0 : 1]);
    const row = u=>selectors.map(s=>observe([u,s]));
    const graph = new Map();
    function record(proof,parents) {
      const [a,b] = row([t.value,proof]);
      if (a+1!==b) throw Error("Expected a pair of neighbors");
      graph.set(a,{a,b,proof,parents});
    }
    function join(p,q) {
      if (asBit(apply(t.check,p,q))) return apply(t.fuse,p,q);
      return null;
    }
    for (const root of roots) record(parse(root),[]);
    // Visiting an appended entry also tests the new pairs it can form.
    for (const {a,b} of graph.values()) for (const m of [a,b]) {
      if (!graph.has(m-1) || !graph.has(m) || graph.has(m*m-1)) continue;
      const next = join(graph.get(m-1).proof,graph.get(m).proof);
      if (!next) throw Error("The middle values do not match");
      record(next,[m-1,m]);
    }
    function factors(a) {
      const {proof} = graph.get(a);
      return [0,1,2].map(i=>row(apply(proof,t.plus,numeral(0),
        ...[0,1,2].map(j=>numeral(Number(i===j))))));
    }
    function allowed(a,primes) {
      return Boolean(asBit(apply(t.allow,graph.get(a).proof,...flags(primes))));
    }
    function report(primes) {
      const emit = apply(t.read,"row","f","x");
      let out = normalizeList(apply(t.report,...flags(primes),emit,"end"));
      const rows = [];
      while (out!=="end") {
        const [[[tag,u],v],tail] = out;
        const a = read(u), r = graph.get(a);
        if (tag!=="row" || !r || r.b!==read(v)) throw Error("Unexpected SK pair");
        rows.push(r);
        out = tail;
      }
      return rows;
    }
    return {graph,join,factors,allowed,report};
  }

  function fullMultipleTools(data) {
    const {numeral} = numbers(data), {read} = partitionTools(data,normalizeList);
    const {pair,start,has,meet,pick} = Object.fromEntries(
      Object.entries(data.fullMultiples).map(([name,t])=>[name,parse(t)]));
    const observe = t=>read(normalizeList(apply(t,"f","x")));
    const row = t=>[observe([t,"K"]),observe([t,numeral(0)])];
    function run(k,z) {
      if (![2,3,4,5].includes(k) || ![k+2,2*k+1,2*k+2].includes(z))
        throw RangeError("Choose one of the three continuations for k = 2 to 5");
      const make = e=>apply(start,numeral(k),numeral(e));
      const [a,b,c] = [k,k+1,z].map(make);
      const ab = apply(meet,a,b), bc = apply(meet,b,c);
      const left = row(apply(meet,ab,c)), right = row(apply(meet,a,bc));
      const first = row(ab), last = row(bc);
      const early = [observe([apply(meet,make(first[0]),c),"K"]),
                     observe([apply(meet,a,make(last[0])),"K"])];
      // Reuse the two SK readings for the membership and selection queries.
      const result = apply(pair,...left.map(numeral));
      const open = observe(apply(result,has,numeral(left[0]+1),numeral(1),numeral(0)));
      const choices = Array.from({length:open ? k : 1},(_,i)=>observe(apply(pick,result,numeral(i))));
      return {first,last,early,left,right,choices};
    }
    return {run};
  }

  function fullProductTools(data) {
    const {numeral} = numbers(data), {read} = partitionTools(data,normalizeList);
    const raw = data.fullProducts, pair = parse(raw.pair), mul = parse(raw.mul);
    const observe = t=>read(normalizeList(apply(t,"f","x")));
    const vector = xs=>xs.reduce((p,x)=>apply("S",p,["K",numeral(x)]),numeral(1));
    const plans = new Map();
    function run(k,i,j) {
      if (![2,3,4,5].includes(k) || ![i,j].every(t=>Number.isInteger(t) && t>=0 && t<k))
        throw RangeError("Use 2 to 5 slots and a valid index");
      if (!plans.has(k)) {
        const t = raw[k];
        plans.set(k,{ask:parse(t.ask),finish:parse(t.finish),
          tests:t.tests.map(parse),slots:t.slots.map(parse)});
      }
      const {ask,finish,tests,slots} = plans.get(k);
      const input = pos=>vector(Array.from({length:k},(_,r)=>pos===r ? 2 : 1));
      const x = input(i), y = input(j);
      const shared = tests.map(select=>observe(apply(ask,x,y,select)));
      const output = apply(finish,x,y,vector(shared));
      return {shared,keys:raw[k].keys,answer:slots.map(select=>observe([output,select]))};
    }
    function direct(a,b,c,d) {
      const p = (u,v)=>apply(pair,numeral(u),numeral(v));
      const t = apply(mul,p(a,b),p(c,d));
      return [observe([t,"K"]),observe([t,numeral(0)])];
    }
    return {run,direct};
  }

  function triangularPairTools(data) {
    const {numeral} = numbers(data);
    const {read} = partitionTools(data,normalizeList);
    const ops = Object.fromEntries(Object.entries(data.triangularPairs).map(([k,t])=>[k,parse(t)]));
    const observe = t=>read(normalizeList(apply(t,"f","x")));
    const term = ([a,b])=>apply(ops.pair,numeral(a),numeral(b));
    const parts = p=>p.map(i=>observe([ops.tri,numeral(i)]));
    function times(p,q,flip=false) {
      const rhs = flip ? [ops.swap,term(q)] : term(q);
      const result = apply(ops.times,term(p),rhs);
      const indices = [observe([result,"K"]),observe([result,numeral(0)])];
      return {indices,parts:parts(indices),total:observe([ops.total,result])};
    }
    return {parts,times};
  }


  function forestInverseTools(data) {
    const {numeral} = numbers(data);
    const {read} = partitionTools(data,normalizeList);
    const ops = Object.fromEntries(Object.entries(data.forestInverse).map(([k,t])=>[k,parse(t)]));
    const entry = (s,n) => read(normalizeList(apply(ops.at,numeral(n),s,"f","x")));
    const prefixes = t => [0,1,2].map(i=>entry(t,i));
    const pairs = t => [0,1,2].map(i=>[entry([t,"K"],i),entry([t,["S","K"]],i)]);
    const cache = new Map();
    return d => {
      if (!Number.isInteger(d) || d<1 || d>6) throw RangeError("Use one to six layers");
      if (cache.has(d)) return cache.get(d);
      const image = apply(numeral(d),ops.tree,ops.unit);
      const forward = prefixes(image);
      const input = apply(ops.pair,image,ops.empty);
      const separate = pairs(apply(numeral(d),ops.undo,input));
      const first = forward[1], second = forward[2]-first*first;
      const stages = second<0 ? [5,1] : [d];
      const grouped = pairs(stages.reduce((p,n)=>apply(ops.back,ops["h"+n],p),input));
      const result = {forward,separate,grouped,first,second,stages};
      cache.set(d,result);
      return result;
    };
  }

  function productWindowTools(data) {
    const {numeral} = numbers(data);
    const {read} = partitionTools(data,normalizeList);
    const coeff = parse(data.productWindows.coeff), wit = parse(data.productWindows.witness);
    const run = (op,x,y) => read(normalizeList(apply(op,numeral(x),numeral(y),"f","x")));
    const values = [];
    function test(target,r) {
      if (!Number.isSafeInteger(target) || target < 2 || !Number.isInteger(r) || r < 1 || r > 6)
        throw RangeError("Expected a target of at least two and one to six terms");
      while (values.length < r) values.push(run(coeff,1,values.length));
      const prefix = values.slice(0,r), n = BigInt(target);
      const m = n**BigInt(2*r+1);
      const w = prefix.reduceRight((s,c)=>BigInt(c)+n*n*s,0n)*n;
      const center = m-w%m;
      if ((center**3n-center)%m !== n) throw Error("Invalid consecutive product witness");
      const residues = [0,1,2,3,4].map(x=>(x**3-x)%5);
      return {prefix,m,w,center,residues,possible:residues.includes(target%5)};
    }
    return {test,direct:(n,r)=>run(wit,n,r)};
  }

  function distinctSquareTools(data) {
    const {numeral} = numbers(data);
    const ops = Object.fromEntries(Object.entries(data.distinctSquares).map(([key,t]) => [key,parse(t)]));
    const names = new Map([[write(ops.plain),"Plain"],[write(ops.twin),"Twin"],[write(ops.gap),"Gap"]]);
    const seen = new Map();
    const total = k => k*(k+1)*(2*k+1)/6;
    function tag(x) {
      if (!seen.has(x)) seen.set(x,normalizeList(apply(ops.tag,numeral(x))));
      return seen.get(x);
    }
    function fits(x,d) {
      const answer = normalizeList(apply(ops.meet,tag(x),tag(d),"yes","no"));
      if (answer !== "yes" && answer !== "no") throw Error("Expected a square sum selector");
      return answer === "yes";
    }
    function split(k,x) {
      const d = total(k)-x;
      if (!Number.isInteger(k) || k < 0 || !Number.isInteger(x) || x < 0 || d < 0)
        throw RangeError("Expected a target between zero and the available sum");
      const labels = [x,d].map(n => names.get(write(tag(n))));
      if (labels.some(name => !name)) throw Error("Unknown square sum label");
      if (!fits(x,d)) return {labels,d,roots:null};
      const roots = [];
      for (let j=k; j>0; j--) {
        const rest = total(j-1)-x;
        if (rest < 0 || !fits(x,rest)) {
          roots.push(j);
          x -= j*j;
        }
      }
      if (x !== 0) throw Error("Square sum witness did not recover the target");
      return {labels,d,roots};
    }
    return {split,total};
  }

  function sumBoxTools(data) {
    const {numeral} = numbers(data);
    const {values,read} = partitionTools(data,normalizeList);
    const ops = Object.fromEntries(Object.entries(data.sumBoxes).map(([key,t]) => [key,parse(t)]));
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const encode = path => path.reduceRight((t,d) => apply(cons,numeral(d),t),nil);
    const number = t => read(normalizeList(apply(t,"f","x")));
    const left = "K", right = ["S","K"];
    function paths(n) {
      const result = [];
      let row = [];
      for (const digit of values(apply(ops.codes,numeral(n)))) {
        if (digit) row.push(digit);
        else {
          result.push(row);
          row = [];
        }
      }
      return result;
    }
    function make(path) {
      const list = encode(path);
      const boxes = [left,right].map(side => values(apply(ops.boxes,list,side)));
      const projections = [left,right].map(side => apply(ops.project,list,side));
      return {boxes,projections};
    }
    function compare(n,a,b) {
      const p = make(a), q = make(b);
      const projections = [...p.projections,...q.projections];
      const pairs = [[0,2],[0,3],[1,2],[1,3]];
      const first = pairs.map(([i,j]) =>
        number(apply(ops.seek,projections[i],projections[j],numeral(n))));
      function at(x) {
        const arg = numeral(x);
        const parts = projections.map(op => number(apply(op,arg)));
        const orders = pairs.map(([i,j]) => values(apply(ops.probe,projections[i],projections[j],arg)));
        return {parts,orders};
      }
      return {boxes:[...p.boxes,...q.boxes],first,at};
    }
    return {paths,make,compare};
  }

  function coinGapTools(data) {
    const step = parse(data.coinGaps.step), inc = parse(data.coinGaps.inc);
    const show = apply(parse(data.coinGaps.show),"bag","f","x");
    const {read} = partitionTools(data,normalizeList);
    function encode(n) {
      let t = "K";
      for (let i=0;i<n;i++) t = [inc,t];
      return t;
    }
    function advance(bag) {
      if (bag.length!==3 || !bag.every(n=>Number.isInteger(n) && n>=0 && n<=100))
        throw Error("Use three counts from 0 to 100");
      const out = normalizeList(apply(step,...bag.map(encode),show,"stop"));
      if (out==="stop") return null;
      const [[[tag,a],b],c] = out;
      if (tag!=="bag") throw Error("Expected a coin bag");
      return [read(a),read(b),read(c)];
    }
    return {advance,term:"Next = "+write(step)};
  }

  function coinPairTools(data) {
    const {roots,terms} = data.coinPairs;
    const ops = Object.fromEntries(Object.entries(terms).map(([k,t])=>[k,parse(t)]));
    const {numeral} = numbers(data), {read} = partitionTools(data,normalizeList);
    const pair = parse(data.rationals.pair), reader = apply(ops.read,"pair","f","x");
    const encode = w=>[...w].reduce((t,d)=>[ops["d"+d],t],ops.empty);
    function observe(op) {
      const [[tag,a],b] = normalizeList(apply(ops.counts,op,reader));
      if (tag!=="pair") throw Error("Expected a pair of counts");
      return [read(a),read(b)];
    }
    function digits(op) {
      let t = normalizeList(apply(op,"0","1","2","end")), w = "";
      while (t!=="end") {
        if (!Array.isArray(t) || !["0","1","2"].includes(t[0])) throw Error("Expected a digit");
        w = t[0]+w;
        t = t[1];
      }
      return w;
    }
    function inspect(a,b) {
      if (![a,b].every(n=>Number.isInteger(n) && n>=1 && n<=8)) throw Error("Use counts 1 to 8");
      let x=a,y=b;
      while (y) [x,y]=[y,x%y];
      const target = apply(pair,numeral(a),numeral(b));
      const raw = [ops.solve,target], shortest = apply(ops.extend,target,encode(roots[x-1]));
      const w = digits(shortest), direct = digits(raw);
      for (const op of [raw,shortest]) {
        const [u,v] = observe(op);
        if (u!==a || v!==b) throw Error("Incorrect coin counts");
      }
      const trace = [...w].map((d,i)=>observe(encode(w.slice(0,i+1))));
      const t = read(normalizeList(apply(ops.index,numeral(3),encode(w),"f","x")));
      if (t!==parseInt(w,3)) throw Error("Incorrect index");
      return {g:x,w,t,trace,direct,binary:x===1?parseInt(w,2):null};
    }
    return {inspect,term:"Copy = "+write(ops.copy)+"\nCounts = "+write(ops.counts)+
      "\nSolve = "+write(ops.solve)};
  }

  function distinctProductTools(data) {
    const {numeral} = numbers(data), {values,read} = partitionTools(data,normalizeList);
    const best = parse(data.distinctProduct.best), maximum = parse(data.distinctProduct.maximum);
    const multiply = parts=>parts.reduce((p,x)=>p*BigInt(x),1n);
    function inspect(n) {
      if (!Number.isInteger(n) || n<1 || n>500) throw Error("Use a total from 1 to 500");
      const parts = values([best,numeral(n)]), set = new Set(parts);
      const score = multiply(parts);
      if (n<=20 && BigInt(read(normalizeList(apply(maximum,numeral(n),"f","x"))))!==score)
        throw Error("Inconsistent product");
      const h = parts[parts.length-1], rows = new Map();
      function replace(removed,added) {
        const q = parts.filter(x=>!removed.includes(x)).concat(added).sort((x,y)=>x-y);
        rows.set(q.join(","),{parts:q,score:multiply(q)});
      }
      if (h>=3 && !set.has(h-1)) replace([h],[1,h-1]);
      const starts = parts.filter(x=>x>1 && !set.has(x-1));
      const ends = parts.filter(y=>!set.has(y+1));
      for (const x of starts) for (const y of ends)
        if (x<y) replace([x,y],[x-1,y+1]);
      if (set.has(2)) for (const x of parts)
        if (x>2 && !set.has(x+2)) replace([2,x],[x+2]);
      if ([2,3,5].every(x=>set.has(x)) && !set.has(4) && !set.has(6)) replace([2,3,5],[4,6]);
      const candidates = [...rows.values()].sort((a,b)=>a.score>b.score ? -1 : a.score<b.score ? 1 : 0);
      return {parts,score,candidates};
    }
    return {inspect,term:"Best = "+write(best)+"\nMax = "+write(maximum)};
  }

  function decimalTailTools(data) {
    const ops = Object.fromEntries(Object.entries(data.decimalTail).map(([k,t])=>[k,parse(t)]));
    const read = apply(ops.display,"1","6","2","8","4");
    function inspect(n) {
      if (!Number.isSafeInteger(n) || n<0) throw Error("Expected a nonnegative integer");
      const digits = n.toString(5);
      let state = ops.start;
      for (const r of digits) state = [ops["d"+r],state];
      const result = normalizeList([state,read]);
      if (!["1","6","2","8","4"].includes(result)) throw Error("Not a decimal digit");
      return {digits,last:Number(result)};
    }
    return {inspect,term:["start","d0","d1","d2","d3","d4","display"].map(
      key=>key+" = "+write(ops[key])).join("\n")};
  }

  function factorialUnitTools(data) {
    const {words,terms} = data.factorialUnit;
    const ops = Object.fromEntries(Object.entries(terms).map(([k,t])=>[k,parse(t)]));
    const {B,I,numeral} = numbers(data);
    const block = w=>[...w].reduce((t,r)=>apply(B,ops["d"+r],t),I);
    const pair = (x,y)=>apply(ops.pair,x,y);
    const display = apply(ops.display,"pair","a","b","c","d");
    const read = (op,t)=>normalizeList(apply(op,t,display));
    const key = op=>JSON.stringify(read(op,pair("x","y")));
    const table = new Map(words.map(w=>[key(block(w)),w]));
    if (table.size!==16) throw Error("Duplicate digit actions");
    function decode(op,t) {
      const [[name,u],v] = read(op,t);
      if (name!=="pair" || !/^[abcd]$/.test(u) || !/^[abcd]$/.test(v)) throw Error("Bad unit");
      return [u,v].map(c=>" abcd".indexOf(c));
    }
    function inspect(w,prefix="") {
      if (!/^[0-4]{0,24}$/.test(w) || !["","1"].includes(prefix)) throw Error("Invalid digits");
      const op = block(w), short = table.get(key(op));
      if (short===undefined) throw Error("Unknown digit action");
      const start = [block(prefix),pair(ops.one,ops.one)];
      return {short,start:decode(I,start),once:decode(op,start),
        compressed:decode(block(short),start),four:decode([numeral(4),op],start)};
    }
    return {inspect,words,term:[0,1,2,3,4].map(
      i=>"D"+i+" = "+write(ops["d"+i])).join("\n")};
  }

  function hookLayerTools(data) {
    const {samples,terms} = data.hookLayers;
    const {h,exp,cons,nil,bead} = Object.fromEntries(
      Object.entries(terms).map(([key,value])=>[key,parse(value)]));
    const {numeral} = numbers(data), {read} = partitionTools(data,normalizeList);
    const number = t=>read(normalizeList(apply(t,"f","x")));
    function inspect(index,p) {
      if (![2,3,5].includes(p)) throw Error("Expected a supported prime");
      const {word,rows,count} = samples[index];
      const w = [...word].reduceRight((t,a)=>apply(cons,a==="." ? "K" : bead,t),nil);
      const size = number(apply(h,numeral(1),w)), levels = [];
      for (let d=p; d<=size; d*=p) {
        const total = Math.floor(size/d), hits = number(apply(h,numeral(d),w));
        levels.push({d,total,hits,gap:total-hits});
      }
      const exponent = number(apply(exp,numeral(p),numeral(levels.length),w));
      if (exponent!==levels.reduce((s,x)=>s+x.gap,0)) throw Error("Inconsistent layers");
      return {word,rows,count,size,levels,exponent};
    }
    return {samples,inspect,term:"H = "+write(h)+"\nExp = "+write(exp)};
  }

  function shuffleTools(data) {
    const {samples,terms} = data.shuffleProbe;
    const {win,power,probe,odd,fast,recover} = Object.fromEntries(
      Object.entries(terms).map(([key,value])=>[key,parse(value)]));
    const {word,reveal} = lyndonTools(data);
    const {numeral} = numbers(data), {read} = partitionTools(data,normalizeList);
    const number = t=>read(normalizeList(apply(t,"f","x")));
    const cache = new Map();
    function inspect(index) {
      if (cache.has(index)) return cache.get(index);
      const [w,l] = samples[index], packet = word(w), factor = word(l);
      const query = apply(probe,factor,packet);
      const rows = [1,2,4].map(r=>{
        const copies = numeral(r);
        const top = reveal(apply(win,packet,apply(power,factor,copies)));
        return {r,top,count:number([query,copies])};
      });
      const answer = number(apply(recover,numeral(3),[odd,query]));
      const shortcut = number(apply(recover,numeral(3),apply(fast,factor,packet)));
      if (answer!==shortcut) throw Error("Inconsistent shuffle observations");
      const info = {w,l,rows,answer};
      cache.set(index,info);
      return info;
    }
    return {samples,inspect,term:write(recover)};
  }

  function lyndonTools(data) {
    const {safe,empty,one,cat,cons,push,act,read} = Object.fromEntries(
      Object.entries(data.lyndon).map(([key,value])=>[key,parse(value)]));
    const word = w=>Array.from(w).reduceRight((t,a)=>apply(cat,[one,a],t),empty);
    const nil = "K";
    function list(t,link,end,decode) {
      const out = [];
      while (t!==end) {
        if (!Array.isArray(t) || t[0][0]!==link) throw Error("Malformed SK list");
        out.push(decode(t[0][1]));
        t = t[1];
      }
      return out;
    }
    const reveal = r=>list(normalizeList(apply(read,"c","z","p","q",r)),"p","q",
      t=>list(t,"c","z",a=>a).join(""));
    function inspect(u,v,mode) {
      const uv = word(u+v), factors = apply(act,uv,nil);
      const stack = mode==="raw" ? apply(cons,uv,nil) : mode==="split" ? factors : nil;
      const two = apply(push,word(u),apply(push,word(v),stack));
      function allowed(domain) {
        const verdict = normalizeList(apply(safe,domain,word(u),word(v),"yes","no"));
        if (verdict!=="yes" && verdict!=="no") throw Error("Expected a selector");
        return verdict==="yes";
      }
      return {canonical:allowed("K"), unrestricted:allowed(empty),
        factors:reveal(factors), initial:reveal(stack),
        separate:reveal(two), fused:reveal(apply(push,uv,stack))};
    }
    return {word,reveal,inspect,term:"Safe = "+write(safe)+"\nAct = "+write(act)};
  }

  function cyclicBoxTools(data) {
    const {read} = partitionTools(data,normalizeList);
    const {row,column,e,x,y} = data.cyclicBoxes;
    const rows = parse(row), cols = parse(column);
    const coord = Array(72);
    e.forEach((p,i)=>x.forEach((u,j)=>y.forEach((v,k)=>{
      coord[(i+8*j+18*k)%72] = [parse(p),parse(u),parse(v)];
    })));
    const cache = new Map();
    function inspect(mixed) {
      if (cache.has(mixed)) return cache.get(mixed);
      const left = coord.map(([p,u,v])=>
        read(normalizeList(apply(p,rows,mixed ? cols : rows,u,v,"f","x"))));
      const right = left.map((a,n)=>(n+72-a)%72);
      const box = right.filter((_,i)=>left[i]===0);
      const periods = Array.from({length:71},(_,i)=>i+1)
        .filter(h=>box.every(b=>box.includes((b+h)%72)));
      const result = {left,right,box,periods};
      cache.set(mixed,result);
      return result;
    }
    return {inspect,row,column};
  }

  function twoReadingTools(data) {
    const {numeral} = numbers(data), {read} = partitionTools(data,normalizeList);
    const {paths,make} = sumBoxTools(data);
    const recover = parse(data.twoReadings.recover), learn = parse(data.twoReadings.learn);
    const number = t=>read(normalizeList(apply(t,"f","x")));
    const rules = paths(24).map(path=>{
      const {boxes,projections} = make(path);
      const at = x=>number([projections[0],numeral(x)]);
      return {path,boxes,p:projections[0],u:at(7),v:at(15),end:at(23)};
    });
    const first = rules.findIndex(r=>r.path.join()==="6,4");
    rules.splice(1,0,...rules.splice(first,1));
    function inspect(index,x) {
      const {path,boxes,p,u,v,end} = rules[index];
      const afterOne = rules.filter(r=>r.u===u);
      const afterTwo = afterOne.filter(r=>r.v===v);
      const endpoint = rules.filter(r=>r.end===end).length;
      const arg = numeral(x);
      const actual = number([p,arg]);
      const predicted = number(apply(recover,numeral(u),numeral(v),arg));
      const composed = number(apply(learn,numeral(3),p,arg));
      if (afterTwo.length!==1 || actual!==predicted || predicted!==composed)
        throw Error("Two-reading reconstruction failed");
      return {path,boxes,u,v,end,actual,predicted,remaining:afterOne.length,endpoint};
    }
    return {count:rules.length,inspect,term:write(recover)};
  }

  function pairSumTools(data) {
    const {numeral} = numbers(data), {values} = partitionTools(data,normalizeList);
    const {terms,examples} = data.pairSums;
    const ops = Object.fromEntries(Object.entries(terms).map(([key,t]) => [key,parse(t)]));
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const sorted = t => values(t).sort((a,b) => a-b);
    const cache = new Map();
    function inspect(index) {
      if (cache.has(index)) return cache.get(index);
      const args = examples[index].map(numeral);
      const sums = sorted(apply(ops.expand,...args));
      const choices = new Map();
      for (const op of [ops.first,ops.second,ops.third]) {
        const row = values(apply(op,...args));
        if (!row.length || choices.has(row.join())) continue;
        const list = row.reduceRight((rest,x) => apply(cons,numeral(x),rest),nil);
        if (sorted(apply(ops.deck,list)).join() !== sums.join()) throw Error("Inconsistent pair sums");
        choices.set(row.join(),row);
      }
      const rows = Array.from(choices.values()).sort((a,b) => a[0]-b[0]);
      const gaps = values(apply(ops.gaps,...args));
      cache.set(index,{sums,rows,gaps});
      return cache.get(index);
    }
    return {examples,inspect};
  }

  function fibonacciEntryTools(data) {
    const {numeral} = numbers(data), {values,value} = partitionTools(data);
    const {terms,rows,labels} = data.fibonacciEntry;
    const ops = Object.fromEntries(Object.entries(terms).map(([key,t]) => [key,parse(t)]));
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const list = items => items.reduceRight((tail,x) => apply(cons,x,tail),nil);
    const encode = items => list(items.map(numeral));
    const probes = n => values(apply(ops.probes,numeral(n)));
    const termsByIndex = new Map();
    function fibonacci(n) {
      if (!termsByIndex.has(n)) termsByIndex.set(n,value(apply(ops.fib,numeral(n))));
      return termsByIndex.get(n);
    }
    function inspect(n,m) {
      const first = value(apply(ops.first,numeral(m),numeral(n),numeral(1),numeral(0))) === 1;
      const rank = value(apply(ops.rank,numeral(m),numeral(n)));
      const basis = values(apply(ops.basis,list(rows[n].map(encode)))).sort((a,b) => a-b);
      return {first,rank,basis,indices:probes(n)};
    }
    const earlier = encode(probes(105));
    function together(ranks) {
      return value(apply(ops.together,numeral(105),earlier,encode(ranks),numeral(1),numeral(0))) === 1;
    }
    return {inspect,labels,together,fibonacci};
  }

  function coprimeGapTools(data) {
    const {numeral} = numbers(data), {value,values} = partitionTools(data);
    const terms = Object.fromEntries(Object.entries(data.coprimeGaps).map(([k,v]) => [k,parse(v)]));
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    function inspect(m,q,gaps) {
      const base = gaps ? gaps.reduceRight((t,d) => apply(cons,numeral(d),t),nil) : apply(terms.wheel,numeral(m));
      const [left,right] = values(apply(terms.locate,numeral(m),numeral(q),base));
      const width = right-left;
      const copies = value(apply(terms.frequency,numeral(q),base,numeral(width)));
      return {width,copies,left,right};
    }
    return {inspect};
  }

  function partitionAlphabetTools(data) {
    const {numeral} = numbers(data), {value,values} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.partitionAlphabets).map(([k,v]) => [k,parse(v)]));
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const list = items => items.reduceRight((t,n) => apply(cons,numeral(n),t),nil);
    return {
      counts:(parts,n) => values(apply(ops.sample,numeral(n),list(parts))),
      reaches:(r,parts,n) => value(apply(ops.reach,numeral(r),list(parts),numeral(n),numeral(1),numeral(0))) === 1,
      decode:(r,counts) => values(apply(ops.decode,r ? apply(ops.cap,numeral(r)) : ops.allow,list(counts))),
      clash:(r,parts) => values(apply(ops.clash,numeral(r),list(parts))),
      compare:(r,n,parts) => values(apply(ops.compare,numeral(r),numeral(n),list(parts)))
    };
  }

  function leastDivisorTools(data) {
    const {numeral} = numbers(data), {value,values} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.leastDivisorCounts).map(([k,v]) => [k,parse(v)]));
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    return {
      candidates:d => values(apply(ops.each,numeral(d),cons,nil)),
      least:d => value(apply(ops.least,numeral(d))),
      prefix:(p,k) => values(apply(ops.prefix,numeral(p),numeral(k))),
      minimum:(p,k) => value(apply(ops.minimum,numeral(p),numeral(k)))
    };
  }

  function pascalLcmTools(data) {
    const {numeral,N} = numbers(data), {value,values} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.pascalLcm).map(([k,v]) => [k,parse(v)]));
    function inspect(n,p) {
      const row = numeral(n), prime = numeral(p);
      const exponent = value(apply(ops.row,row,prime)), count = value(apply(ops.count,prime,row));
      const selector = apply(ops.pick,prime,row);
      function pick(j) {
        const label = value(apply(selector,numeral(j),N,numeral(0)));
        return label === 0 ? null : label-1;
      }
      return {exponent,count,pick};
    }
    return {inspect, factors:n => values(apply(ops.factors,numeral(n)))};
  }

  function gcdAssignmentTools(data) {
    const {observe, value} = partitionTools(data);
    const terms = Object.fromEntries(Object.entries(data.gcdAssignments).map(([k,v]) => [k,parse(v)]));
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const off = ["K", numbers(data).I];
    const list = items => items.reduceRight((tail, x) => apply(cons, x, tail), nil);
    const choices = row => list(row.map(allowed => allowed ? "K" : off));
    const gcd = (a,b) => b ? gcd(b, a % b) : a;

    function countBySlots(columns) {
      const n = columns.length;
      let counts = new Map([[0,1]]);
      for (let i = 0; i < n; i++) {
        const next = new Map();
        for (const [used, count] of counts) {
          columns.forEach((column, j) => {
            const slot = 1 << j;
            if (column[i] && !(slot & used)) {
              const key = used | slot;
              next.set(key, (next.get(key) || 0) + count);
            }
          });
        }
        counts = next;
      }
      return counts.get((1 << n) - 1) || 0;
    }

    function inspect(rule) {
      const input = choices(rule);
      const flag = observe(apply(terms.odd, input, "odd", "even"));
      if (flag !== "odd" && flag !== "even") throw Error("Malformed parity reading");
      const fault = value(apply(terms.fault, input));
      const count = rule.length <= 3 ? value(apply(terms.countRule, input)) :
        countBySlots(rule.map((_,j) => rule.map((_,i) => rule[gcd(i+1,j+1)-1])));
      return {count, odd:flag === "odd", fault};
    }
    return inspect;
  }

  function primeRunTools(data) {
    const {numeral,B} = numbers(data), {values} = partitionTools(data,normalizeList);
    const ops = Object.fromEntries(Object.entries(data.primeRun).map(([k,s])=>[k,parse(s)]));
    const nil = parse(data.partitions.nil);
    function rank(x) {
      const powers = [];
      for(let p=2;p<=x;p++) if(x%p===0) {
        let q=1;
        while(x%p===0) { x/=p; q*=p; }
        powers.push([p,q]);
      }
      return powers.sort((a,b)=>b[1]-a[1]).map(([p])=>p);
    }
    return (a,b,mode)=>{
      const rows = Array.from({length:b-a+1},(_,i)=>rank(a+i));
      let kept=rows.map((_,i)=>i);
      for(;;) {
        const next=kept.filter(i=>kept.some(j=>j!==i && rows[j].includes(rows[i][0])));
        if(next.length===kept.length) break;
        kept=next;
      }
      const pool=[...new Set(kept.flatMap(i=>rows[i]))].sort((x,y)=>x-y);
      const w=kept.reduceRight((t,i)=>{
        const row=rows[i].reduceRight((g,p)=>apply(ops.push,numeral(pool.indexOf(p)+1),g),ops.empty);
        return apply(ops.node,row,t);
      },numeral(0));
      const forward=mode==="forward";
      const raw=values(mode==="auto"?[ops.both,w]:
        apply(ops.scan,w,numeral(forward?1:2),forward?B:ops.back,nil));
      if(!raw.length) return {rows,kept,raw};
      const [tag,...ids]=raw;
      if(tag===1) ids.reverse();
      const picks=rows.map(r=>r[0]);
      kept.forEach((i,j)=>{picks[i]=pool[ids[j]-1];});
      if(ids.length!==kept.length || new Set(picks).size!==rows.length ||
          picks.some((p,i)=>!rows[i].includes(p))) throw Error("Invalid prime assignment");
      return {rows,kept,raw,picks};
    };
  }

  function representativeTools(data) {
    const {numeral} = numbers(data), {values} = partitionTools(data);
    const report = parse(data.representatives.report);
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const list = items => items.reduceRight((tail, head) => apply(cons, head, tail), nil);
    const labels = items => list(items.map(numeral));
    return (rows, slots) => values(apply(report, list(rows.map(labels)), labels(slots)));
  }

  // Ordinary arithmetic for the tiles. Keep the SK decisions independent.
  function divisorRows(k,m,p,q,target) {
    return Array.from({length:Math.floor(target/q)+1},(_,j)=>{
      const left=target-j*q, b=Math.floor(left/p), r=left%p;
      const omit=[];
      if (r<=m) for (const [base,c] of [[1,r],[p,b],[q,j]])
        for (let i=0;i<=k;i++) if (c & (1<<i)) omit.push(base*2**i);
      return {j,b,r,omit:omit.sort((a,b)=>a-b)};
    });
  }

  function halvesTools(data) {
    const {numeral}=numbers(data);
    const test=parse(data.weird.test), count=parse(data.halves.count);
    const examples=data.halves.cases.map(([k,p,q])=>({k,p,q,n:2**k*p*q}));
    function solve(n) {
      const row=examples.find(x=>x.n===n);
      if (!row) throw Error("Choose a displayed partition");
      const {k,p,q}=row, m=2**(k+1)-1, t=m*(p+1)-(p-m)*q;
      if (p<=m || p>=q || t<=0 || t%2) throw Error("Unexpected divisor family");
      const args=[p,q,t].map(numeral);
      const answer=normalizeWithin(apply(test,numeral(m),...args,"yes","no"),500000);
      const whole=divisorRows(k,m,p,q,t);
      if (answer!==(whole.some(x=>x.r<=m)?"yes":"no")) throw Error("Gap check disagrees");
      const splits=answer==="no" ? readCounter(apply(count,...args)) : null;
      const halves=divisorRows(k,m,p,q,t/2);
      if (splits!==null && splits!==halves.filter(x=>x.r<=m).length)
        throw Error("SK and divisor rows disagree");
      return {n,k,p,q,m,t,whole,halves,splits};
    }
    return {examples,solve};
  }

  function weirdTools(data) {
    const {numeral}=numbers(data);
    const {cases,run,test}=data.weird;
    const full=parse(run), given=parse(test);
    const examples=cases.map(([k,p,q])=>({k,p,q,n:2**k*p*q}));
    function solve(n) {
      const row=examples.find(x=>x.n===n);
      if (!row) throw Error("Choose a displayed divisor sum");
      const {k,p,q}=row, m=2**(k+1)-1, excess=m*(p+1)-(p-m)*q;
      const endToEnd=k<=2;
      const term=endToEnd ? apply(full,...[k,p,q].map(numeral)) :
        apply(given,...[m,p,q,excess].map(numeral));
      const answer=normalizeWithin(apply(term,"yes","no"),500000);
      if (answer!=="yes" && answer!=="no") throw Error("Expected a Boolean answer");
      const tries=divisorRows(k,m,p,q,excess);
      const first=tries.findIndex(t=>t.r<=m);
      if ((first>=0)!==(answer==="yes")) throw Error("Exit test and subtraction disagree");
      return {n,k,m,p,q,excess,tries,first,endToEnd};
    }
    return {examples,solve};
  }

  function suffixTools(data) {
    const {identity,compose,examples}=data.suffix;
    const I=parse(identity), B=parse(compose);
    return n=>{
      if (!Number.isInteger(n) || !Object.hasOwn(examples,n)) throw Error("Choose a displayed divisor");
      const {start,steps,hit,words,suffixes}=examples[n];
      const digits=steps.map(parse), q=parse(start), accept=parse(hit);
      const action=w=>Array.from(w).reduce((op,d)=>apply(B,digits[Number(d)],op),I);
      const states=words.map(w=>[action(w),q]);
      // Each question starts again at the same prefix. No intermediate decoding.
      const tests=suffixes.map(suffix=>{
        const probe=apply(B,accept,action(suffix));
        let mask=0;
        states.forEach((state,i)=>{
          const result=normalizeWithin(apply(probe,state,"yes","no"),500000);
          if (result==="yes") mask|=1<<i;
          else if (result!=="no") throw Error("Expected a Boolean answer");
        });
        return {suffix,mask};
      });
      const full=(1<<words.length)-1;
      const members=pool=>words.filter((_,i)=>pool & (1<<i));
      const memo=new Map();
      function best(pool) {
        if ((pool & (pool-1))===0) return {depth:0};
        if (memo.has(pool)) return memo.get(pool);
        let choice=null;
        for (const {suffix,mask} of tests) {
          const yes=pool & mask, no=pool ^ yes;
          if (!yes || !no) continue;
          const depth=1+Math.max(best(yes).depth,best(no).depth);
          const width=Math.max(members(yes).length,members(no).length);
          if (!choice || depth<choice.depth || (depth===choice.depth && width<choice.width))
            choice={suffix,yes,no,depth,width};
        }
        if (!choice) throw Error("Indistinguishable representatives");
        memo.set(pool,choice);
        return choice;
      }
      const multiple=members(tests.find(t=>t.suffix==="").mask)[0];
      return {words,tests,full,members,best,multiple};
    };
  }

  function repunitTools(data) {
    const {numeral}=numbers(data);
    const {run,append,tick}=Object.fromEntries(
      Object.entries(data.repunit).map(([key,t])=>[key,parse(t)]));
    const count=(h,k)=>readCounter(apply(run,h,numeral(k)));
    const two=numeral(2);
    const values=Array.from({length:14},(_,k)=>count([append,two],k));
    return c=>{
      if (![5,10,90].includes(c)) throw Error("Choose a displayed base");
      const d=numeral(c-2), step=apply(tick,two,d);
      const residues=values.map((_,k)=>count(step,k));
      const other=count([append,numeral(c)],3);
      const right=count(apply(tick,numeral(c),d),3);
      if (right!==residues[3]) throw Error("Bases disagree modulo their difference");
      const first=new Map();
      for (const [k,r] of residues.entries()) {
        if (first.has(r)) {
          const entry=first.get(r);
          return {values,residues,other,right,entry,period:k-entry};
        }
        first.set(r,k);
      }
      throw Error("Unknown: no repeat in the displayed range");
    };
  }

  function amicableTools(data) {
    const {numeral} = numbers(data), {read} = partitionTools(data);
    const proper = parse(data.amicable);
    return n => {
      if (!Number.isInteger(n) || n<0 || n>300) throw Error("Use a number from 0 to 300");
      const once=[proper,numeral(n)];
      const readTerm=(term,limit)=>read(normalizeWithin(apply(term,"f","x"),limit));
      return [readTerm(once,500000),readTerm([proper,once],4000000)];
    };
  }

  function oppositeTools(data) {
    const {numeral} = numbers(data), {values} = partitionTools(data, normalizeList);
    const {one,atom,join,offer,run,both,yes,no} = Object.fromEntries(
      Object.entries(data.oppositeDivisors).map(([name,t])=>[name,parse(t)]));
    const gcd=(a,b)=>b ? gcd(b,a%b) : a;
    return (a,n,full=false)=>{
      if (![a,n].every(Number.isInteger) || a<3 || a>30 || n<1 || n>64 ||
          gcd(a,n)!==1 || (full && (a>16 || n>16))) throw Error("Outside the checked range");
      const factors=[];
      let rest=n;
      for (let p=2;p<=rest;p++) while (rest%p===0) { factors.push(p); rest/=p; }
      const units=Array.from({length:a},(_,r)=>r).filter(r=>gcd(r,a)===1);
      const limit=units.length/2, entries=new Map([[1,1]]);
      outer: for (const p of factors) {
        for (const [r,d] of [...entries]) {
          const next=r*p%a;
          if (!entries.has(next)) entries.set(next,d*p);
          if (entries.size>limit) break outer;
        }
      }
      const ds=[...entries.values()];
      const t=full ? factors.reduce((prev,p)=>{
        const leaf=[atom,numeral(p)];
        return prev===one ? leaf : apply(join,prev,leaf);
      },one) : ds.reduceRight((prev,d)=>apply(offer,numeral(d),numeral(n/d),prev),no);
      const query=apply(run,numeral(a),t);
      const flag=normalizeList(apply(query,yes,no,"yes","no"));
      const pair=values(apply(query,both,parse(data.partitions.nil)));
      if (flag!==(pair.length ? "yes" : "no")) throw Error("Readers disagree");
      return {ds,limit,pair};
    };
  }

  function lateLabelTools(data) {
    const {numeral,I} = numbers(data), {values} = partitionTools(data, normalizeList);
    const {at,pair,fixed,delayed} = data.lateLabels;
    const take=parse(at), cell=parse(pair), cons=parse(data.partitions.cons), nil=parse(data.partitions.nil);
    const output = xs => xs.reduceRight((t,x)=>apply(cons,numeral(x),t),nil);
    function selector(xs) {
      const t = xs.reduceRight((s,x)=>apply(cell,x,s),I);
      return [take,apply(cell,I,t)];
    }
    function compile([index,bank]) {
      const states=bank.map(row=>selector(row.map(output)));
      const root=selector(index.map(row=>selector(row.map(i=>states[i]))));
      return (a,b,x)=>{
        if (![a,b,x].every(i=>Number.isInteger(i) && i>=1 && i<=8)) throw Error("Cards must be 1 to 8");
        const report=values(apply(root,numeral(a),numeral(b),numeral(x)));
        return {state:index[a-1][b-1]+1, size:bank.length, report};
      };
    }
    return {fixed:compile(fixed), delayed:compile(delayed)};
  }

  function ratioTools(data) {
    const {numeral} = numbers(data), {read} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.greedyRatios).map(([k,v])=>[k,parse(v)]));
    const value = t => read(normalizeList(apply(t,"f","x")));
    // An independent greedy replay supplies every earlier pair for comparison.
    const kept = new Set(), rows = [[]];
    for (let n=1;n<=900;n++) {
      const old = [];
      for (const b of kept) {
        const a = b*b/n;
        if (kept.has(a)) old.push([a,b]);
      }
      if (!old.length) kept.add(n);
      rows.push(old);
    }
    return n => {
      if (!Number.isInteger(n) || n<1 || (n>128 && ![288,800,900].includes(n)))
        throw Error("Choose one of the displayed targets");
      const factors = [];
      let x=n;
      for (let p=2;p<=x;p++) {
        let e=0;
        while (x%p===0) { e++; x/=p; }
        if (e) factors.push([p,e]);
      }
      const term = factors.reduceRight((t,[p,e])=>apply(ops.pack,numeral(p),ops["e"+e],t),ops.end);
      const [keep,a,r,b,count,strict] = [[term,ops.keep],[term,ops.first],[term,ops.ratio],
        [ops.middle,term],[term,ops.count],[ops.strict,term]].map(value);
      const earlier = rows[n];
      if (strict!==earlier.filter(([u,v])=>v%u===0).length ||
          keep!==Number(!earlier.length) || a*r!==b || b*r!==n ||
          (!keep && !earlier.some(([i,j])=>a===i && b===j))) throw Error("Witness mismatch");
      return {keep,a,r,b,count,strict,earlier,factors};
    };
  }

  function complexityTools(data) {
    const {numeral, A, B} = numbers(data), {read} = partitionTools(data,normalizeList);
    const {records,lift} = data.integerComplexity;
    const up = parse(lift);
    const seeds = records.filter(row=>row.n===11);
    const rows = records.map(row=>{
      const source = row.n===33 && seeds.find(({coefficients:c})=>
        row.coefficients.length===c.length+1 && row.coefficients[0]===0 &&
        c.every((v,i)=>row.coefficients[i+1]===3*v));
      return {...row, fromTriple:!!source,
        f:source ? [up,parse(source.term)] : parse(row.term)};
    });
    return (n,mode)=>{
      if (![11,33].includes(n) || !["one","two","cost"].includes(mode))
        throw Error("Choose a target and a reading");
      return rows.filter(r=>r.n===n).map(({coefficients,formula,fromTriple,f})=>{
        const z = numeral(mode==="two" ? 2 : 1);
        const result = read(normalizeList(apply(f,z,A,mode==="cost" ? A : B,"f","x")));
        return {coefficients,formula,fromTriple,result};
      });
    };
  }

  function productSumTools(data) {
    const {numeral} = numbers(data), {values} = partitionTools(data, normalizeList);
    const {terms,rows} = data.productSum;
    const open = parse(terms.open), factors = parse(terms.factors), report = parse(terms.report);
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const inputs = rows.map(([j,xs])=>[j, xs.reduceRight((l,x)=>apply(cons,numeral(x-1),l),nil)]);
    // Search smaller values independently of the five SK templates.
    function witness(p, d, low=2) {
      if (p < low || d < 1) return null;
      if (d===p-1) return [p];
      for (let x=low;x*x<=p && x<=d+1;x++) if (p%x===0) {
        const tail = witness(p/x,d-x+1,x);
        if (tail) return [x,...tail];
      }
      return null;
    }
    return r=>{
      if (!Number.isInteger(r) || r<0 || r>10) throw Error("Choose a step from 0 to 10");
      const t = r+2, p = 36*2**r, k = p-10-r, shown = [];
      for (const [j, l] of inputs) {
        const w = apply(open,numeral(t),numeral(j),l);
        const xs = values([factors,w]);
        if (!xs.length) continue;
        const ones = k-xs.length;
        if (ones<0 || xs.reduce((a,x)=>a*x,1)!==p || xs.reduce((a,x)=>a+x,ones)!==p)
          throw Error("Invalid product-sum witness");
        if (t<=6) {
          const [value, length] = values([report,w]);
          if (value!==p || length!==k) throw Error("Inconsistent SK reading");
        }
        shown.push({j,xs,ones});
      }
      if (!shown.length) throw Error("Missing templates");
      for (let q=k+1;q<p;q++) {
        const smaller = witness(q,q-k);
        if (smaller) return {r,p,k,shown,min:q,smaller};
      }
      return {r,p,k,shown,min:p,smaller:null};
    };
  }

  function primeMultiplierTools(data) {
    const {numeral,B,I} = numbers(data), {values,read} = partitionTools(data,normalizeList);
    const {run,primes} = data.primeMultiplier, solve = parse(run);
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const list = items=>items.reduceRight((t,x)=>apply(cons,x,t),nil);
    const labels = a=>list(a.map(numeral));
    function inspect(cards) {
      if (cards.length!==4 || cards.some(x=>{
        if (!Number.isSafeInteger(x) || x<1) return true;
        for (const p of primes) while (x%p===0) x/=p;
        return x!==1;
      })) throw Error("Choose four positive numbers supported on 2, 3, 5 and 7");
      const slots = labels([1,2,3,4]);
      const offers = list([...primes].reverse().map(p=>
        pair(numeral(p),labels(cards.flatMap((x,j)=>x%p===0 ? [j+1] : [])))));
      const assigned = values(apply(solve,"K",cons,nil,slots,offers));
      const price = read(normalizeList(apply(solve,numeral(0),B,I,slots,offers,"f","x")));
      if (new Set(assigned).size!==4 || assigned.some((p,i)=>!primes.includes(p) || cards[i]*price%p))
        throw Error("Invalid prime assignment");
      const paid = primes.filter(p=>price%p===0);
      if (paid.reduce((v,p)=>v*p,1)!==price) throw Error("Bad price");
      // Independently find a group forcing each lower bound in the display.
      const cuts = paid.map((p,i)=>{
        const need = paid.length-i;
        for (let mask=1;mask<16;mask++) {
          const ids = cards.flatMap((_,j)=>mask & (1<<j) ? [j] : []);
          const possible = primes.filter(q=>q<p || ids.some(j=>cards[j]%q===0));
          if (ids.length-possible.length>=need) return {p,need,ids,possible};
        }
        throw Error("Missing lower bound");
      });
      return {assigned,price,cuts};
    }
    return inspect;
  }

  function wordRingTools(data) {
    const {numeral} = numbers(data), {values} = partitionTools(data);
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const run = parse(data.wordRings.run), ring = parse(data.wordRings.ring);
    const list = items => items.reduceRight((tail, head) => apply(cons, head, tail), nil);
    return function inspect(first) {
      const rows = first.map(a => list([numeral(a), numeral(1-a)]));
      const term = first.every(a => a === 1) ? apply(ring, numeral(2), numeral(3))
        : apply(run, numeral(2), numeral(4), list(rows));
      const letters = values(term);
      let suffix = 0;
      const windows = letters.map(a => {
        const word = 2*suffix + a;
        suffix = word % 4;
        return word;
      });
      const traps = [];
      for (let v = 1; v < 4; v++) {
        const path = [];
        let at = v;
        while (at !== 0 && !path.includes(at)) {
          path.push(at);
          at = (2*at + 1-first[at]) % 4;
        }
        if (at !== 0) {
          traps.push(path.slice(path.indexOf(at)).concat(at));
          break;
        }
      }
      return {letters, windows, trap:traps[0] || null};
    };
  }

  function degreeListTools(data) {
    const {numeral} = numbers(data), {observe, read} = partitionTools(data);
    const scan = parse(data.degreeLists.scan), emit = parse(data.degreeLists.emit);
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    function witness(degrees) {
      const list = degrees.reduceRight((tail, d) => apply(cons, numeral(d), tail), nil);
      let out = observe(apply(scan, list, apply(emit,"edge","f","x"), "end", "no"));
      if (out === "no") return null;
      const edges = [];
      while (out !== "end") {
        const [[[tag, a], b], tail] = out;
        if (tag !== "edge") throw Error("Malformed edge");
        edges.push([read(a), read(b)]);
        out = tail;
      }
      return edges;
    }
    function alternative(edges) {
      const key = ([a,b]) => Math.min(a,b) + "-" + Math.max(a,b);
      const occupied = new Set(edges.map(key));
      for (let i = 0; i < edges.length; i++) {
        const [a,b] = edges[i];
        for (let j = i+1; j < edges.length; j++) {
          const [c,d] = edges[j];
          if (new Set([a,b,c,d]).size < 4) continue;
          for (const [x,y] of [[c,d],[d,c]]) {
            const next = [[a,x],[b,y]];
            if (next.every(e => !occupied.has(key(e)))) {
              return edges.filter((_, k) => k !== i && k !== j).concat(next);
            }
          }
        }
      }
      return null;
    }
    return {witness, alternative};
  }

  function latticeAreaTools(data) {
    const {numeral} = numbers(data), {value} = partitionTools(data);
    const pair = parse(data.rationals.pair);
    const terms = Object.fromEntries(Object.entries(data.latticeArea.terms).map(([k, s]) => [k, parse(s)]));
    function point([x, y]) { return apply(pair, numeral(x), numeral(y)); }
    function ringWalk(ring) {
      const tail = ring.slice(1).reduceRight((h, q) => apply(terms.via, point(q), h), terms.end);
      return apply(terms.loop, point(ring[0]), tail);
    }
    const cache = new Map();
    return function inspect(index) {
      if (cache.has(index)) return cache.get(index);
      const {rings} = data.latticeArea.examples[index];
      const walk = rings.map(ringWalk).reduce((u,v) => apply(terms.join, u, v));
      const doubleArea = value(apply(terms.read, walk, "K"));
      const rim = value(apply(terms.read, walk, numeral(0)));
      const args = [rings.length-1, doubleArea, rim].map(numeral);
      const scales = [1,2,3].map(n => ({
        interior:value(apply(terms.inside, ...args, numeral(n))),
        total:value(apply(terms.total, ...args, numeral(n)))
      }));
      const recovered = value(apply(terms.bend, ...scales.map(s => numeral(s.total))));
      const result = {doubleArea, rim, scales, recovered};
      cache.set(index, result);
      return result;
    };
  }

  function visiblePatchTools(data) {
    const {I, numeral} = numbers(data), {value} = partitionTools(data);
    const pair = parse(data.rationals.pair), cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const terms = Object.fromEntries(Object.entries(data.visiblePatches.terms).map(([k, s]) => [k, parse(s)]));
    const truth = t => value(apply(t, I, numeral(0))) === 1;
    function allowed(points) {
      const list = points.reduceRight((tail, [i,j]) => apply(cons, apply(pair, numeral(i), numeral(j)), tail), nil);
      return truth(apply(terms.allowed, list));
    }
    function inspect(mask) {
      const cells = [[0,0], [1,0], [0,1], [1,1]];
      const lights = cells.filter((_, k) => mask & (1 << k));
      if (!allowed(lights)) return {allowed:false};
      const [x,y] = data.visiblePatches.anchors[mask];
      const readings = cells.map(([i,j]) => {
        const a = numeral(x+i), b = numeral(y+j);
        return {visible:truth(apply(terms.visible, a, b)), between:value(apply(terms.between, a, b))};
      });
      return {allowed:true, x, y, readings};
    }
    return {allowed, inspect};
  }

  function permutationLiftTools(data) {
    const {I, numeral} = numbers(data);
    const {value} = partitionTools(data);
    const terms = Object.fromEntries(Object.entries(data.permutationLifts.terms).map(([k, s]) => [k, parse(s)]));
    return function inspect(p, key) {
      const f = terms[key], prime = numeral(p), modulus = numeral(p*p);
      const probes = Array.from({length:2*p}, (_, x) => value(apply(terms.value, prime, f, numeral(x))));
      const table = Array.from({length:p*p}, (_, x) => {
        const a = x % p, digit = Math.floor(x / p);
        return value(apply(terms.affine, modulus, numeral(probes[a]), numeral(probes[a+p]), numeral(digit)));
      });
      const low = probes.slice(0, p).map(y => y % p);
      const slopes = low.map((_, a) => ((probes[a+p] - probes[a]) / p + p) % p);
      const lifts = value(apply(terms.test, prime, f, I, numeral(0))) === 1;
      return {probes, table, low, slopes, lifts};
    };
  }

  function fixedDivisorTools(data) {
    const {numeral} = numbers(data);
    const {value} = partitionTools(data);
    const pair = parse(data.rationals.pair);
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const terms = Object.fromEntries(Object.entries(data.fixedDivisors.terms).map(([key, s]) => [key, parse(s)]));
    const signed = x => apply(pair, numeral(Math.max(x, 0)), numeral(Math.max(-x, 0)));
    return function inspect({coefficients, start}) {
      const list = coefficients.reduceRight((tail, c) => apply(cons, signed(c), tail), nil);
      const polynomial = apply(terms.value, list);
      const d = numeral(coefficients.length - 1), x = signed(start);
      const magnitudes = coefficients.map((_, i) => value(apply(terms.magnitude, apply(polynomial, signed(start + i)))));
      return {
        magnitudes,
        samples: value(apply(terms.all, d, polynomial, x)),
        weights: value(apply(terms.weights, list)),
        monic: coefficients.at(-1) === 1 ? value(apply(terms.monic, d, polynomial, x)) : null
      };
    };
  }

  function exactCoverTools(data) {
    const {I, numeral} = numbers(data);
    const {observe, read} = partitionTools(data);
    const terms = Object.fromEntries(Object.entries(data.exactCovers.terms).map(([key, s]) => [key, parse(s)]));
    const report = apply(parse(data.euclid.reader), "difference", "f", "x");
    const at = parse(data.forward.at);
    const number = t => read(observe(apply(t, "f", "x")));
    return function inspect({rows, width}) {
      let pack = terms.start;
      for (const [a, m] of rows) pack = apply(terms.insert, numeral(a), numeral(m), pack);
      const stream = apply(pack, apply("K", I));
      const counts = Array.from({length:width}, (_, j) => number(apply(at, numeral(j), stream)));
      const result = observe(apply(terms.same, numeral(width), stream, terms.ones, "yes", report));
      const bound = number(apply(pack, "K"));
      if (result === "yes") return {counts, bound, difference:null};
      const [[[tag, atIndex], actual], expected] = result;
      if (tag !== "difference") throw Error("Malformed covering witness");
      return {counts, bound, difference:[read(atIndex), read(actual), read(expected)]};
    };
  }

  function cyclotomicTools(data) {
    const {I, numeral} = numbers(data);
    const {observe, read} = partitionTools(data);
    const terms = Object.fromEntries(Object.entries(data.cyclotomic.terms).map(([name, s]) => [name, parse(s)]));
    const right = apply("K", I);
    function coefficient(example) {
      let description = terms.base;
      for (const [prime, exponent] of example.blocks) {
        const p = numeral(prime);
        description = apply(terms.fresh, p, description);
        for (let i = 1; i < exponent; i++) description = apply(terms.lift, p, description);
      }
      let stream = apply(description, I, terms.cut, terms.fill, terms.seed);
      if (example.n === 1) stream = apply(terms.negate, stream);
      const counts = apply(terms.read, numeral(example.k), stream);
      return ["K", right].map(side => read(observe(apply(counts, side, "f", "x"))));
    }
    return coefficient;
  }

  function markovTools(data) {
    const {B, I, numeral} = numbers(data), {observe, read} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.markovRoutes).map(([k, s]) => [k, parse(s)]));
    const pair = parse(data.rationals.pair);
    const pairReader = apply(parse(data.clockMeet.read), "pair", "f", "x");
    const tripleReader = apply(parse(data.euclid.reader), "triple", "f", "x");
    const encode = v => apply(ops.triple, ...v.map(numeral));
    function coordinates(t) {
      const [[[tag, x], y], z] = observe(apply(t, tripleReader));
      if (tag !== "triple") throw Error("Malformed Markov triple");
      return [read(x), read(y), read(z)];
    }
    function recover(values) {
      const moves = [], parents = [values];
      let t = encode(values);
      for (;;) {
        const turn = observe(apply(ops.step, t, "top", "neck", apply("K","L"), apply("K","R"), "miss"));
        if (turn === "miss") return {root:null, parents};
        if (turn === "top" || turn === "neck") return {root:turn, path:moves.reverse().join(""), parents};
        if (turn !== "L" && turn !== "R") throw Error("Malformed Markov turn");
        moves.push(turn);
        const parent = coordinates(apply(ops.step, t, "top", "neck", I, I, "miss"));
        parents.push(parent);
        t = encode(parent);
      }
    }
    function run(path) {
      if (typeof path !== "string" || (path !== "" && (path[0] !== "L" || /[^LR]/.test(path)))) {
        throw Error("A Markov route must be empty or start with L and contain only L and R");
      }
      let t = encode([1,1,2]), matrices = ops.seed;
      for (const turn of path) {
        t = apply(turn === "L" ? ops.left : ops.right, t);
        matrices = apply(turn === "L" ? ops.keep : ops.swap, matrices);
      }
      const action = apply(matrices, B);
      const columns = [[1,0],[0,1]].map(v => {
        const [[tag, x], y] = observe(apply(action, apply(pair, ...v.map(numeral)), pairReader));
        if (tag !== "pair") throw Error("Malformed matrix column");
        return [read(x), read(y)];
      });
      return {scalar:coordinates(t), lifted:coordinates(apply(ops.decode,matrices)), columns};
    }
    return {run, recover};
  }

  function readClock(t){
    const cost={};
    let value=normalizeWithin([[t,"f"],"x"],2000000,cost),n=0;
    while(Array.isArray(value)&&value[0]==="f"){n++;value=value[1];}
    if(value!=="x")throw Error("Expected a numeral");
    return {value:n,steps:cost.steps};
  }

  function skChoices(data){
    const cases=data.skChoices.cases;
    const analysis=data.skChoices.analysis;
    const detector=parse(analysis.different), probes=analysis.probes.map(parse);
    function observe(a,b){
      const read=t=>{
        const result=normalizeWithin([[t,"yes"],"no"],5000);
        if(result!=="yes"&&result!=="no")throw Error("Expected an SK truth value");
        return Number(result==="yes");
      };
      const code=x=>probes.map(p=>read([p,x])).join("");
      const left=code(a),right=code(b),different=read([[detector,a],b]);
      if(Boolean(different)!==(left!==right))throw Error("Inconsistent SK probes");
      return {left,right,different};
    }
    function repair(index,word){
      const {table}=cases[index];
      let current=new Map([[0,{cost:0,path:""}]]);
      for(const bit of word){
        const next=new Map();
        for(const [q,{cost,path}] of current){
          for(let d=Number(bit);d<2;d++){
            const j=table[q][d],extra=cost+d-Number(bit);
            if(j>=0&&(!next.has(j)||next.get(j).cost>extra))
              next.set(j,{cost:extra,path:path+d});
          }
        }
        current=next;
      }
      const result=[...current.values()].sort((a,b)=>a.cost-b.cost)[0];
      if(!result)return null;
      if(run(index,result.path).total===null)throw Error("Illegal completion");
      return result;
    }
    function run(index,word,inspect=false){
      if(!Number.isInteger(index)||!cases[index]||typeof word!=="string"||!/^[01]{0,12}$/.test(word))
        throw RangeError("Invalid choice sequence");
      const {expressions,weights,table}=cases[index];
      let [a,b,skip,take]=expressions.map(parse);
      let state=0,total=0,cost=0;
      const frames=[{left:write(a),right:write(b)}];
      for(const [i,d] of [...word].entries()){
        const op=d==="1"?take:skip, x={},y={};
        a=normalizeWithin([op,a],128,x);
        b=normalizeWithin([op,b],128,y);
        cost+=x.steps+y.steps;
        if(d==="1")total+=weights[i];
        state=table[state][Number(d)];
        const left=write(a),right=write(b);
        if((left===right)!==(state<0))throw Error("SK and transition table disagree");
        frames.push({left,right});
        if(state<0)break;
      }
      return {frames,cost,total:state<0?null:total,bits:inspect?observe(a,b):null};
    }
    return {run,repair};
  }

  function gapSums(data){
    const src=data.gapSums, add=parse(src.add), next=parse(src.next);
    const terms=[null,parse(src.one)];
    function n(k){
      while(terms.length<=k)terms.push([next,terms[terms.length-1]]);
      return terms[k];
    }
    function run(index,side){
      if(!Number.isInteger(index)||!src.cases[index]||![0,1].includes(side))
        throw RangeError("Invalid gap choice");
      const {k,weights,pairs}=src.cases[index], [i,j]=pairs[side];
      const x=weights[1],y=weights[k+1],z=weights[2*k+1];
      const first=weights[j-1],second=weights[i-1];
      if((j-i<=k&&j-i!==k-1)||first!==(side?z+y:z)||second!==(side?x:y+x))
        throw Error("Invalid pair");
      const sum=(a,b)=>[[add,a],b], stats={};
      const term=side?sum(sum(n(z),n(y)),n(x)):sum(n(z),sum(n(y),n(x)));
      let got=normalizeWithin([[term,"f"],"x"],5000,stats),value=0;
      while(Array.isArray(got)&&got[0]==="f"){value++;got=got[1];}
      if(got!=="x"||value!==first+second)throw Error("Incorrect sum");
      return {k,i,j,first,second,x,y,z,value,cost:stats.steps};
    }
    return {run};
  }

  function prefixMeet(data){
    const src=data.prefixMeet, move=parse(src.move), swap=parse(src.swap);
    const digits=[parse(src.zero),parse(src.one)], next=parse(src.next);
    function n(k){
      while(digits.length<=k)digits.push([next,digits[digits.length-1]]);
      return digits[k];
    }
    function count(t,stats){
      let got=normalizeWithin([[t,"f"],"x"],300000,stats),result=0;
      while(Array.isArray(got)&&got[0]==="f"){result++;got=got[1];}
      if(got!=="x")throw Error("Expected a count");
      return result;
    }
    function run(index){
      if(!Number.isInteger(index)||!src.cases[index])throw RangeError("Invalid pair of bases");
      const {p,q,P,Q,x,y,steps}=src.cases[index];
      const lo=[x,y],hi=[x+(P-1)/2,y+(Q-1)/2],stats={};
      let term="K";
      const frames=[{lo:[...lo],hi:[...hi]}];
      for(const [w,s,t] of steps){
        const a=lo[s],b=lo[1-s];
        if(hi[s]!==a+w+t)throw Error("Unexpected remaining capacity");
        const value=count([[[[[move,n(w)],n(t)],"K"],n(a)],n(b)],{});
        if(value!==(a+t>=b?a:a+w))throw Error("Unexpected greedy move");
        lo[s]=value;
        hi[s]=value+t;
        frames.push({lo:[...lo],hi:[...hi],base:s?q:p,w,t,a,b,take:a!==value});
      }
      for(const [w,s,t] of [...steps].reverse()){
        if(s)term=[swap,term];
        term=[[[move,n(w)],n(t)],term];
        if(s)term=[swap,term];
      }
      const answer=count([[term,n(x)],n(y)],stats);
      if(answer!==lo[0]||answer!==lo[1])throw Error("Two completions disagree");
      return {p,q,frames,answer,cost:stats.steps};
    }
    return {run};
  }

  function digitNeighbors(data){
    const weighted=data.digitWeights, roll=parse(weighted.roll), end=parse(weighted.end);
    const tables=new Map([11,13].map(p=>{
      const t=weighted[p];
      return [p,{digits:t.digits.map(parse),codes:t.codes,finish:parse(t.finish)}];
    }));
    function residue(p,high,low){
      const {digits,codes,finish}=tables.get(p),stats={};
      const start=[[roll,digits[codes[high]]],end];
      const word=[[roll,digits[codes[low]]],start];
      let result=normalizeWithin([[[finish,word],"f"],"x"],100000,stats),value=0;
      while(Array.isArray(result)&&result[0]==="f"){
        value++;
        result=result[1];
      }
      if(result!=="x"||value>=p)throw Error("Expected a canonical remainder");
      return {value,cost:stats.steps};
    }
    const src=data.digitNeighbors, ds=src.digits.map(parse);
    const link=parse(src.link),done=parse(src.done);
    function run(p,high,low){
      if(![11,13].includes(p)||![high,low].every(d=>Number.isInteger(d)&&d>=0&&d<p))
        throw RangeError("Invalid digit pair");
      const a=ds[src.codes[p][high]], b=ds[src.codes[p][low]];
      const stats={};
      function read(t,record={}){
        const ans=normalizeWithin([[t,"ok"],"bad"],5000,record);
        if(ans!=="ok"&&ans!=="bad")throw Error("Unexpected digit test");
        return ans==="ok";
      }
      const first=read([b,ds[0]]), next=read([a,b]);
      const ok=read([[[link,b],[[link,a],done]],ds[0]],stats);
      if(ok!==(first&&next))throw Error("Inconsistent pair and word");
      const {value,cost}=residue(p,high,low);
      if((value!==0)!==ok)throw Error("Remainder disagrees with divisibility");
      return {n:p*high+low,first,next,ok,steps:stats.steps,value,cost};
    }
    return {run};
  }

  function factorialTests(data){
    const src=data.factorialTests,probe=parse(src.probe),next=parse(src.next);
    const numerals=[null,parse(src.one)];
    for(let n=2;n<=src.prime;n++)numerals.push([next,numerals[n-1]]);
    function run(i){
      if(!Number.isInteger(i)||!src.tests[i])throw RangeError("Invalid factorial test");
      const {label,n}=src.tests[i],p=src.prime,stats={};
      const got=normalizeWithin([[[[probe,numerals[n]],numerals[p]],"ok"],"bad"],100000,stats);
      const row=Array.from({length:7},(_,j)=>Math.floor((j+1)*n/p));
      const excess=row[6]-row[1]-2*row[2];
      if(got!==(excess>=0?"ok":"bad"))throw Error("Unexpected factorial comparison");
      return {n,p,label,row,excess,steps:stats.steps};
    }
    return {run};
  }

  function primeSpacing(data){
    const {turn,primes,choices}=data.primeSpacing,swap=parse(turn);
    function run(i,times){
      if(!Number.isInteger(i)||!choices[i]||![0,1,2].includes(times))
        throw RangeError("Invalid cut selection");
      let term="read";
      for(let k=0;k<times;k++)term=[swap,term];
      const stats={};
      let word=normalizeWithin(choices[i].reduce((t,n)=>[t,"cut"+n],term),2000,stats);
      const cuts=[];
      for(let k=0;k<4;k++){
        if(!Array.isArray(word))throw Error("Missing cut");
        const n=choices[i].find(x=>"cut"+x===word[1]);
        if(n===undefined)throw Error("Unexpected cut");
        cuts.unshift(n);
        word=word[0];
      }
      const [a,b,c,d]=cuts,left=primes.slice(a,b),right=primes.slice(c,d);
      const sum=xs=>xs.reduce((s,n)=>s+n,0);
      if(word!=="read"||!left.length||!right.length||sum(left)!==sum(right))
        throw Error("Invalid pairing");
      return {left,right,total:sum(left),cuts,steps:stats.steps};
    }
    return {run};
  }

  function pairClues(data){
    function run(i){
      const src=data.pairClues.examples[i];
      if(!Number.isInteger(i)||!src)throw RangeError("Unknown set of pairs");
      const {primes,pairs}=src,stats={};
      let node=normalizeWithin([[parse(src.term),"hit"],"miss"],500000,stats);
      const steps=stats.steps;
      if(node==="miss")return {pairs,start:null,steps,phases:[]};
      const phases=[];
      for(let k=primes.length-1;k>=0;k--){
        if(!Array.isArray(node))throw Error("Missing residue");
        const b=normalizeWithin([[node[1],"one"],"zero"],50,{});
        if(b!=="one"&&b!=="zero")throw Error("Invalid residue");
        phases.unshift(Number(b==="one"));
        node=node[0];
      }
      if(node!=="hit")throw Error("Invalid search result");
      let start=0,period=1;
      for(const [k,p] of primes.entries()){
        while(start%p!==phases[k])start+=period;
        period*=p;
      }
      start=start||period;
      if(!pairs.every(([a,b])=>primes.some(p=>(start+a)%p===0&&(start+b)%p===0)))
        throw Error("Failed pair check");
      return {pairs,start,steps,phases};
    }
    return {run};
  }

  function primeReserve(data){
    const src=data.primeReserve;
    const [node,empty,yes,no]=["node","empty","yes","no"].map(k=>parse(src[k]));
    function run(i,ban){
      if(!Number.isInteger(i)||!src.examples[i])throw RangeError("Invalid reserve example");
      const {labels,parents,numbers}=src.examples[i];
      const k=labels.indexOf(ban),marker=j=>"prime"+j;
      if(k<0)throw RangeError("Invalid forbidden prime");
      const children=labels.map(()=>empty),stats={};
      for(let j=labels.length-1;j>0;j--){
        const p=parents[j-1];
        children[p]=[[[[node,j===k?yes:no],marker(j)],children[j]],children[p]];
      }
      let t=normalizeWithin([[[children[0],marker(0)],no],"end"],100000,stats);
      const assignments=[];
      while(Array.isArray(t)){
        const j=assignments.length+1;
        const next=labels.findIndex((_,x)=>marker(x)===t[0]);
        if(next<0||next===k||j>=labels.length||(next!==j&&next!==parents[j-1]))
          throw Error("Bad rerouting");
        assignments.push({number:numbers[j-1],old:labels[j],now:labels[next]});
        t=t[1];
      }
      const changed=assignments.filter(a=>a.old!==a.now);
      if(t!=="end"||assignments.length!==numbers.length||changed.length>2||
        new Set(assignments.map(a=>a.now)).size!==numbers.length||
        assignments.some(a=>a.number%a.now!==0))throw Error("Invalid prime allocation");
      return {assignments,changed,steps:stats.steps};
    }
    return {run};
  }

  function divisorMoves(data){
    const src=data.divisorMoves;
    const [step,end,zero,one,succ]=["step","end","zero","one","succ"].map(k=>parse(src[k]));
    const numeral=n=>n===0?zero:n===1?one:[succ,numeral(n-1)];
    function run(i,reverse){
      if(!Number.isInteger(i)||!src.examples[i]||typeof reverse!=="boolean")
        throw RangeError("Invalid divisor move");
      const ex=src.examples[i],p=ex.p,m=Math.floor(Math.log2(p))+1,cap=2**m-1;
      const x=reverse?ex.y:ex.x,y=reverse?ex.x:ex.y;
      const value=row=>row.reduceRight((v,d)=>p*v+d,0);
      if(x.length!==y.length||value(x)!==value(y)||cap>2*p-2||
        [...x,...y].some(d=>!Number.isInteger(d)||d<0||d>cap))throw Error("Unsafe carry range");
      const body=x.reduceRight((g,d,j)=>[[[step,numeral(d)],numeral(y[j])],g],end);
      const trail=[[body,zero],zero],a={},b={};
      let t=normalizeWithin([[[[trail,"down"],"stay"],"up"],"end"],200000,a);
      const directions=[];
      while(Array.isArray(t)){directions.push(t[0]);t=t[1];}
      if(t!=="end"||directions.length!==x.length)throw Error("Bad trace");
      t=normalizeWithin([[[[[[trail,succ],one],succ],zero],"f"],"x"],200000,b);
      let distance=0;
      while(Array.isArray(t)&&t[0]==="f"){distance++;t=t[1];}
      if(t!=="x"||distance>x.length-1)throw Error("Bad distance");
      const rows=[[...x]],moves=[],pending=directions.slice();
      for(let k=0;k<distance;k++){
        const row=rows[k].slice();
        let j=row.findIndex((v,h)=>v!==y[h]);
        if(j<0)throw Error("Extra move");
        const up=row[j]>y[j];
        while(row[j+1]===(up?cap:0))j++;
        if(j+1>=row.length||pending[j]!==(up?"up":"down"))throw Error("Wrong boundary");
        pending[j]="stay";
        row[j]+=up?-p:p;
        row[j+1]+=up?1:-1;
        if(row.some(v=>v<0||v>cap)||value(row)!==value(x))throw Error("Invalid transfer");
        rows.push(row);moves.push(j);
      }
      if(rows[distance].some((d,j)=>d!==y[j])||pending.some(d=>d!=="stay"))
        throw Error("Missed target");
      const cards=rows.map(row=>row.flatMap((d,j)=>Array.from({length:m},(_,k)=>
        d&(1<<k)?2**k*p**j:0).filter(Boolean)));
      return {n:2**(m-1)*p**(x.length-1),p,total:value(x),distance,directions,moves,rows,cards,
              steps:a.steps+b.steps};
    }
    return {run};
  }

  function divisorGaps(data){
    const src=data.divisorGaps,cache=new Map();
    const [gap,cons,nil,one,succ,read]=["gap","cons","nil","one","succ","read"].map(k=>parse(src[k]));
    function numeral(d){
      let t=one;
      for(let i=1;i<d;i++)t=[succ,t];
      return t;
    }
    function value(t){
      let n=0;
      while(Array.isArray(t)&&t[0]==="f"){n++;t=t[1];}
      if(t!=="x")throw Error("Invalid gap endpoint");
      return n;
    }
    function run(i,span){
      if(!Number.isInteger(i)||!src.examples[i]||!Number.isSafeInteger(span)||span<1)
        throw RangeError("Invalid gap example");
      const {n,row}=src.examples[i];
      if(!cache.has(i)){
        const list=row.reduceRight((tail,d)=>[[cons,numeral(d)],tail],nil),stats={};
        const out=normalizeWithin([[gap,list],[[[read,"pair"],"f"],"x"]],500000,stats);
        if(out[0][0]!=="pair")throw Error("Missing gap pair");
        const a=value(out[0][1]),b=value(out[1]);
        let sum=0,delta=0;
        for(const d of row){delta=Math.max(delta,d-sum);sum+=d;}
        const prefix=row.filter(d=>d<b);
        if(delta!==b-a||!row.includes(b)||prefix.reduce((x,y)=>x+y,0)!==a)
          throw Error("Incorrect interval");
        cache.set(i,{a,b,prefix,steps:stats.steps});
      }
      const {a,b,prefix,steps}=cache.get(i),extra=[];
      let left=Math.max(0,b-a-span),s=0;
      for(const d of row){
        while(d>s+span){
          const p=Math.min(s+span,left);
          if(p<=0)throw Error("Gap repair stalled");
          extra.push(p);s+=p;left-=p;
        }
        s+=d;
      }
      if(left!==0)throw Error("Unused supplement");
      return {n,a,b,steps,prefix,extra};
    }
    return {run};
  }

  function shortPacks(data){
    const src=data.shortPacks,program=parse(src.program),moves=src.actions.map(parse);
    const labels=Array.from("pqabcd");
    const product=xs=>xs.reduce((x,y)=>x*y,1);
    function run(i,j){
      if(!Number.isInteger(i)||!src.caps[i]||!Number.isInteger(j)||!moves[j])
        throw RangeError("Invalid packing example");
      const cap=src.caps[i],p=src.points[j],stats={};
      const values=[p,src.partners[j],...cap.map(x=>x===p?[53,79,83,61,89,67,71][j]:x)];
      const args=[p,...cap].map(x=>moves[src.points.indexOf(x)]);
      const term=[...args,...labels,"two","one"].reduce((a,b)=>[a,b],program);
      let t=normalizeWithin(term,20000,stats);
      const picked=[];
      while(Array.isArray(t)){picked.unshift(values[labels.indexOf(t[1])]);t=t[0];}
      if(!["one","two"].includes(t)||picked.length!==6||new Set(picked).size!==6||
         picked.includes(undefined)||(t==="two")===cap.includes(p))
        throw Error("Bad SK packing");
      const groups=t==="two"?[picked.slice(0,3),picked.slice(3)]:[picked.slice(0,2)];
      const products=groups.map(product);
      if(products.some(v=>v%24!==1))throw Error("Bad product");
      return {values,groups,products,steps:stats.steps};
    }
    return {run};
  }

  function divisorMedian(data, inputs, reverse) {
    const op=parse(data.divisorMedian);
    let value=1;
    const rows=[2,3,5].map(p=>{
      const votes=inputs.map(x=>(x%p===0)!==reverse);
      const out=normalizeList(apply(op,...votes.map(x=>x?"K":["S","K"]),"T","F"));
      if(out!=="T" && out!=="F") throw Error("Expected a Boolean selector");
      if((out==="T")!==reverse) value*=p;
      return p+"   "+votes.map(x=>x?"T":"F").join("  ")+"  →  "+out;
    });
    return {value,rows};
  }

  function fourStateTools(data) {
    const {numeral,I}=numbers(data), off=["K",I];
    const terms=Object.fromEntries(Object.entries(data.fourStates).map(([k,t])=>[k,parse(t)]));
    const cons=parse(data.partitions.cons), nil=parse(data.partitions.nil);
    const reader=apply(parse(data.divisorLamps.read),"lit","dark","end");
    const bit=x=>x==="1"?"K":off;
    return (flags,row,word)=>{
      if(!/^[01]{2}$/.test(flags)||!/^1(?:[01]*1)?$/.test(row)||!/^[ab12]*$/.test(word))
        throw Error("Invalid split state");
      const xs=[...row].reduceRight((t,x)=>apply(cons,bit(x),t),nil);
      let state=apply(terms.state,bit(flags[0]),bit(flags[1]),xs);
      for(const op of word) {
        const step=op==="a"||op==="b"?terms[op]:apply(terms.insert,numeral(Number(op)));
        state=apply(step,state);
      }
      let out=normalizeList(apply(reader,apply(state,terms.view))), bits="";
      while(out!=="end"){
        const [x,tail]=out;
        if(x!=="lit"&&x!=="dark") throw Error("Invalid split readout");
        bits+=x==="lit"?"1":"0";
        out=tail;
      }
      return {flags:bits.slice(0,2),row:bits.slice(2)};
    };
  }

  function splitSwitchTools(data) {
    const {numeral}=numbers(data), {read}=partitionTools(data);
    const {flip,at,block,unit}=Object.fromEntries(Object.entries(data.splitSwitch).map(([k,t])=>[k,parse(t)]));
    const counts=t=>Array.from({length:5},(_,j)=>read(normalizeList(apply(at,numeral(j),t,"f","x"))));
    const edit=(t,d,c)=>apply(flip,numeral(d),numeral(c),t);
    return mode=>{
      if(mode==="undo"){
        const start=apply(block,numeral(1),apply(block,numeral(1),unit));
        const once=edit(start,2,1);
        return [start,once,edit(once,2,1)].map(counts);
      }
      const c=Number(mode);
      if(c!==2&&c!==3)throw Error("Invalid switch step");
      return [[1,c],[c,1]].map(([a,b])=>counts(edit(edit(unit,1,a),1,b)));
    };
  }

  function splitResidueTools(data) {
    const {numeral}=numbers(data), {read}=partitionTools(data);
    const src=data.splitResidues;
    const {at,block,unit}=Object.fromEntries(Object.entries(src.terms).map(([k,t])=>[k,parse(t)]));
    return index=>{
      const {pair,m,same}=src.cases[index];
      const total=pair[0].reduce((a,b)=>a+b,0);
      const rows=pair.map(shape=>{
        const stream=shape.reduce((s,d)=>apply(block,numeral(d),s),unit);
        const counts=Array.from({length:total+1},(_,j)=>
          read(normalizeList(apply(at,numeral(j),stream,"f","x"))));
        return {shape,counts,residues:counts.map(x=>x%m)};
      });
      return {m,same,total,rows};
    };
  }

  function splitCounts(data){
    const src=data.splitCounts,programs=src.cases.map(c=>parse(c.program));
    const flags=[parse(src.no),parse(src.yes)];
    function run(i,include){
      if(!Number.isInteger(i)||!programs[i]||typeof include!=="boolean")
        throw RangeError("Invalid split count");
      const {m,blocks,width,properWidth}=src.cases[i];
      const stats={},n=blocks.reduce((x,y)=>x*y),end=1<<(blocks.length-1);
      let k=0,t=normalizeWithin([[[programs[i],flags[+include]],"f"],"x"],200000,stats);
      while(Array.isArray(t)&&t[0]==="f"){k++;t=t[1];}
      const hits=[];
      for(let mask=include?0:1;mask<end;mask++){
        const a=blocks.reduce((v,x,j)=>mask&(1<<j)?v*x:v,1),b=n/a;
        if((a+b)%m===0)hits.push(a+" + "+b+" = "+(a+b));
      }
      if(t!=="x"||hits.length!==k)throw Error("Invalid SK split count");
      return {k,hits,steps:stats.steps,total:include?end:end-1,m,n,
              dimension:include?width:properWidth};
    }
    return {run};
  }

  function splitSums(data){
    const src=data.splitSums,cons=parse(src.cons),nil=parse(src.empty);
    function run(i,m){
      const t=src.tests.find(x=>x.m===m),blocks=src.cases[i];
      if(!Number.isInteger(i)||!blocks||!t)throw RangeError("Invalid split example");
      const actions=t.actions.map(parse),stats={};
      const cards=blocks.reduceRight((tail,a)=>[[cons,actions[a%m]],tail],nil);
      const v=normalizeWithin([[[parse(t.test),cards],"yes"],"no"],50000,stats);
      const n=blocks.reduce((x,y)=>x*y),last=(1<<(blocks.length-1))-1;
      const gcd=(x,y)=>y?gcd(y,x%y):x;
      let all=0,single=0,chosen=0;
      const probes=[];
      for(let mask=1;mask<=last;mask++){
        const a=blocks.reduce((x,y,j)=>mask&(1<<j)?x*y:x,1),b=n/a;
        all=gcd(all,a+b);
        if(mask===last||!(mask&(mask-1)))single=gcd(single,a+b);
        if(src.basis[i].includes(mask)){
          probes.push(a+" + "+b+" = "+(a+b));
          chosen=gcd(chosen,a+b);
        }
      }
      if(chosen!==all||v!==(all%m===0?"yes":"no"))throw Error("Inconsistent split sums");
      return {all,single,probes,last,steps:stats.steps,answer:v};
    }
    return {run};
  }

  function fourSplits(data){
    const src=data.fourSplits,op=parse(src.change),reader=parse(src.reader);
    const seeds=src.seeds.map(parse),bases=src.templates.map(parse),qs=src.questions.map(parse);
    function run(mode,mask){
      if(!Number.isInteger(mode)||!bases[mode]||!Number.isInteger(mask)||!seeds[mask])
        throw RangeError("Invalid split repair");
      const cards=[[op,seeds[mask]],bases[mode]];
      let steps=0;
      const totals=qs.map(q=>{
        const stats={};
        let n=0,t=normalizeWithin([[[[reader,q],cards],"f"],"x"],50000,stats);
        while(Array.isArray(t)&&t[0]==="f"){n++;t=t[1];}
        if(t!=="x")throw Error("Bad overlap");
        steps+=stats.steps;
        return n;
      });
      const records=(mode===0?[1,2,4,8,15]:[3,5,6,9,10,12,15]).map(x=>x^mask);
      const tests=[0,1,2,4,8,3,5,9,6,10,12];
      tests.forEach((q,i)=>{
        const h=i===0?4:i<5?2:1;
        const bit=Number((q&mask)===q);
        const expected=mode===0?h+bit:2*h-bit;
        if(totals[i]!==expected||records.filter(x=>(x&q)===q).length!==expected)
          throw Error("Incorrect repair");
      });
      return {totals,records,steps};
    }
    return {run};
  }

  function splitOverlaps(data){
    const src=data.splitOverlaps,reader=parse(src.reader),lists=src.lists.map(parse);
    const queries=src.queries.map(({term})=>parse(term));
    function read(i,j){
      if(!Number.isInteger(i)||!Number.isInteger(j)||!lists[i]||!queries[j])
        throw RangeError("Unknown split query");
      const stats={};
      let t=normalizeWithin([[[[reader,queries[j]],lists[i]],"f"],"x"],50000,stats),n=0;
      while(Array.isArray(t)&&t[0]==="f"){n++;t=t[1];}
      if(t!=="x")throw Error("Invalid SK overlap");
      return {n,steps:stats.steps};
    }
    function run(i,reveal){
      let steps=0;
      const counts=[];
      for(let j=0;j<6;j++){
        const out=read(i,j);
        counts.push(out.n);
        steps+=out.steps;
      }
      const [a,b,c,ab,ac,bc]=counts,size=src.words[i].length;
      const lo=Math.max(0,ab+ac-a,ab+bc-b,ac+bc-c);
      const hi=Math.min(ab,ac,bc,size-a-b-c+ab+ac+bc);
      if(lo>hi)throw Error("Inconsistent data");
      let triple=lo===hi?lo:null;
      if(reveal&&lo<hi){
        const out=read(i,6);
        steps+=out.steps;
        triple=out.n;
        if(triple<lo||triple>hi)throw Error("Inconsistent triple");
      }
      const t=triple;
      const bins=t===null?null:[size-a-b-c+ab+ac+bc-t,c-ac-bc+t,b-ab-bc+t,bc-t,
                                a-ab-ac+t,ac-t,ab-t,t];
      return {counts,lo,hi,triple,bins,steps};
    }
    return {read,run};
  }

  function unitaryLamps(data){
    const src=data.unitaryLamps,find=parse(src.find),pairs=parse(src.choices);
    const labels=src.labels.map(parse),names=src.values.map(n=>"u"+n);
    const none=names.reduce(t=>["K",t],"none");
    function run(mode,z){
      const index=src.values.indexOf(z);
      if(index<0||!Number.isInteger(mode)||mode<0||mode>=src.modes.length)
        throw RangeError("Unknown coprime test");
      const {records,axes,probes}=src.modes[mode],stats={};
      const term=[parse(probes),labels[0],labels[index],pairs,none,...names].reduce((f,x)=>[f,x],find);
      const result=normalizeWithin(term,100000,stats);
      if(result!=="none"&&!names.includes(result))throw Error("Unexpected substitute");
      const proxy=src.pairs.find(([a])=>"u"+a===result);
      const rows=src.values.map((a,i)=>{
        const bits=records.map(({t,bits})=>{
          const value=a*t+1;
          let off=0;
          for(let d=2;d*d<=value;d++)if(value%(d*d)===0){off=1;break;}
          if(off!==bits[i])throw Error("Lamp mismatch");
          return off;
        });
        return {a,bits};
      });
      return {rows,proxy,axes,records,steps:stats.steps};
    }
    return {run};
  }

  function finiteViews(data){
    const src=data.finiteViews,check=parse(src.check);
    function run(i){
      if(!Number.isInteger(i)||i<0||i>=src.cases.length)throw RangeError("Unknown divisor view");
      const entry=src.cases[i],stats={};
      const v=normalizeWithin([[[check,parse(entry.code)],"yes"],"no"],100000,stats);
      if(v!=="yes"&&v!=="no")throw Error("Unknown divisor verdict");
      return {...entry,ok:v==="yes",steps:stats.steps};
    }
    return {run};
  }

  function lampMatching(data){
    const src=data.lampMatching,match=parse(src.match),cons=parse(src.cons);
    const cols=parse(src.cols),empty=parse(src.empty),pairs=src.pairs.map(parse);
    const codes=new Map(src.codes.map(({c,bits})=>[bits.join(""),c]));
    const addresses=[22,26,44,52];
    function run(mask){
      if(!Number.isInteger(mask)||mask<0||mask>15)throw RangeError("Invalid lamp mask");
      const bits=mask.toString(2).padStart(4,"0"),c=codes.get(bits);
      if(!Number.isInteger(c)||c<1||!(c%2)||!(c%11)||!(c%13))throw Error("Bad lamp code");
      const cells=addresses.map((a,i)=>{
        const value=a*c+1;
        let factor=0;
        for(let d=2;d*d<=value;d++)if(value%(d*d)===0){factor=d;break;}
        if((factor===0)!==(bits[i]==="1"))throw Error("Lamp readback mismatch");
        return {value,factor,on:!factor};
      });
      const rows=[[cons,pairs[mask>>2]],[[cons,pairs[mask&3]],empty]],stats={};
      const answer=normalizeWithin([[[[match,rows],cols],"yes"],"no"],100000,stats);
      if(answer!=="yes"&&answer!=="no")throw Error("Unknown SK matching result");
      return {c,cells,ok:answer==="yes",steps:stats.steps};
    }
    return {run};
  }

  function successorLamps(data){
    const {cases,block}=data.successorLamps,{numeral}=numbers(data),program=parse(block);
    const cache=new Map();
    function cover(index){
      if(!Number.isInteger(index)||!cases[index])throw RangeError("Unknown lamp example");
      if(cache.has(index))return cache.get(index);
      const {p,k,units,dial,witnesses}=cases[index],q=p**k,op=[program,parse(dial)];
      const codes=units.map(numeral);
      const cells=units.map((t,j)=>{
        const hits=[];
        let steps=0;
        units.forEach((a,i)=>{
          const stats={};
          const v=normalizeWithin([[[[op,codes[i]],codes[j]],"hit"],"miss"],100000,stats);
          steps+=stats.steps;
          if(v==="hit")hits.push(i);
          else if(v!=="miss")throw Error("Invalid lamp result");
        });
        if(hits.length!==1)throw Error("Expected one blocking multiplier");
        const i=hits[0],w=witnesses[i];
        if(w%q!==t)throw Error("Witness falls outside its private column");
        return {a:units[i],t,w,steps};
      });
      if(new Set(cells.map(c=>c.a)).size!==units.length)throw Error("Repeated multiplier");
      const result={p,k,q,cells};
      cache.set(index,result);
      return result;
    }
    function trial(index,removed,t){
      const {p,k,cells}=cover(index);
      if(!cells.some(c=>c.a===removed)||!Number.isInteger(t)||t<1||t>2000||t%p===0)
        throw RangeError("Invalid lamp trial");
      const rows=[];
      for(const {a} of cells){
        if(a===removed)continue;
        const value=a*t+1;
        let factor=0;
        for(let d=2;d**k<=value;d++)if(value%(d**k)===0){factor=d;break;}
        rows.push({a,value,factor});
      }
      return rows;
    }
    return {cover,trial};
  }

  function responsePeriod(data){
    const {cases,scale,bound,exact,xor,pair}=data.responsePeriod;
    const flip=parse(xor),pack=parse(pair),dial=parse(data.branchRing.dial);
    const yes="K",no=["K",[["S","K"],"K"]],marks=Array.from("abcdefghi");
    function primes(n){
      const result=[];
      for(let p=2;p<=n;p++)if(n%p===0){
        result.push(p);
        while(n%p===0)n/=p;
      }
      return result;
    }
    function table(xs){
      if(xs.length===1)return xs[0]?yes:no;
      return [[pack,table(xs.filter((_,i)=>i%2===0))],table(xs.filter((_,i)=>i%2))];
    }
    function decode(bits){
      const marked=[];
      for(let i=1;i<=bound;i++){
        let divisors=[i];
        for(const p of primes(i))divisors=divisors.concat(divisors.map(d=>d/p));
        const term=divisors.reduce((t,d)=>[[flip,bits[d-1]?yes:no],t],no);
        const out=normalizeWithin([[term,"odd"],"even"],50000,{});
        if(out==="odd")marked.push(i);
        else if(out!=="even")throw Error("Unknown parity");
      }
      if(!marked.length)return {marked,m:0,base:0,predict:()=>0};
      const m=marked[marked.length-1],ps=primes(m);
      const coords=Array.from({length:1<<ps.length},(_,i)=>
        ps.reduce((d,p,k)=>i&(1<<k)?d/p:d,m));
      const signed=[parse(exact[ps.length]),table(coords.map(d=>bits[d-1]))];
      const g=coords.map((_,i)=>{
        const t=ps.reduce((h,p,k)=>[h,i&(1<<k)?no:yes],signed);
        const val=normalizeWithin(marks.reduce((h,x)=>[h,x],[dial,t]),100000,{});
        const j=marks.indexOf(val);
        if(j<0)throw Error("Invalid dial output");
        return j>4?j-9:j;
      });
      const base=0-g[g.length-1];
      function predict(y){
        const mask=ps.reduce((a,p,i)=>{
          let q=1;
          while(m%(p*q)===0)q*=p;
          return y%q===0?a:a|(1<<i);
        },0);
        return g[mask]+(m%y===0?base:0);
      }
      return {marked,m,base,predict};
    }
    const models=cases.map(c=>decode(c.bits));
    function run(index,y){
      if(!models[index]||!Number.isSafeInteger(y)||y<1)throw RangeError("Invalid period input");
      const {marked,m,base,predict}=models[index];
      return {marked,m,base,value:predict(y)};
    }
    return {run,cases,scale,bound};
  }

  function adaptiveProbe(data){
    const {tree,ask,stop,tags,slots,cases,fixed,depth}=data.adaptiveProbe;
    const node=parse(ask),end=parse(stop),questions=slots.map(parse),answers=tags.map(parse);
    const divisors=questions.map((_,j)=>[2,3,5,7].reduce((x,p,i)=>(j+1)&(1<<i)?x/p:x,210));
    function compile(t){
      if(!t)return end;
      return t[1].reduce((f,child)=>[f,compile(child)],[node,questions[t[0]-1]]);
    }
    const policy=compile(tree),markers=questions.map((_,j)=>"q"+j);
    function run(i){
      const row=cases[i];
      if(!row)throw RangeError("Unknown simulated list");
      // Build [q] q answer1 ... answer14 from the supplied answer table.
      const oracle=row.answers.reduce((h,v)=>[["S",h],["K",answers[v+1]]],[["S","K"],"K"]);
      const stats={};
      let out=normalizeWithin([[[policy,oracle],"ask"],"end"],100000,stats);
      let pool=cases,trace=[];
      while(out!=="end"){
        const [[label,address],rest]=out;
        const q=markers.indexOf(normalizeWithin(markers.reduce((f,x)=>[f,x],address),10000,{}));
        if(label!=="ask"||q<0||trace.length>=depth)throw Error("Invalid SK probe");
        const delta=row.answers[q],before=pool.length;
        const buckets=[-1,0,1,2].map(v=>pool.filter(c=>c.answers[q]===v));
        pool=buckets[delta+1];
        trace.push({divisor:divisors[q],delta,before,left:pool.length,sizes:buckets.map(b=>b.length)});
        out=rest;
      }
      if(pool.length!==1||pool[0]!==row)throw Error("Ambiguous transcript");
      return {trace,xs:row.xs,steps:stats.steps};
    }
    return {run,count:cases.length,depth,fixed:fixed.map(q=>divisors[q-1])};
  }

  function peakProbe(data){
    const {catalog,turn,pair,zero,one}=data.peakProbe;
    const op=parse(turn),pack=parse(pair),bits=[parse(zero),parse(one)];
    const dial=parse(data.branchRing.dial),marks=Array.from("abcdefghi");
    const select=["K",["K",[["S","K"],"K"]]];
    function build(xs){
      if(xs.length===1)return bits[xs[0]];
      return [[pack,build(xs.filter((_,i)=>i%2===0))],build(xs.filter((_,i)=>i%2))];
    }
    function read(t,a){
      for(let i=0;i<3;i++)t=[t,select[(a>>i)&1]];
      const out=normalizeWithin(marks.reduce((h,x)=>[h,x],[dial,t]),100000,{});
      const slot=marks.indexOf(out);
      if(slot<0)throw Error("Unrecognized coefficient");
      return slot>4?slot-9:slot;
    }
    const cache=new Map();
    function cases(m){
      if(!catalog[m])throw RangeError("Unknown LCM");
      if(!cache.has(m))cache.set(m,catalog[m].map(({xs,base,f,delta})=>{
        const forward=[op,build(f)],back=[op,forward];
        const results=delta.map((want,i)=>{
          const v=read(forward,i);
          if(v!==want||read(back,i)!==f[i])throw Error("Probe transform mismatch");
          return v;
        });
        return {xs,base,results};
      }));
      return cache.get(m);
    }
    function check(m,hidden){
      const rows=cases(m),groups=new Map();
      let witness=null;
      for(const row of rows){
        const key=[row.base,...row.results.slice(1,7).filter((_,i)=>!hidden.includes(i+1))].join(",");
        const prev=groups.get(key);
        if(prev&&!witness){
          const a=hidden.find(i=>prev.results[i]!==row.results[i]);
          witness={a,prev,row};
        }
        groups.set(key,row);
      }
      return {total:rows.length,seen:groups.size,witness};
    }
    return {check};
  }

  function branchRing(data){
    const {tags,compose,close,dial}=data.branchRing;
    const join=parse(data.treeStates.graft),chain=parse(compose),seal=parse(close),read=parse(dial);
    const letters=Array.from("ABCDEFG"),marks=Array.from("abcdefghi"),states=tags.map(parse);
    const pairs=[[1,1],[0,-1],[-1,0],[-1,-1],[0,1],[1,0],[0,0]];
    function run(word){
      if(!/^[A-G]{3,9}$/.test(word))throw RangeError("Expected 3 to 9 branch states");
      const steps=Array.from(word,c=>[join,states[letters.indexOf(c)]]);
      const h=steps.reduceRight((tail,f)=>[[chain,f],tail]);
      const stats={};
      const answer=normalizeWithin(marks.reduce((f,c)=>[f,c],[read,[seal,h]]),50000,stats);
      const slot=marks.indexOf(answer),value=slot>4?slot-9:slot;
      const probes=[5,4].map((i,k)=>{
        const tag=normalizeWithin(letters.reduce((f,c)=>[f,c],[h,states[i]]),50000,{});
        return {tag,entry:pairs[letters.indexOf(tag)][k]};
      });
      if(slot<0||value!==-probes[0].entry-probes[1].entry)throw Error("Closure disagrees with its probes");
      return {value,probes,steps:stats.steps};
    }
    return {run};
  }

  function treePairs(data){
    const {programs,fork,test}=data.treePairs,branch=parse(fork),check=parse(test);
    const tip=parse(data.treeStates.tip),graft=parse(data.treeStates.graft);
    const join=(x,y)=>[[graft,x],y];
    const b=join(tip,tip),e=join(b,tip),f=join(tip,e);
    const inputs=[tip,b,join(tip,b),join(tip,f),e,f,join(b,b)];
    const leaves={x:"K",y:["K",[["S","K"],"K"]],".":["K",["K",tip]]};
    function find(mask){
      const layers=[[],[[511,0,0,0,"."],[7,56,448,1,"x"],[73,146,292,2,"y"]]];
      const key=(a,b,c,t)=>(((a*512+b)*512+c)*4+t);
      const seen=new Set(layers[1].map(v=>key(...v)));
      let largest=1;
      for(let n=2;n<=2*largest;n++){
        const next=[];
        for(let i=1;i<n;i++)for(const [a,b,c,s,x] of layers[i])for(const [e,f,d,t,y] of layers[n-i]){
          const u=a&d,v=(a&e)|(b&(d|e)),w=(a&f)|(c&(d|f)),hits=u|v|w;
          if((hits&mask)!==mask)continue;
          const id=key(u,v,w,s|t);
          if(seen.has(id))continue;
          if(hits===mask&&(s|t)===3)return "*"+x+y;
          seen.add(id);
          next.push([u,v,w,s|t,"*"+x+y]);
        }
        if(next.length)largest=n;
        layers.push(next);
      }
      return null;
    }
    function build(code){
      let i=0;
      function compile(){
        const ch=code[i++];
        if(ch!=="*")return [leaves[ch],ch.toUpperCase()];
        const [x,a]=compile(),[y,b]=compile();
        return [[[branch,x],y],"("+a+" "+b+")"];
      }
      return compile();
    }
    function solve(mask){
      if(!Number.isInteger(mask)||mask<0||mask>511)throw RangeError("Expected a nine-cell pattern");
      const code=find(mask);
      if(code!==programs[mask])throw Error("Tree search disagrees with catalog");
      if(!code){
        const collision=[161,266,84].every(d=>{
          const holes=d&~mask;
          return !(holes&(holes-1));
        });
        return {reason:collision?"collision":"cross"};
      }
      const [program,expr]=build(code);
      let peak=0;
      inputs.forEach((x,r)=>inputs.forEach((y,c)=>{
        const stats={};
        const out=normalizeWithin([[[check,[[program,x],y]],"hit"],"miss"],50000,stats);
        const hit=r<6&&c<6&&(mask&(1<<(3*(r%3)+c%3)));
        if(out!==(hit?"hit":"miss"))throw Error("Incorrect branch result");
        peak=Math.max(peak,stats.steps);
      }));
      return {expr,cost:(code.length+1)/2,peak};
    }
    const {guard,codes,plans}=data.treeGuards,pass=parse(guard);
    const tags=inputs.map(t=>normalizeWithin(t,50000,{}));
    function transpose(m){
      let out=0;
      for(let i=0;i<9;i++)if(m&(1<<i))out|=1<<(3*(i%3)+Math.floor(i/3));
      return out;
    }
    function guardPlan(mask,keepY=false){
      if(!Number.isInteger(mask)||mask<0||mask>511)throw RangeError("Expected a nine-cell pattern");
      const plan=plans[keepY?transpose(mask):mask];
      if(!plan)return null;
      const stages=plan.map(m=>[pass,build(codes[m])[0]]);
      for(let i=0;i<7;i++)for(let j=0;j<7;j++){
        const source=keepY?j:i,other=tags[keepY?i:j];
        let out=tags[source];
        for(const stage of stages)out=normalizeWithin([[stage,out],other],50000,{});
        const hit=i<6&&j<6&&(mask&(1<<(3*(i%3)+j%3)));
        if(JSON.stringify(out)!==JSON.stringify(tags[hit?source:6]))throw Error("Incorrect signed state");
      }
      return keepY?plan.map(transpose):plan;
    }
    return {solve,guardPlan};
  }

  function treeCopies(data){
    const {levels}=data.treeCopies,tip=parse(data.treeStates.tip),graft=parse(data.treeStates.graft);
    const labels=Array.from("ABCDEFG"),join=(x,y)=>[[graft,x],y];
    const b=join(tip,tip),e=join(b,tip),f=join(tip,e);
    const inputs=[tip,b,join(tip,b),join(tip,f),e,f,join(b,b)];
    const applyLeft=["S",["K",graft]],id=[["S","K"],"K"];
    function run(key,k){
      if(!/^[A-G]{3}$/.test(key)||!Number.isInteger(k)||k<1||k>4)throw RangeError("Invalid tree target");
      const code=levels[k][key];
      if(!code)return null;
      let i=0;
      function compile(){
        const ch=code[i++];
        if(ch==="?")return [id,"X"];
        if(ch===".")return [["K",tip],"."];
        if(ch!=="*")throw Error("Invalid tree program");
        const [u,a]=compile(),[v,b]=compile();
        return [[["S",[applyLeft,u]],v],"("+a+" "+b+")"];
      }
      const [program,expr]=compile();
      if(i!==code.length||code.split("?").length!==k+1)throw Error("Invalid tree length");
      let steps=0;
      const outputs=inputs.map(t=>{
        const stats={};
        const out=normalizeWithin(labels.reduce((a,x)=>[a,x],[program,t]),50000,stats);
        steps+=stats.steps;
        return out;
      }).join("");
      const flip=x=>x==="G"?"G":labels[(labels.indexOf(x)+3)%6];
      const target=key+(k%2?Array.from(key,flip).join(""):key)+"G";
      if(outputs!==target)throw Error("Tree program does not meet its target");
      return {expr,outputs,steps,k};
    }
    function solve(key,parity){
      if(!["odd","even"].includes(parity))throw RangeError("Invalid tree parity");
      const k=parity==="even"?2:1;
      return run(key,k)||run(key,k+2);
    }
    return {run,solve};
  }

  function treeStates(data){
    const {tip,graft,read}=data.treeStates,start=parse(tip),join=parse(graft),see=parse(read);
    const names=Array.from("ABCDEFG"),markers=["zero","plus","minus"];
    function build(tree){
      return tree.reduce((t,x)=>[[join,t],build(x)],start);
    }
    function run(tree){
      const term=build(tree),s={},v={};
      const tag=normalizeWithin(names.reduce((f,x)=>[f,x],term),50000,s);
      const out=normalizeWithin(markers.reduce((f,x)=>[f,x],[see,term]),50000,v);
      if(!names.includes(tag)||!markers.includes(out))throw Error("Unexpected tree observation");
      return {tag,value:[0,1,-1][markers.indexOf(out)],steps:s.steps+v.steps};
    }
    return {run,graft,read};
  }

  function edgeBound(data){
    const {cases,up,down,home}=data.edgeBound,inputs=[up,down,home].map(parse);
    const labels=["zero","one","two","three","four","negFour","negThree","negTwo","negOne"];
    function run(i){
      if(!Number.isInteger(i)||i<0||i>=cases.length)throw RangeError("Unknown prime graph");
      const {program,edges}=cases[i],bound=2**Math.floor(edges.length/3);
      if(bound>4)throw RangeError("Ambiguous dial");
      const stats={};
      const out=normalizeWithin([...inputs,...labels].reduce((f,x)=>[f,x],parse(program)),50000,stats);
      const pos=labels.indexOf(out),value=pos>4?pos-9:pos;
      if(pos<0||Math.abs(value)>bound)throw Error("Invalid graph coefficient");
      return {value,bound,steps:stats.steps};
    }
    return {run,cases};
  }

  function overlapWeight(data){
    const {leaf,fork,cases}=data.overlapWeight,{numeral}=numbers(data);
    function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
    const lcm=xs=>xs.reduce((a,b)=>a/gcd(a,b)*b,1);
    function run(i){
      if(!Number.isInteger(i)||i<0||i>=cases.length)throw RangeError("Unknown overlap example");
      const {xs,hit}=cases[i],target=lcm(xs),stats={};
      const args=[parse(fork),parse(leaf),parse(hit),"minus","plus","stop"];
      let word=normalizeWithin(args.reduce((f,x)=>[f,x],numeral(xs.length)),50000,stats);
      const groups=[];
      for(let mask=1;mask<2**xs.length;mask++){
        const values=xs.filter((_,j)=>mask&(1<<(xs.length-1-j)));
        if(lcm(values)!==target)continue;
        const sign=word[0]==="plus"?1:word[0]==="minus"?-1:0;
        if(sign!==(values.length%2?1:-1))throw Error("Unexpected overlap sign");
        groups.push({sign,values});
        word=word[1];
      }
      if(word!=="stop")throw Error("Unexpected overlap tail");
      return {groups,target,total:groups.reduce((s,g)=>s+g.sign,0),steps:stats.steps};
    }
    return {run,cases,leaf,fork};
  }

  function mixedMoments(data){
    const {reader}=data.mixedMoments,term=parse(reader);
    const id=[["S","K"],"K"],next=["S",[["S",["K","S"]],"K"]];
    const nat=[["K",id],id,[next,id]],marks=["zero","one","two"];
    const digits=x=>[x%3,Math.floor(x/3)%3,Math.floor(x/9)];
    function run(n,r,t,all=false){
      if(![n,r,t].every((x,i)=>Number.isInteger(x)&&x>=0&&x<(i?27:3))||r%9!==t%9)
        throw RangeError("Expected consistent residues");
      const shown=[n,...digits(r),...digits(t)].map((x,i)=>!all&&[2,4,5].includes(i)?null:x);
      const args=shown.map((v,i)=>v===null?"open"+i:nat[v]);
      const stats={};
      const out=normalizeWithin([...args,...marks].reduce((f,x)=>[f,x],term),20000,stats);
      if(!marks.includes(out))throw Error("Unexpected dial position");
      return {result:marks.indexOf(out),shown,steps:stats.steps};
    }
    return {run,reader};
  }

  function momentGate(data){
    const {check}=data.momentGate,gate=parse(check);
    const id=[["S","K"],"K"],next=["S",[["S",["K","S"]],"K"]];
    const nat=[["K",id],id,[next,id],[next,[next,id]]];
    function run(n,r,t){
      if(![n,r,t].every(x=>Number.isInteger(x)&&x>=0&&x<4))throw RangeError("Expected residues modulo four");
      const stats={};
      const args=[nat[n],nat[r],nat[t],"even","badA","odd","badB"];
      const result=normalizeWithin(args.reduce((f,x)=>[f,x],gate),20000,stats);
      return {result,steps:stats.steps};
    }
    return {run,check};
  }

  function knownDegree(data){
    const {five}=data.knownDegree;
    const check=parse(five),no=["K",[["S","K"],"K"]];
    function run(seen){
      if(!Array.isArray(seen)||seen.length>5||seen.some(x=>x!==7&&x!==8))throw RangeError("Expected up to five neighbour degrees");
      const args=Array.from({length:5},(_,i)=>i<seen.length?(seen[i]===7?"K":no):"hole"+i);
      const stats={};
      const out=normalizeWithin([...args,"four","none"].reduce((f,x)=>[f,x],check),1000,stats);
      let head=out;
      while(Array.isArray(head))head=head[0];
      const result=out==="four"?4:out==="none"?0:null;
      if(result===null&&head!=="hole"+seen.length)throw Error("Unexpected SK observation");
      return {result,steps:stats.steps};
    }
    return {run,five};
  }

  function lostGrid(data){
    const {repair,show}=data.lostGrid;
    const fix=parse(repair),ap=(f,...xs)=>xs.reduce((u,x)=>[u,x],f);
    const read=ap(parse(show),"triple","f","x");
    const id=ap("S","K","K"),next=["S",ap("S",["K","S"],"K")];
    function nat(n){
      let v=id;
      for(let j=1;j<n;j++)v=[next,v];
      return v;
    }
    const input=[120,508,623].map(nat);
    function run(six){
      if(typeof six!=="boolean")throw TypeError("Choose a degree first");
      const stats={};
      const out=normalizeWithin(ap(fix,six?"K":["K",id],...input,read),100000,stats);
      if(out[0][0][0]!=="triple")throw Error("Expected three counts");
      const row=[out[0][0][1],out[0][1],out[1]].map(t=>{
        let n=0;
        while(Array.isArray(t)&&t[0]==="f"){n++;t=t[1];}
        if(t!=="x")throw Error("Expected a numeral");
        return n;
      });
      return {row,steps:stats.steps};
    }
    return {run,repair};
  }

  function rotationPaths(data){
    const {plan,read,zero,one,next}=data.rotationPaths;
    const nat=[parse(zero),parse(one)],memo=new Map();
    for(let i=2;i<=5;i++)nat.push([parse(next),nat[i-1]]);
    function run(n){
      if(memo.has(n))return memo.get(n);
      const params={4:[2,2],8:[2,3],9:[3,2],16:[2,4],25:[5,2]};
      if(!Number.isInteger(n)||!params[n])throw RangeError("Unsupported ring");
      const [p,e]=params[n],stats={};
      let v=normalizeWithin([[[[[parse(read),"cell"],"f"],"x"],"end"],[[parse(plan),nat[p]],nat[e]]],200000,stats);
      const order=[];
      while(v!=="end"){
        if(!Array.isArray(v)||v[0][0]!=="cell")throw Error("Expected a cell");
        let x=v[0][1],j=0;
        while(Array.isArray(x)&&x[0]==="f"){x=x[1];j++;}
        if(x!=="x"||j>=n)throw Error("Invalid position");
        order.push(j);
        v=v[1];
      }
      if(order.length!==n||new Set(order).size!==n)throw Error("Invalid order");
      const result={order,p,e,steps:stats.steps};
      memo.set(n,result);
      return result;
    }
    return {run,plan};
  }

  function primeSymmetry(data){
    const {shift,picks}=data.primeSymmetry;
    const move=parse(shift),choices=picks.map(x=>parse(x)),names=[..."abcdefghi"];
    function run(i,n){
      if(!Number.isInteger(i)||!choices[i]||!Number.isInteger(n)||n<0||n>7)throw RangeError("Unknown rotation");
      let term=choices[i];
      for(let j=0;j<n;j++)term=[move,term];
      const stats={};
      const out=normalizeWithin(names.reduce((f,x)=>[f,x],term),20000,stats);
      const index=names.indexOf(out);
      if(index<0)throw Error("Expected a prime selector");
      return {index,steps:stats.steps};
    }
    return {run,shift,picks};
  }

  function chainTickets(data){
    const info=data.chainTickets;
    const [label,one,next,zero,cons]=["label","one","next","zero","cons"].map(k=>parse(info[k]));
    const nat=[zero,one],ap=(f,...xs)=>xs.reduce((a,b)=>[a,b],f);
    for(let i=2;i<=6;i++)nat.push([next,nat[i-1]]);
    function run(h,index){
      if(![1,2,3].includes(h))throw RangeError("Unknown grid size");
      const b=2*h,size=[0,2,24,720][h],pool=Array.from({length:b},(_,i)=>i+1);
      if(!Number.isInteger(index)||index<1||index>size)throw RangeError("Unknown order");
      const order=[];
      let block=size,k=index-1;
      while(pool.length){
        block/=pool.length;
        order.push(pool.splice(Math.floor(k/block),1)[0]);
        k%=block;
      }
      order.splice(h,0,0);
      const word=order.reduceRight((u,t)=>ap(cons,nat[t],u),zero);
      const program=ap(label,word,nat[h]);
      const rows=Array.from({length:2*b+1},()=>[]);
      let steps=0;
      for(let x=0;x<2;x++)for(let y=0;y<=b;y++)for(let z=0;z<=b;z++){
        const stats={};
        let v=normalizeWithin(ap(program,x?zero:"K",nat[y],nat[z],"f","x"),50000,stats);
        let r=0;
        while(Array.isArray(v)&&v[0]==="f"){r++;v=v[1];}
        if(v!=="x"||r>b)throw Error("Invalid ticket");
        rows[r?2*r-1+x:0].push(2**x*3**y*5**z);
        steps+=stats.steps;
      }
      rows.forEach(c=>c.sort((a,b)=>a-b));
      return {size,order,rows,steps,n:2*15**b};
    }
    return {run,label:info.label};
  }

  function mirrorChains(data){
    const info=data.mirrorChains;
    const [rank,yes,no,one,next]=["rank","yes","no","one","next"].map(k=>parse(info[k]));
    const nat=[no,one],memo=new Map();
    for(let i=2;i<=6;i++)nat.push([next,nat[i-1]]);
    function run(h){
      if(![1,2,3].includes(h))throw RangeError("Unknown grid size");
      if(memo.has(h))return memo.get(h);
      const rows=[],groups=new Map();
      for(let x=0;x<=1;x++)for(let y=0;y<=2*h;y++)for(let z=0;z<=2*h;z++){
        const record={};
        let out=normalizeWithin([nat[h],x?no:yes,nat[y],nat[z],"f","u"].reduce((t,v)=>[t,v],rank),50000,record);
        let r=0;
        while(Array.isArray(out)&&out[0]==="f"){r++;out=out[1];}
        if(out!=="u"||r>2*h)throw Error("Invalid chain rank");
        const key=x?-r:r;
        const row={d:2**x*3**y*5**z,level:x+y+z,key,steps:record.steps};
        if(!groups.has(key))groups.set(key,[]);
        groups.get(key).push(row);
        rows.push(row);
      }
      for(const chain of groups.values())chain.sort((a,b)=>a.level-b.level);
      const result={n:2*15**(2*h),rows:rows.sort((a,b)=>a.d-b.d),groups};
      memo.set(h,result);
      return result;
    }
    return {run,rank:info.rank};
  }

  function seamCounts(data){
    const info=data.seamCounts;
    const [mirror,cons,read,one,next,zero]=["mirror","cons","read","one","next","zero"].map(k=>parse(info[k]));
    const ap=(f,...args)=>args.reduce((u,v)=>[u,v],f);
    const numbers=[zero,one];
    function nat(n){
      while(numbers.length<=n)numbers.push([next,numbers[numbers.length-1]]);
      return numbers[n];
    }
    function run(i){
      if(!Number.isInteger(i)||!info.cases[i])throw RangeError("Unknown overlap");
      const item=info.cases[i],stats={};
      const word=item.row.reduceRight((u,n)=>ap(cons,nat(n),u),zero);
      let out=normalizeWithin(ap(mirror,word,ap(read,"cell","f","x"),"end"),500000,stats);
      const counts=[];
      while(out!=="end"){
        const [[tag,value],rest]=out;
        let t=value,n=0;
        while(Array.isArray(t)&&t[0]==="f"){n++;t=t[1];}
        if(tag!=="cell"||t!=="x")throw Error("Invalid count");
        counts.push(n);
        out=rest;
      }
      return {...item,counts,cost:stats.steps};
    }
    return {run,cases:info.cases,mirror:info.mirror};
  }

  function thinPalettes(data){
    const info=data.thinPalettes;
    const [extend,cell,show,inc,cons,next,one,zero]=
      ["extend","cell","show","inc","cons","next","one","zero"].map(k=>parse(info[k]));
    const ap=(f,...args)=>args.reduce((u,v)=>[u,v],f);
    const numbers=[zero,one];
    function nat(n){
      while(numbers.length<=n)numbers.push([next,numbers[numbers.length-1]]);
      return numbers[n];
    }
    const programs=info.sides.map(({rows,tail})=>{
      let r=["K",zero];
      for(const row of [...rows].reverse()){
        const xs=row.reduceRight((u,p)=>ap(cons,nat(p),u),zero);
        r=ap(cell,xs,r);
      }
      for(const p of tail)r=ap(extend,nat(p),r);
      return r;
    });
    function run(n){
      if(!Number.isInteger(n)||n<37||n>2000)throw RangeError("Target outside the demo");
      return programs.map(program=>{
        const stats={},cards=[];
        let out=normalizeWithin(ap(program,ap(nat(n-37),inc,"K"),ap(show,"emit","f","x"),"end"),500000,stats);
        while(out!=="end"){
          const [[tag,word],rest]=out;
          let t=word,p=0;
          while(Array.isArray(t)&&t[0]==="f"){p++;t=t[1];}
          if(tag!=="emit"||t!=="x")throw Error("Invalid list of primes");
          cards.push(p);
          out=rest;
        }
        return {cards,steps:stats.steps};
      });
    }
    return {run,sides:info.sides,extend:info.extend};
  }

  function twoPalettes(data){
    const {primes,targets,tests,both,comb}=data.twoPalettes;
    const [print,id,next,zero]=["show","one","next","zero"].map(key=>parse(data.primeCoins[key]));
    const ap=(f,...args)=>args.reduce((u,v)=>[u,v],f);
    const clauses=tests.map(t=>parse(t)),op=parse(both),join=parse(comb);
    let n=id;
    for(let i=1;i<primes.length-1;i++)n=[next,n];
    function run(mask){
      if(!Number.isInteger(mask)||mask<1||mask>=1<<targets.length)throw RangeError("Choose targets");
      const pred=clauses.filter((t,i)=>mask>>i&1).reduce((a,b)=>ap(join,a,b));
      const stats={};
      let out=normalizeWithin(ap(op,ap(print,"yes","no"),"end",n,[pred,"K"],[pred,zero],id,"fail"),1000000,stats);
      if(out==="fail")return {steps:stats.steps,split:null};
      const split=[[2],[]];
      for(const p of primes.slice(1)){
        const [tag,tail]=out;
        if(tag!=="yes"&&tag!=="no")throw Error("Bad color");
        split[tag==="yes"?0:1].push(p);
        out=tail;
      }
      if(out!=="end")throw Error("Unexpected suffix");
      return {steps:stats.steps,split};
    }
    return {run,targets,both};
  }

  function uniqueSums(data){
    const {cases,pair,cons,scan,show,zero,one,next}=data.uniqueSums;
    const [make,put,op,read,empty,id,succ]=[pair,cons,scan,show,zero,one,next].map(x=>parse(x));
    const ap=(f,...args)=>args.reduce((u,v)=>[u,v],f);
    function nat(n){
      if(!n)return empty;
      let t=id;
      for(let i=1;i<n;i++)t=[succ,t];
      return t;
    }
    function decode(t){
      let n=0;
      while(Array.isArray(t)&&t[0]==="f"){n++;t=t[1];}
      if(t!=="x")throw Error("Invalid Church numeral");
      return n;
    }
    function run(k,i,add){
      if(!Number.isInteger(k)||!cases[k-1]||typeof add!=="boolean"||(add&&k!==8))
        throw RangeError("Invalid prime set");
      const [length,a,d,zs]=cases[k-1];
      if(!Number.isInteger(i)||i<0||i>=length)throw RangeError("Invalid position");
      const xs=add?[...zs,3].sort((x,y)=>x-y):zs;
      const primes=xs.map(x=>a+d*x),target=2*(a+d*i);
      const ns=xs.map(x=>nat(x-zs[0]));
      let word=empty;
      for(let j=0;j<ns.length;j++)for(let h=j;h<ns.length;h++)
        word=ap(put,ap(make,ns[j],ns[h]),word);
      const record={};
      const out=normalizeWithin(ap(op,word,nat(2*(i-zs[0])),"absent",
        ap(read,"unique","f","x"),"many"),100000,record);
      let pair=[];
      if(Array.isArray(out)){
        const [[tag,u],v]=out;
        if(tag!=="unique")throw Error("Invalid sum witness");
        pair=[u,v].map(x=>a+d*(decode(x)+zs[0]));
      }else if(out!=="many"&&out!=="absent")throw Error("Unknown sum verdict");
      return {length,primes,target,pair,kind:pair.length?"unique":out,steps:record.steps};
    }
    return {run,scan,cases};
  }

  function primeCoins(data){
    const {cases,find,show,one,next,zero}=data.primeCoins;
    const [op,print,id,succ,empty]=[find,show,one,next,zero].map(x=>parse(x));
    const ap=(f,...args)=>args.reduce((u,v)=>[u,v],f);
    function nat(n){
      if(!n)return empty;
      let t=id;
      for(let i=1;i<n;i++)t=[succ,t];
      return t;
    }
    const {prune,blocks}=data.primePrune;
    const guided=parse(prune);
    function run(index,budget,useProbe=false){
      if(!Number.isInteger(index)||!cases[index]||!Number.isInteger(budget)||budget<0||budget>4)
        throw RangeError("Invalid coin search");
      const {p,f,core,slots,targets,pred}=cases[index],record={};
      const term=ap(useProbe?guided:op,ap(print,"yes","no"),"end",nat(slots.length),parse(pred),nat(budget),id,"fail");
      let out=normalizeWithin(term,2000000,record);
      const steps=record.steps;
      if(out==="fail")return {p,f,core,slots,targets,steps,extra:null};
      const extra=[];
      for(const q of slots){
        if(!Array.isArray(out)||!["yes","no"].includes(out[0]))throw Error("Invalid choice");
        if(out[0]==="yes")extra.push(q);
        out=out[1];
      }
      if(out!=="end"||extra.length>budget)throw Error("Invalid coin list");
      const coins=[...core,...extra].sort((a,b)=>a-b),bags=[[]];
      for(let n=1;n<=f+p;n++){
        const q=coins.find(x=>x<=n&&bags[n-x]);
        if(q)bags[n]=[q,...bags[n-q]];
      }
      if(bags[f])throw Error("Lost gap");
      for(let n=f+1;n<=f+p;n++)if(!bags[n])throw Error("Missing total");
      return {p,f,core,slots,targets,steps,extra,bags};
    }
    function proof(){
      const {slots,core,pred}=cases.find(c=>c.p===29);
      const rows=blocks.map(({target,omit})=>{
        const switches=slots.map((q,i)=>omit.includes(i)?empty:"K");
        if(normalizeWithin(ap(parse(pred),...switches,"ok","bad"),50000,{})!=="bad")
          throw Error("Invalid negative query");
        const coins=core.concat(slots.filter((q,i)=>!omit.includes(i)));
        const sums=new Set([0]);
        for(let i=1;i<=target;i++)if(coins.some(q=>sums.has(i-q)))sums.add(i);
        if(sums.has(target))throw Error("Reachable target");
        return {target,missing:omit.map(i=>slots[i])};
      });
      const triples=[];
      for(let i=0;i<slots.length;i++)for(let j=i+1;j<slots.length;j++)
        for(let k=j+1;k<slots.length;k++)triples.push([slots[i],slots[j],slots[k]]);
      return {rows,triples};
    }
    return {run,find,prune,proof};
  }

  function threeReciprocals(data){
    const {build,read,one,next,zero}=data.threeReciprocals;
    const [op,show,id,succ,empty]=[build,read,one,next,zero].map(x=>parse(x));
    const ap=(f,...args)=>args.reduce((u,v)=>[u,v],f);
    const limit=m=>4*m*m-6*m+1;
    function width(m){
      if(!Number.isInteger(m)||m<4||m>12)throw RangeError("Choose a band");
      let j=0;
      while(true){
        const b=m+j+1;
        if(Math.max(4*b-1,2*b*b-5*b+1)>limit(m-1)||4*(j+1)*j>=8*m-2)return j;
        j++;
      }
    }
    function nat(n){
      if(!n)return empty;
      let t=id;
      for(let i=1;i<n;i++)t=[succ,t];
      return t;
    }
    function decode(t){
      let n=0;
      while(Array.isArray(t)&&t[0]==="f"){n++;t=t[1];}
      if(t!=="x")throw Error("Invalid Church number");
      return n;
    }
    function run(m,j){
      if(!Number.isInteger(j)||j<0||j>width(m))throw RangeError("Choose an offset");
      const a=m-1-j,b=m+j,record={};
      const term=ap(op,nat(a-1),nat(b-1),ap(show,"f","x","pair"));
      const [[label,d],w]=normalizeWithin(term,25000,record);
      if(label!=="pair")throw Error("Invalid pair");
      const p=decode(d),x=decode(w);
      let divisor=2;
      while(divisor*divisor<=p&&p%divisor)divisor++;
      return {a,b,p,x,y:a*p,z:b*p,prime:divisor*divisor>p,steps:record.steps};
    }
    return {run,width,limit,build};
  }

  function sieveCutoff(data){
    const {rows,block,cons,empty}=data.sieveCutoff;
    const [judge,put,no]=[block,cons,empty].map(x=>parse(x));
    const ap=(op,...args)=>args.reduce((u,v)=>[u,v],op);
    const flag=b=>b?"K":no;
    const word=bits=>bits.reduceRight((w,b)=>ap(put,flag(b),w),no);
    function run(e,t,choice,moving){
      const row=rows.find(x=>x.e===e&&x.t===t);
      if(!row||!["fixed","moving","short"].includes(choice)||typeof moving!=="boolean")
        throw RangeError("Invalid event probe");
      const {p,fixed,before,now}=row;
      const xs=choice==="short"?fixed.slice(0,-1):row[choice];
      const hit=list=>word(list.map(x=>xs.some(y=>y%p===x)));
      const record={};
      const term=ap(judge,flag(before),flag(now),flag(!moving),hit(fixed),hit(row.moving),"yes","no");
      const result=normalizeWithin(term,5000,record);
      if(result!=="yes"&&result!=="no")throw Error("Invalid event result");
      return {p,xs,holes:moving?row.moving:fixed,before,now,blocked:result==="yes",steps:record.steps};
    }
    return {run,block};
  }

  function sieveLimit(data){
    const raw=data.sieveLimit;
    const [succ,one,e,f,add,mul]=["next","one","e","f","add","mul"].map(k=>parse(raw[k]));
    const primes=[2,3,5,7,11,13,17,19];
    const ops=[e,f,[[mul,e],e],[[mul,e],f],[[add,e],f]];
    function run(depth,index){
      if(!Number.isInteger(depth)||depth<1||depth>primes.length||
         !Number.isInteger(index)||index<0||index>=ops.length)throw RangeError("Invalid prime query");
      let steps=0,period=1;
      const rows=primes.slice(0,depth).map(p=>{
        let n=one;
        for(let j=1;j<p;j++)n=[succ,n];
        const record={};
        let t=normalizeWithin([[[ops[index],n],"f"],"x"],2000,record),value=0;
        while(Array.isArray(t)&&t[0]==="f"){value++;t=t[1];}
        if(t!=="x")throw Error("Invalid Church numeral");
        steps+=record.steps;
        period*=p;
        return {p,value};
      });
      const d=period/2;
      const witness=[d,d+1,d*d,d*(d+1),2*d+1][index]%period;
      return {rows,witness,period,d,steps};
    }
    return {run,raw};
  }

  function tupleExtensions(data){
    const {cases,cell,row,cons,empty,next,identity,search,report}=data.tupleExtensions;
    const [tag,pair,put,no,succ,id,solve,show]=[cell,row,cons,empty,next,identity,search,report].map(x=>parse(x));
    const ap=(op,...args)=>args.reduce((t,x)=>[t,x],op);
    const word=items=>items.reduceRight((r,x)=>ap(put,x,r),no);
    function nat(n){
      if(!n)return no;
      let t=id;
      for(let i=1;i<n;i++)t=[succ,t];
      return t;
    }
    function read(t){
      let n=0;
      while(Array.isArray(t)&&t[0]==="f"){n++;t=t[1];}
      if(t!=="x")throw Error("Invalid Church number");
      return n;
    }
    const mods=(xs,p)=>new Set(xs.map(x=>x%p));
    function run(index,reverse){
      if(!Number.isInteger(index)||index<0||index>=cases.length||typeof reverse!=="boolean")
        throw RangeError("Choose two admissible patterns");
      const {a,b,ps}=cases[index][Number(reverse)];
      const rows=ps.map(p=>{
        const left=mods(a,p),right=mods(b,p);
        const cells=Array.from({length:p},(_,i)=>ap(tag,nat(i),left.has(i)?"K":no,right.has(i)?"K":no));
        return ap(pair,nat(p),word(cells));
      });
      const term=ap(solve,word(rows),nat(ps[ps.length-1]+1),ap(show,"f","x","out","cell","end"));
      const record={};
      const [[[head,c],prime],ls]=normalizeWithin(term,3000000,record);
      const p=read(prime),count=read(c),holes=[];
      let rest=ls;
      while(rest!=="end"){
        const [[label,i],tail]=rest;
        if(label!=="cell")throw Error("Invalid residue");
        holes.unshift(read(i));
        rest=tail;
      }
      if(head!=="out"||!ps.includes(p)||holes.length!==count||!count)
        throw Error("Invalid separation");
      const eligible=ps.filter(q=>a.some(x=>!mods(b,q).has(x%q)));
      if(Math.min(...eligible.map(q=>q-mods(a,q).size))!==count)throw Error("Shorter witness");
      const others=[2,3,5,7,11,13].filter(q=>q<=b.length+count&&q!==p);
      const stride=others.reduce((x,y)=>x*y,1),end=Math.max(...a,...b);
      const first=b[0]+(Math.floor((end-b[0])/stride)+1)*stride;
      const pool=Array.from({length:p},(_,i)=>first+i*stride);
      const added=pool.filter(x=>holes.includes(x%p));
      if(added.length!==count||mods([...a,...added],p).size!==p||
         [p,...others].some(q=>mods([...b,...added],q).size===q))throw Error("Separation did not replay");
      return {a,b,p,count,holes,added,steps:record.steps};
    }
    return {run,search,mods};
  }

  function nestedTuples(data){
    const {cases,ds,fork,one,bad,identity}=data.nestedTuples;
    const choose=parse(fork),leaf=["K",parse(one)],stop=["K",parse(bad)],id=parse(identity);
    function run(index,slack){
      if(!Number.isInteger(index)||index<0||index>=cases.length||![0,2,4].includes(slack))
        throw RangeError("Choose a tuple and an allowance");
      const xs=cases[index].xs;
      function build(i,j){
        if(xs[j]-xs[i]>ds[j-i+1]+slack)return stop;
        return i===j?leaf:[["S",[["S",id],build(i,j-1)]],build(i+1,j)];
      }
      const input=[choose,"keepLeft","keepRight","end","ok","fail"].reduce((x,y)=>[x,y],build(0,xs.length-1));
      const record={},out=normalizeWithin(input,2000000,record);
      const result={xs,steps:record.steps,order:null};
      if(out==="fail")return result;
      if(out[0]!=="ok")throw Error("Unexpected tuple decision");
      let path=out[1],i=0,j=xs.length-1;
      const removed=[];
      while(path!=="end"){
        if(i>=j||!["keepLeft","keepRight"].includes(path[0]))throw Error("Invalid deletion");
        removed.push(path[0]==="keepLeft"?xs[j--]:xs[i++]);
        path=path[1];
      }
      if(i!==j)throw Error("Incomplete order");
      result.order=[xs[i],...removed.reverse()];
      result.excess=result.order.map((v,t,a)=>{
        const seen=a.slice(0,t+1);
        return Math.max(...seen)-Math.min(...seen)-ds[t+1];
      });
      if(Math.max(...result.excess)>slack)throw Error("Order exceeded the allowance");
      return result;
    }
    return {run,fork,cases};
  }

  function sieveStates(data){
    const {cases,cons,zero}=data.sieveStates;
    const cell=parse(cons),nil=parse(zero),ops=cases.map(c=>c.orders.map(o=>parse(o.op)));
    function run(id,n,low){
      if(!Number.isInteger(id)||id<0||id>=cases.length||!Number.isInteger(n)||n<0||n>65535||
          typeof low!=="boolean")throw RangeError("Choose a sieve and a 16-bit input");
      const {offsets,orders,phases}=cases[id],side=Number(low);
      const {rows,final,op}=orders[side],binary=n.toString(2);
      const bits=low?[...binary].reverse().join(""):binary;
      let xs=nil;
      for(let i=bits.length-1;i>=0;i--)xs=[[cell,bits[i]==="0"?"K":nil],xs];
      const record={};
      const tag=normalizeWithin([[[ops[id][side],xs],"yes"],"no"],20000,record);
      const trace=[0];
      for(const bit of bits)trace.push(rows[trace[trace.length-1]][Number(bit)]);
      const values=offsets.map(t=>n+t);
      const pass=values.every(m=>m%2!==0&&m%7!==0);
      if(tag!==(pass?"yes":"no")||final[trace[trace.length-1]]!==pass)
        throw Error("Sieve did not replay");
      return {bits,trace,pass,values,steps:record.steps,phases,op,counts:orders.map(o=>o.rows.length)};
    }
    return {run,cases};
  }

  function primeLinks(data){
    const {rows,link,digits,cons,empty}=data.primeLinks;
    const op=parse(link),bits=digits.map(t=>parse(t)),cell=parse(cons),nil=parse(empty);
    function test(p,q){
      if(![p,q].every(n=>Number.isSafeInteger(n)&&n>=0&&n<=2**36))throw RangeError("Invalid endpoint");
      let u=p,v=q,w=nil;
      while(u||v){
        w=[[cell,bits[2*(u%2)+v%2]],w];
        u=Math.floor(u/2);
        v=Math.floor(v/2);
      }
      const record={};
      const tag=normalizeWithin([[[op,w],"yes"],"no"],20000,record);
      if(tag!==(7*q<8*p?"yes":"no"))throw Error("Overlap failed to replay");
      return {ok:tag==="yes",steps:record.steps};
    }
    function run(k,next){
      if(!Number.isInteger(k)||k<1||k>rows.length||typeof next!=="boolean")throw RangeError("Choose a rank");
      const r=rows[k-1],i=Number(next);
      const p=r[i],q=r[i+k],threshold=r[k];
      return {p,q,threshold,previous:r.slice(i,i+k),...test(p,q)};
    }
    return {run,test,link};
  }

  function dualGoals(data){
    const {numeral,I,B:numbersB,N:next}=numbers(data),{solver,report,cases}=data.dualGoals;
    const solve=parse(solver),show=parse(report),systems=cases.map(item=>parse(item.system));
    const apply=(t,...args)=>args.reduce((f,x)=>[f,x],t);
    const observe=tag=>apply(show,tag,"cell","end","f","x");
    function nat(n){
      if(n<16)return numeral(n);
      const twice=apply(numbersB,numeral(2),nat(Math.floor(n/2)));
      return n%2?[next,twice]:twice;
    }
    function decode(t){
      let n=0;
      while(Array.isArray(t)&&t[0]==="f"){n++;t=t[1];}
      if(t!=="x")throw Error("Invalid numeral");
      return n;
    }
    function run(k,extra){
      if(!Number.isInteger(k)||k<0||k>420||typeof extra!=="boolean")throw RangeError("Choose a goal");
      const goal=[-420,0,0,0,0,360,1260,112,k],id=Number(extra);
      // Abstract the query tuple [h] h a1 ... ar, with each ai closed.
      let query=I;
      for(const a of [...goal,...goal.map(x=>-x)])query=[["S",query],["K",nat(Math.max(a,0))]];
      const record={};
      const [kind,out]=normalizeWithin(apply(solve,systems[id],query,observe("proof"),observe("point")),5000000,record);
      let rest=out;
      const pairs=[];
      while(rest!=="end"){
        const [[[cell,x],y],tail]=rest;
        if(cell!=="cell")throw Error("Invalid pair");
        pairs.push([decode(x),decode(y)]);
        rest=tail;
      }
      const {rows}=cases[id];
      if(kind==="proof"){
        if(pairs.length!==rows.length||pairs.some(([a,b])=>b===0||a%b))throw Error("Expected integral weights for this goal");
        const weights=pairs.map(([a,b])=>a/b);
        if(!goal.every((g,j)=>rows.reduce((v,r,i)=>v+weights[i]*r[j],0)===g))
          throw Error("Proof did not replay");
        return {kind,weights,steps:record.steps};
      }
      const point=pairs.map(([a,b])=>a-b);
      const dot=r=>r.reduce((s,v,i)=>s+v*point[i],0);
      if(kind!=="point"||point.length!==goal.length||rows.some(r=>dot(r)<0)||dot(goal)>=0)
        throw Error("Counterexample did not replay");
      return {kind,point,deficit:-dot(goal),steps:record.steps};
    }
    return {run,solver};
  }

  function linearCheck(data){
    const {numeral}=numbers(data),code=data.linearCheck;
    const [solve,view,check,pack]=[code.solve,code.view,code.check,code.pack].map(parse);
    function test(kind){
      if(!["correct","typo","reverse","short"].includes(kind))throw RangeError("Select a proof");
      const cols=parse(code[kind==="short"?"correct":kind]);
      const weights=[pack,numeral(kind==="short"?390:420)];
      const result=readClock([[[[check,cols],weights],numeral(1)],numeral(0)]);
      return result;
    }
    function search(h){
      if(!Number.isInteger(h)||h<1||h>14)throw RangeError("Select a budget");
      const cost={},show=[[[view,"tag"],"f"],"x"];
      const out=normalizeWithin([[[solve,numeral(h)],show],"skip"],5000000,cost);
      if(out==="skip")return {values:[],steps:cost.steps};
      const [[[[tag,a],b],c],d]=out;
      if(tag!=="tag")throw Error("Unexpected result");
      const values=[a,b,c,d].map(t=>{
        let n=0;
        while(Array.isArray(t)&&t[0]==="f"){n++;t=t[1];}
        if(t!=="x")throw Error("Expected a numeral");
        return n;
      });
      return {values,steps:cost.steps};
    }
    return {code,test,search};
  }

  function primeCover(data){
    const {numeral}=numbers(data),{code,cases}=data.primeCover;
    const [plan,put,item,cons]=[code.plan,code.put,code.item,code.cons].map(parse);
    function run(d){
      const family=cases.find(x=>x.d===d);
      if(!family)throw RangeError("Choose a family");
      const {gaps,start,total}=family;
      function score(chosen){
        const cut=new Set(chosen);
        if(cut.size!==chosen.length||chosen.some(b=>!gaps.some(g=>g[0]===b)))throw RangeError("Unknown or repeated gap");
        const scale=BigInt(d*(d-1));
        let den=77n*BigInt(start),num=den-90n*scale;
        for(const [b,w] of gaps)if(cut.has(b)){
          const q=77n*BigInt(b)*BigInt(b+w);
          num=num*q+den*scale*BigInt(77*w-13*b);
          den*=q;
        }
        const gcd=(a,b)=>b?gcd(b,a%b):a;
        const g=gcd(num<0n?-num:num,den);
        return {fraction:String(num/g)+"/"+String(den/g),value:Number(num/g)/Number(den/g),positive:num>0n};
      }
      function solve(){
        let xs=numeral(0);
        for(const [b,w] of gaps.slice().reverse())xs=[[cons,[[item,numeral(b)],numeral(w)]],xs];
        const result={},observe=[[[put,"tag"],"f"],"x"];
        let out=normalizeWithin([[[plan,xs],observe],"nil"],4000000,result);
        const selected=[];
        function decode(t){
          let n=0;
          while(Array.isArray(t)&&t[0]==="f"){n++;t=t[1];}
          if(t!=="x")throw Error("Malformed numeral");
          return n;
        }
        while(out!=="nil"){
          const [[[tag,left],width],rest]=out;
          const b=decode(left),w=decode(width);
          if(tag!=="tag"||!gaps.some(g=>g[0]===b&&g[1]===w))throw Error("Unexpected gap");
          selected.push(b);
          out=rest;
        }
        if(selected.join()!==gaps.filter(([b,w])=>77*w>13*b).map(g=>g[0]).join())
          throw Error("SK gap selection mismatch");
        return {selected,steps:result.steps};
      }
      return {gaps,total,score,solve};
    }
    return {run,code};
  }

  function primeFilter(data){
    const {numeral}=numbers(data),filters=data.primeFilter;
    function run(z,d){
      const filter=filters.find(x=>x.z===z);
      if(!filter||![6,7].includes(d))throw RangeError("Choose a filter and interval");
      const {c,edge}=filter;
      const bit=j=>j-Math.floor(j/2)-Math.floor(j/3)-Math.floor(j/c)+Math.floor(j/z);
      const h=Array.from({length:z},(_,i)=>i+1).find(i=>!bit(i));
      const rows=[],edges=[];
      for(let j=d-1;j<d+70&&edges.length<3;j++){
        const left=bit(Math.floor(j/(d-1))),right=bit(Math.floor(j/d));
        const hit=left>right;
        if(j>=d&&hit===(edges.length%2===0))edges.push(j);
        rows.push({j,left,right,hit});
      }
      if(edges.length!==3)throw Error("Insufficient rows");
      const [a,b,e]=edges;
      const den=(h-1)*a*b*e,num=den-d*(d-1)*(h*b*(e+a)-(h-1)*a*e);
      const gcd=(x,y)=>y?gcd(y,x%y):x;
      const g=gcd(Math.abs(num),den);
      function replay(){
        const op=[[parse(edge),numeral(d)],numeral(70)];
        return edges.map((expected,t)=>{
          const {value,steps}=readClock([op,numeral(t)]);
          if(value!==expected)throw Error("Boundary mismatch");
          return steps;
        });
      }
      return {rows,edges,edge,margin:num/g+"/"+(den/g),positive:num>0,replay};
    }
    return {run};
  }

  function intervalCarries(data){
    const {numeral}=numbers(data),terms=data.intervalCarries;
    const limit=parse(terms.limit),open=parse(terms.open);
    const read=(op,...xs)=>readClock(xs.reduce((t,x)=>[t,numeral(x)],op));
    function run(d){
      if(!Number.isInteger(d)||d<2||d>6)throw RangeError("Choose a family");
      const {value:first,steps}=read(limit,d,24);
      if(!first)throw Error("No uncovered row in the search budget");
      function at(j){
        if(!Number.isInteger(j)||j<2||j>first)throw RangeError("Choose a row");
        const a=Math.floor(j/d),r=j%d;
        const scales=[2,3].filter(m=>j%m<=a%m);
        const decision=read(open,d,j,1,0).value;
        if(decision!==Number(r!==0&&!scales.length)||decision!==Number(j===first))
          throw Error("Unexpected carry decision");
        return {j,a,r,scales,decision};
      }
      return {first,steps,at};
    }
    return {run,terms};
  }

  function clockChains(data){
    const {numeral}=numbers(data), {drop,cases}=data.clockChains;
    const op=parse(drop);
    function run(id,i,j){
      if(!Number.isInteger(id)||!cases[id])throw RangeError("Choose a chain");
      const {p,es}=cases[id];
      if(!Number.isInteger(i)||!Number.isInteger(j)||i<0||j>es.length||j-i<2)
        throw RangeError("Choose at least two consecutive stages");
      const m=p-i,k=p-j;
      const stages=es.slice(i,j).map((e,r)=>[[op,numeral(m-r)],numeral(e)]);
      const counts=Array.from({length:m+1},(_,n)=>{
        let y=n;
        for(let r=i;r<j;r++)y=Math.floor(((p-r-1)*y+es[r])/(p-r));
        return y;
      });
      const errors=counts.map((y,n)=>m*y-k*n);
      const lo=Math.max(...errors),hi=Math.min(...errors)+m-1;
      function at(n){
        if(!Number.isInteger(n)||n<0||n>m)throw RangeError("Choose a step");
        const result=readClock(stages.reduce((t,f)=>[f,t],numeral(n)));
        if(result.value!==counts[n])throw Error("Chain replay failed");
        return result;
      }
      return {m,k,counts,lo,hi,at};
    }
    return {cases,drop,run};
  }

  function primeClocks(data){
    const {numeral}=numbers(data), terms=data.primeClocks;
    const [rate,count,chain,compile]=[terms.rate,terms.count,terms.chain,terms.compile].map(parse);
    const apply=(f,...xs)=>xs.reduce((a,b)=>[a,b],f);
    const cases=[[13,5,2],[11,5,2],[17,7,3],[19,7,2],[31,13,3],[101,37,2]];
    function run(id){
      if(!Number.isInteger(id)||!cases[id])throw RangeError("Choose a clock");
      const [p,d,b]=cases[id],args=[p,d,b].map(x=>numeral(x));
      const total=readClock(apply(count,...args)).value;
      const nested=apply(chain,...args),single=apply(rate,numeral(b),numeral(p),numeral(b-1));
      const chosen=apply(compile,...args);
      const table=Array.from({length:p+1},(_,n)=>{
        const first=Math.floor(d*n/p);
        return {first,two:Math.floor((b*first+b-1)/d),one:Math.floor((b*n+b-1)/p)};
      });
      const mismatch=table.findIndex(x=>x.two!==x.one);
      if((total>0)!==(mismatch===-1))throw Error("Unexpected fusion result");
      function at(n){
        if(!Number.isInteger(n)||n<0||n>p)throw RangeError("Choose a tick");
        const x=numeral(n),two=readClock([nested,x]),one=readClock([single,x]),result=readClock([chosen,x]);
        if(two.value!==table[n].two||one.value!==table[n].one||result.value!==two.value)
          throw Error("Clock replay failed");
        return {two,one,result};
      }
      return {p,d,b,total,table,mismatch,at};
    }
    return {cases,terms,run};
  }

  function adaptiveCarries(data){
    const {numeral}=numbers(data), terms=data.adaptiveCarries;
    const [node,query,oracle]=[terms.node,terms.query,terms.oracle].map(parse);
    const apply=(f,...xs)=>xs.reduce((a,b)=>[a,b],f);
    const cache=new Map();
    function read(t){
      let value=normalizeWithin(apply(t,"f","x"),2000000,{}),count=0;
      while(Array.isArray(value)&&value[0]==="f"){count++;value=value[1];}
      if(value!=="x")throw Error("Expected a numeral");
      return count;
    }
    function run(p,n){
      if(![2,3,5].includes(p)||!Number.isInteger(n)||n<0||n>=p**3)
        throw RangeError("Choose a three-digit start");
      const digits=x=>[Math.floor(x/(p*p)),Math.floor(x/p)%p,x%p].map(y=>numeral(y));
      const ask=k=>apply(query,...digits(k));
      function compile(tree){
        if(typeof tree==="number")return ["K",numeral(Math.max(0,tree))];
        return apply(node,ask(tree[0]),...tree[1].map(compile));
      }
      const f=apply(oracle,numeral(p),...digits(n));
      let tree=terms.trees[p];
      if(!cache.has(p))cache.set(p,compile(tree));
      const result=read([cache.get(p),f]);
      if(result!==n)throw Error("Adaptive SK replay failed");
      // Independently reconstruct the visible path and the sizes of its branches.
      let pool=Array.from({length:p**3},(_,i)=>i);
      const steps=[];
      while(Array.isArray(tree)){
        const [k,children]=tree,r=read([ask(k),f]),bins=[[],[],[],[]];
        for(const x of pool){
          const c=[p,p*p,p**3].reduce((s,q)=>s+Number(x%q+k%q>=q),0);
          bins[c].push(x);
        }
        pool=bins[r];
        if(!pool.includes(n))throw Error("Unexpected carry count");
        steps.push({k,r,sizes:bins.map(xs=>xs.length),next:children.map(c=>Array.isArray(c)?c[0]:null)});
        tree=children[r];
      }
      if(tree!==result||pool.length!==1)throw Error("Path does not identify the start");
      return {result,steps};
    }
    return {run,terms};
  }

  function carryQueries(data){
    const {numeral}=numbers(data), t=data.carryQueries;
    const [decode,probe,cons]=[t.decode,t.probe,t.cons].map(parse);
    const apply=(f,...xs)=>xs.reduce((a,b)=>[a,b],f);
    function read(term){
      let value=normalizeWithin(apply(term,"f","x"),2000000,{}),count=0;
      while(Array.isArray(value)&&value[0]==="f"){count++;value=value[1];}
      if(value!=="x")throw Error("Expected a numeral");
      return count;
    }
    function run(p,h,n){
      if(![2,3,5].includes(p)||!Number.isInteger(h)||h<0||h>p||
          !Number.isInteger(n)||n<0||n>=p*p)throw RangeError("Choose a valid two-digit example");
      const lengths=Array.from({length:p},(_,i)=>(p-1)*(i+1)+Number(i>=h));
      const queries=lengths.map(k=>apply(probe,...[p,Math.floor(n/p),n%p,Math.floor(k/p),k%p].map(x=>numeral(x))));
      const word=queries.reduceRight((w,q)=>apply(cons,q,w),numeral(0));
      const result=read(apply(decode,numeral(p),numeral(h),word));
      if(result!==n)throw Error("Carry decoder mismatch");
      const raw=queries.map(read), adjusted=raw.slice();
      if(h===0)adjusted[0]++;
      const u=adjusted.findIndex(x=>x!==1), v=adjusted.slice().reverse().findIndex(x=>x!==1);
      return {lengths,raw,adjusted,u,v,result};
    }
    return {run,terms:t};
  }

  function phaseWindows(data){
    const {numeral}=numbers(data), t=data.phaseWindows;
    const [win,mark,cons]=[t.window,t.mark,t.cons].map(parse);
    const apply=(f,...xs)=>xs.reduce((a,b)=>[a,b],f);
    const word=xs=>xs.reduceRight((w,x)=>apply(cons,numeral(x),w),numeral(0));
    const cache=new Map();
    function run(id){
      if(!Number.isInteger(id)||!t.cases[id])throw RangeError("Choose a sieve");
      if(cache.has(id))return cache.get(id);
      const {r,p,j,ds,pair,heads,arcs,length}=t.cases[id], period=r*p;
      const threshold=apply(win,numeral(r),numeral(j),word(ds),numeral(p));
      let value=normalizeWithin(apply(threshold,"f","x"),2000000,{}),k=0;
      while(Array.isArray(value)&&value[0]==="f"){k++;value=value[1];}
      if(value!=="x"||k!==length)throw Error("Window length failed verification");
      const factors=[];
      let rem=period;
      for(let q=2;q<=rem;q++)if(rem%q===0){factors.push(q);rem/=q;}
      const test=[mark,word(factors)];
      function check(n){
        const answer=normalizeWithin(apply(test,numeral(n),"yes","no"),2000000,{});
        if(answer!=="yes"&&answer!=="no")throw Error("Expected a sieve answer");
        return answer==="yes";
      }
      const lines=pair.map(x=>Array.from({length:k},(_,i)=>factors.every(q=>(x+i)%q!==0)));
      const low=Math.max(2*r,p*(j-1));
      function inspect(width){
        if(!Number.isInteger(width)||width<low||width>k)throw RangeError("Choose a window length");
        const count=period-arcs.reduce((s,d)=>s+Math.max(0,p*j-width-d),0);
        const last=pair.map(x=>check(x+width-1));
        if(!last.every((b,i)=>b===lines[i][width-1]))throw Error("Sieve cell mismatch");
        return {count,last};
      }
      const view={r,p,j,k,period,factors,pair,lines,heads,low,inspect};
      cache.set(id,view);
      return view;
    }
    return {run,cases:t.cases,win:t.window,mark:t.mark};
  }

  function primeSteps(data){
    const {numeral}=numbers(data), t=data.primeSteps;
    const [logic,cell,cons]=[t.logic,t.cell,t.cons].map(parse);
    const apply=(f,...xs)=>xs.reduce((a,b)=>[a,b],f);
    const ns=Array.from({length:Math.max(...t.primes)+1},(_,i)=>numeral(i));
    const bool=v=>v?"K":ns[0], cache=new Map();
    function run(id){
      if(!Number.isInteger(id)||id<0||id>=256)throw RangeError("Choose eight outputs");
      if(cache.has(id))return cache.get(id);
      const n=t.starts[id],d=t.step;
      if(n<=Math.floor(Math.sqrt(t.end))||n+7*d>t.end)throw RangeError("Outside trial range");
      const word=t.primes.reduceRight((w,r)=>
        apply(cons,apply(cell,ns[r],ns[n%r],ns[d%r]),w),ns[0]);
      const gate=[logic,word];
      const rows=Array.from({length:8},(_,i)=>{
        const a=i>>2,b=(i>>1)%2,c=i%2,record={};
        const term=apply(gate,bool(a),bool(b),bool(c),"yes","no");
        const reply=normalizeWithin(term,3000000,record);
        if(reply!=="yes"&&reply!=="no")throw Error("Expected a truth value");
        const yes=reply==="yes";
        if(yes!==Boolean(id&(128>>i)))throw Error("Prime progression failed");
        return {a,b,c,sum:n+d*i,yes,steps:record.steps};
      });
      const result={n,d,rows};
      cache.set(id,result);
      return result;
    }
    return {run,logic:t.logic};
  }

  function primeTables(data){
    const {numeral}=numbers(data), t=data.primeTables, logic=parse(t.logic);
    const names=["False","AND","A and not B","A","B and not A","B","XOR","OR",
      "NOR","Equal","Not B","B implies A","Not A","A implies B","NAND","True"];
    const cache=new Map();
    function run(id){
      if(!Number.isInteger(id)||id<0||id>=16)throw RangeError("Choose a four-place table");
      if(cache.has(id))return cache.get(id);
      const n=t.starts[id], gate=[logic,numeral(n)], bool=v=>v?"K":numeral(0);
      const rows=t.offsets.map((x,i)=>{
        const a=i>>1,b=i%2, record={};
        const term=[[[[gate,bool(a)],bool(b)],"yes"],"no"];
        const answer=normalizeWithin(term,3000000,record);
        if(answer!=="yes"&&answer!=="no")throw Error("Expected a truth value");
        const yes=answer==="yes";
        if(yes!==Boolean(id&(8>>i)))throw Error("The synthesized table failed");
        return {a,b,x,sum:n+x,yes,steps:record.steps};
      });
      const result={n,rows,name:names[id]};
      cache.set(id,result);
      return result;
    }
    return {run,logic:t.logic};
  }

  function goldbachWords(data){
    const {numeral}=numbers(data), t=data.goldbachWords;
    const local=parse(t.local), cons=parse(t.cons);
    const apply=(f,...args)=>args.reduce((x,y)=>[x,y],f);
    const word=xs=>xs.reduceRight((z,p)=>apply(cons,numeral(p),z),numeral(0));
    function solve(ps){
      if(!Array.isArray(ps)||ps.length!==5||!ps.every(p=>[3,5,7].includes(p)))
        throw RangeError("Choose five labels from 3, 5 and 7");
      const record={}, term=apply(local,numeral(3),word(ps),word([0,1,2]),word([9,10,11]),"f","x");
      const value=normalizeWithin(term,2000000,record);
      const ok=Array.isArray(value)&&value[0]==="f"&&value[1]==="x";
      if(!ok&&value!=="x")throw Error("Expected a Boolean numeral");
      const grid=[0,1,2].map(d=>[0,1,2].map(a=>ps.findIndex((p,i)=>(a+i*d-p)%3===0)));
      const example=t.examples[ps.join("")];
      if(ok!==Boolean(example)||ok!==grid.some(row=>row.includes(-1)))
        throw Error("The local decision and the witness table disagree");
      return {grid,example,ok,steps:record.steps};
    }
    return {solve,local:t.local};
  }

  function sumProbes(data){
    const {numeral}=numbers(data), t=data.sumProbes;
    const [ask,jump,find,cost]=[t.ask,t.jump,t.find,t.cost].map(parse);
    const apply=(p,...args)=>args.reduce((x,y)=>[x,y],p);
    function run(id,x,mode){
      const setup=t.cases[id];
      if(!Number.isInteger(id)||!setup)throw RangeError("Unknown precision");
      const {p,k,first}=setup, size=p**k;
      if(!Number.isInteger(x)||x<1||x>size)throw RangeError("Choose a positive input");
      if(![0,1,2].includes(mode))throw RangeError("Choose a schedule");
      const query=apply(ask,numeral(p),numeral(k),numeral(x));
      function read(term){
        let w=normalizeWithin(apply(term,"f","x"),2000000,{}),n=0;
        while(Array.isArray(w)&&w[0]==="f"){n++;w=w[1];}
        if(w!=="x")throw Error("Expected a numeral");
        return n;
      }
      const costs=[1,2,k].map(r=>read(apply(cost,numeral(p),numeral(k),numeral(r))));
      const log=[];
      let possible=Array.from({length:size},(_,i)=>i);
      function batch(q){
        const replies=q.map(z=>read([query,numeral(z)]));
        possible=possible.filter(w=>q.every((z,i)=>{
          const s=replies[i];
          return s===0?z===w:(w-z)%s===0&&(w-z)%(s*p)!==0;
        }));
        log.push({q,replies,remaining:possible.length});
      }
      if(mode===0)batch(possible.slice(0,costs[0]));
      if(mode===1){
        batch(first);
        if(possible.length>1){
          const width=size/p;
          batch(possible.filter(z=>possible.includes(z+width)));
        }
      }
      if(mode===2){
        let z=0;
        for(let i=0;i<costs[2]&&possible.length>1;i++){
          batch([z]);
          z=read(apply(jump,query,numeral(z)));
        }
      }
      if(possible.length!==1)throw Error("Incomplete identification");
      const w=possible[0];
      if(mode===2&&read(apply(find,numeral(p),numeral(k),query))!==w)throw Error("SK replay mismatch");
      return {p,k,size,w,log,costs};
    }
    return {run,cases:t.cases,find:t.find,cost:t.cost};
  }

  function wideSplits(data){
    const {numeral}=numbers(data), t=data.wideSplits;
    const [range,sum,branch,base,raise,emit]=[t.range,t.sum,t.branch,t.base,t.raise,t.emit].map(parse);
    const apply=(p,...args)=>args.reduce((x,y)=>[x,y],p);
    function count(x){
      let n=0;
      while(Array.isArray(x)&&x[0]==="f"){x=x[1];n++;}
      if(x!=="x") throw Error("Expected a count");
      return n;
    }
    function run(m,j){
      if(!Number.isInteger(m)||m<4||m>10)throw RangeError("Choose 4 through 10 pairs");
      if(!Number.isInteger(j)||(j!==0&&(j<2||j>m+1)))throw RangeError("Invalid index");
      function read(p){return normalizeWithin(p,2000000,{});}
      const n=numeral(m), b=[raise,numeral(j)], cells=[];
      let xs=read(apply(range,n,apply(emit,"tag","f","x"),"end"));
      while(xs!=="end"){
        if(xs[0][0]!=="tag")throw Error("Bad index list");
        const i=count(xs[0][1]), a=apply(base,numeral(i)), y=apply(b,numeral(i));
        cells.push([i,count(read(apply(a,"f","x"))),count(read(apply(y,"f","x")))]);
        xs=xs[1];
      }
      const total=g=>count(read(apply(sum,n,g,"f","x")));
      const mark={}, head=normalizeWithin(apply(branch,n,base,b,"left","right"),2000000,mark);
      if(head!=="left"&&head!=="right")throw Error("Unexpected branch");
      return {cells,a:total(base),b:total(b),head,steps:mark.steps};
    }
    return {run,branch:t.branch};
  }

  function splitSearch(data){
    const {numeral}=numbers(data), {filter,examples,five}=data.splitSearch;
    const term=parse(filter);
    function decide(args){
      const t=[...args.map(n=>numeral(n)),"yes","no"].reduce((x,y)=>[x,y],term);
      const mark={}, answer=normalizeWithin(t,2000000,mark);
      if(answer!=="yes"&&answer!=="no")throw Error("Expected a split decision");
      return {args,ok:answer==="yes",steps:mark.steps};
    }
    function sums(){
      const tests=five.map(([eq,args])=>{
        const [q]=eq.slice(-1);
        const expr=eq.slice(0,-1).map((c,i)=>!c?"":(c<0?" − ":i?" + ":"")+
          (Math.abs(c)>1?Math.abs(c):"")+"ABCDE"[i]).join("");
        return {expr,q,...decide(args)};
      });
      return {tests,height:4};
    }
    function run(m){
      const entry=examples.find(x=>x.m===m);
      if(!entry)throw RangeError("Choose a chain length from 2 through 4");
      const labels=["X",...Array.from({length:m-1},(_,i)=>"A"+(i+1)),
                    "Y",...Array.from({length:m-1},(_,i)=>"B"+(i+1)),"T"];
      const tests=entry.questions.map(([i,j,q,args])=>({
        x:labels[i],y:labels[j],expr:labels[i]+" − "+labels[j],q,...decide(args)
      }));
      return {tests,height:entry.height};
    }
    return {run,sums,filter};
  }

  function deepCuts(data){
    const {numeral}=numbers(data), t=data.deepCuts;
    const [proof,round,emit]=[t.proof,t.round,t.emit].map(parse);
    const apply=(p,...args)=>args.reduce((x,y)=>[x,y],p);
    function count(x){
      let n=0;
      while(Array.isArray(x)&&x[0]==="f"){x=x[1];n++;}
      if(x!=="x")throw Error("Expected a count");
      return n;
    }
    function run(m){
      if(!Number.isInteger(m)||m<1||m>4)throw RangeError("Choose depth 1 through 4");
      let steps=0;
      function read(p){
        const info={}, x=normalizeWithin(p,2000000,info);
        steps+=info.steps;
        return x;
      }
      let term=read(apply(proof,numeral(m),apply(emit,"tag","f","x"),"end"));
      const weights=[];
      while(term!=="end"){
        if(!Array.isArray(term)||term[0][0]!=="tag")throw Error("Expected a proof step");
        weights.unshift(count(term[0][1]));
        term=term[1];
      }
      const mix=(w,a,b)=>count(read(apply(round,numeral(w),numeral(a),numeral(b),"f","x")));
      const L=weights.length, layers=[[L,2*L]];
      for(const w of weights){
        const [a,b]=layers.at(-1);
        layers.push([mix(w,a,b),mix(w,b,a)]);
      }
      return {weights,layers,steps};
    }
    return {run};
  }

  function strictMeans(data) {
    const {numeral}=numbers(data), t=data.strictMeans;
    const [pack,read,trap,raise,limit]=[t.pack3,t.read3,t.trap,t.raiseAll,t.limit].map(parse);
    const apply=(p,...args)=>args.reduce((x,y)=>[x,y],p);
    function count(x){
      let n=0;
      while(Array.isArray(x)&&x[0]==="f"){x=x[1];n++;}
      if(x!=="x")throw Error("Invalid count");
      return n;
    }
    function run(i){
      if(!Number.isInteger(i)||i<0||i>=t.nets.length)throw RangeError("Unknown system");
      let steps=0;
      const net=parse(t.nets[i]);
      function observe(p){
        const info={}, result=normalizeWithin(p,2000000,info);
        steps+=info.steps;
        return result;
      }
      function vector(state,bits){
        const [a,b]=bits?["yes","no"]:["f","x"];
        const [[[tag,x],y],z]=observe(apply(read,state,a,b,"row"));
        if(tag!=="row")throw Error("Expected a triple");
        return [x,y,z].map(item=>{
          if(!bits)return count(item);
          if(item!=="yes"&&item!=="no")throw Error("Invalid membership");
          return +(item==="yes");
        });
      }
      const bound=count(observe(apply(limit,numeral(2),numeral(3),"f","x")));
      const mask=vector(apply(trap,numeral(3),net),true), history=[];
      if(!mask.some(Boolean)){
        const tick=apply(raise,numeral(2),net);
        let w=[0,0,0];
        for(;;){
          history.push(w);
          const v=vector(apply(tick,apply(pack,...w.map(numeral))),false);
          if(v.every((x,j)=>x===w[j]))break;
          if(v.some((x,j)=>x<w[j]||x>bound))throw Error("Outside the proved bounds");
          w=v;
        }
      }
      return {history,mask,steps,bound};
    }
    return {run};
  }

  function proofWords(data) {
    const tags=["walk","forest","cell","end","f","x"];
    function decodeWord(t) {
      const out=[];
      while(t!=="end") {
        if(!Array.isArray(t)||t[0][0]!=="cell") throw Error("Expected a proof letter");
        let i=t[0][1], n=0;
        while(Array.isArray(i)&&i[0]==="f"){n++;i=i[1];}
        if(i!=="x") throw Error("Expected a label index");
        out.push(n);
        t=t[1];
      }
      return out;
    }
    function run(count) {
      if(!Number.isInteger(count)||count<3||count>5) throw RangeError("Use 3 to 5 premises");
      const code=data.proofWords[count-3], record={};
      let t=normalizeWithin(tags.reduce((p,x)=>[p,x],parse(code)),2000000,record);
      if(t[0]==="walk") return {walk:decodeWord(t[1]),steps:record.steps,code};
      const words=[];
      for(let v=0;v<3;v++){words.unshift(decodeWord(t[1]));t=t[0];}
      if(t!=="forest") throw Error("Expected three proof words");
      return {words,steps:record.steps,code};
    }
    return {run};
  }

  function hiddenProofTools(data){
    const {numeral}=numbers(data), terms=data.hiddenProof;
    const {search,check,gate,report}=Object.fromEntries(
      Object.entries(terms).map(([key,value])=>[key,parse(value)]));
    const apply=(t,...xs)=>xs.reduce((r,x)=>[r,x],t);
    function run(g,l){
      if(!Number.isInteger(g)||g<1||g>5||!Number.isInteger(l)||l<0||l>=g)
        throw RangeError("Choose 0 ≤ l < g ≤ 5");
      const raw=[g+1,g,l,g+1].map(numeral), record={};
      const read=apply(gate,apply(check,...raw),apply(report,"answer","f","x"),"invalid");
      let t=normalizeWithin(apply(search,...raw,read,"miss"),2000000,record);
      if(t==="miss") return {steps:record.steps,proof:null};
      if(t==="invalid") throw Error("Rejected SK certificate");
      const proof={};
      for(const slot of [..."ubvhamrcd"].reverse()){
        if(!Array.isArray(t)) throw Error("Missing proof field");
        let value=t[1], k=0;
        while(Array.isArray(value)&&value[0]==="f"){value=value[1];k++;}
        if(value!=="x") throw Error("Expected a Church numeral");
        proof[slot]=k;
        t=t[0];
      }
      if(t!=="answer") throw Error("Unexpected proof result");
      return {proof,steps:record.steps};
    }
    return {terms,run};
  }

  function primeMonomialTools(data) {
    const {numeral}=numbers(data), terms=data.primeMonomials;
    function run(r,y){
      if(![2,3,4,5].includes(r)||![4,6].includes(y)) throw RangeError("Choose a listed power and input");
      const d=y===4?2**(r-1):2**r, a=2**r/d, b=y**r/d;
      const args=[numeral(r-1),numeral(a),numeral(b),"f","x"];
      const record={};
      let t=normalizeWithin(args.reduce((z,v)=>[z,v],parse(terms.mix)),500000,record);
      let result=0;
      while(Array.isArray(t)&&t[0]==="f"){t=t[1];result++;}
      if(t!=="x") throw Error("Expected a Church numeral");
      return {d,a,b,result,steps:record.steps};
    }
    return {terms,run};
  }

  function primeAffineTools(data) {
    const {numeral}=numbers(data), terms=data.primeAffine;
    function run(m,p) {
      if(![1,2,3].includes(m)||![2,3].includes(p)) throw RangeError("Choose a listed exponent and prime");
      const x=p===2?1:(m===2?1:2), y=3, a=(8*x+2**m)/p, d=8*y/p;
      const args=[parse(terms["n"+m]),...[2,x,y,a,d].map(numeral),"f","x"];
      const record={};
      let t=normalizeWithin(args.reduce((r,z)=>[r,z],parse(terms.bridge)),500000,record);
      let result=0;
      while(Array.isArray(t)&&t[0]==="f"){t=t[1];result++;}
      if(t!=="x") throw Error("Expected a Church numeral");
      return {x,y,a,d,result,steps:record.steps};
    }
    return {terms,run};
  }

  function primeBridgeTools(data) {
    const {numeral}=numbers(data), terms=data.primeBridge;
    const cases={pair:[[4,2],[2,2],[3,3],[5,5],[6,3],[7,7]],
                 cube:[[2,2],[1,2],[3,2],[3,3],[4,2],[5,5]]};
    function run(key,index) {
      if(!Object.hasOwn(cases,key)||!Number.isInteger(index)||!cases[key][index])
        throw RangeError("Select a listed input");
      const [n,p]=cases[key][index], pair=key==="pair";
      const a=(pair?n*(n*n+n+1):2*n*n)/p, b=pair?a+2*n/p:a;
      const record={}, input=[numeral(n),numeral(a),numeral(b),"f","x"];
      let t=normalizeWithin(input.reduce((r,x)=>[r,x],parse(terms[key])),500000,record);
      let result=0;
      while(Array.isArray(t)&&t[0]==="f"){t=t[1];result++;}
      if(t!=="x") throw Error("Expected a Church numeral");
      return {n,p,a,b,result,steps:record.steps};
    }
    return {terms,cases,run};
  }

  function transferLibraryTools(data) {
    const terms=data.transferLibrary, rows=["baa","aba","aab"];
    const paths=["LI","RLI","RRI"];
    function shared(mask){
      if(!Number.isInteger(mask)||mask<1||mask>7) throw RangeError("Select one or more products");
      return paths.filter((_,j)=>rows.every((r,i)=>!(mask&(1<<i))||r[j]==="a"));
    }
    function run(code,branch="open"){
      if(!Object.hasOwn(terms,code)||!["open","left","right"].includes(branch)) throw RangeError("Invalid proof probe");
      const q=branch==="open"?"q":branch==="left"?"K":["K",[["S","K"],"K"]];
      const record={}, t=[[[[parse(terms[code]),q],"l"],"r"],"d"];
      const result=write(normalizeWithin(t,50000,record));
      return {result,steps:record.steps,leaves:terms[code].match(/[SK]/g).length};
    }
    return {terms,rows,paths,shared,run};
  }

  function necklaceRootTools(data) {
    const {numeral,I}=numbers(data), terms=data.necklaceRoots;
    const cons=parse(terms.cons), depth=parse(terms.depth);
    const examples={5:[2,4,5,6,9,14,39,139,514,1764],7:[2,7,8,15,22,71,120],11:[2,4,11,12,15,114,235]};
    function inspect(p,m) {
      if(!examples[p]?.includes(m)) throw RangeError("Pick a listed multiplier");
      const root=terms.roots[p], n=2*p*m;
      const digits=x=>root.map((_,i)=>Math.floor(x/p**i)%p);
      const stream=ds=>ds.reduceRight((t,d)=>[[cons,numeral(d)],t],"K");
      const refs=[digits(0),digits(1),root], input=digits(m);
      const args=[numeral(2),...refs.map(stream),stream(input),I,"unknown"];
      const exponent=readCounter(args.reduce((t,a)=>[t,a],depth));
      const hits=refs.map(ds=>ds.findIndex((d,i)=>d!==input[i]));
      function rows(k) {
        let v=1n;
        for(let i=1;i<=k;i++) v=v*BigInt((m-1)*k+i)/BigInt(i);
        return v;
      }
      const raw=rows(2*p)-rows(p)-rows(2)+rows(1);
      const count=raw/BigInt(n), power=BigInt(p)**BigInt(exponent);
      if(raw!==count*BigInt(n)||count%power||count/power%BigInt(p)===0n||
         hits.includes(-1)||2+hits.reduce((a,b)=>a+b)!==exponent)
        throw Error("The digit comparison and the count disagree");
      return {n,count,exponent,input,refs,hits};
    }
    return {inspect,examples,terms};
  }

  function necklaceLayerTools(data) {
    const {numeral}=numbers(data), terms=data.necklaceLayers;
    const order=parse(terms.order), layer=parse(terms.layer);
    const lengths=[[2,3],[3,2],[2,4],[5,2],[3,3],[2,5],[7,2]];
    function choose(n,k){
      let value=1n;
      for(let i=1;i<=k;i++) value=value*BigInt(n-i+1)/BigInt(i);
      return value;
    }
    function inspect(index,k){
      if(!Number.isInteger(index)||!lengths[index]) throw RangeError("Choose a length");
      const [p,e]=lengths[index], n=p**e;
      if(!Number.isInteger(k)||k<=0||k>=n) throw RangeError("Use both colors");
      const a=numeral(p), x=numeral(k);
      const t=readCounter([[order,a],x]);
      const depth=readCounter([[[layer,a],numeral(e)],x]);
      const all=choose(n,k), repeated=k%p===0?choose(n/p,k/p):0n;
      const count=(all-repeated)/BigInt(n), power=BigInt(p)**BigInt(depth);
      if(count*BigInt(n)!==all-repeated||count%power||count/power%BigInt(p)===0n)
        throw Error("The SK prediction and independent count disagree");
      return {p,e,n,k,t,depth,all,repeated,count,power,unit:count/power};
    }
    return {inspect,lengths,terms};
  }

  function countingCellTools(data) {
    const {numeral}=numbers(data), terms=data.countingCells;
    const prepare=t=>({run:parse(t.run),readers:t.readers.map(x=>parse(x))});
    const programs=terms.map(t=>({...prepare(t),cycle:t.cycle&&prepare(t.cycle)}));
    function inspect(i,n,cycle=false) {
      if(!Number.isInteger(i)||!programs[i]||!Number.isInteger(n)||n<0||n>12)
        throw RangeError("Choose a program and a step from 0 to 12");
      if(cycle&&!programs[i].cycle) throw RangeError("No cycle for this example");
      const {run,readers}=cycle?programs[i].cycle:programs[i], stage=[run,numeral(n)];
      return readers.map(h=>readCounter([stage,h]));
    }
    return {inspect,terms};
  }

  function productStrideTools(data) {
    const {numeral}=numbers(data), terms=data.productStride;
    const stride=parse(terms.stride), need=parse(terms.need);
    const gcd=(a,b)=>b?gcd(b,a%b):a;
    function inspect(m) {
      if(!Number.isInteger(m)||m<2||m>120) throw RangeError("Choose a sum from 2 through 120");
      const n=numeral(m), d=readCounter([stride,n]), size=readCounter([need,n]);
      const rows=[];
      for(let a=1;2*a<=m;a++) if(gcd(a,m)===1) rows.push({a,b:m-a,p:a*(m-a)});
      const step=xs=>xs.reduce((g,x)=>gcd(g,Math.abs(x.p-xs[0].p)),0);
      if(step(rows)!==d) throw Error("The SK result disagrees with the product list.");
      // Match a certificate in the displayed list independently of the formula.
      const proof=[];
      for(let i=0;i<rows.length&&!proof.length;i++){
        if(size===1) proof.push(rows[i]);
        for(let j=i+1;j<rows.length&&!proof.length;j++){
          const pair=[rows[i],rows[j]];
          if(step(pair)===d) proof.push(...pair);
          else if(size===3) {
            const third=rows.slice(j+1).find(x=>step([...pair,x])===d);
            if(third) proof.push(...pair,third);
          }
        }
      }
      if(proof.length!==size||step(proof)!==d) throw Error("Certificate check failed.");
      return {rows,d,size,step,proof};
    }
    return {inspect,terms};
  }

  function gcdSumTools(data) {
    const {numeral}=numbers(data), terms=data.gcdSums;
    const pick=parse(terms.pick), unit=parse(terms.unit), at=parse(terms.at);
    const lists=Object.fromEntries(Object.entries(terms.lists).map(([d,t])=>[d,parse(t)]));
    function inspect(ds) {
      if(!Array.isArray(ds)||ds.length<2||ds.length>6||ds.some(d=>![1,2,3].includes(d)))
        throw RangeError("Use two to six divisors from 1, 2, 3");
      const row=ds.reduce((r,d)=>[[pick,lists[d]],r],unit);
      const counts=ds.slice(1).map((_,i)=>readCounter([[at,numeral(6*(i+1))],row]));
      const mass=counts.reduce((s,c)=>s+c,0);
      const moment=counts.reduce((s,c,i)=>s+c*(2*(i+1)-ds.length)**2,0);
      return {counts,mass,moment};
    }
    return {inspect,terms};
  }

  function multipleQuestionTools(data) {
    const {numeral}=numbers(data), terms=data.multipleQuestions;
    const lo=parse(terms.low),hi=parse(terms.high);
    const divisors=[2,3,5,6,15,10];
    function inspect(cards){
      if(!Array.isArray(cards)||cards.length<1||cards.length>4||
         cards.some(c=>!Number.isInteger(c)||c<1||c>30))
        throw RangeError("Choose one to four cards from 1 through 30");
      const counts=divisors.map(d=>cards.filter(x=>x%d===0).length);
      const args=counts.map(numeral), apply=(f,x)=>[f,x];
      const low=readCounter(args.reduce(apply,lo));
      const high=readCounter(args.reduce(apply,[hi,numeral(cards.length)]));
      return {low,high,counts};
    }
    return {inspect,terms,divisors};
  }

  function proofPairTools(data) {
    const {programs,cases,nil,cons}=data.proofPairs;
    const end=parse(nil), prepend=parse(cons), {numeral}=numbers(data);
    const apply=(head,...args)=>args.reduce((f,a)=>[f,a],head);
    const codes=new Map();
    function run(source,...args){
      if(!codes.has(source)) codes.set(source,parse(source));
      const record={};
      const value=normalizeWithin(apply(codes.get(source),...args),100000,record);
      return {value,steps:record.steps};
    }
    function nat(t){
      let n=0;
      while(t!=="zero"){
        if(!Array.isArray(t)||t[0]!=="tick") throw Error("Unknown numeral");
        n++; t=t[1];
      }
      return n;
    }
    function list(t){
      const out=[];
      while(t!=="end"){
        if(!Array.isArray(t)||t[0][0]!=="cell") throw Error("Unknown cell");
        out.push(nat(t[0][1])); t=t[1];
      }
      return out;
    }
    function lesson(key) {
      if(!Object.hasOwn(cases,key)) throw RangeError("Unknown proof example");
      const item=cases[key], code=programs[item.size], input=parse(item.input);
      function check(ranks,partial=false){
        if(!Array.isArray(ranks)||ranks.length>16||
          ranks.some(i=>!Number.isInteger(i)||i<0||i>16)) throw RangeError("Invalid rank list");
        const proof=ranks.reduceRight((tail,i)=>apply(prepend,numeral(i),tail),end);
        const {value,steps}=run(partial?code.prefix:code.check,input,proof,"yes","no");
        if(value!=="yes"&&value!=="no") throw Error("Unknown proof status");
        return {accepted:value==="yes",steps};
      }
      function generate(){
        const judged=run(code.judge,"yes","no","invalid",input);
        const read=run(code.report,"yes","no","cell","end","tick","zero",input);
        const t=read.value, steps=judged.steps, readSteps=read.steps;
        if(judged.value==="yes"&&t[0]==="yes"){
          const ranks=list(t[1]);
          const checked=check(ranks);
          if(!checked.accepted) throw Error("Certificate rejected");
          return {valid:true,ranks,steps,readSteps,checkSteps:checked.steps};
        }
        if(judged.value==="no"&&t[0][0][0]==="no"){
          const powers=list(t[0][0][1]), positive=nat(t[0][1]), negative=nat(t[1]);
          if(positive===negative||powers.length!==item.size) throw Error("Invalid coefficient evidence");
          const word=item.letters.map((c,i)=>c.repeat(powers[i])).join("");
          return {valid:false,word,positive,negative,steps,readSteps};
        }
        throw Error("Unverified verdict");
      }
      return {item,code,check,generate};
    }
    return {cases,lesson};
  }

  function primeRotationTools(data) {
    const {numeral}=numbers(data);
    const programs=Object.entries(data.primeRotations).map(([key,term])=>
      ({key,term,code:parse(term),size:term.replace(/[^SK]/g,"").length}));
    function inspect(t) {
      if(!Number.isInteger(t)||t<0||t>144) throw RangeError("Use a whole number from 0 to 144.");
      const n=numeral(t);
      const results=programs.map(({key,term,code,size})=>{
        const record={key,term,size};
        const result=normalizeWithin([[[code,n],"yes"],"no"],120000,record);
        if(result!=="yes"&&result!=="no") throw Error("Unrecognized prime test result");
        record.accepted=result==="yes";
        return record;
      });
      if(!results.every(r=>r.accepted===results[0].accepted))
        throw Error("SK readers disagree");
      return results;
    }
    return {inspect};
  }

  function powerSupportTools(data) {
    const program=parse(data.powerSupport), {numeral,I}=numbers(data);
    function inspect(b,n,m) {
      if(![b,n,m].every(Number.isInteger)||b<2||b>8||n<1||n>8||m<1||m>8)
        throw RangeError("Use a base from 2 to 8 and exponents from 1 to 8.");
      const answer=normalizeWithin([[[program,numeral(b)],numeral(n)],numeral(m)],100000);
      if(answer==="K") return true;
      if(write(answer)===write(["K",I])) return false;
      throw Error("Unexpected SK answer");
    }
    return {term:write(program),inspect};
  }

  function primeWitnessTools(data) {
    const {numeral,I}=numbers(data);
    const program=parse(data.primeWitness);
    const read=label=>[["S",["K",label]],
      [["S",[["S",I],["K","f"]]],["K","x"]]];
    const left=read("left"), right=read("right");
    function inspect(d,x) {
      if(![d,x].every(n=>Number.isInteger(n)&&n>=1&&n<=16))
        throw RangeError("Use positive inputs through 16.");
      // Validate the promise separately. No prime or hidden factor enters the SK call.
      let g=x,t=d;
      while(t) [g,t]=[t,g%t];
      const a=d/g,b=x/g;
      for(let q=2;q*q<=b;q++) if(b%q===0) return {a,b,kind:"none"};
      const call=[[[[program,numeral(d)],numeral(x)],left],right];
      const [tag,answer]=normalizeWithin(call,20000);
      let w=answer, quotient=0;
      while(Array.isArray(w)&&w[0]==="f") { quotient++; w=w[1]; }
      if(w!=="x" || (tag!=="left"&&tag!=="right") || quotient<1)
        throw Error("Unreadable SK witness");
      return {a,b,kind:b===1?"many":"one",tag,quotient};
    }
    return {term:write(program),inspect};
  }

  function primeChecksumTools(data) {
    const {actions,states,examples}=data.primeChecksum;
    const moves=actions.map(parse), codes=states.map(t=>write(parse(t)));
    const weight=p=>p==="2"?2:p==="11"?0:1;
    function inspect(word) {
      let t=parse(states[0]);
      for(const p of word) t=[moves[weight(p)],t];
      const pos=codes.indexOf(write(normalizeWithin(t,2000)));
      if(pos<0) throw Error("Unrecognized wheel state");
      return pos;
    }
    return {actions,examples,weight,inspect};
  }

  function primeMemoryTools(data) {
    const {probes,inputs,start,read,actions}=data.primeMemory;
    const ops=Object.fromEntries(Object.entries(actions).map(([p,t])=>[p,parse(t)]));
    const initial=parse(start), reader=parse(read);
    function inspect(word) {
      if(word.length>12 || !word.every(p=>inputs.includes(p))) throw RangeError("Use up to twelve displayed factors.");
      let t=initial, k=1n;
      for(const p of word) {
        t=[ops[p],t];
        k*=BigInt(p);
      }
      // Observe the tuple and run the reader separately on the original product.
      let state=normalizeWithin([t,"tag"],8000);
      const bits=[];
      for(const p of probes) {
        if(!Array.isArray(state)) throw Error("Missing state");
        const answer=normalizeWithin(apply(state[1],"L","R"),10);
        if(answer!=="L" && answer!=="R") throw Error("Unknown position");
        bits.unshift(answer==="R");
        state=state[0];
      }
      if(state!=="tag") throw Error("Unknown tuple");
      const picks=probes.map(p=>"q"+p);
      const result=normalizeWithin(apply(reader,t,...picks,"more"),8000);
      const stop=bits.indexOf(false);
      if(result!==(stop<0?"more":picks[stop])) throw Error("Readings disagree");
      return {k,bits,answer:probes[stop]};
    }
    return {probes,inputs,inspect,actions,read};
  }

  function primeBranchTools(data) {
    const {probes,terms}=data.primeBranches;
    const {numeral}=numbers(data);
    const ask=parse(terms.ask), first=parse(terms.first);
    // Independent check of the exponent change, by modular powers of two.
    function delta(k,p) {
      if(p===2) return k;
      for(let d=0,m=BigInt(p);;d++,m*=BigInt(p)) {
        let r=1n, factor=2n;
        for(let n=k;n;n=Math.floor(n/2)) {
          if(n%2) r=r*factor%m;
          factor=factor*factor%m;
        }
        if(r!==1n) return d;
      }
    }
    function inspect(k) {
      if(!Number.isInteger(k) || k<2 || k>1797558) throw RangeError("Choose an integer from 2 to 1,797,558.");
      const rows=probes.map(p=>{
        let e=0,n=k;
        while(n%p===0) { n/=p; e++; }
        return {p,e,change:delta(k,p)};
      });
      const t=rows.reduceRight((tail,{p,e})=>
        apply(p===2?first:ask,numeral(e),"q"+p,tail),"more");
      const result=normalizeWithin(t,1500);
      const found=rows.find(r=>result==="q"+r.p);
      if((!found && result!=="more") || found!==rows.find(r=>r.change%2))
        throw Error("The two readings disagree.");
      return {rows,answer:found?.p};
    }
    return {inspect,terms};
  }

  function primeQuestionTools(data) {
    const examples=data.primeQuestions;
    const even=["K",[["S","K"],"K"]];
    function inspect(index, mode, answers) {
      const {support,cases,modes}=examples[index];
      const {term,fixed,depth}=modes[mode];
      const labels=mode?["Prime","Not prime"]:cases.map(String);
      const args=support.map(p=>"Q"+p);
      // Let the head variable of the open SK computation ask the next question.
      function read() {
        const t=normalizeWithin(apply(parse(term),...args,...labels),2000);
        if(typeof t==="string" && labels.includes(t)) return {answer:t};
        if(!Array.isArray(t)||!Array.isArray(t[0])) throw Error("Invalid branch");
        let head=t;
        while(Array.isArray(head)) head=head[0];
        const j=args.indexOf(head);
        if(j<0 || typeof args[j]!=="string") throw Error("Unknown question");
        return {next:support[j]};
      }
      let remaining=cases.slice();
      const history=[];
      for(const odd of answers) {
        const {next}=read();
        if(!next || typeof odd!=="boolean") throw RangeError("Invalid answer");
        history.push([next,odd]);
        args[support.indexOf(next)]=odd?"K":even;
        // Filtering is for the display only. No list is passed back into read().
        remaining=remaining.filter(n=>{
          let m=n*(n+1), parity=false;
          while(m%next===0) { m/=next; parity=!parity; }
          return parity===odd;
        });
      }
      return {...read(),remaining,history,fixed,depth,term};
    }
    return {examples,inspect};
  }

  function primeStreamTools(data) {
    const {examples, terms}=data.primeStreams;
    const ops=Object.fromEntries(Object.entries(terms).map(([k,v])=>[k,parse(v)]));
    const {B,I,P,numeral}=numbers(data);
    const labels=[0,1,2].map(i=>write(numeral(i)));
    function encode(n) {
      if(!examples.includes(n)) throw RangeError("Choose a displayed starting number");
      const counts=new Map();
      for(let m of [n,n+1]) {
        for(let p=2; m>1; p++) {
          if(m%p) continue;
          let e=0;
          while(m%p===0) { m/=p; e++; }
          const state=normalizeWithin(apply(ops.merge,counts.get(p)||numeral(0),
            [ops.color,numeral(e)]),5000);
          counts.set(p,state);
        }
      }
      return [...counts.entries()].sort(([a],[b])=>a-b);
    }
    function run(n) {
      const entries=encode(n);
      const [p,top]=entries.at(-1);
      let rest=I, product=1;
      const report=entries.map(([q,t])=>{
        const label=labels.indexOf(write(t));
        if(label<1) throw Error("Unknown prime state");
        product*=q**label;
        if(q!==p) rest=apply(B,[t,numeral(q)],rest);
        return [q,label];
      });
      const pivot=numeral(p), c=apply(B,apply(P,top,pivot),rest);
      const answer=write(normalizeWithin(apply(ops.prime,pivot,c),150000));
      if(answer!=="K" && answer!==labels[0]) throw Error("Expected a truth value");
      function recover() {
        let t=normalizeWithin(apply(ops.recover,pivot,c,"f","x"),1500000), value=0;
        while(Array.isArray(t)&&t[0]==="f") { value++; t=t[1]; }
        if(t!=="x" || value!==n) throw Error("Reconstruction mismatch");
        return value;
      }
      return {report,p,c:product/p,product,prime:answer==="K",recover};
    }
    return {examples,run};
  }

  function primeColorTools(data) {
    const {keys, pairs, hidden, operator, reader} = data.primeColors;
    const choose = parse(operator), load = parse(reader);
    const no = parse("(K((SK)K))");
    const labels = pairs.map((_, i) => "row" + i);
    const defaultBit = (p, e) => +!hidden.some(([q, k]) => p === q && e === k);
    const initial = keys.map(([p,e]) => defaultBit(p,e));
    function run(bits) {
      if (bits.length !== keys.length || bits.some(x => x !== 0 && x !== 1))
        throw RangeError("Use one bit per displayed count");
      const normalized = bits.map((b,i) => b !== +(keys[i][0] === 2) ? "K" : no);
      const out = normalizeWithin(apply(choose,apply(load,...normalized),...labels),5000);
      const row = labels.indexOf(out);
      if (row < 0) throw Error("Expected a witness selector");
      function describe(n) {
        const factors = [], word = [];
        let x = n*(n+1);
        for (let p=2; x>1; p++) {
          if (x%p) continue;
          let e=0;
          while (x%p===0) { x/=p; e++; }
          factors.push([p,e]);
          const i = keys.findIndex(([q,k]) => p === q && e === k);
          if (i<0 ? defaultBit(p,e) : bits[i]) word.push(p);
        }
        return {n, factors, word};
      }
      const [prime, composite] = pairs[row].map(describe);
      if (prime.word.join() !== composite.word.join()) throw Error("Unequal reports");
      return {prime, composite, row};
    }
    return {keys, initial, run};
  }

  function towerHintTools(data) {
    const ops=Object.fromEntries(Object.entries(data.towerHints).map(([k,v])=>[k,parse(v)]));
    const {I,N,numeral}=numbers(data), zero=numeral(0);
    const heights=[4,7,9,11];
    function natural(n) {
      let v=zero;
      for(let i=0;i<n;i++) v=[N,v];
      return v;
    }
    const norm=t=>normalizeWithin(t,600000);
    function read(t) {
      let u=norm(apply(t,"tick","end")), n=0;
      while(Array.isArray(u)&&u[0]==="tick"){n++;u=u[1];}
      if(u!=="end") throw Error("Expected a count");
      return n;
    }
    function height(t) {
      let n=0;
      while(Array.isArray(t)&&t[0]==="K"){n++;t=t[1];}
      if(write(t)!==write(I)) throw Error("Expected the base of a K tower");
      return n;
    }
    function input(n) {
      if(!heights.includes(n)) throw RangeError("Choose a displayed height");
      const p=norm([ops.encode,natural(n)]);
      if(height(norm([p,"K"]))!==n) throw Error("Invalid input tower");
      return p;
    }
    function run(n,m) {
      const x=input(n), y=input(m), t=read([x,zero]);
      const bound=read([ops.bound,[x,zero]]);
      if(t!==4||read([y,zero])!==t||bound!==32) throw Error("Unexpected hint");
      const a=read([ops.restore,x]), b=read([ops.restore,y]);
      const sum=norm(apply(ops.add,x,y));
      const output=height(norm([sum,"K"])), hint=read([sum,zero]);
      if(a!==n||b!==m||output!==a+b) throw Error("Failed to recover a height");
      return {a,b,t,bound,output,hint};
    }
    return {heights,run};
  }

  function identityWordTools(data) {
    const catalog=data.identityWords.map(row=>{
      const ops=Object.fromEntries(Object.entries(row.ops).map(([name,v])=>[name,parse(v)]));
      const nil=parse(row.nil);
      const run=(word,input)=>Array.from(word).reverse().reduce((v,k)=>[ops[k],v],input);
      const normal=t=>normalizeWithin(t,20000);
      let checked=false;
      function show(word) {
        if(word.length>8||[...word].some(k=>!row.alphabet.includes(k)))
          throw RangeError("Use up to eight letters from "+row.alphabet.join(", ")+".");
        const trace=[word];
        for(;;) {
          const part=row.erase.find(p=>word.includes(p));
          if(!part) break;
          word=word.replace(part,"");
          trace.push(word);
        }
        let stack=run(trace[0],nil), value="";
        const tags=row.alphabet.map(k=>"tag"+k);
        for(let i=0;i<=trace[0].length;i++){
          const out=normal(apply(stack,...tags,"nil"));
          if(out==="nil") {
            if(value!==word) throw Error("The SK stack and the deletion rules disagree.");
            return {trace,value};
          }
          if(!Array.isArray(out)||!tags.includes(out[0])) throw Error("Unexpected stack tag");
          value+=out[0].slice(3);
          stack=out[1];
        }
        throw Error("The stack did not end.");
      }
      return (a,b)=>{
        if(!checked) {
          if(!row.laws.every(w=>normal(run(w,"p"))==="p"))
            throw Error("A required equation did not pass.");
          checked=true;
        }
        const left=show(a),right=show(b);
        return {left,right,forced:left.value===right.value};
      };
    });
    return (id,a,b)=>{
      if(!Number.isInteger(id)||!catalog[id]) throw RangeError("Unknown identity laws");
      return catalog[id](a,b);
    };
  }

  function eraserSpaceTools(data) {
    const {terms,examples}=data.eraserSpace;
    const t=Object.fromEntries(Object.entries(terms).map(([k,v])=>[k,parse(v)]));
    const key=x=>JSON.stringify(normalizeWithin(x,5000));
    const cache=new Map();
    function model(index) {
      if(cache.has(index)) return cache.get(index);
      const row=examples[index];
      if(!row) throw RangeError("Unknown mirror example");
      const h=parse(row.half), points=row.points.map(parse), n=row.target.length;
      const pointIndex=new Map(points.map((p,i)=>[key(p),i]));
      const half=points.map(p=>pointIndex.get(key([h,p])));
      if(half.includes(undefined)) throw Error("Unrecognized half step");
      const image=new Set(half), states=new Map();
      const payload=points.map(p=>apply(t.pair,h,p));
      const old=payload.map((x,i)=>[image.has(i)?t.left:t.both,x]);
      const label=i=>row.labels[i];
      const copies=[];
      old.forEach((s,i)=>{
        states.set(key(s),label(i));
        if(image.has(i)) {
          copies.push(label(i)+"′");
          states.set(key([t.right,payload[i]]),label(i)+"′");
        }
      });
      states.set(key(t.empty),"∅");
      if(states.size!==points.length+image.size+1) throw Error("States collided");
      function read(x) {
        const name=states.get(key(x));
        if(name===undefined) throw Error("Unknown output state");
        return name;
      }
      function run(i) {
        if(!Number.isInteger(i)||i<0||i>=n) throw RangeError("Choose an original point");
        const p=old[i], u=[t.write,p], m=[t.swap,u];
        const end=read([t.mirror,u]);
        if(end!==label(row.target[i])||read([t.swap,[t.write,m]])!==end||
           read([t.write,u])!=="∅"||read([t.mirror,[t.mirror,p]])!=="∅")
          throw Error("The two moves did not pass every check");
        return {path:[label(i),read(u),end], middle:read(m)};
      }
      const result={inputs:row.labels.slice(0,n),extra:row.labels.slice(n),copies,run};
      cache.set(index,result);
      return result;
    }
    return model;
  }

  function alternatingZeroTools(data) {
    const {N,numeral}=numbers(data);
    const ops=Object.fromEntries(Object.entries(data.alternatingZeros).map(([k,v])=>[k,parse(v)]));
    const see=apply(ops.see,"empty","left","right");
    function observe(t) {
      const state=normalizeWithin([see,t],2000000);
      if(state==="empty") return "empty";
      if(!Array.isArray(state) || !["left","right"].includes(state[0])) throw Error("Unexpected port");
      let n=0, value=normalizeWithin(apply(state[1],"tick","end"),2000000);
      while(Array.isArray(value) && value[0]==="tick"){ n++; value=value[1]; }
      if(value!=="end") throw Error("Unexpected value");
      return (state[0]==="left"?"L":"R")+"("+n+")";
    }
    function run(word,mode) {
      if(!/^[UV]{0,14}$/.test(word) || !["one","double"].includes(mode))
        throw RangeError("Expected up to 14 moves and a displayed update");
      let t=apply(ops.begin,mode==="one"?N:ops.double,numeral(0));
      const path=[observe(t)];
      for(const letter of word){
        t=[letter==="U"?ops.write:ops.back,t];
        path.push(observe(t));
      }
      return path;
    }
    return {run};
  }

  function stepNumeralTools(data) {
    const ops=Object.fromEntries(Object.entries(data.stepNumerals).map(([k,v])=>[k,parse(v)]));
    const {numeral}=numbers(data);
    const normal=t=>normalizeWithin(t,2000000);
    const tag=apply(ops.read,"Z","T","X","V","W","P","Q","Y");
    function count(t) {
      let out=normal(apply(t,"tick","end")), n=0;
      while(Array.isArray(out) && out[0]==="tick"){ n++; out=out[1]; }
      if(out!=="end") throw Error("Invalid number");
      return n;
    }
    function read(t) {
      const x=normal([tag,t]);
      if(x==="Z" || x==="T") return x;
      if(!Array.isArray(x) || !["X","Y","V","W","P","Q"].includes(x[0]))
        throw Error("Invalid state");
      return x[0]+count(x[1]);
    }
    function compare(m,n,x) {
      if(![m,n,x].every(Number.isInteger) || Math.min(m,n)<0 || Math.max(m,n)>8 || x< -1 || x>7)
        throw RangeError("Outside this demonstration");
      const start=x<0?ops.hub:[ops.source,numeral(x)];
      const f=[ops.make,numeral(m)], g=[ops.make,numeral(n)], total=apply(ops.add,f,g);
      const rows=[f,g,total].map((move,i)=>{
        const value=count([ops.index,move]);
        if(value!==[m,n,m+n][i]) throw Error("Inconsistent index");
        const first=read([move,ops.hub]);
        const next=read([ops.second,move]);
        const path=[];
        let point=start;
        for(let step=0;step<3;step++){
          point=[move,point];
          path.push(read(point));
        }
        return {first,next,path,value};
      });
      if(rows.some(r=>r.path[1]!==rows[0].path[1] || r.path[2]!=="Z"))
        throw Error("Inconsistent observations");
      return rows;
    }
    return {compare};
  }

  function missingStepTools(data) {
    const {terms,examples}=data.missingStep;
    const ops=Object.fromEntries(Object.entries(terms).map(([k,v])=>[k,parse(v)]));
    const marks=["v0","v1","v2","v3","v4"];
    const read=apply(ops.read,"row",...marks);
    function pack(xs) {
      if(xs.length!==5 || !xs.every(x=>Number.isInteger(x) && x>=0 && x<5))
        throw RangeError("Expected five states from 0 to 4");
      return apply(ops.pack,...xs.map(x=>ops["p"+x]));
    }
    function recover(a,b) {
      let out=normalizeWithin(apply(ops.solve,pack(a),pack(b),read,"none"),2000000);
      if(out==="none") return null;
      const f=[];
      for(let i=0;i<5;i++){
        if(!Array.isArray(out) || !marks.includes(out[1])) throw Error("Malformed state");
        f.unshift(marks.indexOf(out[1]));
        out=out[0];
      }
      if(out!=="row" || a.some((x,i)=>f[f[i]]!==x || f[x]!==b[i]))
        throw Error("Action failed replay");
      return f;
    }
    return {recover,examples};
  }

  function powerMeetingTools(data) {
    const {a,exponents,terms}=data.powerMeetings;
    const {numeral}=numbers(data), {values,read}=partitionTools(data,normalizeList);
    const land=parse(terms.land), meet=parse(terms.meet), decide=parse(terms.decide);
    const images=d=>[1,3].map(u=>{
      const term=apply(land,numeral(11),numeral(d),numeral(u),"f","x");
      const y=read(normalizeList(term));
      if(y!==(2*u)**d%2048 || y**2%2048!==0) throw Error("Unexpected two-step path");
      return y;
    });
    function inspect(d) {
      if(!exponents.includes(d)) throw RangeError("Choose a displayed power");
      const q=apply(meet,numeral(a),numeral(d));
      const path=values([decide,q]), rank=path.pop();
      if(exponents[rank-1]!==d) throw Error("Incorrect SK leaf");
      const tests=path.map(b=>{
        const hit=normalizeList(apply(q,numeral(b),"yes","no"));
        if(hit!=="yes" && hit!=="no") throw Error("Expected a meeting decision");
        return {b,hit};
      });
      return {rank,tests};
    }
    return {six:images(6),ten:images(10),exponents,inspect};
  }

  function powerArrivalTools(data) {
    const {numeral} = numbers(data);
    const {value, observe, read} = partitionTools(data);
    const {terms, moduli} = data.powerArrivals;
    const ops = Object.fromEntries(Object.entries(terms).map(([k, s]) => [k, parse(s)]));
    const triple = apply(parse(data.euclid.reader), "triple", "f", "x");
    const inputs = (op, ...args) => apply(op, ...args.map(numeral));
    return function inspect(n, a, d) {
      const layers = [n];
      let unit = n;
      for (;;) {
        const child = value(inputs(ops.layer, a, unit));
        if (child === unit) break;
        layers.push(child);
        unit = child;
      }
      const height = layers.length - 1;
      const period = value(inputs(ops.unit, unit, a));
      const first = value(inputs(ops.first, height, period));
      const target = value(apply(inputs(ops.target, n, unit), "K", numeral(0)));
      const [[[tag, t], c], p] = observe(apply(inputs(ops.timing, d, height, period), triple));
      if (tag !== "triple") throw Error("Malformed power timing");
      const [maxHeight, groupExponent] = moduli[n];
      const universal = value(inputs(ops.first, maxHeight, groupExponent));
      return {layers, period, first, target, tail:read(t), residual:read(c), cycle:read(p), groupExponent, universal};
    };
  }

  function idempotentTools(data) {
    const {numeral} = numbers(data);
    const {observe, read, values} = partitionTools(data);
    const {make, split, fork} = Object.fromEntries(
      Object.entries(data.idempotentSplits).map(([key, text]) => [key, parse(text)]));
    const reader = apply(parse(data.clockMeet.read), "pair", "f", "x");
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    function pair(term) {
      const out = observe(apply(term, reader, "miss"));
      if (out === "miss") return null;
      if (out[0][0] !== "pair") throw Error("Malformed factor or residue pair");
      return [read(out[0][1]), read(out[1])];
    }
    return {
      split: (n, e) => pair(apply(split, numeral(n), numeral(e))),
      make: (a, b) => pair(apply(make, numeral(a), numeral(b))),
      blocks(n, probes) {
        let cells = [n];
        for (const e of probes) {
          const branch = apply(fork, numeral(e), cons);
          cells = cells.flatMap(b => values(apply(branch, numeral(b), nil)));
        }
        return cells;
      }
    };
  }

  function perfectTools(data) {
    const {I,numeral} = numbers(data), {value,values} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.perfectDivisors).map(([key,s])=>[key,parse(s)]));
    const nil = parse(data.partitions.nil);
    const optional = (op,n) => value(apply(op,numeral(n),I,numeral(0)));
    const build = q => optional(ops.build,q);
    const back = n => optional(ops.back,n);
    function selections(h,q,target) {
      const query = apply(ops.ask,numeral(h),numeral(q),numeral(target));
      const low = values(apply(query,ops.low,nil)), high = values(apply(query,ops.high,nil));
      return low.map((a,i)=>values(apply(ops.cards,numeral(q),numeral(a),numeral(high[i]))));
    }
    function exchange(q,t) {
      const rule = apply(ops.rule,numeral(q),numeral(t));
      return {single:value(apply(rule,"K")),cards:values(apply(rule,numeral(0)))};
    }
    return {build,back,selections,exchange};
  }

  function factorialFiberTools(data) {
    const {numeral} = numbers(data), {read} = partitionTools(data,normalizeList);
    const ops = Object.fromEntries(Object.entries(data.factorialFiber).map(([k,t])=>[k,parse(t)]));
    const layer = [5,10,15,20,30,40,60,120];
    function index(x) {
      let n=1, v=1n;
      while (v%BigInt(x)!==0n) v*=BigInt(++n);
      return n;
    }
    function exponent(n,p) {
      let e=0;
      while (n%p===0) {n/=p; e++;}
      return numeral(e);
    }
    function compare(a,b) {
      if (!layer.includes(a) || !layer.includes(b)) throw Error("Use members of layer 5");
      const acc = [2,3,5].reduceRight((r,p)=>
        apply(ops.step,numeral(5),numeral(p),exponent(a,p),exponent(b,p),r),"K");
      const t = read(normalizeList(apply(acc,numeral(0),numeral(1),"f","x")));
      const trace = Array.from({length:t||8},(_,j)=>[j+1,index(a*(j+1)),index(b*(j+1))]);
      if ((trace.find(([i,x,y])=>x!==y)?.[0]||0)!==t) throw Error("Separator mismatch");
      return {t,trace};
    }
    function last(m) {
      if (!Number.isInteger(m) || m<3 || m>33) throw Error("Use indices 3 through 33");
      const result = apply(ops.last,numeral(m));
      const p = read(normalizeList(apply(result,"K","f","x")));
      const e = read(normalizeList(apply(result,numeral(0),"f","x")));
      return {p,e,value:BigInt(p)**BigInt(e)};
    }
    return {layer,compare,last,terms:"Step = "+write(ops.step)+"\\nLast = "+write(ops.last)};
  }

  function factorialZeroTools(data) {
    const {numeral} = numbers(data), {value,values} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.factorialZeros).map(([key,s]) => [key,parse(s)]));
    function inspect(base, target) {
      const factors = [];
      let rest = base;
      for (let p=2; p<=rest; p++) {
        let a=0;
        while (rest%p===0) { rest/=p; a++; }
        if (a) factors.push({p,a});
      }
      const rows = factors.map(({p,a}) => {
        const first = t => value(apply(ops.axis,numeral(p),numeral(a),numeral(t)));
        return {p,a,one:first(1),lo:first(target),hi:first(target+1),
          digits:values(apply(ops.digits,numeral(p),numeral(a*target)))};
      });
      const max = (x,y) => value(apply(ops.maximum,numeral(x),numeral(y)));
      const min = (x,y) => value(apply(ops.minimum,numeral(x),numeral(y)));
      const latest = key => rows.reduce((n,row)=>max(n,row[key]),0);
      const zeros = n => factors.reduce((z,{p,a}) =>
        min(z,value(apply(ops.supply,numeral(p),numeral(a),numeral(n)))),n);
      const lo=latest("lo"), hi=latest("hi"), first=latest("one");
      // If a prime is the first index, it must occur in the base.
      const prime = factors.some(({p})=>p===first) ? first : null;
      return {lo,hi,rows,prime,first,before:lo ? zeros(lo-1) : null,at:zeros(lo)};
    }
    return {inspect};
  }

  function patienceTools(data) {
    const {numeral} = numbers(data), {value,values} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.patienceRanks).map(([key,s]) => [key,parse(s)]));
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const list = xs => xs.reduceRight((rest,x) => apply(cons,numeral(x),rest),nil);
    function deal(deck) {
      const ranks = values(apply(ops.trace,list(deck)));
      const word = list(ranks);
      return {
        ranks,
        positions:values(apply(ops.witness,word)),
        fewest:value(apply(ops.fewest,word)),
        most:value(apply(ops.most,word))
      };
    }
    function sparse(ranks) {
      const order = values(apply(ops.order,list(ranks)));
      const deck = Array(order.length);
      order.forEach((position,i) => { deck[position-1] = i+1; });
      return deck;
    }
    return {deal,sparse};
  }

  function parkingTools(data) {
    const {numeral} = numbers(data), {value,values} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.parkingFlow).map(([key,s]) => [key,parse(s)]));
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const list = xs => xs.reduceRight((rest,x) => apply(cons,numeral(x),rest),nil);
    function losses(prefs) {
      const sites = prefs.map((_,i)=>i+1);
      const hist = values(apply(ops.hist,list(prefs),list(sites)));
      return value(apply(ops.flow,list(hist),numeral(0)));
    }
    const decode = digits => values(apply(ops.decode,numeral(digits.length+1),list(digits)));
    const code = prefs => values(apply(ops.code,numeral(prefs.length+1),list(prefs)));
    return {losses,decode,code};
  }

  function colexTools(data) {
    const {numeral} = numbers(data), {value,values} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.colexFaces).map(([key,s]) => [key,parse(s)]));
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    // The public lists increase; the SK fold consumes the largest label first.
    const list = xs => xs.reduce((rest,x) => apply(cons,numeral(x),rest),nil);
    const decode = (n,k,r) => values(apply(ops.decode,numeral(n),numeral(k),numeral(r))).reverse();
    const rank = xs => value(apply(ops.rank,numeral(xs.length),list(xs)));
    function minimum(n,k,q,m) {
      const nextSet = decode(n,k,m), v = list(nextSet), d = numeral(k-q);
      const size = value(apply(ops.measure,apply(ops.down,d),numeral(k),v));
      return {nextSet, size, gain:value(apply(ops.gain,d,v))};
    }
    function capacity(n,k,q,s) {
      const face = list(decode(n,q,s));
      return value(apply(ops.measure,apply(ops.up,numeral(k-q)),numeral(q),face));
    }
    return {decode,rank,minimum,capacity};
  }

  function chipPathTools(data) {
    const {numeral} = numbers(data), {values, value} = partitionTools(data);
    const ops = Object.fromEntries(Object.entries(data.chipPath).map(([key, term]) => [key, parse(term)]));
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const holes = xs => xs.reduceRight((rest,x) => apply(cons,numeral(x),rest),nil);
    const drop = (n,i,xs) => values(apply(ops.drop,numeral(n+1),numeral(i),holes(xs)));
    const skip = (n,t,xs) => values(apply(ops.skip,numeral(n+1),numeral(t),holes(xs)));
    const wait = xs => value(apply(ops.wait,holes(xs)));
    const canonical = (d,n,t) => value(apply(ops.canon,numeral(d),numeral(n+1),numeral(t)));
    function inspect(n, sites, start) {
      const action = apply(ops.act,numeral(n+1),holes(sites));
      return {onEmpty:values(apply(ops.readAction,numeral(n),action)), onStart:values(apply(action,holes(start)))};
    }
    return {drop, skip, wait, canonical, inspect};
  }

  function powerTwinTools(data) {
    const ops = Object.fromEntries(Object.entries(data.powerTwins).map(([k, v]) => [k, parse(v)]));
    const {numeral} = numbers(data), {observe, read, value} = partitionTools(data);
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const list = xs => xs.reduceRight((rest,x) => apply(cons,numeral(x),rest),nil);
    const stream = xs => xs.reduceRight((rest,x) => apply(ops.pair,numeral(x),rest),ops.end);
    const mark = apply(ops.mark, "item", "f", "x");
    function unpack(bag) {
      let out = observe(apply(bag, mark, "end"));
      const xs = [];
      while (out !== "end") {
        const [[tag,x],rest] = out;
        if (tag !== "item") throw Error("Invalid multiset observation");
        xs.push(read(x));
        out = rest;
      }
      return xs.sort((a,b)=>a-b);
    }
    function make(shifts) {
      const input = list(shifts), pair = apply(ops.make, input), gap = apply(ops.gap, input);
      return {rows: [ops.left,ops.right].map(side=>unpack(apply(pair,side))),
        order: value(apply(gap,ops.left)), difference: value(apply(gap,ops.right))};
    }
    function coefficients(rows) {
      const degree = Math.max(0,...rows.flat()), result = Array(degree+1).fill(0);
      for (const x of rows[0]) result[x]++;
      for (const x of rows[1]) result[x]--;
      while (result.length && result[result.length-1] === 0) result.pop();
      return result;
    }
    function recover(coeffs) {
      let row = coeffs.slice();
      if (row[0] !== 1) return null;
      const shifts = [];
      while (row.length > 1) {
        const left = stream(row.map(v=>Math.max(v,0))), right = stream(row.map(v=>Math.max(-v,0)));
        const h = value(apply(ops.lead,numeral(row.length-1),left,right));
        if (!h) return null;
        const quot = apply(ops.quot,numeral(h));
        const q = row.map((_,i) => value(apply(quot,numeral(i),left)) - value(apply(quot,numeral(i),right)));
        if (q.slice(-h).some(v=>v!==0)) return null;
        shifts.push(h);
        row = q.slice(0,-h);
      }
      return shifts;
    }
    function moments(rows,k) {
      const probe = apply(ops.weigh,apply(ops.power,numeral(k)));
      return rows.map(xs=>value(apply(probe,apply(ops.bag,list(xs)))));
    }
    return {make, coefficients, recover, moments};
  }

  function windowFiberTools(data) {
    const {layouts, terms} = data.windowFibers;
    const ops = Object.fromEntries(Object.entries(terms).map(([key, term]) => [key, parse(term)]));
    const {numeral} = numbers(data), {observe, value} = partitionTools(data);
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const list = items => items.reduceRight((tail, item) => apply(cons, numeral(item), tail), nil);
    function run(layout, rows) {
      const {n, widths, classes: d, tour} = layout;
      const readings = list(rows.flat());
      const fields = Array.from({length: n*widths.length}, (_, i) => apply(ops.field, numeral(i)));
      const base = [];
      for (let i = 0; i < n; i++) {
        let f = ops.start;
        for (const [r, u, v] of tour) {
          f = apply(ops.edge, fields[r*n + (i+u)%n], fields[r*n + (i+v)%n], f);
        }
        base.push(value(apply(f, readings)));
      }
      const total = (i, k) => value(apply(ops.sum, list(Array.from({length: k}, (_, j) => base[(i+j)%n]))));
      const first = widths[0];
      const slack = value(apply(ops.free, numeral(first/d), numeral(rows[0][0]), numeral(total(0, first))));
      for (let a = 0; a < d; a++) {
        if (!base.some((v, i) => i%d === a && v === 0)) return null;
      }
      for (let r = 0; r < widths.length; r++) {
        const k = widths[r], lift = (k/d)*slack;
        for (let i = 0; i < n; i++) {
          const verdict = observe(apply(ops.fits, numeral(rows[r][i]), numeral(total(i,k)), numeral(lift), "yes", "no"));
          if (verdict === "no") return null;
          if (verdict !== "yes") throw Error("Invalid replay verdict");
        }
      }
      const count = value(apply(ops.ways, numeral(slack), numeral(d-1)));
      function predict(i, k) {
        const q = Math.floor(k/d), s = k%d;
        const low = value(apply(ops.low, numeral(total(i,k)), numeral(slack), numeral(q)));
        const high = s ? low+slack : low;
        const matches = x => s ? value(apply(ops.refine, ...[slack,s-1,d-s-1,low,x].map(numeral))) :
          (x === low ? count : 0);
        return {low, high, matches};
      }
      return {base, slack, count, predict};
    }
    return {layouts, run};
  }

  function dominoStripTools(data) {
    const ops = Object.fromEntries(Object.entries(data.dominoStrips).map(([name, term]) => [name, parse(term)]));
    const {value} = partitionTools(data);
    const columns = [ops.clean, ops.top, ops.bottom, ops.gone];
    const readers = [ops.empty, ops.upper, ops.lower, ops.both];
    function inspect(holes) {
      const strip = holes.reduce((left, mask) => apply(ops.compose, columns[mask], left), ops.identity);
      const count = op => value(apply(op, strip));
      const entry = (i, j) => value(apply(ops.entry, strip, readers[i], readers[j]));
      return {open: count(ops.open), ring: count(ops.ring), twist: count(ops.twist), entry};
    }
    return {inspect};
  }

  function balanceWeightTools(data) {
    const {ask, full, mark, view} = Object.fromEntries(
      Object.entries(data.balanceWeights).map(([key, term]) => [key, parse(term)]));
    const {numeral} = numbers(data), {observe, read} = partitionTools(data);
    const cons = parse(data.partitions.cons), nil = parse(data.partitions.nil);
    const packed = weights => weights.reduce((rest, w) => apply(cons, numeral(w), rest), nil);
    const signs = ["left", "off", "right"];
    const reader = apply(view, ...signs.map(sign => apply(mark, sign, "f", "x")), "end");
    function complete(weights, losses) {
      const result = observe(apply(full, numeral(losses), packed(weights), "yes", "no"));
      if (result !== "yes" && result !== "no") throw Error("Invalid coverage decision");
      return result === "yes";
    }
    function placement(weights, target) {
      let result = observe(apply(ask, packed(weights), numeral(target), reader, "none"));
      if (result === "none") return null;
      const plan = [];
      while (result !== "end") {
        const [[sign, weight], rest] = result;
        if (!signs.includes(sign)) throw Error("Invalid pan assignment");
        plan.push([sign, read(weight)]);
        result = rest;
      }
      return plan;
    }
    return {complete, placement};
  }

  function circleOrderTools(data) {
    const ops=Object.fromEntries(Object.entries(data.circleOrder).map(([k,t])=>[k,parse(t)]));
    const {numeral}=numbers(data), {value,values}=partitionTools(data);
    function pick(n,j) { return value(apply(ops.pick,numeral(n),numeral(j))); }
    function when(n,x) { return value(apply(ops.when,numeral(n),numeral(x))); }
    function sizes(r,x,depth) {
      return values(apply(ops.clip,numeral(depth),apply(ops.sizes,numeral(r),numeral(x))));
    }
    return {pick,when,sizes};
  }

  function pruferTreeTools(data) {
    const ops=Object.fromEntries(Object.entries(data.pruferTrees).map(([name,term])=>[name,parse(term)]));
    const {observe,read,value,values}=partitionTools(data), {numeral}=numbers(data);
    const cons=parse(data.partitions.cons), nil=parse(data.partitions.nil);
    const list=items=>items.reduceRight((rest,item)=>apply(cons,item,rest),nil);
    const edgeReader=apply(ops.edgeReader,"edge","f","x");

    function inspect(word) {
      const n=word.length+2;
      const labels=list(Array.from({length:n},(_,i)=>numeral(i+1)));
      const code=list(word.map(numeral));
      let out=observe(apply(ops.tree,labels,code,edgeReader,"end"));
      const edges=[];
      while (out!=="end") {
        const [[[symbol,a],b],tail]=out;
        if (symbol!=="edge") throw Error("Invalid tree edge");
        edges.push([read(a),read(b)]);
        out=tail;
      }
      const packed=list(edges.slice().reverse().map(([a,b])=>apply(ops.pair,numeral(b),numeral(a))));
      const recovered=values(apply(ops.write,labels,packed));
      const degrees=Array.from({length:n},(_,i)=>value(apply(ops.degree,numeral(i+1),code)));
      const family=value(apply(ops.arrange,code));
      const edgeCount=(a,b)=>value(apply(ops.edgeCount,numeral(a),numeral(b),code));
      return {edges,recovered,degrees,family,edgeCount};
    }
    return {inspect};
  }

  function hilbertFactorTools(data) {
    const {ways,order,read:readWays}=Object.fromEntries(
      Object.entries(data.hilbertFactors).map(([k,v])=>[k,parse(v)]));
    const {observe,read}=partitionTools(data), {numeral}=numbers(data);
    const reader=apply(readWays,"row","pureP","pureQ","mixed","base","end");
    const tags=["pureP","pureQ","mixed"];
    function inspect(m,p,a,b) {
      const h=apply(order,numeral(m),numeral(p));
      const period=read(observe(apply(h,"f","x")));
      let out=observe(apply(reader,apply(ways,h,numeral(a),numeral(b))));
      const rows=[];
      while (out!=="end") {
        const [[tag,word],tail]=out;
        if (tag!=="row") throw Error("Invalid factorization list");
        const row=[];
        let current=word;
        while (current!=="base") {
          const [action,next]=current, index=tags.indexOf(action);
          if (index<0) throw Error("Invalid factor action");
          row.push(index);
          current=next;
        }
        rows.push(row);
        out=tail;
      }
      return {period,rows};
    }
    return {inspect};
  }

  function divisorLampTools(data) {
    const terms=Object.fromEntries(Object.entries(data.divisorLamps).map(([k,v])=>[k,parse(v)]));
    const cons=parse(data.partitions.cons), nil=parse(data.partitions.nil);
    const off=["K",numbers(data).I], {observe}=partitionTools(data);
    const reader=apply(terms.read,"lit","dark","end");
    const board=row=>row.reduceRight((tail,on)=>apply(cons,on?"K":off,tail),nil);
    const change=parse(data.divisorChains.change), local=parse(data.divisorChains.local);
    function pass(row,reverse=false) {
      return decode(observe(apply(reader,apply(reverse?terms.recover:terms.light,board(row)))));
    }
    function chains(row) {
      if(row.length!==16) throw Error("Expected 16 lamps");
      const read=t=>decode(normalizeList(apply(reader,t)));
      const raw=board(row), encoded=apply(change,raw), step=apply(local,encoded);
      return [read(encoded),read(step),read(apply(change,step))];
    }
    function decode(out) {
      const result=[];
      while (out!=="end") {
        const [mark,tail]=out;
        if (mark!=="lit" && mark!=="dark") throw Error("Invalid lamp state");
        result.push(mark==="lit");
        out=tail;
      }
      return result;
    }
    function period(row) {
      const first=row.findIndex(Boolean)+1;
      let q=1;
      while (first && first*2**q<=row.length) q*=2;
      return q;
    }
    const cut=Object.fromEntries(Object.entries(data.primeCutoffs).map(([k,t])=>[k,parse(t)]));
    function cutoff(row,p) {
      if(row.length!==16 || ![2,3,5].includes(p)) throw Error("Invalid prime cutoff");
      const read=t=>decode(normalizeList(apply(reader,t)));
      const encoded=apply(cut.encode,board(row)), step=apply(p===2?local:cut[p],encoded);
      return [read(encoded),read(step),read(apply(cut.decode,step))];
    }
    return {pass,period,chains,cutoff};
  }

  function fairDrawTools(data) {
    const {observe,read}=partitionTools(data);
    const terms=Object.fromEntries(Object.entries(data.fairDraws).map(([k,v])=>[k,parse(v)]));
    const cons=parse(data.partitions.cons), nil=parse(data.partitions.nil);
    const head=apply(cons,"K"), tail=apply(cons,["K",numbers(data).I]);
    const digit=apply(terms.digitReader,"mark","head","tail","end","f","x");
    const pair=apply(terms.pairReader,"mark","join","head","tail","end","f","x");
    function draw(mode,tape) {
      const stream=[...tape].reduceRight((u,toss)=>[toss==="H"?head:tail,u],nil);
      const out=observe(apply(terms[mode],mode==="one"?digit:pair,"wait",stream));
      if (out==="wait") return null;
      const [[tag,item],suffix]=out;
      if (tag!=="mark") throw Error("Invalid draw");
      let value;
      if (mode==="one") value=[read(item)];
      else {
        const [[join,x],y]=item;
        if (join!=="join") throw Error("Invalid pair");
        value=[read(x),read(y)];
      }
      let rest=suffix, unused="";
      while (rest!=="end") {
        const [toss,next]=rest;
        if (toss!=="head" && toss!=="tail") throw Error("Invalid toss");
        unused+=toss==="head"?"H":"T";
        rest=next;
      }
      return {value,unused};
    }
    return {draw};
  }

  function prefixPathTools(data) {
    const {I,N,B,numeral}=numbers(data), zero=numeral(0);
    const {observe,read}=partitionTools(data);
    const {examples,pack,reader}=data.prefixPaths;
    const solve=parse(pack), entry=parse(reader);
    const {nil,cons,fold,read:readNumber}=Object.fromEntries(
      Object.entries(data.partitions).map(([k,v])=>[k,parse(v)]));
    const literal=apply(entry,"entry","L","R","root");
    const numeric=apply(entry,apply(readNumber,"entry","f","x"),N,apply(B,numeral(2)),I);
    const cache=new Map();

    function entries(result,view) {
      let row=observe(apply(result,apply(fold,view,"end"),"fail"));
      if (row==="fail") return null;
      const values=[];
      while (row!=="end") {
        const [[tag,value],tail]=row;
        if (tag!=="entry") throw Error("Invalid path list");
        values.push(value);
        row=tail;
      }
      return values;
    }
    function word(t) {
      const letters=[];
      while (t!=="root") {
        const [move,rest]=t;
        if (move!=="L" && move!=="R") throw Error("Invalid path move");
        letters.push(move);
        t=rest;
      }
      return letters.reverse().join("");
    }
    function inspect(lengths,ordered) {
      const key=[ordered,...lengths].join("/");
      if (cache.has(key)) return cache.get(key);
      const requests=lengths.reduceRight((tail,d)=>apply(cons,numeral(d),tail),nil);
      const result=apply(solve,ordered ? zero : cons,requests);
      const raw=entries(result,literal);
      let rows=null;
      if (raw!==null) {
        const values=entries(result,numeric);
        rows=raw.map((t,i)=>{
          const path=word(t), n=read(values[i]);
          if (path.length!==lengths[i] || [...path].reduce((a,x)=>x==="L"?a+1:2*a,1)!==n)
            throw Error("Path readings disagree");
          return {path,n};
        });
      }
      cache.set(key,rows);
      return rows;
    }
    return {examples,inspect};
  }

  function tripleProductTools(data) {
    const {I,numeral} = numbers(data), zero=numeral(0);
    const {value,observe,read} = partitionTools(data);
    const terms=Object.fromEntries(Object.entries(data.tripleProducts).map(([k,v])=>[k,parse(v)]));
    const reader=apply(parse(data.pythagorean.reader),"row","f","x");
    const cache=new Map();
    function options(n) {
      const choices=[];
      for (let z=Math.floor(n/7)+1;6*z<n;z++) choices.push({u:7*z-n,t:n-6*z});
      return choices;
    }
    function inspect(n,index,raised) {
      const key=[n,index,raised].join("/");
      if (cache.has(key)) return cache.get(key);
      const choices=options(n), choice=choices[index];
      const answer=apply(terms.ask,numeral(n),terms.rules);
      const found=value(apply(answer,["K",I],zero));
      const rows=[];
      if (found) {
        const pair=choice && index!==choices.length-1
          ? apply(terms.forge,numeral(choice.u),numeral(choice.t)) : apply(answer,I,zero);
        for (const side of ["K",zero]) {
          const triple=[pair,side], selected=raised ? [terms.grow,triple] : triple;
          const [[[tag,a],b],c]=observe([selected,reader]);
          if (tag!=="row") throw Error("Malformed triple");
          rows.push([read(a),read(b),read(c)]);
        }
        const [x,y]=rows.map(row=>row.reduce((p,a)=>p*a,1));
        if ((raised ? x===y : x!==y) || rows.some(row=>row.reduce((s,a)=>s+a,0)!==n+(raised?3:0)))
          throw Error("Triple measurements disagree");
      }
      cache.set(key,rows);
      return rows;
    }
    return {options,inspect};
  }

  function coreHookTools(data) {
    const {numeral,I} = numbers(data), {value} = partitionTools(data);
    const at=parse(data.forward.at), allow=parse(data.forward.allow), unit=parse(data.forward.unit);
    const {witness,hits}=Object.fromEntries(Object.entries(data.coreHooks).map(([k,v])=>[k,parse(v)]));
    const zero=numeral(0), cache=new Map();

    return function inspect(steps,h) {
      const key=steps.join(",")+"/"+h;
      if (cache.has(key)) return cache.get(key);
      const stream=steps.reduce((r,d)=>apply(allow,numeral(d),r),unit);
      const ways=value(apply(at,numeral(h),stream));
      const previous=[0];
      for (let i=1;i<=h;i++) previous.push(steps.find(d=>d<=i && previous[i-d]!==undefined));
      if (Boolean(ways)!==(previous[h]!==undefined)) throw Error("Hook implication disagrees with step sums");
      const summands=[], beads=[], cells=[];
      if (ways) {
        for (let i=h;i>0;i-=previous[i]) summands.push(previous[i]);
      } else {
        const r=apply(witness,numeral(h),stream);
        for (let i=h;i>0;i--) {
          const bit=value(apply(at,numeral(i),r,I,zero));
          if (bit) beads.push(i);
        }
        const rows=beads.map((b,i)=>b-beads.length+i+1);
        rows.forEach((w,i)=>cells.push(Array.from({length:w},(_,j)=>
          w-j+rows.slice(i+1).filter(other=>other>j).length)));
        for (const d of [...steps,h]) {
          const count=value(apply(hits,numeral(h+1),numeral(d),r));
          if (count!==cells.flat().filter(n=>n===d).length || (d===h)!==(count>0))
            throw Error("Witness disagrees with its cell hooks");
        }
      }
      const result={ways,summands,beads,cells};
      cache.set(key,result);
      return result;
    };
  }

  function semigroupTools(data) {
    const {numeral,I,B} = numbers(data), {value} = partitionTools(data);
    const {terms,cases} = data.semigroupCarries;
    const t=Object.fromEntries(Object.entries(terms).map(([k,s])=>[k,parse(s)]));
    const zero=numeral(0), models=new Map();
    function model(index) {
      if (models.has(index)) return models.get(index);
      const {coins,word}=cases[index], m=word.length;
      const wrap=word.reduceRight((tail,d)=>apply(B,[t.pair,numeral(d)],tail),I);
      const ring=[t.cycle,wrap];
      const starts=word.map((_,i)=>value(apply(t.base,numeral(m),numeral(i),ring)));
      const last=Math.max(...starts)-m, limit=last+2*m;
      const direct=[true];
      for (let n=1;n<=limit;n++) direct.push(coins.some(a=>a<=n && direct[n-a]));
      if (starts.some((w,i)=>w!==direct.findIndex((ok,n)=>ok && n%m===i)))
        throw Error("Carry word disagrees with coin addition");
      const status=new Map(), sums=new Map();
      function member(n) {
        if (!status.has(n)) {
          const result=value(apply(t.member,numeral(m),numeral(n),ring,I,zero));
          if (result!==Number(direct[n])) throw Error("Membership disagrees with coin addition");
          status.set(n,Boolean(result));
        }
        return status.get(n);
      }
      function add(i,j) {
        const key=i*m+j;
        if (!sums.has(key)) {
          const x=apply(t.pair,numeral(i),zero), y=apply(t.pair,numeral(j),zero);
          const joined=apply(t.join,numeral(m),ring,x,y);
          const r=value([joined,"K"]), carry=value([joined,zero]);
          const total=starts[i]+starts[j];
          if (r!==(i+j)%m || starts[r]+m*carry!==total) throw Error("Invalid coordinate sum");
          sums.set(key,{r,carry,total});
        }
        return sums.get(key);
      }
      const symmetric=value(apply(t.symmetric,numeral(m),ring,I,zero))===1;
      const reverse=word.slice().reverse();
      const rotation=word.findIndex((_,k)=>word.every((digit,i)=>digit===reverse[(k+i)%m]));
      if ((rotation>=0)!==symmetric) throw Error("The SK reflection test disagrees with the word");
      const result={coins,word,m,starts,last,limit,member,add,symmetric,rotation};
      models.set(index,result);
      return result;
    }
    return model;
  }

  function rulerTools(data) {
    const {numeral} = numbers(data), {value} = partitionTools(data);
    const {terms,examples} = data.rulers;
    const t = Object.fromEntries(Object.entries(terms).map(([k,s]) => [k,parse(s)]));
    const zero = numeral(0);
    const streams = examples.map(pair => pair.map(marks => {
      let r = t.blank;
      for (let i=marks.at(-1); i>=0; i--) r=apply(t.pair,marks.includes(i) ? "K" : zero,r);
      return r;
    }));
    const cache = new Map();
    function measure(index, mode, d) {
      const key = [index,mode,d].join("/");
      if (cache.has(key)) return cache.get(key);
      const result = examples[index].map((marks,side) => {
        const width = marks.at(-1), r = streams[index][side], shift = numeral(d);
        let term, hits;
        if (mode === "ends") {
          term=apply(t.ends,shift,numeral(width-d),r);
          hits=[d,width-d].filter(x => marks.includes(x));
        } else {
          const pairs=apply(t.overlap,shift,r);
          const word=mode === "triple" ? apply(t.overlap,shift,pairs) : pairs;
          term=apply(t.count,numeral(width+1),word);
          hits=marks.filter(x => marks.includes(x+d) && (mode!=="triple" || marks.includes(x+2*d)));
        }
        const count=value(term);
        if (count!==hits.length) throw Error("Ruler observation disagrees with direct placement");
        return {marks,hits,count};
      });
      cache.set(key,result);
      return result;
    }
    return {examples,measure};
  }

  function heapProbeTools(data) {
    const {numeral} = numbers(data), {observe, value} = partitionTools(data);
    const terms = Object.fromEntries(Object.entries(data.heapProbes).map(([k,s]) => [k,parse(s)]));
    const nil = numeral(0);
    const options = (...items) => items.reduceRight((tail,x) => apply(terms.pre,x,tail),nil);
    const heap = n => [terms.heap,numeral(n)];
    const games = [options(options(nil)), heap(1), heap(2), apply(terms.join,heap(1),heap(2))];
    const reports = new Map(), ranks = new Map();
    function rank(index) {
      if (!ranks.has(index)) ranks.set(index,value([terms.rank,games[index]]));
      return ranks.get(index);
    }
    function hit(index, offered) {
      const key = index + "/" + offered.join(",");
      if (!reports.has(key)) {
        const menu = options(...offered.map(n => numeral(n)));
        const result = observe(apply(terms.hit,menu,games[index],"yes","no"));
        if (result !== "yes" && result !== "no") throw Error("Malformed game outcome");
        reports.set(key,result === "yes");
      }
      return reports.get(key);
    }
    return {rank,hit};
  }

  function rootLiftTools(data) {
    const {numeral,I,N} = numbers(data), {value} = partitionTools(data);
    const terms=Object.fromEntries(Object.entries(data.rootLifts.terms).map(([k,s])=>[k,parse(s)]));
    const readers=data.rootLifts.readers.map(s=>parse(s)), zero=numeral(0);
    const cases=[[2,2,0,0],[2,4,2,0],[2,4,0,0],[2,2,1,1],[5,5,2,1],[5,5,3,1]];
    const memo=new Map();
    function lift(index) {
      if (memo.has(index)) return memo.get(index);
      const [p,m,a,c]=cases[index], f=x=>x*x+c;
      let table=I;
      for (let s=p-1;s>=0;s--) {
        let inv=0;
        if (s) {inv=1; while (s*inv%p!==1) inv++;}
        table=apply(terms.pair,numeral(inv),table);
      }
      const response=apply(terms.lift,numeral(p),numeral(m),[terms.look,table],
        c ? terms.plusOne : terms.square,numeral(a));
      const code=value(apply(response,numeral(p+1),N,zero));
      const digits=code===p+1 ? Array.from({length:p},(_,j)=>j) : code ? [code-1] : [];
      const roots=digits.map(t=>a+m*t), candidates=Array.from({length:p},(_,t)=>a+m*t);
      if (roots.join()!==candidates.filter(x=>f(x)%(p*m)===0).join()) throw Error("Lift disagrees with substitution");
      const u=f(a)/m%p, v=f(a+m)/m%p, report={p,m,a,c,u,v,roots,candidates};
      memo.set(index,report);
      return report;
    }
    function complete(input) {
      const term=apply(terms.complete,...input.map(b=>b ? "K":zero));
      const bits=readers.map(r=>value(apply(term,r,I,zero)));
      let diffs=[...input];
      const coeff=[];
      for (const scale of [8,8,4,4,1,1]) {
        coeff.push(scale*diffs[0]);
        diffs=diffs.slice(1).map((b,j)=>b^diffs[j]);
      }
      for (let x=0;x<16;x++) {
        let y=0;
        for (let j=coeff.length-1;j>=0;j--) y=coeff[j]+(x-j)*y;
        if ((y%16+16)%16!==8*bits[x%8]) throw Error("Interpolated polynomial disagrees with SK");
      }
      return {bits,coeff};
    }
    return {cases,lift,complete};
  }

  function primitiveRootTools(data) {
    const {B,I,numeral} = numbers(data), {value} = partitionTools(data);
    const {terms,examples,points} = data.primitiveRoots;
    const t = Object.fromEntries(Object.entries(terms).map(([k,s])=>[k,parse(s)]));
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    const zero = numeral(0), memo = new Map();
    const list = items => items.reduceRight((tail,x)=>apply(cons,x,tail),nil);
    function tree(items) {
      if (items.length===1) return items[0];
      const mid=items.length/2;
      return apply(t.pair,tree(items.slice(0,mid)),tree(items.slice(mid)));
    }
    function orbit(h,p) {
      const xs=[1];
      for (let x=h;x!==1;x=x*h%p) xs.push(x);
      return xs;
    }
    function powers(n) {
      const factors=new Map();
      for (let q=2;q<=n;q++) {
        let e=0;
        while (n%q===0) {e++; n/=q;}
        if (e) factors.set(q,e);
      }
      return factors;
    }
    function solve(i,mode) {
      const key=i+"/"+mode;
      if (memo.has(key)) return memo.get(key);
      const [p,a,b]=examples[i], group=points[p].map(s=>parse(s)), unit=group[0];
      const table=items=>{
        const padded=[...items];
        while (padded.length & (padded.length-1)) padded.push(items[0]);
        return tree(padded);
      };
      const action=h=>[t.flip,table(group.map((_,j)=>group[h*(j+1)%p-1]))];
      const read=table(group.map((_,j)=>numeral(j+1)));
      const home=table(group.map((_,j)=>j===0?"K":zero));
      const m=orbit(a,p).length, n=orbit(b,p).length;
      const left=powers(m), right=powers(n);
      const rows=[...new Set([...left.keys(),...right.keys()])].sort((u,v)=>u-v)
        .map(q=>[q,left.get(q)||0,right.get(q)||0]);
      const profile=list(rows.map(row=>apply(t.factor,...row.map(numeral))));
      const k=value([t.weight,profile]), f=action(a), g=action(b);
      const actions=[f,g,apply(B,f,g),apply(B,f,[numeral(2),g]),apply(t.merge,profile,f,g)];
      const h=actions[mode], at=e=>value([apply(numeral(e),h,unit),read]);
      const result=at(1), cycle=orbit(result,p), full=p-1;
      const exps=[...powers(full).keys()].map(q=>full/q);
      const probes=[full,...exps].map(e=>[e,at(e)]);
      const passed=value(apply(t.check,unit,home,h,numeral(full),list(exps.map(numeral)),I,zero));
      if (!!passed!==(cycle.length===full) || probes.some(([e,r])=>cycle[e%cycle.length]!==r))
        throw Error("SK certificate and residue orbit disagree");
      const report={p,a,b,m,n,rows,k,result,cycle,probes,passed};
      memo.set(key,report);
      return report;
    }
    return {examples,solve};
  }

  function sharedPickTools(data) {
    const {numeral} = numbers(data), {values} = partitionTools(data);
    const terms = data.sharedPicks.map(row=>parse(row.term));
    return (i,x)=>{
      const {n,prefixes} = data.sharedPicks[i];
      // This one reduction receives only the late value, never a prefix or a row number.
      const ids = values(apply(terms[i],numeral(x)));
      if (ids.length!==n || new Set(ids).size!==n || !ids.includes(2*n-1) ||
          ids.some(j=>j<1 || j>2*n-1)) throw Error("Invalid position list");
      const rows = prefixes.map(prefix=>{
        const xs = [...prefix,x], chosen = ids.map(j=>xs[j-1]);
        const sum = chosen.reduce((a,b)=>a+b,0);
        if (sum%n) throw Error("Shared positions fail on this row");
        return {xs,chosen,sum,mean:sum/n};
      });
      return {ids,rows};
    };
  }

  function integerMeanTools(data) {
    const {numeral} = numbers(data), {values} = partitionTools(data);
    const eg = data.integerMean, terms = eg.examples.map(s=>parse(s.term));
    const cons = parse(data.partitions.cons), out = parse(eg.out);
    function solve(i,x) {
      const {n,prefix,stages,slots} = eg.examples[i];
      const xs = [...prefix,x], last = xs.length;
      const [mean,...ids] = values(apply(terms[i],out,numeral(x),apply(cons,numeral(last))));
      if (ids.length!==n || new Set(ids).size!==n || ids.some(j=>j<1 || j>last) ||
          ids.reduce((s,j)=>s+xs[j-1],0)!==mean*n) throw Error("Invalid SK witness");
      let y=x, w=[last];
      const path=stages.map(({fixed,rows})=>{
        const old=y, p=rows.length, r=fixed ? null : y%p;
        const [c,u]=rows[fixed ? 0:r];
        y=fixed ? c:c+Math.floor(y/p);
        w=fixed ? [...u]:[...u,...w];
        return {old,p,r,c,value:y,ids:[...w]};
      });
      if (y!==mean || w.join()!==ids.join()) throw Error("Stage trace disagrees with SK");
      return {mean,ids,xs,slots,path};
    }
    return {solve,examples:eg.examples};
  }

  function harmonicTools(data) {
    const {numeral} = numbers(data), {observe,read} = partitionTools(data);
    const terms = Object.fromEntries(Object.entries(data.harmonic).map(([k,s])=>[k,parse(s)]));
    const run = (op,...args) => read(observe(apply(op,...args.map(numeral),"f","x")));
    const rows = [[1,2],[5,2],[13,2],[1,4],[1,1],[3,3]];
    function score(i,e) {
      const [a,d] = rows[i], xs = [a,a+d,a+2*d,a+3*d];
      const odd = d%2===0, c = a+3*d/2;
      const h = Math.ceil(d/2);
      const count = odd ? run(terms.row,a,h,4,e) : run(terms.peak,a,h,4);
      const value = odd ? count : -e*count;
      // The exact fraction is an independent check, never an input to SK.
      let p = 0n, q = 1n;
      for (const x of xs) {
        const b = BigInt(x)**BigInt(e);
        p = p*b+q;
        q *= b;
      }
      let u=p, v=q;
      while (v) [u,v] = [v,u%v];
      p /= u;
      q /= u;
      let rest = value<0 ? q : p;
      for (let j=0;j<Math.abs(value);j++) {
        if (rest%2n) throw Error("Missing factor of two");
        rest /= 2n;
      }
      if (rest%2n===0n || (value<0 ? p:q)%2n===0n) throw Error("Unexpected factor of two");
      return {xs,e,odd,c,value,p,q,count,h,rest};
    }
    return {score,rows};
  }

  function fourSquareTools(data) {
    const {numeral} = numbers(data), {observe,read} = partitionTools(data);
    const t = Object.fromEntries(Object.entries(data.fourSquares).map(([key,s])=>[key,parse(s)]));
    const pair = parse(data.rationals.pair), reader = apply(t.read,"out","f","x");
    const code = a => apply(pair,numeral(Math.max(0,a)),numeral(Math.max(0,-a)));
    const pack = x => apply(t.quad,...x.map(code));
    const norm = x => x.reduce((s,a)=>s+a*a,0);
    const memo = new Map();
    const examples = [
      [[1,0,1,1],[1,1,0,1]], [[1,1,1,0],[0,2,1,1]], [[1,2,0,0],[2,0,3,0]]
    ];
    function multiply(x,y,reverse=false) {
      const key = [x,y,reverse].join("/");
      if (memo.has(key)) return memo.get(key);
      const z = apply(reverse ? [t.swap,t.mul] : t.mul,pack(x),pack(y));
      const out = [t.p0,t.p1,t.p2,t.p3].map(pick=>{
        const [[tag,a],b] = observe(apply(z,pick,reader));
        if (tag!=="out") throw Error("Expected two counts");
        return read(a)-read(b);
      });
      if (norm(out)!==norm(x)*norm(y)) throw Error("Incorrect product of norms");
      memo.set(key,out);
      return out;
    }
    function descend(p,reverse=false) {
      const squares = new Map();
      for (let a=0;a<=Math.floor(p/2);a++) squares.set(a*a%p,a);
      let x;
      for (const [q,a] of squares) {
        const b = squares.get(p-1-q);
        if (b!==undefined) { x = [a,b,1,0]; break; }
      }
      if (!x) throw Error("Missing prime seed");
      const start = x, steps = [];
      let m = norm(x)/p;
      if (!Number.isInteger(m) || m<1 || m>=p) throw Error("Invalid seed");
      while (m>1) {
        const r = x.map(a=>{
          const b = Math.abs(a)%m;
          return Math.sign(a)*(2*b>m ? b-m : b);
        });
        const k = norm(r)/m;
        const conjugate = r.map((a,i)=>i ? -a : a);
        const z = multiply(x,conjugate,reverse);
        const y = z.map(a=>a/m);
        if (!y.every(Number.isInteger) || !Number.isInteger(k) || k<1 || k>=m || norm(y)!==k*p)
          throw Error("Invalid descent");
        steps.push({m,x,r,z,k,y});
        x = y;
        m = k;
      }
      return {start,steps,out:x};
    }
    return {norm,examples,multiply,descend};
  }

  function wilsonTools(data) {
    const {numeral} = numbers(data), {value,values} = partitionTools(data);
    const mate = parse(data.wilson.mate), moves = parse(data.wilson.moves);
    const roots = parse(data.wilson.roots), join = parse(data.wilson.join);
    const us = [1,2,4,7,8,11,13,14], saved = new Map();
    const named = (n,a) => apply(mate,numeral(n),numeral(a));
    function partner(a,x) {
      return us.find(y=>x*y%15===a);
    }
    function square(b,x) {
      const top = partner(2,x), bottom = partner(b,x);
      return [x,top,bottom,partner(2,bottom)];
    }
    const left = [square(8,1),square(8,7)], right = [square(7,1),square(7,4)];
    const pi = new Map(left.flat().map((x,i)=>[x,right.flat()[i]]));
    function step(a,x) {
      const key = a*15+x;
      if (!saved.has(key)) {
        const y = value([named(15,a),numeral(x)]);
        if (y!==partner(a,x)) throw Error("Incorrect SK partner");
        saved.set(key,y);
      }
      return saved.get(key);
    }
    function walk(b,x) {
      const path = [x];
      for (const a of [1,2,1]) path.push(step(a,path.at(-1)));
      return {path,end:step(b,x)};
    }
    const witnesses = b => values(apply(moves,numeral(15),numeral(2),numeral(b)));
    const fixed = (n,a) => values(apply(roots,numeral(n),numeral(a)));
    const combine = (n,a,b,x) => value(apply(join,named(n,1),named(n,a),named(n,b),numeral(x)));
    return {us,left,right,pi,step,walk,witnesses,fixed,combine};
  }

  function carmichaelTools(data) {
    const {numeral} = numbers(data), {values} = partitionTools(data);
    const back = parse(data.carmichael.back), mask = parse(data.carmichael.mask);
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    const saved = new Map();
    const plans = [
      {n:561n, primes:[3,11,17], period:80, tests:[[560],[35,70,140,280,560],[1,2,4,8,16,80]]},
      {n:8911n, primes:[7,19,67], period:198, tests:[[8910],[4455,8910],[1,2,6,18,198]]},
      {n:52249191673861n, primes:[7,13,19,31,61,109,271,541], period:540,
        tests:[[52249191673860],[1,5,15,45,135,270,540],[36,60,270],[60,108,270]]}
    ];
    function gcd(a,b) {
      while (b) [a,b] = [b,a%b];
      return a;
    }
    function power(e,n) {
      let x = 2n, y = 1n;
      while (e) {
        if (e%2) y = y*x%n;
        e = Math.floor(e/2);
        x = x*x%n;
      }
      return y;
    }
    function inspect(i,j) {
      const {n,primes,period,tests} = plans[i], exps = tests[j];
      const cuts = exps.map(e=>gcd(power(e,n)-1n,n));
      let blocks = [n];
      const history = [];
      for (const g of cuts) {
        blocks = blocks.flatMap(b=>{
          const d = gcd(g,b);
          return [d,b/d].filter(x=>x>1n);
        }).sort((a,b)=>Number(a-b));
        history.push(blocks);
      }
      const rows = primes.map(p=>cuts.map(g=>Number(g%BigInt(p)===0n)));
      if (new Set(rows.map(String)).size!==blocks.length) throw Error("Partition mismatch");
      function replay(k) {
        const p = primes[k];
        let t = 1;
        while (t<p && power(t,BigInt(p))!==1n) t++;
        if (t>=p || period%t) throw Error("Invalid local order");
        const key = [i,j,k].join();
        if (!saved.has(key)) {
          const small = exps.map(e=>e>period ? e%period : e);
          const list = small.reduceRight((tail,x)=>apply(cons,numeral(x),tail),nil);
          const hits = values(apply(mask,[back,numeral(t)],list));
          if (String(hits)!==String(rows[k])) throw Error("SK order test disagrees with gcd");
          saved.set(key,{t,hits,small});
        }
        return saved.get(key);
      }
      return {n,primes,period,exps,cuts,history,blocks,rows,replay};
    }
    return {plans,inspect};
  }

  function clockTools(data) {
    const {B, numeral} = numbers(data), {observe, read} = partitionTools(data);
    const {clock, meet, read:reader} = Object.fromEntries(
      Object.entries(data.clockMeet).map(([k, s]) => [k, parse(s)]));
    function result(t) {
      const out = observe(apply(t, apply(reader, "pair", "f", "x"), "never"));
      if (out === "never") return null;
      if (out[0][0] !== "pair") throw Error("Malformed schedule");
      return [read(out[0][1]), read(out[1])];
    }
    return inputs => {
      const [x, y, z] = inputs.map(c => c === null ? numeral(0) : apply(clock, ...c.map(numeral)));
      const both = apply(meet, x, y);
      if (z === undefined) return result(both);
      const left = result(apply(meet, both, z));
      const right = result(apply(B, [meet, x], [meet, y], z));
      if (String(left) !== String(right)) throw Error("Clock composition failed");
      return left;
    };
  }

  function rationalTools(data) {
    const {numeral, N} = numbers(data), {observe, read, value} = partitionTools(data);
    const {pair, left, right, path, run, join} = Object.fromEntries(
      Object.entries(data.rationals).map(([k, s]) => [k, parse(s)]));
    const reader = apply(parse(data.clockMeet.read), "pair", "f", "x");
    function encode([a, b]) {
      if (![a, b].every(n => Number.isSafeInteger(n) && n > 0)) throw Error("Expected a positive fraction");
      return apply(pair, numeral(a), numeral(b));
    }
    const one = encode([1, 1]);
    function fraction(t) {
      const [[tag, a], b] = observe([t, reader]);
      if (tag !== "pair") throw Error("Malformed fraction");
      return [read(a), read(b)];
    }
    function inspect(input) {
      const x = encode(input);
      let t = observe(apply(path, x, "L", "R", "end"));
      const letters = [];
      while (t !== "end") {
        if (!Array.isArray(t) || !["L", "R"].includes(t[0])) throw Error("Malformed path");
        letters.push(t[0]);
        t = t[1];
      }
      return {word:letters.reverse().join(""), reduced:fraction(apply(run, x, one)),
        flipped:fraction(apply(path, x, right, left, one)), depth:value(apply(path, x, N, N, numeral(0)))};
    }
    return {inspect, combine:(x, y) => fraction(apply(join, encode(x), encode(y)))};
  }

  function rootTools(data) {
    const {numeral} = numbers(data), {observe, read} = partitionTools(data);
    const root = parse(data.rootTwo.root);
    const left = parse(data.rationals.left), right = parse(data.rationals.right);
    const reader = apply(parse(data.clockMeet.read), "pair", "f", "x");
    const handler = apply(parse(data.rootTwo.both), "bounds", "pair", "f", "x");
    function unpack([[tag, a], b]) {
      if (tag !== "pair") throw Error("Expected a fraction");
      return [read(a), read(b)];
    }
    return n => {
      const [[tag, lo], hi] = observe(apply(root, numeral(n), handler));
      if (tag !== "bounds") throw Error("Expected two endpoints");
      const [a, b] = unpack(lo), [c, d] = unpack(hi);
      if (a*a - 2*b*b !== -1 || c*c - 2*d*d !== 1 || b*c - a*d !== 1)
        throw Error("Invalid square root bounds");
      // K extracts the lower endpoint. Move LR to the end of its path.
      const last = [right, [left, apply(root, numeral(n), "K")]];
      const [e, f] = unpack(observe([last, reader]));
      if (d !== f || c+e !== 3*d) throw Error("Reordered paths failed the sum check");
      return {a, b, c, d, e};
    };
  }

  function quadraticTools(data) {
    const {B, numeral} = numbers(data), {observe, read, value} = partitionTools(data);
    const pair = parse(data.rationals.pair);
    const reader = apply(parse(data.clockMeet.read), "pair", "f", "x");
    const {turn, add, act} = Object.fromEntries(
      Object.entries(data.quadratic).map(([k, s]) => [k, parse(s)]));
    const encode = ([a,b]) => apply(pair, numeral(a), numeral(b));
    const unit = encode([1,0]);
    function result(t) {
      const [[tag,a],b] = observe([t,reader]);
      if (tag !== "pair") throw Error("Expected a coefficient pair");
      return [read(a), read(b)];
    }
    function twice(p) {
      const x = encode(p);
      return [result([turn,x]), result(apply(B, turn, turn, x))];
    }
    function combine(p, q) {
      const x = encode(p), y = encode(q);
      const product = result(apply(B, [act,x], [act,y], unit));
      const direct = result(apply(act, x, y));
      if (String(product) !== String(direct)) throw Error("Composition disagrees with application");
      return {sum:result(apply(add, x, y)), product};
    }
    const {stays, seek, factors, hit} = Object.fromEntries(
      Object.entries(data.quadraticPrimes).map(([k, s]) => [k, parse(s)]));
    function yes(t) {
      const answer = observe(apply(t, "yes", "no"));
      if (answer !== "yes" && answer !== "no") throw Error("Expected a choice");
      return answer === "yes";
    }
    // The picker supplies primes only. Stays is not a general primality test.
    function classify(p) {
      const n = numeral(p);
      if (yes([stays,n])) return {prime:true};
      const s = p === 2 ? 0 : value([seek,n]);
      if (p !== 2 && !s) throw Error("Missing factor witness");
      const give = apply(factors,n,numeral(s));
      const x = p === 2 ? [0,1] : result([give,"K"]);
      const y = p === 2 ? [0,1] : result([give,numeral(0)]);
      const xy = result(apply(act,encode(x),encode(y)));
      const hits = [x,y,xy].map(z => yes(apply(hit,n,encode(z))));
      if (hits[0] || hits[1] || !hits[2]) throw Error("Invalid divisibility witness");
      const other = xy.map(k => k/p);
      if (!other.every(Number.isInteger) ||
          String(result(apply(act,encode([p,0]),encode(other)))) !== String(xy))
        throw Error("Factorizations disagree");
      return {prime:false, x, y, xy, other, hits};
    }
    return {twice, combine, classify};
  }

  function signedTools(data) {
    const {I, A, B, numeral} = numbers(data), {observe, read} = partitionTools(data);
    const {mix, double, flip, clean} = Object.fromEntries(
      Object.entries(data.signed).map(([k,s]) => [k,parse(s)]));
    const add = parse(data.quadratic.add), act = parse(data.quadratic.act);
    const first = apply(mix, double, add, apply(mix, I, A, B));
    const other = apply(mix, I, add, act);
    const pair = parse(data.rationals.pair);
    const handler = apply(parse(data.rootTwo.both), "out", "pair", "f", "x");
    const two = (a,b) => apply(pair, numeral(a), numeral(b));
    const encode = ([a,b,c,d]) => apply(pair, two(a,b), two(c,d));
    function unpack([[name,a],b]) {
      if (name !== "pair") throw Error("Expected two counts");
      return [read(a),read(b)];
    }
    function counts(t) {
      const [[tag,x],y] = observe([t,handler]);
      if (tag !== "out") throw Error("Expected two differences");
      return [...unpack(x), ...unpack(y)];
    }
    return (p,q) => {
      const x = encode(p), y = encode(q);
      const product = apply(first,x,y);
      const left = counts(product);
      const right = counts([flip,apply(other,[flip,x],[flip,y])]);
      if (String(left) !== String(right)) throw Error("Raw counts disagree");
      return {left, right, trimmed:counts([clean,product])};
    };
  }

  function boxTools(data) {
    const {numeral} = numbers(data), {observe, read, value} = partitionTools(data);
    const diff = parse(data.surjections.diff), fill = parse(data.surjections.fill);
    const reader = apply(parse(data.clockMeet.read), "pair", "f", "x");
    const count = (n,k,r) => value(apply(fill,numeral(n),numeral(k),numeral(r)));
    return (n,k,r) => {
      const rows = [];
      for (let j = 0; j <= k; j++) {
        const row = [];
        for (let i = 0; i <= k-j; i++) {
          const t = apply(diff,numeral(n),numeral(j),numeral(r+i));
          const [[tag,p],q] = observe([t,reader]);
          if (tag !== "pair") throw Error("Expected a signed difference");
          const plus = read(p), minus = read(q);
          row.push({plus, minus, net:plus-minus});
        }
        rows.push(row);
      }
      const total = count(n,k,r);
      const old = n ? count(n-1,k,r) : 0;
      const fewer = n && k ? count(n-1,k-1,r) : 0;
      if (rows[k][0].net !== total || (n && (k+r)*old+k*fewer !== total))
        throw Error("Box counts disagree");
      return {rows,total,old,fewer};
    };
  }

  function periodTools(data) {
    const {numeral,B} = numbers(data), {observe,read} = partitionTools(data);
    const {total,exact,words,cycle,either} = Object.fromEntries(
      Object.entries(data.periods).map(([name,s]) => [name,parse(s)]));
    const two = numeral(2), three = numeral(3), six = numeral(6);
    const p = apply(cycle,two,six), q = apply(cycle,three,six);
    const add = parse(data.quadratic.add);
    const sources = {binary:[words,two], two:p, three:q,
      larger:apply(either,two,three,six), sum:apply("S",apply(B,add,p),q)};
    const reader = apply(parse(data.clockMeet.read), "pair", "f", "x");
    function signed(t) {
      const [[tag,a],b] = observe([t,reader]);
      if (tag !== "pair") throw Error("Expected signed period counts");
      return read(a)-read(b);
    }
    const cache = new Map();
    return name => {
      if (cache.has(name)) return cache.get(name);
      const f = sources[name], g = [exact,f];
      const rows = Array.from({length:6}, (_,i) => {
        const n = i+1, j = numeral(n);
        const fixed = signed([f,j]), first = signed([g,j]);
        if (signed(apply(total,g,j)) !== fixed) throw Error("Divisor sum failed to recover a count");
        return {n,fixed,first};
      });
      cache.set(name,rows);
      return rows;
    };
  }

  function practicalTools(data) {
    const {numeral} = numbers(data), {observe,read,value} = partitionTools(data);
    const {terms,examples} = data.practical;
    const limit = parse(terms.limit), pick = parse(terms.pick);
    const reader = apply(parse(data.partitions.fold),
      apply(parse(data.partitions.read),"pair","f","x"),"end");
    function prepare(n,r) {
      const record = parse(examples[n].card), copies = numeral(r);
      const u = value(apply(limit,record,copies)), cache = new Map();
      function prefix(x) {
        if (cache.has(x)) return cache.get(x);
        let t = observe(apply(pick,record,copies,numeral(x),reader,"outside"));
        if (t === "outside") return null;
        const items = [];
        while (t !== "end") {
          const [[tag,d],rest] = t;
          if (tag !== "pair") throw Error("Invalid divisor list");
          items.push(read(d));
          t = rest;
        }
        cache.set(x,items);
        return items;
      }
      let scales = [1];
      for (const [p,e] of examples[n].factors) {
        if (p > u+1) scales = scales.flatMap(d => Array.from({length:e+1},(_,j) => d*p**j));
      }
      scales.sort((a,b) => b-a);
      const room = [0];
      for (const d of [...scales].reverse()) room.push(room.at(-1)+u*d);
      const memo = new Map();
      function search(i,x) {
        if (x === 0) return [];
        if (x > room[scales.length-i]) return null;
        if (x <= u) return [[1,x]];
        const key = i + "," + x;
        if (memo.has(key)) return memo.get(key);
        const d = scales[i], lo = Math.max(0,Math.ceil((x-room[scales.length-i-1])/d));
        for (let c=Math.min(u,Math.floor(x/d)); c>=lo; c--) {
          const rest = search(i+1,x-c*d);
          if (rest !== null) {
            const result = c ? [[d,c],...rest] : rest;
            memo.set(key,result);
            return result;
          }
        }
        memo.set(key,null);
        return null;
      }
      function solve(x) {
        const parts = search(0,x);
        if (!parts) return null;
        return {parts,items:parts.flatMap(([d,c]) => prefix(c).map(y => y*d))};
      }
      return {u,scales,total:room.at(-1),prefix,solve,can:x => search(0,x) !== null};
    }
    return {prepare};
  }

  function sigmaTools(data) {
    const {numeral} = numbers(data), {observe,read,value} = partitionTools(data);
    const {block,value:power,inverse,reader} = Object.fromEntries(
      Object.entries(data.sigma.terms).map(([name,t]) => [name,parse(t)]));
    function inspect(row) {
      const record = parse(row.term);
      return {n:value([record,power]),sum:value([record,block])};
    }
    function exponent(counts) {
      const output = observe(apply(inverse,...counts.map(numeral),apply(reader,"yes","f","x"),"no"));
      if (output === "no") return null;
      if (output[0] !== "yes") throw Error("Invalid divisor sum result");
      return read(output[1]);
    }
    return {inspect,exponent};
  }

  function triangleTools(data) {
    const {I,N,numeral} = numbers(data), {observe,read,value} = partitionTools(data);
    const {shape,reader,ops,routes} = data.pythagorean;
    const root = apply(parse(data.rationals.pair),I,I);
    const seePair = apply(parse(data.clockMeet.read),"pair","f","x");
    const seeSides = apply(parse(reader),"triple","f","x");
    const toSides = parse(shape);
    const parseAll = src => Object.fromEntries(Object.entries(src).map(([k,v]) => [k,parse(v)]));
    const moves = parseAll(ops), paths = parseAll(routes);
    function depth(word) {
      return value(apply(paths[word],N,N,N,numeral(0)));
    }
    function run(tree,word) {
      const state = apply(paths[word],...Array.from(tree,k => moves[k]),root);
      const [[tag,u],v] = observe([state,seePair]);
      const [[[triple,x],y],z] = observe(apply(toSides,state,seeSides));
      if (tag !== "pair" || triple !== "triple") throw Error("Malformed triangle");
      return {pair:[read(u),read(v)], sides:[read(x),read(y),read(z)]};
    }
    return {run,depth};
  }

  function fractionTools(data) {
    const {numeral} = numbers(data);
    const {value} = partitionTools(data);
    const {side,count} = data.unitFractions;
    const op = parse(side), tally = parse(count);
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    return {
      side:(c,a,b) => value(apply(op,numeral(c),numeral(a),numeral(b))),
      count:es => value([tally,es.reduceRight((t,e) => apply(cons,numeral(e),t),nil)])
    };
  }

  function divisorGeneratorTools(data) {
    const {deck,probes,selectors,cards,terms} = data.divisorGenerators;
    const {cons,nil,close,force} = Object.fromEntries(
      Object.entries(terms).map(([k,v])=>[k,parse(v)]));
    const values = Object.keys(cards).map(Number);
    const enc = new Map(values.map(x=>[x,parse(cards[x])]));
    const qs = selectors.map(parse);
    const fold = xs=>xs.reduceRight((t,x)=>apply(cons,x,t),nil);
    const tests = fold(qs);
    function read(term) {
      const hits = qs.map(q=>{
        const answer = normalizeList(apply(term,q,"yes","no"));
        if (answer !== "yes" && answer !== "no") throw Error("Unread divisor test");
        return answer === "yes";
      });
      const d = values.find(x=>probes.every((v,i)=>hits[i] === (x%v === 0)));
      if (!d) throw Error("Inconsistent prime powers");
      return d;
    }
    function inspect(extra) {
      const hand = extra ? [...deck,extra] : [...deck];
      const group = fold(hand.map(x=>enc.get(x)));
      const blocks = probes.map((v,i)=>({
        v, cards:hand.filter(x=>x%v === 0), result:read(apply(force,group,qs[i]))
      }));
      const rows = values.map(x=>{
        const term = apply(close,group,tests,enc.get(x));
        const result = read(term);
        const parts = blocks.filter(({v})=>x%v===0 &&
          !probes.some(w=>w!==v && w%v===0 && x%w===0));
        return {x,result,parts};
      });
      return {hand,rows};
    }
    return {deck,values,inspect,term:write(close)};
  }

  function signedPowerTools(data) {
    const {read,empty,even,odd,plus} = Object.fromEntries(
      Object.entries(data.signedPowers).map(([k,t])=>[k,parse(t)]));
    const {I,N,numeral} = numbers(data);
    function rows(t) {
      if (t === "e") return [[]];
      if (!Array.isArray(t)) throw Error("Missing power constructor");
      const [op,arg] = t;
      if (Array.isArray(op) && op[0] === "j") return rows(op[1]).concat(rows(arg));
      if (!["p","d","m"].includes(op)) throw Error("Unexpected power constructor");
      const unit = op === "d" ? [] : [op === "p" ? 1 : -1];
      return rows(arg).map(row=>row.map(x=>2*x).concat(unit));
    }
    function number(t) {
      let n = 0;
      while (Array.isArray(t) && t[0] === "f") { n++; t=t[1]; }
      if (t !== "x") throw Error("Expected a natural number");
      return n;
    }
    return n=>{
      if (!Number.isInteger(n) || n<0 || n>2867) throw RangeError("Outside power demo");
      let word = empty;
      if (n) for (const bit of n.toString(2)) word = [bit === "0" ? even : odd,word];
      const program = [read,word];
      const sums = rows(normalizeList(apply(program,"e","d","p","m","j")));
      const count = number(normalizeList(apply(program,I,I,I,I,plus,"f","x")));
      const cost = number(normalizeList(apply(program,numeral(0),I,N,N,"K","f","x")));
      if (count !== sums.length || sums.some(a=>a.length !== cost || a.reduce((v,w)=>v+w,0) !== n))
        throw Error("Power readings disagree");
      const no = ["K",I], skip = ["K",no];
      const sign = normalizeList(apply(program,no,skip,skip,skip,["K",["K","K"]],"yes","no"));
      const both = sums.some(a=>a.includes(1)) && sums.some(a=>a.includes(-1));
      if (sign !== (both ? "yes" : "no")) throw Error("Inconsistent sign test");
      let value = null, halvings = 0;
      if (n%2) {
        value = 3*n + (n%4 === 1 ? 1 : -1);
        for (let v=value; v%2 === 0; v/=2) halvings++;
        if (both !== (halvings%2 === 1)) throw Error("Halving test disagrees");
      }
      return {sums,count,cost,sign,value,halvings,term:write(program)};
    };
  }

  function schurTools(data) {
    const {A,numeral} = numbers(data), {observe,read} = partitionTools(data);
    const safe = parse(data.schur.safe), sums = new Map(), table = new Map();
    const flag = bit => bit ? "K" : ["S","K"];
    function check(x,y,z) {
      const key = 4*x+2*y+Number(z);
      if (!table.has(key)) {
        const answer = observe(apply(safe,flag(x),flag(y),flag(z),"ok","bad"));
        if (answer !== "ok" && answer !== "bad") throw Error("Unread Schur test");
        table.set(key,answer === "ok");
      }
      return table.get(key);
    }
    function pairs(n) {
      if (!sums.has(n)) {
        const rows = [];
        for (let i=1; i<=n; i++) for (let j=i; j<=n+1-i; j++) {
          const total = read(observe(apply(A,numeral(i),numeral(j),"f","x")));
          if (total !== i+j) throw Error("Wrong SK sum");
          rows.push([i-1,j-1,total-1]);
        }
        sums.set(n,rows);
      }
      return sums.get(n);
    }
    function examine(k,index) {
      const {n,boxes} = data.schur.cases[k], cells = boxes[index];
      const colors = Array.from("ABCD".slice(0,k)), last = [];
      let checks = 0;
      for (const [i,j,s] of pairs(n)) {
        if (s === n) {
          last.push([i,j]);
          continue;
        }
        for (const c of colors) {
          if (!check(cells[i].includes(c),cells[j].includes(c),cells[s].includes(c)))
            throw Error("An independent choice could violate a sum");
          checks++;
        }
      }
      function block(row,c) {
        const pair = last.find(([i,j]) => !check(row[i] === c,row[j] === c,true));
        if (!pair) throw Error("Missing extension conflict");
        return pair.map(i => i+1);
      }
      return {n,cells,checks,colors,block, count:cells.reduce((p,c) => p*c.length,1)};
    }
    return {examine, check, term:write(safe)};
  }

  function intervalTools(data) {
    const {one, double, examples} = data.stepIntervals;
    const {I, numeral} = numbers(data), {observe, read} = partitionTools(data);
    const leaf = write(parse(one)), twice = write(parse(double));
    function reduceAt(t, path) {
      if (!path) {
        const step = contract(t);
        if (!step || step.rule !== "S") throw Error("Expected a doubling step");
        return step.term;
      }
      const side = +path[0], out = t.slice();
      out[side] = reduceAt(t[side], path.slice(1));
      return out;
    }
    // Each number in the display stands for a fully reduced subtree.
    function describe(t, target, here = "") {
      if (write(t) === leaf) return 1;
      if (write(t[0]) === twice) {
        const label = "D(" + describe(t[1], target, here+"1") + ")";
        return here === target ? "["+label+"]" : label;
      }
      if (t[0][0] !== "S" || t[1][0] !== "K") throw Error("Expected a join");
      const a = describe(t[0][1], target, here+"01");
      const b = describe(t[1][1], target, here+"11");
      return typeof a === "number" && typeof b === "number" ? a+b : "("+a+" + "+b+")";
    }
    return (n, length) => {
      const {term, paths} = examples[n], path = paths[length];
      let t = parse(term);
      const frames = [];
      for (const p of path) {
        const text = describe(t, p);
        if (!text.includes("[")) throw Error("Missing selected double");
        frames.push({text, term:write(t)});
        t = reduceAt(t, p);
      }
      if (next(t) || path.length !== +length) throw Error("Incomplete path");
      const result = read(observe(apply(t, numeral(0), I, "f", "x")));
      if (result !== +n || describe(t) !== result) throw Error("Wrong final numeral");
      frames.push({text:String(result), term:write(t)});
      return frames;
    };
  }

  function chainTools(data) {
    const {observe,read} = partitionTools(data);
    const {terms,examples} = data.chains;
    const operators = Object.fromEntries(Object.entries(terms).map(([k,v]) => [k,parse(v)]));
    const index = c => "ABC".indexOf(c);
    return (n,mode) => {
      const codes = examples[n][mode], last = codes.at(-1), width = +last[0];
      const ops = codes.slice(0,-1);
      const start = Array(width).fill(1), state = [...start];
      const rows = [{state:start}];
      for (const code of ops) {
        const [,dest,x,y] = code, i = index(x), j = index(y), d = index(dest);
        const a = state[i], b = state[j];
        state[d] = a+b;
        rows.push({state:[...state],dest,x,y,d,i,j,a,b});
      }
      const needed = new Set([index(last[1])]);
      for (let t=rows.length-1; t>=0; t--) {
        const row = rows[t];
        row.live = row.state.map((_,i) => needed.has(i));
        if (t && needed.delete(row.d)) {
          needed.add(row.i);
          needed.add(row.j);
        }
      }
      const program = ops.reduceRight((g,op) => [operators[op],g],operators[last]);
      const result = read(observe(apply(program,...Array(width).fill("f"),"x")));
      if (result !== n || state[index(last[1])] !== result) throw Error("Addition program failed");
      return {rows,result,program:write(program),width};
    };
  }

  function fibonacciTools(data) {
    const {numeral} = numbers(data), {values,value} = partitionTools(data);
    const add = parse(data.zeckendorf.add), count = parse(data.zeckendorf.count);
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    const encode = z => z.reduceRight((t,i) => apply(cons,numeral(i),t),nil);
    function all(z) {
      if (z.length < 2) return [z];
      const [i,j,...t] = z;
      const rows = all([j,...t]).map(r => [i,...r]);
      if (j-i === 3 || (i === 0 && j === 2)) {
        for (const r of all([j-1,...t])) rows.push([j-1,...r]);
      }
      return rows;
    }
    return (x,y) => {
      const weights = [1,2];
      while (weights.at(-1) <= x+y) weights.push(weights.at(-1)+weights.at(-2));
      function indices(n) {
        const z = [];
        for (let i=weights.length-1; i>=0; i--) {
          if (weights[i] <= n) {
            z.unshift(i);
            n -= weights[i];
          }
        }
        return z;
      }
      const a = indices(x), b = indices(y);
      const sum = apply(add,encode(a),encode(b));
      const z = values(sum), ways = value([count,sum]), rows = all(z);
      if (ways !== rows.length) throw Error("Shortest sum count disagrees with enumeration");
      return {weights,a,b,z,ways,rows};
    };
  }

  function coinTools(data) {
    const {I,numeral} = numbers(data), {observe,value} = partitionTools(data);
    const pair = parse(data.coinFrontier.pair), ask = parse(data.coinFrontier.ask);
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    return coins => {
      const b = Math.max(...coins), rows = Array.from({length:b},() => []);
      const queue = [[0,0]];
      for (let i=0; i<queue.length; i++) {
        const [x,y] = queue[i], row = rows[x%b];
        if (row.some(([u,v]) => u <= x && v <= y)) continue;
        row.push([x,y]);
        for (const a of coins) if (a < b) queue.push([x+a,y+b-a]);
      }
      const pairs = rows.flat();
      const table = pairs.reduceRight((rest,[x,y]) =>
        apply(cons,apply(pair,numeral(x),numeral(y)),rest),nil);
      const cache = new Map();
      function minimum(n,flip) {
        const key = n+":"+flip;
        if (!cache.has(key)) {
          const result = apply(ask,flip ? ["K",I] : "K",numeral(b),numeral(n),table);
          const tag = observe(apply(result,["K","hit"],"miss"));
          if (tag !== "hit" && tag !== "miss") throw Error("Invalid coin reading");
          cache.set(key,tag === "miss" ? null : value(apply(result,I,"miss")));
        }
        return cache.get(key);
      }
      function query(n,h,flip=false) {
        const d = h*b-n, cost = minimum(n,flip), other = minimum(d,!flip);
        const relevant = pairs.map(([x,y]) => flip ? [y,x] : [x,y])
          .filter(([x]) => x%b === n%b).sort((a,b) => a[0]-b[0]);
        return {d,cost,other,relevant,fit:cost !== null && cost <= h};
      }
      const dual = coins.map(a => a === b ? b : b-a).sort((x,y) => x-y);
      return {b,dual,query,size:pairs.length};
    };
  }

  function consecutiveTools(data) {
    const {I,numeral} = numbers(data), {observe,value} = partitionTools(data);
    const t = Object.fromEntries(Object.entries(data.consecutiveRuns).map(([k,v]) => [k,parse(v)]));
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    const list = xs => xs.reduceRight((r,x) => apply(cons,numeral(x),r),nil);
    function pair(term,a,b) {
      const out = apply(term,numeral(a),numeral(b));
      return [value([out,"K"]),value([out,["K",I]])];
    }
    function runs(n) {
      const rows = [];
      for (let d = 1; d <= n; d += 2) if (n%d === 0) {
        const [a,k] = pair(t.at,n,d), [back,q] = pair(t.back,a,k);
        if (back !== d || back*q !== n) throw Error("Invalid run certificate");
        rows.push({d,a,k,q});
      }
      return rows;
    }
    const roof = (n,ds) => value(apply(t.roof,numeral(n),list(ds)));
    // The measuring device knows the total. The decoder only gets readings.
    function longest(n) {
      let best = 1;
      for (let k = 1; k*(k+1) <= 2*n; k++) {
        if ((2*n)%k === 0 && (2*n/k-k)%2 === 1) best = k;
      }
      return best;
    }
    function decode(xs,ys) {
      const term = ys === undefined ? [t.decode,list(xs)] : apply(t.solve,list(xs),list(ys));
      const kind = observe(apply(term,["K","exact"],["K","tail"],"unknown"));
      if (kind === "unknown") return null;
      if (kind !== "exact" && kind !== "tail") throw Error("Invalid result tag");
      return {kind,n:value(apply(term,I,I,"unknown"))};
    }
    return {runs,roof,longest,decode};
  }

  function residuePairTools(data) {
    const {numeral} = numbers(data), {value} = partitionTools(data);
    const t = Object.fromEntries(Object.entries(data.residuePairs).map(([k,v]) => [k,parse(v)]));
    const read = (term,...args) => value(apply(term,...args.map(numeral)));
    // Factorization and grouping index the choices. SK recomputes each displayed result.
    function components(m) {
      const out = [];
      for (let p = 2; p <= m; p++) {
        let e = 0;
        while (m%p === 0) { m /= p; e++; }
        if (e) out.push({p,e,q:p**e});
      }
      return out;
    }
    function groups(m) {
      const index = new Map();
      for (let x = 0; x < m; x++) for (let y = x; y < m; y++) {
        const key = [(x+y)%m,(x*y)%m].join(",");
        if (!index.has(key)) index.set(key,[]);
        index.get(key).push([x,y]);
      }
      return [...index].sort((a,b) => b[1].length-a[1].length);
    }
    function observe(m,x,y) {
      const picks = components(m).map(({p,e,q}) => read(t.pick,p,e,x%q,y%q));
      return {sum:read(t.add,m,x,y), product:read(t.mul,m,x,y),
              picks, minimum:read(t.pick,m,1,x,y)};
    }
    return {components,groups,observe};
  }

  function symmetricTools(data) {
    const {numeral} = numbers(data), {value} = partitionTools(data);
    const t = Object.fromEntries(Object.entries(data.symmetricCard).map(([k,v]) => [k,parse(v)]));
    return (sum,product,n) => {
      const u = numeral(sum), p = numeral(product);
      // Read the optional preprocessing result once. The power term takes a plain triple.
      const d = value(apply(t.gap,u,p));
      const saved = apply(t.card,u,p,numeral(d));
      const raised = apply(t.raiseTo,numeral(n),saved);
      return {d, next:[t.first,t.second,t.third].map(h => value([raised,h]))};
    };
  }

  function forcedSums(data) {
    const {solve,cons,two,three,other}=Object.fromEntries(
      Object.entries(data.forcedSums.terms).map(([k,t])=>[k,parse(t)]));
    const gcd=(a,b)=>b?gcd(b,a%b):a;
    function bag(n) {
      if(n===1) return "K";
      const p=n%2===0?2:n%3===0?3:n;
      return apply(cons,p===2?two:p===3?three:other,bag(n/p));
    }
    return (a,b)=>{
      if(![a,b].every(x=>Number.isInteger(x)&&x>0&&x<=10000)) throw Error("Use integers from 1 to 10000");
      const scale=gcd(a,b), x=a/scale, y=b/scale;
      let t=normalizeList(apply(solve,bag(x),bag(y),"tail","yes","no"));
      if(t==="no") return {value:null,scale};
      if(t[0]!=="yes") throw Error("Invalid answer");
      let value=scale;
      t=t[1];
      while(t!=="tail") {
        const cell=normalizeList(apply(t,"empty","cell"));
        if(cell[0][0]!=="cell") throw Error("Invalid output list");
        const p=normalizeList(apply(cell[0][1],"two","three","other"));
        if(p!=="two"&&p!=="three") throw Error("Invalid output factor");
        value*=p==="two"?2:3;
        t=cell[1];
      }
      const path=data.forcedSums.paths.find(rows=>rows[0][1]===Math.max(x,y));
      return {value,scale,path:path.map(row=>row.map(n=>n*scale))};
    };
  }

  function abundantPanel(data) {
    const term = parse(data.abundantMarks.term);
    return bits => {
      if (bits.length !== 6 || !bits.every(x=>x===0 || x===1)) throw Error("Expected six marks");
      const answer = normalizeList(apply(term,...bits.map(x=>x?"K":["S","K"]),"yes","no"));
      if (answer !== "yes" && answer !== "no") throw Error("Not a Boolean");
      return answer === "yes";
    };
  }

  function factorialTools(data) {
    const {numeral} = numbers(data), {observe,read} = partitionTools(data);
    const {locate,name,add,joint,value,read:reader} = Object.fromEntries(
      Object.entries(data.factorialMarks.terms).map(([k,v]) => [k,parse(v)]));
    const nil = parse(data.partitions.nil), cons = parse(data.partitions.cons);
    const list = xs => xs.reduceRight((r,x) => apply(cons,x,r),nil);
    const missing = ["K",["K",["K","none"]]];
    function unpack(t) {
      const r = observe(apply(t,reader,missing,"hit","f","x"));
      if (r === "none") return null;
      if (r[0] !== "hit") throw Error("Invalid optional numeral");
      return read(r[1]);
    }
    const cache = new Map();
    return (mask,a,b) => {
      if (a === b) throw Error("Choose two different prime axes");
      if (!cache.has(mask)) {
        const rows = data.factorialMarks.rows.map(row => row.filter((_,j) => mask & (1<<j)));
        const codes = rows.map(row => list(row.map(numeral)));
        const tails = rows.map((_,i) => list(codes.filter((_,j) => j !== i)));
        const names = codes.map((t,i) => apply(name,t,tails[i]));
        const ranks = codes.map((t,i) => unpack(apply(locate,t,tails[i])));
        const labels = names.map(unpack);
        const product = unpack([value,list([names[1],names[1],names[3]])]);
        cache.set(mask,{rows,codes,names,ranks,labels,product});
      }
      const {rows,codes,names,ranks,labels,product} = cache.get(mask);
      const others = list(codes.filter((_,i) => i !== a && i !== b));
      const separate = unpack(apply(add,names[a],names[b]));
      const sum = unpack(apply(joint,codes[a],codes[b],others));
      if (separate !== null && sum !== separate) throw Error("The two sums disagree");
      return {rows,labels,ranks,separate,sum,product};
    };
  }

  function orderProductTools(data) {
    const {observe} = partitionTools(data), cache = new Map();
    function bit(t) {
      const r = observe(apply(t,"yes","no"));
      if (r !== "yes" && r !== "no") throw Error("Expected an SK selector");
      return r === "yes";
    }
    function compile(row) {
      function plan(mode) {
        const {trees,slots,cards,test} = row[mode];
        const decide = parse(test);
        const inputs = Object.fromEntries(Object.entries(cards).map(([i,c]) => [i,parse(c)]));
        return {inputs, run(x,y) {
          const answer = bit(apply(decide,inputs[x],inputs[y]));
          const path = [];
          let ok = true;
          for (let t of trees) {
            while (typeof t !== "boolean") {
              const [side,i,yes,no] = t, q = slots[i];
              const hit = (side === "x" ? x : y) % q === 0;
              path.push({side,q,hit});
              t = hit ? yes : no;
            }
            if (!t) {ok = false; break;}
          }
          if (answer !== ok) throw Error("SK and the displayed decision path disagree");
          return {answer,path};
        }};
      }
      const a = plan("axis"), b = plan("mixed");
      const mul = parse(row.mul), picks = row.picks.map(parse);
      return (x,y) => {
        const axis = a.run(x,y), mixed = b.run(x,y);
        const value = apply(mul,a.inputs[x],a.inputs[y]);
        const flags = picks.map(p => bit([value,p]));
        const matches = Object.keys(a.inputs).map(Number).filter(d =>
          row.axis.slots.every((q,i) => (d%q === 0) === flags[i]));
        if (matches.length !== 1 || axis.answer !== mixed.answer || axis.answer !== flags.every(Boolean))
          throw Error("Product card and decisions disagree");
        return {axis,mixed,flags,result:matches[0]};
      };
    }
    return (n,x,y) => {
      if (!cache.has(n)) cache.set(n,compile(data.orderProduct[n]));
      return cache.get(n)(x,y);
    };
  }

  function divisorLabelTools(data) {
    const {numeral}=numbers(data), {read}=partitionTools(data);
    const rules=Object.fromEntries(Object.entries(data.divisorLabels.terms).map(
      ([j,{ds,sk}])=>[j,{ds,term:parse(sk)}]));
    return (k,reveal)=>{
      const end=reveal?k+1:k;
      return data.divisorLabels.examples[k-2].map(([a,b])=>{
        const counts=Array(end+1).fill(0), tails=[];
        for(let x=1;x<=a;x++)for(let y=1;y<=b;y++)if(x*y<=end)counts[x*y]++;
        for(let j=2;j<=end;j++){
          const {ds,term}=rules[j], args=[counts[j],...ds.map(d=>tails[d])];
          tails[j]=read(normalizeList(apply(term,...args.map(n=>numeral(n)),"f","x")));
        }
        return {shape:[a-1,b-1],cards:a*b-1,counts:counts.slice(1),tails:tails.slice(2)};
      });
    };
  }

  function divisorLevelTools(data) {
    const {numeral} = numbers(data), {values,value} = partitionTools(data);
    const {fore,gap,fix,recover,power,push} = Object.fromEntries(
      Object.entries(data.divisorLevels.terms).map(([k,s]) => [k,parse(s)]));
    const {nil,cons} = data.partitions;
    const at = parse(data.forward.at);
    // Only the visible prefix and the total height enter this computation.
    return (d,widths) => {
      const j = widths.length-1, r = numeral(widths[1]);
      const tail = widths.slice(2).reduceRight((w,u) => apply(push,numeral(u),w),parse(nil));
      const known = values(apply(recover,r,tail));
      let t = [fore,r], steps = [];
      for (let i = 2; i <= j; i++) {
        const pos = numeral(i), prediction = value(apply(at,pos,t));
        const count = value(apply(gap,pos,t,numeral(widths[i])));
        if (prediction-widths[i] !== count || known.filter(e => e === i-1).length !== count)
          throw Error("The two SK readings disagree");
        steps.push({i,prediction,count});
        t = apply(fix,pos,t,numeral(count));
      }
      const k = widths[1]-known.length;
      const slack = d-known.reduce((a,b) => a+b,0)-j*k;
      if (slack < 0 || k < 0 || (!k && slack)) throw Error("Invalid divisor levels");
      const first = known.concat(Array(k).fill(j));
      if (k) first[first.length-1] += slack;
      if (k > 1 && slack > 1) {
        const second = first.slice();
        second[second.length-2]++;
        second[second.length-1]--;
        return {steps,first,second};
      }
      const list = first.reduceRight((w,e) => apply(parse(cons),numeral(e),w),parse(nil));
      return {steps,first,square:value(apply(power,numeral(2),list))};
    };
  }

  function midpointTools(data) {
    const {observe,read} = partitionTools(data), {numeral} = numbers(data);
    const {clocks,ref,avg,reader,zero,one,repeat} = data.midpoints;
    const m = parse(data.oneLaw.op), iter = parse(repeat), cache = new Map();
    function clock(n,x,y) {
      const key = [n,x,y].join("/");
      if (cache.has(key)) return cache.get(key);
      const model = clocks[n], points = model.points.map(parse);
      const args = points.map((_,i) => "a"+i);
      function index(t) {
        let out = observe(apply(t,"out",...args));
        const digits = [];
        for (let i = 0; i < n; i++) {
          digits.unshift(args.indexOf(out[1]));
          out = out[0];
        }
        const j = digits[0];
        if (out !== "out" || j < 0 || digits.some((a,i) => a !== (j-i+n)%n))
          throw Error("Not a clock reflection");
        return j;
      }
      const ends = points.map(p => index(apply(m,p,points[x],p)));
      const hits = args.map((_,i) => i).filter(i => ends[i] === y);
      if (n%2) {
        const h = apply(parse(model.mid),m);
        const a = index(apply(h,points[x],points[y]));
        const b = index(apply(iter,numeral((n-1)/2),m,points[x],points[y]));
        if (hits.length !== 1 || hits[0] !== a || b !== a) throw Error("Midpoint mismatch");
      }
      const result = {ends,hits};
      cache.set(key,result);
      return result;
    }
    function compare() {
      const five = clocks[5], toHalf = parse(five.mid), toM = parse(five.recover);
      const r = parse(ref), origin = parse(zero), h = parse(avg);
      const x = [r,origin], y = [r,parse(one)];
      function fraction(t) {
        const [[[tag,a],b],d] = observe(apply(t,origin,apply(parse(reader),"out","f","x")));
        if (tag !== "out" || !read(d)) throw Error("Invalid fraction");
        let p = read(a)-read(b), q = read(d), u = Math.abs(p), v = q;
        while (v) [u,v] = [v,u%v];
        return q === u ? String(p/u) : (p/u) + "/" + (q/u);
      }
      return [apply(toHalf,m,x,y),apply(h,x,y),apply(toM,h,x,y,x),apply(m,x,y,x)].map(fraction);
    }
    function means(n,m) {
      const x = numeral(n), y = numeral(m);
      const test = parse(data.divisibility.term), div = parse(data.division.term);
      const bound = apply(div,y,numeral(2),"K");
      function accepts(d) {
        const answer = observe(apply(test,[d,x],y,"yes","no"));
        if (answer !== "yes" && answer !== "no") throw Error("Expected a divisibility decision");
        return answer === "yes";
      }
      if (!accepts(bound)) return null;
      for (let d = 0; d <= Math.floor(m/2); d++) if (accepts(numeral(d))) return d;
      throw Error("No depth matches the decision");
    }
    return {clock,compare,means};
  }

  function oneLawTools(data) {
    const {observe} = partitionTools(data);
    const {op,add,neg,move,examples} = data.oneLaw;
    const m = parse(op), plus = parse(add), opposite = parse(neg), shift = parse(move);
    const cache = new Map();
    return (index,o) => {
      const key = index + "/" + o;
      if (cache.has(key)) return cache.get(key);
      const {slots,terms,kind} = examples[index], items = terms.map(parse);
      function read(term) {
        let t = observe(apply(term,"h","a","b","c","d")), digits = "";
        for (let j = 0; j < 4; j++) {
          digits = ["a","b","c","d"].indexOf(t[1]) + digits;
          t = t[0];
        }
        const i = slots.indexOf(digits);
        if (t !== "h" || i < 0) throw Error("Result outside the four moves");
        return i;
      }
      const table = items.map(x => items.map(y => read(apply(plus,m,items[o],x,y))));
      const inverse = items.map(x => read(apply(opposite,m,items[o],x)));
      const rename = items.map(x => read(apply(shift,m,items[0],items[o],x)));
      const doubles = table.map((r,i) => r[i]).filter(v => v === o).length;
      if (doubles !== (kind === "C4" ? 2 : 4) || new Set(rename).size !== 4)
        throw Error("Wrong group or change of origin");
      for (let i = 0; i < 4; i++) {
        if (table[i][o] !== i || table[o][i] !== i || table[i][inverse[i]] !== o)
          throw Error("Origin or inverse failed");
      }
      const result = {table,inverse,rename,kind,slots};
      cache.set(key,result);
      return result;
    };
  }

  function mixingRoot(data) {
    const {I,numeral} = numbers(data), {observe} = partitionTools(data);
    const wire = parse(data.subtractionRoots.wire), flags = [["K",I],"K"];
    return inputs => {
      function run(op) {
        let t = observe(apply(op,"h",...inputs.map(i => flags[i])));
        const row = [];
        for (let j = 0; j < 4; j++) {
          const i = flags.findIndex(flag => write(flag) === write(t[1]));
          if (i < 0) throw Error("Expected a Boolean value");
          row.unshift(i);
          t = t[0];
        }
        if (t !== "h") throw Error("Expected four outputs");
        return row;
      }
      const first = run(wire), second = run([numeral(2),wire]);
      if (second.some((bit,i) => bit !== inputs[Math.floor(i/2)]))
        throw Error("The second step did not copy the first two values");
      return [first,second];
    };
  }

  function subtractionRootTools(data) {
    const {numeral,P} = numbers(data);
    const {observe,value} = partitionTools(data);
    const test = parse(data.subtractionRoots.test), root = parse(data.subtractionRoots.root);
    const steps = new Map();
    return (d, m, n) => {
      const dec = numeral(d), rounds = numeral(m);
      const answer = observe(apply(test,dec,rounds,numeral(n),"yes","no"));
      if (answer !== "yes" && answer !== "no") throw Error("Expected a selector");
      const inputs = Array.from({length:n+1}, (_,i) => i);
      const target = inputs.map(x => value(apply(dec,P,numeral(x))));
      const key = d + "/" + m;
      const path = [inputs];
      if (answer === "yes") {
        if (!steps.has(key)) steps.set(key,[]);
        const outputs = steps.get(key);
        for (let x = outputs.length; x <= n; x++)
          outputs.push(value(apply(root,dec,rounds,numeral(x))));
        for (let j = 0; j < m; j++) {
          const row = path[j].map(x => outputs[x]);
          if (row.some(x => !(x >= 0 && x <= n))) throw Error("Root left its domain");
          path.push(row);
        }
        if (path[m].some((x,i) => x !== target[i])) throw Error("Incorrect iterate");
      }
      const lost = inputs.length - new Set(target).size;
      const again = inputs.length - lost - new Set(target.map(x => target[x])).size;
      const bound = m * Math.floor(lost/m);
      if ((answer === "yes") !== (again <= bound)) throw Error("Loss test disagrees");
      return {target,path,lost,again,bound};
    };
  }

  function permutationRootTools(data) {
    const {observe} = partitionTools(data), {I,B} = numbers(data);
    const {square,half,examples} = data.permutationRoots;
    const twice = parse(square), phase = parse(half);
    const pairTerm = parse(data.rationals.pair);
    for (const flag of ["K", ["K",I]]) {
      const state = apply(pairTerm,flag,"x");
      const out = observe(apply(twice,[phase,"f"],state,"out"));
      if (write(out) !== write(apply("out",flag,["f","x"]))) throw Error("Phase mismatch");
    }
    function row(t,n) {
      const names = Array.from({length:n},(_,i) => "x"+i);
      let out = observe(apply(t,"h",...names));
      const cells = [];
      while (Array.isArray(out)) {
        cells.push(names.indexOf(out[1]));
        out = out[0];
      }
      if (out !== "h" || cells.length !== n || cells.includes(-1) || new Set(cells).size !== n)
        throw Error("Expected a permutation of all labels");
      return cells.reverse();
    }
    return (index, choice = 0, extend = false) => {
      const ex = examples[index], target = row(parse(ex.target),ex.size);
      const goal = target.slice();
      if (extend) for (const d of ex.missing) {
        const start = goal.length;
        for (let i = 0; i < d; i++) goal.push(start+(i+1)%d);
      }
      const source = extend ? ex.extra : ex.roots[choice];
      if (!source) {
        if (extend || ex.roots.length || !ex.missing.length) throw Error("Missing root example");
        return {target,goal,source:null};
      }
      const r = parse(source), root = row(r,goal.length), result = row([twice,r],goal.length);
      if (String(result) !== String(goal) || root.some((j,i) => root[j] !== goal[i]))
        throw Error("A square disagrees with the target");
      let renamed;
      if (index === 1) {
        const swap = parse(data.permutations.swap);
        const conjugate = apply(B,swap,apply(B,r,swap));
        renamed = row(conjugate,4);
        if (String(renamed) === String(root) || String(row([twice,conjugate],4)) !== String(target))
          throw Error("Relabeling should exchange the two roots");
      }
      return {target,goal,source,root,result,renamed};
    };
  }

  function forward(data, weights, n) {
    const {numeral} = numbers(data);
    const {unit, allow, at} = data.forward;
    const addStep = parse(allow);
    const series = weights.reduce((s, d) => apply(addStep, numeral(d), s), parse(unit));
    let t = apply(parse(at), numeral(n), series, "f", "x");
    for (let steps = 0; steps <= 500000; steps++) {
      const change = next(t);
      if (change) {
        t = change.term;
        continue;
      }
      let value = 0;
      while (Array.isArray(t) && t[0] === "f") {
        value++;
        t = t[1];
      }
      if (t !== "x") throw Error("Malformed coefficient");
      return value;
    }
    throw Error("Unknown: coefficient budget exhausted");
  }

  function euclid(data, a, b, c) {
    const {numeral} = numbers(data), terms = data.euclid;
    const reader = parse(terms.reader);
    const observe = tag => apply(reader, tag, "f", "x");
    const solving = c !== undefined;
    const inputs = [numeral(a), numeral(b)];
    if (solving) inputs.push(numeral(c));
    inputs.push(observe("pos"), observe("neg"));
    if (solving) inputs.push("miss");
    let t = apply(parse(solving ? terms.solve : terms.euclid), ...inputs);
    for (let steps = 0; steps <= 250000; steps++) {
      const change = next(t);
      if (change) {
        t = change.term;
        continue;
      }
      if (solving && t === "miss") return null;
      const values = [];
      for (let i = 0; i < 3; i++) {
        let chain = t[1], count = 0;
        t = t[0];
        while (Array.isArray(chain) && chain[0] === "f") {
          count++;
          chain = chain[1];
        }
        if (chain !== "x") throw Error("Malformed Euclidean numeral");
        values.unshift(count);
      }
      if (t !== "pos" && t !== "neg") throw Error("Missing coefficient order");
      const [d, u, v] = values, sign = t === "pos" ? 1 : -1;
      const x = sign*u, y = -sign*v;
      if (a*x + b*y !== (solving ? c : d) || (d ? a % d || b % d : a || b))
        throw Error("Invalid Euclidean certificate");
      return {d, x, y};
    }
    throw Error("Unknown: Euclidean reduction budget exhausted");
  }

  function primeReading(data, index, mode) {
    const row = data.primes.examples[index];
    const answer = mode ? row.need : row.value;
    const input = apply(parse(row.term), parse(data.primes.readers[mode]), "f", "x");
    let goal = "x";
    for (let i = 0; i < answer; i++) goal = ["f", goal];
    return {answer, ...trace(input, goal, row.steps[mode])};
  }

  function reuseOne(data, index, k) {
    const one = parse(data.ties.terms[index]), {I} = numbers(data);
    const discard = ["K", I];
    let f = discard;
    for (let j = 0; j < k; j++) f = apply("S", I, f);
    const read = t => {
      for (let steps = 0; steps <= 2000; steps++) {
        if (t === "z") return steps;
        const change = next(t);
        if (!change) throw Error("Expected the unchanged input");
        t = change.term;
      }
      throw Error("Unknown: reuse budget exhausted");
    };
    return [read(apply(f, apply(one, discard, I), "z")), read(apply(one, f, I, "z"))];
  }

  function tiedOne(data, index) {
    const {numeral} = numbers(data);
    const {terms, pairs, hit, cut} = data.ties;
    const one = parse(terms[index]), emit = parse(hit), pick = parse(cut);
    let t = apply(one, "f", "x"), steps = 0;
    for (;;) {
      const change = next(t);
      if (!change) break;
      if (++steps > 1000) throw Error("Unknown: readout budget exhausted");
      t = change.term;
    }
    if (!Array.isArray(t) || t[0] !== "f" || t[1] !== "x") throw Error("Expected one");
    const [a, b, c] = pairs.map(([x, y], i) => apply(emit, i ? numeral(x) : one, numeral(y)));
    const join = (p, q) => apply(pick, numeral(0), p, q);
    const runs = [join(join(a, b), c), join(a, join(b, c))].map(tree =>
      readSolution(apply(tree, data.squares.observer, "m")));
    if (runs.some(r => String(r.pair) !== String(pairs[0]))) throw Error("Wrong smallest x");
    return [terms[index].match(/[SK]/g).length, steps, ...runs.map(r => r.steps)];
  }

  function brackets(data, n, right, open) {
    const {numeral} = numbers(data);
    const {search, observer} = data.squares;
    const cut = parse(data.brackets.cut), j = parse(search), input = numeral(n);
    const [u, w, v] = data.brackets.decoders.map(s => apply(j, parse(s), input));
    const last = open ? "hole" : v;
    const join = (bound, a, b) => apply(cut, numeral(bound), a, b);
    const tree = right ? join(1, u, join(3, w, last)) : join(3, join(1, u, w), last);
    return readSolution(apply(tree, observer, "m"), open);
  }

  function gridSearch(data, index, n, filtered) {
    const {search, observer} = data.squares;
    const run = filtered ? readSolution(apply(parse(data.grids.terms[index]),
      parse(search), numbers(data).numeral(n), observer, "m")) : squares(data, index, n);
    // Reconstruct probes with ordinary integers independently of the SK evaluation.
    const trace = [], grid = filtered ? data.grids.grids[n % 4] : [1,0,1,0];
    if (!grid) {
      if (run.pair) throw Error("Unexpected solution in an empty grid");
      return {...run, trace};
    }
    const [a,b,c,d] = grid;
    let u = 0, v = 0, growing = true;
    for (;;) {
      const x = a*(index ? v : u)+b;
      const y = index || filtered ? x+c*(index ? u : v)+d : v;
      trace.push([x,y]);
      const score = x*x + y*y;
      if (score === n) {
        if (String(run.pair) !== String([x,y])) throw Error("Grid disagrees with SK");
        return {...run, trace};
      }
      if (growing && score < n) v++;
      else if (growing) { growing = false; v--; }
      else if (score < n) u++;
      else if (v) v--;
      else {
        if (run.pair) throw Error("Miss disagrees with SK");
        return {...run, trace};
      }
    }
  }

  function squareWindow(n, width) {
    return [n, 2*n].map((t, i) => {
      const trials = [];
      for (let y = Math.floor(Math.sqrt(t)); y >= 0 && trials.length < width; y--) {
        const rest = t-y*y, x = Math.floor(Math.sqrt(rest));
        const exact = x*x === rest && x <= y;
        trials.push({t, y, rest, x, exact});
        if (exact) return {trials, pair:i ? [(y-x)/2, (y+x)/2] : [x, y]};
      }
      return {trials, pair:null};
    });
  }

  function descent(data, index, n, depth, split = false) {
    const {decoders, observer} = data.squares;
    const terms = data.descent, {numeral} = numbers(data);
    return readSolution(apply(numeral(depth), parse(split ? terms.split : terms.fused), parse(terms.base),
      parse(decoders[index]), parse(decoders[1-index]), numeral(n), observer, "m"));
  }

  function quarters(data, index, k) {
    const {search, decoders, observer} = data.squares;
    const solver = [parse(search), parse(decoders[index])];
    return readSolution(apply(parse(data.quarters.term), solver, numbers(data).numeral(4**k), observer, "m"));
  }

  function factored(data, index, c, k) {
    const {search, decoders, observer} = data.squares;
    const {pair, baseOnly, full} = data.guard, {numeral} = numbers(data);
    const solver = [parse(search), parse(decoders[index])];
    const input = apply(parse(pair), numeral(c), numeral(k));
    const decision = readSolution(apply(parse(baseOnly), solver, input, ["K", ["K", "yes"]], "no"));
    const answer = readSolution(apply(parse(full), solver, input, observer, "m"));
    if (decision.verdict !== Boolean(answer.pair)) throw Error("Decision and witness disagree");
    return {decision, answer};
  }

  function questionKind(bits) {
    // Compare each answer with the next on successively smaller images of doubling.
    for (let depth = 0; depth <= 2; depth++) {
      let stable = true;
      for (let r = 0; r < 12; r += 2**depth) {
        if (bits[r] !== bits[2*r % 12]) stable = false;
      }
      if (stable) return depth;
    }
    return 3;
  }

  function question(data, bits, c, k) {
    const {I, numeral} = numbers(data), {ask, readers} = data.questions;
    // Compile the question before supplying either input. Only SK selects the row.
    let table = I;
    for (let r = 11; r >= 0; r--) {
      let word = 0;
      for (let i = 0; i < 4; i++) word = 2*word + Number(bits[(r << i) % 12]);
      let option = parse(readers[word]);
      for (let i = 0; i < r; i++) option = ["K", option];
      table = [["S", table], ["K", option]];
    }
    const j = apply(parse(data.squares.search), parse(data.squares.decoders[0]));
    const p = apply(parse(data.guard.pair), numeral(c), numeral(k));
    return readSolution(apply(parse(ask), table, j, p, "yes", "no"));
  }

  const pairIndex = ([x, y]) => 12 * (x % 12) + (y % 12);

  function compareOrders(data, bits) {
    const {edges, probe} = data.orders, {I, numeral} = numbers(data);
    // Keep the first differing certificate. All omitted earlier edges are redundant.
    const edge = edges.find(([, a, b]) => bits[pairIndex(a)] !== bits[pairIndex(b)]);
    const [n, a, b] = edge || edges[edges.length-1];
    function pack(options) {
      let t = I;
      for (let r = 11; r >= 0; r--) {
        let value = options[r];
        for (let j = 0; j < r; j++) value = ["K", value];
        t = [["S", t], ["K", value]];
      }
      return t;
    }
    const rows = Array.from({length:12}, (_, i) =>
      pack(bits.slice(12*i, 12*i+12).map(bit => bit ? "K" : ["K", I])));
    const read = apply(parse(probe), pack(rows));
    const results = [a, b].map(pair => {
      const run = readSolution(apply(read, numeral(pair[0]), numeral(pair[1]), "yes", "no"));
      if (run.verdict !== bits[pairIndex(pair)]) throw Error("Pair observation disagrees");
      return {pair, ...run};
    });
    return {first:edge ? n : null, n, results};
  }

  function pellStep(data, seed, k) {
    const {four, lift, read} = data.pell, {numeral} = numbers(data);
    return readFour(apply(numeral(k), parse(lift), apply(parse(four), ...seed.map(numeral)), read));
  }

  function rewindExample(data, index) {
    const {term, rows} = data.rewind, {numeral} = numbers(data);
    const {m, goal, start, k, old} = rows[index];
    const target = apply(parse(data.pell.four), ...goal.map(numeral));
    const back = readFour(apply(parse(term), numeral(m-1), numeral(k), target, data.pell.read));
    const forward = pellStep(data, start, k);
    const match = (values, residues) => values.every((v, i) => v % m === residues[i]);
    if (!match(start, back.values) || !match(forward.values, goal))
      throw Error("Inconsistent rewind cells");
    const [x,y,p,q] = forward.values, n = x*x+y*y;
    if (n !== p*p+q*q || x > y || p > q || x*x >= 2*y+1 || (q-p)**2 >= 2*(p+q)+1)
      throw Error("Rewind example failed the extremum test");
    const prior = starExample({stars:[{m, a:goal.slice(0,2), b:goal.slice(2), path:[old]}]}, 0);
    return {m, goal, start, k, n, back, forward, previous:prior.edges[0].n};
  }

  function readFour(t) {
    for (let steps = 0; steps <= 250000; steps++) {
      const change = next(t);
      if (change) {
        t = change.term;
        continue;
      }
      const values = [];
      for (let i = 0; i < 4; i++) {
        let chain = t[1], count = 0;
        t = t[0];
        while (Array.isArray(chain) && chain[0] === "f") {
          count++;
          chain = chain[1];
        }
        if (chain !== "a") throw Error("Malformed Pell coordinate");
        values.unshift(count);
      }
      if (t !== "mark") throw Error("Malformed quadruple");
      return {values, steps};
    }
    throw Error("Unknown: Pell reduction budget exhausted");
  }

  function starExample(data, index) {
    const {a, b, m, path} = data.stars[index];
    const gcd = (x, y) => y ? gcd(y, x % y) : x;
    const norm = ([x, y]) => x*x + y*y;
    const divisor = m * [...a, ...b].reduce((g, v) => gcd(g, 2*v), m);
    const delta = Math.abs(norm(a) - norm(b));
    if ((delta % divisor === 0) !== (path.length === 1)) throw Error("Direct test failed");
    const edges = path.map(([seed, k]) => {
      let [x, y, p, q] = seed.map(BigInt);
      for (let i = 0; i < k; i++) {
        const w = p + q + 2n*y;
        [y, p, q] = [y + 2n*(p+q+y), p+w, q+w];
      }
      const n = x*x+y*y;
      if (n !== p*p+q*q || x > y || p > q || x*x >= 2n*y+1n || (q-p)**2n >= 2n*(p+q)+1n)
        throw Error("Invalid extremal pair");
      const cell = (u, v) => [u, v].map(z => Number(z % BigInt(m)));
      return {seed, k, n, values:[x, y, p, q], from:cell(x, y), to:cell(p, q)};
    });
    if (edges.length && (String(edges[0].from) !== String(a) ||
        (edges.length === 1 ? String(edges[0].to) !== String(b) :
          String(edges[1].from) !== String(b) || String(edges[0].to) !== String(edges[1].to))))
      throw Error("Incorrect certificate endpoints");
    return {a, b, m, divisor, delta, edges};
  }

  function readSolution(t, stopAtHole = false) {
    function read(value, f, end) {
      let k = 0;
      while (Array.isArray(value) && value[0] === f) {
        k++;
        value = value[1];
      }
      if (value !== end) throw Error("Malformed numeral");
      return k;
    }
    for (let steps = 0; steps <= 250000; steps++) {
      if (stopAtHole) {
        let h = t;
        while (Array.isArray(h)) h = h[0];
        if (h === "hole") return {pending:true, steps};
      }
      const change = next(t);
      if (change) {
        t = change.term;
        continue;
      }
      if (t === "yes" || t === "no") return {verdict:t === "yes", steps};
      if (t === "m") return {pair:null, steps};
      if (t[0][0] !== "p") throw Error("Malformed search result");
      return {pair:[read(t[0][1], "f", "a"), read(t[1], "g", "b")], steps};
    }
    throw Error("Unknown: reduction budget exhausted");
  }

  function showSteps(box, run, i = 0) {
    const {path, rules} = run;
    const line = run.line || (i => path[i]);
    box.innerHTML = '<summary>Expand into S and K · ' + rules.length +
      (rules.length === 1 ? ' step' : ' steps') + '</summary>' +
      '<div class="stepping"><button>Previous</button><output></output><button>Next</button></div>' +
      '<div class="skline"></div><div class="rule"></div><div class="skline"></div>';
    const [back, forward] = box.querySelectorAll("button");
    const [from, to] = box.querySelectorAll(".skline");
    function draw() {
      back.disabled = i === 0;
      forward.disabled = i === rules.length - 1;
      box.querySelector("output").textContent = "Step " + (i + 1) + " of " + rules.length;
      from.textContent = line(i);
      box.querySelector(".rule").textContent = rules[i] === "S" ?
        "↓   S a b c → a c (b c)" : "↓   K a b → a";
      to.textContent = line(i + 1);
    }
    back.onclick = () => { i--; draw(); };
    forward.onclick = () => { i++; draw(); };
    draw();
  }
  return {numbers, divisorMedian, fourStateTools, splitSwitchTools, splitResidueTools, divisorLabelTools, oneSidedTools, forcedSums, abundantPanel, skChoices, gapSums, prefixMeet, digitNeighbors, factorialTests, primeSpacing, pairClues, primeReserve, divisorMoves, divisorGaps, shortPacks, splitCounts, splitSums, fourSplits, splitOverlaps, unitaryLamps, finiteViews, lampMatching, successorLamps, responsePeriod, adaptiveProbe, peakProbe, branchRing, treePairs, treeCopies, treeStates, edgeBound, overlapWeight, mixedMoments, momentGate, knownDegree, lostGrid, rotationPaths, primeSymmetry, chainTickets, mirrorChains, seamCounts, thinPalettes, twoPalettes, uniqueSums, primeCoins, threeReciprocals, sieveCutoff, sieveLimit, tupleExtensions, nestedTuples, sieveStates, primeLinks, dualGoals, linearCheck, primeCover, primeFilter, intervalCarries, clockChains, primeClocks, adaptiveCarries, carryQueries, phaseWindows, primeSteps, primeTables, goldbachWords, sumProbes, wideSplits, splitSearch, deepCuts, strictMeans, proofWords, hiddenProofTools, primeMonomialTools, primeAffineTools, primeBridgeTools, transferLibraryTools, necklaceRootTools, necklaceLayerTools, countingCellTools, productStrideTools, gcdSumTools, multipleQuestionTools, proofPairTools, primeRotationTools, powerSupportTools, primeWitnessTools, primeChecksumTools, primeMemoryTools, primeBranchTools, primeQuestionTools, primeStreamTools, primeColorTools, coinGapTools, coinPairTools, distinctProductTools, decimalTailTools, factorialUnitTools, hookLayerTools, shuffleTools, lyndonTools, cyclicBoxTools, twoReadingTools, divisorGeneratorTools, signedPowerTools, schurTools, cubeProductTools, halvesTools, weirdTools, suffixTools, repunitTools, amicableTools, oppositeTools, lateLabelTools, ratioTools, complexityTools, productSumTools, arithmetic, choose, parity, flip, remainder, division, divides, six, five, nested, prefix, squares, gridSearch, primeReading, euclid, forward, partitionTools, permutationTools, factoradicTools, fractionDigitTools, primeAdditionTools, recoverSumTools, orderedSumTools, sharedPrimeTools, commonPrimeTools, primeScanTools, divisorMomentTools, divisorDegreeTools, stepRelationTools, stepBalanceTools, primeEdgeTools, primeFamilyTools, necklaceTools, pascalTools, pascalCoverTools, pascalGcdTools, strongTools, lucasTriangleTools, zeroReturnTools, diagonalHookTools, franklinTools, pathParityTools, kummerTools, repetendTools, wythoffTools, differenceTools, catalanTools, carmichaelTools, wilsonTools, fourSquareTools, harmonicTools, integerMeanTools, sharedPickTools, primitiveRootTools, rootLiftTools, heapProbeTools, rulerTools, semigroupTools, coreHookTools, tripleProductTools, prefixPathTools, fairDrawTools, divisorLampTools, lineSumTools, cyclicPlaneTools, heronGridTools, trianglePathTools, inverseTotientTools, primitiveMoveTools, divisorLayerTools, squareSubsetTools, smoothPairTools, fullMultipleTools, fullProductTools, triangularPairTools, forestInverseTools, productWindowTools, distinctSquareTools, sumBoxTools, pairSumTools, fibonacciEntryTools, coprimeGapTools, partitionAlphabetTools, leastDivisorTools, pascalLcmTools, gcdAssignmentTools, primeRunTools, representativeTools, primeMultiplierTools, wordRingTools, degreeListTools, latticeAreaTools, visiblePatchTools, permutationLiftTools, fixedDivisorTools, exactCoverTools, cyclotomicTools, markovTools, powerArrivalTools, powerMeetingTools, missingStepTools, stepNumeralTools, alternatingZeroTools, eraserSpaceTools, identityWordTools, towerHintTools, idempotentTools, perfectTools, factorialFiberTools, factorialZeroTools, patienceTools, parkingTools, colexTools, chipPathTools, powerTwinTools, windowFiberTools, dominoStripTools, balanceWeightTools, circleOrderTools, pruferTreeTools, hilbertFactorTools, clockTools, rationalTools, rootTools, quadraticTools, signedTools, boxTools, periodTools, permutationRootTools, subtractionRootTools, mixingRoot, oneLawTools, midpointTools, divisorLevelTools, orderProductTools, factorialTools, symmetricTools, residuePairTools, consecutiveTools, coinTools, fibonacciTools, intervalTools, chainTools, fractionTools, triangleTools, sigmaTools, practicalTools, brackets, tiedOne, reuseOne, squareWindow, descent, quarters, factored, questionKind, question, compareOrders, pellStep, starExample, rewindExample, logic, calculate, write, showSteps};
})();
