# Geminid Short (1080x1920): real photos only (NASA, Library of Congress, Pixabay), slow camera moves and crossfades,
# short titles and word-timed captions. No drawn animation, no grain or dust overlay.
import json, re, html
from PIL import Image
B = '/home/user/shorts-ofisi/filmler/geminid'
WORDS = [(w, float(s), float(e)) for w, s, e in json.load(open(B + '/ses/words.json'))]
LT = json.load(open(B + '/ses/lines_t.json'))
DUR = round(LT[-1][1] + 2.2, 2)
S = [None] + [round(a, 3) for a, b in LT]; E = [None] + [round(b, 3) for a, b in LT]
r = lambda x: round(x, 3)
IMG = {}
def size(f):
    if f not in IMG: IMG[f] = Image.open(f'{B}/proj/assets/img/{f}').size
    return IMG[f]
SH = []
def cover(f, s, e, fx=.5, fy=.5, z0=1.0, z1=1.1, fade=.5, g='n', lab=''):
    SH.append(dict(i=f's{len(SH)}', f=f, s=r(s), e=r(e), m='cover', fx=fx, fy=fy, z0=z0, z1=z1, fade=fade, g=g, lab=lab))
def card(f, s, e, z0=1.0, z1=1.08, fade=.5, top=560, g='n', lab=''):
    SH.append(dict(i=f's{len(SH)}', f=f, s=r(s), e=r(e), m='card', z0=z0, z1=z1, fade=fade, g=g, top=top, lab=lab))
X = lambda k, d=-.35: S[k] + d
cover('nasa_NHQ202108110001.jpg', 0, X(2), fx=.55, fy=.35, z0=1.0, z1=1.18, fade=.01, lab='Gerçek fotoğraf: NASA / Bill Ingalls')
cover('px_7009453.jpg', X(2), X(3), fx=.5, fy=.4, z0=1.12, z1=1.0, lab='Temsili görsel')
cover('px_10330906.jpg', X(3), X(4), fx=.5, fy=.5, z0=1.0, z1=1.1)
cover('px_559641.jpg', X(4), X(5), fx=.55, fy=.45, z0=1.15, z1=1.0)
card('loc_gemini_crop.jpg', X(5), X(6), top=520, lab="İkizler · Urania's Mirror, 1824 · Library of Congress")
cover('nasa_PIA13115.jpg', X(6), X(7), fx=.55, fy=.55, z0=1.0, z1=1.15, lab='Kuyruklu yıldız 65P/Gunn · NASA/JPL-Caltech/WISE')
card('nasa_PIA22185_crop.jpg', X(7), X(9), top=450, g='mono', lab='3200 Phaethon · radar görüntüsü, 2017 · Arecibo/NASA/NSF')
cover('nasa_iss073e0982823.jpg', X(9), X(10), fx=.3, fy=.42, z0=1.0, z1=1.15, lab='Fotoğraf: NASA, Uluslararası Uzay İstasyonu')
cover('px_10528056.jpg', X(10), X(11), fx=.5, fy=.5, z0=1.0, z1=1.12)
cover('nasa_NHQ202108110003.jpg', X(11), X(12), fx=.35, fy=.4, z0=1.0, z1=1.25, lab='Gerçek fotoğraf: NASA / Bill Ingalls')
cover('px_9768540.jpg', X(12), X(13), fx=.5, fy=.6, z0=1.1, z1=1.0)
cover('px_1845852.jpg', X(13), X(14), fx=.5, fy=.5, z0=1.0, z1=1.12)
cover('nasa_iss043e039312.jpg', X(14), X(15), fx=.5, fy=.3, z0=1.0, z1=1.25, lab='Hilal Ay · NASA, Uluslararası Uzay İstasyonu')
cover('px_8258264.jpg', X(15), X(16), fx=.5, fy=.5, z0=1.12, z1=1.0)
cover('nasa_NHQ202108100009.jpg', X(16), DUR, fx=.45, fy=.4, z0=1.0, z1=1.15, lab='Gerçek fotoğraf: NASA / Bill Ingalls')

def shot_html(sh):
    w, h = size(sh['f']); src = f"assets/img/{sh['f']}"
    if sh['m'] == 'cover':
        fx, fy = sh['fx'], sh['fy']; s = max(1080 / w, 1920 / h); Wd, Hd = w * s, h * s
        L = min(0, max(1080 - Wd, 540 - fx * Wd)); T = min(0, max(1920 - Hd, 960 - fy * Hd))
        inner = f'<img class="im" src="{src}" style="width:{Wd:.0f}px;height:{Hd:.0f}px;left:{L:.0f}px;top:{T:.0f}px;transform-origin:{fx*Wd:.0f}px {fy*Hd:.0f}px">'
    else:
        cw = 960; ch = cw * h / w
        inner = (f'<img class="bg" src="{src}"><div class="card" style="top:{sh["top"]}px;width:{cw}px;height:{ch:.0f}px;margin-left:-{cw//2}px">'
                 f'<img class="im" src="{src}" style="width:100%;height:100%;left:0;top:0;transform-origin:50% 50%"></div>')
    lab = ''
    return f'<div class="shot g-{sh["g"]}" id="{sh["i"]}">{inner}<div class="shade"></div>{lab}</div>'

