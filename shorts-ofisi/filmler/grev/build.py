# Kayıtlı en eski grev (1080x1920). Müze faksimileleri (Met, CC0), gerçek Grev Papirüsü (Museo Egizio, CC0) ve
# Pixabay fotoğrafları üzerinde Ken Burns / kaydırma, Cinzel başlıklar, kelime kelime altyazı, sayaç, gün çetelesi,
# büyük alıntı tipografisi, mühür ve oturan işçi silüetleri. Zamanlar ses/words.json'dan (stable-ts hizalaması).
import json, re, html
B = '/home/user/shorts-ofisi/filmler/grev'
WORDS = [(w, float(s), float(e)) for w, s, e in json.load(open(B + '/ses/words.json'))]
DUR = 64.3
r = lambda x: round(x, 3)
norm = lambda s: re.sub(r"[^a-zçğıöşüâ0-9]", '', s.replace('İ', 'i').replace('I', 'ı').lower())

def W(p, after=0.0, end=False):
    for w, s, e in WORDS:
        if s >= after - 1e-6 and norm(w).startswith(norm(p)): return r(e if end else s)
    raise SystemExit('kelime yok: ' + p)

T = {}
T['maas'] = W('maaşın'); T['uc'] = W('üç'); T['misir'] = W("mısır"); T['grup'] = W('grup')
T['cevap'] = W('cevap'); T['isi'] = W('işi', 9); T['bunlar'] = W('bunlar'); T['firavun'] = W('firavunun')
T['kaya'] = W('kayaya'); T['duvar'] = W('duvarları'); T['ustalardi'] = W('ustalardı')
T['maaslari'] = W('maaşları'); T['para'] = W('para'); T['tahildi'] = W('tahıldı'); T['otahil'] = W('o', T['tahildi'])
T['ekmek'] = W('ekmeklerini'); T['bira'] = W('biralarını'); T['ama'] = W('ama'); T['gelmedi'] = W('gelmedi')
T['gun1'] = W('bir', W('gelmedi') + .3); T['gun2'] = W('sonra'); T['ustalar'] = W('ustalar', T['gun2']); T['yere'] = W('yere')
T['hep'] = W('hep'); T['yuru'] = W('yürüdüler'); T['tapinak'] = W('tapınağın'); T['otur'] = W('oturdular')
T['yetkili'] = W('yetkililere'); T['aciz'] = W('açız'); T['giysi'] = W('giysimiz'); T['yag'] = W('yağımız')
T['balik'] = W('balığımız'); T['balik_e'] = W('balığımız', end=True); T['firavun2'] = W('firavun', T['balik'])
T['sonsuz'] = W('sonsuzluğu'); T['ekmek2'] = W('ekmek', T['sonsuz']); T['ve'] = W('ve', T['ekmek2'])
T['kazandi'] = W('kazandılar'); T['geldi'] = W('geldi', T['kazandi']); T['katip'] = W('kâtip'); T['tektek'] = W('tek', T['katip'])
T['yazdi'] = W('yazdı'); T['papirus'] = W('papirüs', T['yazdi']); T['torino'] = W("torino"); T['bu'] = W('bu', T['torino'])
T['bilinen'] = W('bilinen'); T['grev'] = W('grev', T['bilinen']); T['abone'] = W('abone'); T['tarih'] = W('tarih', T['abone'])
T['gecikmez_e'] = W('gecikmez', T['abone'], end=True)

# ---------------- shots: (id, img, start, end, mode, params)
IMG = {}
from PIL import Image
def size(f):
    if f not in IMG: IMG[f] = Image.open(f'{B}/proj/assets/img/{f}').size
    return IMG[f]
SH = []
def cover(i, f, s, e, fx=.5, fy=.5, z0=1.0, z1=1.12, dx=0, dy=0, fade=.35, grade='warm'):
    SH.append(dict(i=i, f=f, s=r(s), e=r(e), m='cover', fx=fx, fy=fy, z0=z0, z1=z1, dx=dx, dy=dy, fade=fade, g=grade))
def pan(i, f, s, e, a=0.0, b=1.0, z=1.0, fade=.35, grade='warm', fy=.5):
    SH.append(dict(i=i, f=f, s=r(s), e=r(e), m='pan', a=a, b=b, z=z, fade=fade, g=grade, fy=fy))
def card(i, f, s, e, z0=1.0, z1=1.1, fade=.35, top=330, grade='warm'):
    SH.append(dict(i=i, f=f, s=r(s), e=r(e), m='card', z0=z0, z1=z1, fade=fade, g=grade, top=top))

