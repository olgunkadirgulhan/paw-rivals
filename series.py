"""2026-12-16 dizi testi: aynı karakterler, süren hikâye, merakta biten bölümler. Eski formatla yarı yarıya, 14 gün.
Amaç: her Short bağımsız "aynı durum" kalıbı olmasın; izleyicinin geri gelme/abone olma sebebi olsun."""
from datetime import datetime

FOOTER = '🐱 Our cat game on iPhone, The Cat: Rhythm Run (free): https://apps.apple.com/app/id6836345045?pt=youtube&ct=paw\n\nMake your own cat vs dog video, 3 free videos: https://fennecvideo.com/?tpl=catdog (our tool)\n\n#shorts #catvsdog #funnyanimals #animation'
TAGS = ['paw rivals', 'cat vs dog', 'cats vs dogs', 'funny cats', 'funny dogs', 'funny animals', 'animated series', 'pet animation']

# gags: motordaki gerçek sahneler; beats: sahne başına (üst panel, alt panel) başlığı; hook: açılış; cliff: kapanış merakı
SERIES = [
    dict(id='onebed', name='One Bed', format='catdog', cast={'cat': 'mochi', 'dog': 'husky'}, room='living', labels=('MOCHI', 'KODA'),
         about='Mochi the cat and Koda the dog live together. There is only ONE bed. One story, 7 short episodes.',
         eps=[
             dict(title='They Only Got ONE Bed 😼🐶', gags=['bed', 'box'],
                  hook=('ONE BED.', 'TWO PETS.'), beats=[('MOCHI TAKES THE BOX', 'KODA TAKES THE BED'), ('FINE. SHE KEEPS THE BOX', 'KODA WANTS THE BOX TOO')],
                  cliff=('NO BED. NO BOX.', 'WHO GETS BLAMED?')),
             dict(title='Who Broke the Bed? 😱', gags=['doorbell', 'cup'],
                  hook=('THE HUMANS', 'ARE HOME!'), beats=[('MOCHI: ACT NORMAL', 'KODA: PANIC!'), ('MOCHI BREAKS A GLASS TOO', 'KODA GETS BLAMED')],
                  cliff=('KODA KNOWS', 'IT WAS HER')),
             dict(title="The Dog's Revenge Plan 🥒", gags=['cucumber', 'laser'],
                  hook=('KODA WANTS', 'REVENGE'), beats=[('A CUCUMBER BEHIND MOCHI', 'KODA EATS THE EVIDENCE'), ('NOW THE RED DOT', 'KODA FALLS FOR IT TOO')],
                  cliff=('MOCHI SAW IT ALL', 'HER TURN NOW')),
             dict(title="The Cat's Payback Backfires 🛁", gags=['bath', 'vacuum'],
                  hook=("MOCHI'S", 'PAYBACK'), beats=[('SHE FALLS FOR HER OWN TRAP', 'KODA LOVES THE TRAP'), ('THEN THE VACUUM WAKES UP', 'KODA SAVES THE HOUSE')],
                  cliff=('WAIT... THUNDER?', 'A STORM IS COMING')),
             dict(title='The Night of the Thunder ⛈️', gags=['thunder', 'mirror'],
                  hook=('THE STORM', 'IS HERE'), beats=[('MOCHI HIDES', 'KODA NEEDS A HUG'), ('WHO IS THAT?!', 'KODA MAKES A FRIEND')],
                  cliff=('THEY HID TOGETHER', 'ARE THEY FRIENDS NOW?')),
             dict(title='Cat and Dog Try to Be Friends 🤝', gags=['food', 'treat'],
                  hook=('A PEACE', 'DINNER'), beats=[('MOCHI HATES THE MENU', 'KODA EATS FOR TWO'), ('MOCHI WILL NOT SAY SORRY', 'KODA SAYS IT WITH TRICKS')],
                  cliff=('A PACKAGE ARRIVED', 'IS IT A NEW BED?')),
             dict(title='They Finally Got a New Bed 🛏️', gags=['cake', 'bed'],
                  hook=('THE NEW BED', 'IS HERE!'), beats=[('FIRST, A PARTY', 'KODA EATS THE CAKE'), ('MOCHI STILL WANTS THE BOX', 'KODA... NOT AGAIN!')],
                  cliff=('SO... BED NUMBER 3?', 'NEW STORY NEXT')),
         ]),
    dict(id='treats', name='Who Ate the Treats', format='catdog', cast={'cat': 'nala', 'dog': 'beagle'}, room='kitchen', labels=('NALA', 'ROCKY'),
         about='The treats are gone. Nala the cat and Rocky the dog investigate, and one of them is lying. One mystery, 7 short episodes.',
         eps=[
             dict(title='The Treats Are GONE 😱', gags=['food', 'treat'],
                  hook=('SOMEONE ATE', 'THE TREATS'), beats=[('NALA BARELY ATE', 'ROCKY FINISHED FIRST'), ('NALA REFUSED THE LAST TREAT', 'ROCKY DID NOT')],
                  cliff=('NOW THEY ARE ALL GONE', 'WHO DID IT?')),
             dict(title='They Destroyed the Evidence ✉️', gags=['mail', 'mirror'],
                  hook=('A SECRET', 'NOTE!'), beats=[('NALA SITS ON THE CLUE', 'ROCKY SHREDS THE CLUE'), ('NALA FINDS A SUSPECT', 'ROCKY FORGIVES HIM')],
                  cliff=('THAT WAS A MIRROR', 'THE THIEF IS STILL HERE')),
             dict(title='The Dog Questions a Duck 🐤', gags=['doorbell', 'squeaky'],
                  hook=('SOMEONE IS', 'AT THE DOOR'), beats=[('NALA DOES NOT CARE', 'ROCKY: THE THIEF!'), ('THE ONLY WITNESS', 'ROCKY QUESTIONS HIM')],
                  cliff=('THE DUCK SAID NOTHING', 'TIME FOR A TRAP')),
             dict(title='The Trap Caught the Wrong One 🧶', gags=['yarn', 'laser'],
                  hook=('THE TRAP', 'IS READY'), beats=[('IT CAUGHT NALA', 'ROCKY BROKE THE TRAP'), ('A MOVING RED CLUE', 'ROCKY SUSPECTS HIS TAIL')],
                  cliff=('THE TRAP FAILED', 'THEN CAME THUNDER')),
             dict(title='Thunder Night: What Is in the Box? ⛈️', gags=['thunder', 'box'],
                  hook=('NOBODY', 'SLEEPS TONIGHT'), beats=[('NALA HIDES', 'ROCKY NEEDS A HUG'), ('WHY IS SHE IN A BOX?', 'ROCKY SEARCHES THE BOX')],
                  cliff=('CRUMBS IN THE BOX!', 'NALA, EXPLAIN.')),
             dict(title='Somebody Is Lying 🐠', gags=['fish', 'cup'],
                  hook=('THE FISH', 'SAW IT'), beats=[('THE FISH WILL NOT TALK', 'ROCKY TRIES BEING NICE'), ('NALA LOSES HER TEMPER', 'ROCKY GETS NERVOUS')],
                  cliff=('ONE OF THEM IS LYING', 'THE TRUTH IS NEXT')),
             dict(title='The Thief Was... 🥒', gags=['cucumber', 'cake'],
                  hook=('THE FINAL', 'TEST'), beats=[('NALA RUNS FROM THE SNACK', 'ROCKY EATS IT. WAIT...'), ('A CAKE TO BE SURE', 'ROCKY EATS THAT TOO')],
                  cliff=('IT WAS ROCKY!', 'NEW STORY NEXT')),
         ]),
    dict(id='vetday', name='Vet Day', format='catdog', cast={'cat': 'ginger', 'dog': 'goldie'}, room='bedroom', labels=('GINGER', 'GOLDIE'),
         about='Ginger the cat found out about vet day. Goldie the dog has no idea. One story, 7 short episodes.',
         eps=[
             dict(title='The Cat Found the Vet Card 😨', gags=['p_vet', 'sunbeam'],
                  hook=('GINGER KNOWS', 'WHAT IT IS'), beats=[('THE VET CARD!', 'GOLDIE HAS NO IDEA'), ('ONE LAST PERFECT NAP', 'GOLDIE CANNOT RELAX')],
                  cliff=('VET DAY IS TOMORROW', 'GINGER NEEDS A PLAN')),
             dict(title='The Dog Ruined Plan A and Plan B 📦', gags=['box', 'mail'],
                  hook=('PLAN A:', 'HIDE'), beats=[('NOBODY WILL LOOK IN HERE', 'GOLDIE FOUND THE BOX'), ('PLAN B: HIDE THE LETTER', 'GOLDIE DELIVERS IT')],
                  cliff=('BOTH PLANS FAILED', 'PLAN C IS WORSE')),
             dict(title='Playing Dead Did Not Work 😹', gags=['vacuum', 'ball'],
                  hook=('PLAN C:', 'RUN!'), beats=[('GINGER IS GONE', 'GOLDIE GUARDS THE HOUSE'), ('PLAN D: PLAY DEAD', 'GOLDIE WANTS TO PLAY')],
                  cliff=('OUT OF PLANS', 'AND A STORM IS COMING')),
             dict(title='Thunder the Night Before the Vet ⛈️', gags=['thunder', 'bed'],
                  hook=('THE NIGHT', 'BEFORE'), beats=[('GINGER HIDES FROM BOTH', 'GOLDIE IS SCARED TOO'), ('SHE SLEEPS IN THE BOX', 'HE FIGHTS THE BED')],
                  cliff=('IT IS MORNING', 'THE CAR IS WAITING')),
             dict(title='First, a Bath 🛁', gags=['bath', 'bubbles'],
                  hook=('BATH BEFORE', 'THE VET'), beats=[('GINGER WILL REMEMBER THIS', 'GOLDIE LOVES VET DAY'), ('SHE IS NOT FOOLED', 'HE FORGOT ABOUT THE VET')],
                  cliff=('THEY ARE CLEAN', 'NO WAY OUT NOW')),
             dict(title='The Dog Failed the Eye Test 🔴', gags=['laser', 'treat'],
                  hook=('AT THE VET:', 'THE EYE TEST'), beats=[('GINGER: ALMOST PERFECT', 'GOLDIE: NOT EVEN CLOSE'), ('GINGER REFUSES THE TREAT', 'GOLDIE IS A GOOD BOY')],
                  cliff=('THE RESULTS ARE IN', 'WHO IS HEALTHIER?')),
             dict(title='The Vet Results Are In 🏆', gags=['food', 'mirror'],
                  hook=('THE RESULTS:', 'NEW FOOD'), beats=[('GINGER HATES THE NEW FOOD', 'GOLDIE WANTS HERS TOO'), ('WHO TOLD THE VET?!', 'GOLDIE BLAMES NOBODY')],
                  cliff=('SEE YOU NEXT YEAR, VET', 'NEW STORY NEXT')),
         ]),
]

