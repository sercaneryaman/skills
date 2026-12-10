# Strike v3 Short (1080x1920): real photos, slow camera moves, crossfades, word-timed captions,
# subscribe + like end card. No source credits on screen.
import json, re, html
from PIL import Image
B = '/home/user/shorts-ofisi/filmler/grev3'
WORDS = [(w, float(s), float(e)) for w, s, e in json.load(open(B + '/ses/words.json'))]
LINES = json.load(open(B + '/lines.json'))
say = lambda l: l.replace('18.', 'on sekizinci').replace('3000', 'üç bin')
cnt = [len(say(l).split()) for l in LINES]; assert sum(cnt) == len(WORDS), (sum(cnt), len(WORDS))
first, k = [], 0
for c in cnt: first.append(k); k += c
S = [None] + [WORDS[i][1] for i in first]; E = [None] + [WORDS[i + c - 1][2] for i, c in zip(first, cnt)]
NL = len(LINES); DUR = round(E[NL] + 2.0, 2)
r = lambda x: round(x, 3)
IMG = {}
def size(f):
    if f not in IMG: IMG[f] = Image.open(f'{B}/proj/assets/img/{f}').size
    return IMG[f]
SH = []
def cover(f, s, e, fx=.5, fy=.5, z0=1.0, z1=1.1, fade=.5, g='n'):
    SH.append(dict(i=f's{len(SH)}', f=f, s=r(s), e=r(e), m='cover', fx=fx, fy=fy, z0=z0, z1=z1, fade=fade, g=g))
def card(f, s, e, z0=1.0, z1=1.08, fade=.5, top=560, g='n'):
    SH.append(dict(i=f's{len(SH)}', f=f, s=r(s), e=r(e), m='card', z0=z0, z1=z1, fade=fade, g=g, top=top))
X = lambda k, d=-.35: S[k] + d
W = lambda w, d=-.3: next(x[1] for x in WORDS if x[0].lower().startswith(w)) + d
cover('px_493.jpg', 0, X(2), fx=.5, fy=.5, z0=1.0, z1=1.15, fade=.01)
cover('px_982018.jpg', X(2), X(3), fx=.45, fy=.6, z0=1.12, z1=1.0)
cover('met_544655.jpg', X(3), W('ressam'), fx=.55, fy=.4, z0=1.25, z1=1.05)
cover('met_544640.jpg', W('ressam'), X(4), fx=.4, fy=.5, z0=1.1, z1=1.25)
cover('met_548438.jpg', X(4), X(5), fx=.5, fy=.55, z0=1.15, z1=1.3)
cover('met_548984.jpg', X(5), W('arpa'), fx=.5, fy=.5, z0=1.0, z1=1.2, g='dark')
cover('met_553792.jpg', W('arpa'), X(6), fx=.5, fy=.55, z0=1.0, z1=1.15, g='dark')
cover('px_9059798.jpg', X(6), X(7), fx=.5, fy=.5, z0=1.05, z1=1.2)
card('wm_grev_p01.jpg', X(7), X(8), top=560)
cover('met_559637.jpg', X(8), W('tapınağın'), fx=.5, fy=.55, z0=1.0, z1=1.15, g='dark')
cover('px_3336921.jpg', W('tapınağın'), X(9), fx=.5, fy=.45, z0=1.05, z1=1.2)
cover('px_3304714.jpg', X(9), X(10), fx=.5, fy=.4, z0=1.0, z1=1.15)
cover('met_544555.jpg', X(10), X(11), fx=.4, fy=.5, z0=1.1, z1=1.25)
cover('px_63004.jpg', X(11), X(12), fx=.5, fy=.5, z0=1.0, z1=1.15)
cover('met_544654.jpg', X(12), DUR, fx=.5, fy=.5, z0=1.05, z1=1.2)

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
    return f'<div class="shot g-{sh["g"]}" id="{sh["i"]}">{inner}<div class="shade"></div></div>'

TITLES = {1: ('Bilinen en eski', 'grev'), 2: ('Sebebi', 'ödenmeyen maaş'), 3: ('Köle değil', 'maaşlı ustalar'), 4: ('Maaş', 'tahıl'),
          5: ('Buğday ekmeğe', 'arpa biraya'), 6: ('Ayın 18. günü', 'tahıl yok'), 7: ('Ne ekmek', 'ne giysi, ne yağ'), 8: ('Aletler', 'bırakıldı'),
          9: ('Tahıl gelene', 'kadar grev'), 10: ('Sonunda', 'maaşlar ödendi'), 11: ('Gün gün', 'papirüste'), 12: ('3000 yıl', 'önce bile')}
