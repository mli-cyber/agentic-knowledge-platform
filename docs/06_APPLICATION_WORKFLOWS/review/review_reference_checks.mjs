// Design-only reference oracle. No services, credentials, dependencies or workflow execution.
// Reproduce: node review_reference_checks.mjs
import { readFileSync } from "node:fs";
function reference(c){
  if(c.kind==="truth"){const v={F:0,U:1,T:2},w=["F","U","T"];return {and:w[Math.min(v[c.a],v[c.b])],or:w[Math.max(v[c.a],v[c.b])]};}
  if(c.kind==="not")return ({T:"F",F:"T",U:"U"})[c.a];
  if(c.kind==="ratio"){if(!Number.isSafeInteger(c.n)||!Number.isSafeInteger(c.d)||c.n<0||c.d<=0||c.n>c.d)return "U";const n=BigInt(c.n),d=BigInt(c.d);if(c.basis==="exact")return 100n*n<90n*d?"T":"F";if(c.basis==="rounded_tenth_half_up"){const tenths=(2000n*n+d)/(2n*d);return tenths<900n?"T":"F";}throw Error("unknown basis");}
  if(c.kind==="coverage"){if(new Set(c.needs.map(n=>n.key)).size!==c.needs.length)return {valid:false};const app=c.needs.filter(n=>n.app==="T");const supported=app.filter(n=>n.state==="SUPPORTED").length,applicable=app.length;return {valid:true,supported,applicable,ratio:c.inventory==="KNOWN"&&!c.needs.some(n=>n.app==="U")&&applicable>0?supported/applicable:null};}
  if(c.kind==="date"){const t=new Date(c.end+"T00:00:00Z");t.setUTCDate(t.getUTCDate()+c.days);return t.toISOString().slice(0,10);}
  throw Error("unknown kind");
}
function run(cases){return cases.map(c=>{const observed=reference(c);return {key:c.key,expected:c.expected,observed,match:JSON.stringify(c.expected)===JSON.stringify(observed)}})}
const fixture = JSON.parse(readFileSync(new URL("./reference_cases.json", import.meta.url), "utf8"));
const results = run(fixture.cases);
const matched = results.filter(x => x.match).length;
console.log(JSON.stringify({matched,total:results.length,failures:results.filter(x=>!x.match)},null,2));
if (matched !== results.length) process.exitCode = 1;