X = lambda k, d=0: r(T[k] + d)
cover('s1', 'met_544654.jpg', 0, X('uc', -.3), fx=.88, fy=.09, z0=2.2, z1=2.6, fade=.01)
card('s2', 'px_493.jpg', X('uc', -.35), X('grup', -.3), z0=1.0, z1=1.14, top=540)
cover('s3', 'met_544655.jpg', X('grup', -.35), X('cevap', -.1), fx=.55, fy=.42, z0=1.25, z1=1.05)
cover('s4', 'met_559637.jpg', X('cevap', -.15), X('bunlar', -.35), fx=.5, fy=.55, z0=1.0, z1=1.15, fade=.2, grade='dark')
card('s5', 'px_982018.jpg', X('bunlar', -.4), X('firavun', -.3), z0=1.08, z1=1.0, top=360)
cover('s6', 'met_544655.jpg', X('firavun', -.35), X('duvar', -.3), fx=.62, fy=.25, z0=1.9, z1=1.3, dy=0)
cover('s7', 'met_548572.jpg', X('duvar', -.35), X('maaslari', -.35), fx=.55, fy=.42, z0=1.0, z1=1.35)
pan('s8', 'met_548574.jpg', X('maaslari', -.4), X('ekmek', -.35), a=.05, b=.5, z=1.0)
cover('s9', 'met_548984.jpg', X('ekmek', -.4), X('bira', -.2), fx=.5, fy=.5, z0=1.0, z1=1.22, grade='dark')
pan('s10', 'met_548438.jpg', X('bira', -.25), X('ama', -.3), a=.15, b=.7, z=1.0)
pan('s11', 'met_548574.jpg', X('ama', -.35), X('gun1', -.25), a=.55, b=.75, z=1.0, grade='drain')
SH.append(dict(i='s12', f='wm_grev_p01.jpg', s=X('gun1', -.3), e=X('ustalar', -.3), m='tally', fade=.3, g='dark'))
cover('s13', 'met_559637.jpg', X('ustalar', -.35), X('hep', -.25), fx=.5, fy=.7, z0=1.5, z1=1.25, fade=.25, grade='dark')
card('s14', 'px_3332617.jpg', X('hep', -.3), X('tapinak', -.3), z0=1.0, z1=1.12, top=520)
cover('s15', 'px_3336921.jpg', X('tapinak', -.35), X('yetkili', -.35), fx=.5, fy=.45, z0=1.05, z1=1.18, grade='warm')
SH.append(dict(i='s16', f='wm_grev_p01.jpg', s=X('yetkili', -.4), e=X('firavun2', -.35), m='quote', fade=.35, g='dark'))
cover('s17', 'met_548357.jpg', X('firavun2', -.4), X('ekmek2', -.15), fx=.5, fy=.3, z0=1.05, z1=1.55)
cover('s18', 'met_548984.jpg', X('ekmek2', -.2), X('ve', -.3), fx=.5, fy=.5, z0=1.35, z1=1.5, fade=.12, grade='dark')
cover('s19', 'met_548354.jpg', X('ve', -.35), X('katip', -.35), fx=.5, fy=.4, z0=1.0, z1=1.25, grade='gold')
cover('s20', 'met_554341.jpg', X('katip', -.4), X('yazdi', -.1), fx=.45, fy=.5, z0=1.15, z1=1.35, grade='dark')
pan('s21', 'wm_grev_p01.jpg', X('yazdi', -.2), X('bu', -.3), a=.05, b=.6, z=1.0, grade='paper')
SH.append(dict(i='s22', f='wm_grev_p01.jpg', s=X('bu', -.35), e=X('abone', -.3), m='stamp', fade=.3, g='paper'))
cover('s23', 'met_544654.jpg', X('abone', -.35), DUR, fx=.84, fy=.13, z0=2.0, z1=2.3)

