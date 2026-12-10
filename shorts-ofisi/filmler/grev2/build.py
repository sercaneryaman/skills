# Grev v2 (1080x1920): museum images + real animation layers. Scene timings from ses/words.json (stable-ts) and
# ses/lines_t.json (line start/end after assembly). Animated: strike-through hook, falling mallet + dust, d3 map with
# Nile drawn and zoom to Thebes, brush-stroke paint reveal, coin -> sack, five sacks dropping, wheat->bread / barley->beer,
# sacks draining, flipping day tiles, walking/sitting workers past a guard post, sun arc, delay/strike cycle,
# reading-light sweep on the real papyrus, timeline with a growing 400-year bracket, stamp, end card.
import json, re, html
from PIL import Image
B = '/home/user/shorts-ofisi/filmler/grev2'
WORDS = [(w, float(s), float(e)) for w, s, e in json.load(open(B + '/ses/words.json'))]
LT = json.load(open(B + '/ses/lines_t.json'))            # [[start, end], ...] for the 12 lines
DUR = round(LT[-1][1] + 1.6, 2)
S = [None] + [round(a, 3) for a, b in LT]; E = [None] + [round(b, 3) for a, b in LT]
r = lambda x: round(x, 3)
norm = lambda s: re.sub(r"[^a-zçğıöşüâ0-9]", '', s.replace('İ', 'i').replace('I', 'ı').lower())
def W(p, after=0.0, end=False):
    for w, s, e in WORDS:
        if s >= after - 1e-6 and norm(w).startswith(norm(p)): return r(e if end else s)
    raise SystemExit('kelime yok: ' + p)
T = dict(S=S, E=E, DUR=DUR)
T['koleler'] = W('köleler'); T['maasli'] = W('maaşlı'); T['grev1'] = W('grevini'); T['baslatti'] = W('başlattı')
T['milattan'] = W('milattan'); T['misir'] = W('mısır', S[3]); T['krallar'] = W('krallar'); T['oyar'] = W('kazar')
T['boyar'] = W('boyar'); T['para'] = W('para', S[4]); T['tahildir'] = W('tahıldır'); T['bes'] = W('beş')
T['cuval'] = W('çuval'); T['bugday'] = W('buğday'); T['arpa'] = W('arpa'); T['ama1'] = W('ama', S[6])
T['gelmez'] = W('gelmez'); T['ardindan'] = W('ardından'); T['daha'] = W('daha', T['ardindan'])
T['aletler'] = W('aletlerini'); T['yere'] = W('yere'); T['nobet'] = W('nöbet'); T['tapinak'] = W('tapınağın')
T['otur'] = W('oturur'); T['yetkili'] = W('yetkililer'); T['kalkmaz'] = W('kalkmazlar')
T['tahil_gelir'] = W('gelir', S[9]); T['sorun'] = W('sorun'); T['yine'] = W('yine'); T['grevler'] = W('grevler')
T['surpriz'] = W('sürpriz'); T['papirus'] = W('papirüse'); T['roma'] = W('roma'); T['dortyuz'] = W('dört')
T['eski2'] = W('eski', T['dortyuz']); T['torino'] = W('torino'); T['iste'] = W('işte'); T['kaydi'] = W('kaydı')
T['yani'] = W('yani'); T['sonsuz'] = W('sonsuzluk'); T['gecikme'] = W('gecikmesiyle'); T['durdu'] = W('durdu', end=True)

# ---------------- background shots
IMG = {}
def size(f):
    if f not in IMG: IMG[f] = Image.open(f'{B}/proj/assets/img/{f}').size
    return IMG[f]
SH = []
def cover(i, f, s, e, fx=.5, fy=.5, z0=1.0, z1=1.12, fade=.35, g='warm'):
    SH.append(dict(i=i, f=f, s=r(s), e=r(e), m='cover', fx=fx, fy=fy, z0=z0, z1=z1, fade=fade, g=g))
def pan(i, f, s, e, a=0.0, b=1.0, fade=.35, g='warm'):
    SH.append(dict(i=i, f=f, s=r(s), e=r(e), m='pan', a=a, b=b, fade=fade, g=g))
def card(i, f, s, e, z0=1.0, z1=1.1, fade=.35, top=560, g='warm'):
    SH.append(dict(i=i, f=f, s=r(s), e=r(e), m='card', z0=z0, z1=z1, fade=fade, g=g, top=top))
def plain(i, s, e, fade=.3):                               # dark papyrus backdrop for drawn scenes
    SH.append(dict(i=i, f='wm_grev_p01.jpg', s=r(s), e=r(e), m='plain', fade=fade, g='dark'))
cover('b1', 'met_544654.jpg', 0, S[2] - .3, fx=.88, fy=.09, z0=2.3, z1=2.7, fade=.01)
plain('b2', S[2] - .35, S[3] - .3)
plain('b3', S[3] - .35, S[4] - .3)
cover('b4a', 'met_544655.jpg', S[4] - .35, T['boyar'] - .45, fx=.6, fy=.3, z0=1.7, z1=1.35)
cover('b4b', 'met_548572.jpg', T['boyar'] - .5, T['para'] - .35, fx=.55, fy=.42, z0=1.0, z1=1.0, g='gray')
pan('b4c', 'met_548574.jpg', T['para'] - .4, S[5] - .3, a=.05, b=.35)
pan('b5', 'met_544555.jpg', S[5] - .35, S[6] - .3, a=.1, b=.6, g='dim')
plain('b6', S[6] - .35, S[7] - .3)
plain('b7a', S[7] - .35, T['nobet'] - .35)
card('b7b', 'px_3332617.jpg', T['nobet'] - .4, S[8] - .3, z0=1.0, z1=1.12, top=520)
cover('b8', 'px_3336921.jpg', S[8] - .35, S[9] - .3, fx=.5, fy=.45, z0=1.05, z1=1.15, g='dim')
pan('b9', 'met_548354.jpg', S[9] - .35, S[10] - .3, a=.2, b=.6, g='dim')
pan('b10', 'wm_grev_p01.jpg', S[10] - .35, S[11] - .3, a=.05, b=.45, g='paper')
plain('b11', S[11] - .35, T['torino'] - .3)
cover('b11b', 'wm_grev_p01.jpg', T['torino'] - .35, S[12] - .3, fx=.5, fy=.5, z0=1.0, z1=1.1, g='paper')
cover('b12a', 'wm_grev_p01.jpg', S[12] - .35, T['yani'] - .3, fx=.3, fy=.5, z0=1.3, z1=1.2, g='paper')
cover('b12b', 'met_544654.jpg', T['yani'] - .35, DUR, fx=.88, fy=.09, z0=2.0, z1=2.35)

