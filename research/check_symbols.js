"use strict";

// Replay the public examples through the same two rules used in the browser.
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");
const assert = require("node:assert/strict");
const source = ["actions", "symbols"].map(name =>
  fs.readFileSync(path.join(__dirname, "../docs", name + ".js"), "utf8")).join("\n");
const {Symbolic, SK_DATA, SK_NUMBERS} = vm.runInNewContext(
  source + "\n;({Symbolic, SK_DATA, SK_NUMBERS})");

{
  const html=fs.readFileSync(path.join(__dirname,"../docs/index.html"),"utf8");
  const ids=new Set();
  for(const [,name] of html.matchAll(/\sid="([^"]+)"/g)) {
    assert.ok(!ids.has(name),"Duplicated HTML id "+name);
    ids.add(name);
  }
  assert.ok(ids.has("sk-choices"));
  assert.ok(ids.has("gap-sums"));
  assert.ok(ids.has("prefix-meet"));
  assert.ok(ids.has("digit-neighbors"));
  assert.ok(ids.has("prime-memory"));
  assert.ok(ids.has("prime-checksum"));
  assert.ok(ids.has("prime-witness"));
  assert.ok(ids.has("power-support"));
  assert.ok(ids.has("prime-rotations"));
  assert.ok(ids.has("proof-pairs"));
  assert.ok(ids.has("multiple-questions"));
  assert.ok(ids.has("gcd-sums"));
  assert.ok(ids.has("product-stride"));
  assert.ok(ids.has("counting-cells"));
  assert.ok(ids.has("necklace-layers"));
  assert.ok(ids.has("necklace-roots"));
  assert.ok(ids.has("transfer-library"));
  assert.ok(ids.has("prime-bridge"));
  assert.ok(ids.has("prime-affine"));
  assert.ok(ids.has("prime-monomials"));
  assert.ok(ids.has("unique-sums"));
  assert.ok(ids.has("prime-coins"));
  assert.ok(ids.has("three-reciprocals"));
  assert.ok(ids.has("sieve-cutoff"));
  assert.ok(ids.has("sieve-limit"));
  assert.ok(ids.has("tuple-extensions"));
  assert.ok(ids.has("nested-tuples"));
  assert.ok(ids.has("sieve-states"));
  assert.ok(ids.has("prime-links"));
  assert.ok(ids.has("dual-goals"));
  assert.ok(ids.has("linear-check"));
  assert.ok(ids.has("prime-cover"));
  assert.ok(ids.has("prime-filter"));
  assert.ok(ids.has("interval-carries"));
  assert.ok(ids.has("clock-chains"));
  assert.ok(ids.has("prime-clocks"));
  assert.ok(ids.has("adaptive-carries"));
  assert.ok(ids.has("carry-queries"));
  assert.ok(ids.has("phase-windows"));
  assert.ok(ids.has("prime-steps"));
  assert.ok(ids.has("prime-tables"));
  assert.ok(ids.has("goldbach-words"));
  assert.ok(ids.has("sum-probes"));
  assert.ok(ids.has("wide-splits"));
  assert.ok(ids.has("split-search"));
  assert.ok(ids.has("deep-cuts"));
  assert.ok(ids.has("factorial-tests"));
  assert.ok(ids.has("prime-spacing"));
  assert.ok(ids.has("pair-clues"));
  assert.ok(ids.has("strict-means"));
  assert.ok(ids.has("proof-words"));
  assert.ok(ids.has("hidden-proof"));
}

{
  const divisors=[1,2,3,5,6,10,15,30];
  for(const a of divisors) for(const b of divisors) for(const c of divisors) {
    const xs=[a,b,c];
    const wanted=[2,3,5].reduce((n,p)=>xs.filter(x=>x%p===0).length>=2?n*p:n,1);
    for(const reverse of [false,true])
      assert.equal(Symbolic.divisorMedian(SK_NUMBERS,xs,reverse).value,wanted);
  }
  console.log("All 512 divisor triples checked under both labelings");
}

{
  const run=Symbolic.fourStateTools(SK_NUMBERS);
  const starts=[[4,4],[2,2,4],[1,1,2,4],[1,1,2,2,2]];
  for(const [i,shape] of starts.entries()) for(const word of ["","ab","aa","bb","a2b"]){
    const xs=shape.slice();
    for(const op of word){
      if(op==="2"){xs.push(2);continue;}
      const d=op==="a"?1:2;
      if(xs.filter(x=>x===d).length%4<2) xs.push(d,d);
      else for(let j=0;j<2;j++) xs.splice(xs.indexOf(d),1);
    }
    let mask=1;
    for(const d of xs) mask^=mask<<d;
    const got=run(i.toString(2).padStart(2,"0"),"100000001",word);
    assert.equal(got.flags,[1,2].map(d=>(xs.filter(x=>x===d).length>>1)&1).join(""));
    assert.equal(got.row,[...mask.toString(2)].reverse().join(""));
  }
  console.log("Twenty four-state readouts checked");
}

{
  const run=Symbolic.splitSwitchTools(SK_NUMBERS);
  const rows=mode=>JSON.stringify(run(mode));
  assert.equal(rows("undo"),"[[1,2,1,0,0],[1,2,2,2,1],[1,2,1,0,0]]");
  assert.equal(rows("2"),"[[1,3,3,1,0],[1,3,3,1,0]]");
  assert.equal(rows("3"),"[[1,4,6,4,1],[1,2,1,0,0]]");
  console.log("Seven exact split switch rows checked");
}

{
  const run=Symbolic.splitResidueTools(SK_NUMBERS);
  for(let i=0;i<5;i++){
    const {rows,total,same}=run(i);
    assert.equal(total,[2,3,4,12,6][i]);
    assert.equal(rows[0].shape.length===rows[1].shape.length,same);
    assert.deepEqual(rows[0].residues,rows[1].residues);
    for(const {shape,counts} of rows){
      const wanted=Array(total+1).fill(0);
      for(let mask=0;mask<2**shape.length;mask++)
        wanted[shape.reduce((n,e,j)=>n+((mask>>j)&1)*e,0)]++;
      assert.deepEqual([...counts],wanted);
    }
  }
  console.log("Five split residue examples checked");
}

{
  const run=Symbolic.divisorLabelTools(SK_NUMBERS);
  for(let k=2;k<=5;k++)for(const reveal of [false,true]){
    const [a,b]=run(k,reveal);
    assert.equal(a.cards,[11,23,35,59][k-2]);
    assert.equal(a.cards,b.cards);
    assert.equal(a.counts.join()===b.counts.join(),!reveal);
    for(const r of [a,b])r.tails.forEach((v,i)=>assert.equal(v,r.shape.filter(e=>e>=i+1).length));
  }
  console.log("Eight divisor label settings checked");
}

{
  const measure=Symbolic.oneSidedTools(SK_NUMBERS);
  for(let k=0;k<256;k++){
    const row=[1,...[0,2,4,6].map(j=>1+((k>>j)&3))];
    let a=1,b=1;
    for(let i=1;i<row.length;i++)if(row[i-1]>row[i]){a*=row[i-1];b*=row[i];}
    assert.deepEqual([...measure(row)],[a,b]);
  }
  assert.deepEqual([...measure([1,2,3,4,7,6,5,8])],[42,30]);
  console.log("One-sided products verified");
}

{
  const run=Symbolic.forcedSums(SK_NUMBERS);
  for(let a=1;a<=32;a++)for(let b=1;b<=32;b++){
    const lo=Math.min(a,b), hi=Math.max(a,b), r=run(a,b);
    assert.equal(r.value,[1,2,3,8].includes(hi/lo)?a+b:null);
    if(r.path)for(const row of r.path)assert.equal(row.reduce((s,x)=>s+x,0),r.value);
  }
  assert.equal(run(5,40).value,45);
  console.log("1024 two-clue sums checked");
}

{
  const test = Symbolic.abundantPanel(SK_NUMBERS);
  for (let i=0;i<64;i++) {
    const b = [...i.toString(2).padStart(6,"0")].map(Number);
    assert.equal(test(b),[0,2,4].filter(j=>b[j]>b[j+1]).length>=2);
  }
  for(let i=-1;i<6;i++) assert.ok(test(SK_NUMBERS.abundantMarks.marks.map((x,j)=>i===j?1-x:x)));
  console.log("64 abundance panels and every single flip checked");
}

{
  const {run}=Symbolic.skChoices(SK_NUMBERS),src=SK_NUMBERS.skChoices;
  assert.equal(src.cases.length,90);
  const signatures=[];
  for(const [i,item] of src.cases.entries()){
    const sums=new Set([0]);
    let mex=1;
    for(let n=1;n<=12;n++){
      while(sums.has(mex))mex++;
      assert.equal(item.weights[n-1],mex);
      // Visit each selection at the position of its final pick.
      for(let mask=1<<(n-1);mask<(1<<n);mask++){
        const word=[...mask.toString(2)].reverse().join("");
        const {total}=run(i,word);
        if(total!==null)sums.add(total);
      }
    }
    if(i<5)signatures.push(Array.from(src.tests,w=>Number(run(i,w).total!==null)).join(""));
  }
  assert.deepEqual(signatures,["000","111","011","001","110"]);
  assert.equal(run(0,"1011").total,null);
  assert.equal(run(1,"1011").total,9);
  assert.equal(run(1,"0011").total,null);
  assert.throws(()=>run(0,"10x"),/Invalid choice/);
  const {repair}=Symbolic.skChoices(SK_NUMBERS);
  for(let i=0;i<90;i++){
    const test=repair(i,"001100110011");
    if(i<5)assert.equal(test?.cost??null,[null,1,1,1,3][i]);
    const words=Array.from({length:64},(_,n)=>n.toString(2).padStart(6,"0"));
    const accepted=words.filter(w=>run(i,w).total!==null);
    for(const w of words){
      const {total,bits}=run(i,w,true);
      if(!src.analysis.exceptions.includes(i+1))assert.equal(Boolean(bits.different),total!==null);
      const options=accepted.filter(p=>[...w].every((d,j)=>d<=p[j]));
      const cost=Math.min(...options.map(p=>[...w].filter((d,j)=>d!==p[j]).length));
      assert.equal(repair(i,w)?.cost??Infinity,cost);
    }
  }
  console.log("90 repair tables and SK detectors checked");
  console.log("90 SK choice rules and their first 12 weights");
}

{
  const {run}=Symbolic.gapSums(SK_NUMBERS);
  for(const [i,want] of [24,31,48,123].entries()){
    const {k,weights}=SK_NUMBERS.gapSums.cases[i];
    const sums=[[0,0]];
    for(const [j,w] of weights.entries()){
      const values=new Set(sums.map(s=>s[0]));
      let v=1;
      while(values.has(v))v++;
      assert.equal(w,v);
      for(const [x,bits] of [...sums]){
        let ok=true;
        for(let d=1;d<=Math.min(k,j);d++)if(d!==k-1&&(bits&(1<<(j-d))))ok=false;
        if(ok)sums.push([x+w,bits|(1<<j)]);
      }
    }
    for(const s of [0,1]){
      const r=run(i,s);
      assert.equal(r.value,want);
      assert.equal(r.j-r.i,s?2*k+1:k-1);
      assert.equal(r.cost,5*want+17);
    }
  }
  assert.throws(()=>run(0,2),/Invalid gap/);
}

{
  const {run}=Symbolic.prefixMeet(SK_NUMBERS);
  for(const [index,want] of [10,108,120,150].entries()){
    const {p,q,frames,answer,cost}=run(index);
    const valid=(n,b)=>[...n.toString(b)].every(d=>+d<=Math.floor(b/2));
    const {lo,hi}=frames[0];
    const hits=[];
    for(let n=Math.max(...lo);n<=Math.min(...hi);n++)
      if(valid(n,p)&&valid(n,q))hits.push(n);
    assert.equal(hits[0],want);
    assert.equal(answer,want);
    for(const f of frames)for(let i=0;i<2;i++)assert.ok(f.lo[i]<=answer&&answer<=f.hi[i]);
    assert.ok(cost>0&&cost<300000);
  }
  assert.throws(()=>run(4),/Invalid pair/);
}

{
  const {run}=Symbolic.digitNeighbors(SK_NUMBERS);
  function central(n){
    let a=1n;
    for(let k=1;k<=n;k++)a=a*BigInt(n+k)/BigInt(k);
    return a;
  }
  for(const p of [11,13]){
    for(let a=0;a<p;a++)for(let b=0;b<p;b++){
      const {n,ok,steps,value,cost}=run(p,a,b);
      assert.equal(n,a*p+b);
      const exact=central(6*n)*central(n)%BigInt(p);
      assert.equal(ok,exact!==0n);
      assert.equal(value,Number(exact));
      assert.ok(cost>0&&cost<100000);
      if(p===11)assert.equal(run(p,b,a).value,value);
      assert.ok(steps>0&&steps<5000);
    }
  }
  assert.throws(()=>run(13,13,0),/Invalid digit/);
  assert.throws(()=>run(11,1,-1),/Invalid digit/);
  assert.equal(run(13,1,3).ok,false);
  assert.equal(run(13,3,1).ok,true);
}

{
  const {run}=Symbolic.factorialTests(SK_NUMBERS);
  const bad=[];
  for(let i=0;i<11;i++){
    const {n,p,excess,steps}=run(i);
    assert.equal(p,43);
    const fac=k=>{let z=1n;for(let j=2;j<=k;j++)z*=BigInt(j);return z;};
    const order=z=>{let k=0;while(z%43n===0n){z/=43n;k++;}return k;};
    assert.equal(order(fac(n)*fac(7*n))-order(fac(2*n)*fac(3*n)**2n),excess);
    if(excess<0)bad.push(n);
    assert.ok(steps>0&&steps<100000);
  }
  assert.deepEqual(bad,[29]);
  assert.throws(()=>run(11),/Invalid factorial test/);
}

{
  const {run}=Symbolic.primeSpacing(SK_NUMBERS);
  for(const [i,base] of [5,17,23,36].entries()){
    for(const t of [0,1,2]){
      const {total,cuts,steps}=run(i,t);
      const [a,b,c,d]=SK_NUMBERS.primeSpacing.choices[i];
      assert.equal(cuts.join(),(t===1?[a,c,b,d]:[a,b,c,d]).join());
      assert.equal(total,t===1?[5,41,72,36][i]:base);
      assert.equal(steps,t*14);
    }
  }
  assert.throws(()=>run(0,3),/Invalid cut/);
}

{
  const {run}=Symbolic.pairClues(SK_NUMBERS);
  for(const [i,x,cost] of [[0,6,479],[1,null,483],[2,30,669]]){
    const {pairs,start,steps}=run(i);
    assert.equal(start,x);
    assert.equal(steps,cost);
    function gcd(a,b){return b?gcd(b,a%b):a;}
    const matches=n=>pairs.every(([a,b])=>gcd(n+a,n+b)>1);
    assert.equal(Array.from({length:30},(_,j)=>j+1).find(matches)??null,x);
  }
  assert.throws(()=>run(3),/Unknown set/);
}

{
  const {run}=Symbolic.primeReserve(SK_NUMBERS);
  for(const [i,{labels,parents}] of SK_NUMBERS.primeReserve.examples.entries()){
    for(const ban of labels){
      const {assignments,changed,steps}=run(i,ban);
      const path=[];
      for(let j=labels.indexOf(ban);j;j=parents[j-1])path.unshift(labels[j]);
      assert.equal(changed.map(a=>a.old).join(","),path.join(","));
      assert.ok(steps>0&&assignments.every(a=>a.now!==ban&&a.number%a.now===0));
    }
  }
  assert.equal(run(0,13).changed.map(a=>a.number).join(","),"320,325");
  assert.throws(()=>run(0,4),/forbidden prime/);
}

{
  const {run}=Symbolic.divisorMoves(SK_NUMBERS);
  for(const [i,d] of [1,2,3,2,1,1].entries())for(const reverse of [false,true]){
    const {n,distance,cards,total,steps,moves}=run(i,reverse);
    assert.equal(distance,d);
    assert.equal(cards.length,d+1);
    for(const g of cards){
      assert.equal(g.reduce((x,y)=>x+y,0),total);
      assert.equal(new Set(g).size,g.length);
      assert.ok(g.every(a=>n%a===0));
    }
    assert.ok(steps>0);
    if(i===0)assert.equal(new Set(cards.flat()).size,6);
    if(i===1&&!reverse)assert.equal(moves.join(","),"1,0");
  }
  assert.throws(()=>run(-1,false),/divisor move/);
}

{
  const {run}=Symbolic.divisorGaps(SK_NUMBERS);
  for(const [i,{row}] of SK_NUMBERS.divisorGaps.examples.entries()){
    const {a,b,steps}=run(i,1);
    assert.ok(steps>0);
    for(const span of [1,2,3,5,8,13,21,34,55,73]){
      const {extra}=run(i,span);
      const added=extra.reduce((v,x)=>v+x,0);
      assert.equal(added,Math.max(0,b-a-span));
      const reachable=new Set([0]);
      for(const x of row.concat(extra))for(const s of [...reachable])reachable.add(s+x);
      const sums=[...reachable].sort((x,y)=>x-y);
      let width=0;
      for(let j=1;j<sums.length;j++)width=Math.max(width,sums[j]-sums[j-1]);
      assert.equal(width,Math.min(span,b-a));
    }
  }
  assert.equal(run(7,1).extra.join(","),"4,9");
  assert.throws(()=>run(0,0),/gap example/);
}

{
  const {run}=Symbolic.shortPacks(SK_NUMBERS);
  let repairs=0;
  for(let i=0;i<7;i++)for(let j=0;j<7;j++){
    const {values,groups,steps}=run(i,j);
    assert.equal(new Set(values).size,6);
    for(const a of values)for(let d=2;d*d<=a;d++)assert.notEqual(a%d,0);
    const good=values.slice(2).some(x=>
      values.slice(2).some(y=>x!==y&&(values[0]*x*y)%24===1));
    assert.equal(groups.length,good?2:1);
    repairs+=groups.length-1;
    assert.ok(steps>0);
  }
  assert.equal(repairs,21);
  assert.throws(()=>run(0,7),/packing example/);
}

{
  const {run}=Symbolic.splitCounts(SK_NUMBERS);
  for(const [i,pair] of [[2,2],[1,2],[4,4],[6,6],[3,4],[0,0]].entries()){
    for(const incl of [false,true]){
      const {k,dimension,total,steps}=run(i,incl);
      assert.equal(k,pair[+incl]);
      assert.equal(dimension,(incl?[3,3,3,4,4,4]:[7,7,7,10,8,10])[i]);
      assert.equal(total,2**(SK_NUMBERS.splitCounts.cases[i].blocks.length-1)-1+Number(incl));
      assert.ok(steps>0);
    }
  }
  assert.throws(()=>run(0,2),/split count/);
}

{
  const {run}=Symbolic.splitSums(SK_NUMBERS);
  for(const [i,g] of [1,3,8,3,1].entries())for(const m of [2,3,5,8]){
    const {all,single,probes,last,steps,answer}=run(i,m);
    assert.equal(all,g);
    assert.equal(answer,g%m===0?"yes":"no");
    assert.equal(probes.length,SK_NUMBERS.splitSums.cases[i].length);
    assert.equal(last,2**(probes.length-1)-1);
    if(i===0)assert.equal(single,5);
    if(i===3)assert.equal(single,15);
    assert.ok(steps>0);
  }
  assert.throws(()=>run(0,7),/split example/);
}

{
  const {run}=Symbolic.fourSplits(SK_NUMBERS);
  for(let mode=0;mode<2;mode++)for(let i=0;i<16;i++){
    const {totals,records,steps}=run(mode,i);
    assert.equal(totals.length,11);
    assert.equal(totals[0],mode===0?5:7);
    assert.ok(!records.includes(i));
    assert.equal(new Set(records).size,totals[0]);
    assert.ok(steps>0);
  }
  assert.throws(()=>run(0,16),/repair/);
}

{
  const {read,run}=Symbolic.splitOverlaps(SK_NUMBERS),src=SK_NUMBERS.splitOverlaps;
  for(let i=0;i<3;i++){
    for(const [j,{q}] of src.queries.entries()){
      const n=src.words[i].filter(w=>q.every(k=>w[k]==="1")).length;
      assert.equal(read(i,j).n,n);
    }
    const result=run(i,true);
    assert.equal(result.triple,[0,0,1][i]);
    assert.equal(run(i,false).triple,i?null:0);
    result.bins.forEach((n,j)=>assert.equal(n,src.words[i].filter(w=>parseInt(w,2)===j).length));
    assert.equal(src.paths[i].length,i?7:6);
  }
  assert.deepEqual(run(1,false).counts,run(2,false).counts);
  assert.throws(()=>read(0,7),/query/);
}

{
  const {run}=Symbolic.unitaryLamps(SK_NUMBERS);
  for(const [i,m] of [[0,4],[1,9],[2,36]]){
    for(const z of [5,41,205,13,65,25,61]){
      const {proxy,rows,records,steps}=run(i,z);
      const wanted=[13,41].find(u=>u%m===5%m&&5*u%m===z%m);
      assert.equal(proxy?.[0],wanted);
      assert.equal(records.length,[1,5,6][i]);
      assert.ok(steps>0&&steps<=100000);
      for(const x of rows)for(const y of rows)
        assert.equal(x.bits.join("")===y.bits.join(""),x.a%m===y.a%m);
    }
  }
  assert.throws(()=>run(2,0),/coprime/);
}

{
  const {run}=Symbolic.finiteViews(SK_NUMBERS);
  for(let i=0;i<6;i++){
    const {cap,z,left,right,rows,ok,steps}=run(i);
    assert.equal(ok,i===0||i===5);
    assert.equal(ok,rows.every(([a,b,c])=>a+b===c));
    assert.ok(steps>0&&steps<=100000);
    for(const [id,list] of [[2,left],[z,right]]){
      const actual=n=>({2:28,3:63,4:112,28:2,63:3,112:4})[n]||n;
      const names=Array.from({length:cap},(_,k)=>k+1);
      assert.deepEqual([...list],names.filter(n=>actual(id)%actual(n)===0));
    }
  }
  assert.throws(()=>run(-1),/divisor/);
}

{
  const {run}=Symbolic.lampMatching(SK_NUMBERS);
  const seen=new Set();
  for(let mask=0;mask<16;mask++){
    const {c,cells,ok,steps}=run(mask);
    assert.equal(ok,mask===9||mask===6);
    assert.equal(cells.reduce((v,x)=>v*2+Number(x.on),0),mask);
    assert.ok(steps>0&&steps<=100000);
    seen.add(c);
  }
  assert.equal(seen.size,16);
  assert.equal(run(9).c,1);
  assert.equal(run(6).c,23);
  assert.equal(run(15).c,3);
  assert.throws(()=>run(16),/mask/);
}

{
  const {cover,trial}=Symbolic.successorLamps(SK_NUMBERS);
  let checks=0;
  for(let i=0;i<5;i++){
    const {p,k,q,cells}=cover(i);
    assert.equal(cells.length,(p-1)*p**(k-1));
    for(const {a,t,w} of cells){
      assert.equal((a*t+1)%q,0);
      assert.ok(trial(i,a,w).every(r=>!r.factor));
      for(let u=t;u<w;u+=q)assert.ok(trial(i,a,u).some(r=>r.factor));
      checks+=cells.length;
    }
    assert.throws(()=>trial(i,1,p),/trial/);
  }
  assert.equal(checks,780);
  assert.equal(cover(1).cells.find(c=>c.a===5).w,16);
  assert.ok(trial(1,5,7).some(r=>r.value===8&&r.factor===2));
  assert.throws(()=>cover(-1),/lamp/);
}

{
  const {run,cases,scale,bound}=Symbolic.responsePeriod(SK_NUMBERS);
  const gcd=(x,y)=>y?gcd(y,x%y):x;
  const lcm=(x,y)=>x/gcd(x,y)*y;
  function direct(xs){
    const top=xs.reduce(lcm);
    let result=0;
    for(let subset=1;subset<(1<<xs.length);subset++){
      let sign=-1,d=1;
      xs.forEach((v,i)=>{if(subset&(1<<i)){sign=-sign;d=lcm(d,v);}});
      if(d===top)result+=sign;
    }
    return result;
  }
  cases.forEach(({xs,base,top,bits},i)=>{
    const model=run(i,1);
    assert.equal(model.base,base);
    assert.equal(model.m,i===2?0:top);
    assert.equal(run(i,20000).value,direct([...xs,20000]));
    for(let j=1;j<=bound;j++){
      assert.equal(run(i,j).value,direct([...xs,j]));
      assert.equal(run(i,scale*j).value,direct([...xs,scale*j]));
      assert.equal(bits[j-1],Math.abs(run(i,scale*j).value)%2);
    }
  });
  assert.deepEqual(cases[3].bits,cases[4].bits);
  assert.equal(run(5,7).base,-1);
  assert.equal(run(6,7).base,-2);
  assert.throws(()=>run(0,0),/input/);
}

{
  const {run,count,depth,fixed}=Symbolic.adaptiveProbe(SK_NUMBERS);
  assert.equal(count,38);
  assert.equal(depth,7);
  assert.equal(fixed.length,10);
  const lengths=Array(8).fill(0),prefixes=new Map();
  for(let i=0;i<count;i++){
    const {trace}=run(i);
    let key="",left=count;
    for(const step of trace){
      assert.equal(step.before,left);
      assert.ok(step.left<left);
      if(prefixes.has(key))assert.equal(prefixes.get(key),step.divisor);
      prefixes.set(key,step.divisor);
      key+=","+step.delta;
      left=step.left;
    }
    assert.equal(left,1);
    lengths[trace.length]++;
  }
  assert.deepEqual(lengths,[0,0,2,6,7,9,6,8]);
  assert.throws(()=>run(-1),/list/);
}

{
  const {check}=Symbolic.peakProbe(SK_NUMBERS);
  for(const [m,total,expected] of [[30,9,14],[60,11,14],[180,14,4],[900,16,1]]){
    let count=0;
    for(let mask=0;mask<64;mask++){
      const omitted=[1,2,3,4,5,6].filter(i=>mask&(1<<(i-1)));
      const r=check(m,omitted);
      assert.equal(r.total,total);
      if(!r.witness)count++;
      else{
        const {a,prev,row}=r.witness;
        assert.ok(omitted.includes(a));
        assert.equal(prev.base,row.base);
        assert.notEqual(prev.results[a],row.results[a]);
        for(let j=1;j<7;j++)if(!omitted.includes(j))assert.equal(prev.results[j],row.results[j]);
      }
    }
    assert.equal(count,expected);
  }
  assert.throws(()=>check(90,[]),/LCM/);
}

{
  const {run}=Symbolic.branchRing(SK_NUMBERS);
  const counts=[0,0,0];
  for(const a of "ABCDEFG")for(const b of "ABCDEFG")for(const c of "ABCDEFG")for(const d of "ABCDEFG"){
    const word=a+b+c+d;
    const result=run(word);
    counts[Math.abs(result.value)]++;
    assert.equal(result.value,run(b+c+d+a).value);
  }
  assert.deepEqual(counts,[1857,544,0]);
  assert.equal(run("BACA").value,1);
  assert.equal(run("BCAA").value,0);
  assert.equal(run("AAA").value,-2);
  assert.equal(run("AAADAA").value,2);
  assert.equal(run("AAAAAAAAA").value,-2);
  assert.throws(()=>run("AB"),/branch/);
  assert.throws(()=>run("AHB"),/branch/);
}

{
  const {solve,guardPlan}=Symbolic.treePairs(SK_NUMBERS);
  const counts={collision:0,cross:0,ok:0};
  const lengths=[0,0,0,0];
  let either=0,right=0;
  for(let i=0;i<512;i++){
    const result=solve(i);
    counts[result.reason||"ok"]++;
    const left=guardPlan(i),other=guardPlan(i,true);
    assert.equal(!!left,!result.reason&&[7,56,448].every(r=>(r&i)!==r));
    assert.equal(!!other,!result.reason&&[73,146,292].every(c=>(c&i)!==c));
    for(const plan of [left,other])if(plan)assert.equal(plan.reduce((a,b)=>a&b),i);
    if(left)lengths[left.length]++;
    if(other)right++;
    if(left&&other)either++;
  }
  assert.deepEqual(lengths,[0,42,252,46]);
  assert.equal(right,340);
  assert.equal(either,262);
  assert.deepEqual(counts,{collision:58,cross:27,ok:427});
  assert.equal(solve(110).cost,12);
  assert.equal(solve(273).cost,9);
  assert.equal(solve(238).reason,"collision");
  assert.equal(solve(79).reason,"cross");
  assert.throws(()=>solve(512),/pattern/);
}

{
  const {run,solve}=Symbolic.treeCopies(SK_NUMBERS);
  assert.equal(solve("ABC","even").k,4);
  assert.equal(solve("ABC","odd").k,1);
  assert.equal(solve("BGC","even").expr,"(X X)");
  assert.equal(solve("ACB","odd"),null);
  assert.equal(solve("GGA","odd").k,3);
  const seen=new Set();
  [25,109,151,151].forEach((n,i)=>{
    const keys=Object.keys(SK_NUMBERS.treeCopies.levels[i+1]);
    assert.equal(keys.length,n);
    for(const key of keys)seen.add(run(key,i+1).outputs);
  });
  assert.equal(seen.size,301);
  assert.throws(()=>run("ABC",0),/target/);
}

{
  const {run}=Symbolic.treeStates(SK_NUMBERS);
  const trees=[[],[[]],[[[]]],[[[[],[]]]],[[],[]],[[[],[]]],[[],[[]]]];
  const scores=[0,1,-1,0,-1,1,0];
  const table=["BCAEFDG","EGBBGEG","GFCGCFG","EFDBCAG","BGEEGBG","GCFGFCG","GGGGGGG"];
  for(let i=0;i<7;i++){
    const a=trees[i];
    assert.equal(run(a).tag,"ABCDEFG"[i]);
    assert.equal(run(a).value,scores[i]);
    assert.equal(run([[[a]]]).tag,run(a).tag);
    for(let j=0;j<7;j++)assert.equal(run([...a,trees[j]]).tag,table[i][j]);
  }
}

{
  const {run,cases}=Symbolic.edgeBound(SK_NUMBERS);
  assert.equal(cases.length,7);
  cases.forEach(({edges,primes},i)=>{
    let direct=0;
    for(let bits=1;bits<2**edges.length;bits++){
      const group=edges.filter((_,j)=>bits&(1<<j));
      if(new Set(group.flat()).size===primes.length)direct+=group.length%2?1:-1;
    }
    assert.equal(run(i).value,direct);
  });
  assert.throws(()=>run(-1),/prime graph/);
}

{
  const {run}=Symbolic.overlapWeight(SK_NUMBERS);
  [[30,-2,4],[36,0,2],[30,1,1],[210,-3,11],[30030,3,5]].forEach(([lcm,c,n],i)=>{
    const {target,total,groups}=run(i);
    assert.equal(target,lcm);
    assert.equal(total,c);
    assert.equal(groups.length,n);
  });
  assert.throws(()=>run(-1),/overlap/);
}

{
  const {run}=Symbolic.mixedMoments(SK_NUMBERS);
  for(let n=0;n<3;n++)for(let r=0;r<27;r++)for(let j=0;j<3;j++){
    const t=(r+9*j)%27;
    for(const all of [true,false]){
      const {result,shown}=run(n,r,t,all);
      assert.equal(result,((n-r+j)%3+3)%3);
      assert.equal(shown.filter(x=>x===null).length,all?0:3);
    }
  }
  for(const v of [[0,1,0],[3,0,0],[0,27,0],[0,-1,8]])assert.throws(()=>run(...v),/residues/);
}

{
  const {run}=Symbolic.momentGate(SK_NUMBERS);
  for(let n=0;n<4;n++)for(let r=0;r<4;r++)for(let t=0;t<4;t++){
    assert.equal(run(n,r,t).result,["even","badA","odd","badB"][(2*n+r+t)%4]);
  }
  for(const x of [-1,4,1.5,"0"])assert.throws(()=>run(1,x,2),/residues/);
}

{
  const {run}=Symbolic.knownDegree(SK_NUMBERS);
  for(let i=0;i<256;i++){
    const row=Array.from({length:8},(_,j)=>(i>>j)&1?7:8);
    const count=row.filter(x=>x===7).length;
    if(count!==0&&count!==4)continue;
    for(let j=0;j<=5;j++){
      const prefix=row.slice(0,j);
      assert.equal(run(prefix).result,prefix.includes(7)?4:j===5?0:null);
    }
  }
  assert.throws(()=>run([9]),/neighbour/);
}

{
  const {run}=Symbolic.lostGrid(SK_NUMBERS);
  assert.equal(run(false).row.join(","),"116,512,624");
  assert.equal(run(true).row.join(","),"120,502,630");
  assert.throws(()=>run(null),/Choose/);
}

{
  const {run}=Symbolic.rotationPaths(SK_NUMBERS);
  assert.equal(run(8).order.join(","),"0,4,2,6,1,5,3,7");
  assert.equal(run(9).order.join(","),"0,3,6,1,4,7,2,5,8");
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  for(const n of [4,8,9,16,25]){
    const {order,steps}=run(n);
    assert.ok(steps>0);
    for(let k=0;k<=n;k++){
      const images=new Set(order.map(t=>order.slice(0,k).map(v=>(t+v)%n).sort().join(",")));
      assert.equal(images.size,n/gcd(n,k));
    }
  }
  assert.throws(()=>run(6),/Unsupported/);
}

{
  const {run}=Symbolic.primeSymmetry(SK_NUMBERS);
  for(let i=0;i<9;i++)for(let n=0;n<=7;n++){
    const {index,steps}=run(i,n);
    assert.equal(index,i<2?i:2+(i-2+n)%7);
    assert.ok(steps>0);
  }
  assert.throws(()=>run(9,1),/rotation/);
  assert.throws(()=>run(2,8),/rotation/);
}

{
  const {run}=Symbolic.chainTickets(SK_NUMBERS);
  for(const [h,size] of [[1,2],[2,24],[3,720]]){
    const seen=new Set(),sample=h===3?[1,273,720]:Array.from({length:size},(_,i)=>i+1);
    for(const i of sample){
      const {order,rows,n}=run(h,i);
      seen.add(JSON.stringify(rows));
      assert.equal(new Set(rows.flat()).size,2*(2*h+1)**2);
      rows.forEach((c,j)=>{
        const r=Math.ceil(j/2),other=rows[j===0?0:j%2?j+1:j-1];
        assert.equal(c.length,4*h+2-2*r);
        if(!j||j%2){
          const y=order.indexOf(r);
          assert.equal(c[2*h-r],3**y*5**(2*h-y));
        }
        c.forEach((v,k)=>{
          assert.equal(n/v,other.at(-1-k));
          if(k)assert.ok([2,3,5].includes(v/c[k-1]));
        });
      });
    }
    assert.equal(seen.size,sample.length);
  }
  assert.throws(()=>run(2,25),/order/);
}

