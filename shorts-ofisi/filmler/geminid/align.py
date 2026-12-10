import json, stable_whisper
P = '/home/user/shorts-ofisi/filmler/geminid'
say = ' '.join(json.load(open(P + '/lines.json'))).replace('13 Aralık', 'on üç Aralık').replace(' 35 ', ' otuz beş ').replace('20 ila 30', 'yirmi ila otuz')
m = stable_whisper.load_model('medium')
r = m.align(P + '/ses/voice.wav', say, language='tr')
w = [[x.word.strip(), round(float(x.start), 3), round(float(x.end), 3)] for s in r.segments for x in s.words]
json.dump(w, open(P + '/ses/words.json', 'w'), ensure_ascii=False); print(len(w), w[:4], w[-3:])