T_HTML = ''.join(f'<div class="t" id="t{k}"><span class="a">{a}</span><span class="b">{b}</span></div>' for k, (a, b) in TITLES.items())

norm = lambda s: re.sub(r"[^a-zçğıöşüâ0-9]", '', s.replace('İ', 'i').replace('I', 'ı').lower())
DISPSEQ = [(['on', 'sekizinci'], '18.'), (['üç', 'bin'], '3000')]
toks = [norm(w) for w, _, _ in WORDS]; DISP = {}
for seq, out in DISPSEQ:
    ns = [norm(x) for x in seq]
    for k in range(len(toks) - len(ns) + 1):
        if toks[k:k + len(ns)] == ns and k not in DISP:
            tail = WORDS[k + len(ns) - 1][0]; punct = re.sub(r"^.*?([.,:;!?]*)$", r"\1", tail)
            DISP[k] = (out + punct, k + len(ns) - 1)
            for j in range(k + 1, k + len(ns)): DISP[j] = ('', None)
KEY = ('grevi', 'mezarında', 'ödenmeyen', 'maaştı', 'köleler', 'maaşlı', 'ustalar', 'tahıl', 'buğday', 'arpa', '18', 'hâlâ', 'ekmeği',
       'giysisi', 'yağı', 'aletlerini', 'tapınağın', 'dönmedi', 'ödendi', 'papirüse', '3000', 'emeğin', 'durabiliyordu')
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
        hl = any(norm(txt).startswith(x) for x in KEY)
        sp.append(f'<span class="w{" hl" if hl else ""}" id="w{k}">{html.escape(txt)}</span>'); CW.append([f'w{k}', r(s), r(e2)])
    if not sp: continue
    cs = ch[0][2] - .08; ce = chunks[c + 1][0][2] - .08 if c + 1 < len(chunks) else ch[-1][3] + .6
    ce = min(ce, ch[-1][3] + .9)
    cap_html.append(f'<div class="cap" data-cs="{r(cs)}" data-ce="{r(ce)}"><div class="capin">{" ".join(sp)}</div></div>')

