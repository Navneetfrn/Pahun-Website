# Stories (the blog): stories.html and one page per post. Run through tools/build.py (shares its
# header, footer and page()). Each post's body is HTML in tools/stories/<file>; add a post by adding
# a file there and a line to POSTS (newest first). Rules: the "Blog writing rules" in the owner's
# ready-to-paste texts doc.
import json as _json

POSTS = [
    # (file, title, description, picture or None, picture alt, picture credit html, section, date shown, ISO date)
    ('story-madhubani.html', 'What is Madhubani painting?',
     'The story, the colours and the five styles of Madhubani painting from Mithila, Bihar, and how to tell a real hand-painted piece from a print.',
     'img/crafts/madhubani.jpg', 'A Madhubani painting of the Mahavidya goddesses around a bright orange circle, inside a patterned border',
     'Madhubani Mahavidyas. Photo: toyin adepoju, <a href="https://commons.wikimedia.org/wiki/File:Madhubani_Mahavidyas.jpg" rel="nofollow">CC BY-SA 3.0</a>',
     'Craft stories', '17 December 2026', '2026-12-17'),
    ('story-privacy.html', 'How Pahun keeps your data safe',
     'What Pahun keeps about artisans and patrons, where it is stored, who it is shared with, and how to download, correct or erase it from the app.',
     None, '', '', 'Pahun', '17 December 2026', '2026-12-17'),
]
_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stories')

for fn, title, desc, pic, alt, credit, section, shown, iso in POSTS:
    ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': title, 'description': desc, 'datePublished': iso,
          'author': {'@type': 'Organization', 'name': 'Pahun'},
          'publisher': {'@type': 'Organization', 'name': 'Pahun', 'logo': {'@type': 'ImageObject', 'url': 'https://pahun.in/img/logo@2x.png'}},
          'mainEntityOfPage': f'https://pahun.in/{fn}'}
    fig = (f'<figure class="storyfig"><img src="{pic}" alt="{alt}" width="240" height="240"><figcaption>{credit}</figcaption></figure>' if pic else '')
    body = f'''
<article class="wrap legal story" style="max-width:760px;padding:48px 20px">
<p class="tag"><a href="stories.html">STORIES</a> · {section.upper()} · {shown.upper()}</p>
<h1>{title}</h1>
<p class="lede">{desc}</p>
{fig}
{open(os.path.join(_dir, fn), encoding='utf-8').read()}
<p class="more"><a href="stories.html">← All stories</a></p>
</article>
'''
    page(fn, f'{title} · Pahun', desc, f'A Pahun Stories post: {desc}', body,
         f'<script type="application/ld+json">{_json.dumps(ld, ensure_ascii=False)}</script>\n')

_cards = ''.join(
    f'<a class="card storycard" href="{fn}"><img src="{pic or "img/pahun-intro.jpg"}" alt="" width="600" height="{400 if pic else 338}" loading="lazy">'
    f'<p class="tag">{section.upper()}</p><h2>{title}</h2><p>{desc}</p></a>\n'
    for fn, title, desc, pic, alt, credit, section, shown, iso in POSTS)
page('stories.html', 'Stories · Pahun',
     "Stories about India's crafts, the artisans who make them, melas worth visiting and how Pahun works.",
     "The Stories page of the Pahun website: a list of posts about India's crafts, artisans, melas and how Pahun works. Like a magazine-style blog index.",
     f'''
<section class="wrap" style="padding-block:clamp(36px,5vw,72px)">
<p class="tag">STORIES</p>
<h1>Stories from the makers' world</h1>
<p class="lede">Crafts, the people who make them, melas worth visiting, and how Pahun works. New stories every month.</p>
<div class="g3 stories" style="margin-top:32px">
{_cards}</div>
</section>
''')