{
  const {run}=Symbolic.mirrorChains(SK_NUMBERS);
  for(const h of [1,2,3]){
    const {n,rows,groups}=run(h);
    assert.equal(new Set(rows.map(r=>r.d)).size,2*(2*h+1)**2);
    assert.equal(groups.size,4*h+1);
    for(const [key,chain] of groups){
      assert.equal(chain[0].level,Math.abs(key));
      assert.equal(chain.at(-1).level,4*h+1-Math.abs(key));
      chain.forEach(({d,level,steps},i)=>{
        assert.equal(n/d,groups.get(-key).at(-1-i).d);
        assert.ok(steps>0);
        if(i)assert.ok([2,3,5].includes(d/chain[i-1].d)&&level===chain[i-1].level+1);
      });
    }
  }
  assert.throws(()=>run(0),/grid/);
}

{
  const {run,cases}=Symbolic.seamCounts(SK_NUMBERS);
  assert.equal(cases.length,6);
  cases.forEach((c,i)=>{
    const {counts,row,cost,steps,before}=run(i);
    assert.equal(cost,steps);
    assert.equal(counts.length,row.length);
    assert.ok(counts.every((n,j)=>n===row[j]+row[row.length-1-j]));
    assert.equal(Math.max(before,...counts),[9,9,17,4,5,7][i]);
  });
  assert.throws(()=>run(-1),/overlap/);
}

{
  const {run,sides}=Symbolic.thinPalettes(SK_NUMBERS);
  const decks=sides.map(({base,tail})=>base.concat(tail));
  assert.equal(new Set(decks.flat()).size,decks.flat().length);
  for(const n of [37,38,80,163,164,165,288,299,300,301,303,470,777,1000,2000]){
    run(n).forEach(({cards,steps},i)=>{
      assert.equal(new Set(cards).size,cards.length);
      assert.ok(cards.every(p=>decks[i].includes(p)));
      assert.equal(cards.reduce((a,b)=>a+b),n);
      if(n===1000)assert.equal(steps,[110853,75550][i]);
    });
  }
  assert.throws(()=>run(36),/outside/);
  assert.throws(()=>run(2001),/outside/);
}

{
  const {run,targets}=Symbolic.twoPalettes(SK_NUMBERS);
  for(let mask=1;mask<16;mask++){
    const {split,steps}=run(mask);
    assert.ok(steps>0);
    assert.equal(split===null,mask===15);
    if(!split)continue;
    assert.equal(split.flat().sort((a,b)=>a-b).join(","),"2,3,5,7,11,13,17,19,23,29,31");
    for(const xs of split){
      const sums=xs.reduce((s,p)=>[...s,...s.map(x=>x+p)],[0]);
      targets.forEach((t,i)=>{if(mask>>i&1)assert.ok(sums.includes(t));});
    }
  }
  assert.throws(()=>run(0),/targets/);
}

{
  const {run}=Symbolic.uniqueSums(SK_NUMBERS);
  const lengths=[1,3,5,7,9,12,15,20];
  for(let k=1;k<=8;k++)for(const add of (k===8?[false,true]:[false])){
    for(let i=0;i<lengths[k-1];i++){
      const r=run(k,i,add);
      const pairs=r.primes.flatMap((x,j)=>r.primes.slice(j).filter(y=>x+y===r.target).map(y=>[x,y]));
      assert.equal(r.length,lengths[k-1]);
      assert.equal(r.kind,pairs.length===1?"unique":"many");
      if(!add)assert.equal(r.kind,"unique");
      if(r.kind==="unique")assert.equal(r.pair.join(","),pairs[0].join(","));
    }
  }
  assert.equal(run(8,4,true).kind,"many");
  assert.throws(()=>run(4,7,false),/position/);
}

{
  const {run,proof}=Symbolic.primeCoins(SK_NUMBERS);
  for(let i=0;i<4;i++)for(let budget=0;budget<=4;budget++){
    const r=run(i,budget),need=[1,1,2,4][i];
    const fast=run(i,budget,true);
    assert.equal(String(fast.extra),String(r.extra));
    if(i===3&&budget===4)assert.equal(fast.steps,62788);
    assert.equal(r.f,[49,63,65,85][i]);
    assert.ok(r.steps>0);
    assert.equal(r.extra===null,budget<need);
    if(!r.extra)continue;
    assert.ok(r.extra.length<=budget);
    for(let n=r.f+1;n<=r.f+r.p;n++)assert.equal(r.bags[n].reduce((a,b)=>a+b,0),n);
    if(budget===need)assert.equal(r.extra.join(","),["47","29","47,59","47,53,59,79"][i]);
  }
  const {rows,triples}=proof();
  assert.equal(rows.length,5);
  assert.equal(triples.length,165);
  for(const xs of triples)assert.ok(rows.some(r=>r.missing.every(q=>!xs.includes(q))));
  assert.throws(()=>run(1,-1),/coin search/);
}

{
  const {run,width,limit}=Symbolic.threeReciprocals(SK_NUMBERS);
  const hits=[];
  for(let m=4;m<=12;m++){
    assert.equal(width(m),[0,0,1,1,2,2,2,3,3][m-4]);
    for(let j=0;j<=width(m);j++){
      const {p,x,y,z,prime,steps}=run(m,j);
      assert.equal(p,limit(m)-4*j*(j+1));
      assert.ok(limit(m-1)<p&&p<=limit(m)&&steps>0);
      assert.equal(4*x*y*z,p*(x*y+x*z+y*z));
      assert.equal(z,(m+j)*p);
      if(prime)hits.push(p);
    }
  }
  assert.equal(hits.join(","),"41,71,109,101,271,263,317,419,457");
  assert.throws(()=>run(6,2),/offset/);
  assert.throws(()=>run(13,0),/band/);
}

{
  const {run}=Symbolic.sieveCutoff(SK_NUMBERS);
  for(let e=0;e<4;e++)for(let t=0;t<3;t++){
    for(const choice of ["fixed","moving","short"])for(const moving of [false,true]){
      const r=run(e,t,choice,moving);
      const first=[1,0,2,Infinity][e];
      assert.equal(r.before,t>first);
      assert.equal(r.now,t>=first);
      assert.equal(r.blocked,t===first&&choice===(moving?"moving":"fixed"));
      assert.ok(r.steps>0);
    }
  }
  assert.equal(run(0,1,"fixed",false).p,37);
  assert.throws(()=>run(4,0,"fixed",true),/event probe/);
}

{
  const {run}=Symbolic.sieveLimit(SK_NUMBERS);
  for(let n=1;n<=8;n++)for(let i=0;i<5;i++){
    const {rows,witness,period,d,steps}=run(n,i);
    assert.equal(rows.length,n);
    assert.equal(period,[2,6,30,210,2310,30030,510510,9699690][n-1]);
    assert.ok(steps>0&&d%2===1);
    for(const {p,value} of rows){
      assert.equal(value,[+(p===2),+(p!==2),+(p===2),0,1][i]);
      assert.equal(value,witness%p);
      assert.equal((2*d)%p,0);
    }
  }
  assert.throws(()=>run(9,0),/prime query/);
  assert.throws(()=>run(3,-1),/prime query/);
}

{
  const {run}=Symbolic.tupleExtensions(SK_NUMBERS);
  for(let i=0;i<4;i++)for(const reverse of [false,true]){
    const r=run(i,reverse);
    assert.equal(r.count,i===0&&reverse?2:2**i);
    assert.equal(r.p,i===0&&reverse?5:[3,5,7,11][i]);
    assert.ok(r.added.every(x=>x>Math.max(...r.a,...r.b)));
  }
  assert.equal(run(0,false).added.join(","),"16");
  assert.equal(run(0,true).added.join(","),"18,24");
  assert.throws(()=>run(0,0),/admissible/);
}

{
  const {run,cases}=Symbolic.nestedTuples(SK_NUMBERS);
  assert.equal(cases.length,5);
  for(let i=0;i<5;i++)for(const s of [0,2,4]){
    const r=run(i,s);
    assert.equal(!!r.order,i<3||s>=2);
    if(r.order)assert.equal([...r.order].sort((a,b)=>a-b).join(","),r.xs.join(","));
  }
  assert.equal(run(2,0).order.join(","),"4,6,10,12,0,16");
  assert.throws(()=>run(0,-1),/tuple/);
}

{
  const {run}=Symbolic.sieveStates(SK_NUMBERS);
  const counts=[[13,9],[12,23],[11,23],[11,9],[11,23],[11,9],[11,23]];
  for(let id=0;id<7;id++)for(const n of [0,1,7,9,13,15,31,126,255,65535]){
    const high=run(id,n,false),low=run(id,n,true);
    assert.equal(high.pass,low.pass);
    assert.equal(low.counts.join(","),counts[id].join(","));
    assert.equal(low.bits,[...high.bits].reverse().join(""));
    assert.equal(low.trace.length,low.bits.length+1);
  }
  assert.equal(run(1,15,true).pass,true);
  assert.equal(run(3,15,true).pass,false);
  assert.throws(()=>run(1,-1,false),/sieve/);
}

{
  const {run,test}=Symbolic.primeLinks(SK_NUMBERS);
  const ranks=[37,131,137,229,233,337,367,379,563,599,601,607,757,811,853,881];
  for(let k=1;k<=16;k++)for(const next of [true,false]){
    const r=run(k,next);
    assert.equal(r.ok,next);
    assert.equal(r.threshold,ranks[k-1]);
    assert.equal(r.previous.filter(p=>8*p>7*r.q&&p<r.q).length,k-1+Number(next));
  }
  for(const [p,q] of [[0,0],[7,8],[7*2**33,8*2**33],[29585310569,33811783493]])
    assert.equal(test(p,q).ok,7*q<8*p);
  assert.throws(()=>run(0,true),/rank/);
  assert.throws(()=>test(-1,8),/endpoint/);
}

{
  const {run}=Symbolic.dualGoals(SK_NUMBERS);
  assert.throws(()=>run(-1,false),/goal/);
  for(const extra of [false,true])for(const k of [0,105,314,315,316,330,420]){
    const r=run(k,extra);
    assert.equal(r.kind,(k===315||(extra&&k>315))?"proof":"point");
    if(r.kind==="proof")
      assert.equal(r.weights.join(","),"420,420,35,60,14"+(extra?","+(k-315):""));
    else{
      assert.equal(r.deficit,12*Math.abs(315-k));
      assert.equal(r.point[8],k<315?12:-12);
    }
  }
}

{
  const {test,search}=Symbolic.linearCheck(SK_NUMBERS);
  assert.throws(()=>test("other"),/proof/);
  assert.throws(()=>search(0),/budget/);
  for(const kind of ["correct","typo","reverse","short"])
    assert.equal(test(kind).value,Number(kind==="correct"));
  assert.equal(search(13).values.length,0);
  assert.equal(search(14).values.join(","),"360,308,1260,105");
}

{
  const {run}=Symbolic.primeCover(SK_NUMBERS);
  assert.throws(()=>run(5),/family/);
  for(const [d,s] of [[6,"4094858617/13794290510"],[7,"50527/16789608"],[8,"-12604705588/92830930269"]]){
    const {gaps,score,solve}=run(d);
    const {selected}=solve();
    assert.equal(score(selected).fraction,s);
    assert.equal(score(selected).positive,d<8);
    assert.throws(()=>score([1]),/gap/);
    assert.throws(()=>score([selected[0],selected[0]]),/gap/);
    for(const [b] of gaps){
      const alt=selected.includes(b)?selected.filter(x=>x!==b):[...selected,b];
      assert.ok(score(alt).value<score(selected).value);
    }
    if(d===7){
      assert.equal(score([49,144,216]).fraction,"451/628488");
      assert.equal(score([49,119,144]).positive,false);
    }
  }
}

{
  const {run}=Symbolic.primeFilter(SK_NUMBERS);
  assert.throws(()=>run(30,8),/interval/);
  for(const [z,d,want,gap] of [[12,6,"25,30,36","-32/45"],[12,7,"30,35,42","-1/1"],
                              [30,6,"36,42,65","73/455"],[30,7,"42,49,70","-11/175"]]){
    const view=run(z,d);
    assert.equal(view.edges.join(","),want);
    assert.equal(view.margin,gap);
    assert.equal(view.positive,z===30&&d===6);
    assert.ok(view.replay().every(x=>x>0));
    const [a,b,e]=view.edges;
    for(const {j,hit} of view.rows)
      assert.equal(hit,j===d-1||(j>=a&&j<b)||j===e);
  }
}

{
  const {run}=Symbolic.intervalCarries(SK_NUMBERS);
  assert.throws(()=>run(1),/family/);
  for(let d=2;d<=6;d++){
    const {first,at}=run(d);
    assert.equal(first,[13,19,17,23,5][d-2]);
    assert.throws(()=>at(first+1),/row/);
    for(let j=2;j<=first;j++){
      const row=at(j);
      const carry=m=>Math.floor(j/m)-Math.floor(j/(m*d))-Math.floor((d-1)*j/(m*d));
      assert.equal(Number(row.r!==0),carry(1));
      if(row.r)for(const m of [2,3])assert.equal(row.scales.includes(m),!!carry(m));
      assert.equal(row.decision,Number(carry(1)>carry(2)+carry(3)));
    }
  }
}

{
  const {run,cases}=Symbolic.clockChains(SK_NUMBERS);
  assert.throws(()=>run(-1,0,2),/chain/);
  assert.throws(()=>run(0,1,2),/consecutive/);
  cases.forEach(({p,b,order,es},id)=>{
    for(let i=0;i<es.length-1;i++)for(let j=i+2;j<=es.length;j++){
      const {m,k,counts,lo,hi,at}=run(id,i,j);
      const live=Array.from({length:p},(_,n)=>n+1).filter(n=>!order.slice(0,i).includes(n));
      assert.throws(()=>at(m+1),/step/);
      for(let n=0;n<=m;n++){
        const expected=live.slice(0,n).filter(x=>!order.slice(i,j).includes(x)).length;
        assert.equal(counts[n],expected);
        assert.equal(at(n).value,expected);
      }
      for(let h=0;h<m;h++)
        assert.equal(lo<=h&&h<=hi,counts.every((y,n)=>y===Math.floor((k*n+h)/m)));
      assert.equal(lo<=hi,m===p&&k===b);
    }
  });
}

{
  const {run,cases}=Symbolic.primeClocks(SK_NUMBERS);
  assert.throws(()=>run(-1),/clock/);
  cases.forEach(([p,d,b],id)=>{
    const {at,total,table,mismatch}=run(id);
    assert.throws(()=>at(p+1),/tick/);
    const direct=new Set();
    for(let h=0;h<p;h++)
      direct.add(Array.from({length:p},(_,n)=>Math.floor((b*n+h)/p)).join(","));
    let valid=0;
    for(let e=0;e<d;e++)
      valid+=Number(direct.has(Array.from({length:p},(_,n)=>Math.floor((b*Math.floor(d*n/p)+e)/d)).join(",")));
    assert.equal(total,valid);
    for(let n=0;n<=p;n++){
      const {result,two,one}=at(n);
      assert.equal(result.value,table[n].two);
      assert.equal(two.value,Math.floor((b*Math.floor(d*n/p)+b-1)/d));
      assert.equal(one.value,Math.floor((b*n+b-1)/p));
    }
    if(id===2)assert.equal(mismatch,10);
  });
}

{
  const {run}=Symbolic.adaptiveCarries(SK_NUMBERS);
  assert.throws(()=>run(3,27),/three-digit/);
  assert.throws(()=>run(4,7),/three-digit/);
  for(const [p,bound] of [[2,2],[3,3],[5,5]]){
    let longest=0;
    const v=x=>Math.floor(x/p)+Math.floor(x/(p*p))+Math.floor(x/(p**3));
    for(let n=0;n<p**3;n++){
      const {result,steps}=run(p,n);
      assert.equal(result,n);
      longest=Math.max(longest,steps.length);
      let size=p**3;
      steps.forEach(({k,r,sizes,next},i)=>{
        assert.equal(r,v(n+k)-v(n)-v(k));
        assert.equal(sizes.reduce((a,b)=>a+b,0),size);
        assert.equal(next[r],steps[i+1]?.k??null);
        size=sizes[r];
      });
      assert.equal(size,1);
    }
    assert.equal(longest,bound);
  }
}

{
  const {run}=Symbolic.carryQueries(SK_NUMBERS);
  assert.throws(()=>run(3,4,0),/two-digit/);
  assert.throws(()=>run(5,2,25),/two-digit/);
  function valuation(x,p){
    let e=0;
    while(x%p===0){x/=p;e++;}
    return e;
  }
  for(const p of [2,3,5])for(let h=0;h<=p;h++)for(let n=0;n<p*p;n++){
    const {lengths,raw,adjusted,u,v,result}=run(p,h,n);
    assert.equal(result,n);
    for(let i=0;i<p;i++){
      const k=lengths[i];
      assert.equal(k,(p-1)*(i+1)+Number(i>=h));
      let total=0;
      for(let j=1;j<=k;j++)total+=valuation(n+j,p)-valuation(j,p);
      assert.equal(raw[i],total);
      assert.equal(adjusted[i],total+Number(h===0&&i===0));
    }
    assert.ok(u>=0&&v>=0&&u+v<p);
    assert.ok(adjusted.slice(u,p-v).every(x=>x===adjusted[u]&&x!==1));
  }
}

{
  const {run,cases}=Symbolic.phaseWindows(SK_NUMBERS);
  assert.throws(()=>run(-1),/sieve/);
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  cases.forEach((_,id)=>{
    const {period,pair,k,low,lines,inspect}=run(id);
    const tape=Array.from({length:period+k},(_,i)=>Number(gcd(i,period)===1)).join("");
    for(let i=0;i<2;i++)
      assert.equal(lines[i].map(Number).join(""),tape.slice(pair[i],pair[i]+k));
    assert.throws(()=>inspect(low-1),/length/);
    for(let w=low;w<=k;w++){
      const {count,last}=inspect(w);
      const seen=new Set();
      for(let i=0;i<period;i++)seen.add(tape.slice(i,i+w));
      assert.equal(count,seen.size);
      assert.equal(count===period,w===k);
      assert.equal(last[0]!==last[1],w===k);
    }
  });
  assert.equal(run(0).inspect(116).count,1429);
  assert.equal(run(1).inspect(116).count,1505);
}

{
  const {run}=Symbolic.primeSteps(SK_NUMBERS);
  assert.throws(()=>run(256),/outputs/);
  const primes=[];
  function prime(n){
    for(let i=2;i*i<=n;i++)if(n%i===0)return false;
    return n>=2;
  }
  for(let r=2;r*r<=10961;r++)if(prime(r))primes.push(r);
  assert.deepEqual([...SK_NUMBERS.primeSteps.primes],primes);
  for(let j=0;j<256;j++){
    const {n,d,rows}=run(j);
    assert.equal(d,210);
    assert.ok(n>=105&&n+7*d<=10961&&n%2===1);
    assert.equal(rows.length,8);
    rows.forEach(({a,b,c,sum,yes,steps},i)=>{
      assert.equal(4*a+2*b+c,i);
      assert.equal(sum,n+210*i);
      assert.equal(yes,prime(sum));
      assert.equal(yes,Boolean(j&(128>>i)));
      assert.ok(steps>0);
    });
  }
  assert.equal(run(23).n,3827);
  assert.equal(run(105).n,3091);
}

{
  const {run}=Symbolic.primeTables(SK_NUMBERS);
  assert.throws(()=>run(16),/table/);
  function prime(n){
    for(let i=2;i*i<=n;i++)if(n%i===0)return false;
    return n>=2;
  }
  for(let id=0;id<16;id++){
    const {n,rows}=run(id);
    assert.equal(rows.length,4);
    assert.ok(n>=3&&n%2===1&&n+16<=107);
    rows.forEach(({a,b,x,sum,yes,steps},i)=>{
      assert.equal(a*2+b,i);
      assert.equal(x,12*a+4*b);
      assert.equal(sum,n+x);
      assert.equal(yes,prime(sum));
      assert.equal(yes,Boolean(id&(8>>i)));
      assert.ok(steps>0);
    });
    for(let v=3;v<n;v+=2)assert.ok(rows.some(r=>prime(v+r.x)!==r.yes));
  }
  assert.equal(run(6).n,49);
  assert.equal(run(1).n,21);
  assert.equal(run(7).n,25);
}

{
  const {solve}=Symbolic.goldbachWords(SK_NUMBERS);
  assert.throws(()=>solve([3,3,3,3,2]),/labels/);
  function prime(n){
    for(let r=2;r*r<=n;r++)if(n%r===0)return false;
    return n>=2;
  }
  let passed=0;
  for(let i=0;i<243;i++){
    const ps=Array.from({length:5},(_,j)=>[3,5,7][Math.floor(i/3**j)%3]);
    const {ok,example,grid}=solve(ps);
    grid.forEach((row,d)=>row.forEach((fail,a)=>{
      for(let j=0;j<(fail<0?5:fail);j++)assert.notEqual((a+j*d+9-ps[j])%3,0);
      if(fail>=0)assert.equal((a+fail*d+9-ps[fail])%3,0);
    }));
    if(!ok)continue;
    passed++;
    const [a,d]=example;
    assert.ok(a>=16&&d>0&&(a+d*4)<=1540&&a%2===0&&d%2===0);
    ps.forEach((p,j)=>assert.equal([3,5,7].find(q=>prime(a+j*d-q)),p));
  }
  assert.equal(passed,207);
}

{
  const {run,cases}=Symbolic.sumProbes(SK_NUMBERS);
  assert.throws(()=>run(-1,1,1),/precision/);
  assert.throws(()=>run(1,0,1),/input/);
  assert.throws(()=>run(0,1,3),/schedule/);
  const expected=[[4,3,3],[8,4,4],[16,6,5],[6,4,4],[18,7,6],[20,8,8]];
  cases.forEach(({p,k,costs},id)=>{
    const worst=[0,0,0];
    assert.deepEqual([...costs],expected[id]);
    for(let x=1;x<=p**k;x++)for(const mode of [0,1,2]){
      const {w,size,log,costs:bill}=run(id,x,mode);
      assert.deepEqual([...bill],expected[id]);
      assert.equal(w,size-x);
      assert.ok(log.length<=[1,2,k*(p-1)][mode]);
      let count=0;
      for(const {q,replies} of log){
        count+=q.length;
        q.forEach((z,i)=>{
          let s=1;
          while(s<size&&(x+z)%(p*s)===0)s*=p;
          assert.equal(replies[i],s===size?0:s);
        });
      }
      worst[mode]=Math.max(worst[mode],count);
    }
    assert.deepEqual(worst,expected[id]);
  });
}

{
  const {run}=Symbolic.wideSplits(SK_NUMBERS);
  assert.throws(()=>run(3,0),/pairs/);
  assert.throws(()=>run(4,1),/index/);
  assert.throws(()=>run(4,6),/index/);
  for(let m=4;m<=10;m++){
    for(let j=0;j<=m+1;j++){
      if(j===1)continue;
      const {cells,a,b,head,steps}=run(m,j);
      assert.equal(cells.length,m);
      cells.forEach(([i,x,y],p)=>{
        assert.equal(i,p+2);
        assert.equal(x,2*i+2);
        assert.equal(y,2*i+2+Number(i===j));
      });
      assert.equal(a,m*(m+5));
      assert.equal(b,a+Number(j!==0));
      assert.equal(head,j?"right":"left");
      assert.ok(steps>0);
    }
  }
}

{
  const {run,sums}=Symbolic.splitSearch(SK_NUMBERS);
  const data=sums();
  assert.equal(data.tests.length,18);
  assert.equal(data.height,4);
  const kept=[];
  for(const {expr,q,args,ok,steps} of data.tests){
    const [a,b,c,d,e,f]=args;
    assert.equal(ok,a>b&&c>=d&&e<=f);
    assert.ok(steps>0);
    if(ok)kept.push([expr,q]);
  }
  assert.deepEqual(kept,[["A − B + C − D",-1],["A − B + C − E",0]]);
  assert.throws(()=>run(1),/chain/);
  for(const m of [2,3,4]){
    const {tests,height}=run(m);
    assert.equal(tests.length,(2*m+1)*2*m);
    assert.equal(height,2**(m+1)-1);
    const winners=[];
    for(const {x,y,q,args,ok,steps} of tests){
      const [a,b,c,d,e,f]=args;
      assert.equal(ok,a>b&&c>=d&&e<=f);
      assert.ok(steps>0);
      if(ok)winners.push([x,y,q]);
    }
    assert.deepEqual(winners,[["Y","X",0],["Y","T",-1]]);
  }
}

{
  const {run}=Symbolic.deepCuts(SK_NUMBERS);
  assert.throws(()=>run(0),/depth/);
  for(let m=1;m<=4;m++){
    const {weights,layers,steps}=run(m), L=2**m-1;
    assert.equal(steps,[966,6215,40425,284333][m-1]);
    assert.equal(weights.length,L);
    assert.equal(layers.length,L+1);
    for(let r=0;r<=L;r++){
      const [a,b]=layers[r];
      assert.equal(a,L+r);
      assert.equal(b,2*L);
      if(r<L)assert.equal(weights[r],2*(L-r));
    }
  }
}

{
  const {run}=Symbolic.strictMeans(SK_NUMBERS);
  assert.throws(()=>run(-1),/Unknown/);
  for(let i=0;i<4;i++){
    const {history,steps,bound,mask}=run(i);
    assert.equal(steps,[7722,20916,20763,3129][i]);
    assert.equal(bound,7);
    assert.equal(mask.join(""),i===3?"111":"000");
    assert.equal(history.length,[6,13,13,0][i]);
    if(i===3)continue;
    let w=[0,0,0];
    for(const v of history){
      assert.equal(w.join(),v.join());
      const [x,y,z]=w;
      w=[i===0?1:1+Math.floor(z/2),1+Math.floor((x+z)/2),
         i===2?y+1:1+Math.floor((y+z)/2)];
    }
    assert.equal(w.join(),history.at(-1).join());
    assert.equal(w.join(),i===0?"1,3,4":"4,6,7");
  }
}

{
  const {run}=Symbolic.proofWords(SK_NUMBERS);
  assert.throws(()=>run(2),/premises/);
  const expected=[[[0],[1,0,0],[2,0,1,0,0]],[[0],[1,0,0],[3,1,0,0,1,0,0]],[4,2,4,7]];
  for(let n=3;n<=5;n++){
    const {words,walk,steps}=run(n);
    assert.deepEqual(JSON.parse(JSON.stringify(words||walk)),expected[n-3]);
    assert.equal(steps,[4177,9037,81213][n-3]);
  }
}

{
  const {run}=Symbolic.hiddenProofTools(SK_NUMBERS);
  const counts=[[13368],[17113,14006],[33372,17835,14692],[51074,34178,18611,15378],[7770,51964,35044,19387,16064]];
  assert.throws(()=>run(2,2),/Choose/);
  counts.forEach((row,i)=>row.forEach((count,l)=>{
    const {proof,steps}=run(i+1,l), q=i+1-l;
    assert.equal(steps,count);
    if(q===5) return assert.equal(proof,null);
    const {u,b,v,h,a,m,r,c,d}=proof;
    assert.deepEqual([u,b,v,h,a],[1,1,1,q,q]);
    for(let n=0,w=0;n<=8;n++,w=q*w+1) assert.equal(m*w+c,c*r**n+d*n);
  }));
}

{
  const {run}=Symbolic.primeMonomialTools(SK_NUMBERS);
  assert.throws(()=>run(0,4),/power/);
  for(const r of [2,3,4,5]) for(const y of [4,6]){
    const {d,a,b,result,steps}=run(r,y);
    assert.equal(d*a,2**r);
    assert.equal(d*b,y**r);
    assert.equal(d*result,2**(r-1)*y);
    assert.equal(result**r,a**(r-1)*b);
    assert.equal(steps,[[2099,1387],[5339,2699],[16516,5963],[57973,14895]][r-2][y===4?0:1]);
  }
}

{
  const {run}=Symbolic.primeAffineTools(SK_NUMBERS);
  assert.throws(()=>run(0,2),/exponent/);
  for(const m of [1,2,3]) for(const p of [2,3]){
    const {x,y,a,d,result,steps}=run(m,p);
    assert.equal(p*a,8*x+2**m);
    assert.equal(p*d,8*y);
    assert.equal(p*result,2*y);
    assert.equal(steps,[[1000,1130],[3994,3019],[16201,14662]][m-1][p-2]);
  }
}

{
  const {run}=Symbolic.primeBridgeTools(SK_NUMBERS);
  assert.throws(()=>run("cube",6),/listed input/);
  for(const [key,counts] of Object.entries({
    pair:[24615,3341,7079,27597,90837,82491],
    cube:[10433,2238,52902,37016,207544,268606]
  })){
    counts.forEach((expected,index)=>{
      const {n,p,a,b,result,steps}=run(key,index);
      assert.equal(p*a,key==="pair"?n*(n*n+n+1):2*n*n);
      assert.equal(p*b,key==="pair"?n*(n*n+n+3):2*n*n);
      assert.equal(result*p,key==="pair"?n:n*(n+1));
      assert.equal(steps,expected);
    });
  }
}

{
  const {run,shared}=Symbolic.transferLibraryTools(SK_NUMBERS);
  assert.throws(()=>shared(0),/Select/);
  const targets=["","RLI,RRI","LI,RRI","RRI","LI,RLI","RLI","LI",""];
  for(let i=1;i<=7;i++) assert.equal(shared(i).join(","),targets[i]);
  for(const [code,result,steps] of [["LI","l d",40],["RLI","r (l d)",73],["RRI","r (r d)",71]]){
    assert.equal(run(code).result,result);
    assert.equal(run(code).steps,steps);
  }
  for(const [code,leaves,steps,right] of [["LQII",79,71,"l d"],["QLIRLI",149,133,"r (l d)"]]){
    assert.equal(run(code).steps,steps);
    assert.equal(run(code).leaves,leaves);
    assert.equal(run(code,"left").result,"l d");
    assert.equal(run(code,"right").result,right);
  }
}

{
  const {inspect,examples}=Symbolic.necklaceRootTools(SK_NUMBERS);
  for(const [p,list] of Object.entries(examples)) for(const m of list) inspect(+p,m);
  assert.equal(inspect(5,4).count,21191125n);
  assert.equal(inspect(5,14).exponent,5);
  assert.equal(inspect(7,22).exponent,5);
  assert.throws(()=>inspect(5,1),/listed/);
}

{
  const {inspect,lengths}=Symbolic.necklaceLayerTools(SK_NUMBERS);
  lengths.forEach(([p,e],i)=>{
    for(let k=1;k<p**e;k++){
      const {t,count,depth,unit}=inspect(i,k);
      assert.equal(count,BigInt(p)**BigInt(depth)*unit);
      assert.notEqual(unit%BigInt(p),0n);
      assert.ok(k%p**t===0 && k%p**(t+1)!==0);
    }
  });
  assert.equal(inspect(0,2).count,3n);
  assert.equal(inspect(0,4).count,8n);
  assert.equal(inspect(3,5).count,2125n);
  assert.throws(()=>inspect(0,0),/both colors/);
}

{
  const {inspect,terms}=Symbolic.countingCellTools(SK_NUMBERS);
  assert.equal(terms.length,5);
  terms.slice(0,4).forEach(({samples:[x,y,z]},i)=>{
    const a=z-2*y+x, b=y-x, r=Math.max(0,Math.ceil(-b/a));
    const f=n=>x+b*n+a*n*(n-1)/2;
    for(let n=0;n<=12;n++){
      const cells=Array.from({length:r},(_,j)=>f(n+j));
      cells.push(f(n+r),b+(n+r)*a,a);
      assert.deepEqual([...inspect(i,n)],cells);
    }
  });
  const f=n=>1-n+2*n*(n-1)/2-4*n*(n-1)*(n-2)/6+8*n*(n-1)*(n-2)*(n-3)/24;
  let chain=[1,0,1,0,1,14,20,8];
  for(let n=0;n<=12;n++){
    assert.deepEqual([...inspect(4,n)],chain);
    assert.deepEqual([...inspect(4,n,true)],[f(n),f(n+1),n*(n-1)*(n-2)/6,n*(n-1)/2,n,1].map(x=>x||0));
    chain=chain.map((x,j)=>j<3?chain[j+1]:x+(chain[j+1]||0));
  }
  assert.throws(()=>inspect(0,13),/12/);
  assert.throws(()=>inspect(0,3,true),/cycle/);
}

{
  const {inspect}=Symbolic.productStrideTools(SK_NUMBERS);
  for(let m=2;m<=120;m++){
    const {rows,d,size,step,proof}=inspect(m);
    const hits=rows.some((x,i)=>i>0&&x.p-rows[i-1].p===d);
    assert.equal(size,rows.length===1?1:hits?2:3);
    assert.equal(proof.length,size);
    assert.equal(step(proof),d);
  }
  assert.equal(inspect(10).d,12);
  assert.equal(inspect(14).size,3);
  assert.equal(inspect(30).size,2);
  assert.equal(inspect(60).d,24);
  assert.throws(()=>inspect(121),/120/);
}

{
  const {inspect,terms}=Symbolic.gcdSumTools(SK_NUMBERS);
  const expected=[[1,1],[0,2,0],[1,0,1],[0,5,5,0],[1,4,4,1],[0,4,14,4,0],[1,0,20,0,1]];
  assert.equal(terms.examples.length,expected.length);
  terms.examples.forEach((ds,i)=>{
    const {counts,mass,moment}=inspect(ds);
    assert.deepEqual([...counts],expected[i]);
    assert.equal(mass,[2,2,2,10,10,22,22][i]);
    assert.equal(moment,[2,0,8,10,26,32,32][i]);
  });
  assert.throws(()=>inspect([1,6]),/divisors/);
}

{
  const {inspect,divisors}=Symbolic.multipleQuestionTools(SK_NUMBERS);
  const reports=new Map(), faces=[1,2,3,5,6,10,15,30];
  function enumerate(cards,start){
    if(cards.length){
      const key=[cards.length,...divisors.map(d=>cards.filter(c=>!(c%d)).length)].join(",");
      if(!reports.has(key)) reports.set(key,{cards,answers:new Set()});
      reports.get(key).answers.add(cards.filter(c=>c===30).length);
    }
    if(cards.length<4) for(let i=start;i<faces.length;i++) enumerate([...cards,faces[i]],i);
  }
  enumerate([],0);
  assert.equal(reports.size,493);
  for(const [key,{cards,answers}] of reports){
    const {counts,low,high}=inspect(cards);
    assert.equal([cards.length,...counts].join(","),key);
    assert.equal(low,Math.min(...answers));
    assert.equal(high,Math.max(...answers));
    assert.equal(high-low+1,answers.size);
  }
  assert.equal(inspect([6,10,30]).low,1);
  assert.equal(inspect([6,10,15]).high,0);
  for(const bad of [[],[0],[1.2],[31],[1,2,3,4,5]]) assert.throws(()=>inspect(bad));
  console.log("493 reports of multiples, both SK bounds and the four-card ambiguity");
}