BELL = 'M12 22c1.1 0 2-.9 2-2h-4c0 1.1.89 2 2 2zm6-6v-5c0-3.07-1.64-5.64-4.5-6.32V4c0-.83-.67-1.5-1.5-1.5s-1.5.67-1.5 1.5v.68C7.63 5.36 6 7.92 6 11v5l-2 2v1h16v-1l-2-2z'
THUMB = 'M1 21h4V9H1v12zm22-11c0-1.1-.9-2-2-2h-6.31l.95-4.57.03-.32c0-.41-.17-.79-.44-1.06L14.17 1 7.59 7.59C7.22 7.95 7 8.45 7 9v10c0 1.1.9 2 2 2h9c.83 0 1.54-.5 1.84-1.22l3.02-7.05c.09-.23.14-.47.14-.73v-2z'
END = (f'<div id="end"><div class="brand">Kainatname</div><div class="btns">'
       f'<div class="btn like" id="b-like"><svg viewBox="0 0 24 24"><path d="{THUMB}"/></svg>BEĞEN</div>'
       f'<div class="btn sub" id="b-sub"><svg viewBox="0 0 24 24"><path d="{BELL}"/></svg>ABONE OL</div></div></div>')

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
.g-dark .im{{filter:brightness(.85) contrast(1.08)}}
.t{{position:absolute;left:84px;right:84px;top:215px;opacity:0;z-index:50;padding-left:34px;border-left:6px solid #F2C46B;text-shadow:0 4px 28px rgba(0,0,0,.9)}}
.t .a{{display:block;font-family:NS;font-weight:700;font-size:58px;line-height:1.1;color:#F4F7FF;letter-spacing:.005em}}
.t .b{{display:block;font-family:NSI;font-style:italic;font-weight:400;font-size:86px;line-height:1.05;color:#F2C46B}}
#vig{{position:absolute;inset:0;z-index:56;pointer-events:none;background:radial-gradient(115% 75% at 50% 45%,transparent 55%,rgba(0,0,0,.55) 100%)}}
.cap{{position:absolute;left:70px;right:70px;top:1335px;display:flex;justify-content:center;visibility:hidden;z-index:60}}
.capin{{font-family:NS;font-weight:700;font-size:62px;line-height:1.2;text-align:center;color:#F4F7FF;text-shadow:0 3px 18px rgba(0,0,0,.9),0 0 3px rgba(0,0,0,.9)}}
.w{{display:inline-block;opacity:0}} .w.on{{color:#F2C46B}} .hl{{color:#F2C46B}}
#end{{position:absolute;left:0;right:0;top:1600px;z-index:62;opacity:0;text-align:center}}
#end .brand{{font-family:NS;font-weight:700;font-size:40px;color:#F4F7FF;letter-spacing:.04em;margin-bottom:26px;text-shadow:0 3px 18px rgba(0,0,0,.9)}}
#end .btns{{display:flex;justify-content:center;gap:28px}}
.btn{{display:flex;align-items:center;gap:16px;padding:22px 40px;border-radius:999px;font-weight:800;font-size:40px;letter-spacing:.06em;box-shadow:0 16px 48px rgba(0,0,0,.6)}}
.btn svg{{width:46px;height:46px}}
.like{{background:#F4F7FF;color:#0b0d14}} .like svg{{fill:#0b0d14}}
.sub{{background:#E62117;color:#fff}} .sub svg{{fill:#fff}}
</style></head><body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}">
{''.join(shot_html(s) for s in SH)}
{T_HTML}
<div id="vig"></div>
{''.join(cap_html)}
{END}
<audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
</div>
<script>(function(){{
const S={json.dumps(S)}, E={json.dumps(E)}, SH={json.dumps(SH)}, CW={json.dumps(CW)}, DUR={DUR}, NL={NL};
const tl=gsap.timeline({{paused:true}}), $=s=>document.querySelector(s);
SH.forEach((s,k)=>{{const el=$('#'+s.i), im=el.querySelector('.card .im')||el.querySelector('.im'), len=s.e-s.s+.8;
  tl.set(el,{{zIndex:2+k}},s.s); if(s.s<=.01) tl.set(el,{{opacity:1}},0); else tl.fromTo(el,{{opacity:0}},{{opacity:1,duration:s.fade,ease:'power1.inOut'}},s.s);
  tl.set(el,{{opacity:0}},Math.min(DUR,s.e+s.fade+.6));
  tl.fromTo(im,{{scale:s.z0}},{{scale:s.z1,duration:len,ease:'none'}},s.s);
  if(s.m==='card') tl.fromTo(el.querySelector('.card'),{{y:40}},{{y:0,duration:1.2,ease:'power2.out'}},s.s);}});
for(let k=1;k<=NL;k++){{const a=Math.max(.1,S[k]-.1), b=(k<NL?S[k+1]-.45:DUR-.2);
  tl.fromTo('#t'+k,{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.6,ease:'power2.out'}},a); if(k<NL) tl.to('#t'+k,{{opacity:0,duration:.4}},b)}}
tl.fromTo('#end',{{opacity:0,y:30}},{{opacity:1,y:0,duration:.7,ease:'power2.out'}},S[NL]+.3);
tl.to('#b-like',{{scale:1.08,duration:.25,yoyo:true,repeat:1,ease:'power1.inOut'}},S[NL]+1.6);
tl.to('#b-sub',{{scale:1.08,duration:.25,yoyo:true,repeat:1,ease:'power1.inOut'}},S[NL]+2.4);
document.querySelectorAll('.cap').forEach(el=>{{const s=+el.dataset.cs,e=+el.dataset.ce; tl.set(el,{{visibility:'visible'}},s); tl.set(el,{{visibility:'hidden'}},e)}});
CW.forEach(([id,s,e])=>{{const h=$('#'+id).classList.contains('hl')?' hl':''; tl.fromTo('#'+id,{{opacity:0,y:12}},{{opacity:1,y:0,duration:.16,ease:'power2.out'}},Math.max(0,s-.06));
  tl.set('#'+id,{{className:'w on'+h}},s); tl.set('#'+id,{{className:'w'+h}},e+.05)}});
tl.to({{}},{{duration:.001}},DUR-.001);
window.__timelines=window.__timelines||{{}}; window.__timelines.root=tl;
}})();</script></body></html>'''
open(B + '/proj/index.html', 'w').write(doc)
json.dump(dict(S=S, E=E, DUR=DUR), open(B + '/cues.json', 'w'))
print('ok', len(SH), 'shots', len(cap_html), 'caps', DUR)
