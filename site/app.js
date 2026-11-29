"use strict";
const $ = id => document.getElementById(id);
const markets = {mini_game:"小程序游戏",casual_mobile:"休闲手游",steam:"Steam 游戏",indie_discovery:"独立原型（观察）",mixed:"跨市场"};
const titles = {overview:["行业首页","跟踪产品、玩法与市场变化"],news:["行业资讯","中文简讯优先，未整理来源单独展示"],discover:["新游发现","新品、测试与独立原型"],market:["市场行情","真实快照积累后再展示趋势"],sources:["数据来源","来源状态与采集边界"]};
let state = {view:"overview",market:"all",query:"",date:"latest",source:"all",limit:30,data:null};
function el(tag, text, cls){const x=document.createElement(tag);if(text!==undefined)x.textContent=text;if(cls)x.className=cls;return x}
function link(url, label){try{const u=new URL(url);if(!["http:","https:"].includes(u.protocol))return el("span","无效链接");const a=el("a",label);a.href=u.href;a.target="_blank";a.rel="noopener noreferrer";return a}catch{return el("span","无效链接")}}
function marketMatch(m){return state.market==="all"||state.market===m||(state.market==="steam"&&m==="indie_discovery")}
function match(x){return JSON.stringify(x).toLowerCase().includes(state.query.toLowerCase())}
function day(value){return String(value||"").slice(0,10)}
function urlWords(value){try{return decodeURIComponent(new URL(value).pathname.split("/").filter(Boolean).pop()||"").replace(/\.html?$/i,"").replace(/[-_]+/g," ").trim()}catch{return ""}}
function classify(row){const words=urlWords(row.canonical_url).toLowerCase();if(/podcast|subscribe|nominate|community awards|sponsored|job openings|hiring/.test(words))return "其他动态";if(row.source_id==="itch")return "独立原型";if(/soft launch|limited test|testing|new game|release|launch/.test(words))return "新品与测试";if(/revenue|download|chart|ranking|data digest|sales|million|billion/.test(words))return "市场与数据";if(/monetiz|advertis|settlement|policy|app store|acquisition/.test(words))return "发行与商业化";return "行业动态"}
function setOptions(select, options, value){select.replaceChildren();for(const [key,label] of options){const o=el("option",label);o.value=key;select.append(o)}select.value=options.some(([key])=>key===value)?value:"all"}
function filterControls(root, dates, sources){const bar=el("div",undefined,"tabs");bar.setAttribute("aria-label","资讯筛选");
const date=el("select");date.setAttribute("aria-label","日期");setOptions(date,[["latest","最新情报日"],["all","全部日期"],...dates.map(d=>[d,d])],state.date);
const source=el("select");source.setAttribute("aria-label","来源");setOptions(source,[["all","全部来源"],...sources.map(s=>[s.id,s.name])],state.source);
for(const [node,label] of [[date,"日期"],[source,"来源"]]){node.style.cssText="background:var(--panel);color:var(--text);border:1px solid var(--line);padding:7px;border-radius:5px;max-width:100%";const l=el("label",label+" ");l.append(node);bar.append(l)}
date.addEventListener("change",()=>{state.date=date.value;state.limit=30;render()});source.addEventListener("change",()=>{state.source=source.value;state.limit=30;render()});root.append(bar)}
function section(root,title){root.append(el("h2",title))}
function empty(root,text){root.append(el("div",text,"empty"))}
function card(root,title,meta,summary,url,label){const c=el("article",undefined,"card");c.append(el("div",meta,"meta"),el("h3",title));if(summary)c.append(el("p",summary));if(url)c.append(link(url,label||"查看原文"));root.append(c)}
function render(){if(!state.data)return;const {editorial,news,snapshots,sources}=state.data;
$("page-title").textContent=titles[state.view][0];$("page-desc").textContent=titles[state.view][1];
const index=new Map(sources.map(s=>[s.id,s]));
const sourceKey=x=>sources.find(s=>s.name===x.source)?.id||"editorial:"+x.source;
const marketEditorial=editorial.filter(x=>marketMatch(x.market));
const marketFeeds=news.filter(x=>marketMatch(index.get(x.source_id)?.market));
const options=new Map(sources.filter(x=>x.enabled&&marketMatch(x.market)).map(s=>[s.id,s]));
for(const x of marketEditorial)if(!options.has(sourceKey(x)))options.set(sourceKey(x),{id:sourceKey(x),name:x.source});
if(state.source!=="all"&&!options.has(state.source))state.source="all";
const recent=marketEditorial.filter(x=>state.source==="all"||sourceKey(x)===state.source);
const feeds=marketFeeds.filter(x=>state.source==="all"||state.source===x.source_id);
const dates=[...new Set([...recent.map(x=>day(x.date)),...feeds.map(x=>day(x.collected_at))].filter(Boolean))].sort().reverse();
if(state.date!=="latest"&&state.date!=="all"&&!dates.includes(state.date))state.date="latest";
const latestBrief=recent.map(x=>day(x.date)).sort().at(-1);
const latestFeed=feeds.map(x=>day(x.collected_at)).sort().at(-1);
const dateMatch=(d,latest)=>state.date==="all"||day(d)===(state.date==="latest"?latest:state.date);
const selected=recent.filter(x=>dateMatch(x.date,latestBrief)&&match(x)&&(state.view!=="discover"||x.type.includes("新")||x.type.includes("测试")));
const filteredFeeds=feeds.filter(x=>dateMatch(x.collected_at,latestFeed)&&match({...x,source:index.get(x.source_id)?.name,category:classify(x),words:urlWords(x.canonical_url)}));
const stats=$("stats");stats.replaceChildren();
for(const [n,v] of [["当前中文简讯",selected.length],["所选日期链接",filteredFeeds.length],["历史快照",snapshots.length]]){const x=el("div",undefined,"stat");x.append(el("span",n),el("strong",String(v)));stats.append(x)}
const root=$("content");root.replaceChildren();
if(state.view==="sources"){section(root,"来源注册表");for(const s of sources.filter(x=>marketMatch(x.market)&&match(x))){const rows=news.filter(x=>x.source_id===s.id);const last=rows.map(x=>x.collected_at).sort().at(-1);card(root,s.name,(markets[s.market]||s.market)+" · "+(s.enabled?"已配置链接采集":"待验证 / 未启用"),s.enabled?(last?"累计 "+rows.length+" 条 · 最后新增 "+last+" · 不代表最近一次运行成功":"尚无实际采集记录"):"不自动采集，待核验权限及接口。",s.homepage,"访问来源")}return}
if(state.view==="market"){section(root,"历史行情");if(!snapshots.length)empty(root,"暂无已核实的历史行情快照。链接数量不是市场规模，不展示模拟曲线。");else for(const s of snapshots.slice(-30).reverse())card(root,s.subject_id,s.observed_at+" · "+s.metric,String(s.value)+" "+s.unit);return}
filterControls(root,dates,[...options.values()]);
section(root,"中文简讯");
root.append(el("p","简讯按来源发布日期展示；最新模式分别显示当前市场最近的简讯和链接采集日。"));

if(!selected.length)empty(root,"当前筛选下没有精选情报。");
for(const x of selected)card(root,x.title,x.date+" · "+(markets[x.market]||x.market)+" · "+x.type+" · "+x.source,x.summary,x.url);
section(root,"待整理 · 原始线索");
const covered=new Set(editorial.map(x=>x.url));
const visible=filteredFeeds.filter(x=>!covered.has(x.canonical_url)&&classify(x)!=="其他动态"&&(state.view!=="discover"||["独立原型","新品与测试"].includes(classify(x))));root.append(el("p","按采集日（UTC）筛选；标题由链接路径提取，并非原文标题或中文翻译。这些条目尚未生成简讯，分类为规则初筛，可能存在误判。"));
if(!visible.length)empty(root,"尚无已采集链接，或当前筛选没有结果。首次云端运行后更新。");
for(const x of visible.slice(0,state.limit)){const s=index.get(x.source_id);card(root,urlWords(x.canonical_url)||"查看新条目",(s?.name||x.source_id)+" · "+classify(x)+" · "+x.collected_at+"（UTC）",null,x.canonical_url,"打开原文")}
if(visible.length>state.limit){const more=el("button","显示更多（剩余 "+(visible.length-state.limit)+" 条）","active");more.addEventListener("click",()=>{state.limit+=30;render()});root.append(more)}
if(state.market==="mini_game"&&!filteredFeeds.length)empty(root,"小程序游戏尚无自动来源数据，当前仅有人工精选；缺失不代表市场没有新动态。");
}
for(const b of document.querySelectorAll("[data-view]"))b.addEventListener("click",()=>{state.view=b.dataset.view;for(const x of document.querySelectorAll("[data-view]"))x.classList.toggle("active",x===b);render()});
for(const b of document.querySelectorAll("[data-market]"))b.addEventListener("click",()=>{state.market=b.dataset.market;state.source="all";state.date="latest";state.limit=30;for(const x of document.querySelectorAll("[data-market]"))x.classList.toggle("active",x===b);render()});
$("search").addEventListener("input",e=>{state.query=e.target.value.trim();state.limit=30;render()});
fetch("./data.json",{cache:"no-cache"}).then(r=>{if(!r.ok)throw Error("HTTP "+r.status);return r.json()}).then(d=>{state.data=d;$("status").textContent="页面构建："+d.built_at;render()}).catch(()=>{$("status").textContent="数据读取失败";empty($("content"),"请检查站点部署，或稍后刷新。")});