{
  const tool=Symbolic.proofPairTools(SK_NUMBERS);
  const expected={
    difference:[[2,0,0],4922,3038], square:[[0,1,1,0],8502,4905],
    prime:[[2,4,0,0,0,0],12315,7550],
    missing:["xy",3478,4761], binary:["xx",1475,1785]
  };
  for(const [key,[out,steps,read]] of Object.entries(expected)){
    const {item,generate,check}=tool.lesson(key);
    const proof=generate();
    assert.equal(proof.steps,steps);
    assert.equal(proof.readSteps,read);
    assert.equal(proof.valid,Array.isArray(out));
    if(proof.valid){
      assert.deepEqual(Array.from(proof.ranks),out);
      assert.ok(check(out).accepted);
      assert.ok(!check(out.slice(1)).accepted);
      assert.ok(!check([...out,0]).accepted);
    }else{
      assert.equal(proof.word,out);
      assert.equal(proof.positive,item.plus.filter(x=>x===out).length);
      assert.equal(proof.negative,item.minus.filter(x=>x===out).length);
    }
    // Check every continuation of each valid prefix against visible labels.
    function visit(ranks,pool) {
      const complete=ranks.length===item.plus.length&&!pool.length;
      assert.equal(check(ranks).accepted,complete);
      for(let i=0;i<=pool.length;i++){
        const proposed=[...ranks,i];
        const matches=i<pool.length && pool[i]===item.plus[ranks.length];
        assert.equal(check(proposed,true).accepted,matches);
        if(matches) visit(proposed,pool.filter((_,j)=>i!==j));
      }
    }
    visit([],item.minus);
    for(const invalid of [[-1],[0.5],[17],Array(17).fill(0),null])
      assert.throws(()=>check(invalid));
  }
  assert.ok(tool.lesson("square").check([0,2,1,0]).accepted);
  assert.throws(()=>tool.lesson("not-a-case"));
}

{
  const tool=Symbolic.primeRotationTools(SK_NUMBERS);
  const totals={direct:0,short:0,fast:0};
  function list(n){
    const names=[];
    for(let p=2;p*p<=n;p++) if(n%p===0){
      names.push(p);
      while(n%p===0) n/=p;
    }
    if(n>1) names.push(n);
    return names.join(",");
  }
  for(let t=0;t<=144;t++){
    const rows=tool.inspect(t);
    assert.equal(rows.length,3);
    const a=(t*t-4)/3, b=(t**3-3*t-2)/4;
    const match=t>=7 && Number.isInteger(a) && Number.isInteger(b)
      && list(a*(a+1))===list(b*(b+1));
    for(const {key,size,steps,accepted} of rows){
      assert.equal(size,{direct:864,short:261,fast:277}[key]);
      if(t<36) totals[key]+=steps;
      if(t>=7) assert.equal(accepted,match);
    }
  }
  assert.deepEqual(totals,{direct:356718,short:74826,fast:27414});
  for(const t of [-1,1.5,145]) assert.throws(()=>tool.inspect(t));
}

{
  const tool=Symbolic.powerSupportTools(SK_NUMBERS);
  assert.equal(tool.term.replace(/[^SK]/g,"").length,961);
  for(let b=2;b<=8;b++) for(let n=1;n<=8;n++) for(let m=1;m<=8;m++){
    // Strip the left value by repeated gcds with the right. Avoid the theorem.
    function gcd(a,c){ while(c) [a,c]=[c,a%c]; return a; }
    let v=b**n-1, u=b**m-1;
    while(gcd(v,u)>1) v/=gcd(v,u);
    assert.equal(tool.inspect(b,n,m),v===1);
  }
  assert.throws(()=>tool.inspect(1,2,3));
  assert.throws(()=>tool.inspect(2,0,3));
}

{
  const tool=Symbolic.primeWitnessTools(SK_NUMBERS);
  assert.equal(tool.term.replace(/[^SK]/g,"").length,289);
  // Look for completions independently. Any non-unit reduced denominator is <=16.
  const primes=[2,3,5,7,11,13,17,19];
  for(let d=1;d<=16;d++) for(let x=1;x<=16;x++) {
    const visible=tool.inspect(d,x);
    const choices=primes.filter(p=>p*d%x===0);
    assert.equal(visible.kind,choices.length===0?"none":choices.length===1?"one":"many");
    assert.equal(visible.a*x,visible.b*d);
    if(!choices.length) assert.equal(visible.tag,undefined);
    if(choices.length===1) assert.equal(visible.b,choices[0]);
    for(const p of choices) {
      const y=p*d/x;
      assert.equal(p*visible.quotient,visible.tag==="left"?x:y);
    }
  }
  assert.throws(()=>tool.inspect(0,3));
  assert.throws(()=>tool.inspect(2,17));
}

{
  const tool=Symbolic.primeChecksumTools(SK_NUMBERS);
  for(const ex of tool.examples) {
    const supports=ex.words.map(w=>[...new Set(w)].join());
    assert.equal(supports[0],supports[1]);
    const totals=ex.words.map((w,i)=>{
      const n=BigInt(ex.names[i]);
      assert.equal(w.reduce((x,p)=>x*BigInt(p),1n),n*(n+1n));
      for(const order of [w,[...w].reverse()]) {
        let r=0;
        for(let j=0;j<=order.length;j++) {
          assert.equal(tool.inspect(order.slice(0,j)),r);
          if(j<order.length) r=(r+(order[j]==="2"?2:order[j]==="11"?0:1))%4;
        }
      }
      return tool.inspect(w);
    });
    assert.equal(totals[0]===totals[1],ex.title==="Counterexample");
  }
}

{
  const tool=Symbolic.primeMemoryTools(SK_NUMBERS);
  function check(word) {
    const r=tool.inspect(word);
    assert.equal(r.k,word.reduce((x,p)=>x*BigInt(p),1n));
    const bits=tool.probes.map(p=>{
      const e=word.filter(q=>q===p).length;
      return p===2?e>0:e%2===1;
    });
    assert.equal(r.bits.join(),bits.join());
    assert.equal(r.answer,tool.probes[bits.indexOf(false)]);
  }
  for(let mask=0;mask<32;mask++) {
    const word=tool.probes.filter((_,i)=>mask>>i&1);
    check(word);
    for(const p of tool.inputs) check([...word,p]);
  }
  for(const p of tool.inputs) check(Array(12).fill(p));
  assert.throws(()=>tool.inspect([0]));
  assert.throws(()=>tool.inspect(Array(13).fill(3)));
  console.log("32 SK prime states, 192 transitions, six long products");
}

{
  const tool=Symbolic.primeBranchTools(SK_NUMBERS);
  for(const bad of [0,1,2.5,1797559,NaN]) assert.throws(()=>tool.inspect(bad));
  for(let k=2;k<=120;k++) {
    const x=(1n<<BigInt(k))-2n, y=x<<BigInt(k);
    const val=(n,p)=>{
      let e=0;
      while(n%p===0n) { e++; n/=p; }
      return e;
    };
    const r=tool.inspect(k);
    for(const {p,e,change} of r.rows) {
      const q=BigInt(p);
      assert.equal(val(BigInt(k),q),e);
      assert.equal(val(y*(y+1n),q)-val(x*(x+1n),q),change);
    }
    assert.equal(r.answer,r.rows.find(r=>r.change%2)?.p);
  }
  for(const [k,p] of [[2,3],[3,2],[6,7],[42,127],[5334,337],[229362,337],
                      [608622,127],[1000000,3],[1797558,undefined]])
    assert.equal(tool.inspect(k).answer,p);
  console.log("Five SK parity probes, direct products and the first blind index");
}

{
  const tool=Symbolic.primeQuestionTools(SK_NUMBERS);
  let checks=0;
  for(const [i,{support,cases,modes}] of tool.examples.entries()) {
    for(const [mode,{depth}] of modes.entries()) {
      let deepest=0;
      for(const n of cases) {
        let r=tool.inspect(i,mode,[]);
        const answers=[];
        const asked=new Set();
        while(r.next) {
          assert.ok(support.includes(r.next) && !asked.has(r.next));
          asked.add(r.next);
          let x=n*(n+1), e=0;
          while(x%r.next===0) { e++; x/=r.next; }
          assert.ok(e>0);
          answers.push(Boolean(e%2));
          const before=r.remaining.length;
          r=tool.inspect(i,mode,answers);
          assert.ok(r.remaining.length<before && r.remaining.includes(n));
        }
        const prime=n>1 && Array.from({length:Math.floor(Math.sqrt(n))-1},(_,j)=>j+2).every(d=>n%d);
        assert.equal(r.answer,mode?(prime?"Prime":"Not prime"):String(n));
        assert.throws(()=>tool.inspect(i,mode,answers.concat(true)));
        deepest=Math.max(deepest,asked.size);
        checks++;
      }
      assert.equal(deepest,depth);
    }
  }
  assert.equal(checks,36);
  console.log(checks+" adaptive SK question paths");
}

{
  const tool=Symbolic.primeStreamTools(SK_NUMBERS);
  for(const n of tool.examples) {
    const r=tool.run(n);
    const q=n>1 && Array.from({length:n-2},(_,i)=>i+2).every(d=>n%d);
    assert.equal(r.prime,q);
    assert.equal(r.recover(),n);
    assert.equal(r.c*r.p,r.product);
    assert.ok(Number.isInteger(Math.sqrt(n*(n+1)/r.product)));
    assert.equal(r.prime,(r.p===3 && r.c===2) || Number.isInteger(Math.sqrt((r.p+1)/r.c)));
    let x=n*(n+1);
    for(const [p,label] of r.report) {
      let k=0;
      while(x%p===0) { x/=p; k++; }
      assert.ok(k>0);
      assert.equal(label,k%2?1:2);
    }
    assert.equal(x,1);
  }
  assert.throws(()=>tool.run(0));
  console.log(tool.examples.length+" three-state prime decisions and full restorations");
}

{
  const tool=Symbolic.primeColorTools(SK_NUMBERS);
  const seen=new Set();
  const prime=n=>n>1 && Array.from({length:Math.floor(Math.sqrt(n))},(_,i)=>i+1)
    .every(d=>d===1 || n%d!==0);
  const base=tool.run(tool.initial);
  assert.equal(base.prime.n,109);
  assert.equal(base.composite.n,1089);
  for(let m=0;m<512;m++) {
    const bits=tool.keys.map((_,i)=>(m>>i)&1);
    const r=tool.run(bits);
    assert.ok(prime(r.prime.n) && !prime(r.composite.n) && r.composite.n>1);
    for(const v of [r.prime,r.composite])
      assert.equal(v.factors.reduce((a,[p,e])=>a*p**e,1),v.n*(v.n+1));
    assert.deepEqual(r.prime.word,r.composite.word);
    seen.add(r.row);
  }
  assert.equal(seen.size,12);
  assert.throws(()=>tool.run([]));
  console.log("512 independent settings, all 12 prime/composite witnesses");
}

{
  const tool=Symbolic.towerHintTools(SK_NUMBERS);
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  for(const a of tool.heights) for(const b of tool.heights) {
    const row=tool.run(a,b);
    const v=a+b+1;
    assert.equal(row.output,a+b);
    assert.equal(row.hint,Array.from({length:v},(_,i)=>i+1).filter(x=>gcd(x,v)===1).length);
    assert.equal(row.bound,32);
    assert.equal(row.t,4);
  }
  assert.throws(()=>tool.run(3,4));
  console.log("16 tower sums with equal totient hints and full re-encoding");
}

{
  const compare=Symbolic.identityWordTools(SK_NUMBERS);
  const results=[true,false,false,true,false];
  for(const [id,row] of SK_NUMBERS.identityWords.entries()) {
    const r=compare(id,row.left,row.right);
    assert.equal(r.forced,results[id]);
    for(const law of row.laws) assert(compare(id,law,"").forced);
    let words=[""];
    for(let n=1;n<=4;n++){
      words=words.flatMap(s=>row.alphabet.map(a=>s+a));
      for(const w of words) {
        const {left}=compare(id,w,"");
        // Independent right-to-left deletion order.
        let want="";
        for(const k of [...w].reverse()) {
          want=k+want;
          const match=row.erase.find(a=>want.startsWith(a));
          if(match) want=want.slice(match.length);
        }
        assert.equal(left.value,want);
      }
    }
  }
  assert(!compare(3,"BA","").forced);
  assert(compare(2,"ADBCCD","CD").forced);
  assert.throws(()=>compare(0,"S",""));
  assert.throws(()=>compare(0,"AAAAAAAAA",""));
}

{
  const model=Symbolic.eraserSpaceTools(SK_NUMBERS);
  const task=[0,1,...Array(5).fill(1),...Array(5).fill(0),2,3,4,5,6];
  const goals=[[1,0],[1,0,3,2],task,task];
  const halves=[[3,2],[2,3,1,0],
    [1,0,...Array(5).fill(0),2,3,4,5,6,7,8,9,10,11],
    [0,1,1,1,2,3,1,...Array(5).fill(0),4,5,12,13,17]];
  for(const [id,goal] of goals.entries()) {
    const m=model(id), names=[...m.inputs,...m.extra];
    assert.equal(m.inputs.length,goal.length);
    assert.equal(m.extra.length,[2,0,0,1][id]);
    assert.equal(m.copies.length,[4,4,12,10][id]);
    goal.forEach((end,i)=>{
      const r=m.run(i), y=names[halves[id][i]];
      assert.deepEqual(Array.from(r.path),[names[i],y+"′",names[end]]);
      assert.equal(r.middle,y);
    });
    assert.throws(()=>m.run(goal.length));
  }
  assert.throws(()=>model(4));
}

{
  const scan=Symbolic.primeRunTools(SK_NUMBERS);
  for(const [a,b] of [[24,27],[140,147],[2184,2197],[3740,3757]]) {
    for(const mode of ["auto","forward","backward"]) {
      const {rows,raw,picks}=scan(a,b,mode);
      const pass=back=>{
        const used=[];
        for(const r of back?[...rows].reverse():rows) {
          const p=r.find(x=>!used.includes(x));
          if(p===undefined) return undefined;
          used.push(p);
        }
        return back?used.reverse():used;
      };
      const expected=mode==="backward"?pass(true):pass(false) || (mode==="auto"?pass(true):undefined);
      assert.deepEqual(picks && Array.from(picks),expected);
      if(picks) picks.forEach((p,i)=>assert.equal((a+i)%p,0));
      if(a===2184) assert.deepEqual(Array.from(raw),mode==="forward"?[]:[2,1,2,4]);
      if(a===3740) assert.equal(raw.length===0,mode==="backward");
      if(a===24) assert.deepEqual(Array.from(picks),[2,5,13,3]);
    }
  }
  console.log("12 prime runs match the full scans in both directions and with fallback");
}

{
  const {layer,compare,last} = Symbolic.factorialFiberTools(SK_NUMBERS);
  for(const a of layer) for(const b of layer) {
    const {t} = compare(a,b);
    let first=0;
    for(let j=1;j<=8;j++) if ((120%(a*j)===0)!==(120%(b*j)===0)) {first=j;break;}
    assert.equal(t,first);
  }
  for(let m=3;m<=33;m++) {
    let total=1n, bound=1n;
    for(let j=2;j<=m;j++) total*=BigInt(j);
    for(let p=2;p<=m;p++) {
      let prime=true;
      for(let d=2;d*d<=p;d++) if(p%d===0) prime=false;
      if(prime) for(let q=BigInt(p);total%q===0n && q%BigInt(m)!==0n;q*=BigInt(p))
        if(q>bound) bound=q;
    }
    assert.equal(last(m).value,bound);
  }
  console.log("64 pairs with first index 5, 31 last multipliers");
}

{
  const {options,filter,left} = Symbolic.pascalCoverTools(SK_NUMBERS);
  const row = [1n];
  for (let i=1n;i<=33n;i++) row.push(row.at(-1)*(67n-i)/i);
  const ps = [2,3,5,11,13];
  for (const [j,p] of ps.entries())
    assert.deepEqual(Array.from(options[j]),row.map((v,i)=>i).filter(i=>i && row[i]%BigInt(p)));
  for (const i of options[1]) for (const j of options[3]) {
    const cols = [2,i,j];
    assert.deepEqual(Array.from(left(cols)),ps.filter(p=>cols.every(k=>row[k]%BigInt(p)===0n)));
  }
  assert.deepEqual(Array.from(filter(),t=>Array.from(t)),[[27,11]]);
  console.log("165 Pascal tests, 15 trials and one SK witness");
}

{
  const {advance} = Symbolic.coinGapTools(SK_NUMBERS);
  const bags = Array.from({length:241},()=>[]);
  for (let c=0;c<=12;c++) for (let b=0;20*c+9*b<=240;b++)
    for (let a=0;20*c+9*b+6*a<=240;a++) bags[20*c+9*b+6*a].push([a,b,c]);
  const size = ([a,b,c])=>a+b+c;
  for (const group of bags) for (const x of group) {
    const y = advance(x);
    const target = Math.min(...group.map(size).filter(n=>n>size(x)));
    if (target===Infinity) assert.equal(y,null);
    else {
      assert.equal(size(y),target);
      assert.ok(group.some(t=>t.every((v,i)=>v===y[i])));
    }
  }
  console.log(bags.flat().length,"coin bags through total 240");
}

{
  const {inspect} = Symbolic.coinPairTools(SK_NUMBERS);
  function firsts(b) {
    // The longest direct witness reaches 12,028 even though the first is earlier.
    const counts = Array(12029).fill(0), seen = new Map();
    counts[0]=1;
    for (let coin=1;coin<counts.length;coin*=b)
      for (let n=counts.length-1;n>=coin;n--)
        for (let k=1;k<=b && k*coin<=n;k++) counts[n]+=counts[n-k*coin];
    for (let t=1;t<counts.length;t++) {
      const key = counts[t-1]+","+counts[t];
      if (!seen.has(key)) seen.set(key,t);
    }
    return {counts,seen};
  }
  const two=firsts(2), three=firsts(3);
  for (let a=1;a<=8;a++) for (let b=1;b<=8;b++) {
    const {w,t,trace,direct,binary}=inspect(a,b);
    assert.equal(t,three.seen.get([a,b].join(",")));
    assert.equal(binary,two.seen.get([a,b].join(","))??null);
    const pos=parseInt(direct,3);
    assert.deepEqual(three.counts.slice(pos-1,pos+1),[a,b]);
    for (let i=0;i<w.length;i++) {
      const n=parseInt(w.slice(0,i+1),3);
      assert.deepEqual([...trace[i]],three.counts.slice(n-1,n+1));
    }
  }
  console.log("64 exact coin pairs and first occurrences in bases two and three");
}

{
  const {inspect} = Symbolic.distinctProductTools(SK_NUMBERS);
  // Keep the top two scores with repetitions and a third to catch runner-up ties.
  const table = Array.from({length:501},()=>[]);
  table[0] = [1n];
  for (let j=1;j<=500;j++) for (let n=500;n>=j;n--) {
    const added = table[n-j].map(x=>x*BigInt(j));
    table[n] = table[n].concat(added).sort((a,b)=>a>b?-1:a<b?1:0).slice(0,4);
  }
  for (let n=1;n<=500;n++) {
    const {parts,score,candidates} = inspect(n);
    assert.equal(score,table[n][0]);
    assert.ok(candidates.length<=6);
    for (const row of [{parts,score},...candidates]) {
      assert.equal(row.parts.reduce((a,b)=>a+b,0),n);
      assert.equal(new Set(row.parts).size,row.parts.length);
      assert.equal(row.parts.reduce((p,x)=>p*BigInt(x),1n),row.score);
    }
    assert.equal(candidates[0]?.score,table[n][1]);
    assert.equal(candidates.filter(c=>c.score===table[n][1]).length,
                 table[n].filter(s=>s===table[n][1]).length);
  }
  console.log("500 maximum products and all runner-up scores and ties");
}

{
  const {inspect} = Symbolic.decimalTailTools(SK_NUMBERS);
  let f = 1n;
  for (let n=0;n<=250;n++) {
    if (n) f *= BigInt(n);
    assert.equal(inspect(n).last,Number(f.toString().replace(/0+$/,"").slice(-1)));
  }
  for (let k=0;k<=7;k++) for (let s=0;s<2**k;s++) {
    const [a,b] = [141,891].map(x=>inspect(x*10**k+s*5**k).last);
    assert.equal(a===b,k<=6);
  }
  assert.equal(inspect(1410000000).last,6);
  assert.equal(inspect(8910000000).last,2);
  console.log("251 decimal factorial digits and 255 compressed suffix pairs");
}

{
  const {words,inspect} = Symbolic.factorialUnitTools(SK_NUMBERS);
  assert.equal(words.length,16);
  assert.equal(Math.max(...words.map(w=>w.length)),3);
  for (const w of words) assert.equal(inspect(w).short,w);
  for (let n=0;n<125;n++) for (const prefix of ["","1"]) {
    const w = n.toString(5), k = parseInt(prefix+w,5);
    let unit = 1;
    for (let i=1;i<=k;i++) {
      let j = i;
      while (j%5===0) j /= 5;
      unit = unit*j%5;
    }
    const {start,once,compressed,four} = inspect(w,prefix);
    assert.deepEqual([...once],[unit,k%2 ? 5-unit : unit]);
    assert.deepEqual(once,compressed);
    assert.deepEqual(four,start);
  }
  const long = inspect("314204".repeat(4),"1");
  assert.equal(long.short,"");
  assert.deepEqual(long.once,long.start);
  assert.throws(()=>inspect("5"));
  console.log("16 factorial digit actions, 250 prefix readings and a repeated block");
}

{
  const {samples,inspect} = Symbolic.hookLayerTools(SK_NUMBERS);
  assert.equal(samples.length,7);
  for (let i=0;i<samples.length;i++) for (const p of [2,3,5]) {
    const {rows,size,count,levels,exponent} = inspect(i,p);
    const hooks = rows.flatMap((r,j)=>Array.from({length:r},(_,k)=>
      r-k+rows.slice(j+1).filter(w=>w>k).length));
    assert.equal(size,hooks.length);
    assert.equal(hooks.reduce((f,h,j)=>f*(j+1),1),count*hooks.reduce((a,b)=>a*b,1));
    for (const {d,hits} of levels) assert.equal(hits,hooks.filter(h=>h%d===0).length);
    assert.ok(count%p**exponent===0 && count%p**(exponent+1)!==0);
  }
}

{
  const {samples,inspect} = Symbolic.shuffleTools(SK_NUMBERS);
  // Compare against a letter-by-letter recurrence with no factorization.
  const cache = new Map();
  function best(x,y) {
    if (!x || !y) return [x+y,1];
    const key = x+"|"+y;
    if (!cache.has(key)) {
      const [a,m] = best(x.slice(1),y), [b,n] = best(x,y.slice(1));
      const left = x[0]+a, right = y[0]+b;
      cache.set(key,left===right ? [left,m+n] : left>right ? [left,m] : [right,n]);
    }
    return cache.get(key);
  }
  assert.equal(samples.length,10);
  for (let i=0;i<samples.length;i++) {
    const {w,l,rows,answer} = inspect(i);
    assert.equal(answer,[0,1,0,1,2,3,4,5,6,7][i]);
    for (const {r,top,count} of rows) {
      assert.deepEqual([top.join(""),count],best(w,l.repeat(r)));
      assert.equal(count%2,1-((answer&r) ? 1 : 0));
    }
  }
}

{
  const {inspect} = Symbolic.lyndonTools(SK_NUMBERS);
  const blocks = ["K","S","KK","KS","SK","SS"];
  function push(u,rest) {
    const stack = [...rest];
    while (stack.length && u<stack[0]) u += stack.shift();
    return [u,...stack];
  }
  for (const u of blocks) for (const v of blocks) {
    const w = u+v;
    const pieces = Array.from(w).reduceRight((r,a)=>push(a,r),[]);
    for (const mode of ["empty","split","raw"]) {
      const {canonical,unrestricted,factors,initial,separate,fused} = inspect(u,v,mode);
      assert.equal(canonical,u<v);
      assert.equal(unrestricted,w<v);
      const r = mode==="raw" ? [w] : mode==="split" ? pieces : [];
      assert.deepEqual(Array.from(factors),pieces);
      assert.deepEqual(Array.from(initial),r);
      assert.deepEqual(Array.from(separate),push(u,push(v,r)));
      assert.deepEqual(Array.from(fused),push(w,r));
      if (u<v && mode!=="raw") assert.equal(separate.join(),fused.join());
      if (mode==="empty") assert.equal(separate.join()===fused.join(),u<v);
      if (mode==="raw") assert.equal(separate.join()===fused.join(),w<v);
    }
  }
}

{
  const {inspect} = Symbolic.cyclicBoxTools(SK_NUMBERS);
  for (const mixed of [true,false]) {
    const {left,right,box,periods} = inspect(mixed);
    assert.equal(box.length,12);
    assert.deepEqual(Array.from(periods),mixed ? [] : [24,48]);
    const seen = new Set();
    for (const a of [0,8,16,18,26,34]) for (const b of box) {
      const n = (a+b)%72;
      assert.equal(left[n],a);
      assert.equal(right[n],b);
      seen.add(n);
    }
    assert.equal(seen.size,72);
    assert.equal(left[3],mixed ? 8 : 26);
  }
}

{
  const {count,inspect} = Symbolic.twoReadingTools(SK_NUMBERS);
  const inputs = new Set(), pairs = new Set(), ends = new Set();
  assert.equal(count,20);
  for (let i=0;i<count;i++) {
    const {boxes,path,u,v,end} = inspect(i,11);
    inputs.add(path.join());
    pairs.add([u,v].join());
    ends.add(end);
    const sums = new Map();
    for (const a of boxes[0]) for (const b of boxes[1]) sums.set(a+b,a);
    assert.equal(sums.size,24);
    assert.equal(sums.get(7),u);
    assert.equal(sums.get(15),v);
    assert.equal(sums.get(23),end);
    for (let x=0;x<24;x++) assert.equal(inspect(i,x).predicted,sums.get(x));
  }
  assert.equal(inputs.size,20);
  assert.equal(pairs.size,20);
  assert.equal(ends.size,16);
  console.log("All 20 projection rules recovered from two readings on 24 totals");
}

{
  const {deck,values,inspect} = Symbolic.divisorGeneratorTools(SK_NUMBERS);
  const gcd = (x,y)=>y ? gcd(y,x%y) : x;
  assert.deepEqual(Array.from(values),Array.from({length:360},(_,i)=>i+1).filter(x=>360%x===0));
  for (const extra of [0,...values.filter(d=>!deck.includes(d))]) {
    const {hand,rows} = inspect(extra);
    const seen = new Set(hand);
    for (const x of seen) for (const y of seen) {
      seen.add(gcd(x,y));
      seen.add(x*y/gcd(x,y));
    }
    assert.equal(seen.size,[9,45].includes(extra) ? 24 : 22);
    for (const {x,result,parts} of rows) {
      const multiples = Array.from(seen).filter(y=>y%x===0);
      assert.equal(result,multiples.reduce(gcd));
      assert.equal(result===x,seen.has(x));
      for (const block of parts) assert.equal(block.result,block.cards.reduce(gcd));
      assert.equal(parts.reduce((a,b)=>a*b.result/gcd(a,b.result),1),result);
    }
  }
  console.log("21 divisor decks, every least reachable multiple and gcd witness");
}

{
  const run = Symbolic.signedPowerTools(SK_NUMBERS), best = new Map();
  function visit(k,value,row) {
    if (k === 0) {
      let a = best.get(value);
      if (!a || row.length < a[0].length) best.set(value,a=[]);
      if (!a.length || row.length === a[0].length) a.push(row);
      return;
    }
    visit(k>>1,value,row);
    visit(k>>1,value+k,[...row,k]);
    visit(k>>1,value-k,[...row,-k]);
  }
  visit(256,0,[]);
  for (let n=0;n<256;n++) {
    const {sums,count,cost,sign,halvings} = run(n), rows = best.get(n);
    assert.equal(sign,halvings%2 ? "yes" : "no");
    if (n === 11 || n === 27) assert.equal(halvings,n === 11 ? 5 : 4);
    assert.deepEqual(Array.from(sums,String).sort(),rows.map(String).sort());
    assert.equal(count,rows.length);
    assert.equal(cost,rows[0].length);
  }
  // For an odd target, can the last k instructions settle whether
  // both signs occur? Examine all three possible incoming comparisons.
  for (let k=2;k<=6;k++) {
    const mixed=[];
    for (let r=1;r<2**k;r+=2) {
      const modes = new Set();
      for (let prefix=0;prefix<4;prefix++) {
        const sums = run(prefix*2**k+r).sums;
        const units = new Set(sums.map(row=>row.at(-1)));
        assert.ok(units.has(r%4 === 1 ? 1 : -1));
        modes.add(units.size);
      }
      if (modes.size === 2) mixed.push(r);
    }
    const alternating = [0,1].map(start=>{
      let m=0;
      for (let i=0;i<k-1;i++) m=2*m+((start+i)%2);
      return 2*m+1;
    });
    assert.deepEqual(mixed,alternating);
  }
  for (const [n,w,c] of [[179,5,8],[717,6,13],[2867,7,21]]) {
    const {sums,count,cost} = run(n);
    assert.equal(count,c);
    assert.equal(cost,w);
    assert.equal(new Set(sums.map(String)).size,c);
  }
}

{
  const rows=Symbolic.cubeProductTools(SK_NUMBERS);
  const flags=(n,m)=>Array.from({length:n},(_,i)=>!!(m & (1<<i)));
  const toMask=xs=>xs.reduce((s,x,i)=>s+(x?1<<i:0),0);
  assert.deepEqual(Array.from(rows,r=>r.total),[8,10,11,1,2,4,4,20]);
  for (const row of rows) {
    const valid=new Set();
    for (let mask=0;mask<2**row.values.length;mask++) {
      const take=flags(row.values.length,mask);
      const p=row.values.reduce((x,y,i)=>take[i]?x*y:x,1);
      assert(Number.isSafeInteger(p));
      const cube=Math.round(Math.cbrt(p))**3===p;
      assert.equal(row.count(take),Number(cube));
      if (cube) valid.add(mask);
    }
    assert.equal(valid.size,row.total);
    if (row.blocks===null) {
      assert.throws(()=>row.generate([]));
      assert(4*valid.size>=5*row.low);
    } else {
      const generated=new Set();
      for (let mask=0;mask<2**row.blocks.length;mask++) {
        const bits=flags(row.blocks.length,mask);
        const found=toMask(row.generate(bits));
        assert.equal(found,row.blocks.reduce((x,b,i)=>bits[i]?x|b:x,0));
        generated.add(found);
      }
      assert.deepEqual(generated,valid);
    }
  }
  console.log("Eight cube counts, all subsets and all minimum-case switches");
}

{
  const {solve,examples}=Symbolic.halvesTools(SK_NUMBERS);
  assert.equal(examples.length,6);
  for (const {n} of examples) {
    const {t,m,halves,splits}=solve(n);
    const ds=[];
    for (let i=1;i*i<=n;i++) if (!(n%i)) {
      ds.push(i);
      if (i*i!==n) ds.push(n/i);
    }
    assert.equal(ds.reduce((a,b)=>a+b,0),2*n+t);
    const ways=Array(t+1).fill(0);
    ways[0]=1;
    for (const d of ds) if (d!==n)
      for (let i=t;i>=d;i--) ways[i]+=ways[i-d];
    assert.equal(splits,ways[t] ? null : ways[t/2]);
    const sides=new Set();
    for (const {omit,r} of halves) {
      if (r>m) { assert.equal(omit.length,0); continue; }
      const side=new Set([n,...omit]);
      assert.equal(side.size,1+omit.length);
      assert(omit.every(v=>ds.includes(v)));
      assert.equal(ds.reduce((v,d)=>v+(side.has(d)?d:-d),0),0);
      sides.add(omit.join(","));
    }
    assert.equal(sides.size,ways[t/2]);
    if (!ways[t]) assert(splits===0 || splits===halves.length);
    else assert(n===3496 && sides.size===4 && halves.length===5);
  }
  assert.throws(()=>solve(1));
  console.log("Verified six divisor examples and the gap precondition");
}

{
  const {solve,examples}=Symbolic.weirdTools(SK_NUMBERS);
  assert.equal(examples.length,9);
  for (const {n} of examples) {
    const {m,excess,tries,first,endToEnd}=solve(n);
    const proper=[];
    for (let i=1;i*i<=n;i++) if (!(n%i)) {
      proper.push(i);
      if (i!==1 && i*i!==n) proper.push(n/i);
    }
    assert.equal(proper.reduce((x,y)=>x+y,0),n+excess);
    let bits=1n;
    for (const d of proper) if (d<=excess) bits |= bits<<BigInt(d);
    assert.equal(first>=0,Boolean((bits>>BigInt(excess))&1n));
    for (const {r,omit} of tries) {
      if (r>m) assert.equal(omit.length,0);
      else {
        assert.equal(new Set(omit).size,omit.length);
        assert(omit.every(x=>proper.includes(x)));
        assert.equal(omit.reduce((x,y)=>x+y,0),excess);
      }
    }
    assert.equal(endToEnd,n<=836);
  }
  assert.equal(solve(7144).first,1);
  assert.equal(solve(70).first,-1);
  assert.throws(()=>solve(1));
  console.log("Nine divisor-sum decisions and all displayed omitted subsets");
}

{
  const run=Symbolic.suffixTools(SK_NUMBERS);
  for (const [n,size,least,worst] of [
    [7,7,"1001",6], [64,7,"1000000",3], [12,5,"11100",3],
    [28,9,"100100",6], [384,10,"1110000000",4]
  ]) {
    const {words,tests,full,best,members,multiple}=run(n);
    assert.equal(words.length,size);
    assert.equal(multiple,least);
    for (const {suffix,mask} of tests) {
      words.forEach((prefix,i)=>{
        assert.equal(Boolean(mask & (1<<i)),BigInt(prefix+suffix)%BigInt(n)===0n);
      });
    }
    function walk(pool) {
      const p=best(pool);
      if (!p.depth) {
        assert.equal(members(pool).length,1);
        return 0;
      }
      assert.equal(p.yes|p.no,pool);
      assert.equal(p.yes & p.no,0);
      assert.equal(p.yes,tests.find(t=>t.suffix===p.suffix).mask & pool);
      assert.equal(p.depth,1+Math.max(walk(p.yes),walk(p.no)));
      return p.depth;
    }
    assert.equal(walk(full),worst);
  }
  assert.throws(()=>run(0));
  console.log("Suffix probes and all paths through five optimal decision trees");
}