def shot_html(sh):
    w, h = size(sh['f']); src = f"assets/img/{sh['f']}"
    if sh['m'] in ('cover', 'plain'):
        fx, fy = sh.get('fx', .5), sh.get('fy', .5); s = max(1080 / w, 1920 / h); Wd, Hd = w * s, h * s
        L = min(0, max(1080 - Wd, 540 - fx * Wd)); Tp = min(0, max(1920 - Hd, 960 - fy * Hd))
        inner = f'<img class="im" src="{src}" style="width:{Wd:.0f}px;height:{Hd:.0f}px;left:{L:.0f}px;top:{Tp:.0f}px;transform-origin:{fx*Wd:.0f}px {fy*Hd:.0f}px">'
    elif sh['m'] == 'pan':
        s = 1920 / h; Wd, Hd = w * s, h * s
        sh['x0'] = -sh['a'] * (Wd - 1080); sh['x1'] = -sh['b'] * (Wd - 1080)
        inner = f'<img class="im" src="{src}" style="width:{Wd:.0f}px;height:{Hd:.0f}px;left:0;top:0">'
    else:
        cw = 960; ch = cw * h / w
        inner = (f'<img class="bg" src="{src}"><div class="card" style="top:{sh["top"]}px;width:{cw}px;height:{ch:.0f}px;margin-left:-{cw//2}px">'
                 f'<img class="im" src="{src}" style="width:100%;height:100%;left:0;top:0;transform-origin:50% 50%"></div>')
    return f'<div class="shot g-{sh["g"]}" id="{sh["i"]}">{inner}<div class="shade"></div></div>'

# ---------------- captions (display numerals where the voice reads them as words)
DISPSEQ = [(['bin', 'yüz', 'ellili', 'yıllar.'], "1150'ler."), (['beş'], '5'), (['dört', 'yüz'], '400')]
DISP = {}
toks = [norm(w) for w, _, _ in WORDS]
for seq, out in DISPSEQ:
    ns = [norm(x) for x in seq]
    for k in range(len(toks) - len(ns) + 1):
        if toks[k:k + len(ns)] == ns:
            DISP[k] = (out, k + len(ns) - 1)
            for j in range(k + 1, k + len(ns)): DISP[j] = ('', None)
            break
KEY = ('köleler', 'maaşlı', 'grevini', 'tahıldır', 'gelmez', 'daha.', 'oturur.', 'kalkmazlar.', 'bitmez.', 'sürpriz',
       'eski', 'kaydı.', 'gecikmesiyle')
chunks, cur = [], []
for k, (w, s, e) in enumerate(WORDS):
    cur.append((k, w, s, e)); nxt = WORDS[k + 1][1] if k + 1 < len(WORDS) else 99
    if w[-1] in '.?:!,' or len(cur) >= 4 or nxt - e > .45: chunks.append(cur); cur = []
if cur: chunks.append(cur)
cap_html, CW = [], []
for c, ch in enumerate(chunks):
    sp = []
    for k, w, s, e in ch:
        d = DISP.get(k)
        if d and d[0] == '': continue
        txt = d[0] if d else w; e2 = WORDS[d[1]][2] if d else e
        hl = norm(w) in [norm(x) for x in KEY]
        sp.append(f'<span class="w{" hl" if hl else ""}" id="w{k}">{html.escape(txt)}</span>'); CW.append([f'w{k}', r(s), r(e2)])
    if not sp: continue
    cs = ch[0][2] - .08; ce = chunks[c + 1][0][2] - .08 if c + 1 < len(chunks) else ch[-1][3] + .5
    ce = min(ce, ch[-1][3] + .9)
    cap_html.append(f'<div class="cap" data-cs="{r(cs)}" data-ce="{r(ce)}"><div class="capin">{" ".join(sp)}</div></div>')

FF = ''.join(f"@font-face{{font-family:{fam};font-weight:{wt};font-style:{st};src:url(assets/fonts/{fn}-{sub}-{wt}-{st}.woff2){';unicode-range:U+0100-024F,U+1E00-1EFF' if sub == 'latin-ext' else ''}}}"
             for fam, fn, wts, st in (('NS', 'noto-serif', (700, 900), 'normal'), ('CZ', 'cinzel', (700, 900), 'normal'), ('IN', 'inter', (400, 600, 800), 'normal'))
             for wt in wts for sub in ('latin', 'latin-ext'))

# ---------------- SVG pieces
SACK = ('<g class="sack"><path d="M-46 -60 Q-58 -20 -56 30 Q-54 62 0 64 Q54 62 56 30 Q58 -20 46 -60 Q30 -74 0 -72 Q-30 -74 -46 -60Z" '
        'fill="#C9A46A" stroke="#3a2a14" stroke-width="5"/><path d="M-30 -66 Q0 -82 30 -66" fill="none" stroke="#3a2a14" stroke-width="6"/>'
        '<path d="M-20 -40 Q0 -20 22 -38 M-28 0 Q0 18 30 -2" fill="none" stroke="#a7834c" stroke-width="4"/></g>')
