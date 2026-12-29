"""get_samples.py brass|choir   downloads the recordings the Veil score uses into samples/. Skips files already here.
brass: VSCO 2 Community Edition, CC0.  choir: Sonatina Symphonic Orchestra (Mattias Westlund), CC Sampling Plus 1.0: credit it, never use it in adverts for other things."""
import json, re, sys, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
OUT = Path(__file__).resolve().parent/'samples'; H = {'User-Agent': 'anim-tool'}; B = '^Brass/'
SETS = {'brass': ('sgossner/VSCO-2-CE', {'horn': B+r'F Horn/sus/.*(_v3_1|(D4|F4)_v1_1)\.wav$', 'tbn': B+r'Tenor Trombone/sus/.*(_v3_1|(A#0|C#1)_v2_1)\.wav$', 'tuba': B+r'Tuba/sus/.*(_v3_rr1|(D3|F0)_v1_rr1)_Mid\.wav$',
                  'tpt': B+r'Trumpet/sus/.*_v3_rr1\.wav$', 'tbn_stac': B+r'Tenor Trombone/stac/.*_v4_rr[12]\.wav$', 'tuba_stac': B+r'Tuba/stac/.*_v2_rr[12]_Sum\.wav$'}),
        'choir': ('peastman/sso', {'men': r'^Sonatina Symphonic Orchestra/Samples/Chorus/chorus-male-.*\.wav$', 'women': r'^Sonatina Symphonic Orchestra/Samples/Chorus/chorus-female-.*\.wav$'})}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=40).read()
repo, want = SETS[sys.argv[1]]; tree = json.loads(get('https://api.github.com/repos/%s/git/trees/master?recursive=1' % repo))['tree']; jobs = []
for d, rx in want.items():
    (OUT/d).mkdir(parents=True, exist_ok=True); jobs += [(x['path'], x['size'], OUT/d/Path(x['path']).name) for x in tree if x['type'] == 'blob' and re.search(rx, x['path'])]
def one(j):
    p, n, f = j
    if not (f.exists() and f.stat().st_size == n):
        b = get('https://raw.githubusercontent.com/%s/master/%s' % (repo, urllib.parse.quote(p))); assert len(b) == n and b[:4] == b'RIFF', p; f.write_bytes(b)
    return n
s = list(ThreadPoolExecutor(6).map(one, jobs)); print(sys.argv[1], len(s), 'files', round(sum(s)/1e6, 1), 'MB')