{
  const test=Symbolic.repunitTools(SK_NUMBERS);
  for (const [c,entry,period] of [[5,0,2],[10,3,1],[90,3,10]]) {
    const row=test(c);
    assert.equal(row.entry,entry);
    assert.equal(row.period,period);
    assert.equal(row.other,1+c+c*c);
    assert.equal(row.right,row.other%(c-2));
    for (let k=0;k<=13;k++) {
      assert.equal(row.values[k],2**k-1);
      assert.equal(row.residues[k],(2**k-1)%(c-2));
      if (k>=4) assert.equal(row.values[k]===row.other,
        (c===5 && k===5) || (c===90 && k===13));
    }
  }
  assert.throws(()=>test(2));
  console.log("Repunits, residues and first returns for all three base pairs");
}

{
  const visit=Symbolic.amicableTools(SK_NUMBERS);
  function sum(n) {
    let s=0;
    for (let d=1;d<n;d++) if (n%d===0) s+=d;
    return s;
  }
  for (let n=0;n<=300;n++) {
    const [a,b]=visit(n);
    assert.equal(a,sum(n));
    assert.equal(b,sum(sum(n)));
  }
  assert.throws(()=>visit(301));
  console.log("Proper-divisor sums and unbroken two-step SK runs from 0 to 300");
}

{
  const split=Symbolic.oppositeTools(SK_NUMBERS);
  const gcd=(a,b)=>b ? gcd(b,a%b) : a;
  let checks=0;
  for (let a=3;a<=30;a++) for (let n=1;n<=64;n++) {
    if (gcd(a,n)!==1) continue;
    let found=false;
    for (let x=1;x<=2*n/a;x++)
      if (a*x>n && n*x%(a*x-n)===0) found=true;
    for (const full of a<=16 && n<=16 ? [false,true] : [false]) {
      const {ds,limit,pair}=split(a,n,full);
      assert.ok(ds.length<=limit+1 && ds.every(d=>n%d===0));
      assert.equal(new Set(ds.map(d=>d%a)).size,ds.length);
      assert.equal(pair.length,found ? 2 : 0);
      if (found) {
        const [x,y]=pair;
        assert.ok(x>0 && y>0 && a*x*y===n*(x+y));
      }
      checks++;
    }
  }
  assert.equal(checks,1222);
  assert.throws(()=>split(6,12));
  assert.throws(()=>split(15,32,true));
  console.log("Opposite divisor residues, decisions and denominators on 1222 SK inputs");
}

{
  const programs=Symbolic.lateLabelTools(SK_NUMBERS);
  const primes=[2,3,5,7], cards=[1,2,3,4,5,6,7,8];
  const selectors=[new Set(),new Set()], tables=[new Map(),new Map()], costs=new Set();
  for (const a of cards) for (const b of cards) {
    const prices=[];
    for (const x of cards) {
      const inputs=[a,b,x];
      let best=Infinity, first;
      for (const i of primes) for (const j of primes) for (const k of primes) {
        if (new Set([i,j,k]).size!==3) continue;
        const d=(a%i ? i : 1)*(b%j ? j : 1)*(x%k ? k : 1);
        if (d<best) {best=d; first=[d,i,j,k];}
      }
      prices.push(best);
      [programs.fixed, programs.delayed].forEach((run,id)=>{
        const {state,size,report}=run(a,b,x);
        assert.equal(size,id ? 27 : 29);
        assert.equal(report[0],best);
        const labels=report.slice(1);
        assert.equal(labels.length,3);
        assert.equal(new Set(labels).size,3);
        assert.ok(labels.every((p,i)=>primes.includes(p) && inputs[i]*best%p===0));
        if (!id) assert.equal(String(report),String(first));
        selectors[id].add(state);
        const key=state+"-"+x;
        if (tables[id].has(key)) assert.equal(tables[id].get(key),String(report));
        tables[id].set(key,String(report));
      });
    }
    costs.add(String(prices));
  }
  assert.equal(costs.size,14);
  assert.equal(selectors[0].size,29);
  assert.equal(selectors[1].size,27);
  assert.equal(programs.delayed(3,3,2).state,programs.delayed(1,3,2).state);
  assert.notEqual(programs.fixed(3,3,2).state,programs.fixed(1,3,2).state);
  console.log("Both late-label programs on 512 triples, yielding 29 and 27 states");
}

{
  const inspect = Symbolic.ratioTools(SK_NUMBERS);
  const kept = new Set();
  for (let n=1;n<=900;n++) {
    let blocked=false;
    for (let r=2;r*r<=n;r++)
      if (kept.has(n/r) && kept.has(n/(r*r))) blocked=true;
    if (!blocked) kept.add(n);
    if (n>128 && ![288,800,900].includes(n)) continue;
    const {keep,a,r,b,count,strict,earlier,factors} = inspect(n);
    assert.equal(strict,earlier.filter(([u,v])=>v%u===0).length);
    assert.equal(keep,Number(!blocked));
    assert.equal(r===1,!!keep);
    assert.equal(a*r,b);
    assert.equal(b*r,n);
    assert.ok(kept.has(a) && kept.has(b));
    const counts=[1,1,2,1,1,3,2,2,3,1];
    assert.equal(count,factors.reduce((s,[p,e])=>s*counts[e],1));
    for (const [u,v] of earlier) assert.ok(u<v && v<n && v*v===u*n && kept.has(u) && kept.has(v));
  }
  for (const [n,pairs] of [[32,[[2,8],[8,16]]],[36,[[1,6],[16,24]]],
      [288,[[2,24],[8,48],[162,216]]],[800,[[2,40],[8,80]]],
      [900,[[1,30],[16,120],[81,270],[625,750]]]]) {
    assert.equal(JSON.stringify(inspect(n).earlier),JSON.stringify(pairs));
  }
  console.log("Greedy progression witnesses, integer ratios and unoriented counts for 131 targets");
}

{
  const inspect = Symbolic.complexityTools(SK_NUMBERS);
  let checks = 0;
  for (const n of [11,33]) {
    const values = n===11 ? [40,42,74] : [240,252,258,444,514,1026];
    for (const mode of ["one","two","cost"]) {
      const rows = inspect(n,mode);
      assert.equal(rows.length,values.length);
      rows.forEach(({coefficients,formula,fromTriple,result},i)=>{
        assert.equal(result,mode==="one" ? n : mode==="two" ? values[i] : n===11 ? 8 : 11);
        assert.equal(formula.split("x").length-1,n===11 ? 8 : 11);
        assert.equal(fromTriple,n===33 && [240,252,444].includes(values[i]));
        assert.equal(coefficients.reduce((s,a)=>s+a,0),n);
        assert.equal(coefficients.reduce((s,a,j)=>s+a*2**(j+1),0),values[i]);
        checks++;
      });
    }
  }
  console.log("Optimal formulas, counts and changed leaves:",checks);
}

{
  const solve = Symbolic.productSumTools(SK_NUMBERS);
  let checked = 0;
  for (let r=0;r<=10;r++) {
    const {p,k,shown,min,smaller} = solve(r);
    assert.equal(p,36*2**r);
    assert.equal(k,p-10-r);
    assert.equal(min,r ? p : 32);
    if (!r) assert.deepEqual(Array.from(smaller),[2,2,2,4]);
    else assert.equal(smaller,null);
    // Independently enumerate all multiplicative partitions at the displayed value.
    const expected = [];
    function visit(q,low,d,xs) {
      if (q===1 && d===0) expected.push(xs.join(","));
      for (let x=low;x<=d+1 && x<=q;x++) if (q%x===0)
        visit(q/x,x,d-x+1,[...xs,x]);
    }
    visit(p,2,p-k,[]);
    assert.deepEqual(Array.from(shown,o=>o.xs.join(",")).sort(),expected.sort());
    for (const {xs,ones} of shown) {
      assert.equal(xs.length+ones,k);
      assert.equal(xs.reduce((a,b)=>a+b,ones),p);
      assert.equal(xs.reduce((a,b)=>a*b,1),p);
      checked++;
    }
  }
  console.log("Product-sum witnesses across 11 levels:",checked);
}

{
  const inspect = Symbolic.primeMultiplierTools(SK_NUMBERS);
  const domain = [1,2,3,4,5,6,7,8,10,14,15,21,30,35,42,70,105,210];
  function brute(cards, i=0, ps=[2,3,5,7]) {
    if (!ps.length) return 1;
    return Math.min(...ps.map(p=>(cards[i]%p ? p : 1)*
      brute(cards,i+1,ps.filter(q=>q!==p))));
  }
  const samples = [[2,4,8,15],[2,4,8,35],[15,5,6,7],[1,1,1,1],[210,210,210,210]];
  for (const a of domain) for (const b of domain) samples.push([2,4,a,b]);
  for (const cards of samples) {
    const {assigned,price,cuts} = inspect(cards);
    assert.equal(price,brute(cards));
    assert.equal(assigned.length,4);
    assert.equal(new Set(assigned).size,4);
    assigned.forEach((p,j)=>assert.equal(cards[j]*price%p,0));
    cuts.forEach(({p,ids,need,possible},i)=>{
      assert.equal(need,cuts.length-i);
      assert.equal(ids.length-possible.length,need);
      for (const q of [2,3,5,7])
        assert.equal(possible.includes(q),q<p || ids.some(j=>cards[j]%q===0));
    });
  }
  assert.deepEqual(Array.from(inspect(samples[0]).assigned),[2,3,7,5]);
  console.log("Prime multipliers, witnesses and lower bounds:",samples.length);
}

{
  const solve = Symbolic.sharedPickTools(SK_NUMBERS);
  let checks = 0;
  for (const [i,{n,prefixes}] of SK_NUMBERS.sharedPicks.entries()) {
    const seen = new Set();
    for (let x=0;x<3*n;x++) {
      const {ids,rows} = solve(i,x);
      assert.equal(rows.length,2);
      assert.equal(ids.length,n);
      assert.equal(new Set(ids).size,n);
      assert.equal(ids.at(-1),2*n-1);
      const h=n/2, k=(n-x%n)%n;
      for (const j of [0,1]) {
        const start=prefixes[j];
        assert.equal(ids.slice(0,-1).filter(p=>start[p-1]===j*h+1).length,(k+j*h)%n);
        const original=[...start,x];
        assert.equal(ids.reduce((s,p)=>s+original[p-1],0),rows[j].mean*n);
      }
      assert.equal(ids.join(),solve(i,x+n).ids.join());
      seen.add([...ids].sort((a,b)=>a-b).join());
      checks++;
    }
    assert.equal(seen.size,n);
  }
  assert.equal(solve(0,2).ids.join(),"1,4,5,7");
  assert.equal(solve(0,2).rows.map(r=>r.mean).join(),"1,2");
  console.log(checks,"late inputs checked against both rows of each shared selector");
}

{
  const {lines,points,kept,matches,run}=Symbolic.lineSumTools(SK_NUMBERS);
  const sum=xs=>xs.reduce((a,b)=>a+b,0);
  const survey=xs=>Array.from(lines,row=>sum(row.map(i=>xs[i])));
  let count=0;
  for (let m=2;m<=6;m++) {
    // Audit the host's match generator once per report against every layout.
    // Independently check that the selected seven mixed readings are injective.
    const id=xs=>xs.reduce((n,x)=>n*m+x,0);
    const groups=new Map(), seen=new Set();
    for (let k=0;k<m**7;k++) {
      const xs=[];
      let u=k;
      for (let j=0;j<7;j++) { xs.unshift(u%m); u=Math.floor(u/m); }
      const ys=survey(xs).map(x=>x%m), key=id(ys);
      const code=id([...points.map(i=>xs[i]),...kept.map(i=>ys[i])]);
      assert.ok(!seen.has(code));
      seen.add(code);
      if (!groups.has(key)) {
        const options=matches(xs,m).map(id);
        const predicted=new Set(options);
        assert.equal(predicted.size,options.length);
        groups.set(key,predicted);
      }
      assert.ok(groups.get(key).delete(k));
    }
    for (const remaining of groups.values()) assert.equal(remaining.size,0);

    const seed=[1,0,0,0,0,0,0];
    const alternatives=matches(seed,m);
    assert.equal(alternatives.length,[8,3,8,1,24][m-2]);
    assert.equal(new Set(alternatives.map(xs=>xs.join())).size,alternatives.length);
    const mixed=new Set();
    for (const xs of alternatives) {
      const got=run(Array.from(xs),m);
      assert.deepEqual(Array.from(got.reduced),survey(seed).map(x=>x%m));
      assert.deepEqual(Array.from(got.decoded),Array.from(xs));
      mixed.add(got.mixed.join());
      count++;
    }
    assert.equal(mixed.size,alternatives.length);
    for (const xs of [Array(7).fill(0),Array(7).fill(m-1),[2,1,0,2,1,2,1].map(x=>x%m)]) {
      const got=run(xs,m), sums=survey(xs);
      assert.deepEqual(Array.from(got.sums),sums);
      assert.deepEqual(Array.from(got.twice),xs.map(x=>sum(xs)+2*x));
      assert.deepEqual(Array.from(got.original),xs);
      assert.deepEqual(Array.from(got.reduced),sums.map(x=>x%m));
      assert.deepEqual(Array.from(got.mixed),[...points.map(i=>xs[i]),...kept.map(i=>sums[i]%m)]);
      assert.deepEqual(Array.from(got.decoded),xs);
      count++;
    }
  }
  assert.throws(()=>run([0],2),/residues/);
  console.log(count,"stone layouts, exact and mixed line readings");
}

{
  const {rows,pair,meet}=Symbolic.cyclicPlaneTools(SK_NUMBERS);
  let pairs=0, nests=0;
  for (const row of rows) {
    const {v,marks}=row;
    const labels=Array.from({length:v},(_,i)=>i);
    const common=(x,y)=>labels.filter(i=>marks.includes((i+x)%v) && marks.includes((i+y)%v));
    for (const x of labels) for (const y of labels) {
      const got=Array.from(pair(row,x,y));
      assert.deepEqual(got,common(x,y));
      assert.equal(got.length,x===y ? marks.length : 1);
      pairs++;
    }
    for (const [x,y,z] of [[2,5,6],[0,1,3],[v-1,0,1],[0,v-1,v-2]]) {
      const {left,right,points}=meet(row,x,y,z);
      assert.deepEqual(Array.from(left),common(x,y));
      assert.deepEqual(Array.from(right),common(x,z));
      assert.deepEqual(Array.from(points),common(left[0],right[0]));
      assert.ok(points.includes(x));
      assert.equal(points.length,left[0]===right[0] ? marks.length : 1);
      nests++;
    }
    assert.throws(()=>meet(row,0,0,1),/distinct/);
    assert.throws(()=>pair(row,1,v),/label/);
  }
  assert.equal(pairs,218);
  console.log(pairs,"point or line pairs and",nests,"nested intersections");
}

{
  const {rows,options,run}=Symbolic.heronGridTools(SK_NUMBERS);
  function points(r) {
    const out=[];
    for (let x=-Math.floor(Math.sqrt(r)); x*x<=r; x++) {
      const y=Math.sqrt(r-x*x);
      if (Number.isInteger(y)) {
        out.push([x,y]);
        if (y!==0) out.push([x,-y]);
      }
    }
    return out;
  }
  function key([a,b],[c,d]) {
    while (!(a>0 && b>=0)) [a,b,c,d]=[-b,a,-d,c];
    return [a,b,c,d].join();
  }
  let placements=0, missing=0;
  for (const row of rows) for (const g of row.scales) {
    const [a,b,c]=row.squares.map(r=>r*g);
    const expected=new Set();
    for (const [x,y] of points(a)) for (const [p,q] of points(b))
      if (x*q>p*y && (x-p)**2+(y-q)**2===c) expected.add(key([x,y],[p,q]));
    const ws=options(row,g);
    const seen=[];
    for (let i=0;i<ws.length;i++) {
      const {u,v,squares,dot,twice}=run(row,g,i);
      seen.push(key(u,v));
      assert.deepEqual(Array.from(squares),[a,b,c]);
      // Include positive zero so perpendicular products cannot sum to JS -0.
      assert.equal(dot,0+u[0]*v[0]+u[1]*v[1]);
      assert.equal(twice,u[0]*v[1]-u[1]*v[0]);
      assert.equal(twice**2,a*b-dot**2);
      placements++;
    }
    if (!ws.length) {
      assert.throws(()=>run(row,g,0));
      missing++;
    }
    assert.deepEqual(seen.sort(),[...expected].sort());
  }
  console.log(placements+" oriented grid placements and "+missing+" obstructions");
}

{
  const {limit,layer,neighbors,path,forecast,cycle} = Symbolic.trianglePathTools(SK_NUMBERS);
  function triples(n) {
    const answer = [];
    for (let a=1;a<=n;a++) for (let b=a;b<=n;b++) {
      const c=n-a-b;
      if (b<=c && a+b>c) answer.push([a,b,c]);
    }
    return answer;
  }
  const key = rows=>Array.from(rows,t=>t.join(",")).sort();
  let paths=0, phases=0;
  for (let n=0;n<=limit;n++) {
    assert.deepEqual(key(layer(n)),key(triples(n)));
    for (const row of layer(n)) {
      const {q,d,index,rows} = path(row);
      assert.equal(q%2,1);
      assert.equal(rows.length,2*d+1);
      assert.equal(rows[index].join(),row.join());
      assert.equal(rows[0][1],rows[0][2]);
      assert.equal(rows.at(-1)[0],rows.at(-1)[1]);
      rows.forEach(([a,b,c],j)=>{
        assert.ok(0<a && a<=b && b<=c && a+b>c && a+b+c===n+j-index);
      });
      paths++;
    }
    if (n>=4 && n%2===0) {
      const {lines,ends,starts}=neighbors(n);
      assert.deepEqual(key([...ends,...lines.map(r=>r[0])]),key(triples(n-1)));
      assert.deepEqual(key([...starts,...lines.map(r=>r[2])]),key(triples(n+1)));
    }
  }
  for (let m=2;m<=8;m++) {
    const xs=cycle(m), p=12*m;
    const windows=new Set();
    for (let n=0;n<p;n++) {
      const w=xs.slice(n,n+8);
      windows.add(w.join());
      assert.equal(xs[n],triples(n).length%m);
      assert.equal(forecast(m,w),triples(n+8).length%m);
      phases++;
    }
    assert.equal(windows.size,p);
    assert.equal(xs.slice(p-5,p+4).join(),"0,0,0,0,0,0,0,0,1");
  }
  assert.throws(()=>forecast(2,[0,0,0,0,0,0,0]));
  console.log(paths+" triangle positions and "+phases+" residue windows");
}

{
  const {rows,read,report} = Symbolic.inverseTotientTools(SK_NUMBERS);
  const gcd = (x,y)=>y ? gcd(y,x%y) : x;
  const phi = x=>Array.from({length:x},(_,i)=>gcd(i+1,x)===1).filter(Boolean).length;
  const full = Array.from({length:2*24*24},(_,i)=>i+1).map(x=>[x,phi(x)]);
  let requests = 0;
  for (const row of rows) {
    for (let mask=0;mask<2**row.ps.length;mask++) {
      const allowed = new Set(row.ps.filter((_,i)=>mask>>i & 1));
      const expected = full.filter(([x,y])=>y===row.t && row.ps.every(p=>allowed.has(p) || x%p!==0));
      assert.deepEqual(Array.from(read(row,allowed).values), expected.map(([x])=>x));
      requests++;
    }
    for (const d of row.ds) {
      const result = read(row,new Set(row.ps),d);
      assert.deepEqual(Array.from(result.values),full.filter(([,y])=>y===d).map(([x])=>x));
    }
  }
  for (let b=1;b<=5;b++) for (let a=0;a<=58;a++) {
    const {target,divisor,first,answers,factors,available} = report(b,a);
    assert.equal(first,[null,undefined,12,46,40,58][b]);
    assert.deepEqual(Array.from(available),[[],[],[12,44],[46],[40,56],[58]][b]);
    if (b===1 || b===5) {
      assert.ok(divisor>1 && BigInt(divisor)<target+1n);
      assert.equal((target+1n)%BigInt(divisor),0n);
    }
    assert.equal(answers.length,a===first ? 2 : a>first ? 1 : 0);
    for (const answer of answers) {
      let x = answer, value = 1n;
      for (const q of factors) {
        assert.equal(x%q,0n);
        x/=q;
        value*=q-1n;
      }
      assert.equal(x & (x-1n),0n);
      assert.equal(value*(x===1n ? 1n : x/2n),target);
    }
  }
  console.log(requests+" inverse totient requests and 295 large targets");
}

{
  const {rows,nextRound,run,selection,counts} = Symbolic.primitiveMoveTools(SK_NUMBERS);
  for (let n=1n;n<=1000n;n++) {
    let p = 1n, d = 1, total = n;
    const size = n+n;
    while (3n*p<=n) { p*=3n; d++; }
    if (3n*p<=size && n<2n*p) d--;
    for (let k=3n;k<=size;k*=3n) total-=(size/k+1n)/2n;
    assert.equal(counts(n).rounds,d);
    assert.equal(counts(n).moves,total);
  }
  assert.equal(counts(10n**12n).rounds,26);
  assert.equal(counts(10n**12n).moves,500000000002n);
  let states = 0, requests = 0;
  for (const row of rows) {
    const {tasks,depth,n} = row, all = new Set(tasks), found = new Set();
    let current = new Set();
    for (let i=0;i<=depth;i++) {
      assert.deepEqual([...run(row,i,all)],[...current]);
      assert.equal(current.size===tasks.length,i===depth);
      current = nextRound(row,current,all);
    }
    for (let i=0;i<2**tasks.length;i++) {
      const wanted = new Set(tasks.filter((x,j)=>i & (1<<j)));
      const expected = Array.from({length:n},(_,i)=>n+1+i);
      let possible = true;
      for (const x of wanted) {
        const j = expected.indexOf(2*x);
        if (j<0) { possible=false; break; }
        expected[j]=x;
      }
      const valid = possible && expected.every((x,j)=>expected.every((y,k)=>j===k || y%x!==0));
      const end = run(row,depth,wanted);
      requests++;
      assert.ok([...end].every(x=>wanted.has(x)));
      assert.equal(end.size===wanted.size,valid);
      if (!valid) continue;
      const cards = Array.from(selection(row,end));
      assert.ok(cards.every((x,j)=>x% (2*j+1)===0));
      cards.sort((a,b)=>a-b);
      assert.deepEqual(cards,expected.sort((a,b)=>a-b));
      found.add(cards.join(","));
      // Compare a single SK round with literal one-card legality.
      const ready = nextRound(row,end,all);
      for (const x of tasks) if (!end.has(x)) {
        const others = cards.filter(y=>y!==2*x);
        assert.equal(ready.has(x),others.length<n && others.every(y=>x%y!==0 && y%x!==0));
      }
      states++;
    }
    assert.equal(found.size,row.ways);
  }
  console.log(requests+" SK requests and "+states+" maximum primitive sets");
}

{
  const {rows,accepts,generate,finish} = Symbolic.squareSubsetTools(SK_NUMBERS);
  const flags = (mask,n)=>Array.from({length:n},(_,i)=>Boolean(mask & (1<<i)));
  let checks = 0, generated = 0;
  for (const row of rows) for (const mode of row.ways) {
    const n = row.values.length;
    const target = new Set();
    for (let i=0;i<2**n;i++) {
      const take = flags(i,n);
      const value = row.values.reduce((s,v,j)=>take[j] ? s*v : s,1);
      const ok = Number.isInteger(Math.sqrt(value)) && (!mode.nonempty || i!==0);
      if (ok) target.add(i);
      for (const plan of mode.options) {
        assert.equal(accepts(plan,take),ok);
        let state = 0;
        for (const [j,index] of plan.seq.entries()) {
          if (state>=0) state = plan.graph[j][state][Number(take[index])];
        }
        assert.equal(state>=0,ok);
        for (let cut=0;cut<=n;cut++) {
          const tails = finish(plan,take,cut);
          const prefix = plan.seq.slice(0,cut).filter(j=>take[j]);
          const legal = Array.from(tails,tail=>[...prefix,...tail].reduce((s,j)=>s+(1<<j),0));
          assert.equal(legal.includes(i),ok);
          for (const m of legal) {
            const candidate = row.values.reduce((s,v,j)=>m & (1<<j) ? s*v : s,1);
            assert.ok(Number.isInteger(Math.sqrt(candidate)) && (m!==0 || !mode.nonempty));
          }
        }
        checks++;
      }
    }
    const seen = new Set();
    for (let i=0;i<2**row.moves.length;i++) {
      const {take,accepted,root} = generate(row,flags(i,row.moves.length),!mode.nonempty);
      const mask = take.reduce((s,v,j)=>s+(v ? 2**j : 0),0);
      assert.equal(root**2,row.values.reduce((s,v,j)=>take[j] ? s*v : s,1));
      assert.equal(accepted,target.has(mask));
      if (accepted) seen.add(mask);
      generated++;
    }
    assert.deepEqual(seen,target);
  }
  console.log(checks,"SK square-subset tests and",generated,"generated selections");
}

{
  const {graph,join,factors,allowed,report} = Symbolic.smoothPairTools(SK_NUMBERS);
  const rows = [1,2,3,4,5,8,9,15,24,80];
  assert.deepEqual([...graph.keys()].sort((a,b)=>a-b),rows);
  for (const {a,b,proof,parents} of graph.values()) {
    const m = Math.sqrt(b);
    assert.deepEqual(Array.from(parents),Number.isInteger(m) ? [m-1,m] : []);
    const exps = factors(a);
    for (let i=0;i<2;i++)
      assert.equal([2,3,5].reduce((n,p,j)=>n*p**exps[j][i],1),a+i);
    for (const q of graph.values()) assert.equal(Boolean(join(proof,q.proof)),b===q.a);
  }
  for (let mask=0;mask<8;mask++) {
    const primes = [2,3,5].filter((p,i)=>mask & (1<<i));
    const ok = a=>{
      let n = a*(a+1);
      for (const p of primes) while (n%p===0) n/=p;
      return n===1;
    };
    assert.deepEqual(Array.from(report(primes),r=>r.a),rows.filter(ok));
    for (const a of rows) assert.equal(allowed(a,primes),ok(a));
  }
  console.log("100 smooth-pair joins, both factorizations and 8 SK reports");
}

{
  const {run} = Symbolic.fullMultipleTools(SK_NUMBERS);
  let cases = 0;
  for (let k=2;k<=5;k++) for (const z of [k+2,2*k+1,2*k+2]) {
    const {first,last,early,left,right,choices} = run(k,z);
    function allowed(...xs) {
      return Array.from({length:5*k+3},(_,e)=>e).filter(e=>xs.every(x=>e===x || e-x>=k));
    }
    const ab = allowed(k,k+1)[0], bc = allowed(k+1,z)[0];
    const hits = allowed(k,k+1,z);
    assert.equal(first[0],ab);
    assert.equal(last[0],bc);
    assert.deepEqual(Array.from(early),[allowed(ab,z)[0],allowed(k,bc)[0]]);
    assert.deepEqual(left,right);
    assert.deepEqual(Array.from(left),[hits[0],hits[1]===hits[0]+1 ? hits[0] : hits[1]]);
    assert.deepEqual(Array.from(choices),hits.filter(e=>!hits.some(d=>e-d>=k)));
    cases++;
  }
  console.log(cases,"internal common multiple examples with both bracketings");
}

{
  const {run,direct} = Symbolic.fullProductTools(SK_NUMBERS);
  let count = 0;
  for (let k=2;k<=5;k++) for (let i=0;i<k;i++) for (let j=0;j<k;j++) {
    const {shared,keys,answer} = run(k,i,j);
    assert.equal(keys.length,[0,0,1,3,5,9][k]);
    keys.forEach((s,t)=>assert.equal(shared[t],s.includes(i) && s.includes(j) ? 2 : 1));
    const r = (i+j)%k;
    assert.deepEqual(Array.from(answer),Array.from({length:k},(_,s)=>
      s===0 ? 2**(Math.floor((2*k+i+j)/k)-Number(r!==0)) : s===r ? 2 : 1));
    count++;
  }
  assert.deepEqual(Array.from(direct(3,2,1,6)),[24,3]);
  console.log(count,"k-full products plus a direct square-cube multiplication");
}

{
  const {times,parts} = Symbolic.triangularPairTools(SK_NUMBERS);
  const inputs = [[0,0],[1,0],[1,1],[2,0],[2,1],[3,0],[2,2],[3,1]];
  const tri = i=>i*(i+1)/2;
  for (const p of inputs) for (const q of inputs) {
    assert.deepEqual(Array.from(parts(p)),p.map(tri));
    const [a,b] = p, m = tri(a)+tri(b), n = tri(q[0])+tri(q[1]);
    const splits = new Set();
    for (const flip of [false,true]) {
      const [c,d] = flip ? [...q].reverse() : q;
      const [x,y,u,v] = [a+b+1,a-b,c+d+1,c-d];
      let r = x*u-y*v, s = x*v+y*u;
      for (let k=0; k<3 && r<=Math.abs(s); k++) [r,s]=[-s,r];
      const expected = [(r+s-1)/2,(r-s-1)/2];
      const result = times(p,q,flip);
      assert.deepEqual(Array.from(result.indices),expected);
      assert.deepEqual(Array.from(result.parts),expected.map(tri));
      assert.equal(result.total,m+n+4*m*n);
      splits.add(expected.sort((i,j)=>i-j).join(","));
    }
    assert.equal(splits.size,a===b || q[0]===q[1] ? 1 : 2);
  }
  console.log("128 triangular products with both orders checked by SK");
}


{
  const forest = Symbolic.forestInverseTools(SK_NUMBERS);
  for (let d=1; d<=6; d++) {
    const {forward,separate,grouped,first,second,stages} = forest(d);
    assert.deepEqual(Array.from(forward),[1,d,3*d+d*(d-1)/2]);
    assert.equal(first,d);
    assert.equal(second,d*(5-d)/2);
    assert.deepEqual(Array.from(stages),d===6 ? [5,1] : [d]);
    for (const results of [separate,grouped]) {
      assert.deepEqual(Array.from(results,([a,b])=>a-b),[1,0,0]);
    }
    assert.equal(separate[2][0],d*(d+2));
    assert.equal(grouped[2][0],d===6 ? 38 : forward[2]);
  }
  console.log("Six depths of the ternary tree operator with both SK inverses");
}

{
  const {test,direct} = Symbolic.productWindowTools(SK_NUMBERS);
  const counts = [1,1,3,12,55,273];
  for (const n of [6,12,18,24,30,60]) {
    let a = 0n;
    for (let r=1; r<=6; r++) {
      const {prefix,w,m,center,residues,possible} = test(n,r);
      a = (BigInt(n)+a**3n)%m;
      assert.deepEqual(Array.from(prefix),counts.slice(0,r));
      assert.equal(w%m,a);
      assert.equal((center-1n)*center*(center+1n)%m,BigInt(n));
      assert.deepEqual(Array.from(residues),[0,0,1,4,0]);
      assert.equal(possible,n!==12 && n!==18);
      if (r<=2 && n<=12) assert.equal(BigInt(direct(n,r)),w);
    }
  }
  console.log("36 triple products, six SK coefficients and four direct SK readings");
}

{
  const {split,total} = Symbolic.distinctSquareTools(SK_NUMBERS);
  let reach = new Set([0]), checks = 0;
  for (let k=0; k<=12; k++) {
    if (k) reach = new Set([...reach, ...Array.from(reach,x=>x+k*k)]);
    assert.equal(total(k),Math.max(...reach));
    for (let x=0; x<=total(k); x++) {
      const {roots,d} = split(k,x);
      assert.equal(x+d,total(k));
      assert.equal(roots !== null,reach.has(x));
      if (roots) {
        assert.equal(new Set(roots).size,roots.length);
        assert.ok(roots.every(r=>r>=1 && r<=k));
        assert.equal(roots.reduce((s,r)=>s+r*r,0),x);
      }
      checks++;
    }
  }
  assert.deepEqual(Array.from(split(8,97).labels),["Twin","Twin"]);
  assert.deepEqual(Array.from(split(9,97).roots),[9,4]);
  assert.deepEqual(Array.from(split(9,128).labels),["Gap","Plain"]);
  assert.throws(()=>split(8,205),/target/);
  console.log("Distinct square splits",checks);
}

{
  const boxes = Symbolic.sumBoxTools(SK_NUMBERS);
  function factorizations(n) {
    if (n === 1) return [[]];
    const result = [];
    for (let d=2; d<=n; d++) {
      if (n % d === 0) for (const tail of factorizations(n/d)) result.push([d,...tail]);
    }
    return result;
  }
  function actions(row,n) {
    const [a,b] = boxes.make(row).boxes;
    const left = [], right = [];
    assert.equal(a.length*b.length,n);
    for (const i of a) for (const j of b) {
      assert.ok(i+j<n && left[i+j] === undefined);
      left[i+j] = i;
      right[i+j] = j;
    }
    return [left,right];
  }
  let comparisons = 0;
  for (const n of [6,12,20,24]) {
    const paths = factorizations(n);
    assert.deepEqual(Array.from(boxes.paths(n),p=>Array.from(p)),paths);
    const inputs = Array.from({length:n},(_,i) => i);
    const splits = paths.map(row=>actions(row,n));
    for (let i=0; i<paths.length; i++) for (let j=i; j<paths.length; j++) {
      const model = boxes.compare(n,paths[i],paths[j]);
      const [a,b] = splits[i], [c,d] = splits[j];
      const pairs = [[a,c],[a,d],[b,c],[b,d]];
      const first = pairs.map(([p,q])=>inputs.find(x=>p[q[x]] !== q[p[x]]) ?? n);
      assert.deepEqual(Array.from(model.first),first);
      assert.ok([0,1,4].includes(first.filter(x=>x===n).length));
      for (const x of new Set([0,n-1,...first.filter(x=>x<n)])) {
        const {parts,orders} = model.at(x);
        assert.deepEqual(Array.from(parts),[a[x],b[x],c[x],d[x]]);
        assert.deepEqual(Array.from(orders,t=>Array.from(t)),pairs.map(([p,q])=>[p[q[x]],q[p[x]]]));
      }
      comparisons++;
    }
  }
  console.log(comparisons,"pairs of box rules with SK commutation witnesses");
}

{
  const pairs = Symbolic.pairSumTools(SK_NUMBERS);
  const expected = [
    [[0,5,6,7,9,10,11,16],[1,4,5,6,10,11,12,15],[2,3,4,7,9,12,13,14]],
    [[0,3,4,5,6,7,8,11],[1,2,3,5,6,8,9,10]],
    [[0,1,2,3,4,5,6,7]]
  ];
  assert.equal(pairs.examples.length,expected.length);
  expected.forEach((answers,index) => {
    const {rows,sums,gaps} = pairs.inspect(index);
    assert.deepEqual(Array.from(gaps),[[1,3,5],[1,2,3],[1,1,2]][index]);
    assert.deepEqual(Array.from(rows,row => Array.from(row)),answers);
    assert.deepEqual([sums[13],...sums.slice(0,4)],Array.from(pairs.examples[index]));
    for (const row of answers) {
      const direct = row.flatMap((x,i) => row.slice(i+1).map(y => x+y));
      assert.deepEqual(Array.from(sums),direct.sort((a,b) => a-b));
    }
  });
}

