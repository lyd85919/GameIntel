"use strict";
const $=id=>document.getElementById(id);
const sections=[["top","今日要闻"],["new_games","新游发现"],["radar","海外新品雷达"],["products","产品档案库"],["market","市场趋势"],["research","品类榜"],["mechanic","机制研究"],["biz","商业化"],["saved","研究收藏"]];
const markets={all:"全部市场",mini_game:"小程序游戏",casual_mobile:"休闲手游",steam:"Steam 游戏",indie_discovery:"独立原型",mixed:"跨市场"};
const colors={top:"--red",new_games:"--green",radar:"--green",market:"--blue",mechanic:"--magenta",biz:"--orange"};
const state={section:"top",market:"all",date:"latest",source:"all",query:"",limit:40,data:null,opened:new Set(),radarGenre:"all",radarStage:"all",radarPlatform:"all",radarRegion:"all",radarPublisher:"all",productId:null,productGenre:"all",productPlatform:"all",productStatus:"all",productPublisher:"all",returnSection:"products"};
function loadSet(key){try{const a=JSON.parse(localStorage.getItem(key)||"[]");return new Set(Array.isArray(a)?a.filter(x=>typeof x==="string"):[])}catch{return new Set()}}
const saved=loadSet("gameintel.saved.v1"),read=loadSet("gameintel.read.v1");
let storageUnavailable=false;
function store(key,set){try{localStorage.setItem(key,JSON.stringify([...set]))}catch{storageUnavailable=true}}
function el(tag,text,cls){const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n}
function safeLink(url,label){try{const u=new URL(url);if(!["https:","http:"].includes(u.protocol)||u.username||u.password)throw Error();const a=el("a",label,"detail-link");a.href=u.href;a.target="_blank";a.rel="noopener noreferrer";return a}catch{return el("span","来源链接不可用")}}
function button(label,cls,fn){const b=el("button",label,cls);b.type="button";b.addEventListener("click",fn);return b}
function selectOptions(n,items,value){n.replaceChildren();for(const [id,label] of items){const o=el("option",label);o.value=id;n.append(o)}n.value=items.some(([id])=>id===value)?value:items[0][0]}
function matchesMarket(x){return state.market==="all"||x.market===state.market}
function latest(){return state.data.issues?.map(x=>x.date).sort().at(-1)||null}
function dateMatch(x){const radarDates=[...(state.data.radar||[]).map(r=>r.date),...(state.data.editorial||[]).filter(r=>(r.tags||[]).includes("海外新品雷达")).map(r=>r.date)].sort();const day=state.section==="radar"?radarDates.at(-1):latest();return state.date==="all"||(state.date==="latest"?(!day||x.date===day):x.date===state.date)}
function inSection(x,s){const t=x.type||"",tags=(x.tags||[]).join(" ");switch(s){case "top":return x.origin!=="radar";case "radar":return x.origin==="radar"||(x.tags||[]).includes("海外新品雷达");case "new_games":return /新品|新游|测试|发行|抢先体验|原型|上线|移植/.test(t);case "market":return /市场|榜单|排行|趋势|数据/.test(t);case "mechanic":return /机制|玩法|战棋|肉鸽|构筑|经营|益智|消除|射击|撤离|动作|卡牌|塔防|回合制|交互/.test(t+" "+tags);case "biz":return /商业|发行政策|广告|营收|内购|变现|收入|分成|D2C|IAA|IAP|创作者经济/i.test(t+" "+tags);case "saved":return saved.has(x.id);default:return false}}
function category(x){for(const s of ["biz","new_games","market","mechanic"])if(inSection(x,s))return s;return "top"}
function sourceMatch(x){return state.source==="all"||x.source===state.source}
function queryMatch(x){return [x.title,x.summary,x.source,x.type,x.developer,x.platform,x.stage_note,...(x.tags||[])].join(" ").toLowerCase().includes(state.query.toLowerCase())}
function radarGenreMatch(x,g){const t=(x.tags||[]).join(" ").toLowerCase();return g.aliases.some(a=>t.includes(a.toLowerCase()))}
function radarMatch(x){const g=(state.data.radar_scope?.genres||[]).find(g=>g.id===state.radarGenre);return (!g||radarGenreMatch(x,g))&&(state.radarStage==="all"||x.type===state.radarStage)&&(state.radarPlatform==="all"||(x.platform||"").includes(state.radarPlatform))&&(state.radarRegion==="all"||(state.radarRegion==="unknown"?!(x.regions||[]).length:(x.regions||[]).includes(state.radarRegion)))&&(state.radarPublisher==="all"||(x.developer||"")===state.radarPublisher)}
function applyRoute(){
 const hash=location.hash.slice(1);const previous=state.section;
 if(hash.startsWith("product/")){
  let id;try{id=decodeURIComponent(hash.slice(8))}catch{id=""}
  if(previous!=="product")state.returnSection=previous==="radar"||previous==="new_games"||previous==="saved"?previous:"products";
  state.section="product";state.productId=id;
 }else{
  state.section=[...sections.map(([k])=>k),"snapshots","sources"].includes(hash)?hash:"top";
  state.productId=null;
  if(state.section!==previous&&["saved","radar","products"].includes(state.section)){state.date="all";state.market="all";state.source="all"}
 }
 state.limit=40;$("content").scrollTop=0;render();
}
function changeSection(s){if(location.hash!=="#"+s)history.pushState(null,"","#"+s);applyRoute()}
function productLink(id,label,cls="product-link"){const a=el("a",label,cls);a.href="#product/"+encodeURIComponent(id);return a}
window.addEventListener("hashchange",()=>{if(state.data)applyRoute()});
window.addEventListener("popstate",()=>{if(state.data)applyRoute()});
function makeCover(x){
 if(state.section!=="new_games")return null;
 const m=state.data.media?.[x.id];
 if(!m||m.display!=="editorial_preview")return null;
 const a=safeLink(m.source_url,"");
 if(a.tagName!=="A")return null;
 let u;try{u=new URL(m.image_url)}catch{return null}
 if(u.protocol!=="https:"||u.username||u.password)return null;
 a.className="cover-link";a.title=m.credit;a.setAttribute("aria-label",m.credit+"，打开商店");
 const img=el("img",undefined,"card-cover");
 img.alt="";img.loading="lazy";img.decoding="async";img.referrerPolicy="no-referrer";
 img.addEventListener("error",()=>a.remove(),{once:true});
 a.append(img);img.src=u.href;return a;
}
function makeCard(x){
 const item=el("article",undefined,"card"+(read.has(x.id)?" is-read":"")+(state.opened.has(x.id)?" is-open":""));
 item.dataset.id=x.id;
 const body=el("div",undefined,"card-body"),main=el("div",undefined,"card-main"),top=el("div",undefined,"card-top");
 item.style.setProperty("--cat-color","var("+colors[category(x)]+")");
 const kind=el("span",x.type,"cat-tag");
 const pub=x.published_at||null;
 top.append(kind,el("span",markets[x.market]||x.market,"tag-chip"));
 if(pub){const time=el("span",pub.slice(5),"card-time");time.title=pub;top.append(time)}
 const title=el("h2",undefined,"card-title"),pid=state.data.product_links?.[x.id];if(pid)title.append(productLink(pid,x.title));else title.textContent=x.title;main.append(top,title);
 if(x.tags?.length){const tags=el("div",undefined,"tags-row");for(const t of x.tags)tags.append(el("span",t,"tag-chip"));main.append(tags)}
 const foot=el("div",undefined,"card-foot");foot.append(el("span",x.source,"card-source"),safeLink(x.url,"原文"));
 const expand=button(state.opened.has(x.id)?"收起":"详情","expand-btn",()=>{
 if(state.opened.has(x.id))state.opened.delete(x.id);else{state.opened.add(x.id);read.add(x.id);store("gameintel.read.v1",read)}
 render();
 });expand.setAttribute("aria-expanded",String(state.opened.has(x.id)));foot.append(expand);
 const bookmark=button(saved.has(x.id)?"★":"☆","bookmark-btn"+(saved.has(x.id)?" is-on":""),()=>{
 if(saved.has(x.id))saved.delete(x.id);else saved.add(x.id);
 store("gameintel.saved.v1",saved);render();
 });bookmark.setAttribute("aria-label",saved.has(x.id)?"取消收藏":"收藏");bookmark.setAttribute("aria-pressed",String(saved.has(x.id)));
 foot.append(bookmark);main.append(foot);const cover=makeCover(x);if(cover)body.append(cover);body.append(main);item.append(body);
 const detail=el("div",undefined,"card-detail");detail.append(el("p",x.summary,"card-summary detail-summary"));const meta=el("div",undefined,"detail-meta");meta.append(el("span","归档："+x.date),el("span","发布："+(pub||"未知")),el("span",x.source));detail.append(meta);if(x.origin==="radar"){detail.append(el("p",x.developer+" · "+x.platform,"detail-summary"),el("p",x.stage_note,"detail-meta"));if(x.store_url&&x.store_url!==x.url)detail.append(safeLink(x.store_url,"官方商店"));if(x.discovery_url&&x.discovery_url!==x.url)detail.append(safeLink(x.discovery_url,"发现入口"));}item.append(detail);
 return item;
}
const researchLabels={unreviewed:"未研究",queued:"待研究",done:"已研究"};
let research={};try{const raw=JSON.parse(localStorage.getItem("gameintel.product-research.v1")||"{}");if(raw&&typeof raw==="object"&&!Array.isArray(raw))research=raw}catch{}
function researchState(p){const x=Object.hasOwn(research,p.id)?research[p.id]:null;return Object.hasOwn(researchLabels,x)?x:"unreviewed"}
function setResearch(p,v){if(!Object.hasOwn(researchLabels,v))return;research[p.id]=v;try{localStorage.setItem("gameintel.product-research.v1",JSON.stringify(research))}catch{storageUnavailable=true}}
function productCover(p){
 const m=p.cover;if(!m||m.display!=="editorial_preview")return null;
 let u;try{u=new URL(m.image_url);if(u.protocol!=="https:"||u.username||u.password)return null}catch{return null}
 const img=el("img",undefined,"product-cover");img.alt=p.name+" 官方封面";img.loading="lazy";img.decoding="async";img.referrerPolicy="no-referrer";img.addEventListener("error",()=>img.remove(),{once:true});img.title=m.credit;img.src=u.href;return img
}
function productTags(tags){const row=el("div",undefined,"tags-row");for(const t of tags)row.append(el("span",t,"tag-chip"));return row}
function researchSelect(p){
 const label=el("label",undefined,"research-control");label.append(el("span","研究状态"));const select=el("select");select.setAttribute("aria-label","研究状态");selectOptions(select,Object.entries(researchLabels),researchState(p));select.addEventListener("change",()=>{setResearch(p,select.value);render()});label.append(select);return label
}
function productMatches(p){
 const scope=state.data.radar_scope||{},genre=(scope.genres||[]).find(g=>g.id===state.productGenre);
 const hay=[p.name,p.developer,p.mechanism,p.summary,...p.tags,...p.platforms,...p.observations.map(r=>r.summary)].join(" ").toLowerCase();
 return (!genre||radarGenreMatch(p,genre))&&(state.productPlatform==="all"||(state.productPlatform==="unknown"?!p.platforms.length:p.platforms.includes(state.productPlatform)))&&(state.productStatus==="all"||researchState(p)===state.productStatus)&&(state.productPublisher==="all"||p.developer===state.productPublisher)&&hay.includes(state.query.toLowerCase());
}
function makeProductCard(p){
 const card=el("article",undefined,"card product-card");card.dataset.productId=p.id;
 const body=el("div",undefined,"card-body"),cover=productCover(p),main=el("div",undefined,"card-main");
 const meta=el("div",undefined,"card-top");meta.append(el("span",p.stage,"cat-tag"),el("span",p.platforms.join(" / ")||"平台待核实","tag-chip"),el("span",researchLabels[researchState(p)],"card-time"));
 const title=el("h3",undefined,"card-title");title.append(productLink(p.id,p.name));
 main.append(meta,title,el("p",p.developer||"厂商待核实","product-subtitle"));
 if(p.mechanism)main.append(el("p",p.mechanism,"product-hook"));
 main.append(productTags(p.tags.slice(0,6)));
 const footer=el("div",undefined,"card-foot");footer.append(el("span","最近观察 "+p.last_seen+" · "+p.observations.length+" 条记录"),productLink(p.id,"查看档案","detail-link"));main.append(footer);
 if(cover)body.append(cover);body.append(main);card.append(body);return card;
}
function productBlock(title,children){const block=el("section",undefined,"product-block");block.append(el("h3",title));for(const c of children)block.append(c);return block}
function productFields(fields){const d=el("dl",undefined,"product-fields");for(const [k,v] of fields){d.append(el("dt",k),el("dd",v||"待核实"))}return d}
function renderProductPage(p){
 const root=$("product-page");root.hidden=false;
 const back=button("← 返回"+(state.returnSection==="radar"?"雷达":state.returnSection==="new_games"?"新游":state.returnSection==="saved"?"收藏":"档案库"),"expand-btn",()=>changeSection(state.returnSection));root.append(back);
 if(!p){root.append(el("p","该产品档案不存在或尚未归档。","empty"));return}
 const hero=el("div",undefined,"product-hero"),cover=productCover(p),info=el("div",undefined,"product-hero-info");if(cover)hero.append(cover);
 info.append(el("p","PRODUCT PROFILE · "+p.id,"product-eyebrow"),el("h2",p.name,"product-name"),el("p",(p.developer||"厂商待核实")+" · "+(p.platforms.join(" / ")||"平台待核实"),"product-subtitle"),productTags(p.tags));
 const actions=el("div",undefined,"product-actions");for(const s of p.stores)actions.append(safeLink(s.url,s.key.startsWith("ios:")?"App Store":s.key.startsWith("android:")?"Google Play":"Steam 商店"));actions.append(researchSelect(p));info.append(actions);hero.append(info);root.append(hero);
 const regionNames=Object.fromEntries((state.data.radar_scope?.regions||[]).map(r=>[r.id,r.label]));
 const layout=el("div",undefined,"product-detail-grid"),main=el("div",undefined,"product-detail-main"),side=el("div",undefined,"product-detail-side");
 main.append(productBlock("玩法与研究线索",[el("p",p.mechanism||"机制分类待补充","product-hook"),el("p",p.summary,"product-paragraph"),el("p","来自最近一次公开观察；不是已试玩的完整机制拆解。","product-muted")]));
 const timeline=el("div",undefined,"product-timeline");
 for(const r of p.observations){const article=el("article",undefined,"product-event");const h=el("div",undefined,"card-top");h.append(el("span",r.date,"event-date"),el("span",r.type,"cat-tag"));article.append(h,el("h4",r.title),el("p",r.summary,"product-paragraph"));if(r.stage_note)article.append(el("p",r.stage_note,"product-muted"));const links=el("div",undefined,"product-actions");links.append(safeLink(r.url,r.source+" · 原文"));if(r.discovery_url&&r.discovery_url!==r.url)links.append(safeLink(r.discovery_url,"发现入口"));if(r.published_at)links.append(el("span","来源发布日期 "+r.published_at,"product-muted"));article.append(links);timeline.append(article)}
 main.append(productBlock("观察时间线 · "+p.observations.length+" 条",[timeline]));
 side.append(productBlock("基础档案",[productFields([["厂商",p.developer],["平台",p.platforms.join(" / ")],["最新观察阶段",p.stage],["已观察地区",p.regions.map(r=>regionNames[r]||r).join("、")],["首次归档",p.first_seen],["最近归档",p.last_seen],["正式发行日期",p.release_date]])]));
 side.append(productBlock("研究资料",[el("p","实机视频、广告素材、完整机制研究：尚未归档。","product-muted"),el("p","研究状态仅用于本浏览器的个人标记，不代表 GPT 已完成分析。","product-muted")]));
 layout.append(main,side);root.append(layout)
}
function researchNumber(v){return typeof v==="number"?v.toLocaleString("en-US"):"—"}
function researchPct(v){return typeof v==="number"?v+"%":"—"}
function researchDelta(v){return typeof v==="number"?(v>0?"+":"")+v:"—"}
function researchRank(v){if(typeof v!=="number")return "—";if(v===0)return "0";return (v>0?"▲":"▼")+Math.abs(v)}
function researchTrend(t){if(!t||!t.available)return "首期快照，暂无对比；下次采集后开始计算变化。";return "对比 "+t.previous_date+"：新进 "+(t.new||0)+"，掉榜 "+(t.dropped||0)}
function researchAge(day){if(!day)return null;const t=Date.parse(day+"T00:00:00Z");return Number.isFinite(t)?Math.floor((Date.now()-t)/86400000):null}
function researchLink(url,label){const a=safeLink(url,label);if(a.tagName==="A")a.className="research-link";return a}
function researchTable(headers,rows){
 const wrap=el("div",undefined,"table-scroll"),table=el("table",undefined,"research-table");
 const head=el("thead"),hrow=el("tr");for(const h of headers)hrow.append(el("th",h));head.append(hrow);
 const body=el("tbody");
 for(const cells of rows){const tr=el("tr");for(const c of cells){const td=el("td");if(c instanceof Node)td.append(c);else td.textContent=c==null?"—":String(c);tr.append(td)}body.append(tr)}
 table.append(head,body);wrap.append(table);return wrap;
}
function renderResearch(){
 const packs=state.data.research||{},casual=packs.steam_casual,mini=packs.minigame,strategy=packs.steam_strategy;
 $("heading").append(el("h2","品类榜"),el("span",(casual?.snapshot_date||mini?.snapshot_date||"最新")+" 快照"));
 $("coverage").append(el("p","Steam 名次来自 Valve 该标签的 Top Sellers 顺序，只有名次、没有金额；评价数、好评率、当前在线是公开代理指标。本页不提供销量、收入、愿望单或留存。","radar-notice"));
 const stale=[["Steam 休闲",casual],["小程序",mini],["Steam 策略",strategy]].map(([name,p])=>[name,researchAge(p?.snapshot_date)]).filter(([,age])=>age!==null&&age>2);
 if(stale.length)$("coverage").append(el("p","数据过期："+stale.map(([n,a])=>n+" 已 "+a+" 天未更新").join("；")+"。","research-warn"));
 const errorCount=[casual,mini,strategy].reduce((n,p)=>n+((p?.collection?.errors||[]).length),0);
 if(errorCount)$("coverage").append(el("p","本次采集有 "+errorCount+" 个错误，缺失字段按空值处理。","research-warn"));
 if(!casual&&!mini&&!strategy){$("empty").textContent="研究包尚未生成。运行 make casual 后重新构建站点。";$("empty").hidden=false;return}
 if(casual){
  const block=el("section",undefined,"research-block");
  block.append(el("h3","Steam 休闲 / 三消 / 二合 / 模拟经营","research-title"));
  block.append(researchTable(["品类","口径","样本","品类总量","评价中位数","好评率中位数","在线中位数"],
   casual.genres.map(g=>[g.label,g.source==="valve_tag_top_sellers"?"Valve Top Sellers":"人工种子",String(g.game_count),researchNumber(g.total_count),researchNumber(g.medians?.total_reviews),researchPct(g.medians?.positive_pct),researchNumber(g.medians?.ccu)])));
  casual.genres.forEach((g,i)=>{
   const d=el("details",undefined,"research-genre");if(i===0)d.open=true;
   d.append(el("summary",g.label+" · "+g.game_count+" 款"));
   d.append(el("p",researchTrend(g.trend),"research-meta"));
   if(g.excluded_count)d.append(el("p","已排除 "+g.excluded_count+" 款标签噪声："+g.excluded.map(e=>e.name).join("、"),"research-meta"));
   d.append(researchTable(["名次","游戏","发行","价格","评价","好评率","在线","较上期","标签"],
    g.games.map(x=>[researchNumber(x.rank),researchLink(x.store_url,x.name),x.release_date||"—",x.price||"—",researchNumber(x.feedback?.total_reviews),researchPct(x.feedback?.positive_pct),researchNumber(x.feedback?.ccu),x.is_new?"新":researchRank(x.change?.rank_delta),(x.tags||[]).slice(0,3).join(", ")||"—"])));
   block.append(d)
  });
  $("brief-list").append(block)
 }
 if(mini){
  const block=el("section",undefined,"research-block");
  block.append(el("h3","小程序 · 微信 / 抖音消除榜位","research-title"));
  Object.entries(mini.platforms||{}).forEach(([key,meta],i)=>{
   const rows=(mini.games||[]).filter(x=>x.platform===key&&x.classification?.group==="direct").slice(0,20);
   const d=el("details",undefined,"research-genre");if(i===0)d.open=true;
   d.append(el("summary",meta.label+" · 消除/二合 "+rows.length+" 款"));
   d.append(el("p",researchTrend(meta.trend),"research-meta"));
   if(meta.publishers?.length)d.append(el("p","厂商集中度（消除/二合）："+meta.publishers.slice(0,5).map(p=>p.label+" "+p.count+" 款").join("、"),"research-meta"));
   d.append(researchTable(["榜位","游戏","品类","厂商","变化","较上期"],
    rows.map(x=>[researchNumber(x.rank),researchLink(x.url,x.name),x.genre||"—",x.publisher||"—",x.rank_change||"—",x.is_new?"新":researchRank(x.change?.rank_delta)])));
   block.append(d)
  });
  $("brief-list").append(block)
 }
 if(strategy){
  const rows=[...(strategy.games||[])].sort((a,b)=>(b.feedback?.total_reviews??-1)-(a.feedback?.total_reviews??-1)).slice(0,20);
  const block=el("section",undefined,"research-block");
  block.append(el("h3","Steam 卡牌 / 构筑 / 策略","research-title"));
  block.append(el("p",researchTrend(strategy.trend),"research-meta"));
  block.append(researchTable(["游戏","发行","评价","好评率","在线","评价增量","标签"],
   rows.map(x=>[researchLink(x.store_url||("https://store.steampowered.com/app/"+x.app_id+"/"),x.name),x.release_date||"—",researchNumber(x.feedback?.total_reviews),researchPct(x.feedback?.positive_pct),researchNumber(x.feedback?.ccu),researchDelta(x.change?.reviews_delta),(x.tags||[]).slice(0,3).join(", ")||"—"])));
  $("brief-list").append(block)
 }
 const failed=[];const seenFailed=new Set();
 for(const pack of [strategy,casual])for(const s of pack?.failed_samples||[]){if(!seenFailed.has(s.id)){seenFailed.add(s.id);failed.push(s)}}
 if(failed.length){
  const block=el("section",undefined,"research-block");
  block.append(el("h3","失败 / 停用样本（人工录入，待复核）","research-title"));
  block.append(el("p","这些是人工样本，不是市场统计；引用前先核对来源。","research-meta"));
  block.append(researchTable(["游戏","结局","时间","证据"],failed.map(s=>[s.name,s.outcome||"—",s.ended||"—",researchLink(s.source,"来源")])));
  $("brief-list").append(block)
 }
}
function render(){
 if(!state.data)return;
 const {editorial=[],radar=[],issues=[],snapshots=[],sources=[],products=[]}=state.data;
 const productView=state.section==="products",detailView=state.section==="product";
 const all=[...editorial,...radar].sort((a,b)=>b.date.localeCompare(a.date));
 const radarView=state.section==="radar";
 const base=(radarView?all.filter(x=>inSection(x,"radar")):state.section==="saved"?all:editorial).filter(matchesMarket);
 const names=[...new Set(base.map(x=>x.source))].sort();
 if(state.source!=="all"&&!names.includes(state.source))state.source="all";
 const dates=[...new Set([...issues.map(x=>x.date),...base.map(x=>x.date)])].sort().reverse();
 if(!["latest","all"].includes(state.date)&&!dates.includes(state.date))state.date="latest";
 selectOptions($("date"),[["latest","最新刊期"],["all","全部日期"],...dates.map(d=>[d,d])],state.date);
 selectOptions($("source"),[["all","全部来源"],...names.map(n=>[n,n])],state.source);
 const scope=state.data.radar_scope||{};
 $("radar-filters").hidden=!radarView;
 $("product-filters").hidden=!productView;
 $("date-label").hidden=productView;$("source-label").hidden=productView;$("markets").hidden=productView;
 if(productView){
  selectOptions($("product-genre"),[["all","全部玩法"],...(scope.genres||[]).map(g=>[g.id,g.label])],state.productGenre);
  selectOptions($("product-platform"),[["all","全部平台"],["unknown","待核实"],...[...new Set(products.flatMap(p=>p.platforms))].sort().map(x=>[x,x])],state.productPlatform);
  selectOptions($("product-status"),[["all","全部状态"],...Object.entries(researchLabels)],state.productStatus);
  selectOptions($("product-publisher"),[["all","全部厂商"],...[...new Set(products.map(p=>p.developer).filter(Boolean))].sort().map(x=>[x,x])],state.productPublisher);
 }
 if(radarView){
  const stages=[...new Set(base.map(x=>x.type))].sort(), devs=[...new Set(base.map(x=>x.developer).filter(Boolean))].sort();
  selectOptions($("radar-genre"),[["all","全部玩法"],...(scope.genres||[]).map(g=>[g.id,g.label])],state.radarGenre);
  selectOptions($("radar-stage"),[["all","全部阶段"],...stages.map(x=>[x,x])],state.radarStage);
  selectOptions($("radar-platform"),[["all","全部平台"],["Android","Android"],["iOS","iOS"]],state.radarPlatform);
  selectOptions($("radar-region"),[["all","全部地区"],["unknown","未结构化"],...(scope.regions||[]).map(r=>[r.id,r.label])],state.radarRegion);
  selectOptions($("radar-publisher"),[["all","全部厂商"],...devs.map(x=>[x,x])],state.radarPublisher);
  state.radarStage=$("radar-stage").value;state.radarPublisher=$("radar-publisher").value;
 }
 const filtered=base.filter(x=>dateMatch(x)&&sourceMatch(x)&&queryMatch(x)&&(!radarView||radarMatch(x)));
 $("catbar").replaceChildren();const navGroups={top:"情报中心",radar:"产品研究",research:"市场研究",mechanic:"专题分析",saved:"个人工作区"};for(const [k,name] of sections){
 if(navGroups[k])$("catbar").append(el("span",navGroups[k],"nav-group"));
 const count=k==="products"?products.length:k==="radar"?all.filter(x=>inSection(x,"radar")).length:k==="saved"?all.filter(x=>saved.has(x.id)).length:k==="research"?Object.keys(state.data.research||{}).length:editorial.filter(x=>matchesMarket(x)&&dateMatch(x)&&sourceMatch(x)&&queryMatch(x)&&inSection(x,k)).length;
 const b=button(name,"cat-chip"+((state.section===k||(detailView&&k==="products"))?" is-active":""),()=>changeSection(k));
 b.setAttribute("aria-pressed",String(state.section===k||(detailView&&k==="products")));b.append(el("span",String(count),"chip-n"));$("catbar").append(b)}
 if(window.matchMedia("(max-width:1099px)").matches){const bar=$("catbar"),active=bar.querySelector(".cat-chip.is-active");if(active)bar.scrollLeft=Math.max(0,active.offsetLeft-12)}
 $("markets").replaceChildren();for(const k of ["all","mini_game","casual_mobile","steam"]){
 const b=button(markets[k],"market-chip"+(state.market===k?" is-active":""),()=>{state.market=k;state.source="all";state.limit=40;render()});b.setAttribute("aria-pressed",String(state.market===k));$("markets").append(b)}
 const filterbarAux=state.section==="snapshots"||state.section==="sources"||state.section==="research"||detailView;
 $("filterbar").hidden=filterbarAux;
 $("heading").replaceChildren();$("coverage").replaceChildren();$("brief-list").replaceChildren();$("more-wrap").replaceChildren();$("empty").hidden=true;$("product-page").replaceChildren();$("product-page").hidden=true;
 $("brief-list").classList.toggle("product-list",productView);
 $("brief-list").classList.toggle("research-list",state.section==="research");
 const heading=(t,n)=>$("heading").append(el("h2",t),el("span",n));
 const empty=t=>{$("empty").textContent=t;$("empty").hidden=false};
 if(detailView){renderProductPage(products.find(p=>p.id===state.productId))}
 else if(productView){const rows=products.filter(productMatches);heading("产品档案库",rows.length+" / "+products.length+" 款");const stats=el("div",undefined,"product-stats");for(const [label,n] of [["全部档案",products.length],["待研究",products.filter(p=>researchState(p)==="queued").length],["已研究（本地标记）",products.filter(p=>researchState(p)==="done").length]]){const node=el("div",undefined,"product-stat");node.append(el("strong",String(n)),el("span",label));stats.append(node)}$("coverage").append(stats);if(!rows.length)empty("没有符合筛选条件的产品。");for(const p of rows.slice(0,state.limit))$("brief-list").append(makeProductCard(p));if(rows.length>state.limit)$("more-wrap").append(button("显示更多","more-btn",()=>{state.limit+=40;render()}))}
 else if(state.section==="research"){renderResearch()}
 else if(state.section==="snapshots"){heading("历史市场行情",snapshots.length+" 条");
 if(!snapshots.length)empty("暂无已核实的市场快照。不使用模拟数据。");
 for(const s of snapshots.slice(0,100)){const c=el("article",undefined,"card");c.append(el("h2",s.subject_id,"card-title"),el("p",s.observed_at+" · "+s.metric,"card-summary"),el("p",String(s.value)+" "+s.unit,"card-summary"));$("brief-list").append(c)}
 }else if(state.section==="sources"){heading("数据来源",sources.length+" 个");
 for(const s of sources){const c=el("article",undefined,"card");c.append(el("h2",s.name,"card-title"),el("p",(markets[s.market]||s.market)+" · "+(s.enabled?"链接采集已配置":"未启用自动采集"),"card-summary"),el("p",s.collected_count?"累计发现 "+s.collected_count+" 条 · 最后新增 "+(s.last_discovered_at||"未知"):"暂无自动采集记录","card-summary"),safeLink(s.homepage,"访问来源"));$("brief-list").append(c)}
 }else{
 const rows=filtered.filter(x=>inSection(x,state.section));
 const label=sections.find(([k])=>k===state.section)?.[1]||"情报";
 const chosen=state.date==="latest"?(radarView?base.map(x=>x.date).sort().at(-1):latest()):state.date;
 heading(label+(state.date==="all"?" · 全部日期":chosen?" · "+chosen:" · 历史简讯"),rows.length+" 条");
 const issue=issues.find(i=>i.date===chosen);
 if(radarView){
 const info=el("p","新品观察 "+all.filter(x=>inSection(x,"radar")).length+" 条 · "+(scope.discovery_sources||[]).length+" 个研究入口 · "+(scope.publishers||[]).length+" 家目标厂商 · 观察不等于发行验证","radar-notice");$("coverage").append(info);
 const d=el("details",undefined,"coverage");d.append(el("summary","雷达来源与跟踪范围"));
 const sourceList=el("div",undefined,"radar-source-list");for(const s of scope.discovery_sources||[]){const row=el("p");row.append(safeLink(s.url,s.name),el("span"," · "+s.purpose+" · "+(s.mode==="manual_only"?"人工入口":s.mode==="rss_editorial"?"已有RSS＋研究":"编辑研究")));sourceList.append(row)}
 d.append(sourceList,el("p","目标厂商："+(scope.publishers||[]).join("、")));$("coverage").append(d)
 }
 if(issue&&!radarView){
  const keys=state.market==="all"?["mini_game","casual_mobile","steam"]:[state.market];
  const covered=keys.filter(k=>issue.coverage?.[k]);
  if(covered.length){
   const strip=el("div",undefined,"coverage-strip");
   strip.append(el("span","本期覆盖","coverage-label"));
   for(const k of covered){const chip=el("span",markets[k],"coverage-chip");chip.title=issue.coverage[k];strip.append(chip)}
   const d=el("details",undefined,"coverage-more");d.append(el("summary","覆盖说明"));
   for(const k of covered)d.append(el("p",markets[k]+"："+issue.coverage[k]));
   strip.append(d);$("coverage").append(strip)
  }
 }
 if(!rows.length)empty("当前筛选下没有已核实情报。可切换栏目或日期。");
 for(const x of rows.slice(0,state.limit))$("brief-list").append(makeCard(x));
 if(rows.length>state.limit)$("more-wrap").append(button("显示更多","more-btn",()=>{state.limit+=40;render()}));
 if(rows.length<6&&state.section==="top"){
  const grid=el("div",undefined,"explore-grid");
  for(const [key,label,meta] of [["radar","海外新品雷达",all.filter(x=>inSection(x,"radar")).length+" 条观察"],["products","产品档案库",products.length+" 款档案"],["mechanic","机制研究",editorial.filter(x=>inSection(x,"mechanic")).length+" 条机制"]]){
   const card=button("","explore-card",()=>changeSection(key));card.append(el("span",label,"explore-title"),el("span",meta,"explore-meta"),el("span","去看看 →","explore-cta"));grid.append(card)
  }
  $("more-wrap").append(grid)
 }
 }
 $("footer-status").textContent="简讯 "+editorial.length+" 条 · 产品 "+products.length+" 款 · 收藏 "+saved.size+" · "+(storageUnavailable?"存储不可用，仅本次会话":"收藏仅本浏览器");
}
$("date").addEventListener("change",e=>{state.date=e.target.value;state.limit=40;render()});
$("source").addEventListener("change",e=>{state.source=e.target.value;state.limit=40;render()});
$("search").addEventListener("input",e=>{state.query=e.target.value.trim();state.limit=40;render()});
$("market-view").addEventListener("click",()=>changeSection("snapshots"));
$("sources-view").addEventListener("click",()=>changeSection("sources"));
async function refresh(){try{$("status").textContent="读取情报中…";const r=await fetch("./data.json",{cache:"no-cache"});if(!r.ok)throw Error("HTTP "+r.status);const d=await r.json();if(!Array.isArray(d.editorial)||!Array.isArray(d.sources))throw Error("数据结构不匹配");state.data=d;$("status").textContent="G2.1 · "+(latest()?"最新刊期 "+latest():"首期日报未归档")+" · 构建 "+String(d.built_at||"").slice(0,16).replace("T"," ")+" UTC";applyRoute()}catch(e){$("status").textContent="读取失败："+e.message;if(!state.data){$("empty").hidden=false;$("empty").textContent="无法读取情报数据，请刷新。"}}}
for(const [id,key] of [["radar-genre","radarGenre"],["radar-stage","radarStage"],["radar-platform","radarPlatform"],["radar-region","radarRegion"],["radar-publisher","radarPublisher"]])$(id).addEventListener("change",e=>{state[key]=e.target.value;state.limit=40;render()});
for(const [id,key] of [["product-genre","productGenre"],["product-platform","productPlatform"],["product-status","productStatus"],["product-publisher","productPublisher"]])$(id).addEventListener("change",e=>{state[key]=e.target.value;state.limit=40;render()});
$("product-reset").addEventListener("click",()=>{state.productGenre=state.productPlatform=state.productStatus=state.productPublisher="all";state.query="";$("search").value="";state.limit=40;render()});
$("refresh").addEventListener("click",refresh);refresh();
