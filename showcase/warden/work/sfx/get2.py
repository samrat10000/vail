"""second pass, one request at a time with a pause (the site limits fast use)"""
import re, time, glob, csv, os
src = open('get.py', encoding='utf-8').read().split('with ThreadPoolExecutor')[0]; exec(src.replace('__file__', '"get.py"') if False else src)
A = {'boom': 'deep boom', 'metalslam': 'metal door slam', 'cablesnap': 'wire snap', 'metalgroan': 'metal creak', 'chaindrag': 'chain drag', 'chainrattle': 'chain rattle', 'rockhit': 'rock impact', 'rockfall': 'rock slide', 'debris': 'debris', 'rockcrack': 'rock crack', 'rumble': 'rumble low', 'windflight': 'wind strong', 'whoosh': 'whoosh', 'liftstop': 'elevator', 'brake': 'metal screech', 'waterflow': 'water flowing', 'metaltap': 'metal tap', 'van': 'car interior driving', 'roomplant': 'industrial ambience', 'creature': 'monster screech', 'clicks': 'insect click', 'radio': 'radio static', 'lockclick': 'latch', 'shimmer': 'shimmer', 'chime': 'gong'}
old = list(csv.reader(open('manifest.csv', encoding='utf-8')))[1:]; rows[:] = [tuple(r) for r in old]; have = {r[4] for r in old}; bad.clear(); g0 = get
def get(u): time.sleep(1.3); return g0(u)
for n, w in A.items():
    lo, hi, k = W[n][1:]; k0 = len(glob.glob('raw/%s_*.mp3' % n)); got = k0
    if got >= k: continue
    try: s = get('https://freesound.org/search/?'+urllib.parse.urlencode({'q': w, 'f': 'license:"Creative Commons 0" duration:[%s TO %s]' % (lo, hi)})).decode('utf8', 'ignore')
    except Exception as e: bad.append((n, str(e)[:40])); time.sleep(20); continue
    for m in re.finditer(r'data-sound-id="(\d+)"\s+data-username="([^"]+)".*?data-mp3="([^"]+)".*?data-title="([^"]*)"\s+data-duration="([\d.]+)"', s, re.S):
        if got >= k: break
        i, user, mp3, title, d = m.groups(); d = float(d); page = 'https://freesound.org/people/%s/sounds/%s/' % (urllib.parse.quote(html.unescape(user)), i)
        if not lo <= d <= hi or page in have: continue
        try:
            if 'creativecommons.org/publicdomain/zero' not in get(page).decode('utf8', 'ignore'): continue
            b = get(mp3.replace('-lq.mp3', '-hq.mp3'))
        except Exception as e: bad.append((n, i, str(e)[:40])); time.sleep(10); continue
        got += 1; f = 'raw/%s_%d.mp3' % (n, got); open(f, 'wb').write(b); have.add(page); rows.append((f, html.unescape(title), html.unescape(user), round(d, 1), page, 'CC0 1.0'))
    if got < k: bad.append((n, got))
rows.sort(); w = csv.writer(open('manifest.csv', 'w', newline='', encoding='utf-8')); w.writerow('file title author seconds source licence'.split()); w.writerows(rows); print(len(rows), 'sounds; short:', bad)