START = '2026-12-16'      # test günü 0
SON = '2027-01-02'        # yarım kalan dizinin son bölümleri bu tarihe kadar çıkar (12-30'dan sonra film + dizi)
END = '2026-12-30'        # bu günden sonra yeni dizi bölümü çıkmaz (sonuca göre karar: tools/series_report.py)


def get(sid):
    return next(s for s in SERIES if s['id'] == sid)


def episode(plan):
    """plan → (dizi, bölüm) ya da None"""
    if not plan.get('series'):
        return None
    s = get(plan['series'])
    return s, s['eps'][plan['ep'] - 1]


def due(hist, now):
    """Sıradaki dizi bölümü ya da None (None → eski format, kontrol grubu).
    Dizi/kontrol sırayla; gün değişince sıra da değişir → iki grup saatlere eşit dağılır."""
    today = now.strftime('%Y-%m-%d')
    if not START <= today <= SON:
        return None
    n = sum(1 for v in hist['videos'] if v.get('kind', 'short') == 'short' and v['date'].startswith(today))
    day = (now.date() - datetime.strptime(START, '%Y-%m-%d').date()).days
    if today < '2026-12-30' and (n + day) % 2:
        return None
    for s in SERIES:
        done = {v.get('ep') for v in hist['videos'] if v.get('series') == s['id']}
        for k in range(1, len(s['eps']) + 1):
            if k not in done:
                return s, k
    return None