{
  const entry = Symbolic.fibonacciEntryTools(SK_NUMBERS);
  const expected = {6:[4],8:[7],10:[11],12:[6,9,16],15:[10,61]};
  for (const [n,items] of [[6,[4,2,3,8]],[8,[7,3,5,21]],[10,[11,5,6,55]],[12,[6,4,9,11,16]],[15,[10,2,5,61]]]) {
    for (const m of items) {
      let a=0, b=1, rank=0;
      for (let i=1; i<=n; i++) {
        [a,b]=[b,a+b];
        if (a % m === 0 && !rank) rank=i;
      }
      const result = entry.inspect(n,m);
      assert.equal(entry.fibonacci(n),a);
      assert.equal(result.rank,a % m === 0 ? rank : 0);
      assert.equal(result.first,rank === n);
      assert.deepEqual(Array.from(result.basis),expected[n]);
      assert.deepEqual(Array.from(result.indices),{6:[3,2],8:[4],10:[5,2],12:[6,4],15:[5,3]}[n]);
    }
  }
  let hits=0;
  for (let mask=0; mask<128; mask++) {
    const selection = entry.labels.filter((_,i) => mask & (1 << i));
    const product = selection.reduce((v,[p]) => v * BigInt(p),1n);
    let a=0n, b=1n, rank=0;
    do {
      [a,b]=[b,(a+b)%product];
      rank++;
    } while (a % product !== 0n && rank <= 105);
    const ok = entry.together(selection.map(([,d]) => d));
    assert.equal(ok,rank === 105);
    if (ok) hits++;
  }
  assert.equal(hits,109);
  console.log("21 Fibonacci entry examples and all 128 products at index 105");
}

const gapReader = Symbolic.coprimeGapTools(SK_NUMBERS);
for (const [m,q,width,copies,left,right] of [[6,5,6,2,1,7],[70,3,10,2,1,11],[70,11,8,6,141,149]]) {
  const result = gapReader.inspect(m,q,m === 70 ? SK_NUMBERS.coprimeGapsBase70 : undefined);
  assert.deepEqual({...result},{width,copies,left,right});
}

let count = 0, steps = 0;
for (const data of Object.values(SK_DATA)) {
  const n = data.elements?.length ?? data.models?.[0].elements.length ?? data.n ** 2;
  for (let j = 0; j < (data.models?.length ?? 1); j++) {
    for (let i = 0; i < data.action.length; i++) {
      const inputs = data.arity === 1 ? [i] : [Math.floor(i / n), i % n];
      const run = Symbolic.calculate(data, j, inputs);
      steps += run.rules.length;
      count++;
    }
  }
}
console.log(count, "operator examples,", steps, "steps");

let examples = 0;
const {limit, cases} = SK_NUMBERS;
for (const [key, [value, length]] of Object.entries(cases)) {
  const [mode, m, n] = key.split("-");
  const run = Symbolic.arithmetic(SK_NUMBERS, mode, +m, +n);
  const expected = {read: +m, next: +m + 1, add: +m + +n, multiply: +m * +n,
                    zero: +(+m === 0), pred: Math.max(+m - 1, 0),
                    subtract: Math.max(+m - +n, 0), via: +(+m <= +n), leq: +(+m <= +n)}[mode];
  assert.equal(value, expected, key);
  assert.equal(run.rules.length, length, key);
  assert.equal(run.path.at(-1).split("f").length - 1, expected, key);
  examples++;
}
assert.equal(examples, 4 * (limit + 1) + 5 * (limit + 1) ** 2);
console.log(examples, "natural number examples");

let choices = 0;
for (let m = 0; m <= limit; m++) {
  for (let n = 0; n <= limit; n++) {
    for (const mode of ["order", "equal", "pick", "min", "max"]) {
      const short = Symbolic.choose(SK_NUMBERS, "V6", mode, m, n);
      const fast = Symbolic.choose(SK_NUMBERS, "V7", mode, m, n);
      assert.equal(short.answer, fast.answer);
      assert.equal(short.rules.length - fast.rules.length, m <= n ? 3 : 0);
      assert.equal(short.path.at(-1), fast.path.at(-1));
      choices += 2;
    }
  }
}
console.log(choices, "three-way comparisons and choices");

let flips = 0;
for (const mode of ["odd", "even"]) {
  let expected = +(mode === "even");
  for (let n = 0; n <= SK_NUMBERS.parity.limit; n++) {
    const short = Symbolic.parity(SK_NUMBERS, "V6", mode, n);
    const fast = Symbolic.parity(SK_NUMBERS, "V7", mode, n);
    assert.equal(short.answer, expected);
    assert.equal(short.path.at(-1), fast.path.at(-1));
    assert.equal(short.rules.length - fast.rules.length, 3 * n);
    expected = 1 - expected;
    flips += 2;
  }
}
console.log(flips, "parity calculations");

let orders = 0;
for (const mode of ["odd", "even"]) {
  for (let n = 0; n <= SK_NUMBERS.parity.limit; n++) {
    const outer = Symbolic.flip(SK_NUMBERS, "outer", mode, n);
    const inner = Symbolic.flip(SK_NUMBERS, "inner", mode, n);
    assert.equal(outer.path[0], inner.path[0]);
    assert.equal(outer.path.at(-1), inner.path.at(-1));
    assert.equal(inner.rules.length, SK_NUMBERS.parity[mode][n].V7);
    for (const [name, run] of Object.entries({outer, inner})) {
      const peak = Math.max(...run.path.map(t => t.match(/[SKfx]/g).length));
      assert.equal(peak, SK_NUMBERS.flip[mode][n][name].peak);
      orders++;
    }
  }
}
console.log(orders, "flip traces including peak sizes");

let divisions = 0;
for (let m = 1; m <= SK_NUMBERS.remainder.divisors; m++) {
  for (let n = 0; n <= SK_NUMBERS.remainder.limit; n++) {
    const run = Symbolic.remainder(SK_NUMBERS, n, m);
    assert.equal(run.closed.match(/[SK]/g).length, 97);
    assert.equal(run.answer, n % m);
    assert.equal(run.rules.length, 20*m + 14*n + 8*(n % m) + (n ? 7 : 13));
    assert.equal(run.path.at(-1).split("f").length - 1, n % m);
    run.history.forEach((r, j) => assert.equal(r, j % m));
    divisions++;
  }
}
console.log(divisions, "remainders and state cycles");

let pairs = 0;
for (let m = 1; m <= SK_NUMBERS.remainder.divisors; m++) {
  for (let n = 0; n <= SK_NUMBERS.remainder.limit; n++) {
    const q = Math.floor(n / m), r = n % m;
    const head = 20*m + 14*n + 8*q + 2*r + (n ? 20 : 26);
    const expected = [[q, r], [q], [r]];
    for (let mode = 0; mode < 3; mode++) {
      const run = Symbolic.division(SK_NUMBERS, n, m, mode);
      assert.deepEqual(Array.from(run.values), expected[mode]);
      assert.equal(run.closed.match(/[SK]/g).length, 144);
      assert.equal(run.rules.length, head + [q+r+6, q+3, r+6][mode]);
      assert.equal(run.line(run.rules.length).startsWith("h "), mode === 0);
      pairs++;
    }
  }
}
console.log(pairs, "joint and individual division results");

let divisibility = 0;
const bound = SK_NUMBERS.divisibility.limit;
for (let n = 0; n <= bound; n++) {
  for (let index = 0; index <= bound+1; index++) {
    const m = index > bound ? null : index;
    const direct = Symbolic.divides(SK_NUMBERS, n, m, 0);
    assert.equal(direct.result, (m ? n % m === 0 : n === 0) ? "a" : "b");
    assert.equal(direct.closed.match(/[SK]/g).length, 90);
    divisibility++;
    if (m) {
      const via = Symbolic.divides(SK_NUMBERS, n, m, 1);
      assert.equal(direct.result, via.result);
      divisibility++;
    } else if (m === 0) {
      assert.equal(direct.costs[1], null);
    } else {
      const blocks = Symbolic.divides(SK_NUMBERS, n, null, 1);
      assert.equal(direct.result, blocks.result);
      assert.equal(direct.rules.length, n ? n*n+30*n+14 : 4);
      const depth = n ? n+1 : 0;
      const base = n ? 26*n+12 : 4;
      for (const [run, gaps] of [[direct, SK_NUMBERS.blocks.u], [blocks, SK_NUMBERS.blocks.v]]) {
        assert.equal(run.rules.length, base + gaps.slice(0, depth).reduce((a, b) => a+b, 0));
      }
      assert.equal(blocks.rules.length < direct.rules.length, n >= 9);
      divisibility++;
    }
  }
}
console.log(divisibility, "divisibility traces including endless inputs");

