"""Live dashboard for the example app. Run: python examples/dashboard.py"""
import time
from collections import deque

import uvicorn
from fastapi import Request
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse

from examples.app import app, settings

events = deque(maxlen=5000)
banned: set[str] = set()
state = {"lockdown": False}


@app.middleware("http")
async def record(request: Request, call_next):
    path = request.url.path
    if not path.startswith(("/auth", "/public", "/api")):
        return await call_next(request)
    forwarded = request.headers.get("x-forwarded-for")
    ip = (forwarded.split(",")[0] if forwarded else request.client.host).strip()[:45]
    start = time.perf_counter()
    if state["lockdown"]:
        response = JSONResponse({"detail": "Emergency block is on"}, 503)
    elif ip in banned:
        response = JSONResponse({"detail": "Banned"}, 403)
    else:
        response = await call_next(request)
    headers = {k: v for k, v in response.headers.items()
               if k.startswith(("ratelimit", "x-ratelimit", "retry"))}
    events.append((time.time(), f"{request.method} {path}", response.status_code, ip,
                   round((time.perf_counter() - start) * 1000, 2), headers))
    return response


@app.get("/stats", include_in_schema=False)
async def stats():
    return {"events": list(events), "banned": list(banned),
            "lockdown": state["lockdown"], "failOpen": settings.FAIL_OPEN}


@app.post("/control", include_in_schema=False)
async def control(request: Request):
    # The custom header stops other websites from calling this from your browser.
    if request.headers.get("x-dashboard") != "1":
        return JSONResponse({"detail": "Forbidden"}, 403)
    body = await request.json()
    if "lockdown" in body:
        state["lockdown"] = bool(body["lockdown"])
    if body.get("reset"):
        events.clear()
    if "ip" in body:
        banned.symmetric_difference_update({str(body["ip"])})
    return {"ok": True}


