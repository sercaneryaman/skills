p = '/home/user/shorts-ofisi/filmler/grev2/build.py'; s = open(p).read()
R = [
("cover('b2', 'met_559637.jpg', S[2] - .35, S[3] - .3, fx=.5, fy=.5, z0=1.0, z1=1.12, g='dark')", "plain('b2', S[2] - .35, S[3] - .3)"),
("cover('b7a', 'met_559637.jpg', S[7] - .35, T['nobet'] - .35, fx=.5, fy=.7, z0=1.4, z1=1.2, g='dark')", "plain('b7a', S[7] - .35, T['nobet'] - .35)"),
("cover('b4b', 'met_548572.jpg', T['boyar'] - .5, T['para'] - .35, fx=.55, fy=.42, z0=1.05, z1=1.25)", "cover('b4b', 'met_548572.jpg', T['boyar'] - .5, T['para'] - .35, fx=.55, fy=.42, z0=1.0, z1=1.0, g='gray')"),
(".g-dim .im{{", ".g-gray .im{{filter:grayscale(1) brightness(.5) contrast(1.1)}}\n.g-dim .im{{"),
('<img id="mallet" src="assets/img/met_559637.jpg">', '<img id="mallet" src="assets/img/mallet_cut.png">'),
("#mallet{{position:absolute;left:330px;top:640px;width:420px;", "#mallet{{position:absolute;left:350px;top:600px;width:380px;"),
("tl.fromTo('#mallet',{{opacity:1,y:-900,rotation:-35,left:330,top:640}}", "tl.fromTo('#mallet',{{opacity:1,y:-900,rotation:-35}}"),
("""const b4b=$('#b4b .im'); b4b.style.webkitMaskImage='url(#pm)';
$('#b4b').insertAdjacentHTML('afterbegin','<div class="gray" style="position:absolute;inset:0"></div>');
SHOW('#paint',T.boyar-.5,T.para-.35);
tl.fromTo('#b4b .im',{{filter:'grayscale(1) brightness(.55)'}},{{filter:'grayscale(0) brightness(1) sepia(.15)',duration:1.6,ease:'power1.inOut'}},T.boyar-.4);""",
"""SHOW('#paint',T.boyar-.5,T.para-.35);
$$('#paint .pstroke').forEach((p,k)=>tl.to(p,{{strokeDashoffset:0,duration:.45,ease:'power1.inOut'}},T.boyar-.35+k*.17));"""),
("</mask></defs></svg>", "</mask></defs><image href=\"assets/img/met_548572.jpg\" x=\"{PX:.0f}\" y=\"{PY:.0f}\" width=\"{PW:.0f}\" height=\"{PH:.0f}\" mask=\"url(#pm)\" preserveAspectRatio=\"none\" style=\"filter:sepia(.15) saturate(1.1)\"/></svg>"),
("doc = f'''<!doctype html>", "_w, _h = size('met_548572.jpg'); _s = max(1080 / _w, 1920 / _h); PW, PH = _w * _s, _h * _s\nPX = min(0, max(1080 - PW, 540 - .55 * PW)); PY = min(0, max(1920 - PH, 960 - .42 * PH))\ndoc = f'''<!doctype html>"),
]
for a, b in R:
    assert a in s, a[:70]
    s = s.replace(a, b)
open(p, 'w').write(s); print('patched')
