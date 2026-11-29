"use strict";
const $ = id => document.getElementById(id);
const markets = {mini_game:"小程序游戏",casual_mobile:"休闲手游",steam:"Steam 游戏",indie_discovery:"独立原型（观察）",mixed:"跨市场"};
const titles = {overview:["行业首页","跟踪产品、玩法与市场变化"],news:["行业资讯","人工精选与自动链接索引分开显示"],discover:["新游发现","新品、测试与独立原型"],market:["市场行情","真实快照积累后再展示趋势"],sources:["数据来源","来源状态与采集边界"]};
let state = {view:"overview",market:"all",query:"",data:null};
function el(tag, text, cls){const x=document.createElement(tag);if(text!==undefined)x.textContent=text;if(cls)x.className=cls;return x}
function link(url, label){try{const u=new URL(url);if(!["http:","https:"].includes(u.protocol))return el("span","无效链接");const a=el("a",label);a.href=u.href;a.target="_blank";a.rel="noopener noreferrer";return a}catch{return el("span","无效链接")}}
function marketMatch(m){return state.market==="all"||state.market===m||(state.market==="steam"&&m==="indie_discovery")}
function match(x){return JSON.stringify(x).toLowerCase().includes(state.query.toLowerCase())}
function section(root,title){root.append(el("h2",title))}
function empty(root,text){root.append(el("div",text,"empty"))}
function card(root,title,meta,summary,url,label){const c=el("article",undefined,"card");c.append(el("div",meta,"meta"),el("h3",title));if(summary)c.append(el("p",summary));if(url)c.append(link(url,label||"查看原文"));root.append(c)}
function render(){if(!state.data)return;const {editorial,news,snapshots,sources}=state.data;
$("page-title").textContent=titles[state.view][0];$("page-desc").textContent=titles[state.view][1];
const index=new Map(sources.map(s=>[s.id,s]));const recent=editorial.filter(x=>marketMatch(x.market)&&match(x));const feeds=news.filter(x=>marketMatch(index.get(x.source_id)?.market)&&match({...x,source:index.get(x.source_id)?.name}));const stats=$("stats");stats.replaceChildren();
for(const [n,v] of [["编辑精选",recent.length],["累计链接",feeds.length],["历史快照",snapshots.length]]){const x=el("div",undefined,"stat");x.append(el("span",n),el("strong",String(v)));stats.append(x)}
const root=$("content");root.replaceChildren();
if(state.view==="sources"){section(root,"来源注册表");for(const s of sources.filter(x=>marketMatch(x.market)&&match(x)))card(root,s.name,(markets[s.market]||s.market)+" · "+(s.enabled?"已配置链接采集":"待验证 / 未启用"),s.enabled?"仅公开链接；实际运行状态见采集任务。":"不自动采集，待核验权限及接口。",s.homepage,"访问来源");return}
if(state.view==="market"){section(root,"历史行情");if(!snapshots.length)empty(root,"暂无已核实的历史行情快照。链接数量不是市场规模，不展示模拟曲线。");else for(const s of snapshots.slice(-30).reverse())card(root,s.subject_id,s.observed_at+" · "+s.metric,String(s.value)+" "+s.unit);return}
section(root,"编辑精选 · 原创中文短评");
const selected=recent.filter(x=>state.view!=="discover"||x.type.includes("新")||x.type.includes("测试"));
if(!selected.length)empty(root,"当前筛选下没有精选情报。");
for(const x of selected)card(root,x.title,x.date+" · "+(markets[x.market]||x.market)+" · "+x.type+" · "+x.source,x.summary,x.url);
section(root,"自动发现 · 公开链接");
const visible=feeds.filter(x=>state.view!=="discover"||["itch","mobilegamer"].includes(x.source_id));
if(!visible.length)empty(root,"尚无已采集链接，或当前筛选没有结果。首次云端运行后更新。");
for(const x of visible.slice(0,100)){const s=index.get(x.source_id);let label=x.canonical_url;try{const u=new URL(label);label=u.hostname+u.pathname}catch{}card(root,s?.name||x.source_id,x.collected_at+" · 发现时间（UTC）",null,x.canonical_url,label)}
}
for(const b of document.querySelectorAll("[data-view]"))b.addEventListener("click",()=>{state.view=b.dataset.view;for(const x of document.querySelectorAll("[data-view]"))x.classList.toggle("active",x===b);render()});
for(const b of document.querySelectorAll("[data-market]"))b.addEventListener("click",()=>{state.market=b.dataset.market;for(const x of document.querySelectorAll("[data-market]"))x.classList.toggle("active",x===b);render()});
$("search").addEventListener("input",e=>{state.query=e.target.value.trim();render()});
fetch("./data.json",{cache:"no-cache"}).then(r=>{if(!r.ok)throw Error("HTTP "+r.status);return r.json()}).then(d=>{state.data=d;$("status").textContent="页面构建："+d.built_at;render()}).catch(()=>{$("status").textContent="数据读取失败";empty($("content"),"请检查站点部署，或稍后刷新。")});