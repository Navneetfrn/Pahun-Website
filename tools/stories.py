# Stories (the blog): stories.html and one page per post. Run through tools/build.py (shares its
# header, footer and page()). Each post's body is HTML in tools/stories/<file>; its details are in
# tools/stories.json (newest first). Add a post by adding a body file and an entry there. Rules: the
# "Blog writing rules" in the owner's ready-to-paste texts doc. The app's Stories (src/data/stories.ts
# in Pahun-App) are made from the same files: run `python3 scripts/import-stories.py ../pahun-website`
# there after changing a story.
#
# Fields: file, title (on the page), seo_title (the search result title, under 52 characters so
# " · Pahun" fits in 60), desc (lede and card text), meta (meta description, under 160 characters),
# keywords (for the Article data), pic, alt, credit (HTML), section, shown, iso, craft (app craft id
# or null), wide (true: a 3:2 photo across the page; false: a small square photo at the side).
import json as _json
import html as _html

_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stories')
POSTS = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stories.json'), encoding='utf-8'))
SECTIONS = ['Craft stories', 'Buying guides', 'Melas and events', 'Pahun']

def _related(p):
    """Three other posts to read next: same section first, then the newest."""
    same = [q for q in POSTS if q is not p and q['section'] == p['section']]
    rest = [q for q in POSTS if q is not p and q['section'] != p['section'] and q['section'] != 'Pahun']
    return (same + rest)[:3]

def _card(q, h='h3'):
    pic = q['pic'] or 'img/pahun-intro.jpg'
    hgt = 400 if q['pic'] else 338
    return (f'<a class="card storycard" href="{q["file"]}"><img src="{pic}" alt="" width="600" height="{hgt}" loading="lazy">'
            f'<p class="tag">{q["section"]}</p><{h}>{q["title"]}</{h}><p>{q["desc"]}</p></a>\n')

for p in POSTS:
    fn, title, desc, pic = p['file'], p['title'], p['desc'], p['pic']
    ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': title, 'description': p['meta'],
          'datePublished': p['iso'], 'dateModified': p['iso'], 'inLanguage': 'en-IN',
          'author': {'@type': 'Organization', 'name': 'Pahun'},
          'publisher': {'@type': 'Organization', 'name': 'Pahun', 'logo': {'@type': 'ImageObject', 'url': 'https://pahun.in/img/logo@2x.png'}},
          'mainEntityOfPage': f'https://pahun.in/{fn}', 'articleSection': p['section'], 'keywords': p['keywords']}
    if pic:
        ld['image'] = f'https://pahun.in/{pic}'
    crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': 'https://pahun.in/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Stories', 'item': 'https://pahun.in/stories.html'},
        {'@type': 'ListItem', 'position': 3, 'name': title, 'item': f'https://pahun.in/{fn}'}]}
    if not pic:
        fig = ''
    elif p['wide']:
        fig = f'<figure class="storyhero"><img src="{pic}" alt="{_html.escape(p["alt"])}" width="1200" height="800" fetchpriority="high"><figcaption>{p["credit"]}</figcaption></figure>'
    else:
        fig = f'<figure class="storyfig"><img src="{pic}" alt="{_html.escape(p["alt"])}" width="240" height="240"><figcaption>{p["credit"]}</figcaption></figure>'
    rel = ''.join(_card(q, 'h3') for q in _related(p))
    body = f'''
<article class="wrap legal story" style="max-width:760px;padding:48px 20px">
<p class="tag"><a href="stories.html">Stories</a> · {p["section"]} · {p["shown"]}</p>
<h1>{title}</h1>
<p class="lede">{desc}</p>
{fig}
{open(os.path.join(_dir, fn), encoding='utf-8').read()}
<p class="more"><a href="stories.html">← All stories</a></p>
</article>
<section class="wrap related" aria-labelledby="rel-h"><h2 id="rel-h">Read next</h2><div class="g3 stories">
{rel}</div></section>
'''
    og = (pic, 1200, 800) if pic and p['wide'] else None
    page(fn, f'{p["seo_title"]} · Pahun', p['meta'], f'A Pahun Stories post: {desc}', body,
         f'<script type="application/ld+json">{_json.dumps(ld, ensure_ascii=False)}</script>\n'
         f'<script type="application/ld+json">{_json.dumps(crumbs, ensure_ascii=False)}</script>\n', og)

_groups = ''.join(
    f'<h2 class="storysec">{s}</h2>\n<div class="g3 stories">\n' + ''.join(_card(q) for q in POSTS if q['section'] == s) + '</div>\n'
    for s in SECTIONS if any(q['section'] == s for q in POSTS))
_list = {'@context': 'https://schema.org', '@type': 'ItemList', 'itemListElement': [
    {'@type': 'ListItem', 'position': i + 1, 'url': f'https://pahun.in/{q["file"]}', 'name': q['title']} for i, q in enumerate(POSTS)]}
page('stories.html', 'Stories: Indian Crafts, Artisans and Melas · Pahun',
     "Stories about India's handmade crafts and GI-tagged handicrafts, the artisans who make them, buying guides and crafts melas worth visiting.",
     "The Stories page of the Pahun website: a list of posts about India's crafts, artisans, melas and how Pahun works. Like a magazine-style blog index.",
     f'''
<section class="wrap" style="padding-block:clamp(36px,5vw,72px)">
<p class="tag">Stories</p>
<h1>Stories from the makers' world</h1>
<p class="lede">Crafts, the people who make them, melas worth visiting, and how Pahun works. New stories every month.</p>
{_groups}</section>
''', f'<script type="application/ld+json">{_json.dumps(_list, ensure_ascii=False)}</script>\n')
