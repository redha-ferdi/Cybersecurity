/* Author: Redha Ferdi | Brand: pinkred */
"use strict";
const report=JSON.parse(document.getElementById("data").textContent);
const $=id=>document.getElementById(id);
const events=new Map(report.events.map(e=>[e.event_id,e]));
let filtered=[];
function el(tag,text,cls){const node=document.createElement(tag);node.textContent=text;if(cls)node.className=cls;return node;}
function bars(node,items){node.replaceChildren();const max=Math.max(1,...items.map(x=>x[1]));for(const [name,v] of items){const row=el("div","","bar-row");const prog=document.createElement("progress");prog.max=max;prog.value=v;prog.setAttribute("aria-label",name);row.append(el("span",name),prog,el("span",v));node.append(row);}}
$("events").textContent=report.event_count;
$("alerts").textContent=report.alert_count;
$("high").textContent=report.severity_counts.high||0;
$("sources").textContent=Object.keys(report.source_counts).length;
if(report.events.length)$("period").textContent="Corpus synthétique · "+report.events[0].timestamp+" — "+report.events.at(-1).timestamp;
const sources=Object.entries(report.source_counts).sort((a,b)=>b[1]-a[1]);
bars($("sourcechart"),sources);
const timeline={};for(const a of report.alerts){const k=a.timestamp.slice(11,16);timeline[k]=(timeline[k]||0)+1;}
bars($("timeline"),Object.entries(timeline).sort());
for(const [name] of sources){const o=el("option",name);o.value=name;$("source").append(o);}
function showDetail(a){$("detail").hidden=false;$("detailtitle").textContent=a.alert_id+" · "+a.title;$("detaildesc").textContent=a.description+" · "+(a.mitre||"ATT&CK non attribué")+" · Validation humaine requise.";const host=$("evidence");host.replaceChildren();for(const id of a.event_ids){const e=events.get(id);if(!e)continue;const box=el("article","");box.append(el("strong",id+" · "+e.timestamp+" · "+e.host),el("p",e.source+" | "+e.user+" | "+e.source_ip+" | "+e.event_type+" | "+e.message));host.append(box);} $("detail").scrollIntoView({block:"start"});}
function update(){const q=$("search").value.trim().toLowerCase(),sev=$("severity").value,src=$("source").value;filtered=report.alerts.filter(a=>(!sev||a.severity===sev)&&(!src||a.source===src)&&(!q||[a.rule_id,a.alert_id,a.title,a.user,a.source_ip,a.host,a.source,...a.event_ids].join(" ").toLowerCase().includes(q)));const tbody=$("rows");tbody.replaceChildren();$("shown").textContent=filtered.length+" / "+report.alert_count+" alertes";$("empty").hidden=filtered.length>0;
for(const a of filtered){const tr=el("tr","");tr.append(el("td",a.timestamp.slice(11,19)));const rule=el("td",a.title);rule.append(el("small",a.rule_id+" · "+(a.mitre||"Non attribué")));tr.append(rule,el("td",a.severity==="high"?"Élevée":"Moyenne",a.severity));const user=el("td",a.user);user.append(el("small",a.source_ip));tr.append(user,el("td",a.source));const cell=el("td","");const button=el("button",a.count+" événement(s)");button.addEventListener("click",()=>showDetail(a));cell.append(button);tr.append(cell);tbody.append(tr);}}
for(const id of ["search","severity","source"])$(id).addEventListener(id==="search"?"input":"change",update);
$("reset").addEventListener("click",()=>{$("search").value="";$("severity").value="";$("source").value="";$("detail").hidden=true;update();});$("close").addEventListener("click",()=>$("detail").hidden=true);
$("export").addEventListener("click",()=>{const blob=new Blob([JSON.stringify({brand:"pinkred",author:"Redha Ferdi",synthetic:true,alerts:filtered},null,2)],{type:"application/json"});const url=URL.createObjectURL(blob);const a=el("a","");a.href=url;a.download="pinkred-soc-alerts.json";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);});
update();
