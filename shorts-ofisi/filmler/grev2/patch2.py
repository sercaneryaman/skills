p = '/home/user/shorts-ofisi/filmler/grev2/build.py'; s = open(p).read()
R = [
("background:#E3583B;transform:scaleX(0);transform-origin:0 50%;border-radius:7px}}", "background:#E3583B;transform-origin:0 50%;border-radius:7px}}"),
("tl.to('#hk1 .strike',{{scaleX:1,duration:.35,ease:'power2.inOut'}},T.koleler+.45);", "tl.fromTo('#hk1 .strike',{{scaleX:0}},{{scaleX:1,duration:.35,ease:'power2.inOut'}},T.koleler+.45);"),
("tl.fromTo('#mallet',{{opacity:1,y:-900,rotation:-35}},{{y:0,rotation:8,duration:.55,ease:'power3.in'}},T.grev1-.6);",
 "tl.fromTo('#mallet',{{opacity:1,y:-900,rotation:-35}},{{opacity:1,y:0,rotation:8,duration:.55,ease:'power3.in'}},T.grev1-.6);"),
("tl.fromTo('#mallet',{{opacity:1,y:-900,rotation:-35}},{{y:0,rotation:8,duration:.5,ease:'power3.in'}},T.yere-.5);",
 "tl.fromTo('#mallet',{{opacity:1,y:-900,rotation:-35}},{{opacity:1,y:0,rotation:8,duration:.5,ease:'power3.in',immediateRender:false}},T.yere-.5);"),
('stroke-dasharray="1" stroke-dashoffset="1"', 'stroke-dasharray="1 1.2" stroke-dashoffset="1.1"'),
]
for a, b in R:
    assert a in s, a[:70]
    s = s.replace(a, b)
open(p, 'w').write(s); print('patched')
