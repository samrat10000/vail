"""gets CC0 sounds from freesound (preview files, no login). Each sound page is checked for the CC0 licence. Writes manifest.csv"""
import re, os, sys, csv, html, urllib.request, urllib.parse, threading
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__))); UA = {'User-Agent': 'Mozilla/5.0'}; LIMIT = 300e6
# name: (search words, shortest, longest, how many)
W = {
 'boom': ('cinematic boom impact', .8, 9, 4), 'subdrop': ('sub drop bass', 1, 8, 3), 'metalslam': ('metal door slam heavy', .5, 7, 4), 'metalhit': ('large metal impact', .4, 7, 5), 'metalgroan': ('metal groan stress', 1.5, 15, 5),
 'cablesnap': ('cable snap', .2, 5, 3), 'ropecreak': ('rope creak tension', 1, 12, 3), 'chaindrag': ('heavy chain drag', 1, 12, 3), 'chainrattle': ('chain rattle heavy', .5, 9, 4), 'chaindrop': ('chain drop metal', .3, 7, 3),
 'rockhit': ('rock impact heavy stone', .3, 6, 5), 'rockfall': ('rock slide debris falling', 1.5, 15, 4), 'rockcrack': ('stone crack break', .3, 6, 4), 'debris': ('debris rubble falling', .8, 12, 4), 'concrete': ('concrete smash', .4, 8, 3),
 'explosion': ('explosion distant', 1.5, 12, 3), 'rumble': ('earthquake rumble', 5, 60, 3), 'thunder': ('thunder crack close', 2, 20, 4), 'zap': ('electric arc zap', .3, 6, 5), 'buzz': ('electricity hum buzz', 2, 30, 2),
 'whoosh': ('whoosh deep fast', .3, 4, 6), 'windflight': ('wind rushing fast', 4, 60, 2), 'liftmotor': ('elevator motor', 4, 60, 3), 'liftstop': ('elevator stop clunk', .4, 10, 3), 'brake': ('metal screech brake', .8, 10, 3),
 'glassbreak': ('glass shatter', .5, 5, 2), 'heartbeat': ('heartbeat single', .5, 10, 2), 'crowdcheer': ('stadium crowd cheer', 5, 60, 3), 'crowdlow': ('crowd murmur large', 8, 90, 2), 'crowdgasp': ('crowd gasp', .8, 8, 2),
 'rain': ('heavy rain loop', 10, 120, 2), 'drip': ('water drip cave', 1, 40, 3), 'waterbig': ('big water splash', .8, 8, 3), 'waterflow': ('water rushing underground', 6, 60, 2), 'underwater': ('underwater ambience deep', 8, 90, 2),
 'steps': ('footsteps concrete boots', 1.5, 20, 3), 'run': ('running footsteps concrete', 1.5, 15, 2), 'cloth': ('cloth movement jacket', .4, 8, 3), 'bodyfall': ('body fall thud', .3, 4, 3), 'thud': ('heavy thud', .2, 4, 4),
 'metaltap': ('tapping metal pipe', .3, 8, 3), 'knock': ('knock table wood', .3, 5, 2), 'van': ('van driving interior', 8, 90, 2), 'cardoor': ('van sliding door', .5, 8, 2), 'winch': ('winch motor', 2, 30, 2),
 'roomcave': ('cave ambience', 10, 120, 2), 'roomtone': ('apartment room tone fridge', 10, 120, 2), 'roomplant': ('industrial ambience hum tunnel', 10, 120, 3), 'creature': ('creature screech insect', .5, 8, 4), 'clicks': ('insect clicking creature', .5, 10, 2),
 'alarm': ('industrial alarm', 1, 12, 2), 'radio': ('radio static burst walkie', .2, 6, 3), 'lockclick': ('metal latch click', .1, 3, 3), 'beep': ('scanner beep', .1, 3, 2), 'pour': ('pouring water bottle', 1, 12, 2), 'mop': ('mopping floor', 1, 20, 2), 'reverseswell': ('reverse cymbal swell', 1, 9, 2), 'shimmer': ('magic shimmer glass', 1, 10, 3), 'chime': ('deep bell resonance', 2, 15, 2)}
size = [sum(e.stat().st_size for e in os.scandir('raw'))]; lock = threading.Lock(); rows = []; bad = []
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read()
def one(it):
    n, (words, lo, hi, k) = it; got = 0
    try: s = get('https://freesound.org/search/?'+urllib.parse.urlencode({'q': words, 'f': 'license:"Creative Commons 0" duration:[%s TO %s]' % (lo, hi)})).decode('utf8', 'ignore')
    except Exception as e: bad.append((n, 'search', str(e)[:60])); return
    for m in re.finditer(r'data-sound-id="(\d+)"\s+data-username="([^"]+)".*?data-mp3="([^"]+)".*?data-title="([^"]*)"\s+data-duration="([\d.]+)"', s, re.S):
        if got >= k or size[0] > LIMIT: break
        i, user, mp3, title, d = m.groups(); d = float(d)
        if not lo <= d <= hi: continue
        page = 'https://freesound.org/people/%s/sounds/%s/' % (urllib.parse.quote(html.unescape(user)), i)
        try:
            if 'creativecommons.org/publicdomain/zero' not in get(page).decode('utf8', 'ignore'): continue
            f = 'raw/%s_%d.mp3' % (n, got+1); b = get(mp3.replace('-lq.mp3', '-hq.mp3'))
        except Exception as e: bad.append((n, i, str(e)[:60])); continue
        open(f, 'wb').write(b); got += 1
        with lock: size[0] += len(b); rows.append((f, html.unescape(title), html.unescape(user), round(d, 1), page, 'CC0 1.0'))
    if got < k: bad.append((n, 'only', got))
with ThreadPoolExecutor(4) as x: list(x.map(one, W.items()))
rows.sort(); w = csv.writer(open('manifest.csv', 'w', newline='', encoding='utf-8')); w.writerow('file title author seconds source licence'.split()); w.writerows(rows)
print(len(rows), 'sounds', round(size[0]/1e6, 1), 'MB'); print('short:', bad)