def shot_html(sh):
    w, h = size(sh['f']); src = f"assets/img/{sh['f']}"
    if sh['m'] in ('cover', 'tally', 'quote', 'stamp'):
        fx, fy = sh.get('fx', .5), sh.get('fy', .5); s = max(1080 / w, 1920 / h); Wd, Hd = w * s, h * s
        L = min(0, max(1080 - Wd, 540 - fx * Wd)); Tp = min(0, max(1920 - Hd, 960 - fy * Hd))
        ox, oy = fx * Wd, fy * Hd
        inner = f'<img class="im" src="{src}" style="width:{Wd:.0f}px;height:{Hd:.0f}px;left:{L:.0f}px;top:{Tp:.0f}px;transform-origin:{ox:.0f}px {oy:.0f}px">'
    elif sh['m'] == 'pan':
        s = 1920 / h * sh['z']; Wd, Hd = w * s, h * s
        sh['x0'] = -sh['a'] * (Wd - 1080); sh['x1'] = -sh['b'] * (Wd - 1080)
        inner = f'<img class="im" src="{src}" style="width:{Wd:.0f}px;height:{Hd:.0f}px;left:0;top:{(1920-Hd)/2:.0f}px">'
    else:  # card
        cw = 960; ch = cw * h / w
        inner = (f'<img class="bg" src="{src}">'
                 f'<div class="card" style="top:{sh["top"]}px;width:{cw}px;height:{ch:.0f}px;margin-left:-{cw//2}px">'
                 f'<img class="im" src="{src}" style="width:100%;height:100%;left:0;top:0;transform-origin:50% 50%"></div>')
    return f'<div class="shot g-{sh["g"]}" id="{sh["i"]}">{inner}<div class="shade"></div></div>'

# ---------------- captions
HIDE = [(T['yetkili'] - .3, T['firavun2'] - .3)]
KEY = ('gecikse', 'bıraktılar', 'sıradan', 'tahıldı', 'gelmedi', 'daha', 'oturdular', 'açız', 'ekmek', 'kazandılar', 'eski', 'grev', 'gecikmez', 'tahıl')
chunks, cur = [], []
for k, (w, s, e) in enumerate(WORDS):
    if any(a <= s < b for a, b in HIDE): continue
    cur.append((k, w, s, e))
    nxt = WORDS[k + 1][1] if k + 1 < len(WORDS) else 99
    if w[-1] in '.?:!,' or len(cur) >= 4 or nxt - e > .45: chunks.append(cur); cur = []
if cur: chunks.append(cur)
ui = next(k for k, (w, s_, e_) in enumerate(WORDS) if norm(w) == 'üç')
DISP = {ui: '3.100', ui + 1: '', ui + 2: ''}
cap_html, CW = [], []
for c, ch in enumerate(chunks):
    sp = []
    for k, w, s, e in ch:
        hl = norm(w) in [norm(x) for x in KEY]
        disp = DISP.get(k, w)
        if disp == '': continue
        e2 = WORDS[k + 2][2] if disp == '3.100' else e
        sp.append(f'<span class="w{" hl" if hl else ""}" id="w{k}">{html.escape(disp)}</span>'); CW.append([f'w{k}', r(s), r(e2)])
    cs = ch[0][2] - .08; ce = chunks[c + 1][0][2] - .08 if c + 1 < len(chunks) else ch[-1][3] + .5
    ce = min(ce, ch[-1][3] + .9)
    cap_html.append(f'<div class="cap" data-cs="{r(cs)}" data-ce="{r(ce)}"><div class="capin">{" ".join(sp)}</div></div>')

FF = ''.join(f"@font-face{{font-family:{fam};font-weight:{wt};font-style:{st};src:url(assets/fonts/{fn}-{sub}-{wt}-{st}.woff2){';unicode-range:U+0100-024F,U+1E00-1EFF' if sub == 'latin-ext' else ''}}}"
             for fam, fn, wts, st in (('NS', 'noto-serif', (700, 900), 'normal'), ('NS', 'noto-serif', (400,), 'italic'), ('CZ', 'cinzel', (700, 900), 'normal'), ('IN', 'inter', (400, 600, 800), 'normal'))
             for wt in wts for sub in ('latin', 'latin-ext'))

FIG = '<svg viewBox="0 0 60 150" class="fig"><circle cx="30" cy="18" r="13"/><path d="M18 34 Q30 28 42 34 L46 92 L40 92 L38 150 L28 150 L30 98 L24 150 L14 150 L16 92 L12 92 Z"/></svg>'
SIT = '<svg viewBox="0 0 90 110" class="fig"><circle cx="34" cy="16" r="13"/><path d="M20 32 Q34 26 46 32 L50 72 L84 74 L86 108 L74 108 L72 88 L28 88 Q18 80 20 32 Z"/></svg>'