def make_plan(s, k, rnd):
    e = s['eps'][k - 1]
    return dict(s['cast'], format=s['format'], gags=list(e['gags']), room=s['room'], seed=rnd.randrange(10 ** 6),
                series=s['id'], ep=k)


def metadata(plan, hist):
    s, e = episode(plan)
    k, n = plan['ep'], len(s['eps'])
    title = f"{e['title']} | {s['name']} Ep {k}"
    prev = next((v for v in reversed(hist['videos']) if v.get('series') == s['id'] and v.get('ep') == k - 1), None)
    first = next((v for v in hist['videos'] if v.get('series') == s['id'] and v.get('ep') == 1), None)
    links = ''
    if prev: links += f"◀ Ep {k - 1}: https://youtube.com/shorts/{prev['id']}\n"
    if first and k > 2: links += f"▶ Start from Ep 1: https://youtube.com/shorts/{first['id']}\n"
    nxt = f'Subscribe for Ep {k + 1}!' if k < n else 'That was the finale. Subscribe, a new story starts next!'
    desc = (f"{s['about']}\n\nEpisode {k} of {n}: {e['title']}\n\n{links}\n{nxt} What do you think happens next? 👇\n\n{FOOTER}")
    return title[:100], desc, TAGS + [s['name'].lower()]


def playlist(s, pl, upload):
    """Dizinin oynatma listesi (yoksa oluşturur)."""
    key = 'series:' + s['id']
    if key not in pl:
        r = upload.client().playlists().insert(part='snippet,status', body={
            'snippet': {'title': f"{s['name']} (full story)", 'description': s['about']},
            'status': {'privacyStatus': 'public'}}).execute()
        pl[key] = r['id']
    return pl[key]