const visibleLayers = line => line.match(/^(?:f \()*(?:f )?/)[0].split("f").length-1;
for (const [index, row] of SK_NUMBERS.sixes.entries()) {
  const read = Symbolic.six(SK_NUMBERS, index, 0);
  assert.equal(read.term.match(/[SK]/g).length, 25);
  let at = 0;
  for (const [i, gap] of row.gaps.entries()) {
    at += gap;
    assert.equal(visibleLayers(read.line(at-1)), i);
    assert.equal(visibleLayers(read.line(at)), i+1);
  }
  assert.equal(at, read.rules.length);
  for (let n = 1; n <= 5; n++) {
    const run = Symbolic.six(SK_NUMBERS, index, n);
    assert.equal(run.rules.length, 21*n+7+row.gaps.slice(0, n+1).reduce((a, b) => a+b, 0));
  }
}
console.log("12 traces for two representations of six");

for (const [index, row] of SK_NUMBERS.fives.entries()) {
  const {A, N, numeral} = Symbolic.numbers(SK_NUMBERS);
  const one = numeral(1), plusThree = [A, numeral(3)];
  const term = index ? [plusThree, [N, one]] : [N, [plusThree, one]];
  for (let task = 0; task <= 2; task++) {
    const run = Symbolic.five(SK_NUMBERS, index, task), b = task+1;
    assert.equal(run.term, Symbolic.write(term));
    assert.equal(run.answer, [5, 32, 243][task]);
    const exponent = row.gaps.reduce((s, c, i) => s+c*b**i, 0);
    assert.equal(run.rules.length, exponent + (task ? (5*b-3)*(b**5-1)/(b-1) : 0));
    if (!task) {
      let at = 0;
      for (const [i, gap] of row.gaps.entries()) {
        at += gap;
        assert.equal(visibleLayers(run.line(at-1)), i);
        assert.equal(visibleLayers(run.line(at)), i+1);
      }
    }
  }
}
console.log("6 traces for two representations of five");

for (const [index, row] of SK_NUMBERS.nested.entries()) {
  const {I, B, A, N, numeral} = Symbolic.numbers(SK_NUMBERS);
  const one = [I, [I, [I, [I, I]]]];
  const term = index ? [[A, I], [N, [numeral(2), I]]] : [N, [[B, I], [N, one]]];
  const copies = [[1, 1, 1], [1, 2, 4], [1, 3, 9], [1, 17, 85]];
  for (const [task, weights] of copies.entries()) {
    const run = Symbolic.nested(SK_NUMBERS, index, task);
    assert.equal(run.term, Symbolic.write(term));
    assert.equal(run.answer, [3, 8, 27, 256][task]);
    const spent = row.gaps.reduce((s, c, i) => s+c*weights[i], 0);
    assert.equal(run.rules.length, spent + [0, 49, 156, 2808][task]);
    assert.equal(visibleLayers(run.line(run.rules.length)), run.answer);
    if (!task) {
      let at = 0;
      for (const [i, gap] of row.gaps.entries()) {
        at += gap;
        assert.equal(visibleLayers(run.line(at-1)), i);
        assert.equal(visibleLayers(run.line(at)), i+1);
      }
    }
  }
}
console.log("8 traces including both nested powers");

for (const [index, row] of SK_NUMBERS.prefixes.entries()) {
  const {I, B, A, N, numeral} = Symbolic.numbers(SK_NUMBERS);
  const t = index ? [[B, I], [[B, numeral(3)], I]] : [N, [[A, [I, I]], I]];
  assert.equal(row.costs.length, 8);
  for (let stop = 1; stop <= 8; stop++) {
    const run = Symbolic.prefix(SK_NUMBERS, index, stop);
    assert.equal(run.term, Symbolic.write(t));
    assert.equal(run.rules.length, row.costs[stop-1]);
    assert.equal(visibleLayers(run.path.at(-2)), stop-1);
    assert.equal(visibleLayers(run.path.at(-1)), stop);
  }
}
console.log("16 exact stopping points for two readings of eight");

for (const n of SK_NUMBERS.squares.inputs) {
  for (const [i, [pair, steps]] of SK_NUMBERS.squares.samples[n].entries()) {
    const run = Symbolic.squares(SK_NUMBERS, i, n);
    assert.equal(JSON.stringify(run.pair), JSON.stringify(pair));
    assert.equal(run.steps, steps);
    if (run.pair) assert.equal(run.pair[0]**2 + run.pair[1]**2, n);
  }
}
console.log("24 SK searches for sums of two squares");

let transports = 0;
for (const n of SK_NUMBERS.descent.inputs) {
  for (const [i, row] of SK_NUMBERS.descent.samples[n].entries()) {
    const runs = [Symbolic.squares(SK_NUMBERS, i, n), Symbolic.descent(SK_NUMBERS, i, n, 1, true),
      ...SK_NUMBERS.descent.depths.map(k => Symbolic.descent(SK_NUMBERS, i, n, k))];
    runs.forEach(({pair, steps}, j) => {
      assert.equal(JSON.stringify(pair), JSON.stringify(row.pair));
      assert.equal(steps, row.steps[j]);
      transports++;
    });
  }
}
console.log(transports, "searches with the same first solution for each target and objective");

for (const [k, control, direct, gap] of SK_NUMBERS.quarters.rows) {
  assert.equal(control, 40 * 4**k + k*k + 107*k + 64);
  for (const [i, expected] of [direct, gap].entries()) {
    const {pair, steps} = Symbolic.quarters(SK_NUMBERS, i, k);
    assert.equal(String(pair), "0," + 2**k);
    assert.equal(steps, expected);
  }
}
console.log("12 automatic quarter searches with exact costs");

let factoredRuns = 0;
for (const [c, index, rows] of SK_NUMBERS.guard.rows) {
  const fixed = rows[0][2];
  for (const [k, [pair, cost, yesNo]] of rows.entries()) {
    const {decision, answer} = Symbolic.factored(SK_NUMBERS, index, c, k);
    assert.equal(decision.steps, fixed);
    assert.equal(decision.steps, yesNo);
    assert.equal(decision.verdict, Boolean(pair));
    assert.equal(JSON.stringify(answer.pair), JSON.stringify(pair));
    assert.equal(answer.steps, cost);
    if (pair) assert.equal(pair[0]**2 + pair[1]**2, c * 4**k);
    factoredRuns++;
  }
}
assert.equal(factoredRuns, 42);
console.log(factoredRuns, "factored decisions and full answers");

const groups = [0, 0, 0, 0];
for (let mask = 0; mask < 4096; mask++) {
  const bits = Array.from({length:12}, (_, r) => Boolean(mask & (1 << r)));
  groups[Symbolic.questionKind(bits)]++;
}
assert.deepEqual(groups, [4, 252, 1792, 2048]);
const sampleSteps = [14830, 14877, 14921, 15049];
let questions = 0;
for (const [i, residues] of SK_NUMBERS.questions.presets.entries()) {
  const bits = Array.from({length:12}, (_, r) => residues.includes(r));
  assert.equal(Symbolic.questionKind(bits), i);
  for (const [c, y] of [[3, null], [9, 3], [50, 7]]) {
    for (const k of [0, 1, 2, 3, 4, 6, 24]) {
      const run = Symbolic.question(SK_NUMBERS, bits, c, k);
      assert.equal(run.verdict, y !== null && bits[y * 2**k % 12]);
      if (c === 50 && k === 4) assert.equal(run.steps, sampleSteps[i]);
      questions++;
    }
  }
}
console.log(groups, "question classes and", questions, "SK observations");

const cert = SK_NUMBERS.orders, paired = bits => Symbolic.compareOrders(SK_NUMBERS, bits);
assert.equal(cert.edges.length, 126);
assert.equal(new Set(cert.classes).size, 18);
const point = ([x,y]) => 12*(x%12) + y%12;
const earliest = new Map();
for (let n = 0; n <= 2533; n++) {
  const solutions = [];
  for (let x = 0; 2*x*x <= n; x++) {
    const y = Math.sqrt(n-x*x);
    if (Number.isInteger(y)) solutions.push([x,y]);
  }
  if (!solutions.length) continue;
  const lo = solutions[0], hi = solutions.at(-1);
  if (point(lo) !== point(hi)) {
    for (const p of [point(lo), point(hi)]) if (!earliest.has(p)) earliest.set(p, n);
  }
  for (const p of solutions) assert.equal(cert.classes[point(p)], cert.classes[point(lo)]);
}
for (let i = 0; i < 144; i++) {
  const run = paired(Array.from({length:144}, (_, j) => j === i));
  assert.equal(run.first, earliest.get(i) ?? null);
  if (i === 9*12+2) {
    assert.equal(run.first, 2533);
    assert.equal(run.results[0].steps, 743);
    assert.equal(run.results[1].steps, 803);
  }
}
for (const label of new Set(cert.classes)) {
  assert.equal(paired(cert.classes.map(v => v === label)).first, null);
}
console.log("144 singleton questions, 18 whole classes, 324 SK pair observations");

const liftData = SK_NUMBERS.pell;
assert.equal(liftData.rows.length, 10);
for (const [i, k, expected, cost] of liftData.rows) {
  const {values, steps} = Symbolic.pellStep(SK_NUMBERS, liftData.seeds[i], k);
  assert.deepEqual(Array.from(values), Array.from(expected));
  assert.equal(steps, cost);
  const [x, y, p, q] = values;
  assert.equal(x*x + y*y, p*p + q*q);
  assert.equal(x, liftData.seeds[i][0]);
  assert.equal(q-p, liftData.seeds[i][3] - liftData.seeds[i][2]);
}
assert.equal(liftData.cutoffs.length, 64);
assert.equal(liftData.cutoffs[11], 2533);
assert.equal(liftData.cutoffs[24], 17141);
assert.equal(liftData.cutoffs[63], 134317);
console.log("10 Pell lifts and 64 modulus cutoffs");

const starCases = SK_NUMBERS.stars.map((_, i) => Symbolic.starExample(SK_NUMBERS, i));
assert.deepEqual(Array.from(starCases, r => r.edges.length), [2, 1, 1, 0]);
assert.equal(starCases[0].divisor, 125);
assert.equal(starCases[0].delta, 25);
assert.equal(String(starCases[0].edges[0].to), "1,7");
assert.equal(String(starCases[0].edges[0].n).length, 56);
const sampleEdge = starCases[1].edges[0];
assert.equal(sampleEdge.n, 2799050n);
const starReplay = Symbolic.pellStep(SK_NUMBERS, sampleEdge.seed, sampleEdge.k);
assert.equal(starReplay.steps, 26607);
assert.equal(String(starReplay.values), String(sampleEdge.values));
console.log("4 direct tests, exact integer witnesses, 26,607 SK steps");
const rewinds = SK_NUMBERS.rewind.rows.map((_, i) => Symbolic.rewindExample(SK_NUMBERS, i));
assert.deepEqual(Array.from(rewinds, r => r.n), [25, 225, 841, 10]);
assert.deepEqual(Array.from(rewinds, r => r.back.steps), [9204, 9590, 131881, 2537]);
assert.deepEqual(Array.from(rewinds, r => r.forward.steps), [643, 787, 2907, 185]);
assert.equal(rewinds[0].previous, 116847025n);
assert(rewinds.every(r => r.previous >= BigInt(r.n)));
console.log("4 pure SK rewinds and forward replays");
for (const {n, xy, gap, depth} of SK_NUMBERS.windows) {
  for (const [i, [pair, steps]] of [xy, gap].entries()) {
    const run = Symbolic.squares(SK_NUMBERS, i, n);
    assert.equal(String(run.pair), String(pair));
    assert.equal(run.steps, steps);
  }
  for (const width of [1, 2, 3]) {
    const rows = Symbolic.squareWindow(n, width);
    assert.equal(rows.every(r => r.pair), width >= depth);
    rows.forEach(({pair, trials}, i) => {
      assert(trials.length <= width);
      if (pair) assert.equal(String(pair), String([xy, gap][i][0]));
    });
  }
}
console.log("10 SK solutions and 15 square windows");
for (const {n, rows} of SK_NUMBERS.grids.examples) {
  rows.forEach(([pair, pa, pb, sa, sb], i) => {
    [false, true].forEach(filtered => {
      const run = Symbolic.gridSearch(SK_NUMBERS, i, n, filtered);
      assert.equal(JSON.stringify(run.pair), JSON.stringify(pair));
      assert.equal(run.trace.length, filtered ? pb : pa);
      assert.equal(run.steps, filtered ? sb : sa);
      if (filtered) run.trace.forEach(([x,y]) => {
        assert(x <= y && (x*x+y*y)%4 === n%4);
      });
    });
  });
}
console.log("28 SK grid searches with independent probe paths");
for (const {n, runs} of SK_NUMBERS.brackets.examples) {
  runs.forEach(({pair, cost, head, steps}, i) => {
    const actual = Symbolic.brackets(SK_NUMBERS, n, i, false);
    const open = Symbolic.brackets(SK_NUMBERS, n, i, true);
    assert.equal(JSON.stringify(actual.pair), JSON.stringify(pair));
    assert.equal(actual.steps, cost);
    assert.equal(Boolean(open.pending), head === "hole");
    if (open.pending) assert.equal(open.steps, steps);
    else assert.equal(JSON.stringify(open), JSON.stringify(actual));
  });
}
console.log("12 grouped SK searches and 12 open last searches");
const routes = Symbolic.permutationTools(SK_NUMBERS);
for (let m = 0; m <= 4; m++) for (let n = 0; n <= 4; n++) {
  const {row, inv, odd} = routes.block(m, n);
  const labels = Array.from({length:m+n}, (_, i) => i+1);
  assert.deepEqual(Array.from(row), [...labels.slice(m), ...labels.slice(0, m)]);
  assert.equal(inv, m*n);
  assert.equal(odd, (m*n) % 2);
}
let testedRoutes = 0;
function checkSwaps(steps, order) {
  const {row, inv, odd} = routes.swaps(4, steps);
  assert.deepEqual(Array.from(row), order);
  assert.equal(inv, order.reduce((s, x, i) => s + order.slice(i+1).filter(y => y < x).length, 0));
  assert.equal(odd, steps.length % 2);
  testedRoutes++;
  if (steps.length < 4) for (let i = 0; i < 3; i++) {
    const next = order.slice();
    [next[i], next[i+1]] = [next[i+1], next[i]];
    checkSwaps([...steps, i], next);
  }
}
checkSwaps([], [1,2,3,4]);
console.log("25 block swaps and", testedRoutes, "adjacent swap sequences");
{
  const {rank,ones,seek,stop}=Symbolic.factoradicTools(SK_NUMBERS);
  const id=n=>Array.from({length:n},(_,i)=>i+1);
  const rows=[];
  for(let i=0;i<24;i++) {
    const {digits,picks,restored,value}=rank(i);
    assert.equal(value,i);
    assert.equal(digits[0]+2*digits[1]+6*digits[2],i);
    assert.deepEqual(Array.from(restored),id(4));
    assert.deepEqual(Array.from(picks).sort(),id(4));
    rows.push(picks.join(""));
  }
  assert.equal(new Set(rows).size,24);
  assert.deepEqual(rows,[...rows].sort());
  assert.equal(rows[17],"3421");
  for(let m=1;m<=11;m++) {
    const {picks,restored}=ones(m);
    assert.deepEqual(Array.from(picks),[...id(m+1).slice(1),1]);
    assert.deepEqual(Array.from(restored),id(m+1));
  }
  for(const s of ["123","132","213","231","312","321"]) {
    const {picks}=seek([...s].map(Number),3);
    assert.equal(picks.slice(0,3).join(""),s);
  }
  for(const [b,m] of [[3,18],[4,102]]) {
    assert.equal(seek([3,1,2],b).m,m);
    assert.equal(stop(m).slice(0,3).join(""),"312");
  }
  console.log("24 factorial ranks, 11 rotations and universal stops through 102");
}
{
  const inspect=Symbolic.fractionDigitTools(SK_NUMBERS);
  const cases=[[1,0,1],[2,0,1],[12,0,1],[12,1,1],[12,2,1],[4,3,1],[12,11,0]];
  for(const [q,a,c] of cases) {
    let h=a;
    const digits=[];
    for(let i=1;i<=1203;i++) {
      const num=(i+1)*h+c;
      digits.push(Math.floor(num/q));
      h=num%q;
    }
    for(const i of [1,2,3,14,15,51,1203]) {
      const w=inspect(q,a,c,i);
      assert.deepEqual(Array.from(w.digits),digits.slice(0,8));
      assert.equal(w.digit,digits[i-1]);
      if(w.step!==null) assert.equal(w.step,digits[w.n+q-1]-digits[w.n-1]);
      else assert.equal(w.j,0);
      if(q===12 && !a && i===14) assert.deepEqual([w.first,w.j,w.digit],[3,0,6]);
      if(a===3 || a===11) {
        assert.equal(w.rank,17);
        assert.deepEqual(Array.from(w.cards),[3,4,2,1]);
      }
    }
  }
  assert.throws(()=>inspect(12,12,0,1));
  console.log("49 factorial fraction observations through column 1203");
}
{
  const inspect=Symbolic.primeAdditionTools(SK_NUMBERS);
  let hits=0;
  for(let n=0;n<=35;n++) {
    const result=inspect(n);
    if(n%2===0 || n%3===0) {
      assert.equal(result.obstruction,n%2===0?2:3);
      continue;
    }
    hits++;
    const target=n===1?[[0,0]]:n===25?[[0,2]]:n===35?[[0,2],[0,1]]:[[0,1]];
    const check=(actual,expected)=>assert.deepEqual(Array.from(actual,String).sort(),expected.map(String).sort());
    const square=target.map(([,j])=>[0,2*j]);
    const shifted=target.map(([,j])=>[1,j]);
    check(result.sum,target);
    check(result.three,[[1,0],...target]);
    check(result.six,[[2,0],...shifted]);
    check(result.square,square);
    check(result.triple,[...shifted,...square]);
  }
  assert.equal(hits,12);
  assert.throws(()=>inspect(36));
  console.log("All 36 proposed sums, with exact coefficients for the 12 allowed targets");
}
{
  const {inspect,solve}=Symbolic.recoverSumTools(SK_NUMBERS);
  const [a,b]=SK_NUMBERS.recoverSum.tables;
  assert.deepEqual(a.slice(0,10),b.slice(0,10));
  assert.equal(solve([], [2,2]),0);
  assert.equal(solve([], [2,3]),null);
  for(const [model,answer] of [[0,5],[1,7]]) {
    const full=SK_NUMBERS.recoverSum.tables[model];
    assert.equal(solve(full,[0,3]),3);
    assert.equal(solve(full,[2,11]),1);
    for(let stage=0;stage<=3;stage++) {
      const result=inspect(model,stage);
      assert.equal(result.answer,stage>=model+2?answer:null);
      if(result.answer===null) assert.equal(result.trials.at(-1).missing,[17,10,14][stage]);
    }
    assert.equal(solve(full.filter(([k])=>k!==425)),null);
  }
  console.log("Two compatible successor tables, eight disclosure stages, zero and missing cases");
}
{
  const inspect=Symbolic.orderedSumTools(SK_NUMBERS);
  for (const op of ["add","max","mock"]) {
    for (const [x,y] of [[1,2],[2,3],[0,3],[2,2]]) {
      const r=inspect(op,x,y);
      assert.equal(r.diagonal,op==="max"?1:2);
      assert.equal(r.choice,op==="max"?"max":"add");
      assert.equal(r.rebuilt,op==="max"?Math.max(x,y):x+y);
      assert.equal(r.direct,op==="mock"?Math.max(x,y,2*Math.min(x,y)):r.rebuilt);
      assert.equal(r.left,op==="max"?2:4);
      assert.equal(r.right,op==="add"?4:2);
    }
  }
  console.log("Ordered operations, one-query selector and rejected diagonal mimic");
}
{
  const inspect=Symbolic.sharedPrimeTools(SK_NUMBERS);
  for (const [x,y,target] of [[6,12,2],[8,12,1],[12,8,1],[2,3,0],[1,1,0],[1,6,0],[30,30,3],[100,100,2]]) {
    const r=inspect(x,y);
    assert.equal(r.answer,target);
    if (r.base>1n) assert.equal(r.low-r.high,target);
    if (y===12) {
      assert.equal(r.base,12n);
      assert.equal(r.stride,20736n);
      assert.equal(r.q,x===6?860772265n:860772133n);
      assert.equal(r.rows.map(a=>a.join("")).join("/"),x===6?"1210/3300/2000":"1300/3300/2000");
    }
  }
  assert.throws(()=>inspect(0,3),/1 through 100/);
  console.log("Shared primes from two counts, including indistinguishable first answers");
}
{
  const compare=Symbolic.stepRelationTools(SK_NUMBERS);
  const decks=[[[1,2,3,4,6,9],[6,2,3,4,1,9]],[[1,2,3,5,6,7]]];
  for(const k of [2,3]) {
    const lists=[], hits=[0,0], diff=[];
    function grow(xs) {
      if(xs.length===k) { lists.push(xs); return; }
      for(let j=xs.at(-1)??0;j<6;j++) grow([...xs,j]);
    }
    grow([]);
    for(const [i,a] of lists.entries()) for(const b of lists.slice(i+1)) {
      const got=compare(a,b);
      for(const j of [0,1]) {
        const prod=(r,s)=>s.reduce((v,x)=>v*r[x],1);
        assert.equal(got[j],decks[j].every(r=>prod(r,a)===prod(r,b)));
        if(got[j]) hits[j]++;
      }
      if(got[0]!==got[1]) diff.push([a,b]);
    }
    assert.deepEqual(hits,k===2?[1,1]:[7,6]);
    assert.deepEqual(diff,k===2?[]:[[[1,1,5],[2,2,3]]]);
  }
  assert.throws(()=>compare([0,0],[1,2,3]));
  console.log("Two six-card decks agree on 210 comparisons and differ on one of 1,540 triples");
}

{
  const {compare,readings,rows}=Symbolic.stepBalanceTools(SK_NUMBERS);
  const ids=[0,1,2,3,4,5];
  for(const i of ids) for(const j of ids)
    assert.equal(rows[i][j],Math.abs(i%3-j%3)+Math.abs(Math.floor(i/3)-Math.floor(j/3)));
  for(const x of ids) for(const y of ids) for(const z of ids) for(const w of ids) {
    const got=compare(x,y,z,w);
    for(const [answer,origins] of [[got.box,[0,2,3,5]],[got.ideal,ids]]) {
      const works=u=>origins.every(i=>{
        const r=readings[i];
        return r[x]*r[y]===r[z]*r[u];
      });
      assert.equal(answer.equal,works(w));
      assert.equal(answer.missing,ids.find(works)??null);
    }
    for(const i of ids) {
      assert.equal(got.left[i],rows[x][i]+rows[y][i]);
      assert.equal(got.right[i],rows[z][i]+rows[w][i]);
    }
  }
  assert.throws(()=>compare(0,1,2,6),/Choose cards/);
  console.log("1,296 anonymous product questions in both regimes, including fourth cards");
}

{
  const {recover,examples,choose}=Symbolic.divisorMomentTools(SK_NUMBERS);
  const direct=(n,k)=>{
    let s=0;
    for(let d=1;d<=n;d++) if(n%d===0) s+=d**k;
    return s;
  };
  for(const [i,{n}] of examples.entries()) {
    const row=recover(i), b=direct(n,1);
    assert.equal(row.b,b);
    assert.equal(row.n,n);
    assert.equal(row.q,direct(n,row.k));
    assert.ok(n**row.k<=row.q && row.q<(n+1)**row.k);
    assert.equal(row.squares,direct(n,2));
    assert.equal(row.powerSum,direct(n*n,1));
  }
  assert.equal(examples.length,7);
  for(const [b,k] of [[11,2],[12,3],[36,3],[37,4],[42,4],[96,4],[97,5]]) {
    assert.equal(choose(b),k);
  }
  assert.throws(()=>recover(-1),/divisor example/);
  console.log("Seven divisor moment recoveries and exact power selection boundaries");
}
{
  const {solve,examples,markers}=Symbolic.primeScanTools(SK_NUMBERS);
  assert.equal(markers.join(","),"5,7,11,13,17,19,23");
  assert.equal(examples.length,5);
  for(let i=0;i<examples.length;i++) {
    const {xs,counts,answer}=solve(i);
    const expected=Array(7).fill(0);
    let q=1;
    for(let p=2;p<=Math.max(...xs);p++) {
      if(xs.every(n=>n%p)) continue;
      let prime=true;
      for(let d=2;d*d<=p;d++) if(p%d===0) prime=false;
      if(!prime) continue;
      let mask=0, degree=0;
      xs.forEach((n,j)=>{
        if(n%p===0) {
          assert.notEqual(n%(p*p),0);
          mask|=1<<j;
          degree+=[4,6,12][j];
        }
      });
      expected[mask-1]++;
      q*=1+degree;
    }
    assert.equal(counts.join(","),expected.join(","));
    assert.equal(answer,q);
  }
  assert.throws(()=>solve(-1),/squarefree/);
  console.log("Seven support counts from a single weighted divisor count in five SK examples");
}
{
  const {count,solve,general}=Symbolic.commonPrimeTools(SK_NUMBERS);
  for(const [model,total,shared] of [["triangle",48,0],["star",60,1],["double",25,2]]) {
    const r=solve(model);
    assert.equal(r.divisors,total);
    assert.equal(r.shared,shared);
    assert.equal(general(model),shared);
  }
  for(let i=0;i<=3;i++) for(let j=0;j<=3;j++) {
    for(const powers of [[i,j,0],[i,0,j],[0,i,j]]) {
      for(const key of ["triangle","star"]) assert.equal(count(key,...powers),(1+i)*(1+j)*(1+i+j));
    }
  }
  assert.equal(count("rejected",1,1,2),5);
  assert.throws(()=>solve("rejected"),/Squarefree/);
  assert.throws(()=>general("rejected"),/Squarefree/);
  console.log("Three-way intersection, pair ambiguity and squarefree guard");
}
{
  const {solve,edges}=Symbolic.primeEdgeTools(SK_NUMBERS);
  const costs=Array(1024).fill(Infinity);
  costs[0]=0;
  const blocks=Array.from({length:32},(_,m)=>edges.reduce((g,[a,b],i)=>
    g+((m&(1<<a))&&(m&(1<<b))?1<<i:0),0));
  const gcd=(x,y)=>y?gcd(y,x%y):x;
  for(let g=0;g<1024;g++) {
    for(const b of blocks) costs[g|b]=Math.min(costs[g|b],costs[g]+1);
    const {cost,labels}=solve(g);
    assert.equal(cost,costs[g]);
    assert.ok(labels.every(n=>n>=1));
    const actual=edges.reduce((mask,[a,b],i)=>mask+((gcd(labels[a],labels[b])>1?1:0)<<i),0);
    assert.equal(actual,g);
    assert.equal([2,3,5,7,11,13].filter(p=>labels.some(v=>v%p===0)).length,cost);
  }
  assert.equal(solve(126).labels.join(","),"30,1001,14,33,65");
  assert.equal(solve(127).labels.join(","),"30,30,2,3,5");
  console.log("All 1024 five-vertex graphs: minimum prime counts and reconstructed edges");
}
{
  const {inspect,ways,rim,hubs}=Symbolic.primeFamilyTools(SK_NUMBERS);
  for(const h of hubs) {
    const {groups,triples,rows}=inspect(h);
    const points=[...rim,h];
    assert.equal(rows.size,8);
    assert.equal(triples.length,10);
    const supports=[2,3,5,7].map(p=>points.reduce((s,x,i)=>s|(x%p?0:1<<i),0));
    assert.equal(groups.sort().join(),supports.sort().join());
    if(h===14||h===15) {
      const abh=triples.find(t=>t.mask===19);
      assert.equal(abh.q,h===14?60:48);
      assert.equal(abh.common,h===14?1:0);
    }
  }
  assert.throws(()=>inspect(2),/hub labels/);
  for(const [m,expected] of [[4,[1,7,47,307]],[5,[1,11,121,1331]],[6,[1,18,322]],[7,[1,29,841]]]) {
    expected.forEach((answer,r)=>assert.equal(ways(m,r),answer));
  }
  console.log("Seven realizations from triple queries and 14 ring counts");
}
const necklaces = Symbolic.necklaceTools(SK_NUMBERS);
for (let n = 1; n <= 6; n++) {
  const {positions, counts, total} = necklaces(2, n);
  const words = Array.from({length:2**n}, (_, i) => i.toString(2).padStart(n, "0"));
  const reps = new Set(), fixed = Array(n).fill(0);
  for (const word of words) {
    const rotations = positions.map((p, j) => {
      const v = p.map(i => word[i-1]).join("");
      assert.equal(v, word.slice(j)+word.slice(0, j));
      fixed[j] += +(v === word);
      return v;
    });
    reps.add(rotations.sort()[0]);
  }
  assert.deepEqual(Array.from(counts), fixed);
  assert.equal(total, reps.size);
}
console.log("Binary necklaces of lengths 1 through 6, all 126 rows");
const pascal = Symbolic.pascalTools(SK_NUMBERS);
for (let n = 2; n <= 9; n++) {
  const {entries, p, r} = pascal(n);
  let c = 1;
  for (let j = 0; j <= n; j++) {
    assert.equal(entries[j].coefficient, c);
    assert.equal(entries[j].residue, c % n);
    c = c * (n-j) / (j+1);
  }
  const d = Array.from({length:n-1}, (_, i) => i+2).find(i => n % i === 0);
  assert.deepEqual([p, r], [d, n/d]);
}
console.log("52 binomial coefficients, their residues and 8 factor pairs");
{
  const prepare = Symbolic.pascalGcdTools(SK_NUMBERS);
  let tested = 0;
  for (const row of SK_NUMBERS.pascalGcd.examples) {
    const {columns,end,powers,shortest,trace} = prepare(row);
    // Add adjacent entries independently, including the reflected half of the row.
    let line = [1n];
    for (let i=0; i<row.n; i++)
      line = [1n,...line.slice(1).map((x,j) => x+line[j]),1n];
    let g = BigInt(row.n);
    for (let j=1; j<row.n; j++) {
      let a = line[j];
      while (a) [g,a] = [a,g%a];
      if (j <= columns.length) {
        assert.equal(columns[j-1].entry,line[j]);
        assert.equal(columns[j-1].g,Number(g));
        tested++;
      }
    }
    assert.equal(end,Number(g));
    for (const cols of [powers,shortest]) assert.equal(trace(new Set(cols)).at(-1),end);
    assert.equal(trace(new Set([1]))[0],row.n);
    if (row.n === 60) {
      assert.deepEqual(Array.from(powers),[1,3,4,5]);
      assert.deepEqual(Array.from(shortest),[1,4,30]);
      assert.deepEqual(Array.from(trace(new Set(shortest))),[60,15,1]);
      assert.equal(columns[29].before,columns[29].g);
      // Check all absolute triples, including pairs of mirrored positions.
      let triples = 0;
      const common = new Set(Array.from({length:59},(_,i) => i+1));
      function gcd(a,b) {
        while (b) [a,b] = [b,a%b];
        return a;
      }
      for (let i=1; i<58; i++) for (let j=i+1; j<59; j++) {
        const g = gcd(line[i],line[j]);
        assert.ok(g > 1n);
        for (let k=j+1; k<60; k++) if (gcd(g,line[k]) === 1n) {
          triples++;
          for (const col of common) if (col!==i && col!==j && col!==k) common.delete(col);
        }
      }
      assert.equal(triples,28);
      assert.deepEqual([...common],[30]);
    }
  }
  console.log(tested,"SK prefix gcds checked against independently added rows");
}
{
  const prepare = Symbolic.strongTools(SK_NUMBERS);
  function gcd(a,b) {
    return b ? gcd(b,a%b) : a;
  }
  for (const [i,params] of SK_NUMBERS.strong.examples.entries()) {
    const test = prepare(params), [a,b,c,d] = params;
    assert.equal(test.valid,d === a*c && gcd(a,b) === 1);
    for (let k=1; k<=5; k++) {
      const {values,actual,matches} = test.sample(k);
      assert.equal(actual[0],gcd(values[1],values[2]));
      assert.equal(actual[1],gcd(values[1],values[3]));
      if (k > 1) assert.equal(matches.every(Boolean),test.valid);
      if (k === 1 && i === 3) assert.ok(!test.valid && matches.every(Boolean));
      if (k === 2 && i < 5)
        for (let j=1; j<=4; j++) assert.equal(BigInt(test.direct(j*k)),values[j-1]);
    }
    for (const [m,n] of SK_NUMBERS.strong.indices) {
      const result = test.shortcut(m,n);
      if (test.valid) assert.equal(BigInt(result),gcd(test.term(m),test.term(n)));
      else assert.equal(result,null);
    }
  }
  console.log("30 recurrence windows, 20 SK values and 24 guarded queries");
}
{
  const prepare = Symbolic.lucasTriangleTools(SK_NUMBERS);
  let total = 0, certified = 0;
  for (const [i,example] of SK_NUMBERS.lucasTriangle.examples.entries()) {
    const {x,kind,limit,entry} = prepare(example);
    assert.equal(kind,["lucas","lucas","power","reject","reject"][i]);
    let first = null;
    for (let s=0; s<=limit; s++) for (let m=0; m<=s; m++) {
      const v = entry(s,m);
      // Cancel the long factorial before computing a reference product.
      let top = 1n, bottom = 1n;
      for (let k=1; k<=m; k++) { top *= x[s-m+k]; bottom *= x[k]; }
      assert.equal(top*v.den,bottom*v.num);
      assert.equal(v.num,entry(s,s-m).num);
      assert.equal(v.den,entry(s,s-m).den);
      if (v.den !== 1n && !first) first = [s,m,v.den];
      if (kind !== "reject") {
        assert.equal(BigInt(v.value)*bottom,top);
        certified++;
      } else assert.equal(v.value,null);
      total++;
    }
    assert.deepEqual(first,i===3 ? [4,2,2n] : i===4 ? [12,6,17n] : null);
  }
  console.log(total,"triangle cells,",certified,"SK values and two first fractions");
}
{
  const run = Symbolic.zeroReturnTools(SK_NUMBERS);
  const periods = [30,15,6,3,3,6,null];
  assert.equal(SK_NUMBERS.zeroReturns.examples.length,periods.length);
  for (const [i,example] of SK_NUMBERS.zeroReturns.examples.entries()) {
    const {m,u,period,start,size,at,watch} = run(example);
    assert.equal(period,periods[i]);
    assert.equal(start,i===6 ? 2 : 0);
    const zero = watch(0), one = watch(1);
    assert.equal(zero.span,3);
    assert.equal(one.span,period);
    let power = 1;
    for (let j=0; j<2*size+start; j++) {
      const ref = [0,power,(m-u*power%m)%m][j%3];
      assert.equal(at(j),ref);
      assert.equal(zero.lit(j),ref===0);
      assert.equal(one.lit(j),ref===1);
      if (j%3===2) power = power*u**3%m;
    }
  }
  console.log("Seven three-step zero patterns with two SK markers each");
}
{
  const run = Symbolic.diagonalHookTools(SK_NUMBERS);
  let count = 0;
  for (const h of SK_NUMBERS.diagonalHooks.examples) {
    const {w,center,at,outside} = run(h);
    const expected = h.reduce((p,x,i) => p*(i===h.length-1 ? x : x-h[i+1]-1),1);
    assert.equal(w,expected);
    assert.ok(outside(w) && outside(w+1));
    const seen = new Set();
    for (let i=0; i<w; i++) {
      const {rows,j} = at(i);
      const cols = Array.from({length:rows[0]},(_,k) => rows.filter(x => x>k).length);
      assert.deepEqual([...at(j).rows],cols);
      assert.equal(at(j).j,i);
      assert.equal(rows.reduce((x,y)=>x+y,0),h.reduce((x,y)=>x+y,0));
      assert.deepEqual(h.map((_,k)=>rows[k]+cols[k]-2*k-1).join(),h.join());
      assert.equal(rows.join()===cols.join(),center!==null && i===Math.floor(w/2));
      seen.add(rows.join());
      count++;
    }
    assert.equal(seen.size,w);
  }
  assert.equal(count,38);
  console.log(count,"SK diagrams with inverse indices, transposes and fixed points");
}
{
  const run = Symbolic.franklinTools(SK_NUMBERS);
  let count = 0, fixed = 0;
  for (const rows of SK_NUMBERS.franklin.examples) {
    const seen = run(rows);
    assert.equal(run(seen.partner).partner.join(),rows.join());
    if (seen.fixed) fixed++;
    for (const p of [rows,seen.partner]) {
      const {b,d,partner} = run(p);
      assert.equal(b,p.at(-1));
      assert.equal(d,p.filter((x,i)=>x+i===p[0]).length);
      let ref = [...p];
      if (d!==p.length || (b!==d && b!==d+1)) {
        if (b<=d) {
          ref.pop();
          for (let i=0; i<b; i++) ref[i]++;
        } else {
          for (let i=0; i<d; i++) ref[i]--;
          ref.push(d);
        }
      }
      assert.deepEqual([...partner],ref);
      count++;
    }
  }
  assert.equal(fixed,2);
  assert.equal(count,14);
  console.log(count,"Franklin directions, both fixed-point families and direct SK compositions");
}
{
  const run = Symbolic.pathParityTools(SK_NUMBERS);
  const area = w => w.reduce((s,x,i) => s+(x===1 ? w.slice(0,i).filter(y=>y===2).length : 0),0);
  let count = 0;
  for (const word of SK_NUMBERS.pathParity.examples) {
    for (const nested of (word.length===4 ? [false,true] : [false])) {
      const out = run(word,nested), ref = [...word];
      const order = nested ? [0,3,2,1] : word.map((_,i)=>i);
      for (let i=0; i+1<order.length; i+=2) {
        const a=order[i], b=order[i+1];
        if (word[a]!==word[b]) {
          [ref[a],ref[b]] = [ref[b],ref[a]];
          break;
        }
      }
      assert.deepEqual([...out.partner],ref);
      assert.equal(out.area,area(word));
      assert.equal(out.after,area(ref));
      assert.equal(run(ref,nested).partner.join(),word.join());
      if (out.fixed) {
        const short = [...out.half].flatMap(x=>[x,x]).concat([...out.tail]);
        assert.deepEqual(short,[...order].map(i=>word[i]));
      }
      count++;
    }
  }
  assert.equal(count,10);
  assert.throws(()=>run([1,2],true),/four steps/);
  console.log(count,"SK path examples with areas, swaps, compression and reconstruction");
}
{
  const run = Symbolic.kummerTools(SK_NUMBERS);
  function valuation(x,y,p) {
    let bin = 1n, e = 0;
    for (let i=1;i<=y;i++) bin=bin*BigInt(x+i)/BigInt(i);
    while (bin%BigInt(p)===0n) {
      bin/=BigInt(p);
      e++;
    }
    return e;
  }
  let checks = 0;
  for (const args of SK_NUMBERS.kummer.examples) {
    const [p,r,x,y] = args, {u,v,rows} = run(args);
    assert.equal(u,valuation(x+(p**(r-1)-1)*p**r,y,p));
    assert.equal(v,valuation(p*x+p-1,p*y+1,p)-1);
    for (const [c,row] of rows.entries()) {
      let carry = c;
      for (const step of row.steps) {
        assert.equal(step.incoming,carry);
        carry = Math.floor((step.a+step.b+carry)/p);
        assert.equal(step.carry,carry);
      }
      for (const [d,score] of row.scores.entries()) {
        const high = x+(p**d-1)*p**r;
        assert.equal(score,c ? valuation(p*high+p-1,p*y+1,p)-1 : valuation(high,y,p));
        checks++;
      }
    }
  }
  assert.equal(checks,56);
  console.log(checks,"Kummer scores from SK operators, reconstructed actions and binomial valuations");
}
{
  const run = Symbolic.repetendTools(SK_NUMBERS);
  let cases = 0;
  for (const {n} of SK_NUMBERS.repetends.examples) {
    const repunit = 10n**BigInt(n)-1n;
    for (const split of (n===12 || n===24 ? [false,true] : [false])) {
      const {m,digits,period,pieces,minimum} = run.measure(n,split);
      assert.equal(period,n);
      assert.equal(BigInt(m)*BigInt(digits),repunit);
      assert.equal(digits.length,n);
      assert.equal(split,m>minimum);
      for (const p of pieces) {
        assert.equal(BigInt(p.m)*BigInt(p.digits),10n**BigInt(p.period)-1n);
        for (let k=1;k<p.period;k++) assert.notEqual((10n**BigInt(k)-1n)%BigInt(p.m),0n);
      }
      cases++;
    }
    const least = run.measure(n).minimum;
    for (let k=2;k<least;k++) {
      if (repunit%BigInt(k)!==0n) {
        continue;
      }
      let smaller = false;
      for (let t=1;t<n;t++) if ((10n**BigInt(t)-1n)%BigInt(k)===0n) smaller = true;
      assert.ok(smaller);
    }
  }
  for (const m of [0,1,2,5,6,10,12,25]) assert.ok(run.rejected(m));
  assert.equal(cases,11);
  console.log(cases,"decimal periods with SK cycles, least denominators and two larger witnesses");
}
{
  const run = Symbolic.wythoffTools(SK_NUMBERS);
  const used = new Set(), first = new Set();
  let a = 1;
  for (let n=1;n<=100;n++) {
    while (used.has(a)) a++;
    const {left,right} = run.pair(n);
    assert.equal(left.value,a);
    assert.equal(right.value,a+n);
    first.add(a);
    used.add(a);
    used.add(a+n);
  }
  for (const n of [1000,12346]) {
    const {left,right} = run.pair(n);
    assert.equal(left.value,Math.floor(n*(1+Math.sqrt(5))/2));
    assert.equal(right.value,left.value+n);
  }
  const u = x => Math.floor((x+1)*(1+Math.sqrt(5))/2)-1;
  for (let z=1;z<=12;z++) {
    for (const policy of ["single","side","all"]) {
      const {t,original,y,twice,holds} = run.test(z,policy);
      assert.equal(t,u(u(z))+1);
      assert.equal(original,u(t));
      assert.equal(holds,policy!=="all");
      assert.equal(t+y-twice,policy==="all" ? 1 : 0);
      assert.equal(y,original-Number(policy!=="side" || first.has(z)));
    }
  }
  console.log("102 Wythoff rows, both mate directions and 36 shift tests");
}
{
  const run = Symbolic.differenceTools(SK_NUMBERS);
  let cases = 0;
  for (const [word,p,d] of [["01",2,1],["0011",2,2],["00001111",2,4],["00011011",2,5],
          ["00010111",2,6],["00000001",2,7],["000000111",3,6],["000001011",3,7],["000000001",3,8]]) {
    for (const m of [p,p*p]) {
      const {rows,c,outputs,states} = run(word,m);
      assert.equal(c.length-1,d+(m===p ? 0 : word.length-word.length/p));
      assert.equal(outputs.join(""),word);
      for (let i=1;i<rows.length;i++) {
        const prev = rows[i-1];
        assert.equal(String(rows[i]),String(prev.map((x,j)=>(m+prev[(j+1)%prev.length]-x)%m)));
      }
      for (const [i,v] of states.entries()) {
        assert.equal(String(states[(i+1)%states.length]),String(v.map((x,j)=>(x+(v[j+1]||0))%m)));
      }
      cases++;
    }
  }
  const bad = run("01",6);
  assert.equal(bad.repeat,2);
  assert.equal(String(bad.rows.at(-1)),"4,2");
  console.log(cases,"SK difference clocks and a nonzero cycle modulo 6");
}
{
  const run = Symbolic.catalanTools(SK_NUMBERS);
  let shapes=0, flips=0, probes=0;
  for (let n=3;n<=6;n++) {
    const ts = run.trees(n);
    assert.equal(ts.length,[2,5,14,42][n-3]);
    const rows = new Set();
    for (const [idx,t] of ts.entries()) {
      const {word,fans,ask,edges,recovered,trace} = run.inspect(t,n);
      assert.equal(run.name(t),recovered);
      assert.equal(edges.length,n-2);
      assert.ok(trace.length<=2*n-5);
      assert.equal(word.join(""),fans.map(v=>"1".repeat(v)+"0").join(""));
      rows.add(fans.join());
      for (const edge of edges) {
        const other = run.flip(ts,n,idx,edge);
        const replacement = run.diagonals(ts[other],n).find(e=>!edges.some(v=>String(e)===String(v)));
        assert.equal(run.flip(ts,n,other,replacement),idx);
        flips++;
      }
      for (let i=0;i<n;i++) for (let j=i+1;j<n;j++) for (let k=j+1;k<n;k++) {
        const right = edges.some(([a,b])=>i<a && a<=j && k<b);
        assert.equal(ask(i,j,k),Number(right));
        probes++;
      }
      shapes++;
    }
    assert.equal(rows.size,ts.length);
  }
  console.log(shapes,"Catalan shapes,",flips,"directed flips,",probes,"SK probes");
}
{
  const run = Symbolic.carmichaelTools(SK_NUMBERS);
  const lengths = [[1,2,3],[1,2,3],[1,5,8,8]];
  let count = 0;
  for (const [i,{tests}] of run.plans.entries()) for (const j of tests.keys()) {
    const {n,primes,exps,cuts,blocks,history,replay} = run.inspect(i,j);
    assert.equal(primes.reduce((a,b)=>a*BigInt(b),1n),n);
    assert.equal(blocks.length,lengths[i][j]);
    for (const p of primes) {
      assert.equal((n-1n)%BigInt(p-1),0n);
      for (let d=2;d*d<=p;d++) assert.notEqual(p%d,0);
    }
    for (const [k,e] of exps.entries()) {
      const expected = primes.filter(p=>2n**BigInt(e%(p-1))%BigInt(p)===1n);
      assert.equal(cuts[k],expected.reduce((a,b)=>a*BigInt(b),1n));
      assert.equal(history[k].reduce((a,b)=>a*b,1n),n);
    }
    for (const k of primes.keys()) {
      const {t,hits} = replay(k);
      assert.equal(String(hits),String(exps.map(e=>Number(e%t===0))));
      count++;
    }
  }
  assert.equal(String(run.inspect(2,2).cuts),"188461,172081,1117333");
  console.log(count,"SK order rows across 10 Carmichael experiments");
}
{
  const run = Symbolic.wilsonTools(SK_NUMBERS);
  const {us,pi,step,walk} = run;
  assert.equal(String([...pi.values()].sort((x,y)=>x-y)),String(us));
  for (const x of us) {
    for (const a of [1,2,7,8]) {
      const y = step(a,x);
      assert.equal(x*y%15,a);
      assert.equal(step(a,y),x);
    }
    assert.equal(pi.get(step(2,x)),step(2,pi.get(x)));
    assert.equal(pi.get(step(8,x)),step(7,pi.get(x)));
    const l = walk(8,x), r = walk(7,pi.get(x));
    assert.equal(l.path.length,4);
    assert.equal(r.path.length,4);
    for (const {path} of [l,r]) {
      assert.deepEqual([1,2,3].map(i=>path[i-1]*path[i]%15),[1,2,1]);
    }
    assert.equal(l.path.at(-1),l.end);
    assert.notEqual(r.path.at(-1),r.end);
  }
  for (const [b,blocks] of [[8,run.left],[7,run.right]]) {
    assert.equal(String(blocks.flat().sort((x,y)=>x-y)),String(us));
    for (const [a,c,d,e] of blocks) {
      assert.deepEqual([a*c%15,d*e%15,a*d%15,c*e%15],[2,2,b,b]);
    }
  }
  assert.deepEqual(Array.from(run.witnesses(8)),[2,7,8,13]);
  assert.deepEqual(Array.from(run.witnesses(7)),[]);
  assert.deepEqual(Array.from(run.fixed(7,2)),[3,4]);
  assert.deepEqual(Array.from(run.fixed(7,3)),[]);
  assert.equal(run.combine(5,2,3,2),3);
  console.log("32 SK partners, 16 inversion walks and both changes of labels");
}
{
  const run = Symbolic.fourSquareTools(SK_NUMBERS);
  function independent([a,b,c,d],[e,f,g,h]) {
    return [a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e];
  }
  const basis = [0,1,2,3].map(i=>[0,1,2,3].map(j=>Number(i===j)));
  for (const reverse of [false,true]) {
    for (const [x,y] of [...run.examples,...basis.flatMap(x=>basis.map(y=>[x,y]))]) {
      const expected = reverse ? independent(y,x) : independent(x,y);
      assert.equal(String(run.multiply(x,y,reverse)),String(expected));
    }
    for (const p of [7,23,31,79]) {
      const {start,steps,out} = run.descend(p,reverse);
      assert.equal(run.norm(start)%p,0);
      assert.equal(run.norm(out),p);
      for (const {m,x,r,z,k,y} of steps) {
        const bar = r.map((u,i)=>i ? -u : u);
        assert.equal(String(z),String(reverse ? independent(bar,x) : independent(x,bar)));
        assert.ok(k<m && run.norm(y)===k*p);
      }
    }
  }
  assert.equal(String(run.descend(79).out),"1,7,2,-5");
  assert.equal(String(run.descend(79,true).out),"1,7,2,5");
  console.log("Four squares: 38 SK products and 10 descent steps");
}
{
  const run = Symbolic.harmonicTools(SK_NUMBERS);
  const expected = [[4,2,4],[5,2,5],[6,2,6],[2,2,2],[-2,-4,-6],[-2,-4,-6]];
  assert.equal(run.rows.length,expected.length);
  expected.forEach((line,i)=>line.forEach((want,j)=>{
    const {value,p,q} = run.score(i,j+1);
    assert.equal(value,want);
    if (!i && !j) assert.equal(p+"/"+q,"176/105");
  }));
  console.log("18 reciprocal sums verified against reduced fractions");
}

{
  const run = Symbolic.integerMeanTools(SK_NUMBERS);
  const slots=[6,6,6,12,14,14];
  let count=0;
  run.examples.forEach(({n},i)=>{
    for (let x=0;x<2*n;x++) {
      const res=run.solve(i,x);
      assert.equal(res.slots,slots[i]);
      if (i===2) assert.ok(!res.ids.includes(2*n-1));
      if (i===1 && x===3) assert.equal(res.ids.join(),"1,2,6,7");
      count++;
    }
  });
  assert.notEqual(run.solve(3,3).ids.join(),run.solve(4,3).ids.join());
  console.log(count+" integral means with exact SK positions");
}

{
  const run = Symbolic.primitiveRootTools(SK_NUMBERS);
  const expected=[[5,1,6],[2,1,12],[17,2,30],[3,3,30],[12,3,30],[3,3,3]];
  for (const [i,[h,k,len]] of expected.entries()) {
    const res=run.solve(i,4);
    assert.equal(res.k,k);
    assert.equal(res.cycle.length,len);
    assert.equal(res.result,h);
    for (let mode=0;mode<4;mode++) run.solve(i,mode);
  }
  assert.equal(run.solve(2,2).cycle.length,15);
  assert.equal(run.solve(3,2).passed,0);
  assert.equal(run.solve(4,3).passed,0);
  console.log("30 SK actions, orbit lengths and power certificates");
}

{
  const run = Symbolic.rootLiftTools(SK_NUMBERS);
  const expected=["0,2","","0,4","","7","18"];
  expected.forEach((s,i)=>assert.equal(run.lift(i).roots.join(),s));
  const words=new Set();
  for (let n=0;n<64;n++) {
    const input=Array.from({length:6},(_,i)=>n>>i&1);
    const {bits}=run.complete(input);
    assert.equal(bits.slice(0,6).join(),input.join());
    assert.equal(bits[6],bits[0]^bits[2]^bits[4]);
    assert.equal(bits[7],bits[1]^bits[3]^bits[5]);
    words.add(bits.join(""));
  }
  assert.equal(words.size,64);
  assert.ok(!words.has("00000001"));
  console.log("6 local lifts and 64 distinct polynomial continuations modulo 16");
}

{
  const game = Symbolic.heapProbeTools(SK_NUMBERS);
  for (let i=0; i<4; i++) {
    assert.equal(game.rank(i),i);
    for (let mask=0; mask<16; mask++) {
      const offered = [0,1,2,3].filter(n => mask >> n & 1);
      assert.equal(game.hit(i,offered),offered.includes(i));
    }
  }
  console.log("4 contextual game values and 64 opening menus");
}

{
  const rulers=Symbolic.rulerTools(SK_NUMBERS);
  for (let i=0; i<rulers.examples.length; i++) {
    const width=rulers.examples[i][0].at(-1);
    for (let d=1; d<=width; d++) {
      const [a,b]=rulers.measure(i,"pair",d);
      assert.equal(a.count,b.count);
      if (d<=width/2) for (const mode of ["ends","triple"]) rulers.measure(i,mode,d);
    }
  }
  assert.equal(rulers.measure(0,"ends",3).map(row=>row.count).join(),"1,0");
  assert.equal(rulers.measure(0,"triple",1).map(row=>row.count).join(),"1,0");
  assert.equal(rulers.measure(1,"ends",5).map(row=>row.count).join(),"1,0");
  console.log("every pair, triple and end reading on four rulers");
}

{
  const model=Symbolic.semigroupTools(SK_NUMBERS);
  for (let i=0;i<3;i++) {
    const {m,add,starts,member,limit}=model(i);
    for (let n=0;n<=limit;n++) assert.equal(member(n),n>=starts[n%m]);
    for (let a=0;a<m;a++) for (let b=0;b<m;b++) {
      const {r,carry}=add(a,b);
      assert.equal(starts[a]+starts[b],starts[r]+m*carry);
    }
  }
  assert.equal(model(0).member(6),false);
  assert.equal(model(1).member(6),true);
  assert.equal(model(0).last,model(1).last);
  assert.deepEqual([0,1,2].map(i=>model(i).symmetric),[false,true,false]);
  console.log("three semigroups, every carry and every displayed membership query");
}

{
  const inspect=Symbolic.coreHookTools(SK_NUMBERS);
  for (const steps of [[3,4],[4,6],[3,5]]) {
    for (let h=1;h<=9;h++) {
      const {ways,summands,cells}=inspect(steps,h);
      if (ways) assert.equal(summands.reduce((x,y)=>x+y,0),h);
      else {
        assert.ok(cells.flat().includes(h));
        assert.ok(steps.every(d=>!cells.flat().includes(d)));
      }
    }
  }
  assert.deepEqual(Array.from(inspect([3,4],5).cells,row=>Array.from(row)),[[5,2,1],[2],[1]]);
  assert.deepEqual(Array.from(inspect([4,6],2).beads),[2]);
  console.log("27 hook implications with direct cell counts for every counterexample");
}

{
  const {inspect,options}=Symbolic.tripleProductTools(SK_NUMBERS);
  for (const n of [12,13,14,15,16,17,18,19,42,43,85,169]) {
    const choices=options(n);
    for (let i=0;i<Math.max(1,choices.length);i++) {
      const rows=inspect(n,i,false), grown=inspect(n,i,true);
      assert.equal(rows.length,[12,15,18].includes(n)?0:2);
      rows.forEach((r,j)=>r.forEach((x,k)=>assert.equal(grown[j][k],x+1)));
      if (choices.length) {
        const {u,t}=choices[i];
        assert.deepEqual(Array.from(rows[0]),[u,2*(u+2*t),3*(u+t)]);
      }
    }
  }
  console.log("Equal-product witnesses at twelve sums, before and after translation");
}

{
  const {examples,inspect}=Symbolic.prefixPathTools(SK_NUMBERS);
  for (const lengths of examples) for (const ordered of [false,true]) {
    for (let k=0;k<=lengths.length;k++) {
      const prefix=lengths.slice(0,k), scale=2**Math.max(0,...prefix);
      let end=0;
      for (const d of prefix) {
        const width=scale/(2**d);
        end=(ordered?Math.ceil(end/width)*width:end)+width;
      }
      const rows=inspect(prefix,ordered);
      assert.equal(rows!==null,end<=scale);
      if (rows!==null) {
        assert.equal(rows.length,k);
        rows.forEach(({path},i)=>{
          assert.equal(path.length,prefix[i]);
          rows.forEach((other,j)=>{if(i!==j)assert.ok(!other.path.startsWith(path));});
          if (ordered && i) assert.ok(rows[i-1].path<path);
        });
      }
    }
  }
  assert.deepEqual(Array.from(inspect([3,1,3],false),r=>r.path),["LLL","R","LLR"]);
  console.log("Binary path construction and numeric execution for every displayed prefix");
}

{
  const {draw}=Symbolic.fairDrawTools(SK_NUMBERS);
  const single=(s)=>{
    for (let i=0;i+1<s.length;i+=2) {
      const digit=["HH","HT","TH"].indexOf(s.slice(i,i+2));
      if (digit>=0) return {value:[digit],unused:s.slice(i+2)};
    }
    return null;
  };
  for (let depth=0;depth<=6;depth++) {
    const histogram=Array(9).fill(0);
    for (let mask=0;mask<2**depth;mask++) {
      const tape=Array.from({length:depth},(_,i)=>((mask>>(depth-1-i))&1)?"T":"H").join("");
      const one=single(tape), two=one&&single(one.unused);
      const expected=two&&{value:[one.value[0],two.value[0]],unused:two.unused};
      function plain(hit) {return hit&&{value:Array.from(hit.value),unused:hit.unused};}
      assert.deepEqual(plain(draw("one",tape)),one);
      assert.deepEqual(plain(draw("twice",tape)),expected);
      const joint=draw("joint",tape);
      if (joint) {
        const [x,y]=joint.value;
        assert.ok(x>=0 && x<3 && y>=0 && y<3);
        assert.ok(tape.endsWith(joint.unused));
        histogram[3*x+y]++;
      }
    }
    assert.ok(histogram.every(n=>n===Math.floor(2**depth/9)));
  }
  const restart=draw("joint","TTTTTTHHHHT");
  assert.deepEqual(Array.from(restart.value),[0,0]);
  assert.equal(restart.unused,"T");
  console.log("Three exact coin samplers and their suffixes checked through depth six");
}

{
  const {pass,period,chains,cutoff}=Symbolic.divisorLampTools(SK_NUMBERS);
  for(const mask of [0,65535,14,23456,...Array.from({length:16},(_,i)=>1<<i)]) {
    const row=Array.from({length:16},(_,i)=>Boolean(mask&(1<<i)));
    const [encoded,step,decoded]=chains(row).map(a=>Array.from(a));
    assert.deepEqual(step,encoded.map((v,i)=>i%2?v!==encoded[(i-1)/2]:v));
    assert.deepEqual(decoded,forward(row));
    assert.deepEqual(Array.from(chains(encoded)[0]),row);
    let shared;
    for(const p of [2,3,5]) {
      const [before,after,answer]=cutoff(row,p).map(r=>Array.from(r));
      if(shared) assert.deepEqual(before,shared);
      shared=before;
      assert.deepEqual(after,before.map((x,j)=>(j+1)%p?x:x!==before[(j+1)/p-1]));
      const want=row.map((_,j)=>row.reduce((v,x,i)=>{
        const q=(j+1)/(i+1);
        return x && Number.isInteger(q) && (p===2 || (q%2 && (p===3 || q%3))) ? !v : v;
      },false));
      assert.deepEqual(answer,want);
    }
  }
  function forward(row) {
    return row.map((_,i)=>row.reduce((on,pressed,j)=>pressed&&(i+1)%(j+1)===0?!on:on,false));
  }
  for (let n=0;n<=5;n++) for (let mask=0;mask<2**n;mask++) {
    const row=Array.from({length:n},(_,i)=>Boolean(mask&(1<<i)));
    const nextRow=Array.from(pass(row));
    assert.deepEqual(nextRow,forward(row));
    assert.deepEqual(Array.from(pass(nextRow,true)),row);
  }
  for (const labels of [[],[1],[2,3,4],[4,8],[8],[9],[16]]) {
    const original=Array.from({length:16},(_,i)=>labels.includes(i+1));
    let row=original, steps=0;
    do {
      const nextRow=Array.from(pass(row));
      assert.deepEqual(nextRow,forward(row));
      row=nextRow;
      assert.ok(++steps<=8);
    } while (row.some((x,i)=>x!==original[i]));
    assert.equal(steps,period(original));
  }
  console.log("Divisibility switchboard inversion and individual first returns");
}

{
  const {counts,decode,clash,compare,reaches} = Symbolic.partitionAlphabetTools(SK_NUMBERS);
  function ways(parts,n,maxCopies) {
    if (!parts.length) return Number(n === 0);
    let sum = 0;
    for (let j = 0; j <= maxCopies && j*parts[0] <= n; j++) sum += ways(parts.slice(1),n-j*parts[0],maxCopies);
    return sum;
  }
  for (const parts of [[1,3],[1,4],[2,3]]) {
    for (const n of [2,3,4,5]) {
      const data = Array.from(counts(parts,n));
      assert.deepEqual(data,Array.from({length:n+1},(_,i) => ways(parts,i,n)));
      for (const r of [0,2,3,4]) {
        const report = Array.from(decode(r,data));
        let options = Array.from({length:2**n},(_,mask) => Array.from({length:n},(_,i) => i+1).filter(d => mask & (1<<(d-1))));
        let failed = 0;
        for (let i = 1; i <= n; i++) {
          options = options.filter(xs => ways(xs,i,r ? r-1 : n) === data[i]);
          if (!options.length) { failed = i; break; }
        }
        if (failed) { assert.equal(report[0],0); assert.equal(report[1],failed); }
        else { assert.equal(options.length,1); assert.deepEqual(report,[1,...options[0]]); }
        if (r) {
          assert.deepEqual(Array.from(compare(r,n,parts)),report);
          let ratio = parts[1]/parts[0];
          while (ratio % r === 0) ratio /= r;
          assert.deepEqual(Array.from(clash(r,parts)),ratio === 1 ? parts : []);
          assert.equal(reaches(r,parts,12),parts.some(a => {
            while (a < 12) a *= r;
            return a === 12;
          }));
        }
      }
    }
  }
  console.log("All displayed part sets, copy limits and prefixes agree with independent partition counts");
}

{
  const {least,candidates,prefix,minimum} = Symbolic.leastDivisorTools(SK_NUMBERS);
  const known = [[1,[1]], [4,[6,8]], [6,[12,32]], [8,[24,30,128]], [9,[36,256]]];
  for (const [d,all] of known) {
    assert.deepEqual(Array.from(candidates(d)).sort((a,b) => a-b),all);
    assert.equal(least(d),all[0]);
  }
  for (const [p,source] of [[2,[2,3,4,5,7,9]],[3,[2,3,5,7,8]]]) {
    for (let k = 0; k <= source.length; k++) {
      const list = source.slice(0,k);
      assert.deepEqual(Array.from(prefix(p,k)),list);
      const expected = list.reduce((a,b) => a*b,1) ** (p-1);
      if (expected <= 120) assert.equal(minimum(p,k),expected);
    }
  }
  console.log("Least divisor counts from SK candidate folds and increasing prime-power streams");
}

{
  const {inspect,factors} = Symbolic.pascalLcmTools(SK_NUMBERS);
  let row = [1];
  for (let n = 0; n <= 20; n++) {
    if ([0,5,7,8,11,14,17,20].includes(n)) {
      const gcd = (a,b) => b ? gcd(b,a%b) : a;
      const common = row.reduce((a,b) => (a/gcd(a,b))*b, 1);
      assert.equal(factors(n).reduce((a,b) => a*b,1),common);
      for (const p of [2,3,5,7]) {
        const powers = row.map(c => {
          let e = 0;
          while (c%p === 0) { c /= p; e++; }
          return e;
        });
        const highest = Math.max(...powers);
        const winners = powers.flatMap((v,k) => v === highest ? [k] : []);
        const {count,exponent,pick} = inspect(n,p);
        assert.equal(exponent,highest);
        assert.equal(count,winners.length);
        assert.deepEqual(Array.from({length:count}, (_,i) => pick(i)),winners);
        assert.equal(pick(count),null);
      }
    }
    row = [1,...row.slice(1).map((v,i) => v+row[i]),1];
  }
  console.log("SK prime profiles, rank selection and integer factors for every interactive Pascal row");
}

{
  const inspect = Symbolic.gcdAssignmentTools(SK_NUMBERS);
  for (let n = 0; n <= 6; n++) {
    for (let mask = 0; mask < 2**n; mask++) {
      const rule = Array.from({length:n}, (_,i) => Boolean(mask & (1 << i)));
      function enumerate(i, used) {
        if (i > n) return 1;
        let total = 0;
        for (let j = 1; j <= n; j++) {
          let a = i, b = j;
          while (b) [a,b] = [b,a%b];
          const slot = 1 << (j-1);
          if (rule[a-1] && !(used & slot)) total += enumerate(i+1, used | slot);
        }
        return total;
      }
      const {count, odd, fault} = inspect(rule);
      assert.equal(count,enumerate(1,0));
      assert.equal(odd,Boolean(count % 2));
      assert.equal(fault,rule.findIndex((on,i) => on !== Number.isInteger(Math.sqrt(i+1))) + 1);
    }
  }
  const squares = Array.from({length:9}, (_,i) => Number.isInteger(Math.sqrt(i+1)));
  assert.equal(inspect(squares).count,8687);
  console.log("Exact assignment totals, SK parity and the first persistent gcd discrepancy");
}

{
  const inspect = Symbolic.representativeTools(SK_NUMBERS);
  const slots = [0,1,2];
  let successes = 0;
  for (let mask = 0; mask < 512; mask++) {
    const rows = slots.map(i => slots.filter(j => mask & (1 << (3*i+j))));
    const [success, ...payload] = inspect(rows, slots);
    const hasAssignment = rows[0].some(a => rows[1].some(b =>
      a !== b && rows[2].some(c => c !== a && c !== b)));
    assert.equal(Boolean(success), hasAssignment);
    if (success) {
      assert.equal(new Set(payload).size, 3);
      payload.forEach((person,j) => assert.ok(rows[person-1].includes(j)));
      successes++;
    } else {
      assert.equal(new Set(payload).size, payload.length);
      const neighbors = new Set(payload.flatMap(i => rows[i-1]));
      assert.equal(neighbors.size, payload.length-1);
    }
  }
  assert.equal(successes,247);
  console.log("All 512 three-person choice tables give a matching or a shortage certificate");
}

{
  const inspect = Symbolic.wordRingTools(SK_NUMBERS);
  const classes = new Set();
  let complete = 0;
  for (let mask = 0; mask < 16; mask++) {
    const first = Array.from({length:4}, (_,i) => (mask >> i) & 1);
    const {letters, windows, trap} = inspect(first);
    const found = new Set(windows);
    assert.equal(found.size, letters.length);
    assert.equal(letters.length === 8, trap === null);
    if (letters.length === 8) {
      const word = letters.join("");
      classes.add(Array.from({length:8}, (_,i) => word.slice(i) + word.slice(0,i)).sort()[0]);
      complete++;
    }
    if (mask === 0) assert.deepEqual(Array.from(windows),[0,1,2,4]);
    if (mask === 15) assert.equal(letters.join(""),"11101000");
  }
  assert.equal(complete,4);
  assert.deepEqual([...classes].sort(),["00010111","00011101"]);
  console.log("All 16 local exit orders, the two universal three-letter rings and early stops");
}

{
  const {witness, alternative} = Symbolic.degreeListTools(SK_NUMBERS);
  const feasible = [true,false,true,true,true,false,false];
  const native = xs => Array.from(xs, e => Array.from(e));
  function checkEdges(edges, degrees) {
    const counts = Array(degrees.length).fill(0), pairs = new Set();
    for (const [a,b] of edges) {
      assert.ok(a >= 1 && b >= 1 && a <= counts.length && b <= counts.length && a !== b);
      const key = Math.min(a,b) + "-" + Math.max(a,b);
      assert.ok(!pairs.has(key));
      pairs.add(key); counts[a-1]++; counts[b-1]++;
    }
    assert.deepEqual(counts, Array.from(degrees));
    return pairs;
  }
  for (const [i,{degrees}] of SK_NUMBERS.degreeLists.examples.entries()) {
    const graph = witness(degrees);
    assert.equal(graph !== null, feasible[i]);
    if (graph === null) continue;
    const pairs = checkEdges(graph, degrees), alt = alternative(graph);
    if (alt) {
      const others = checkEdges(alt, degrees);
      assert.equal([...others].filter(e => !pairs.has(e)).length, 2);
    }
    if (i === 2) {
      assert.deepEqual(native(graph), [[1,2],[1,3],[4,5],[4,6],[5,6],[2,3]]);
      assert.ok(alt);
    }
  }
  assert.deepEqual(native(witness([])), []);
  console.log("SK friendship graph witnesses, failed rows and degree-preserving switches");
}

{
  const inspect = Symbolic.latticeAreaTools(SK_NUMBERS);
  const expected = [[6,6,7,19,37],[3,3,4,10,19],[10,12,12,33,64],
    [14,16,16,45,88],[16,16,16,48,96],[17,13,16,48,97]];
  assert.equal(SK_NUMBERS.latticeArea.examples.length, expected.length);
  for (const [i, [d,b,...totals]] of expected.entries()) {
    const result = inspect(i);
    assert.equal(result.doubleArea,d);
    assert.equal(result.rim,b);
    assert.equal(result.recovered,d);
    for (const [j,t] of totals.entries()) {
      assert.equal(result.scales[j].total,t);
      assert.equal(result.scales[j].interior,t-(j+1)*b);
    }
  }
  console.log("Lattice polygons, holes and recovery of area from three positive dilations");
}

{
  const tool = Symbolic.visiblePatchTools(SK_NUMBERS);
  const gcd = (a,b) => b ? gcd(b, a % b) : a;
  for (let mask=0; mask<16; mask++) {
    const result = tool.inspect(mask);
    assert.equal(result.allowed, mask !== 15);
    if (result.allowed) {
      for (const [k, cell] of result.readings.entries()) {
        const d = gcd(result.x + k % 2, result.y + Math.floor(k/2));
        assert.equal(cell.visible, d === 1);
        assert.equal(cell.visible, Boolean(mask & (1 << k)));
        assert.equal(cell.between, d-1);
      }
    }
  }
  const scattered = Array.from({length:9}, (_, k) => [2*(k % 3), 2*Math.floor(k/3)]);
  assert.equal(tool.allowed(scattered), false);
  assert.equal(tool.allowed(scattered.slice(1)), true);
  console.log("Exact visible patches, measured blockers and a mod-three obstruction");
}

{
  const inspect = Symbolic.permutationLiftTools(SK_NUMBERS);
  const polynomials = {identity:x=>x, cube:x=>x**3, shift:x=>x+3*x*x, flat:x=>x+2*x**3};
  for (const p of [2, 3]) {
    for (const {key} of SK_NUMBERS.permutationLifts.examples) {
      const f = polynomials[key], result = inspect(p, key);
      const table = Array.from({length:p*p}, (_, x) => f(x) % (p*p));
      assert.deepEqual(Array.from(result.table), table);
      assert.deepEqual(Array.from(result.probes), table.slice(0, 2*p));
      assert.deepEqual(Array.from(result.low), table.slice(0, p).map(y => y % p));
      const slopes = Array.from({length:p}, (_, a) => ((f(a+p)-f(a)) / p) % p);
      assert.deepEqual(Array.from(result.slopes), slopes);
      for (const m of [p*p, p**3, p**4]) {
        assert.equal(result.lifts, new Set(Array.from({length:m}, (_, x) => f(x) % m)).size === m);
      }
    }
  }
  console.log("Polynomial permutation lifts and all residues reconstructed from two probes per fiber");
}

{
  const inspect = Symbolic.fixedDivisorTools(SK_NUMBERS);
  const gcd = (a, b) => b ? gcd(b, a % b) : a;
  for (const example of SK_NUMBERS.fixedDivisors.examples) {
    const {coefficients, start} = example;
    const evaluate = x => {
      let term = 1, result = 0;
      for (const [k, c] of coefficients.entries()) {
        result += c * term;
        term *= x - k;
      }
      return Math.abs(result);
    };
    const expected = Array.from({length:25}, (_, i) => evaluate(i - 12)).reduce(gcd, 0);
    const answer = inspect(example);
    assert.deepEqual(Array.from(answer.magnitudes), Array.from(coefficients, (_, i) => evaluate(start + i)));
    assert.equal(answer.samples, expected);
    assert.equal(answer.weights, expected);
    assert.equal(answer.monic, coefficients.at(-1) === 1 ? expected : null);
  }
  console.log("Fixed divisors from samples, monic degree and factorial coordinates");
}

{
  const inspect = Symbolic.exactCoverTools(SK_NUMBERS);
  for (const example of SK_NUMBERS.exactCovers.examples) {
    const {rows, width} = example;
    const {counts, bound, difference} = inspect(example);
    const direct = t => rows.filter(([a, m]) => t % m === a).length;
    let period = 1;
    for (const [,m] of rows) {
      let multiple = period;
      while (multiple % m !== 0) multiple += period;
      period = multiple;
    }
    const all = Array.from({length:period}, (_, t) => direct(t));
    const i = all.findIndex(n => n !== 1);
    assert.deepEqual(Array.from(counts), Array.from({length:width}, (_, t) => direct(t)));
    assert.deepEqual(difference && Array.from(difference), i < 0 ? null : [i, all[i], 1]);
    assert.equal(bound, rows.reduce((v,[,m]) => v + m - 1, 1));
    if (i >= 0) assert.equal(example.merges.length, 0);
    for (const {m, h, phases, bases} of example.merges) {
      assert.ok(h < m && m % h === 0);
      for (let t = 0; t < m; t++) assert.equal(phases.includes(t), bases.includes(t % h));
    }
  }
  console.log("Exact covers and first counterexamples over complete periods");
}

{
  const read = Symbolic.cyclotomicTools(SK_NUMBERS);
  const expected = [-1, 1, 1, -1, -1, -2, -1, 2, -4, 4];
  assert.equal(SK_NUMBERS.cyclotomic.examples.length, expected.length);
  for (const [i, example] of SK_NUMBERS.cyclotomic.examples.entries()) {
    const [a, b] = read(example);
    assert.equal(a - b, expected[i]);
    if (example.n === 105 && example.k === 7) assert.deepEqual([a, b], [1, 3]);
  }
  console.log("Ten cyclotomic coefficients from prime-power SK descriptions");
}

{
  const tool = Symbolic.markovTools(SK_NUMBERS);
  for (const path of ["R", "LX", "L\n"]) assert.throws(() => tool.run(path), /Markov route/);
  for (const [path, wanted] of [["",[1,1,2]],["L",[1,2,5]],["LL",[1,5,13]],
      ["LR",[2,5,29]],["LLL",[1,13,34]]]) {
    const {scalar,lifted,columns} = tool.run(path);
    assert.deepEqual(Array.from(scalar),wanted);
    assert.deepEqual(Array.from(lifted),wanted);
    const [[a,c],[b,d]] = columns;
    assert.equal(a*d-b*c,1);
    assert.equal(a+d,3*wanted[2]);
    const back = tool.recover(wanted);
    assert.equal(back.root,"neck");
    assert.equal(back.path,path);
  }
  assert.equal(tool.recover([1,1,1]).root,"top");
  assert.deepEqual(Array.from(tool.recover([1,4,10]).parents, v => Array.from(v)),[[1,4,10],[1,2,4]]);
  for (const t of [[1,4,10],[0,1,1],[2,1,5]]) assert.equal(tool.recover(t).root,null);
  console.log("Five Markov routes, scalar and matrix realizations, reverse paths and rejected candidates");
}

{
  const inspect = Symbolic.powerArrivalTools(SK_NUMBERS);
  for (const n of [3,7,8,15,24,56]) {
    const a = n === 15 ? 6 : 2;
    for (const d of [2,3,4,6]) {
      const r = inspect(n,a,d);
      let x = a, first = 1;
      while (x*x % n !== x) { x = x*a % n; first++; }
      assert.deepEqual([r.first,r.target],[first,x]);
      const seen = new Map();
      x = a;
      while (!seen.has(x)) {
        seen.set(x,seen.size);
        x = Number(BigInt(x)**BigInt(d) % BigInt(n));
      }
      assert.deepEqual([r.tail,r.cycle],[seen.get(x),seen.size-seen.get(x)]);
      assert.equal(r.residual === 1,seen.has(r.target));
      if (seen.has(r.target)) assert.equal(seen.get(r.target),r.tail);
      const all = k => Array.from({length:n},(_,i) => BigInt(i)**BigInt(k)%BigInt(n))
        .every(y => y*y%BigInt(n) === y);
      let common = 1;
      while (!all(common)) common++;
      assert.equal(r.universal,common);
    }
  }
  console.log("24 repeated-power orbits, first idempotents and least common exponents");
}

{
  const tool = Symbolic.idempotentTools(SK_NUMBERS);
  const inputs = [6,10,15,1,2];
  const factors = [2,3,5];
  for (const x of inputs) {
    const pair = tool.split(30,x);
    if (x*x % 30 !== x) { assert.equal(pair,null); continue; }
    assert.ok(pair && pair[0]*pair[1] === 30);
    assert.equal(x%pair[0],0);
    assert.equal(x%pair[1],1%pair[1]);
    assert.deepEqual(Array.from(tool.make(...pair)),[x,30]);
    for (const y of inputs.filter(y => y*y % 30 === y)) {
      const expected = [1,1,1,1];
      for (const p of factors) expected[2*(x%p)+y%p] *= p;
      assert.deepEqual(Array.from(tool.blocks(30,[x,y])),expected);
    }
  }
  assert.equal(tool.make(2,4),null);
  console.log("Two modular idempotents separate prime-power factors");
}

{
  const perfect = Symbolic.perfectTools(SK_NUMBERS);
  for (const [q,n] of [[3,6],[7,28],[11,0],[15,0],[31,496]]) {
    assert.equal(perfect.build(q),n);
    if (!n) continue;
    assert.equal(perfect.back(n),q);
    const deck = Array.from({length:n-1},(_,i)=>i+1).filter(d=>n%d===0);
    const bySum = new Map();
    for (let mask=0; mask<2**deck.length; mask++) {
      const cards = deck.filter((_,i)=>mask & (1<<i)), x = cards.reduce((a,b)=>a+b,0);
      if (!bySum.has(x)) bySum.set(x,[]);
      bySum.get(x).push(cards.join(","));
    }
    const h=n/q;
    const targets = n<100 ? Array.from({length:n+2},(_,i)=>i) :
      [0,1,...Array.from({length:h},(_,i)=>[(i+1)*q-1,(i+1)*q,(i+1)*q+1]).flat()];
    for (const x of targets) {
      const actual = Array.from(perfect.selections(h,q,x),row=>row.join(",")).sort();
      assert.deepEqual(actual,(bySum.get(x)||[]).sort());
      if (actual.length===2) {
        const [left,right] = actual.map(row=>row.split(",").map(Number));
        const diff = [left.filter(d=>!right.includes(d)),right.filter(d=>!left.includes(d))]
          .sort((a,b)=>a.length-b.length);
        let j=x/q,t=0;
        while (j%2===0) { j/=2; t++; }
        const rule = perfect.exchange(q,t);
        assert.deepEqual([rule.single],diff[0]);
        assert.deepEqual(Array.from(rule.cards),diff[1]);
      }
    }
  }
  console.log("Even perfect numbers and all small divisor selections; both sides of every 496 boundary");
}

{
  const tool = Symbolic.factorialZeroTools(SK_NUMBERS);
  for (const base of [2,3,4,5,6,8,10,12,15,20,30,40,60,120]) {
    const readings = [];
    let factorial = 1n;
    for (let n=0; !readings.length || readings.at(-1)<9; n++) {
      if (n) factorial *= BigInt(n);
      let v = factorial, z=0;
      while (v%BigInt(base)===0n) { v/=BigInt(base); z++; }
      readings.push(z);
    }
    for (let target=0; target<=8; target++) {
      const answer = tool.inspect(base,target);
      assert.equal(answer.lo,readings.findIndex(v=>v>=target));
      assert.equal(answer.hi,readings.findIndex(v=>v>target));
      assert.equal(answer.before,answer.lo ? readings[answer.lo-1] : null);
      assert.equal(answer.at,readings[answer.lo]);
      const first = readings.findIndex(v=>v>0);
      const prime = Array.from({length:first-2},(_,i)=>i+2).every(d=>first%d!==0);
      assert.equal(answer.prime,prime ? first : null);
    }
  }
  console.log("All 126 public factorial fibers agree with direct factorials");
}

{
  const patience = Symbolic.patienceTools(SK_NUMBERS);
  function best(deck) {
    let length = -1, ways = 0;
    for (let mask=0; mask<2**deck.length; mask++) {
      const word = deck.filter((_,i)=>mask & (1<<i));
      if (word.some((x,i)=>i && x<=word[i-1])) continue;
      if (word.length>length) { length=word.length; ways=0; }
      if (word.length===length) ways++;
    }
    return {length,ways};
  }
  for (const sample of [[5,1,4,2,3],[2,3,1,4],[4,2,3,6,5],[2,2,2],[]]) {
    const first = patience.deal(sample), ranks = Array.from(first.ranks);
    const sparse = Array.from(patience.sparse(ranks));
    assert.equal(best(sparse).ways,first.fewest);
    assert.equal(best(ranks).ways,first.most);
    for (const word of [sample,sparse,ranks]) {
      const {positions,ranks:again} = patience.deal(word);
      const selected = Array.from(positions,i=>word[i-1]);
      assert.deepEqual(Array.from(again),ranks);
      assert.ok(positions.every((p,i) => p>=1 && p<=word.length && (!i || p>positions[i-1])));
      assert.ok(selected.every((v,i) => !i || v>selected[i-1]));
      assert.equal(selected.length,best(word).length);
    }
  }
  console.log("Patience pile certificates and both extremal decks for every public example");
}

{
  const parking = Symbolic.parkingTools(SK_NUMBERS);
  const valid = new Set();
  for (let a=1; a<=3; a++) for (let b=1; b<=3; b++) for (let c=1; c<=3; c++) {
    const prefs = [a,b,c], occupied = new Set();
    for (let j of prefs) {
      while (occupied.has(j)) j++;
      if (j<=3) occupied.add(j);
    }
    assert.equal(parking.losses(prefs),3-occupied.size);
    if (occupied.size===3) valid.add(prefs.join(","));
  }
  for (let x=0; x<=3; x++) for (let y=0; y<=3; y++) {
    const prefs = parking.decode([x,y]);
    assert.ok(valid.delete(prefs.join(",")));
    assert.deepEqual(Array.from(parking.code(prefs)),[x,y]);
  }
  assert.equal(valid.size,0);
  console.log("Parking transfer and all 16 circular codes on three cars");
}

{
  const colex = Symbolic.colexTools(SK_NUMBERS);
  const triples = [];
  for (let c=2;c<=5;c++) for (let b=1;b<c;b++) for (let a=0;a<b;a++) triples.push([a,b,c]);
  for (const q of [1,2]) {
    const counts = [0], faces = new Set();
    for (const xs of triples) {
      xs.forEach((x,j)=>faces.add(q===1 ? String(x) : xs.filter((_,i)=>i!==j).join(",")));
      counts.push(faces.size);
    }
    for (let m=0;m<=10;m++) {
      const result = colex.minimum(6,3,q,m);
      assert.deepEqual(Array.from(result.nextSet),triples[m]);
      assert.equal(colex.rank(result.nextSet),m);
      assert.equal(result.size,counts[m]);
      assert.equal(result.gain,counts[m+1]-counts[m]);
    }
    for (let s=0;s<=(q===1 ? 5 : 10);s++) {
      assert.equal(colex.capacity(6,3,q,s),counts.filter(v=>v<=s).length-1);
    }
  }
  console.log("Colex ranks, shadow minima, increments and inverse budgets");
}
{
  const chips = Symbolic.chipPathTools(SK_NUMBERS), n = 4;
  function stabilize(holes, site, count) {
    const row = Array.from({length:n}, (_,j) => Number(!holes.includes(j+1)));
    row[site-1] += count;
    while (row.some(v=>v>=2)) {
      const j = row.findIndex(v=>v>=2);
      row[j] -= 2;
      if (j>0) row[j-1]++;
      if (j<n-1) row[j+1]++;
    }
    return row.flatMap((x,j)=>x ? [] : [j+1]);
  }
  for (let mask=0; mask<16; mask++) {
    const holes = [1,2,3,4].filter(i => mask & (1<<(i-1)));
    for (let i=1; i<=n; i++) assert.deepEqual(Array.from(chips.drop(n,i,holes)),stabilize(holes,i,1));
    const delay = holes.slice(0,-1).reduce((a,b)=>a+b,0);
    assert.equal(chips.wait(holes),delay);
    for (let t=0; t<=16; t++) {
      const got = Array.from(chips.skip(n,t,holes)), k = chips.canonical(6,n,t);
      assert.deepEqual(got,stabilize(holes,1,t));
      assert.deepEqual(got,stabilize(holes,1,k));
      assert.equal(got.length<=1,t>=delay);
    }
  }
  for (const word of [[1,1],[2],[2,2],[1,3],[1,2],[3]]) {
    for (const holes of [[],[1,2,3,4],[1,3]]) {
      const got = chips.inspect(n,word,holes);
      const run = start => word.reduce((hs,i)=>stabilize(hs,i,1),start);
      assert.deepEqual(Array.from(got.onEmpty),run([1,2,3,4]));
      assert.deepEqual(Array.from(got.onStart),run(holes));
    }
  }
  console.log("Chip-firing shortcuts, canonical powers and empty-board tests");
}
{
  const twins = Symbolic.powerTwinTools(SK_NUMBERS);
  for (const hs of [[],[1,2,3],[1,2,4],[1,1,2],[1,6],[2,3]]) {
    const result = twins.make(hs), expected = [[],[]];
    for (let mask=0; mask<2**hs.length; mask++) {
      const taken = hs.filter((_,i) => mask & (1<<i));
      expected[taken.length%2].push(taken.reduce((sum,x)=>sum+x,0));
    }
    expected.forEach(xs=>xs.sort((a,b)=>a-b));
    assert.equal(JSON.stringify(result.rows), JSON.stringify(expected));
    assert.equal(result.order, hs.length);
    assert.equal(result.difference, hs.reduce((g,h,i)=>g*h*(i+1),1));
    const poly = twins.coefficients(expected);
    assert.equal(String(twins.recover(poly)), String(hs));
    const reduced = [1,-1].map(s=>poly.flatMap((v,i)=>Array(Math.max(s*v,0)).fill(i)));
    for (const rows of [expected,reduced]) for (let k=0; k<=3; k++) {
      assert.equal(String(twins.moments(rows,k)), String(rows.map(xs=>xs.reduce((a,x)=>a+x**k,0))));
    }
  }
  const other = [[0,6,11],[2,3,12]];
  assert.equal(twins.recover(twins.coefficients(other)), null);
  for (let k=0;k<=3;k++) assert.equal(String(twins.moments(other,k)),String(other.map(xs=>xs.reduce((a,x)=>a+x**k,0))));
  console.log("Matched power sums, predicted gaps and inverse shift recognition");
}
{
  const windows = Symbolic.windowFiberTools(SK_NUMBERS);
  const pairs = Array(6).fill(3), triples = [4,5,4,5,4,5];
  const cases = [[0, [[1,1,1]], null], [0, [[1,2,1]], [0,1,1]],
    [1, [[0,1,0,1]], null], [1, [[1,2,3,2]], [0,0,1,1]],
    [1, [[0,0,0,0]], [0,0,0,0]], [2, [pairs], Array(6).fill(0)],
    [3, [triples], [0,1,0,1,0,1]], [4, [pairs,triples], [0,1,0,1,0,1]],
    [4, [pairs,[4,5,4,4,4,5]], null], [3, [Array(6).fill(6)], Array(6).fill(0)]];
  for (const [index, rows, wanted] of cases) {
    const conf = windows.layouts[index], sol = windows.run(conf, rows);
    if (!wanted) { assert.equal(sol, null); continue; }
    assert.equal(String(sol.base), String(wanted));
    const circles = [];
    function enumerate(prefix, left) {
      if (prefix.length === conf.n-1) {
        const xs = [...prefix, left];
        if (conf.widths.every((k,r) => rows[r].every((y,i) => y === sum(xs,i,k)))) circles.push(xs);
        return;
      }
      for (let a = 0; a <= left; a++) enumerate([...prefix,a], left-a);
    }
    function sum(xs,i,k) { return Array.from({length:k}, (_,j) => xs[(i+j)%conf.n]).reduce((a,b)=>a+b,0); }
    enumerate([], rows[0].reduce((a,b)=>a+b,0) / conf.widths[0]);
    assert.equal(sol.count, circles.length);
    for (const i of [0,conf.n-1]) for (let k=1; k<=conf.n; k++) {
      const pred = sol.predict(i,k), values = circles.map(xs=>sum(xs,i,k));
      assert.equal(pred.low, Math.min(...values));
      assert.equal(pred.high, Math.max(...values));
      for (let x=Math.max(0,pred.low-1); x<=pred.high+1; x++) {
        assert.equal(pred.matches(x), values.filter(v=>v===x).length);
      }
    }
  }
  console.log("Cyclic windows, all compatible circles and conditional counts");
}
{
  const domino = Symbolic.dominoStripTools(SK_NUMBERS);
  const cases = [
    [[0,0,0], [3,4,6]], [[0,0,0,0], [5,9,7]], [[0,0,0,0,0], [8,11,13]],
    [[0,0,0,0,0,0], [13,20,18]], [[1,0,0,0], [0,0,0]], [[3,0,0,0], [3,3,3]],
    [[0,0,1,1,0,0], [4,6,5]], [[0,0,1,2,0,0], [0,0,1]]
  ];
  for (const [holes, counts] of cases) {
    const strip = domino.inspect(holes);
    assert.deepEqual([strip.open, strip.ring, strip.twist], counts);
    assert.equal(strip.entry(0, 0), counts[0]);
    assert.equal([0,1,2,3].reduce((s,i) => s + strip.entry(i,i), 0), strip.ring);
    assert.equal([0,2,1,3].reduce((s,j,i) => s + strip.entry(i,j), 0), strip.twist);
  }
  console.log("Domino holes, recovered boundary counts and two ways to join the ends");
}
{
  const tools = Symbolic.balanceWeightTools(SK_NUMBERS);
  for (const kit of [[1,2,3], [1,1,3], [1,3,9], [1,1,3,5]]) {
    let robust = true;
    for (let lost = -1; lost < kit.length; lost++) {
      const weights = kit.filter((_, i) => i !== lost);
      let reachable = new Set([0]);
      for (const w of weights) reachable = new Set([...reachable].flatMap(x => [x-w, x, x+w]));
      const total = weights.reduce((a, b) => a+b, 0);
      const full = reachable.size === 2*total+1;
      assert.equal(tools.complete(weights, 0), full);
      robust = robust && full;
      for (let x = 0; x <= total+1; x++) {
        const plan = tools.placement(weights, x);
        assert.equal(plan !== null, reachable.has(x));
        if (plan === null) continue;
        assert.equal(String(plan.map(([, w]) => w)), String(weights.slice().reverse()));
        assert.equal(plan.reduce((s, [side,w]) => s + {left:-w,off:0,right:w}[side], 0), x);
      }
    }
    assert.equal(tools.complete(kit, 1), robust);
  }
  console.log("Two-pan assignments and coverage after a lost weight");
}
{
  const circle=Symbolic.circleOrderTools(SK_NUMBERS);
  for (let n=1;n<=8;n++) {
    const queue=Array.from({length:n},(_,i)=>i+1);
    for (let j=1;j<=n;j++) {
      queue.push(queue.shift());
      const x=queue.shift();
      assert.equal(circle.pick(n,j),x);
      assert.equal(circle.when(n,x),j);
    }
  }
  for (let r=0;r<=4;r++) for (let x=1;x<=11;x++) {
    const expected=[];
    // Simulate every size through 160. This covers the first four for these controls.
    for (let n=Math.max(r+1,x);n<=160 && expected.length<4;n++) {
      const live=Array.from({length:n},(_,i)=>i+1);
      while (live.length>r+1) { live.push(live.shift()); live.shift(); }
      if (live[1%live.length]===x) expected.push(n);
    }
    assert.equal(String(circle.sizes(r,x,4)),String(expected));
  }
  console.log("Josephus turns, labels and inverse size families");
}
{
  const {inspect}=Symbolic.pruferTreeTools(SK_NUMBERS);
  const tests=[
    [[],[[1,2]]], [[3],[[1,3],[2,3]]],
    [[1,1,2],[[3,1],[4,1],[1,2],[2,5]]],
    [[1,2,1],[[3,1],[4,2],[2,1],[1,5]]],
    [[2,1,1],[[3,2],[2,1],[4,1],[1,5]]],
    [[5,5,5],[[1,5],[2,5],[3,5],[4,5]]],
  ];
  for (const [word,edges] of tests) {
    const tree=inspect(word);
    assert.equal(JSON.stringify(tree.edges),JSON.stringify(edges));
    assert.equal(String(tree.recovered),String(word));
    assert.equal(String(tree.degrees),Array.from({length:word.length+2},(_,i)=>
      1+word.filter(v=>v===i+1).length).join());
    const factorial=[1,1,2,6];
    const family=factorial[word.length]/tree.degrees.reduce((k,d)=>k*factorial[d-1],1);
    assert.equal(tree.family,family);
    if (word.length) assert.equal(tree.edgeCount(1,3)*word.length,
      family*word.filter(v=>v===1||v===3).length);
    else assert.equal(tree.edgeCount(1,2),1);
  }
}
{
  const {inspect}=Symbolic.hilbertFactorTools(SK_NUMBERS);
  for (const [m,p,h] of [[4,3,2],[5,2,4],[7,2,3]]) {
    for (const a of [0,1,h,h+1,8]) for (const b of [0,1,h,h+1,8]) {
      const result=inspect(m,p,a,b), expected=[];
      for (let z=0;z<=Math.min(a,b);z++) if ((a-z)%h===0 && (b-z)%h===0) {
        expected.push([...Array((a-z)/h).fill(0),...Array((b-z)/h).fill(1),...Array(z).fill(2)]);
      }
      assert.equal(result.period,h);
      assert.deepEqual(Array.from(result.rows,row=>Array.from(row)),expected);
    }
  }
  console.log("Restricted prime products, all factorizations and three order parameters");
}

const meetClocks = Symbolic.clockTools(SK_NUMBERS);
const smallClocks = [null];
for (let m = 1; m <= 4; m++) for (let a = 0; a < m; a++) smallClocks.push([a, m]);
function checkClock(inputs) {
  const output = meetClocks(inputs);
  const bound = inputs.reduce((p, c) => p * (c ? c[1] : 1), 1);
  const ticks = Array.from({length:2*bound}, (_, t) => t);
  const hits = ticks.filter(t => inputs.every(c => c && t % c[1] === c[0]));
  if (!hits.length) assert.equal(output, null);
  else assert.deepEqual(Array.from(output), [hits[0], hits[1]-hits[0]]);
}
for (const x of smallClocks) for (const y of smallClocks) checkClock([x, y]);
for (let a = 0; a < 4; a++) for (let b = 0; b < 6; b++) checkClock([[a, 4], [b, 6]]);
for (const triple of [[[1, 2], [2, 3], [1, 4]], [[1, 2], [0, 2], [1, 3]],
                      [[0, 3], [2, 3], [0, 1]], [[0, 2], [0, 3], [0, 1]],
                      [[0, 1], null, [0, 3]], [[1, 2], [1, 2], [0, 1]]]) checkClock(triple);
console.log("145 pairs of schedules and 6 triples in both forms");
{
  const {inspect, combine} = Symbolic.rationalTools(SK_NUMBERS);
  function follow(word) {
    let a = 1, b = 1;
    for (const letter of word) {
      if (letter === "L") b += a;
      else a += b;
    }
    return [a, b];
  }
  for (let a = 1; a <= 6; a++) for (let b = 1; b <= 6; b++) {
    const {word, reduced, flipped, depth} = inspect([a, b]);
    const [p, q] = follow(word);
    assert.equal(p*b, q*a);
    assert.deepEqual(Array.from(reduced), [p, q]);
    assert.deepEqual(Array.from(flipped), [q, p]);
    assert.equal(depth, word.length);
  }
  assert.throws(() => inspect([0, 1]), /positive fraction/);
  const examples = [[1, 1], [1, 2], [2, 1], [2, 3], [4, 6], [3, 2], [3, 5], [5, 3]];
  const words = examples.map(x => inspect(x).word);
  examples.forEach((x, i) => examples.forEach((y, j) => {
    assert.deepEqual(Array.from(combine(x, y)), follow(words[i] + words[j]));
  }));
  for (const embed of [n => [n+1, 1], n => [1, n+1]]) {
    for (let m = 0; m <= 3; m++) for (let n = 0; n <= 3; n++)
      assert.deepEqual(Array.from(combine(embed(m), embed(n))), embed(m+n));
  }
  console.log("36 rational paths, all 64 ordered pairs in the picker and 32 embedded sums");
}

{
  const readRoot = Symbolic.rootTools(SK_NUMBERS);
  const expected = [[1,1,3,2], [7,5,17,12], [41,29,99,70], [239,169,577,408]];
  expected.forEach((ends, n) => {
    const {a,b,c,d,e} = readRoot(n);
    assert.deepEqual([a,b,c,d], ends);
    assert.equal(e, 2*a+b);
    assert.equal(d, a+b);
    assert.equal(c+e, 3*d);
    for (let q = 1; q <= b+d; q++) {
      const p = Math.floor(a*q/b) + 1;
      assert.equal(p*d < c*q, q === b+d);
      if (q === b+d) assert.equal(p, a+c);
    }
  });
  console.log("4 SK intervals for sqrt(2), including the least interior denominators");
}

{
  const {twice, combine} = Symbolic.quadraticTools(SK_NUMBERS);
  const examples = [[0,0], [1,0], [0,1], [1,1], [2,1], [3,2], [2,3]];
  for (const p of examples) {
    const [a,b] = p;
    const [once, again] = twice(p);
    assert.deepEqual(Array.from(once), [2*b,a]);
    assert.deepEqual(Array.from(again), [2*a,2*b]);
    for (const q of examples) {
      const [c,d] = q;
      const {sum, product} = combine(p, q);
      assert.deepEqual(Array.from(sum), [a+c,b+d]);
      assert.deepEqual(Array.from(product), [a*c+2*b*d,a*d+b*c]);
    }
  }
  console.log("7 double applications, 49 sums and 49 products by both SK routes");
}

{
  const {classify, combine} = Symbolic.quadraticTools(SK_NUMBERS);
  assert.deepEqual(Array.from(combine([2,3],[2,3]).product), [22,12]);
  assert.deepEqual(Array.from(combine([1,1],[2,10]).product), [22,12]);
  for (const p of [2,3,5,7,11,13,17,19,23]) {
    const result = classify(p);
    const roots = Array.from({length:p}, (_, i) => i).filter(i => (i*i-2)%p === 0);
    assert.equal(result.prime, roots.length === 0);
    if (result.prime) continue;
    assert.deepEqual(Array.from(result.hits), [false,false,true]);
    const [a,b] = result.x, [c,d] = result.y;
    assert.deepEqual(Array.from(result.xy), [a*c+2*b*d,a*d+b*c]);
    if (p === 2) assert.deepEqual(Array.from(result.xy), [2,0]);
    else {
      assert.equal(a, roots.find(r => r%2 === 1));
      assert.equal(a+2*d, p);
      assert.equal(b, 1);
      assert.equal(c, 1);
    }
  }
  console.log("9 prime classifications and 4 SK divisibility witnesses");
}

{
  const multiply = Symbolic.signedTools(SK_NUMBERS);
  for (const [p,q,raw,trimmed] of [
    [[1,0,1,0],[0,1,1,0],[2,1,1,1],[1,0,0,0]],
    [[1,0,2,0],[0,1,1,0],[4,1,1,2],[3,0,0,1]],
    [[3,0,1,0],[3,0,0,1],[9,2,3,3],[7,0,0,0]],
    [[3,0,2,0],[3,0,0,2],[9,8,6,6],[1,0,0,0]],
    [[3,0,1,0],[1,0,2,0],[7,0,7,0],[7,0,7,0]]
  ]) {
    for (const extra of [0,1]) {
      const [a,b,c,d] = p, [e,f,g,h] = q;
      const result = multiply([a+extra,b+extra,c,d],q);
      const expected = raw.map((n,i) => n + extra*(i < 2 ? e+f : g+h));
      assert.deepEqual(Array.from(result.left), expected);
      assert.deepEqual(Array.from(result.right), expected);
      assert.deepEqual(Array.from(result.trimmed), trimmed);
    }
  }
  console.log("5 signed products in two representations and two construction orders");
}

{
  const boxes = Symbolic.boxTools(SK_NUMBERS);
  for (let n = 0; n <= 4; n++) for (let k = 0; k <= 3; k++) {
    const {rows,total} = boxes(n,k,3-k);
    let direct = 0;
    for (let word = 0; word < 3**n; word++) {
      const used = new Set();
      for (let i = 0; i < n; i++) used.add(Math.floor(word/3**i)%3);
      if (Array.from({length:k},(_,i) => i).every(i => used.has(i))) direct++;
    }
    assert.equal(total,direct);
    for (let j = 0; j <= k; j++) for (let i = 0; i <= k-j; i++) {
      const {plus,minus} = rows[j][i];
      const a = j && rows[j-1][i], b = j && rows[j-1][i+1];
      assert.equal(plus, j ? b.plus+a.minus : (3-k+i)**n);
      assert.equal(minus, j ? b.minus+a.plus : 0);
    }
  }
  console.log("20 box counts checked against assignments and every difference row");
}

{
  const periods = Symbolic.periodTools(SK_NUMBERS);
  for (const [name,expected] of Object.entries({
    binary:[2,2,6,12,30,54], two:[0,6,0,0,0,0], three:[0,0,6,0,0,0],
    larger:[0,6,6,0,0,-6], sum:[0,6,6,0,0,0]
  })) {
    const rows = periods(name);
    assert.deepEqual(Array.from(rows,row => row.first),expected);
    for (const {n,fixed,first} of rows) {
      assert.equal(fixed,rows.filter(d => n%d.n === 0).reduce((acc,d) => acc+d.first,0));
      assert.equal(first < 0 || first%n !== 0,name === "larger" && n === 6);
    }
  }
  console.log("30 period counts and inverse sums, including the rejected maximum");
}

{
  const find = Symbolic.permutationRootTools(SK_NUMBERS);
  const targets = [[1,0],[1,0,3,2],[1,2,0],[1,2,0,4,5,3],[1,0,3,4,5,2],[0,1,2,3]];
  const counts = [0,2,1,4,0,10];
  for (const [i,ex] of SK_NUMBERS.permutationRoots.examples.entries()) {
    assert.deepEqual(Array.from(find(i).target),targets[i]);
    assert.equal(ex.roots.length,counts[i]);
    const seen = new Set();
    for (let j = 0; j < counts[i]; j++) {
      const {root,result,renamed} = find(i,j);
      if (i === 1) assert.deepEqual(Array.from(renamed),Array.from(find(i,1-j).root));
      seen.add(String(root));
      assert.deepEqual(Array.from(result),targets[i]);
    }
    assert.equal(seen.size,counts[i]);
    if (!counts[i]) {
      assert.equal(find(i).source,null);
      const {result} = find(i,0,true);
      assert.deepEqual(Array.from(result),i ? [1,0,3,4,5,2,7,6,9,10,11,8] : [1,0,3,2]);
    }
  }
  console.log("17 distinct permutation roots, 2 minimal extensions, 2 phase identities");
}

{
  const mix = Symbolic.mixingRoot(SK_NUMBERS);
  for (let i = 0; i < 16; i++) {
    const input = [i>>3,(i>>2)&1,(i>>1)&1,i&1], [a,b,c,d] = input;
    const [mid,out] = mix(input);
    assert.deepEqual(Array.from(mid),[a,a,a^c^d,b^c^d]);
    assert.deepEqual(Array.from(out),[a,a,b,b]);
  }
  console.log("16 inputs of the mixing move checked after one and two steps");
  const solve = Symbolic.subtractionRootTools(SK_NUMBERS);
  let seen = 0;
  for (let d = 1; d <= 5; d++) for (let m = 2; m <= 4; m++) {
    for (let n = 10; n >= 0; n--) {
      const {target,path} = solve(d,m,n);
      const yes = d%m === 0 || n <= 2*d - d%m;
      assert.equal(path.length,yes ? m+1 : 1);
      for (let x = 0; x <= n; x++) {
        assert.equal(target[x],Math.max(0,x-d));
        if (yes) assert.equal(path[m][x],target[x]);
      }
      seen++;
    }
  }
  assert.deepEqual(Array.from(solve(3,2,5).path[1]),[0,0,1,1,2,4]);
  assert.equal(solve(3,2,6).again,3);
  console.log(seen,"SK decisions on roots of truncated subtraction and all accepted tables");
}

{
  const run = Symbolic.oneLawTools(SK_NUMBERS);
  const models = SK_NUMBERS.oneLaw.examples;
  assert.equal(models.length,7);
  assert.equal(models.filter(x => x.kind === "C4").length,3);
  for (let i = 0; i < models.length; i++) {
    const original = run(i,0).table;
    for (let o = 0; o < 4; o++) {
      const {table,rename,inverse} = run(i,o);
      for (let x = 0; x < 4; x++) {
        assert.equal(table[x][inverse[x]],o);
        for (let y = 0; y < 4; y++) {
          assert.equal(table[x][y],table[y][x]);
          assert.equal(rename[original[x][y]],table[rename[x]][rename[y]]);
          for (let z = 0; z < 4; z++)
            assert.equal(table[table[x][y]][z],table[x][table[y][z]]);
        }
      }
    }
  }
  const square = models.findIndex(x => x.slots.join() === "0321,1032,2103,3210");
  assert.equal(run(square,0).table[1][1],2);
  assert.equal(run(square,1).table[2][2],3);
  console.log("7 SK carriers, 28 addition tables and changes from the first origin");
}

{
  const {clock,compare,means} = Symbolic.midpointTools(SK_NUMBERS);
  for (const [n,m,d] of [[2,3,null],[2,4,2],[2,8,3],[3,2,null],
                          [6,2,1],[6,3,1],[3,6,null],[4,3,null]]) {
    assert.equal(means(n,m),d);
  }
  let pairs = 0;
  for (let n = 3; n <= 7; n++) for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) {
    const {hits,ends} = clock(n,x,y);
    const expected = Array.from({length:n},(_,i) => (2*i-x+n)%n);
    assert.deepEqual(Array.from(ends),expected);
    assert.deepEqual(Array.from(hits),expected.flatMap((b,i) => b === y ? [i] : []));
    pairs++;
  }
  assert.deepEqual(Array.from(compare()),["-2","1/2","1/4","-1"]);
  console.log(pairs,"clock pairs and four rational SK readings");
}

