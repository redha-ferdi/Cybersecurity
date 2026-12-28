/* Author: Redha Ferdi | Brand: pinkred | 2026
   Minimal DOM contract test, not a browser-rendering test. */
const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm"),path=require("node:path");
const root=path.resolve(__dirname,"..");
const report=JSON.parse(fs.readFileSync(path.join(root,"12-pinkred-SIEM-Simulator/reports/sample-report.json")));
class Element {
  constructor(tag){this.tagName=tag;this.children=[];this.handlers={};this.textContent="";this.value="";this.hidden=false}
  replaceChildren(...v){this.children=v}
  append(...v){this.children.push(...v)}
  setAttribute(k,v){this[k]=v}
  addEventListener(k,v){this.handlers[k]=v}
  scrollIntoView(){}
  click(){if(this.handlers.click)this.handlers.click()}
}
const nodes=new Map();
const get=id=>{if(!nodes.has(id))nodes.set(id,new Element(id));return nodes.get(id)};
get("data").textContent=JSON.stringify(report);
const document={getElementById:get,createElement:tag=>new Element(tag)};
vm.runInNewContext(fs.readFileSync(path.join(root,"13-pinkred-SOC-Dashboard/static/app.js"),"utf8"),{document,Blob,URL,setTimeout});
assert.equal(get("events").textContent,100);
assert.equal(get("alerts").textContent,8);
assert.equal(get("high").textContent,3);
assert.equal(get("rows").children.length,8);
get("severity").value="high";get("severity").handlers.change();
assert.equal(get("rows").children.length,3);
get("search").value="does-not-exist";get("search").handlers.input();
assert.equal(get("rows").children.length,0);
assert.equal(get("empty").hidden,false);
get("reset").handlers.click();
assert.equal(get("rows").children.length,8);
get("rows").children[0].children[5].children[0].handlers.click();
assert.equal(get("detail").hidden,false);
assert.equal(get("evidence").children.length,5);
get("close").handlers.click();assert.equal(get("detail").hidden,true);
get("export").handlers.click();
console.log("Dashboard DOM contract: 11 assertions passed (simulated DOM).");
