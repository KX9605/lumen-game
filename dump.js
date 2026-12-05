const vm=require('vm'),fs=require('fs');
const stub=()=>new Proxy(function(){},{get:(t,k)=>{if(k==='width'||k==='height'||k==='offsetHeight')return 100;if(k===Symbol.toPrimitive)return()=>0;return stub()},apply:()=>stub(),set:()=>true});
const sb={console,document:{getElementById:()=>stub(),createElement:()=>stub(),addEventListener(){},body:stub()},window:{},localStorage:{getItem:()=>null,setItem(){}},navigator:{},location:{hash:''},innerWidth:390,innerHeight:800,devicePixelRatio:2,addEventListener(){},requestAnimationFrame(){},setTimeout(){}};
sb.window=sb;const ctx=vm.createContext(sb);
vm.runInContext(fs.readFileSync('/tmp/lumen.js','utf8'),ctx);
const N=+process.argv[2]||80;
const out=vm.runInContext(`JSON.stringify(Array.from({length:${N}},(_,i)=>{const g=gen(i+1);return{C:g.C,R:g.R,t:g.t.map(a=>[a.m,a.s,a.per,a.src?1:0])}}))`,ctx);
fs.writeFileSync('/tmp/levels.json',out);console.log('dumped',N);
