p = '/home/user/shorts-ofisi/filmler/geminid/build.py'; s = open(p).read()
R = [
# no source credits on screen (description only)
("""    lab = f'<div class="lab">{html.escape(sh["lab"])}</div>' if sh['lab'] else ''""", "    lab = ''"),
# new title style: serif, sentence case, left-aligned with a gold bar, one word in gold italic
("""TITLES = {1: '13 ARALIK GECESİ', 2: 'SAATTE 100+<br>KAYAN YILDIZ', 3: 'GECE YARISI<br>→ ŞAFAK', 4: 'GEMİNİD<br>METEOR YAĞMURU',
          5: 'İKİZLER YÖNÜ', 6: 'KUYRUKLU<br>YILDIZ TOZU', 7: 'AMA BU KEZ:<br><b>BİR KAYA</b>', 8: '3200 PHAETHON',
          9: 'TOZ ŞERİDİ', 10: 'HER ARALIK', 11: 'SANİYEDE<br>~35 KM', 12: 'ŞEHİR IŞIĞINDAN<br>UZAKLAŞ',
          13: '20–30 DAKİKA', 14: 'İNCE HİLAL<br>KARANLIK GÖK', 15: '13–14 ARALIK', 16: 'BİR TOZ TANESİ'}
T_HTML = ''.join(f'<div class="t" id="t{k}">{v}</div>' for k, v in TITLES.items())""",
"""TITLES = {1: ('13 Aralık', 'gecesi'), 2: ('Saatte', '100+ kayan yıldız'), 3: ('Gece yarısından', 'şafağa'), 4: ('Geminid', 'meteor yağmuru'),
          5: ('İkizler', 'yönünden'), 6: ('Kuyruklu yıldız', 'tozu'), 7: ('Ama bu kez', 'bir kaya'), 8: ('3200', 'Phaethon'),
          9: ('Bir', 'toz şeridi'), 10: ('Her', 'aralık ayında'), 11: ('Saniyede', '~35 km'), 12: ('Şehir ışığından', 'uzak'),
          13: ('20–30', 'dakika'), 14: ('İnce', 'hilal'), 15: ('13–14', 'Aralık'), 16: ('Bir', 'toz tanesi')}
T_HTML = ''.join(f'<div class="t" id="t{k}"><span class="a">{a}</span><span class="b">{b}</span></div>' for k, (a, b) in TITLES.items())"""),
(""".t{{position:absolute;left:60px;right:60px;top:230px;text-align:center;opacity:0;z-index:50;font-weight:800;font-size:84px;line-height:1.05;letter-spacing:.02em;color:#F4F7FF;text-shadow:0 4px 30px rgba(0,0,0,.85)}}
.t b{{color:#FFD76A}}
#t1{{font-size:96px}} #t1,#t16,#t11,#t13{{color:#FFD76A}}""",
""".t{{position:absolute;left:84px;right:84px;top:215px;opacity:0;z-index:50;padding-left:34px;border-left:6px solid #FFD76A;text-shadow:0 4px 28px rgba(0,0,0,.9)}}
.t .a{{display:block;font-family:NS;font-weight:700;font-size:58px;line-height:1.1;color:#F4F7FF;letter-spacing:.005em}}
.t .b{{display:block;font-family:NSI;font-style:italic;font-weight:400;font-size:86px;line-height:1.05;color:#FFD76A}}"""),
("""for fam, fn, wts in (('NS', 'noto-serif', (700, 900)), ('IN', 'inter', (400, 600, 800))) for wt in wts for sub in ('latin', 'latin-ext'))""",
 """for fam, fn, wts in (('NS', 'noto-serif', (700, 900)), ('IN', 'inter', (400, 600, 800))) for wt in wts for sub in ('latin', 'latin-ext'))
FF += ''.join(f"@font-face{{font-family:NSI;font-weight:400;font-style:italic;src:url(assets/fonts/noto-serif-{sub}-400-italic.woff2){';unicode-range:U+0100-024F,U+1E00-1EFF' if sub == 'latin-ext' else ''}}}" for sub in ('latin', 'latin-ext'))"""),
("tl.fromTo('#t'+k,{{opacity:0,y:16}},{{opacity:1,y:0,duration:.6,ease:'power2.out'}},a);", "tl.fromTo('#t'+k,{{opacity:0,x:-24}},{{opacity:1,x:0,duration:.6,ease:'power2.out'}},a);"),
]
for a, b in R:
    assert a in s, a[:70]
    s = s.replace(a, b)
open(p, 'w').write(s); print('patched')