def worker(x, k):  # walking worker: head, torso, kilt, two legs on hips (rotated by GSAP), arm
    return (f'<g class="wk" transform="translate({x},0)"><g class="wkb">'
            f'<circle cx="0" cy="-150" r="17" fill="#120b05"/><path d="M-13 -132 L13 -132 L16 -78 L-16 -78Z" fill="#120b05"/>'
            f'<path d="M-20 -80 L20 -80 L24 -50 L-24 -50Z" fill="#E8D9A8" stroke="#120b05" stroke-width="3"/>'
            f'<g class="lg1" transform="translate(-6,-52)"><rect x="-6" y="0" width="12" height="54" rx="5" fill="#120b05"/></g>'
            f'<g class="lg2" transform="translate(6,-52)"><rect x="-6" y="0" width="12" height="54" rx="5" fill="#120b05"/></g>'
            f'<g class="arm" transform="translate(0,-128)"><rect x="-5" y="0" width="10" height="50" rx="5" fill="#120b05"/></g></g></g>')
CREW = ''.join(worker(70 + k * 135, k) for k in range(8))

_w, _h = size('met_548572.jpg'); _s = max(1080 / _w, 1920 / _h); PW, PH = _w * _s, _h * _s
PX = min(0, max(1080 - PW, 540 - .55 * PW)); PY = min(0, max(1920 - PH, 960 - .42 * PH))
doc = f'''<!doctype html><html><head><meta charset="utf-8">
<script src="assets/lib/gsap.min.js"></script><script src="assets/lib/d3.min.js"></script><script src="assets/lib/topojson-client.min.js"></script>
<style>{FF}
html,body{{margin:0;background:#0e0a06}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0e0a06;font-family:NS}}
.shot{{position:absolute;inset:0;overflow:hidden;opacity:0}}
.im{{position:absolute;max-width:none;will-change:transform}}
.bg{{position:absolute;inset:-60px;width:1200px;height:2040px;object-fit:cover;filter:blur(38px) brightness(.45)}}
.card{{position:absolute;left:50%;overflow:hidden;border-radius:6px;box-shadow:0 30px 80px rgba(0,0,0,.65),0 0 0 2px rgba(217,164,65,.55)}}
.shade{{position:absolute;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(14,10,6,.88) 0%,rgba(14,10,6,.5) 20%,rgba(14,10,6,0) 36%,rgba(14,10,6,0) 58%,rgba(14,10,6,.82) 80%,rgba(14,10,6,.92) 100%)}}
.g-warm .im{{filter:sepia(.18) saturate(1.08) contrast(1.04)}}
.g-gray .im{{filter:grayscale(1) brightness(.5) contrast(1.1)}}
.g-dim .im{{filter:sepia(.25) brightness(.62) contrast(1.05)}}
.g-dark .im{{filter:brightness(.8) contrast(1.1)}}
.g-paper .im{{filter:sepia(.25) contrast(1.12) brightness(.92)}}
.shot[data-m=plain] .im{{filter:blur(12px) brightness(.32) sepia(.5)}}
.ov{{position:absolute;inset:0;z-index:40;pointer-events:none;opacity:0}}
.t{{position:absolute;left:60px;right:60px;text-align:center;color:#F3E6C4;opacity:0;z-index:50;text-shadow:0 4px 30px rgba(0,0,0,.8)}}
.cz{{font-family:CZ;font-weight:900;letter-spacing:.05em}}
.lbl{{font-family:IN;font-weight:800;font-size:30px;letter-spacing:.3em;color:#D9A441;text-transform:uppercase}}
#hk1{{top:250px;font-size:120px;line-height:1}} #hk1 .strike{{position:absolute;left:8%;right:8%;top:52%;height:14px;background:#E3583B;transform-origin:0 50%;border-radius:7px}}
#hk2{{top:420px;font-size:96px;color:#D9A441;line-height:1.05}}
#grevT{{top:260px;font-size:86px;line-height:1.1}} #grevT b{{color:#E3583B}}
#yearT{{top:220px;font-size:96px}} #yearT small{{display:block;font-family:IN;font-weight:800;font-size:32px;letter-spacing:.3em;color:#D9A441;margin-top:10px}}
#ustaT{{top:230px;font-size:72px;line-height:1.1}}
#eqT{{top:230px;font-size:80px}}
#cuvalT{{top:230px}} #cuvalT .n{{font-family:CZ;font-weight:900;font-size:120px;line-height:1}} #cuvalT .u{{font-family:CZ;font-weight:900;font-size:48px}}
#gelmezT{{top:250px;font-size:104px;color:#E3583B;line-height:1.05}}
#eylemT{{top:230px;font-size:80px;line-height:1.05}}
#kalkT{{top:230px;font-size:70px;line-height:1.1}}
#donguT{{top:230px;font-size:72px;line-height:1.1}} #donguT b{{color:#E3583B}}
#surT{{top:240px;font-size:84px;color:#D9A441;line-height:1.05}}
#torT{{top:1130px}} #torT .a{{font-family:CZ;font-weight:900;font-size:58px;color:#F3E6C4}} #torT .b{{margin-top:12px}}
#stamp{{position:absolute;left:50%;top:600px;width:880px;margin-left:-440px;z-index:51;opacity:0;text-align:center;border:12px solid #E3583B;border-radius:20px;padding:28px 10px;color:#E3583B;font-family:CZ;font-weight:900;font-size:96px;line-height:1.02;background:rgba(14,10,6,.6);box-shadow:inset 0 0 0 4px rgba(227,88,59,.5),0 20px 60px rgba(0,0,0,.6)}}
#stamp small{{display:block;font-family:CZ;font-weight:900;font-size:66px;color:#F3E6C4;margin-bottom:6px}}
#endT{{top:240px;font-size:76px;line-height:1.1}} #endT b{{color:#D9A441}}
#sub{{position:absolute;left:50%;top:1030px;width:520px;margin-left:-260px;z-index:52;opacity:0;text-align:center;padding:26px 0;border-radius:999px;background:#E3583B;color:#fff;font-family:IN;font-weight:800;font-size:50px;letter-spacing:.12em;box-shadow:0 20px 60px rgba(0,0,0,.6)}}
#mallet{{position:absolute;left:350px;top:600px;width:380px;z-index:41;opacity:0;filter:drop-shadow(0 30px 40px rgba(0,0,0,.7))}}
#flash{{position:absolute;inset:0;background:#fff3d6;opacity:0;z-index:58;pointer-events:none;mix-blend-mode:screen}}
#fx{{position:absolute;inset:0;z-index:55;pointer-events:none}}
#vig{{position:absolute;inset:0;z-index:56;pointer-events:none;background:radial-gradient(115% 75% at 50% 45%,transparent 52%,rgba(0,0,0,.6) 100%)}}
#grain{{position:absolute;inset:-100px;z-index:57;pointer-events:none;opacity:.10;mix-blend-mode:overlay}}
.cap{{position:absolute;left:70px;right:70px;top:1335px;display:flex;justify-content:center;visibility:hidden;z-index:60}}
.capin{{font-family:NS;font-weight:700;font-size:62px;line-height:1.2;text-align:center;color:#F7EEDA;text-shadow:0 3px 18px rgba(0,0,0,.85),0 0 3px rgba(0,0,0,.9)}}
.w{{display:inline-block;opacity:0}} .w.on{{color:#F2C14E}} .hl{{color:#F2C14E}}
svg text{{font-family:IN;font-weight:800}}
</style></head><body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}">
{''.join(shot_html(s).replace('class="shot', f'data-m="{s["m"]}" class="shot') for s in SH)}

<!-- map -->
<svg class="ov" id="map" viewBox="0 0 1080 1920"><g id="mapg"><g id="land"></g><path id="nile" fill="none" stroke="#5FA8D3" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
<g id="pin" opacity="0"><circle r="34" fill="none" stroke="#E3583B" stroke-width="5" id="pinring"/><circle r="12" fill="#E3583B"/></g>
<g id="mlab" opacity="0"><text id="tNil" font-size="34" fill="#9fd0ee" letter-spacing="6">NİL</text><text id="tKV" font-size="34" fill="#F3E6C4" letter-spacing="4">KRALLAR VADİSİ</text><text id="tMed" font-size="30" fill="#c9b78f" letter-spacing="8">AKDENİZ</text></g></g></svg>

<!-- paint reveal -->
<svg class="ov" id="paint" viewBox="0 0 1080 1920"><defs><mask id="pm"><rect width="1080" height="1920" fill="#000"/>
{''.join(f'<path class="pstroke" d="M-80 {560+k*130} C 300 {500+k*130}, 700 {640+k*130}, 1160 {560+k*130}" stroke="#fff" stroke-width="170" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>' for k in range(7))}
</mask></defs><image href="assets/img/met_548572.jpg" x="{PX:.0f}" y="{PY:.0f}" width="{PW:.0f}" height="{PH:.0f}" mask="url(#pm)" preserveAspectRatio="none" style="filter:sepia(.15) saturate(1.1)"/></svg>

<!-- coin -> sack, five sacks, food arrows -->
<svg class="ov" id="pay" viewBox="0 0 1080 1920">
<g id="coin" transform="translate(330,820)"><circle r="110" fill="#C9A04A" stroke="#6b4e17" stroke-width="10"/><circle r="80" fill="none" stroke="#6b4e17" stroke-width="6"/><text y="28" text-anchor="middle" font-size="80" fill="#6b4e17">¤</text>
<line id="coinx" x1="-130" y1="-130" x2="130" y2="130" stroke="#E3583B" stroke-width="22" stroke-linecap="round" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/></g>
<g id="bigsack" transform="translate(760,830) scale(2.2)">{SACK}</g>
</svg>
<svg class="ov" id="sacks" viewBox="0 0 1080 1920">{''.join(f'<g class="sk" transform="translate({150+k*195},800) scale(1.45)"><g class="skin">{SACK}</g></g>' for k in range(5))}
<g id="food" opacity="0"><text x="120" y="1135" font-size="58" fill="#F3E6C4">BUĞDAY</text><path class="arw" d="M420 1115 L600 1115" stroke="#D9A441" stroke-width="10" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/><text x="640" y="1135" font-size="58" fill="#F2C14E">EKMEK</text>
<text x="120" y="1235" font-size="58" fill="#F3E6C4">ARPA</text><path class="arw" d="M420 1215 L600 1215" stroke="#D9A441" stroke-width="10" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/><text x="640" y="1235" font-size="58" fill="#F2C14E">BİRA</text></g></svg>

<!-- days -->
<svg class="ov" id="days" viewBox="0 0 1080 1920">{''.join(f'<g class="day" transform="translate({230+k*310},860) scale(1.25)" opacity="0"><rect x="-120" y="-150" width="240" height="300" rx="18" fill="#E8D9A8" stroke="#3a2a14" stroke-width="6"/><rect x="-120" y="-150" width="240" height="70" rx="18" fill="#E3583B"/><text y="-102" text-anchor="middle" font-size="34" fill="#fff">GÜN</text><text y="80" text-anchor="middle" font-size="150" fill="#3a2a14" font-family="CZ">{k+1}</text></g>' for k in range(3))}</svg>

<!-- march / sit -->
<svg class="ov" id="march" viewBox="0 0 1080 1920"><g id="gate" transform="translate(1300,1250) scale(1.4)"><rect x="-70" y="-230" width="44" height="230" fill="#2a1d0e"/><rect x="26" y="-230" width="44" height="230" fill="#2a1d0e"/><rect x="-90" y="-260" width="180" height="34" fill="#2a1d0e"/><text y="-280" text-anchor="middle" font-size="30" fill="#D9A441" letter-spacing="4">NÖBET NOKTASI</text></g>
<g id="crewwrap" transform="translate(0,1250) scale(1.55)"><g id="crew">{CREW}</g></g></svg>

<!-- sun arc -->
<svg class="ov" id="sun" viewBox="0 0 1080 1920"><path id="arc" d="M80 1000 Q540 520 1000 1000" fill="none" stroke="rgba(242,193,78,.35)" stroke-width="4" stroke-dasharray="10 14"/><g id="sunb"><circle r="46" fill="#F2C14E"/><circle r="70" fill="none" stroke="rgba(242,193,78,.5)" stroke-width="6"/></g></svg>

<!-- cycle -->
<svg class="ov" id="cyc" viewBox="0 0 1080 1920"><g transform="translate(540,880)"><g id="cring"><circle r="230" fill="none" stroke="rgba(243,230,196,.25)" stroke-width="16"/>
<path d="M0 -230 A230 230 0 0 1 199 115" fill="none" stroke="#E3583B" stroke-width="16" stroke-linecap="round"/><path d="M199 115 A230 230 0 0 1 -199 115" fill="none" stroke="#D9A441" stroke-width="16" stroke-linecap="round"/><path d="M-199 115 A230 230 0 0 1 0 -230" fill="none" stroke="#9fb36b" stroke-width="16" stroke-linecap="round"/></g>
<text y="-262" text-anchor="middle" font-size="40" fill="#E3583B">GECİKME</text><text x="250" y="190" text-anchor="middle" font-size="40" fill="#D9A441">GREV</text><text x="-250" y="190" text-anchor="middle" font-size="40" fill="#9fb36b">ÖDEME</text>
<text id="cnum" y="30" text-anchor="middle" font-size="120" fill="#F3E6C4" font-family="CZ">1</text><text y="90" text-anchor="middle" font-size="30" fill="#c9b78f" letter-spacing="6">KEZ DAHA</text></g></svg>

<!-- reading light on the real papyrus -->
<div class="ov" id="read"><div id="band" style="position:absolute;left:-200px;top:700px;width:420px;height:70px;background:radial-gradient(closest-side,rgba(255,240,190,.75),rgba(255,240,190,0));mix-blend-mode:screen;width:560px;height:110px"></div></div>

<!-- timeline -->
<svg class="ov" id="tline" viewBox="0 0 1080 1920"><line id="tl0" x1="80" y1="900" x2="1000" y2="900" stroke="#E8D9A8" stroke-width="10" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1"/>
<g id="p1" opacity="0" transform="translate(150,900)"><circle r="26" fill="#E3583B"/><text y="-60" text-anchor="middle" font-size="50" fill="#F3E6C4">GREV</text><text y="85" text-anchor="middle" font-size="40" fill="#c9b78f">MÖ ~1157</text></g>
<g id="p2" opacity="0" transform="translate(470,900)"><circle r="20" fill="#D9A441"/><text y="-60" text-anchor="middle" font-size="50" fill="#F3E6C4">ROMA</text><text y="85" text-anchor="middle" font-size="40" fill="#c9b78f">MÖ 753</text></g>
<g id="p3" opacity="0" transform="translate(960,900)"><circle r="20" fill="#9fb36b"/><text y="-60" text-anchor="end" x="20" font-size="50" fill="#F3E6C4">BUGÜN</text></g>
<g id="brk" opacity="0"><path d="M150 1030 L150 1060 L470 1060 L470 1030" fill="none" stroke="#F2C14E" stroke-width="8" pathLength="1" stroke-dasharray="1 1.2" stroke-dashoffset="1.1" id="brkp"/><text x="310" y="1150" text-anchor="middle" font-size="68" fill="#F2C14E" font-family="CZ">≈ 400 YIL</text></g></svg>

<img id="mallet" src="assets/img/mallet_cut.png">
<div class="t cz" id="hk1">KÖLELER<div class="strike"></div></div>
<div class="t cz" id="hk2">MAAŞLI<br>USTALAR</div>
<div class="t cz" id="grevT">BİLİNEN EN ESKİ<br><b>GREV</b></div>
<div class="t cz" id="yearT">MÖ 1150'LER<small>MISIR · KRALLAR VADİSİ</small></div>
<div class="t cz" id="ustaT">KAYAYA KAZAR<br>DUVARI BOYAR</div>
<div class="t cz" id="eqT">MAAŞ = TAHIL</div>
<div class="t" id="cuvalT"><div class="n">5 ÇUVAL</div><div class="u">HER AY</div></div>
<div class="t cz" id="gelmezT">TAHIL<br>GELMEZ</div>
<div class="t cz" id="eylemT">ALETLER<br>YERE</div>
<div class="t cz" id="kalkT">OTURMA EYLEMİ</div>
<div class="t cz" id="donguT">SORUN <b>BİTMEZ</b></div>
<div class="t cz" id="surT">ASIL SÜRPRİZ</div>
<div class="t" id="torT"><div class="a">GREV PAPİRÜSÜ</div><div class="lbl b">Mısır Müzesi · Torino</div></div>
<div id="stamp"><small>BİLİNEN EN ESKİ</small>GREV KAYDI</div>
<div class="t cz" id="endT">BİR MAAŞ<br><b>GECİKMESİ</b></div>
<div id="sub">ABONE OL</div>
<canvas id="fx" width="1080" height="1920"></canvas>
<div id="vig"></div>
<svg id="grain" width="1280" height="2120"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="1280" height="2120" filter="url(#n)"/></svg>
<div id="flash"></div>
{''.join(cap_html)}
<audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
</div>
<script>const COUNTRIES=__COUNTRIES__;
(function(){{
const T={json.dumps(T)}, SH={json.dumps(SH)}, CW={json.dumps(CW)}, DUR={DUR}, S=T.S;
const tl=gsap.timeline({{paused:true}}), $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
// ---- background shots
SH.forEach((s,k)=>{{const el=$('#'+s.i), im=el.querySelector('.card .im')||el.querySelector('.im'), len=s.e-s.s+.6;
  tl.set(el,{{zIndex:2+k}},s.s); if(s.s<=0.01){{tl.set(el,{{opacity:1}},0)}} else tl.fromTo(el,{{opacity:0}},{{opacity:1,duration:s.fade,ease:'power1.inOut'}},s.s); tl.set(el,{{opacity:0}},s.e+.5);
  if(s.m==='pan') tl.fromTo(im,{{x:s.x0}},{{x:s.x1,duration:len,ease:'sine.inOut'}},s.s);
  else if(s.m==='plain') tl.fromTo(im,{{scale:1.2}},{{scale:1.3,duration:len,ease:'none'}},s.s);
  else tl.fromTo(im,{{scale:s.z0}},{{scale:s.z1,duration:len,ease:'sine.inOut'}},s.s);
  if(s.m==='card') tl.fromTo(el.querySelector('.card'),{{y:50,rotation:-1.5}},{{y:0,rotation:0,duration:.8,ease:'power3.out'}},s.s);}});
const IN=(id,t,o={{}})=>tl.fromTo(id,{{opacity:0,y:o.y??30,scale:o.sc??1}},{{opacity:1,y:0,scale:1,duration:o.d??.45,ease:o.e??'power3.out'}},t);
const OUT=(id,t)=>tl.to(id,{{opacity:0,y:-20,duration:.3,ease:'power2.in'}},t);
const SHOW=(id,a,b)=>{{tl.fromTo(id,{{opacity:0}},{{opacity:1,duration:.3}},a); tl.to(id,{{opacity:0,duration:.3}},b)}};
const flash=(t,a=.45)=>tl.fromTo('#flash',{{opacity:a}},{{opacity:0,duration:.45,ease:'power2.out'}},t);
const shake=(t,amp=18)=>tl.to('#root',{{keyframes:[{{x:amp,y:-amp*.6}},{{x:-amp*.8,y:amp*.5}},{{x:amp*.5,y:amp*.3}},{{x:-amp*.3,y:-amp*.2}},{{x:0,y:0}}],duration:.38,ease:'none'}},t);
const BURSTS=[];   // dust bursts drawn on the fx canvas: [t, x, y]
// ---- L1 hook
IN('#hk1',.15,{{sc:1.08,d:.5}}); tl.fromTo('#hk1 .strike',{{scaleX:0}},{{scaleX:1,duration:.35,ease:'power2.inOut'}},T.koleler+.45);
tl.fromTo('#hk2',{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.25,ease:'power4.in'}},T.maasli-.08); flash(T.maasli+.15,.3);
OUT('#hk1',S[2]-.35); OUT('#hk2',S[2]-.35);
// ---- L2 mallet drop + dust
tl.fromTo('#mallet',{{opacity:1,y:-1600,rotation:-35}},{{opacity:1,y:0,rotation:8,duration:.55,ease:'power3.in'}},T.grev1-.6);
tl.to('#mallet',{{rotation:0,duration:.3,ease:'back.out(3)'}},T.grev1-.05); tl.to('#mallet',{{opacity:0,duration:.3}},S[3]-.35);
shake(T.grev1-.05,24); flash(T.grev1-.03,.3); BURSTS.push([T.grev1-.05,540,1060]);
IN('#grevT',T.grev1+.1); OUT('#grevT',S[3]-.35);
// ---- L3 map
SHOW('#map',S[3]-.3,S[4]-.3);
const proj=d3.geoMercator().center([31,27]).scale(2600).translate([540,960]), gp=d3.geoPath(proj);
const land=topojson.feature(COUNTRIES,COUNTRIES.objects.countries).features;
const L=d3.select('#land'); land.forEach(f=>{{const eg=f.properties.name==='Egypt';L.append('path').attr('d',gp(f)).attr('fill',eg?'rgba(217,164,65,.28)':'rgba(232,217,168,.08)').attr('stroke',eg?'#D9A441':'rgba(232,217,168,.45)').attr('stroke-width',eg?4:2).attr('class',eg?'eg':'cc')}});
const NILE=[[32.9,24.1],[32.85,24.9],[32.6,25.7],[32.7,26.1],[32.2,26.3],[31.7,26.8],[31.2,27.2],[30.8,27.8],[30.85,28.5],[31.0,29.3],[31.2,30.05],[31.0,30.6],[30.6,31.4]];
const np=d3.line()(NILE.map(proj)); $('#nile').setAttribute('d',np); const nl=$('#nile').getTotalLength(); $('#nile').style.strokeDasharray=nl; $('#nile').style.strokeDashoffset=nl;
const KV=proj([32.6,25.74]); $('#pin').setAttribute('transform',`translate(${{KV[0]}},${{KV[1]}})`);
const tN=proj([31.6,28.2]); $('#tNil').setAttribute('x',tN[0]+24); $('#tNil').setAttribute('y',tN[1]);
$('#tKV').setAttribute('x',KV[0]-40); $('#tKV').setAttribute('y',KV[1]+80); $('#tKV').setAttribute('text-anchor','middle');
const tM=proj([30,32.6]); $('#tMed').setAttribute('x',tM[0]); $('#tMed').setAttribute('y',tM[1]); $('#tMed').setAttribute('text-anchor','middle');
$$('#land path').forEach(p=>{{const l=p.getTotalLength?p.getTotalLength():1000; p.style.strokeDasharray=l; p.style.strokeDashoffset=l}});
tl.to('#land path',{{strokeDashoffset:0,duration:1.0,ease:'power2.out',stagger:.002}},S[3]-.2);
tl.to('#nile',{{strokeDashoffset:0,duration:1.2,ease:'power2.inOut'}},S[3]+.4); tl.to('#mlab',{{opacity:1,duration:.4}},S[3]+.8);
tl.fromTo('#mapg',{{scale:1,svgOrigin:`${{KV[0]}} ${{KV[1]}}`}},{{scale:1.9,svgOrigin:`${{KV[0]}} ${{KV[1]}}`,duration:1.4,ease:'power2.inOut'}},T.krallar-.4);
tl.to('#pin',{{opacity:1,duration:.3}},T.krallar-.1); tl.to('#tMed,#tNil',{{opacity:0,duration:.3}},T.krallar-.45); tl.fromTo('#pinring',{{attr:{{r:14}},opacity:1}},{{attr:{{r:60}},opacity:0,duration:.9,repeat:2,ease:'power1.out'}},T.krallar);
IN('#yearT',T.milattan-.1); OUT('#yearT',S[4]-.35);
// ---- L4 carve, paint reveal, coin -> sack
for(let k=0;k<4;k++){{BURSTS.push([T.oyar-.05+k*.22,420+k*60,1000-k*40,.5])}} shake(T.oyar,6);
IN('#ustaT',T.oyar-.2); OUT('#ustaT',T.para-.4);
SHOW('#paint',T.boyar-.5,T.para-.35);
$$('#paint .pstroke').forEach((p,k)=>tl.to(p,{{strokeDashoffset:0,duration:.45,ease:'power1.inOut'}},T.boyar-.35+k*.17));
SHOW('#pay',T.para-.3,S[5]-.3); IN('#eqT',T.para-.2); OUT('#eqT',S[5]-.35);
tl.from('#coin',{{scale:0,transformOrigin:'330px 820px',duration:.4,ease:'back.out(2)'}},T.para-.25);
tl.to('#coinx',{{strokeDashoffset:0,duration:.25}},T.para+.25);
tl.from('#bigsack',{{y:-700,duration:.5,ease:'bounce.out'}},T.tahildir-.3);
// ---- L5 five sacks + food
SHOW('#sacks',S[5]-.3,T.ama1-.1);
$$('#sacks .sk').forEach((g,k)=>tl.fromTo(g.querySelector('.skin'),{{y:-900}},{{y:0,duration:.5,ease:'bounce.out'}},T.bes-.2+k*.16));
IN('#cuvalT',T.bes-.1); OUT('#cuvalT',T.bugday-.3);
tl.to('#food',{{opacity:1,duration:.3}},T.bugday-.1); $$('#food .arw').forEach((a,k)=>tl.to(a,{{strokeDashoffset:0,duration:.4}},(k?T.arpa:T.bugday)+.1));
tl.to('#food',{{opacity:0,duration:.3}},T.ama1-.2);
// ---- L6 drain + days
SHOW('#sacks',T.ama1-.1,S[7]-.3);
$$('#sacks .sk .skin').forEach((g,k)=>{{tl.to(g,{{x:6,duration:.05,repeat:5,yoyo:true}},T.gelmez-.2+k*.05); tl.to(g,{{scaleY:.25,scaleX:1.15,transformOrigin:'50% 100%',opacity:.35,duration:.7,ease:'power2.in'}},T.gelmez+.1+k*.08); BURSTS.push([T.gelmez+.1+k*.08,150+k*195,890,.35,'grain'])}});
tl.to('#sacks',{{y:420,opacity:0,duration:.4}},T.ardindan-.3);
tl.fromTo('#gelmezT',{{opacity:0,scale:1.35,filter:'blur(8px)'}},{{opacity:1,scale:1,filter:'blur(0px)',duration:.5}},T.gelmez-.2); OUT('#gelmezT',S[7]-.35);
SHOW('#days',T.ardindan-.3,S[7]-.3);
$$('#days .day').forEach((d,k)=>tl.fromTo(d,{{opacity:0,rotationX:-90,transformOrigin:'50% 0%'}},{{opacity:1,rotationX:0,duration:.35,ease:'back.out(2)'}},T.ardindan-.2+k*Math.max(.35,(T.daha-T.ardindan+.3)/2)));
// ---- L7 tools down, march past the guard post, sit
tl.fromTo('#mallet',{{opacity:1,y:-1600,rotation:-35}},{{opacity:1,y:0,rotation:8,duration:.5,ease:'power3.in',immediateRender:false}},T.yere-.5); tl.to('#mallet',{{opacity:0,duration:.3}},T.nobet-.35);
shake(T.yere,18); BURSTS.push([T.yere,540,1060]);
IN('#eylemT',T.aletler-.1); OUT('#eylemT',T.nobet-.35);
SHOW('#march',T.nobet-.3,S[9]-.3);
tl.fromTo('#crew',{{x:-1200}},{{x:0,duration:Math.max(1.2,T.otur-T.nobet),ease:'none'}},T.nobet-.3);
tl.fromTo('#gate',{{x:0}},{{x:-1700,duration:Math.max(1.4,T.otur-T.nobet+.4),ease:'none'}},T.nobet-.3);
const walkN=Math.max(2,Math.round((T.otur-T.nobet)/.36));
tl.fromTo('.lg1',{{rotation:22}},{{rotation:-22,duration:.18,repeat:walkN*2-1,yoyo:true,ease:'sine.inOut'}},T.nobet-.3);
tl.fromTo('.lg2',{{rotation:-22}},{{rotation:22,duration:.18,repeat:walkN*2-1,yoyo:true,ease:'sine.inOut'}},T.nobet-.3);
tl.fromTo('.arm',{{rotation:-14}},{{rotation:14,duration:.18,repeat:walkN*2-1,yoyo:true,ease:'sine.inOut'}},T.nobet-.3);
tl.to('.wkb',{{y:-4,duration:.09,repeat:walkN*4-1,yoyo:true}},T.nobet-.3);
tl.to('.lg1,.lg2',{{rotation:-90,duration:.35,ease:'power2.inOut'}},T.otur); tl.to('.wkb',{{y:46,duration:.35,ease:'power2.inOut'}},T.otur);
tl.to('.arm',{{rotation:-60,duration:.35}},T.otur);
// ---- L8 sun crosses the sky while they sit
IN('#kalkT',T.yetkili-.2); OUT('#kalkT',S[9]-.35);
SHOW('#sun',T.yetkili-.2,S[9]-.3);
const arc=$('#arc'), al=arc.getTotalLength(), sp={{u:0}};
tl.to(sp,{{u:1,duration:Math.max(1.5,S[9]-T.yetkili),ease:'none',onUpdate:()=>{{const p=arc.getPointAtLength(sp.u*al); $('#sunb').setAttribute('transform',`translate(${{p.x}},${{p.y}})`)}}}},T.yetkili-.2);
tl.to('#b8 .im',{{filter:'sepia(.4) brightness(.35) hue-rotate(-10deg)',duration:Math.max(1.5,S[9]-T.yetkili)}},T.yetkili);
// ---- L9 sacks back, then the cycle
SHOW('#sacks',S[9]-.2,T.sorun-.2);
tl.set('#sacks',{{y:0}},S[9]-.25); $$('#sacks .sk .skin').forEach((g,k)=>tl.fromTo(g,{{y:-900,scaleY:1,scaleX:1,opacity:1}},{{y:0,duration:.45,ease:'bounce.out'}},T.tahil_gelir-.3+k*.1));
IN('#donguT',T.sorun-.15); OUT('#donguT',S[10]-.35);
SHOW('#cyc',T.sorun,S[10]-.3); tl.fromTo('#cring',{{rotation:0,svgOrigin:'0 0'}},{{rotation:360*2,svgOrigin:'0 0',duration:Math.max(2,S[10]-T.sorun),ease:'power1.inOut'}},T.sorun);
const cn={{v:1}}; tl.to(cn,{{v:3,duration:Math.max(1.5,S[10]-T.yine-.3),ease:'steps(2)',onUpdate:()=>{{$('#cnum').textContent=Math.round(cn.v)}}}},T.yine);
// ---- L10 surprise + reading light
tl.fromTo('#surT',{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:.25,ease:'power4.in'}},T.surpriz-.1); flash(T.surpriz+.1,.35); OUT('#surT',S[11]-.35);
SHOW('#read',T.papirus-.6,S[11]-.3);
for(let k=0;k<5;k++){{tl.fromTo('#band',{{x:0,y:k*90}},{{x:1300,y:k*90,duration:.55,ease:'none'}},T.papirus-.5+k*.5)}}
// ---- L11 timeline + Turin
SHOW('#tline',S[11]-.3,T.torino-.3);
tl.to('#tl0',{{strokeDashoffset:0,duration:.6}},S[11]-.2); tl.to('#p1',{{opacity:1,duration:.3}},S[11]+.1); tl.to('#p2',{{opacity:1,duration:.3}},T.roma-.1);
tl.to('#brk',{{opacity:1,duration:.2}},T.dortyuz-.2); tl.to('#brkp',{{strokeDashoffset:0,duration:.5}},T.dortyuz-.2); tl.to('#p3',{{opacity:1,duration:.3}},T.eski2);
IN('#torT',T.torino-.2,{{y:16}}); OUT('#torT',S[12]-.35);
// ---- L12 stamp + end
tl.fromTo('#stamp',{{opacity:0,scale:2.4,rotation:-14}},{{opacity:1,scale:1,rotation:-6,duration:.28,ease:'power4.in'}},T.iste+.1); shake(T.iste+.38,20); flash(T.iste+.38,.25);
tl.to('#stamp',{{opacity:0,duration:.3}},T.yani-.35);
IN('#endT',T.gecikme-.3); tl.fromTo('#sub',{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.45,ease:'back.out(2.6)'}},T.durdu+.2);
tl.to('#sub',{{scale:1.06,duration:.3,yoyo:true,repeat:3,ease:'sine.inOut'}},T.durdu+.7);
// ---- captions
$$('.cap').forEach(el=>{{const s=+el.dataset.cs,e=+el.dataset.ce; tl.set(el,{{visibility:'visible'}},s); tl.set(el,{{visibility:'hidden'}},e)}});
CW.forEach(([id,s,e])=>{{const h=$('#'+id).classList.contains('hl')?' hl':''; tl.fromTo('#'+id,{{opacity:0,y:14}},{{opacity:1,y:0,duration:.16,ease:'power2.out'}},Math.max(0,s-.06));
  tl.set('#'+id,{{className:'w on'+h}},s); tl.set('#'+id,{{className:'w'+h}},e+.05)}});
// ---- fx canvas: dust motes, dust bursts, grain specks; grain drift
const cv=$('#fx'), g=cv.getContext('2d'); const hs=k=>{{const x=Math.sin(k*127.1+311.7)*43758.5453; return x-Math.floor(x)}};
function frame(t){{g.clearRect(0,0,1080,1920);
  for(let k=0;k<60;k++){{const sp=12+hs(k)*30, x=(hs(k+1)*1080+Math.sin(t*.4+k)*30)%1080, y=1920-((hs(k+2)*1920+t*sp)%1920);
    g.globalAlpha=.15+.3*hs(k+4); g.fillStyle='#F3E6C4'; g.beginPath(); g.arc(x,y,1+hs(k+3)*2.6,0,7); g.fill()}}
  BURSTS.forEach(([t0,x0,y0,sc=1,kind],bi)=>{{const u=t-t0; if(u<0||u>1.6)return; const n=kind==='grain'?30:90;
    for(let k=0;k<n;k++){{const r1=hs(k*3+bi*97), r2=hs(k*7+bi*31+5), r3=hs(k*11+bi*13+9);
      let x,y; if(kind==='grain'){{x=x0+(r1-.5)*60; y=y0+u*(200+r2*300)+300*u*u}}
      else{{const a=Math.PI+r1*Math.PI, v=(120+r2*520)*sc; x=x0+Math.cos(a)*v*u; y=y0+Math.sin(a)*v*u*.55+160*u*u}}
      g.globalAlpha=Math.max(0,1-u/1.6)*(kind==='grain'?.9:.35); g.fillStyle=kind==='grain'?'#E2C27A':'#d9c8a0';
      g.beginPath(); kind==='grain'?g.ellipse(x,y,3,7,k,0,7):g.arc(x,y,(1.5+r3*5)*(1+1.8*u),0,7); g.fill()}}}});
  g.globalAlpha=1; const k=Math.floor(t*24); $('#grain').style.transform=`translate(${{-(hs(k)*100)|0}}px,${{-(hs(k+1)*100)|0}}px)`}}
const clk={{t:0}}; tl.to(clk,{{t:DUR,duration:DUR,ease:'none',onUpdate:()=>frame(clk.t)}},0); frame(0);
tl.to({{}},{{duration:.001}},DUR-.001);
window.__timelines=window.__timelines||{{}}; window.__timelines.root=tl;
}})();
</script></body></html>'''
doc = doc.replace('__COUNTRIES__', open(B + '/proj/assets/lib/countries-50m.json').read())
open(B + '/proj/index.html', 'w').write(doc)
json.dump(T, open(B + '/cues.json', 'w'), indent=1)
print('ok', len(SH), 'shots', len(cap_html), 'caps', 'DUR', DUR)
