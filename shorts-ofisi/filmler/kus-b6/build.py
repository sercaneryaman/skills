# B6 godwit Short (1080x1920), sports-broadcast look: d3 globe with a representative route Alaska -> Tasmania,
# day counter, player card with a real photo (BLM, CC BY 2.0), distance count-up, scoreboard, word-timed captions.
import json, re, html
B = '/home/user/shorts-ofisi/filmler/kus-b6'
TM = json.load(open(B + '/timing.json'))
segs, words, caps, DUR = TM['segs'], TM['words'], TM['caps'], TM['total']
S = {s['i']: s['start'] for s in segs}; E = {s['i']: s['end'] for s in segs}
r = lambda x: round(x, 3)
norm = lambda s: re.sub(r"[^a-zçğıöşü0-9]", '', s.replace('İ', 'i').replace('I', 'ı').lower())
def Wd(p, ln, nth=0):
    hits = [w['s'] for w in words if w['line'] == ln and norm(w['w']).startswith(norm(p))]
    return r(hits[min(nth, len(hits) - 1)]) if hits else r(S[ln])
T = dict(
    konmadi=Wd('konmadı', 1), alaska=Wd('alaska', 1), cikti=Wd('çıktı', 1),
    ekim13=Wd('13', 2), b6=Wd('b6', 2), kiyi=Wd('kıyı', 2), verici=Wd('sırtında', 2), havalandi=Wd('havalandı', 2),
    g3=Wd('üçüncü', 3), g5=Wd('beşinci', 3), g7=Wd('yedinci', 3), g9=Wd('dokuzuncu', 3), hala=Wd('hâlâ', 3),
    indi=Wd('indi', 4), enaz=Wd('en', 4), km=Wd('13560', 4),
    skor=Wd('skor', 5), y2021=Wd('2021', 5), y2007=Wd('2007', 5), e7=Wd('e7', 5),
    tek=Wd('tek', 6), abone=Wd('abone', 6), bitmedi=Wd('bitmedi', 6),
    S=S, E=E, DUR=DUR)

KEY = ('11', 'hiç', 'konmadı', 'b6', '13.560', '13.050', '11.700', 'hâlâ', 'tek', 'rekoru', 'e7')
cap_html, CW, wi = [], [], 0
for k, c in enumerate(caps):
    ws = c['tr'].split(); sp = []
    for j, w in enumerate(ws):
        t = words[wi]['s']; wi += 1
        hl = any(norm(w).startswith(norm(x)) for x in KEY)
        sp.append(f'<span class="w{" hl" if hl else ""}" id="c{k}w{j}">{html.escape(w)}</span>'); CW.append([f'c{k}w{j}', r(t)])
    cap_html.append(f'<div class="cap" data-cs="{c["s"]}" data-ce="{c["e"]}"><div class="capin">{" ".join(sp)}</div></div>')

