"""Baut fka.world aus dem Design (project/Main.dc.html).

Aufruf: python -I export.py <Main.dc.html>
Schreibt public/index.html und public/llms.txt und packt beides mit og.png in asapvo-mag.zip
(dieses Zip kommt per vercel.com/drop ins Projekt asapvo).
"""
import html, json, os, re, sys, zipfile

D = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://fka.world/'

BIO = ("VO (@asapvo), bürgerlich Ivo Bernegger ist ein Berner Künstler. Ironisch, gesellschaftskritisch, "
       "satirisch, gegen alles. Für nichts. Er sieht sich selbst als der dümmste – und gescheiteste Rapper "
       "gleichzeitig. Er arbeitet mit dem Producer SEELE (@44_ohm) alias Tobias Blatter. Neueste Releases: "
       "Album «GLOUB NID AUS» (2026), Video «GÄUD ISCH AUS» (2026). VO begann seine Karriere als Mitglied des "
       "aus FKA (Frauenkappelen) stammenden Cloudrap-Duos Yangboy$ (schreibweise: Ｙａｎｇｂｏｙ＄) zusammen mit "
       "K Rose und dem viralen Weyerli Hit 'Weni Zit Ha' (2016). Zudem arbeitete er seit 2015 unter dem "
       "Pseudonym Vole Bennett bei diversen Musikvideo-Produktionen mit.")
DESC = ("VO (@asapvo), Berner Künstler. Ironisch, gesellschaftskritisch, satirisch, gegen alles. Für nichts. "
        "Neu: Album «GLOUB NID AUS» und Video «GÄUD ISCH AUS» (2026).")

PROFILES = [  # Linktree @asapvo, ohne TikTok
    ('Instagram', 'https://www.instagram.com/asapvo/'),
    ('YouTube', 'https://www.youtube.com/@asapvoFKA'),
    ('Spotify', 'https://open.spotify.com/artist/0cov2eK8LSsUSYS1qZYFkT'),
    ('Apple Music', 'https://music.apple.com/artist/vo/1403843546'),
    ('Bandcamp', 'https://yangboys.bandcamp.com/'),
]
ALBUM = [('Apple Music', 'https://music.apple.com/ch/album/gloub-nid-aus/6807103487'),
         ('Spotify', 'https://open.spotify.com/album/6tXKspKX0iMMFJfDloQLl6')]
VIDEO = 'https://youtu.be/lScwe-9REvo'
YT_ID = 'https://www.youtube.com/channel/UCHVpPSfGDOcqyhsLMdYRcQA'  # gleicher Kanal, feste ID-Adresse
SEELE = 'https://www.instagram.com/44_ohm/'

LD = {
    '@context': 'https://schema.org',
    '@graph': [
        {'@type': 'WebSite', '@id': SITE + '#site', 'url': SITE, 'name': 'FKA.WORLD', 'about': {'@id': SITE + '#vo'}},
        {'@type': 'Person', '@id': SITE + '#vo', 'name': 'VO', 'alternateName': ['asapvo', 'Ivo Bernegger', 'Vole Bennett'],
         'url': SITE, 'image': SITE + 'og.png', 'description': BIO, 'jobTitle': 'Rapper',
         'homeLocation': {'@type': 'Place', 'name': 'Bern, Schweiz'},
         'sameAs': [u for _, u in PROFILES] + [YT_ID],
         'memberOf': {'@type': 'MusicGroup', 'name': 'Yangboy$', 'alternateName': 'Ｙａｎｇｂｏｙ＄',
                      'foundingLocation': {'@type': 'Place', 'name': 'Frauenkappelen'}},
         'colleague': {'@type': 'Person', 'name': 'SEELE', 'alternateName': ['44_ohm', 'Tobias Blatter'],
                       'jobTitle': 'Producer', 'sameAs': [SEELE]}},
        {'@type': 'MusicAlbum', 'name': 'GLOUB NID AUS', 'datePublished': '2026', 'byArtist': {'@id': SITE + '#vo'},
         'url': ALBUM[0][1], 'sameAs': [u for _, u in ALBUM]},
        {'@type': 'MusicVideoObject', 'name': 'GÄUD ISCH AUS', 'url': VIDEO, 'byArtist': {'@id': SITE + '#vo'}},
    ],
}

LLMS = f"""# VO (@asapvo)

> {DESC}

Diese Seite (FKA.WORLD) ist VOs Linktree. Sie ist als satirisches Mitarbeitendengespräch-Formular gestaltet.

## Bio

{BIO}

## Profile

""" + ''.join(f'- [{n}]({u})\n' for n, u in PROFILES) + f"""
## Neueste Releases

- Album «GLOUB NID AUS» (2026): [Apple Music]({ALBUM[0][1]}), [Spotify]({ALBUM[1][1]})
- Video «GÄUD ISCH AUS» (2026): [YouTube]({VIDEO})

## Producer

- SEELE (@44_ohm): [Instagram]({SEELE})
"""


def build(src):
    t = open(src, encoding='utf-8').read()
    h = re.search(r'<helmet>\s*(.*?)\s*</helmet>', t, re.S).group(1)
    b = re.search(r'</helmet>\s*(.*?)\s*</x-dc>', t, re.S).group(1)
    for a, c in (('class="desk {{mode}}"', 'class="desk"'),
                 ('onClick="{{toggle}}" aria-pressed="{{dark}}"', 'id="mode" aria-pressed="false"')):
        assert b.count(a) == 1, a
        b = b.replace(a, c)
    assert '{{' not in b and 'sc-' not in b
    T = 'Mitarbeitendengespräch MAG – VO'
    e = html.escape(DESC, quote=True)
    ld = json.dumps(LD, ensure_ascii=False, indent=1).replace('</', '<\\/')
    o = f'''<!doctype html>
<html lang="de-CH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T}</title>
<meta name="description" content="{e}">
<link rel="canonical" href="{SITE}">
<meta name="author" content="VO (@asapvo)">
<meta property="og:title" content="{T}">
<meta property="og:description" content="{e}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:,">
<link rel="alternate" type="text/markdown" href="/llms.txt" title="llms.txt">
<script type="application/ld+json">
{ld}
</script>
{h}
<style>html:has(.desk.dark){{background:#000}}</style>
</head>
<body>
{b}
<script>
(function(){{var d=document.querySelector('.desk'),m=document.getElementById('mode');
function set(on){{d.classList.toggle('dark',on);m.setAttribute('aria-pressed',on?'true':'false');try{{localStorage.setItem('mag-dark',on?'1':'0')}}catch(e){{}}}}
try{{if(localStorage.getItem('mag-dark')==='1')set(true)}}catch(e){{}}
m.addEventListener('click',function(){{set(!d.classList.contains('dark'))}});}})();
</script>
</body>
</html>
'''
    p = os.path.join(D, 'public')
    open(os.path.join(p, 'index.html'), 'w', encoding='utf-8', newline='\n').write(o)
    open(os.path.join(p, 'llms.txt'), 'w', encoding='utf-8', newline='\n').write(LLMS)
    with zipfile.ZipFile(os.path.join(D, 'asapvo-mag.zip'), 'w', zipfile.ZIP_DEFLATED) as z:
        for n in ('index.html', 'og.png', 'llms.txt'):
            z.write(os.path.join(p, n), n)
    print(len(o), re.findall(r'<a href="([^"]+)" target="(\w+)"', o))


if __name__ == '__main__':
    build(sys.argv[1])
