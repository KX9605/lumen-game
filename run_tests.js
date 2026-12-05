// Usage: node run_tests.js [path-to-html]   (defaults to lumen_v0.9.7_source.html next to this file)
// Loads the game script in Node with a stubbed browser and runs the built-in self-tests (hash #test).
const vm=require('vm'),fs=require('fs'),path=require('path');
const file=process.argv[2]||path.join(__dirname,'lumen_v0.9.7_source.html');
const js=fs.readFileSync(file,'utf8').match(/<script>([\s\S]*?)<\/script>/)[1];
const stub=()=>new Proxy(function(){},{get:(t,k)=>{if(k==='width'||k==='height'||k==='offsetHeight')return 100;if(k===Symbol.toPrimitive)return()=>0;return stub()},apply:()=>stub(),set:()=>true});
const logs=[];
const sb={console:{log:(...a)=>logs.push(a.join(' '))},document:{getElementById:()=>stub(),createElement:()=>stub(),addEventListener(){},body:stub()},
 window:{},localStorage:{getItem:()=>null,setItem(){}},navigator:{},location:{hash:'#test'},innerWidth:390,innerHeight:800,devicePixelRatio:2,
 addEventListener(){},requestAnimationFrame(){},setTimeout(){},clearTimeout(){},Math,JSON,Object,Array,Set,Number,String};
sb.window=sb;
try{vm.runInNewContext(js,sb,{timeout:60000});const out=logs.join('\n');console.log(out||'NO OUTPUT');console.log(/FAIL/.test(out)?'RESULT: FAILURES':'RESULT: ALL PASS')}
catch(e){console.log('ERROR',e.message)}
