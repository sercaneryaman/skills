p = '/home/user/shorts-ofisi/filmler/grev2/build.py'; s = open(p).read()
R = [
# mallet starts fully above the frame
("{{opacity:1,y:-900,rotation:-35}},{{opacity:1,y:0,rotation:8,duration:.55", "{{opacity:1,y:-1600,rotation:-35}},{{opacity:1,y:0,rotation:8,duration:.55"),
("{{opacity:1,y:-900,rotation:-35}},{{opacity:1,y:0,rotation:8,duration:.5,", "{{opacity:1,y:-1600,rotation:-35}},{{opacity:1,y:0,rotation:8,duration:.5,"),
# map zoom around the Valley of the Kings
("tl.fromTo('#mapg',{{scale:1,transformOrigin:`${{KV[0]}}px ${{KV[1]}}px`}},{{scale:1.9,", "tl.fromTo('#mapg',{{scale:1,svgOrigin:`${{KV[0]}} ${{KV[1]}}`}},{{scale:1.9,svgOrigin:`${{KV[0]}} ${{KV[1]}}`,"),
# bigger sacks and food labels
("""{''.join(f'<g class="sk" transform="translate({180+k*180},880)"><g class="skin">{SACK}</g></g>' for k in range(5))}""",
 """{''.join(f'<g class="sk" transform="translate({150+k*195},900) scale(1.45)"><g class="skin">{SACK}</g></g>' for k in range(5))}"""),
('<text x="150" y="1110" font-size="44" fill="#F3E6C4">BUĞDAY</text><path class="arw" d="M360 1095 L520 1095"', '<text x="120" y="1135" font-size="58" fill="#F3E6C4">BUĞDAY</text><path class="arw" d="M420 1115 L600 1115"'),
('<text x="560" y="1110" font-size="44" fill="#F2C14E">EKMEK</text>', '<text x="640" y="1135" font-size="58" fill="#F2C14E">EKMEK</text>'),
('<text x="150" y="1210" font-size="44" fill="#F3E6C4">ARPA</text><path class="arw" d="M360 1195 L520 1195"', '<text x="120" y="1235" font-size="58" fill="#F3E6C4">ARPA</text><path class="arw" d="M420 1215 L600 1215"'),
('<text x="560" y="1210" font-size="44" fill="#F2C14E">BİRA</text>', '<text x="640" y="1235" font-size="58" fill="#F2C14E">BİRA</text>'),
("BURSTS.push([T.gelmez+.1+k*.08,180+k*180,940,.35,'grain'])", "BURSTS.push([T.gelmez+.1+k*.08,150+k*195,990,.35,'grain'])"),
# day tiles centered and bigger
("""<g class="day" transform="translate({250+k*290},760)" opacity="0">""", """<g class="day" transform="translate({230+k*310},860) scale(1.25)" opacity="0">"""),
# workers bigger, fewer
("CREW = ''.join(worker(60 + k * 92, k) for k in range(11))", "CREW = ''.join(worker(70 + k * 135, k) for k in range(8))"),
('<g id="crew" transform="translate(0,1240)">{CREW}</g>', '<g id="crewwrap" transform="translate(0,1250) scale(1.55)"><g id="crew">{CREW}</g></g>'),
('<g id="gate" transform="translate(1300,1210)">', '<g id="gate" transform="translate(1300,1250) scale(1.4)">'),
# cycle rotates around its own centre
("tl.fromTo('#cring',{{rotation:0,transformOrigin:'0px 0px'}},{{rotation:360*2,", "tl.fromTo('#cring',{{rotation:0,svgOrigin:'0 0'}},{{rotation:360*2,svgOrigin:'0 0',"),
# reading light more visible
("background:radial-gradient(closest-side,rgba(255,235,170,.55),rgba(255,235,170,0));mix-blend-mode:screen", "background:radial-gradient(closest-side,rgba(255,240,190,.75),rgba(255,240,190,0));mix-blend-mode:screen;width:560px;height:110px"),
# timeline larger
('<line id="tl0" x1="80" y1="900" x2="1000" y2="900" stroke="#E8D9A8" stroke-width="8"', '<line id="tl0" x1="80" y1="900" x2="1000" y2="900" stroke="#E8D9A8" stroke-width="10"'),
('<text y="-50" text-anchor="middle" font-size="34" fill="#F3E6C4">GREV</text><text y="70" text-anchor="middle" font-size="30" fill="#c9b78f">MÖ ~1157</text>', '<text y="-60" text-anchor="middle" font-size="50" fill="#F3E6C4">GREV</text><text y="85" text-anchor="middle" font-size="40" fill="#c9b78f">MÖ ~1157</text>'),
('<text y="-50" text-anchor="middle" font-size="34" fill="#F3E6C4">ROMA</text><text y="70" text-anchor="middle" font-size="30" fill="#c9b78f">MÖ 753</text>', '<text y="-60" text-anchor="middle" font-size="50" fill="#F3E6C4">ROMA</text><text y="85" text-anchor="middle" font-size="40" fill="#c9b78f">MÖ 753</text>'),
('<text y="-50" text-anchor="end" x="20" font-size="34" fill="#F3E6C4">BUGÜN</text>', '<text y="-60" text-anchor="end" x="20" font-size="50" fill="#F3E6C4">BUGÜN</text>'),
('<circle r="20" fill="#E3583B"/>', '<circle r="26" fill="#E3583B"/>'),
('<path d="M150 1010 L150 1040 L470 1040 L470 1010"', '<path d="M150 1030 L150 1060 L470 1060 L470 1030"'),
('<text x="310" y="1110" text-anchor="middle" font-size="54"', '<text x="310" y="1150" text-anchor="middle" font-size="68"'),
]
for a, b in R:
    assert a in s, a[:80]
    s = s.replace(a, b)
# dust bursts: scattered puffs instead of a bead-like arc
old_start = s.index("  BURSTS.forEach(")
old_end = s.index("  g.globalAlpha=1; const k=Math.floor(t*24);")
new = """  BURSTS.forEach(([t0,x0,y0,sc=1,kind],bi)=>{{const u=t-t0; if(u<0||u>1.6)return; const n=kind==='grain'?30:90;
    for(let k=0;k<n;k++){{const r1=hs(k*3+bi*97), r2=hs(k*7+bi*31+5), r3=hs(k*11+bi*13+9);
      let x,y; if(kind==='grain'){{x=x0+(r1-.5)*60; y=y0+u*(200+r2*300)+300*u*u}}
      else{{const a=Math.PI+r1*Math.PI, v=(120+r2*520)*sc; x=x0+Math.cos(a)*v*u; y=y0+Math.sin(a)*v*u*.55+160*u*u}}
      g.globalAlpha=Math.max(0,1-u/1.6)*(kind==='grain'?.9:.35); g.fillStyle=kind==='grain'?'#E2C27A':'#d9c8a0';
      g.beginPath(); kind==='grain'?g.ellipse(x,y,3,7,k,0,7):g.arc(x,y,(1.5+r3*5)*(1+1.8*u),0,7); g.fill()}}}});
"""
s = s[:old_start] + new + s[old_end:]
open(p, 'w').write(s); print('patched')