doc = f'''<!doctype html><html><head><meta charset="utf-8">
<script src="assets/lib/gsap.min.js"></script>
<style>{FF}
html,body{{margin:0;background:#0e0a06}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0e0a06;font-family:NS}}
.shot{{position:absolute;inset:0;overflow:hidden;opacity:0}}
.im{{position:absolute;max-width:none;will-change:transform}}
.bg{{position:absolute;inset:-60px;width:1200px;height:2040px;object-fit:cover;filter:blur(38px) brightness(.45) saturate(1.1)}}
.card{{position:absolute;left:50%;overflow:hidden;border-radius:6px;box-shadow:0 30px 80px rgba(0,0,0,.65),0 0 0 2px rgba(217,164,65,.55)}}
.shade{{position:absolute;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(14,10,6,.88) 0%,rgba(14,10,6,.55) 20%,rgba(14,10,6,0) 36%,rgba(14,10,6,0) 58%,rgba(14,10,6,.82) 80%,rgba(14,10,6,.9) 100%)}}
.g-warm .im{{filter:sepia(.18) saturate(1.08) contrast(1.04)}}
.g-gold .im{{filter:sepia(.25) saturate(1.25) brightness(1.06) contrast(1.05)}}
.g-dark .im{{filter:brightness(.82) contrast(1.1) saturate(1.05)}}
.g-paper .im{{filter:sepia(.25) contrast(1.12) brightness(.95)}}
.g-drain .im{{filter:grayscale(.9) brightness(.55) contrast(1.15)}}
.t{{position:absolute;left:60px;right:60px;text-align:center;color:#F3E6C4;opacity:0;z-index:50;text-shadow:0 4px 30px rgba(0,0,0,.75)}}
.cz{{font-family:CZ;font-weight:900;letter-spacing:.06em}}
.lbl{{font-family:IN;font-weight:600;font-size:30px;letter-spacing:.32em;color:#D9A441;text-transform:uppercase}}
.rule{{display:block;width:120px;height:3px;margin:22px auto 0;background:#D9A441}}
#hook{{top:250px;font-size:104px;line-height:1.08}}
#hook small{{display:block;font-family:IN;font-weight:600;font-size:30px;letter-spacing:.34em;color:#D9A441;margin-bottom:26px}}
#cnt{{top:190px}} #cnt .n{{font-family:CZ;font-weight:900;font-size:150px;line-height:1;color:#F3E6C4}} #cnt .u{{font-family:CZ;font-weight:700;font-size:52px;letter-spacing:.1em}}
#loc{{top:1190px;font-size:28px}}
#birak{{top:300px;font-size:118px;color:#E3583B;line-height:1}}
#siradan{{top:200px;font-size:64px;line-height:1.15}} #siradan b{{color:#D9A441}}
#vadi{{top:1150px}}
#usta{{top:230px;font-size:76px}}
#eq{{top:230px;font-size:86px;line-height:1.1}} #eq s{{color:#F3E6C4;text-decoration-thickness:8px;text-decoration-color:#E3583B}} #eq b{{color:#D9A441}}
#bread{{top:230px}} #bread .a{{font-family:CZ;font-weight:900;font-size:70px;color:#F3E6C4;letter-spacing:.04em}} #bread .b{{margin-top:18px}}
#gelmedi{{top:300px;font-size:104px;color:#E3583B;line-height:1.05}}
#tally{{position:absolute;inset:0;z-index:48;opacity:0}}
#tally .day{{position:absolute;left:0;right:0;top:520px;text-align:center;font-family:CZ;font-weight:900;font-size:190px;color:#F3E6C4;opacity:0;text-shadow:0 6px 40px rgba(0,0,0,.8)}}
#tally .lb{{position:absolute;left:0;right:0;top:760px;text-align:center}}
#marks{{position:absolute;left:50%;top:900px;width:720px;margin-left:-360px;height:200px}}
#marks i{{position:absolute;top:0;width:14px;height:170px;background:#E8D9A8;border-radius:7px;transform-origin:50% 100%;transform:scaleY(0);box-shadow:0 0 18px rgba(0,0,0,.6)}}
#eylem{{top:220px;font-size:78px}}
#crowd{{position:absolute;left:0;right:0;top:1000px;height:230px;z-index:47;opacity:0}}
#crowd .p{{position:absolute;bottom:0;width:80px;height:200px;transform-origin:50% 100%}} #crowd .fig{{width:100%;height:100%;fill:#120b05;filter:drop-shadow(0 0 3px rgba(242,193,78,.75))}}
#crowd .sit{{opacity:0}}
#quote{{position:absolute;inset:0;z-index:49;opacity:0}}
#quote .q{{position:absolute;left:70px;right:70px;text-align:center;font-family:CZ;font-weight:900;color:#F3E6C4;opacity:0;text-shadow:0 6px 40px rgba(0,0,0,.85)}}
#q0{{top:300px;font-family:NS!important;font-style:italic;font-weight:400!important;font-size:44px!important;color:#D9A441!important}}
#q1{{top:430px;font-size:210px;color:#E3583B!important;line-height:1}}
#q2,#q3,#q4{{font-size:84px}} #q2{{top:760px}} #q3{{top:900px}} #q4{{top:1040px}}
.q .x{{display:inline-block;color:#E3583B;margin-right:24px;transform:scale(0)}}
#sonsuz{{top:230px;font-size:62px;line-height:1.2}} #sonsuz b{{color:#D9A441}}
#ekmekT{{top:300px;font-size:150px;color:#F3E6C4}}
#kazandi{{top:240px;font-size:120px;color:#D9A441;line-height:1}}
#katipT{{top:230px}}
#tor{{top:1160px}} #tor .a{{font-family:CZ;font-weight:900;font-size:60px;color:#F3E6C4;letter-spacing:.04em}} #tor .b{{margin-top:14px}}
#stamp{{position:absolute;left:50%;top:560px;width:860px;margin-left:-430px;z-index:51;opacity:0;text-align:center;border:10px solid #E3583B;border-radius:18px;padding:34px 20px;color:#E3583B;font-family:CZ;font-weight:900;font-size:82px;line-height:1.08;transform:rotate(-6deg);background:rgba(243,230,196,.08);box-shadow:inset 0 0 0 4px rgba(227,88,59,.5);mix-blend-mode:normal}}
#stamp small{{display:block;font-family:IN;font-weight:800;font-size:30px;letter-spacing:.3em;margin-bottom:14px}}
#sub{{position:absolute;left:50%;top:1020px;width:520px;margin-left:-260px;z-index:52;opacity:0;text-align:center;padding:26px 0;border-radius:999px;background:#E3583B;color:#fff;font-family:IN;font-weight:800;font-size:50px;letter-spacing:.12em;box-shadow:0 20px 60px rgba(0,0,0,.6)}}
#endT{{top:250px;font-size:70px;line-height:1.15}} #endT b{{color:#D9A441}}
#flash{{position:absolute;inset:0;background:#fff3d6;opacity:0;z-index:58;pointer-events:none;mix-blend-mode:screen}}
#dust{{position:absolute;inset:0;z-index:55;pointer-events:none}}
#vig{{position:absolute;inset:0;z-index:56;pointer-events:none;background:radial-gradient(115% 75% at 50% 45%,transparent 52%,rgba(0,0,0,.6) 100%)}}
#grain{{position:absolute;inset:-100px;z-index:57;pointer-events:none;opacity:.10;mix-blend-mode:overlay}}
.cap{{position:absolute;left:70px;right:70px;top:1335px;display:flex;justify-content:center;visibility:hidden;z-index:60}}
.capin{{font-family:NS;font-weight:700;font-size:62px;line-height:1.2;text-align:center;color:#F7EEDA;text-shadow:0 3px 18px rgba(0,0,0,.85),0 0 3px rgba(0,0,0,.9)}}
.w{{display:inline-block;opacity:0;transform-origin:50% 80%}} .w.on{{color:#F2C14E}} .hl{{color:#F2C14E}}
</style></head><body>
<div id="root" data-composition-id="root" data-width="1080" data-height="1920" data-start="0" data-duration="{DUR}">
{''.join(shot_html(s) for s in SH)}
<div class="t cz" id="hook">MAAŞIN<br>GECİKSE?</div>
<div class="t" id="cnt"><div class="n"><span id="cn">0</span>+</div><div class="u">YIL ÖNCE</div><span class="rule"></span></div>
<div class="t lbl" id="loc">Teb · Mısır</div>
<div class="t cz" id="birak">İŞİ<br>BIRAKTILAR</div>
<div class="t cz" id="siradan">SIRADAN İŞÇİLER<br><b>DEĞİLDİ</b></div>
<div class="t lbl" id="vadi">Teb · kayaya oyulmuş mezarlar</div>
<div class="t cz" id="usta">FİRAVUNUN<br>USTALARI</div>
<div class="t cz" id="eq"><s>PARA</s><br><b>TAHIL</b></div>
<div class="t" id="bread"><div class="a">EKMEK &amp; BİRA</div><div class="lbl b">Gerçek ekmek · yaklaşık 3.500 yıllık</div></div>
<div class="t cz" id="gelmedi">TAHIL<br>GELMEDİ</div>
<div id="tally"><div class="day" id="d1">1. GÜN</div><div class="day" id="d2">2. GÜN</div><div class="day" id="d3">3. GÜN…</div><div class="t lbl lb" style="opacity:1">tahıl ambarı boş</div><div id="marks">{''.join(f'<i style="left:{40+k*68}px"></i>' for k in range(10))}</div></div>
<div class="t cz" id="eylem">OTURMA<br>EYLEMİ</div>
<div id="crowd">{''.join(f'<div class="p" style="left:{30+k*88}px">{FIG.replace("fig", "fig walk")}</div>' for k in range(12))}</div>
<div id="quote"><div class="q" id="q0">Yetkililere şöyle dediler:</div><div class="q" id="q1">AÇIZ.</div><div class="q" id="q2"><span class="x">✕</span>GİYSİ YOK</div><div class="q" id="q3"><span class="x">✕</span>YAĞ YOK</div><div class="q" id="q4"><span class="x">✕</span>BALIK YOK</div></div>
<div class="t cz" id="sonsuz">FİRAVUN İÇİN<br><b>SONSUZLUĞU</b><br>İNŞA EDENLER…</div>
<div class="t cz" id="ekmekT">EKMEK</div>
<div class="t cz" id="kazandi">KAZANDILAR</div>
<div class="t" id="katipT"><div class="cz" style="font-size:64px">BİR KÂTİP<br>HER ŞEYİ YAZDI</div><span class="rule"></span></div>
<div class="t" id="tor"><div class="a">GREV PAPİRÜSÜ</div><div class="lbl b">Mısır Müzesi · Torino</div></div>
<div id="stamp"><small>Bilinen</small>EN ESKİ<br>KAYITLI GREV</div>
<div class="t cz" id="endT">TARİH<br><b>BURADA</b><br>GECİKMEZ</div>
<div id="sub">ABONE OL</div>
<canvas id="dust" width="1080" height="1920"></canvas>
<div id="vig"></div>
<svg id="grain" width="1280" height="2120"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="1280" height="2120" filter="url(#n)"/></svg>
<div id="flash"></div>
{''.join(cap_html)}
<audio id="mix" class="clip" src="assets/mix.wav" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
</div>
<script>
(function(){{
const T={json.dumps(T)}, SH={json.dumps(SH)}, CW={json.dumps(CW)}, DUR={DUR};
const tl=gsap.timeline({{paused:true}});
const $=s=>document.querySelector(s);
// shots: fade in, move across their whole life
SH.forEach(s=>{{
  const el=$('#'+s.i), im=el.querySelector('.card .im')||el.querySelector('.im'), len=s.e-s.s+.6;
  tl.set(el,{{zIndex:1}},0);
  tl.fromTo(el,{{opacity:0}},{{opacity:1,duration:s.fade,ease:'power1.inOut'}},s.s);
  tl.set(el,{{opacity:0}},s.e+.5);
  if(s.m==='pan') tl.fromTo(im,{{x:s.x0}},{{x:s.x1,duration:len,ease:'sine.inOut'}},s.s);
  else if(s.m==='tally'||s.m==='quote') tl.fromTo(im,{{scale:1.15,filter:'blur(10px) brightness(.35) sepia(.4)'}},{{scale:1.3,filter:'blur(14px) brightness(.3) sepia(.4)',duration:len,ease:'none'}},s.s);
  else if(s.m==='stamp') tl.fromTo(im,{{scale:1.35,filter:'brightness(.62) sepia(.3)'}},{{scale:1.2,filter:'brightness(.55) sepia(.3)',duration:len,ease:'none'}},s.s);
  else tl.fromTo(im,{{scale:s.z0,x:0,y:0}},{{scale:s.z1,x:s.dx,y:s.dy,duration:len,ease:'sine.inOut'}},s.s);
  if(s.m==='card') tl.fromTo(el.querySelector('.card'),{{y:40,rotation:-1.2}},{{y:0,rotation:0,duration:.8,ease:'power3.out'}},s.s);
}});
// stacking: later shot above earlier
SH.forEach((s,k)=>tl.set('#'+s.i,{{zIndex:2+k}},s.s)); // shots stay below 30
const IN=(id,t,o={{}})=>tl.fromTo(id,{{opacity:0,y:o.y??30,scale:o.sc??1}},{{opacity:1,y:0,scale:1,duration:o.d??.45,ease:o.e??'power3.out'}},t);
const OUT=(id,t)=>tl.to(id,{{opacity:0,y:-20,duration:.3,ease:'power2.in'}},t);
const flash=(t,a=.55)=>{{tl.fromTo('#flash',{{opacity:a}},{{opacity:0,duration:.45,ease:'power2.out'}},t)}};
const shake=(t,amp=18)=>{{tl.to('#root',{{keyframes:[{{x:amp,y:-amp*.6}},{{x:-amp*.8,y:amp*.5}},{{x:amp*.5,y:amp*.3}},{{x:-amp*.3,y:-amp*.2}},{{x:0,y:0}}],duration:.38,ease:'none'}},t)}};
// hook
IN('#hook',T.maas-.15,{{sc:1.08,d:.6}}); OUT('#hook',T.uc-.4);
// counter 0 -> 3100
IN('#cnt',T.uc-.2); const cn={{v:0}}; tl.to(cn,{{v:3100,duration:1.6,ease:'power3.out',onUpdate:()=>{{$('#cn').textContent=Math.round(cn.v).toLocaleString('tr-TR')}}}},T.uc-.1); OUT('#cnt',T.grup-.4);
IN('#loc',T.misir-.1,{{y:16}}); OUT('#loc',T.grup-.4);
// İŞİ BIRAKTILAR: slam
tl.fromTo('#birak',{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.22,ease:'power4.in'}},T.isi-.12); flash(T.isi+.08,.35); shake(T.isi+.08,22); OUT('#birak',T.bunlar-.4);
IN('#siradan',T.bunlar-.1); OUT('#siradan',T.firavun-.35); IN('#vadi',T.bunlar+.2,{{y:14}}); OUT('#vadi',T.firavun-.35);
IN('#usta',T.duvar+.1); OUT('#usta',T.maaslari-.4);
// PARA -> TAHIL
tl.fromTo('#eq',{{opacity:0}},{{opacity:1,duration:.3}},T.maaslari); tl.fromTo('#eq s',{{textDecorationColor:'rgba(227,88,59,0)'}},{{textDecorationColor:'rgba(227,88,59,1)',duration:.25}},T.para+.35);
tl.fromTo('#eq b',{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:'back.out(2.4)'}},T.tahildi-.05); OUT('#eq',T.ekmek-.4);
IN('#bread',T.ekmek-.15); OUT('#bread',T.ama-.35);
// TAHIL GELMEDİ
tl.fromTo('#gelmedi',{{opacity:0,scale:1.35,filter:'blur(8px)'}},{{opacity:1,scale:1,filter:'blur(0px)',duration:.6,ease:'power3.out'}},T.gelmedi-.25); OUT('#gelmedi',T.gun1-.35);
// day tally
tl.fromTo('#tally',{{opacity:0}},{{opacity:1,duration:.3}},T.gun1-.3); tl.to('#tally',{{opacity:0,duration:.3}},T.ustalar-.3);
const dd=[T.gun1-.05,T.gun1+ (T.gun2-T.gun1)*.55,T.gun2+.25];
['#d1','#d2','#d3'].forEach((d,k)=>{{tl.fromTo(d,{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:.25,ease:'power3.out'}},dd[k]); if(k<2) tl.to(d,{{opacity:0,duration:.15}},dd[k+1]-.1)}});
document.querySelectorAll('#marks i').forEach((m,k)=>tl.to(m,{{scaleY:1,duration:.12,ease:'power2.out'}},T.gun1+k*((T.ustalar-.4-T.gun1)/10)));
// tools down
flash(T.yere+.1,.25); shake(T.yere+.15,12);
// march + sit
tl.fromTo('#crowd',{{opacity:0}},{{opacity:1,duration:.3}},T.hep-.1); tl.to('#crowd',{{opacity:0,duration:.3}},T.yetkili-.4);
document.querySelectorAll('#crowd .walk').forEach((f,k)=>tl.fromTo(f.parentNode,{{x:-1200}},{{x:0,duration:2.2,ease:'power2.out'}},T.hep-.1+k*.04));
document.querySelectorAll('#crowd .walk').forEach((f,k)=>tl.to(f.parentNode,{{scaleY:.6,duration:.3,ease:'power2.inOut'}},T.otur+k*.03));
document.querySelectorAll('#crowd .walk').forEach((f,k)=>tl.fromTo(f,{{y:0}},{{y:-8,duration:.25,yoyo:true,repeat:7,ease:'sine.inOut'}},T.hep+k*.04));
IN('#eylem',T.otur-.05); OUT('#eylem',T.yetkili-.4);
// quote
tl.fromTo('#quote',{{opacity:0}},{{opacity:1,duration:.3}},T.yetkili-.35); tl.to('#quote',{{opacity:0,duration:.35}},T.firavun2-.35);
IN('#q0',T.yetkili-.1,{{y:14}});
tl.fromTo('#q1',{{opacity:0,scale:1.7}},{{opacity:1,scale:1,duration:.22,ease:'power4.in'}},T.aciz-.1); shake(T.aciz+.1,14);
[['#q2',T.giysi],['#q3',T.yag],['#q4',T.balik]].forEach(([q,t])=>{{IN(q,t-.1,{{y:24}}); tl.to(q+' .x',{{scale:1,duration:.25,ease:'back.out(3)'}},t+.25)}});
// pharaoh vs bread
IN('#sonsuz',T.firavun2-.1); tl.to('#sonsuz',{{opacity:0,duration:.15}},T.ekmek2-.2);
tl.fromTo('#ekmekT',{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:.25,ease:'power4.in'}},T.ekmek2-.1); flash(T.ekmek2+.05,.3); OUT('#ekmekT',T.ve-.35);
// victory
tl.fromTo('#kazandi',{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.5,ease:'back.out(2)'}},T.kazandi-.05); flash(T.kazandi,.3); OUT('#kazandi',T.katip-.4);
IN('#katipT',T.katip-.1); OUT('#katipT',T.yazdi-.25);
IN('#tor',T.torino-.25,{{y:16}}); OUT('#tor',T.bu-.4);
// stamp
tl.fromTo('#stamp',{{opacity:0,scale:2.4,rotation:-14}},{{opacity:1,scale:1,rotation:-6,duration:.28,ease:'power4.in'}},T.bilinen+.15); shake(T.bilinen+.43,20); flash(T.bilinen+.43,.25);
tl.to('#stamp',{{opacity:0,duration:.3}},T.abone-.35);
IN('#endT',T.abone-.2); tl.fromTo('#sub',{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.45,ease:'back.out(2.6)'}},T.abone);
tl.to('#sub',{{scale:1.06,duration:.35,yoyo:true,repeat:3,ease:'sine.inOut'}},T.abone+.6);
// captions
document.querySelectorAll('.cap').forEach(el=>{{const s=+el.dataset.cs,e=+el.dataset.ce; tl.set(el,{{visibility:'visible'}},s); tl.set(el,{{visibility:'hidden'}},e)}});
CW.forEach(([id,s,e])=>{{tl.fromTo('#'+id,{{opacity:0,y:14}},{{opacity:1,y:0,duration:.16,ease:'power2.out'}},Math.max(0,s-.06));
  tl.set('#'+id,{{className:'w on'+($('#'+id).classList.contains('hl')?' hl':'')}},s); tl.set('#'+id,{{className:'w'+($('#'+id).classList.contains('hl')?' hl':'')}},e+.05)}});
// dust motes + grain drift, as a function of time
const cv=$('#dust'), g=cv.getContext('2d'); const hs=k=>{{const x=Math.sin(k*127.1+311.7)*43758.5453; return x-Math.floor(x)}};
const gold=[T.ve-.3,T.katip-.3];
function frame(t){{
  g.clearRect(0,0,1080,1920);
  for(let k=0;k<70;k++){{const sp=12+hs(k)*30, x=(hs(k+1)*1080+Math.sin(t*.4+k)*30)%1080, y=(1920-((hs(k+2)*1920+t*sp)%1920)), rr=1+hs(k+3)*2.6;
    g.globalAlpha=.18+.3*hs(k+4); g.fillStyle='#F3E6C4'; g.beginPath(); g.arc(x,y,rr,0,7); g.fill()}}
  if(t>gold[0]&&t<gold[1]+.5){{const a=Math.min(1,(t-gold[0])/.6)*Math.min(1,(gold[1]+.5-t)/.5);
    for(let k=0;k<90;k++){{const st=gold[0]+hs(k+9)*2.2, u=t-st; if(u<0)continue; const x=hs(k+11)*1080, y=-30+u*(380+hs(k+12)*260); if(y>1960)continue;
      g.globalAlpha=a*.85; g.fillStyle=k%3?'#F2C14E':'#E8D9A8'; g.save(); g.translate(x,y); g.rotate(u*2+k); g.beginPath(); g.ellipse(0,0,4,9,0,0,7); g.fill(); g.restore()}}}}
  g.globalAlpha=1;
  const gr=$('#grain'); const k=Math.floor(t*24); gr.style.transform=`translate(${{-(hs(k)*100)|0}}px,${{-(hs(k+1)*100)|0}}px)`;
}}
const clk={{t:0}}; tl.to(clk,{{t:DUR,duration:DUR,ease:'none',onUpdate:()=>frame(clk.t)}},0); frame(0);
tl.to({{}},{{duration:.001}},DUR-.001);
window.__timelines=window.__timelines||{{}}; window.__timelines.root=tl;
}})();
</script></body></html>'''
open(B + '/proj/index.html', 'w').write(doc)
json.dump(T, open(B + '/cues.json', 'w'), indent=1)
print('ok', len(SH), 'shots', len(chunks), 'caption chunks')
