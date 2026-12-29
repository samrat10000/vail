"""Download the recorded electric guitar notes used by wings-full (all CC0: free for any use, no credit needed).
FreePats FSBS: a Fender guitar in drop C, plugged straight in (di) and through a real amp chain (amp, amp2).
Karoryfer Black And Green Guitars: short stopped notes (mute)."""
import json, re, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
OUT = Path(__file__).resolve().parent/'samples'; UA = {'User-Agent': 'sample-fetch'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
N = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11); jobs = []
def tree(r): return [x for x in json.loads(get('https://api.github.com/repos/%s/git/trees/HEAD?recursive=1' % r))['tree'] if x['type'] == 'blob']
for d, r, lo in (('gtr_di', 'freepats/electric-guitar-FSBS-direct', 0), ('gtr_amp', 'freepats/electric-guitar-FSBS-dist1', 50), ('gtr_amp2', 'freepats/electric-guitar-FSBS-dist2', 50)):
    for x in tree(r):
        m = re.search(r'/([A-G])(#?)(\d)_s\d_(\d\d)\.', x['path'])
        if m:
            k = 12*(int(m[3])+1)+N[m[1]]+bool(m[2])
            if k >= lo and (int(m[4]) <= 2 or k >= 55): jobs.append((d, r, x))
for x in tree('sfzinstruments/karoryfer.black-and-green-guitars'):
    if re.search(r'black/stac/staccato_(e|f|gb|g|ab|a|bb|b)3_|black/stac/staccato_(c|db|d|eb|e|f|gb|g|ab)4_', x['path']): jobs.append(('gtr_mute', 'sfzinstruments/karoryfer.black-and-green-guitars', x))
def one(j):
    d, r, x = j; p = OUT/d/Path(x['path']).name; p.parent.mkdir(parents=True, exist_ok=True)
    if not (p.exists() and p.stat().st_size == x['size']):
        b = get('https://raw.githubusercontent.com/%s/HEAD/%s' % (r, urllib.parse.quote(x['path'])))
        if len(b) != x['size'] or b[:4] not in (b'RIFF', b'fLaC'): return 'BAD '+x['path']
        p.write_bytes(b)
print(len(jobs), 'files', sum(j[2]['size'] for j in jobs)//2**20, 'MB')
with ThreadPoolExecutor(6) as ex: bad = [b for b in ex.map(one, jobs) if b]
print('problems:', bad or 'none')