F = ''.join(f"@font-face{{font-family:BC;font-weight:{w};src:url(assets/fonts/barlow-condensed-{sub}-{w}-normal.woff2){';unicode-range:U+0100-024F' if sub == 'latin-ext' else ''}}}" for w in (500, 600, 700, 800) for sub in ('latin', 'latin-ext'))
F += ''.join(f"@font-face{{font-family:BA;font-weight:{w};src:url(assets/fonts/barlow-{sub}-{w}-normal.woff2){';unicode-range:U+0100-024F' if sub == 'latin-ext' else ''}}}" for w in (500, 600) for sub in ('latin', 'latin-ext'))
doc = f'''<!doctype html><html><head><meta charset="utf-8">
<script src="assets/lib/gsap.min.js"></script><script src="assets/lib/d3.min.js"></script><script src="assets/lib/topojson-client.min.js"></script>
<style>{F}
html,body{{margin:0;background:#0A1020}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0A1020;font-family:BC;color:#fff}}
#cv{{position:absolute;inset:0}}
.o{{opacity:0}}
/* HUD: day counter, live bug */
#day{{position:absolute;left:60px;top:150px;padding:10px 26px 12px;background:#FFD23F;color:#0A1020;font-weight:800;font-size:92px;line-height:1;letter-spacing:.02em;border-radius:8px;box-shadow:0 8px 30px rgba(0,0,0,.45)}}
#day small{{font-size:44px;font-weight:700;opacity:.75}}
#dayl{{position:absolute;left:62px;top:122px;font-family:BA;font-weight:600;font-size:24px;letter-spacing:.24em;color:#FFD23F}}
#live{{position:absolute;right:60px;top:160px;display:flex;align-items:center;gap:12px;font-weight:700;font-size:34px;letter-spacing:.14em}}
#live i{{width:18px;height:18px;border-radius:50%;background:#FF4D4D;box-shadow:0 0 14px #FF4D4D}}
#rt{{position:absolute;right:60px;top:212px;font-family:BA;font-weight:500;font-size:24px;letter-spacing:.12em;color:#9fb3c8}}
#hook{{position:absolute;left:0;right:0;top:300px;text-align:center;font-weight:800;font-size:120px;line-height:.95;letter-spacing:.01em;text-shadow:0 6px 30px rgba(0,0,0,.6)}}
#hook b{{color:#FF8A3D}}
/* player card */
#card{{position:absolute;left:90px;right:90px;top:330px;background:#0f1a30;border:3px solid #FF8A3D;border-radius:18px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.6)}}
#card img{{display:block;width:100%;height:520px;object-fit:cover}}
#card .bar{{display:flex;justify-content:space-between;align-items:flex-end;padding:18px 28px 22px;background:linear-gradient(90deg,#FF8A3D,#ff6a2a)}}
#card .nm{{font-weight:800;font-size:96px;line-height:.9;color:#0A1020}}
#card .sp{{font-family:BA;font-weight:600;font-size:30px;color:#0A1020;text-align:right;line-height:1.2}}
#date{{position:absolute;left:90px;top:1060px;padding:8px 22px;background:#fff;color:#0A1020;font-weight:800;font-size:52px;letter-spacing:.06em;border-radius:6px}}
#tag{{position:absolute;left:560px;top:560px;width:300px}}
/* still in the air */
#still{{position:absolute;left:0;right:0;top:330px;text-align:center;font-weight:800;font-size:96px;color:#FF4D4D;letter-spacing:.02em;text-shadow:0 0 30px rgba(255,77,77,.5)}}
/* arrival + distance */
#arr{{position:absolute;left:0;right:0;top:300px;text-align:center}}
#arr .k{{font-family:BA;font-weight:600;font-size:34px;letter-spacing:.3em;color:#FFD23F}}
#arr .n{{font-weight:800;font-size:170px;line-height:1;letter-spacing:-.01em}}
#arr .u{{font-weight:700;font-size:56px;letter-spacing:.12em;color:#FF8A3D}}
/* scoreboard */
#board{{position:absolute;left:70px;right:70px;top:300px;border-radius:16px;overflow:hidden;background:rgba(10,16,32,.92);border:2px solid rgba(255,255,255,.12);box-shadow:0 30px 60px rgba(0,0,0,.5)}}
#board .hd{{background:#FFD23F;color:#0A1020;font-weight:800;font-size:56px;letter-spacing:.08em;padding:14px 28px}}
.row{{display:grid;grid-template-columns:70px 1fr 160px 260px;align-items:center;padding:20px 28px;border-top:2px solid rgba(255,255,255,.08);font-weight:700;font-size:54px}}
.row .p{{color:#FFD23F}} .row .y{{color:#9fb3c8;font-weight:600}} .row .d{{text-align:right}}
.row.top{{background:linear-gradient(90deg,rgba(255,138,61,.35),rgba(255,138,61,.05))}}
.row.q .d,.row.q .nm{{color:#FFD23F}}
#note{{position:absolute;left:70px;right:70px;top:860px;font-family:BA;font-weight:600;font-size:34px;color:#cfd9e6;text-align:center}}
#sub{{position:absolute;left:50%;top:1130px;width:420px;margin-left:-210px;text-align:center;font-weight:800;font-size:58px;letter-spacing:.08em;color:#fff;background:#FF4D4D;border-radius:999px;padding:14px 0}}
/* captions: lower third ticker */
.cap{{position:absolute;left:60px;right:60px;top:1330px;display:flex;justify-content:center;visibility:hidden;z-index:9}}
.capin{{font-weight:700;font-size:62px;line-height:1.12;text-align:center;color:#fff;background:rgba(10,16,32,.78);padding:12px 28px 16px;border-left:10px solid #FF8A3D;border-radius:6px}}
.w{{display:inline-block;opacity:0}} .hl{{color:#FFD23F}}
#vig{{position:absolute;inset:0;pointer-events:none;background:radial-gradient(120% 80% at 50% 45%,transparent 60%,rgba(0,0,0,.55) 100%)}}
</style></head><body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}">
<canvas id="cv" width="1080" height="1920"></canvas><div id="vig"></div>
<div id="dayl" class="o">KONMADAN</div><div id="day" class="o">GÜN <span id="dn">1</span><small>/11</small></div>
<div id="live" class="o"><i></i>CANLI</div><div id="rt" class="o">ROTA TEMSİLİ</div>
<div id="hook" class="o"><b>11 GÜN</b><br>HİÇ KONMADI</div>
<div id="card" class="o"><img src="assets/bird.jpg"><div class="bar"><div class="nm">B6</div><div class="sp">Kıyı çamurçulluğu · genç<br><span style="font-weight:500;font-size:24px">fotoğraf: aynı türden bir kuş</span></div></div></div>
<svg id="tag" class="o" viewBox="0 0 300 200"><path d="M10 190 L150 60" stroke="#FFD23F" stroke-width="5" fill="none" stroke-dasharray="10 8"/><rect x="150" y="18" width="140" height="70" rx="10" fill="#FFD23F"/><text x="220" y="64" text-anchor="middle" font-family="BC" font-weight="800" font-size="34" fill="#0A1020">VERİCİ</text></svg>
<div id="date" class="o">13 EKİM 2022 · ALASKA</div>
<div id="still" class="o">HÂLÂ KONMADI!</div>
<div id="arr" class="o"><div class="k">24 EKİM · TAZMANYA · EN AZ</div><div class="n"><span id="kmn">0</span></div><div class="u">KİLOMETRE</div></div>
<div id="board" class="o"><div class="hd">SKOR TABLOSU · KONMADAN UÇUŞ</div>
 <div class="row top" id="r1"><span class="p">1</span><span class="nm">B6</span><span class="y">2022</span><span class="d">≈13.560</span></div>
 <div class="row" id="r2"><span class="p">2</span><span class="nm">4BBRW</span><span class="y">2021</span><span class="d">≈13.050</span></div>
 <div class="row" id="r3"><span class="p">3</span><span class="nm">E7</span><span class="y">2007</span><span class="d">≈11.700</span></div>
 <div class="row q" id="r4"><span class="p">4</span><span class="nm">?</span><span class="y">—</span><span class="d">?</span></div></div>
<div id="note" class="o">Mesafeler kilometre · Tek kuşun rekoru, tür ortalaması değil</div>
<div id="sub" class="o">ABONE OL</div>
{''.join(cap_html)}
<audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
</div>
<script>
(function(){{
const T={json.dumps(T)}, CW={json.dumps(CW)}, DUR={DUR};
const cv=document.getElementById('cv'), g=cv.getContext('2d'), W=1080, H=1920;
const LAND=topojson.feature(LANDJSON, LANDJSON.objects.land), GRAT=d3.geoGraticule10();
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), lerp=(a,b,u)=>a+(b-a)*u, eio=x=>{{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}}, seg=(t,a,b)=>cl((t-a)/(b-a));
// representative routes (not the tracked positions): B6 Alaska -> Tasmania; 4BBRW and E7 Alaska -> New Zealand
const ROUTE=[[-164.5,60.8],[-168,45],[-170,25],[-172,5],[-176,-14],[176,-26],[163,-34],[148.3,-41.05]];
const R2=[[-164.5,60.8],[-170,40],[-174,15],[-178,-10],[178,-28],[175.2,-37.5]], R3=[[-163,60.2],[-167,40],[-171,15],[-176,-12],[178,-27],[174.9,-37.0]];
function dens(pts){{const o=[];for(let i=0;i<pts.length-1;i++){{const ip=d3.geoInterpolate(pts[i],pts[i+1]);for(let k=0;k<24;k++)o.push(ip(k/24))}}o.push(pts[pts.length-1]);return o}}
const RT=dens(ROUTE), RT2=dens(R2), RT3=dens(R3);
const proj=d3.geoOrthographic().clipAngle(90).precision(.4), path=d3.geoPath(proj,g);
function globe(cx,cy,R,rot,a){{
  proj.translate([cx,cy]).scale(R).rotate(rot); g.save(); g.globalAlpha=a;
  const at=g.createRadialGradient(cx,cy,R*.9,cx,cy,R*1.12); at.addColorStop(0,'rgba(80,150,220,.35)'); at.addColorStop(1,'rgba(80,150,220,0)');
  g.fillStyle=at; g.beginPath(); g.arc(cx,cy,R*1.12,0,7); g.fill();
  const sea=g.createRadialGradient(cx-R*.35,cy-R*.4,R*.1,cx,cy,R); sea.addColorStop(0,'#1b5583'); sea.addColorStop(1,'#0d2a48');
  g.beginPath(); path({{type:'Sphere'}}); g.fillStyle=sea; g.fill();
  g.beginPath(); path(GRAT); g.strokeStyle='rgba(255,255,255,.08)'; g.lineWidth=1; g.stroke();
  g.beginPath(); path(LAND); g.fillStyle='#2c4b66'; g.fill(); g.strokeStyle='rgba(200,225,245,.55)'; g.lineWidth=1.2; g.stroke();
  g.restore();
}}
function line(pts,u,col,w,a,glow){{if(u<=0)return; const n=Math.max(2,Math.round(pts.length*u)); g.save(); g.globalAlpha=a; g.beginPath(); path({{type:'LineString',coordinates:pts.slice(0,n)}});
  if(glow){{g.shadowColor=col; g.shadowBlur=18}} g.strokeStyle=col; g.lineWidth=w; g.lineCap='round'; g.stroke(); g.restore(); return pts[n-1]}}
function dot(c,rad,col,a){{const p=proj(c); if(!p)return; g.save(); g.globalAlpha=a; g.shadowColor=col; g.shadowBlur=24; g.fillStyle=col; g.beginPath(); g.arc(p[0],p[1],rad,0,7); g.fill(); g.restore()}}
function pin(c,label,a){{const p=proj(c); if(!p||a<=0)return; g.save(); g.globalAlpha=a; g.fillStyle='#FFD23F'; g.beginPath(); g.arc(p[0],p[1]-46,18,0,7); g.fill(); g.beginPath(); g.moveTo(p[0]-12,p[1]-38); g.lineTo(p[0],p[1]); g.lineTo(p[0]+12,p[1]-38); g.fill();
  g.font='700 40px BC'; g.textAlign='left'; g.fillStyle='#fff'; g.shadowColor='rgba(0,0,0,.8)'; g.shadowBlur=8; g.fillText(label,p[0]+28,p[1]-34); g.restore()}}
// progress of the bird along the route through the voice
function birdU(t){{const k=[[T.cikti-.2,0],[T.havalandi,.04],[T.g3,.25],[T.g5,.45],[T.g7,.65],[T.g9,.85],[T.indi,1]];
  if(t<=k[0][0])return 0; for(let i=0;i<k.length-1;i++)if(t<k[i+1][0])return lerp(k[i][1],k[i+1][1],eio((t-k[i][0])/(k[i+1][0]-k[i][0]))); return 1}}
function frame(t){{
  g.setTransform(1,0,0,1,0,0); const bg=g.createLinearGradient(0,0,0,H); bg.addColorStop(0,'#0A1020'); bg.addColorStop(1,'#071025'); g.fillStyle=bg; g.fillRect(0,0,W,H);
  for(let i=0;i<120;i++){{const x=(Math.sin(i*91.7)*.5+.5)*W, y=(Math.sin(i*37.3)*.5+.5)*H; g.fillStyle=`rgba(255,255,255,${{.15+.25*((Math.sin(i*7.1+t*1.5)+1)/2)}})`; g.fillRect(x,y,1.6,1.6)}}
  const u=birdU(t), here=RT[Math.min(RT.length-1,Math.floor(u*(RT.length-1)))];
  // camera: hook wide, card scene small globe low, flight follows the bird, arrival zooms to Tasmania, board pulls back
  const card=seg(t,T.ekim13-.3,T.ekim13+.4)*(1-seg(t,T.S[3]-.4,T.S[3]+.2));
  const fol=seg(t,T.S[3]-.4,T.S[3]+.4), arr=eio(seg(t,T.indi-.3,T.indi+.8)), brd=eio(seg(t,T.skor-.4,T.skor+.6));
  let cx=540, cy=lerp(980,1250,card), R=lerp(470,320,card);
  let rot=[-lerp(-178,here[0],fol), -lerp(10,here[1]*.85,fol)];
  if(arr>0){{rot=[-lerp(here[0],150,arr),-lerp(here[1],-36,arr)]; R=lerp(R,780,arr*(1-brd)); cy=lerp(cy,1080,arr)}}
  if(brd>0){{rot=[-lerp(150,-178,brd),-lerp(-36,-5,brd)]; R=lerp(R,420,brd); cy=lerp(cy,1180,brd)}}
  globe(cx,cy,R,rot,1);
    line(RT,1,'rgba(255,138,61,.45)',4,1,false);
  const hk=eio(seg(t,0,1.4))*(1-seg(t,T.cikti-.4,T.cikti)); if(hk>0)line(RT,hk,'#FFD23F',6,1-seg(t,T.cikti-.4,T.cikti),true);
  const tip=line(RT,Math.max(u,.001),'#FF8A3D',7,1,true);
  if(t>T.cikti-.3) dot(here,11,'#fff',1);
  if(brd>0){{line(RT2,1,'#9fb3c8',4,brd*.8,false); line(RT3,1,'#5f7a96',4,brd*.6,false)}}
  pin([-164.5,60.8],'ALASKA',seg(t,T.alaska-.2,T.alaska+.3)*(1-arr));
  pin([148.3,-41.05],'ANSONS BAY',seg(t,T.indi-.1,T.indi+.4)*(1-brd));
  // confetti at arrival
  const cf=seg(t,T.km,T.km+2.2); if(cf>0&&cf<1){{for(let i=0;i<120;i++){{const a=i*2.4, sp=300+((i*53)%200), x=((i*97)%1080)+Math.sin(i+t*3)*30, y=-40+cf*(1300+((i*41)%500));
    g.fillStyle=['#FF8A3D','#FFD23F','#fff','#FF4D4D'][i%4]; g.globalAlpha=1-cf; g.save(); g.translate(x,y); g.rotate(i+t*6); g.fillRect(-7,-3,14,6); g.restore()}} g.globalAlpha=1}}
}}
const tl=gsap.timeline({{paused:true}});
const IN=(id,a,b,v={{y:24}})=>{{tl.fromTo(id,{{opacity:0,...v}},{{opacity:1,y:0,x:0,scale:1,duration:.3,ease:'power3.out'}},a); if(b!=null)tl.to(id,{{opacity:0,duration:.25}},b)}};
['#day','#dayl','#live','#rt'].forEach(id=>tl.set(id,{{opacity:1}},0));
tl.set('#hook',{{opacity:1}},0); tl.to('#hook',{{opacity:0,duration:.3}},T.S[2]-.35);
IN('#card',T.ekim13-.2,T.S[3]-.35,{{y:60,scale:.94}}); IN('#tag',T.verici-.1,T.S[3]-.35,{{x:-30}}); IN('#date',T.ekim13,T.S[3]-.35,{{x:-40}});
IN('#still',T.hala-.1,T.S[4]-.3,{{scale:1.3}}); tl.to('#still',{{scale:1.06,duration:.12,yoyo:true,repeat:5}},T.hala+.3);
IN('#arr',T.indi-.1,T.skor-.3,{{scale:.8}});
const km={{v:0}}; tl.to(km,{{v:13560,duration:1.6,ease:'power2.out',onUpdate:()=>{{document.getElementById('kmn').textContent=Math.round(km.v).toLocaleString('tr-TR')}}}},T.km-.1);
IN('#board',T.skor-.15,null,{{y:-40}}); ['#r2','#r3','#r4'].forEach(id=>tl.set(id,{{opacity:0}},0));
tl.fromTo('#r2',{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.3}},T.y2021-.1); tl.fromTo('#r3',{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.3}},T.y2007-.1);
tl.fromTo('#r4',{{opacity:0}},{{opacity:1,duration:.2}},T.bitmedi-.3); tl.to('#r4',{{opacity:.25,duration:.25,yoyo:true,repeat:7}},T.bitmedi);
tl.to('#r1',{{backgroundColor:'rgba(255,138,61,.55)',duration:.25,yoyo:true,repeat:3}},T.tek-.1);
IN('#note',T.tek-.1,null); IN('#sub',T.abone-.1,null,{{scale:.5}});
// day counter follows the voice
const DAY=[[0,1],[T.g3-.05,3],[T.g5-.05,5],[T.g7-.05,7],[T.g9-.05,9],[T.indi-.05,11]];
DAY.forEach(([tt,d])=>{{tl.call(()=>{{}},null,tt); tl.set('#dn',{{textContent:String(d)}},tt); if(tt>0)tl.fromTo('#day',{{scale:1.18}},{{scale:1,duration:.25,ease:'back.out(3)'}},tt)}});
tl.to(['#day','#dayl','#live','#rt'],{{opacity:0,duration:.3}},T.skor-.3);
document.querySelectorAll('.cap').forEach(el=>{{const s=+el.dataset.cs,e=+el.dataset.ce; tl.set(el,{{visibility:'visible'}},s); tl.set(el,{{visibility:'hidden'}},Math.max(s+.2,e));
  tl.fromTo(el.querySelector('.capin'),{{x:-30,opacity:.4}},{{x:0,opacity:1,duration:.18,ease:'power2.out'}},s)}});
CW.forEach(([id,t])=>tl.fromTo('#'+id,{{opacity:0,y:8}},{{opacity:1,y:0,duration:.14,ease:'power2.out'}},Math.max(0,t-.05)));
const clk={{t:0}}; tl.to(clk,{{t:DUR,duration:DUR,ease:'none',onUpdate:()=>frame(clk.t)}},0); frame(0);
tl.to({{}},{{duration:.001}},DUR-.001);
window.__timelines=window.__timelines||{{}}; window.__timelines.root=tl;
}})();
</script></body></html>'''
land = open(B + '/proj/assets/lib/land-50m.json').read()
doc = doc.replace('<script>\n(function(){', '<script>const LANDJSON=' + land + ';\n(function(){', 1)
open(B + '/proj/index.html', 'w').write(doc)
json.dump(T, open(B + '/cues.json', 'w'), indent=1)
print('written', len(doc), DUR)