# titles per line
TITLES = {1: ('13 Aralık', 'gecesi'), 2: ('Saatte', '100+ kayan yıldız'), 3: ('Gece yarısından', 'şafağa'), 4: ('Geminid', 'meteor yağmuru'),
          5: ('İkizler', 'yönünden'), 6: ('Kuyruklu yıldız', 'tozu'), 7: ('Ama bu kez', 'bir kaya'), 8: ('3200', 'Phaethon'),
          9: ('Bir', 'toz şeridi'), 10: ('Her', 'aralık ayında'), 11: ('Saniyede', '~35 km'), 12: ('Şehir ışığından', 'uzak'),
          13: ('20–30', 'dakika'), 14: ('İnce', 'hilal'), 15: ('13–14', 'Aralık'), 16: ('Bir', 'toz tanesi')}
T_HTML = ''.join(f'<div class="t" id="t{k}"><span class="a">{a}</span><span class="b">{b}</span></div>' for k, (a, b) in TITLES.items())

# captions: show numerals where the voice reads them as words
norm = lambda s: re.sub(r"[^a-zçğıöşüâ0-9]", '', s.replace('İ', 'i').replace('I', 'ı').lower())
DISPSEQ = [(['on', 'üç', 'aralık'], '13 Aralık'), (['otuz', 'beş'], '35'), (['yirmi', 'ila', 'otuz'], '20-30')]
toks = [norm(w) for w, _, _ in WORDS]; DISP = {}
for seq, out in DISPSEQ:
    ns = [norm(x) for x in seq]
    for k in range(len(toks) - len(ns) + 1):
        if toks[k:k + len(ns)] == ns and k not in DISP:
            tail = WORDS[k + len(ns) - 1][0]; punct = re.sub(r"^.*?([.,:;!?]*)$", r"\1", tail)
            DISP[k] = (out + punct, k + len(ns) - 1)
            for j in range(k + 1, k + len(ns)): DISP[j] = ('', None)
KEY = ('asteroidin', 'yüzü', 'geminid', 'ikizler', 'kaya.', 'phaethon', 'şeridi', 'aralık', '35', 'uzak', '20-30', 'hilal',
       'karanlık', 'toz')
chunks, cur = [], []
for k, (w, s, e) in enumerate(WORDS):
    cur.append((k, w, s, e)); nxt = WORDS[k + 1][1] if k + 1 < len(WORDS) else 99
    vis = sum(1 for kk, *_ in cur if DISP.get(kk, ('x',))[0] != '')
    if w[-1] in '.?:!,' or vis >= 4 or nxt - e > .45: chunks.append(cur); cur = []
if cur: chunks.append(cur)
cap_html, CW = [], []
for c, ch in enumerate(chunks):
    sp = []
    for k, w, s, e in ch:
        d = DISP.get(k)
        if d and d[0] == '': continue
        txt = d[0] if d else w; e2 = WORDS[d[1]][2] if d else e
        hl = norm(txt) in [norm(x) for x in KEY] or norm(txt).startswith(('asteroid', 'phaethon', 'geminid'))
        sp.append(f'<span class="w{" hl" if hl else ""}" id="w{k}">{html.escape(txt)}</span>'); CW.append([f'w{k}', r(s), r(e2)])
    if not sp: continue
    cs = ch[0][2] - .08; ce = chunks[c + 1][0][2] - .08 if c + 1 < len(chunks) else ch[-1][3] + .6
    ce = min(ce, ch[-1][3] + .9)
    cap_html.append(f'<div class="cap" data-cs="{r(cs)}" data-ce="{r(ce)}"><div class="capin">{" ".join(sp)}</div></div>')

FF = ''.join(f"@font-face{{font-family:{fam};font-weight:{wt};font-style:normal;src:url(assets/fonts/{fn}-{sub}-{wt}-normal.woff2){';unicode-range:U+0100-024F,U+1E00-1EFF' if sub == 'latin-ext' else ''}}}"
             for fam, fn, wts in (('NS', 'noto-serif', (700, 900)), ('IN', 'inter', (400, 600, 800))) for wt in wts for sub in ('latin', 'latin-ext'))
