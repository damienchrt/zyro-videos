import sys; import json
WORDS = json.load(open('/tmp/on/words.json'))
ws = [list(w) for w in WORDS]
chunks, cur = [], []
for i, x in enumerate(ws):
    cur.append(x); txt = " ".join(y[0] for y in cur); nxt = ws[i + 1] if i + 1 < len(ws) else None
    punct = x[0][-1] in ",.?!:;…»"
    too_long = nxt is not None and len(txt) + 1 + len(nxt[0]) > 15
    gap = nxt is not None and nxt[1] - x[2] > 0.35
    if punct or len(cur) == 3 or too_long or gap or nxt is None: chunks.append(cur); cur = []
ts = lambda x: f"0:{int(x // 60):02d}:{x % 60:05.2f}"
head = open('/mnt/project-files/style-video/outils/3d/mincemeat/subs.py').read().split('head = """')[1].split('"""')[0]
L = []
for k, c in enumerate(chunks):
    s = c[0][1]; e = chunks[k + 1][0][1] if k + 1 < len(chunks) else c[-1][2] + 0.6
    e = min(e, c[-1][2] + 0.6, 53.4)
    L.append(f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{{\\pos(540,{1330 if 38.75 <= s < 41.55 else 1170})\\fscx85\\fscy85\\t(0,80,\\fscx100\\fscy100)}}{' '.join(y[0] for y in c).upper()}")
open("/tmp/on/subs.ass", "w").write(head + "\n".join(L) + "\n"); print(len(L))
