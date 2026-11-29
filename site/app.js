"use strict";
const $ = id => document.getElementById(id);
const markets = {mini_game:"小程序游戏",casual_mobile:"休闲手游",steam:"Steam 游戏",indie_discovery:"独立原型（观察）",mixed:"跨市场"};
const titles = {overview:["行业首页","每日行业动态"],news:["行业资讯","按市场、日期和来源阅读"],discover:["新游发现","新品、测试与独立原型"],market:["市场行情","真实快照积累后再展示趋势"],sources:["数据来源","来源状态与采集边界"]};
let state = {view:"overview",market:"all",query:"",date:"latest",source:"all",limit:30,data:null};
function el(tag, text, cls){const x=document.createElement(tag);if(text!==undefined)x.textContent=text;if(cls)x.className=cls;return x}
function link(url, label){try{const u=new URL(url);if(!["http:","https:"].includes(u.protocol))return el("span","无效链接");const a=el("a",label);a.href=u.href;a.target="_blank";a.rel="noopener noreferrer";return a}catch{return el("span","无效链接")}}
function marketMatch(m){return state.market==="all"||state.market===m||(state.market==="steam"&&m==="indie_discovery")}
function match(x){return JSON.stringify(x).toLowerCase().includes(state.query.toLowerCase())}
function day(value){return String(value||"").slice(0,10)}
function urlWords(value){try{return decodeURIComponent(new URL(value).pathname.split("/").filter(Boolean).pop()||"").replace(/\.html?$/i,"").replace(/[-_]+/g," ").trim()}catch{return ""}}
function classify(row){const words=urlWords(row.canonical_url).toLowerCase();if(/podcast|subscribe|nominate|community awards|sponsored|job openings|hiring/.test(words))return "其他动态";if(row.source_id==="itch")return "独立原型";if(/soft launch|limited test|testing|new game|release|launch/.test(words))return "新品与测试";if(/revenue|download|chart|ranking|data digest|sales|million|billion/.test(words))return "市场与数据";if(/monetiz|advertis|settlement|policy|app store|acquisition/.test(words))return "发行与商业化";return "行业动态"}
function setOptions(select, options, value){select.replaceChildren();for(const [key,label] of options){const o=el("option",label);o.value=key;select.append(o)}select.value=options.some(([key])=>key===value)?value:"all"}
function filterControls(root, dates, sources){const bar=el("div",undefined,"tabs brief-filters");bar.setAttribute("aria-label","资讯筛选");
const date=el("select");date.setAttribute("aria-label","日期");setOptions(date,[["latest","最新情报日"],["all","全部日期"],...dates.map(d=>[d,d])],state.date);
const source=el("select");source.setAttribute("aria-label","来源");setOptions(source,[["all","全部来源"],...sources.map(s=>[s.id,s.name])],state.source);
for(const [node,label] of [[date,"日期"],[source,"来源"]]){node.style.cssText="background:var(--panel);color:var(--text);border:1px solid var(--line);padding:7px;border-radius:5px;max-width:100%";const l=el("label",label+" ");l.append(node);bar.append(l)}
date.addEventListener("change",()=>{state.date=date.value;state.limit=30;render()});source.addEventListener("change",()=>{state.source=source.value;state.limit=30;render()});root.append(bar)}
function section(root,title){root.append(el("h2",title))}
function empty(root,text){root.append(el("div",text,"empty"))}
function card(root,title,meta,summary,url,label){const c=el("article",undefined,"card");c.append(el("div",meta,"meta"),el("h3",title));if(summary)c.append(el("p",summary));if(url)c.append(link(url,label||"查看原文"));root.append(c)}
function render(){if(!state.data)return;const {editorial,issues=[],snapshots,sources}=state.data;
$("page-title").textContent=titles[state.view][0];$("page-desc").textContent=titles[state.view][1];
const index=new Map(sources.map(s=>[s.id,s]));
const sourceKey=x=>sources.find(s=>s.name===x.source)?.id||"editorial:"+x.source;
const marketEditorial=editorial.filter(x=>marketMatch(x.market));
const options=new Map();
for(const x of marketEditorial)if(!options.has(sourceKey(x)))options.set(sourceKey(x),{id:sourceKey(x),name:x.source});
if(state.source!=="all"&&!options.has(state.source))state.source="all";
const recent=marketEditorial.filter(x=>state.source==="all"||sourceKey(x)===state.source);
const relevant=recent.filter(x=>state.view!=="discover"||/新|测试|发行|原型/.test(x.type));
const dates=[...new Set([...relevant.map(x=>day(x.date)),...issues.map(x=>x.date)].filter(Boolean))].sort().reverse();
if(state.date!=="latest"&&state.date!=="all"&&!dates.includes(state.date))state.date="latest";
const latest=issues.length?issues.map(x=>x.date).sort().at(-1):null;
const initialArchive=state.date==="latest"&&!issues.length;
const effective=state.date==="latest"?latest:state.date;
const selected=relevant.filter(x=>(state.date==="all"||initialArchive||day(x.date)===effective)&&match(x));
const stats=$("stats");stats.replaceChildren();
for(const [n,v] of [["当前中文简讯",selected.length],["累计简讯",recent.length],["历史快照",snapshots.length]]){const x=el("div",undefined,"stat");x.append(el("span",n),el("strong",String(v)));stats.append(x)}
const root=$("content");root.replaceChildren();
if(state.view==="sources"){section(root,"来源注册表");for(const s of sources.filter(x=>marketMatch(x.market)&&match(x))){const count=s.collected_count||0;const last=s.last_discovered_at;card(root,s.name,(markets[s.market]||s.market)+" · "+(s.enabled?"已配置链接采集":"待验证 / 未启用"),s.enabled?(last?"累计 "+count+" 条 · 最后新增 "+last+" · 不代表最近一次运行成功":"尚无实际采集记录"):"不自动采集，待核验权限及接口。",s.homepage,"访问来源")}return}
if(state.view==="market"){section(root,"历史行情");if(!snapshots.length)empty(root,"暂无已核实的历史行情快照。链接数量不是市场规模，不展示模拟曲线。");else for(const s of snapshots.slice(-30).reverse())card(root,s.subject_id,s.observed_at+" · "+s.metric,String(s.value)+" "+s.unit);return}
filterControls(root,dates,[...options.values()]);
const mast=el("div",undefined,"brief-mast");
mast.append(el("h2",initialArchive?"历史简讯":state.date==="all"?"全部简讯":(effective||"")+" · 每日简讯"),el("span",selected.length+" 条","brief-count"));
root.append(mast);
const issue=issues.find(x=>x.date===effective);
if(issue){
const detail=el("details",undefined,"coverage");detail.append(el("summary","本期市场覆盖"));
const keys=state.market==="all"?["mini_game","casual_mobile","steam"]:[state.market];
for(const k of keys)detail.append(el("p",markets[k]+"："+(issue.coverage[k]||"无覆盖说明")));
root.append(detail);
}else if(initialArchive)root.append(el("p","首期自动日报尚未发布 · 当前显示已有简讯","brief-notice"));
if(!selected.length)empty(root,"本期暂无已核实简讯。可切换日期查看历史。");
const feed=el("div",undefined,"brief-feed");
for(const x of selected.slice(0,state.limit)){
const item=el("article",undefined,"brief-row");
const top=el("div",undefined,"brief-meta");
const pub=x.published_at;
const short=pub?pub.slice(5):"日期未知";
const time=el("span",short,"brief-date");
time.title=pub?"来源发布日期："+pub:"来源发布日期未知";
top.append(time,el("span",x.type,"brief-kind"),el("span",markets[x.market]||x.market,"brief-market"));
item.append(top,el("h3",x.title),el("p",x.summary,"brief-summary"));
const foot=el("div",undefined,"brief-foot");
const origin=el("span",x.source,"brief-source");origin.title=x.source;
foot.append(origin);
if(x.tags?.length)foot.append(el("span",x.tags.join(" / "),"brief-tags"));
foot.append(link(x.url,"原文"));
item.append(foot);feed.append(item);
}
root.append(feed);
if(selected.length>state.limit){const more=el("button","显示更多（剩余 "+(selected.length-state.limit)+" 条）","active");more.addEventListener("click",()=>{state.limit+=30;render()});root.append(more)}

}
for(const b of document.querySelectorAll("[data-view]"))b.addEventListener("click",()=>{state.view=b.dataset.view;for(const x of document.querySelectorAll("[data-view]"))x.classList.toggle("active",x===b);render()});
for(const b of document.querySelectorAll("[data-market]"))b.addEventListener("click",()=>{state.market=b.dataset.market;state.source="all";state.date="latest";state.limit=30;for(const x of document.querySelectorAll("[data-market]"))x.classList.toggle("active",x===b);render()});
$("search").addEventListener("input",e=>{state.query=e.target.value.trim();state.limit=30;render()});
fetch("./data.json",{cache:"no-cache"}).then(r=>{if(!r.ok)throw Error("HTTP "+r.status);return r.json()}).then(d=>{state.data=d;$("status").textContent="G1.5 简讯流 · "+(d.issues?.length?"最新刊期 "+d.issues.at(-1).date:"首期日报未发布")+" · 构建 "+d.built_at;render()}).catch(()=>{$("status").textContent="数据读取失败";empty($("content"),"请检查站点部署，或稍后刷新。")});