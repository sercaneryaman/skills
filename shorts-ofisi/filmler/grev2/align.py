# Forced alignment of the spoken text on the assembled voice -> ses/words.json [[word, start, end], ...]
import json, stable_whisper
P = '/home/user/shorts-ofisi/filmler/grev2'
text = ' '.join(l['say'] for l in json.load(open(P + '/lines.json')))
m = stable_whisper.load_model('medium')
r = m.align(P + '/ses/voice.wav', text, language='tr')
w = [[x.word.strip(), round(float(x.start), 3), round(float(x.end), 3)] for s in r.segments for x in s.words]
json.dump(w, open(P + '/ses/words.json', 'w'), ensure_ascii=False); print('words', len(w), w[:3], w[-2:])