{
  const infer = Symbolic.divisorLevelTools(SK_NUMBERS);
  let tested = 0;
  for (const [key,levels] of Object.entries(SK_NUMBERS.divisorLevels.examples)) {
    const n = Number(key), d = levels.length-1;
    let m = n, exps = [], divisors = 0;
    for (let p = 2; p <= m; p++) {
      let e = 0;
      while (m%p === 0) {e++; m /= p;}
      if (e) exps.push(e);
    }
    exps.sort((a,b) => a-b);
    for (let i = 1; i <= n; i++) if (n*n%i === 0) divisors += i === n ? 1 : 2;
    for (let j = 1; j <= Math.floor(d/2); j++) {
      const prefix = levels.slice(0,j+1).map(row => row.length);
      const {first,second,square} = infer(d,prefix);
      if (second) {
        assert.notEqual(String(first),String(second));
        assert(j < Math.floor(d/2));
        for (const p of [first,second]) {
          let a = [1];
          for (const e of p) {
            const b = Array(a.length+e).fill(0);
            a.forEach((v,i) => {for (let u = 0; u <= e; u++) b[i+u] += v;});
            a = b;
          }
          assert.equal(a.length,d+1);
          assert.equal(String(a.slice(0,j+1)),String(prefix));
        }
      } else {
        assert.equal(String(first),String(exps));
        assert.equal(square,divisors);
      }
      tested++;
    }
  }
  assert.equal(tested,17);
  console.log(tested,"divisor prefixes with SK recovery and square counts");
}

