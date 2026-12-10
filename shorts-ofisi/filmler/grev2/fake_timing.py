# Test timings (before the real voice exists): 0.36 s per word, 0.5 s between lines.
import json
B = '/home/user/shorts-ofisi/filmler/grev2'
L = json.load(open(B + '/lines.json')); t = .4; words = []; lt = []
for l in L:
    a = t
    for w in l['say'].split():
        d = .3 + .025 * len(w); words.append([w, round(t, 3), round(t + d, 3)]); t += d + (.25 if w[-1] in '.:,' else .04)
    lt.append([a, t]); t += .5
import os; os.makedirs(B + '/ses', exist_ok=True)
json.dump(words, open(B + '/ses/words.json', 'w'), ensure_ascii=False); json.dump(lt, open(B + '/ses/lines_t.json', 'w'))
print('fake total', round(t, 1))
