p = '/home/user/shorts-ofisi/filmler/grev2/build.py'; s = open(p).read()
R = [
("$('#tKV').setAttribute('x',KV[0]-30); $('#tKV').setAttribute('y',KV[1]+80); $('#tKV').setAttribute('text-anchor','end');",
 "$('#tKV').setAttribute('x',KV[0]-40); $('#tKV').setAttribute('y',KV[1]+80); $('#tKV').setAttribute('text-anchor','middle');"),
("tl.to('#pin',{{opacity:1,duration:.3}},T.krallar-.1);", "tl.to('#pin',{{opacity:1,duration:.3}},T.krallar-.1); tl.to('#tMed,#tNil',{{opacity:0,duration:.3}},T.krallar-.45);"),
("""<g class="sk" transform="translate({150+k*195},900) scale(1.45)">""", """<g class="sk" transform="translate({150+k*195},800) scale(1.45)">"""),
("BURSTS.push([T.gelmez+.1+k*.08,150+k*195,990,.35,'grain'])", "BURSTS.push([T.gelmez+.1+k*.08,150+k*195,890,.35,'grain'])"),
]
for a, b in R:
    assert a in s, a[:80]
    s = s.replace(a, b)
open(p, 'w').write(s); print('patched')