{
  const run = Symbolic.orderProductTools(SK_NUMBERS);
  let pairs = 0;
  for (const [key,row] of Object.entries(SK_NUMBERS.orderProduct)) {
    const n = Number(key), xs = Object.keys(row.axis.cards).map(Number);
    let a = 0, b = 0;
    for (const x of xs) for (const y of xs) {
      const {axis,mixed,result} = run(n,x,y);
      assert.equal(axis.answer,x*y%n === 0);
      assert.equal(mixed.answer,axis.answer);
      assert.equal(result,Math.max(...xs.filter(d => x*y%d === 0)));
      a = Math.max(a,axis.path.length);
      b = Math.max(b,mixed.path.length);
      pairs++;
    }
    assert.equal(a,row.separate);
    assert.equal(b,row.joint);
    assert.equal(row.lower,1+Math.ceil(Math.log2(xs.length)));
    assert.equal(b,row.lower + Number(n === 900));
  }
  assert.equal(pairs,1265);
  console.log(pairs,"divisibility products and both decision trees");
}

{
  const run = Symbolic.factorialTools(SK_NUMBERS), actual = [5,2,7,3];
  const marks = [5,7,9];
  let cases = 0, rescued = 0;
  for (let mask = 1; mask < 8; mask++) {
    const heights = actual.map(p => marks.filter((_,i) => mask & (1<<i)).map(n => {
      let v = 0;
      for (let j = 2; j <= n; j++) for (let k = j; k%p === 0; k /= p) v++;
      return v;
    }));
    const totals = heights.map(row => row.reduce((a,b) => a+b,0));
    const freq = totals.map(v => totals.filter(w => w === v).length);
    const known = actual.map((p,i) => totals[i] && freq[i] === 1 ? p : null);
    for (let a = 0; a < 4; a++) for (let b = a+1; b < 4; b++) {
      const {rows,labels,ranks,separate,sum,product} = run(mask,a,b);
      assert.equal(JSON.stringify(rows),JSON.stringify(heights));
      assert.deepEqual(Array.from(labels),known);
      assert.deepEqual(Array.from(ranks),known.map(p => p ? [2,3,5,7].indexOf(p)+1 : null));
      const plain = known[a] && known[b] ? actual[a]+actual[b] : null;
      const tied = totals[a] > 0 && totals[a] === totals[b] && freq[a] === 2;
      assert.equal(separate,plain);
      assert.equal(sum,tied ? actual[a]+actual[b] : plain);
      assert.equal(product,known[1] && known[3] ? 12 : null);
      if (sum !== null && plain === null) rescued++;
      cases++;
    }
  }
  assert.equal(rescued,4);
  console.log(cases,"pairs of anonymous primes,",rescued,"resolved together");
}

{
  const run = Symbolic.symmetricTools(SK_NUMBERS);
  let count = 0;
  for (const [x,y,last] of [[0,0,4],[0,1,4],[0,2,4],[1,1,5],[1,2,5],[2,2,4],[1,3,3],[2,3,3]]) {
    for (let n = 0; n <= last; n++) {
      const {d,next} = run(x+y,x*y,n);
      const a = x**n, b = y**n;
      assert.equal(d,(x-y)**2);
      assert.deepEqual([...next],[a+b,a*b,(a-b)**2]);
      count++;
    }
  }
  console.log(count,"symmetric cards raised with SK");
}

{
  const rp = Symbolic.residuePairTools(SK_NUMBERS);
  let count = 0;
  for (const [m,coarse,local] of [[5,15,15],[6,18,18],[8,28,36],[12,48,60],[18,108,135]]) {
    const groups = rp.groups(m), classes = new Set(), all = new Set();
    assert.equal(groups.length,coarse);
    for (const [key,pairs] of groups) for (const [x,y] of pairs) {
      const {sum,product,picks,minimum} = rp.observe(m,x,y);
      assert.equal([sum,product].join(","),key);
      assert.equal(sum,(x+y)%m);
      assert.equal(product,(x*y)%m);
      assert.equal(minimum,x);
      const parts = rp.components(m);
      for (const [i,{p,e,q}] of parts.entries()) {
        const rank = z => {
          let r = 0;
          for (let j = 0; j < e; j++) { r = r*p + z%p; z = Math.floor(z/p); }
          return r;
        };
        assert.equal(picks[i],rank(x) <= rank(y) ? x%q : y%q);
      }
      classes.add([sum,...picks].join(","));
      all.add([sum,minimum].join(","));
      count++;
    }
    assert.equal(classes.size,local);
    assert.equal(all.size,m*(m+1)/2);
  }
  console.log(count,"residue pairs observed by SK");
}

{
  const cs = Symbolic.consecutiveTools(SK_NUMBERS);
  let count = 0, restarts = 0;
  for (const n of [...Array.from({length:45},(_,i) => i+1),48,64,80,100,120]) {
    const rows = cs.runs(n), spans = [];
    for (let a=1; a<=n; a++) {
      let sum = 0;
      for (let k=1; sum<n; k++) {
        sum += a+k-1;
        if (sum === n) spans.push(a+","+k);
      }
    }
    assert.deepEqual(Array.from(rows,r => r.a+","+r.k).sort(),spans.sort());
    if (n <= 15) assert.equal(cs.roof(n,rows.map(r=>r.d)),cs.longest(n));
    const xs = [], ys = [];
    let result = null;
    for (let i=0; !result && i<10; i++) {
      xs.push(cs.longest(n*2**i));
      result = cs.decode(xs);
    }
    assert.ok(result);
    if (result.kind === "tail") {
      restarts++;
      assert.equal(xs[0]*2**(xs.length-1),result.n);
      for (let i=1; !cs.decode(xs,ys) && i<=8; i++) ys.push(cs.longest(n*3**i));
    }
    const answer = cs.decode(xs,ys);
    assert.equal(answer.kind,"exact");
    assert.equal(answer.n,n);
    count++;
  }
  console.log(count,"consecutive sum puzzles,",restarts,"tripling restarts");
}

{
  const create = Symbolic.coinTools(SK_NUMBERS);
  let count = 0, isolated = 0;
  for (const coins of [[3,8,10],[4,7],[1,4,5],[4,7,9],[4,6]]) {
    const {b,dual,query} = create(coins);
    function direct(values) {
      const dp = [0];
      for (let i=1; i<=6*b; i++) {
        const usable = values.filter(a => a <= i && dp[i-a] !== null);
        dp.push(usable.length ? 1+Math.min(...usable.map(a => dp[i-a])) : null);
      }
      return dp;
    }
    const left = direct(coins), right = direct(dual);
    for (let h=1; h<=6; h++) for (let n=0; n<=b*h; n++) {
      for (const flip of [false,true]) {
        const {d,cost,other,relevant,fit} = query(n,h,flip);
        assert.equal(d,b*h-n);
        assert.equal(cost,(flip ? right : left)[n]);
        assert.equal(other,(flip ? left : right)[d]);
        assert.equal(fit,cost !== null && cost <= h);
        assert.equal(fit,other !== null && other <= h);
        assert.equal(fit,relevant.some(([x,y]) => x <= n && y <= d));
        if (!fit && cost !== null && other !== null) isolated++;
        count++;
      }
    }
  }
  console.log(count,"coin queries,",isolated,"separately possible but incompatible");
}

{
  const run = Symbolic.fibonacciTools(SK_NUMBERS);
  const inputs = [...Array(28).keys(),89,116,377];
  const best = Array.from({length:755},() => [Infinity,0]);
  best[0] = [0,1];
  for (let u=1,v=2; u<best.length; [u,v]=[v,u+v]) {
    for (let n=u; n<best.length; n++) {
      const [k,m] = best[n-u], [l,c] = best[n];
      if (k+1 <= l) best[n] = [k+1,m + (k+1 === l ? c : 0)];
    }
  }
  for (const x of inputs) for (const y of inputs) {
    const {weights,z,ways,rows} = run(x,y);
    assert.deepEqual([z.length,ways],best[x+y]);
    assert.ok(z.every((u,i) => !i || u-z[i-1] >= 2));
    assert.equal(new Set(rows.map(r => r.join(","))).size,ways);
    for (const r of rows) {
      assert.equal(r.length,z.length);
      assert.ok(r.every((u,i) => !i || u>=r[i-1]));
      assert.equal(r.reduce((n,i) => n+weights[i],0),x+y);
    }
  }
  console.log(inputs.length**2,"Fibonacci sums, minimum lengths and all ties");
}

{
  const {check,examine} = Symbolic.schurTools(SK_NUMBERS);
  for (const a of [true,false]) for (const b of [true,false]) for (const c of [true,false])
    assert.equal(check(a,b,c),!(a && b && c));
  for (const [k,n,size] of [[2,4,1],[3,13,3],[4,44,273]]) {
    const group = SK_NUMBERS.schur.cases[k], seen = new Set();
    assert.equal(group.boxes.length,k === 4 ? 42 : 1);
    let uses = 0;
    for (let ix=0;ix<group.boxes.length;ix++) {
      const x = examine(k,ix);
      assert.equal(x.n,n);
      uses += x.checks;
      let rows = [""];
      for (const col of x.cells) rows = rows.flatMap(r=>Array.from(col,c=>r+c));
      assert.equal(rows.length,x.count);
      for (const r of rows) {
        assert.equal(r.length,n);
        assert.ok(!seen.has(r));
        seen.add(r);
        for (let i=1;i<=n;i++) for(let j=i;i+j<=n;j++)
          assert.ok(r[i-1] !== r[j-1] || r[j-1] !== r[i+j-1]);
        for (const c of x.colors) {
          const [a,b] = x.block(r,c);
          assert.equal(a+b,n+1);
          assert.equal(r[a-1]+r[b-1],c+c);
        }
      }
    }
    assert.equal(uses,group.checks);
    assert.equal(seen.size,size);
    console.log(k,"Schur colors,",size,"rows,",uses,"SK truth-table uses");
  }
}

{
  const run = Symbolic.intervalTools(SK_NUMBERS);
  let count = 0;
  for (const [n, example] of Object.entries(SK_NUMBERS.stepIntervals.examples)) {
    const k = Math.floor(Math.log2(+n));
    assert.equal(Object.keys(example.paths).length, 2**k - k);
    const ends = new Set();
    for (let length=k; length<2**k; length++) {
      const frames = run(+n, length);
      assert.equal(frames.length, length+1);
      assert.equal(frames.at(-1).text, n);
      assert.ok(frames.slice(0,-1).every(f => /\[D\(.+\)\]/.test(f.text)));
      ends.add(frames.at(-1).term);
      count++;
    }
    assert.equal(ends.size, 1);
  }
  assert.equal(count, 63);
  console.log(count, "ordinary SK paths with no missing lengths");
}

{
  const run = Symbolic.chainTools(SK_NUMBERS);
  const counts = {4:[3,2,2],6:[5,3,3],8:[4,3,3],15:[6,5,5],31:[7,7,7],
                  89:[9,9,9],128:[10,7,7],255:[12,10,10],395:[13,12,11]};
  assert.deepEqual(Object.keys(SK_NUMBERS.chains.examples),Object.keys(counts));
  for (const [n,lengths] of Object.entries(counts)) {
    for (const mode of [0,1,2]) {
      const {rows,result,width} = run(+n,mode);
      assert.equal(result,+n);
      assert.equal(width,mode === 2 ? 3 : 2);
      assert.equal(rows.length-1,lengths[mode]);
      for (const [t,row] of rows.entries()) {
        if (t && !mode) assert.notEqual(row.i,row.j);
        if (t) assert.equal(row.state[row.d],rows[t-1].state[row.i]+rows[t-1].state[row.j]);
        assert.equal(row.state.length,width);
      }
      if (+n === 395 && mode === 2) {
        assert.deepEqual(Array.from(rows[4].state),[8,16,1]);
        assert.ok(rows[4].live.every(Boolean));
      }
    }
  }
  console.log(27,"addition programs in two or three slots");
}

{
  const reader = Symbolic.fractionTools(SK_NUMBERS);
  const {samples,targets} = SK_NUMBERS.unitFractions;
  for (const [n,{es,ratios}] of Object.entries(samples)) {
    const direct = [];
    for (let x = +n+1; x <= 2*n; x++) {
      if (n*x % (x-n) === 0) direct.push([x,n*x/(x-n)]);
    }
    assert.equal(reader.count(es),direct.length);
    assert.deepEqual(Array.from(ratios,([c,a,b]) => {
      assert.equal(c*a*b,+n);
      return [reader.side(c,a,b),reader.side(c,b,a)];
    }),direct);
  }
  for (const [h,{n,es}] of Object.entries(targets)) {
    assert.equal(reader.count(es),+h);
    assert.equal(es.reduce((v,e,i) => v*[2n,3n,5n,7n,11n][i]**BigInt(e),1n).toString(),n);
  }
  assert.equal(targets[121].n,(2n**120n).toString());
  assert.equal(targets[122].n,"1680");
  console.log(Object.keys(samples).length,"unit fractions and",Object.keys(targets).length,"exact counts");
}

{
  const triangles = Symbolic.triangleTools(SK_NUMBERS);
  const {trees,examples} = SK_NUMBERS.pythagorean;
  assert.equal(examples.length,23);
  for (const row of examples) {
    for (const [i,tree] of trees.entries()) {
      const word = row.words[i];
      assert.equal(triangles.depth(word),word.length);
      for (let j=0; j<=word.length; j++) {
        const prefix = word.slice(0,j);
        const {pair:[u,v],sides} = triangles.run(tree,prefix);
        const [x,y,z] = sides;
        assert.equal(x*x+y*y,z*z);
        assert.equal(x,u*(u+2*v));
        assert.equal(y,2*v*(u+v));
        const expected = examples.find(other => other.words[i] === prefix);
        assert.deepEqual(sides,expected.sides);
      }
    }
  }
  assert.deepEqual(Array.from(triangles.run("LMR","111").sides),[9,40,41]);
  assert.deepEqual(Array.from(triangles.run("DAQ","111").sides),[17,144,145]);
  console.log(3*examples.length,"triangle routes, lengths and all prefixes");
}

{
  const sigma = Symbolic.sigmaTools(SK_NUMBERS);
  for (const [sum,rows] of Object.entries(SK_NUMBERS.sigma.examples)) {
    const expected = [];
    for (let n=1; n<=+sum; n++) {
      let total = 0;
      for (let i=1; i<=n; i++) if (n%i === 0) total += i;
      if (total === +sum) expected.push(n);
    }
    assert.deepEqual(Array.from(rows,row => {
      const result = sigma.inspect(row);
      assert.equal(result.sum,+sum);
      assert.equal(result.n,row.n);
      return result.n;
    }),expected);
  }
  for (let i=0; i<729; i++) {
    const counts = Array.from({length:6},(_,j) => Math.floor(i/3**j)%3);
    const k = counts.indexOf(0);
    const ok = k >= 0 && counts.every((v,j) => v === (j < k ? 1 : 0));
    assert.equal(sigma.exponent(counts),ok ? 2**k-1 : null);
  }
  assert.equal(sigma.exponent([1,1,11,0,0,0]),null);
  console.log("13 divisor sums and 729 multiplicity vectors");
}

{
  const practical = Symbolic.practicalTools(SK_NUMBERS);
  let checked = 0;
  for (const n of Object.keys(SK_NUMBERS.practical.examples).map(Number)) {
    for (const r of [1,2]) {
      const test = practical.prepare(n,r);
      const sums = new Set([0]);
      for (let d=1; d<=n; d++) if (n%d === 0) {
        for (let i=0; i<r; i++) for (const x of [...sums]) sums.add(x+d);
      }
      let gap = 1;
      while (sums.has(gap)) gap++;
      assert.equal(test.u,gap-1);
      assert.equal(test.total,Math.max(...sums));
      assert.equal(test.prefix(gap),null);
      for (let x=0; x<=test.total+1; x++) {
        const result = test.solve(x);
        assert.equal(result !== null,sums.has(x));
        assert.equal(test.can(x),sums.has(x));
        if (result) {
          const {items} = result;
          assert.equal(items.reduce((a,b) => a+b,0),x);
          assert.ok(items.every(d => d>0 && n%d === 0 && items.filter(t => t === d).length<=r));
        }
        checked++;
      }
    }
  }
  const seventy = practical.prepare(70,1);
  assert.equal(seventy.prefix(5),null);
  assert.deepEqual(Array.from(seventy.solve(18).items).sort((a,b) => a-b),[1,7,10]);
  console.log(checked,"divisor targets including gaps and later solutions");
}

const pt = Symbolic.partitionTools(SK_NUMBERS);
let partitionsChecked = 0;
function doublePartitions(m) {
  if (!m) return 1;
  return doublePartitions(m-1) + (m % 2 ? 0 : doublePartitions(m/2));
}
for (let n = 0; n <= 10; n++) {
  const all = [];
  function enumerate(remaining, max, parts) {
    if (!remaining) all.push(parts);
    for (let d = Math.min(remaining, max); d; d--)
      enumerate(remaining-d, d, [...parts, d]);
  }
  enumerate(n, n, []);
  assert.equal(pt.total(n), all.length);
  const familySizes = new Map();
  for (const p of all) {
    const odd = pt.transform(p, "odd"), packed = pt.transform(p, "pack");
    assert.ok(odd.every(d => d % 2 === 1));
    familySizes.set(String(odd), (familySizes.get(String(odd)) || 0) + 1);
    assert.equal(new Set(packed).size, packed.length);
    for (const q of [odd, packed]) assert.equal(q.reduce((x, y) => x+y, 0), n);
    if (p.every(d => d % 2)) assert.equal(String(odd), String(p));
    if (new Set(p).size === p.length) assert.equal(String(packed), String(p));
    assert.equal(String(pt.transform(p, "odd", "pack")), String(packed));
    assert.equal(String(pt.transform(p, "pack", "odd")), String(odd));
    partitionsChecked++;
  }
  for (const [key, count] of familySizes) {
    const parts = key ? key.split(",") : [];
    let predicted = 1;
    for (const d of new Set(parts)) predicted *= doublePartitions(parts.filter(x => x === d).length);
    assert.equal(count, predicted);
  }
  if (n === 9) assert.equal([...familySizes.values()].sort((a, b) => a-b).join(","), "1,1,2,2,4,4,6,10");
}
console.log(partitionsChecked, "integer partitions with both compositions");
let forwardRuns = 0;
for (const [weights, last] of [[[5, 8], 67], [[3, 4], 5], [[3, 4, 5], 14], [[4, 6], 14]]) {
  const ways = Array(last+1).fill(0);
  ways[0] = 1;
  for (const d of weights) for (let j = d; j <= last; j++) ways[j] += ways[j-d];
  for (let j = 0; j <= last; j++) {
    assert.equal(Symbolic.forward(SK_NUMBERS, weights, j), ways[j]);
    forwardRuns++;
  }
}
console.log(forwardRuns, "SK counts of nonnegative representations");
let euclidRuns = 0;
for (let a = 0; a <= SK_NUMBERS.euclid.limit; a++) {
  for (let b = 0; b <= SK_NUMBERS.euclid.limit; b++) {
    let gcd = Math.max(a, b);
    while (gcd && (a % gcd || b % gcd)) gcd--;
    const cert = Symbolic.euclid(SK_NUMBERS, a, b);
    assert.equal(cert.d, gcd);
    assert.ok(a*cert.x + b*cert.y === gcd);
    for (const c of [0, 1, 4, 6, 31]) {
      const answer = Symbolic.euclid(SK_NUMBERS, a, b, c);
      assert.equal(answer !== null, gcd ? c % gcd === 0 : c === 0);
      if (answer) {
        assert.equal(answer.d, gcd);
        assert.ok(a*answer.x + b*answer.y === c);
      }
      euclidRuns++;
    }
  }
}
console.log(euclidRuns, "integer equations with signed SK witnesses or rejection");
for (const [i, row] of SK_NUMBERS.primes.examples.entries()) {
  const n = row.blocks.reduce((a, [p, e]) => a * p ** e, 1);
  const isSum = k => {
    for (let x = 0; x*x <= k; x++) if (Number.isInteger(Math.sqrt(k-x*x))) return true;
    return false;
  };
  let m = 1;
  while (m <= n && !isSum(n*m)) m++;
  const [x, y] = row.pair;
  assert.equal(x*x + y*y, n*m);
  assert.equal(Symbolic.primeReading(SK_NUMBERS, i, 0).answer, n);
  assert.equal(Symbolic.primeReading(SK_NUMBERS, i, 1).answer, m);
}
console.log("Two SK readings of", SK_NUMBERS.primes.examples.length, "prime factorizations");
const ties = SK_NUMBERS.ties.scores.map((expected, i) => {
  const scores = Symbolic.tiedOne(SK_NUMBERS, i);
  assert.equal(String(scores), String(expected));
  return scores;
});
assert.equal(String(ties[0].slice(0, 2)), String(ties[1].slice(0, 2)));
assert.ok(ties[0][2] > ties[0][3] && ties[1][2] < ties[1][3]);
console.log("Two equal-cost ones reverse the cheaper grouping");
for (let k = 0; k <= 8; k++) {
  assert.equal(String(Symbolic.reuseOne(SK_NUMBERS, 0, k)), String([3+82*k, 79+8*k]));
  assert.equal(String(Symbolic.reuseOne(SK_NUMBERS, 1, k)), String([3+17*k, 14+73*k]));
}
console.log("36 SK readings in two repeated contexts");

let decisions = 0;
assert.equal(Object.keys(SK_NUMBERS.tests).length, 16);
for (const bits of Object.keys(SK_NUMBERS.tests)) {
  for (let m = 0; m <= limit; m++) {
    for (let n = 0; n <= limit; n++) {
      const run = Symbolic.logic(SK_NUMBERS, bits, m, n);
      assert.equal(run.answer, +bits[(m ? 2 : 0) + (n ? 1 : 0)]);
      decisions++;
    }
  }
}
console.log(decisions, "two-input tests");