FF += ''.join(f"@font-face{{font-family:NSI;font-weight:400;font-style:italic;src:url(assets/fonts/noto-serif-{sub}-400-italic.woff2){';unicode-range:U+0100-024F,U+1E00-1EFF' if sub == 'latin-ext' else ''}}}" for sub in ('latin', 'latin-ext'))
doc = f'''<!doctype html><html><head><meta charset="utf-8"><script src="assets/lib/gsap.min.js"></script>
<style>{FF}
html,body{{margin:0;background:#04060d}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#04060d;font-family:IN}}
.shot{{position:absolute;inset:0;overflow:hidden;opacity:0}}
.im{{position:absolute;max-width:none;will-change:transform}}
.bg{{position:absolute;inset:-60px;width:1200px;height:2040px;object-fit:cover;filter:blur(40px) brightness(.4)}}
.card{{position:absolute;left:50%;overflow:hidden;border-radius:8px;box-shadow:0 30px 80px rgba(0,0,0,.7),0 0 0 2px rgba(255,215,106,.45)}}
.shade{{position:absolute;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(4,6,13,.85) 0%,rgba(4,6,13,.4) 22%,rgba(4,6,13,0) 38%,rgba(4,6,13,0) 58%,rgba(4,6,13,.8) 80%,rgba(4,6,13,.9) 100%)}}
.g-mono .im{{filter:contrast(1.15) brightness(1.05)}}
.lab{{position:absolute;left:0;right:0;top:1620px;text-align:center;font-weight:600;font-size:24px;letter-spacing:.06em;color:rgba(244,247,255,.6)}}
.t{{position:absolute;left:84px;right:84px;top:215px;opacity:0;z-index:50;padding-left:34px;border-left:6px solid #FFD76A;text-shadow:0 4px 28px rgba(0,0,0,.9)}}
.t .a{{display:block;font-family:NS;font-weight:700;font-size:58px;line-height:1.1;color:#F4F7FF;letter-spacing:.005em}}
.t .b{{display:block;font-family:NSI;font-style:italic;font-weight:400;font-size:86px;line-height:1.05;color:#FFD76A}}
#sub{{position:absolute;left:50%;top:1040px;width:520px;margin-left:-260px;z-index:52;opacity:0;text-align:center;padding:26px 0;border-radius:999px;background:#F4F7FF;color:#04060d;font-weight:800;font-size:50px;letter-spacing:.12em;box-shadow:0 20px 60px rgba(0,0,0,.6)}}
#vig{{position:absolute;inset:0;z-index:56;pointer-events:none;background:radial-gradient(115% 75% at 50% 45%,transparent 55%,rgba(0,0,0,.55) 100%)}}
.cap{{position:absolute;left:70px;right:70px;top:1335px;display:flex;justify-content:center;visibility:hidden;z-index:60}}
.capin{{font-family:NS;font-weight:700;font-size:62px;line-height:1.2;text-align:center;color:#F4F7FF;text-shadow:0 3px 18px rgba(0,0,0,.9),0 0 3px rgba(0,0,0,.9)}}
.w{{display:inline-block;opacity:0}} .w.on{{color:#FFD76A}} .hl{{color:#FFD76A}}
</style></head><body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}">
{''.join(shot_html(s) for s in SH)}
{T_HTML}
<div id="sub">ABONE OL</div>
<div id="vig"></div>
{''.join(cap_html)}
<audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
</div>
<script>(function(){{
const S={json.dumps(S)}, E={json.dumps(E)}, SH={json.dumps(SH)}, CW={json.dumps(CW)}, DUR={DUR};
const tl=gsap.timeline({{paused:true}}), $=s=>document.querySelector(s);
SH.forEach((s,k)=>{{const el=$('#'+s.i), im=el.querySelector('.card .im')||el.querySelector('.im'), len=s.e-s.s+.8;
  tl.set(el,{{zIndex:2+k}},s.s); if(s.s<=.01) tl.set(el,{{opacity:1}},0); else tl.fromTo(el,{{opacity:0}},{{opacity:1,duration:s.fade,ease:'power1.inOut'}},s.s);
  tl.set(el,{{opacity:0}},s.e+s.fade+.6);
  tl.fromTo(im,{{scale:s.z0}},{{scale:s.z1,duration:len,ease:'none'}},s.s);
  if(s.m==='card') tl.fromTo(el.querySelector('.card'),{{y:40}},{{y:0,duration:1.2,ease:'power2.out'}},s.s);}});
for(let k=1;k<=16;k++){{const a=Math.max(.1,S[k]-.1), b=(k<16?S[k+1]-.45:DUR-.2);
  tl.fromTo('#t'+k,{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.6,ease:'power2.out'}},a); if(k<16) tl.to('#t'+k,{{opacity:0,duration:.4}},b)}}
tl.fromTo('#sub',{{opacity:0,y:20}},{{opacity:1,y:0,duration:.6,ease:'power2.out'}},E[16]+.2);
document.querySelectorAll('.cap').forEach(el=>{{const s=+el.dataset.cs,e=+el.dataset.ce; tl.set(el,{{visibility:'visible'}},s); tl.set(el,{{visibility:'hidden'}},e)}});
CW.forEach(([id,s,e])=>{{const h=$('#'+id).classList.contains('hl')?' hl':''; tl.fromTo('#'+id,{{opacity:0,y:12}},{{opacity:1,y:0,duration:.16,ease:'power2.out'}},Math.max(0,s-.06));
  tl.set('#'+id,{{className:'w on'+h}},s); tl.set('#'+id,{{className:'w'+h}},e+.05)}});
tl.to({{}},{{duration:.001}},DUR-.001);
window.__timelines=window.__timelines||{{}}; window.__timelines.root=tl;
}})();</script></body></html>'''
open(B + '/proj/index.html', 'w').write(doc)
json.dump(dict(S=S, E=E, DUR=DUR), open(B + '/cues.json', 'w'))
print('ok', len(SH), 'shots', len(cap_html), 'caps', DUR)