PAGE = r"""<!doctype html>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Rate limiter monitor</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=JetBrains+Mono&display=swap">
<style>
:root{color-scheme:dark}
body{margin:0;background:#0B0F19;color:#E5E7EB;font:14px Inter,system-ui,sans-serif}
main{max-width:1200px;margin:auto;padding:20px}
header,.bar{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}
.card{background:#111827;border:1px solid #1F2937;border-radius:10px;padding:14px;overflow:auto}
.kpis,.split{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));margin:12px 0}
.split{grid-template-columns:repeat(auto-fit,minmax(min(100%,460px),1fr))}
h1{font-size:20px}h2{font-size:15px;margin:0 0 10px}
.num,td,.mono{font-family:"JetBrains Mono",Consolas,monospace;font-variant-numeric:tabular-nums}
.num{font-size:28px;margin:6px 0}.mute{color:#9CA3AF;font-size:12px}
svg{width:100%;display:block}
table{width:100%;border-collapse:collapse}td,th{text-align:left;padding:7px 4px;border-bottom:1px solid #1F2937}
input,select{font:inherit;background:#0B0F19;color:#E5E7EB;border:1px solid #374151;border-radius:6px;padding:5px}
button{font:inherit;background:#1F2937;color:#E5E7EB;border:1px solid #374151;border-radius:6px;padding:6px 10px;cursor:pointer}
button.on{border-color:#06B6D4;color:#06B6D4}button.danger{border-color:#EF4444;color:#EF4444}
</style>
<main>
<header><h1>Rate limiter monitor</h1><div><button id="sim">Simulate traffic</button> <button id="lock" class="danger">Emergency block</button></div></header>
<div id="warnBox" class="card" style="border-color:#EF4444;color:#EF4444;margin-top:12px" hidden></div>
<div class="card" style="margin-top:12px"><h2>Request tester</h2>
<select id="tm"><option>GET<option>POST</select> <input id="tu" value="/api/export" size="42" aria-label="Path"> <label>Client IP <input id="ti" value="10.0.0.1" size="14"></label> <label>Count <input id="tn" type="number" value="10" min="1" max="500" style="width:70px"></label> <label>Delay ms <input id="td" type="number" value="100" min="0" style="width:70px"></label> <button id="run">Send requests</button> <button id="haltBtn">Stop</button>
<div class="mono mute" id="out">Results appear here.</div></div>
<div class="kpis">
<div class="card">Requests per second<div class="num" id="rps">0.0</div><svg id="sp1" viewBox="0 0 100 24" height="24" preserveAspectRatio="none"></svg><div class="mute" id="delta">Last 10 seconds</div></div>
<div class="card">Blocked (HTTP 420)<div class="num" id="rate">0%</div><svg id="sp2" viewBox="0 0 100 24" height="24" preserveAspectRatio="none"></svg><div class="mute">Turns red above your alert level</div></div>
<div class="card">p99 response time<div class="num" id="p99">0 ms</div><div class="mute">Whole request, including the limit check</div></div>
<div class="card">Fail mode<div class="num" id="mode">...</div><div class="mute" id="statusLine"></div></div>
</div>
<div class="kpis" id="more"></div>
<div class="card" style="margin-bottom:12px"><div class="bar"><h2>Endpoint breakdown</h2><button id="csv">Export CSV</button></div><table><thead><tr><th>Endpoint<th>Requests<th>Allowed<th>420s<th>Blocked %<th>Avg ms<th>p95 ms<th>Last retry-after</tr></thead><tbody id="eps"></tbody></table></div>
<div class="card" style="margin-bottom:12px"><h2>Status codes</h2><div id="codes"></div></div>
<div class="card"><div class="bar"><h2>Traffic: <span style="color:#10B981">allowed</span> and <span style="color:#EF4444">rejected</span></h2><div id="wins"></div></div>
<svg id="chart" viewBox="0 0 600 160" height="220" preserveAspectRatio="none"></svg><div class="mute mono" id="peak"></div></div>
<div class="split">
<div class="card"><h2>Top throttled clients</h2><table><thead><tr><th>Client<th>Requests<th>420s<th></tr></thead><tbody id="clients"></tbody></table></div>
<div class="card"><h2>Active rules</h2><table><thead><tr><th>Endpoint<th>Algorithm<th>Limit</tr></thead><tbody id="rules"></tbody></table></div>
</div>
<div class="card"><h2>Recent requests</h2><div class="bar"><div class="mute">Point at a row to see its rate limit headers.</div><div><input id="search" placeholder="Filter by path or IP" aria-label="Filter"> <select id="only" aria-label="Status"><option value="">All statuses<option>200<option>403<option>420<option>422<option>503</select> <label>Alert above <input id="limit" type="number" value="20" style="width:60px">% blocked</label> <button id="reset">Clear history</button></div></div><table><tbody id="log"></tbody></table></div>
</main>
<script>
let span=60,data={events:[],banned:[]};
const esc=s=>String(s).replace(/[&<>"]/g,c=>`&#${c.charCodeAt(0)};`);
const mask=ip=>ip.includes(".")?ip.replace(/\.\d+$/,".x"):ip;
const api=body=>fetch("/control",{method:"POST",headers:{"x-dashboard":"1","content-type":"application/json"},body:JSON.stringify(body)}).then(draw);
rules.innerHTML=[["POST /auth/login","3/min, 10/h"],["POST /auth/register","2/min, 5/h"],["GET /api/export","5/min"],["GET /api/me","60/min"],["GET /public/search","50/min"],["GET /public/products","100/min"]].map(([e,l])=>`<tr><td>${e}<td>Sliding window<td>${l}`).join("");
function setWin(s){span=s;wins.innerHTML=[[60,"1m"],[900,"15m"],[3600,"1h"]].map(([v,n])=>`<button class="${v===s?"on":""}" onclick="setWin(${v})">${n}</button>`).join(" ");draw()}
const line=(v,max,w,h)=>v.map((y,i)=>`${i/(v.length-1)*w},${h-y/max*(h-2)}`).join(" ");
async function draw(){
  try{data=await (await fetch("/stats")).json()}catch(e){statusLine.textContent="Server unreachable. Restart dashboard.py.";return}
  const ev=data.events,now=Date.now()/1000,n=60,ok=Array(n).fill(0),bad=Array(n).fill(0);
  let cur=0,prev=0;const by={};
  for(const [t,,s,ip] of ev){
    const age=Math.max(0,now-t);
    if(age<10)cur++;else if(age<20)prev++;
    if(age<span)(s<400?ok:bad)[n-1-Math.floor(age/span*n)]++;
    const c=by[ip]??={all:0,hit:0};c.all++;if(s===420)c.hit++;
  }
  const total=ok.map((v,i)=>v+bad[i]),max=Math.max(4,...total),hits=ev.filter(e=>e[2]===420).length,pc=ev.length?hits/ev.length*100:0;
  rps.textContent=(cur/10).toFixed(1);
  delta.textContent=prev?`${Math.round((cur-prev)/prev*100)}% vs the 10 seconds before`:"Last 10 seconds";
  rate.textContent=pc.toFixed(1)+"%";rate.style.color=pc>+limit.value?"#EF4444":"";
  const ms=ev.map(e=>e[4]).sort((a,b)=>a-b);p99.textContent=(ms[Math.floor(ms.length*.99)]||0)+" ms";
  mode.textContent=data.failOpen?"Fail-open":"Fail-closed";
  statusLine.textContent=data.lockdown?"Emergency block is rejecting all traffic":"Limiter active";
  warnBox.hidden=!(pc>+limit.value);warnBox.textContent=`Alert: ${pc.toFixed(1)}% of stored requests were blocked by the limit.`;
  lock.textContent=data.lockdown?"Lift emergency block":"Emergency block";
  const area=(v,c)=>`<polygon fill="${c}" fill-opacity=".45" stroke="${c}" points="0,160 ${line(v,max,600,160)} 600,160"/>`;
  chart.innerHTML=area(total,"#EF4444")+area(ok,"#10B981");
  peak.textContent=`Scale: 0 to ${max} requests per ${+(span/n).toFixed(0)}s`;
  const spark=(v,c)=>`<polyline fill="none" stroke="${c}" points="${line(v,Math.max(1,...v),100,24)}"/>`;
  sp1.innerHTML=spark(total,"#06B6D4");sp2.innerHTML=spark(bad,"#EF4444");
  const q=(v,f)=>v.length?v[Math.min(v.length-1,Math.floor(v.length*f))]:0,avg=v=>v.length?(v.reduce((a,b)=>a+b,0)/v.length).toFixed(2):0;
  const perSec={},ep={},st={};
  for(const [t,name,s,,d,h] of ev){
    const k=Math.floor(t);perSec[k]=(perSec[k]||0)+1;st[s]=(st[s]||0)+1;
    const e=ep[name]??={ms:[],ok:0,hit:0,retry:"none"};e.ms.push(d);
    if(s<400)e.ok++;if(s===420){e.hit++;e.retry=h["retry-after"]?h["retry-after"]+"s":e.retry}
  }
  const good=ev.filter(e=>e[2]<400).length;
  more.innerHTML=[["Total requests",ev.length],["Allowed",good],["Rejected by limit (420)",hits],["Other rejections",ev.length-good-hits],["Unique clients",Object.keys(by).length],["Peak requests in 1s",Math.max(0,...Object.values(perSec))],["Average / median ms",`${avg(ms)} / ${q(ms,.5)}`],["p95 / max ms",`${q(ms,.95)} / ${q(ms,1)}`]].map(([l,v])=>`<div class="card">${l}<div class="num">${v}</div></div>`).join("");
  eps.innerHTML=Object.entries(ep).sort((a,b)=>b[1].ms.length-a[1].ms.length).map(([name,e])=>{const m=[...e.ms].sort((a,b)=>a-b);return `<tr><td>${esc(name)}<td>${m.length}<td>${e.ok}<td>${e.hit}<td>${Math.round(e.hit/m.length*100)}%<td>${avg(m)}<td>${q(m,.95)}<td>${esc(e.retry)}`}).join("");
  codes.innerHTML=Object.entries(st).map(([c,n])=>`<div class="mono">${c}: ${n}<div style="height:8px;margin:3px 0 8px;width:${n/ev.length*100}%;background:${c<400?"#10B981":"#EF4444"}"></div></div>`).join("")||"No requests yet.";
  data.banned.forEach(ip=>by[ip]??={all:0,hit:0});
  clients.innerHTML=Object.entries(by).sort((a,b)=>b[1].hit-a[1].hit).slice(0,6).map(([ip,c])=>`<tr><td>${esc(mask(ip))}<td>${c.all}<td>${c.hit}<td><button data-ip="${esc(ip)}">${data.banned.includes(ip)?"Unban":"Ban"}</button>`).join("");
  log.innerHTML=ev.filter(e=>(!only.value||e[2]==only.value)&&`${e[1]} ${mask(e[3])}`.toLowerCase().includes(search.value.toLowerCase())).slice(-20).reverse().map(([t,name,s,ip,d,h])=>`<tr title="${esc(Object.entries(h).map(x=>x.join(": ")).join("\n")||"No rate limit headers")}"><td>${new Date(t*1000).toLocaleTimeString()}<td>${esc(name)}<td>${esc(mask(ip))}<td>${d} ms<td style="color:${s<400?"#10B981":"#EF4444"}">${s}`).join("");
}
csv.onclick=()=>{
  const rows=["time,endpoint,status,client,ms",...data.events.map(([t,n,s,ip,d])=>[new Date(t*1000).toISOString(),n,s,mask(ip),d].map(v=>`"${String(v).replace(/"/g,'""').replace(/^[=+\-@]/,"'$&")}"`).join(","))];
  const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([rows.join("\n")],{type:"text/csv"}));a.download="requests.csv";a.click();
};
let halt=false;
haltBtn.onclick=()=>halt=true;
reset.onclick=()=>api({reset:true});
run.onclick=async()=>{
  const url=tu.value.trim();
  if(!/^\/(auth|public|api)\//.test(url)){out.textContent="Path must start with /auth/, /public/ or /api/";return}
  run.disabled=true;halt=false;const res={};
  const count=Math.min(500,+tn.value||1);
  try{
    for(let i=0;i<count&&!halt;i++){
      const r=await fetch(url,{method:tm.value,headers:{"X-Forwarded-For":ti.value.trim()}});
      res[r.status]=(res[r.status]||0)+1;
      out.textContent=`Sent ${i+1} of ${count}. `+Object.entries(res).map(([c,n])=>`${c}: ${n}`).join(", ");
      await new Promise(f=>setTimeout(f,+td.value||0));
    }
  }catch(e){out.textContent="Request failed. Check the server and the client IP."}
  run.disabled=false;
};
clients.onmousedown=e=>{const ip=e.target.dataset.ip;if(ip)api({ip})};
lock.onclick=()=>{if(data.lockdown||confirm("Reject all API traffic?"))api({lockdown:!data.lockdown})};
sim.onclick=async()=>{
  sim.disabled=true;
  const t=[["POST","/auth/login?username=a&password=b"],["GET","/public/products"],["GET","/api/me"],["GET","/api/export"]];
  for(let i=0;i<80;i++){const [method,url]=t[i%t.length];await fetch(url,{method,headers:{"X-Forwarded-For":`192.168.1.${10+(i%7%3)}`}});await new Promise(r=>setTimeout(r,120))}
  sim.disabled=false;
};
setWin(60);setInterval(draw,1000);
</script>"""


@app.get("/", include_in_schema=False)
async def home():
    return RedirectResponse("/dashboard")


@app.get("/dashboard", response_class=HTMLResponse, include_in_schema=False)
async def dashboard_page():
    return PAGE


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)