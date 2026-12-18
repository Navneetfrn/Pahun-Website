"""Hindi version of the website: writes hi/<page>.html for every page that build.py makes.

The English pages are the source. Each block of text (a heading, a paragraph, a button, a list
item...) is looked up in tools/hi.json, which maps the English HTML of that block to its Hindi
HTML (links and numbers kept). Anything not in hi.json stays in English, so a new English line
never breaks the Hindi page; run `python3 tools/hindi.py --missing` to list what needs translating.
Translations are a first draft: a native Hindi speaker should review them.

Runs at the end of tools/build.py. Needs beautifulsoup4.
"""
import json, os, re, sys
from bs4 import BeautifulSoup, NavigableString, Comment

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DICT = os.path.join(ROOT, 'tools', 'hi.json')
PAGES = ['index.html', 'artisans.html', 'patrons.html', 'crafts.html', 'melas.html', 'about.html', 'join.html',
         'partners.html', 'safety.html', 'privacy.html', 'terms.html', 'refunds.html', 'delete-account.html', 'get.html',
         'stories.html', 'story-madhubani.html', 'story-privacy.html',
         'story-mithila-painting-exhibition-delhi.html', 'story-moradabad-brass.html', 'story-swamimalai-bronze.html', 'story-konark-stone-carving.html', 'story-saharanpur-wood-carving.html', 'story-indian-wooden-toys.html', 'story-agra-marble-inlay.html', 'story-rajasthan-marble-craft.html', 'story-zari-zardozi-embroidery.html', 'story-kashmiri-crewel-embroidery.html', 'story-kathputli-puppets.html', 'story-durga-in-indian-folk-art.html', 'story-pattachitra.html', 'story-jaipur-blue-pottery.html', 'story-what-is-a-gi-tag.html', 'story-national-handicrafts-week.html', 'story-delhi-crafts-melas.html', 'story-handmade-vs-machine-made.html', 'story-indian-wood-carving.html', 'story-brass-idols.html']
# Legal pages keep their English text (a lawyer must approve any translation); only the menus change.
LEGAL = {'privacy.html', 'terms.html', 'refunds.html', 'story-madhubani.html', 'story-privacy.html',
         'story-mithila-painting-exhibition-delhi.html', 'story-moradabad-brass.html', 'story-swamimalai-bronze.html', 'story-konark-stone-carving.html', 'story-saharanpur-wood-carving.html', 'story-indian-wooden-toys.html', 'story-agra-marble-inlay.html', 'story-rajasthan-marble-craft.html', 'story-zari-zardozi-embroidery.html', 'story-kashmiri-crewel-embroidery.html', 'story-kathputli-puppets.html', 'story-durga-in-indian-folk-art.html', 'story-pattachitra.html', 'story-jaipur-blue-pottery.html', 'story-what-is-a-gi-tag.html', 'story-national-handicrafts-week.html', 'story-delhi-crafts-melas.html', 'story-handmade-vs-machine-made.html', 'story-indian-wood-carving.html', 'story-brass-idols.html'}
# (Stories posts also keep their English text until each post has a Hindi version.)
BLOCK = {'address', 'article', 'aside', 'blockquote', 'details', 'div', 'dl', 'fieldset', 'figure', 'footer', 'form',
         'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'header', 'hr', 'li', 'main', 'nav', 'ol', 'p', 'section', 'table', 'ul',
         'dt', 'dd', 'summary', 'figcaption', 'input', 'select', 'textarea', 'option', 'svg', 'img', 'video', 'button',
         'label', 'datalist', 'iframe', 'br', 'tr', 'td', 'th', 'script', 'style'}
ATTRS = ('placeholder', 'aria-label', 'alt', 'title')
norm = lambda s: re.sub(r'\s+', ' ', s).strip()
letters = lambda s: re.search(r'[A-Za-z]{2}', s or '')

def units(soup, legal=False):
    """Yield (kind, node) for every translatable piece."""
    body = soup.body
    def walk(el, in_main):
        for ch in list(el.children):
            if isinstance(ch, Comment):
                continue
            if isinstance(ch, NavigableString):
                if letters(str(ch)) and not (legal and in_main):
                    yield 'text', ch
                continue
            if ch.name in ('script', 'style', 'svg'):
                continue
            inner_main = in_main or ch.name == 'main'
            if not (legal and inner_main):
                for a in ATTRS:
                    if ch.get(a) and letters(ch.get(a)):
                        yield 'attr:' + a, ch
            has_block = any(getattr(d, 'name', None) in BLOCK for d in ch.descendants)
            if ch.name not in ('main',) and not has_block and letters(ch.get_text()) and not (legal and inner_main):
                yield 'html', ch
            else:
                yield from walk(ch, inner_main)
    yield from walk(body, False)
    if letters(soup.title.string if soup.title else ''):
        yield 'title', soup.title
    for m in soup.find_all('meta'):
        if m.get('name') == 'description' or m.get('property') in ('og:title', 'og:description'):
            yield 'meta', m

def key(kind, node):
    if kind == 'text': return norm(str(node))
    if kind.startswith('attr:'): return norm(node[kind[5:]])
    if kind == 'title': return norm(node.string)
    if kind == 'meta': return norm(node['content'])
    return norm(node.decode_contents())

def translate(fn, hi, missing):
    src = open(os.path.join(ROOT, fn), encoding='utf-8').read()
    soup = BeautifulSoup(src, 'html.parser')
    # Form answers stay in English so the team reads the same values from both languages.
    for opt in soup.find_all('option'):
        if not opt.has_attr('value'): opt['value'] = opt.get_text()
    if fn in LEGAL and soup.main:
        note = BeautifulSoup('<div class="wrap" style="padding-top:20px"><p class="small" lang="hi">यह पेज अभी केवल अंग्रेज़ी में है।</p></div>', 'html.parser')
        soup.main.insert(0, note)
    for kind, node in list(units(soup, fn in LEGAL)):
        k = key(kind, node)
        t = hi.get(k)
        if t is None:
            missing.setdefault(k, fn)
            continue
        if kind == 'text':
            lead = ' ' if str(node)[:1].isspace() else ''
            trail = ' ' if str(node)[-1:].isspace() else ''
            node.replace_with(lead + t + trail)
        elif kind.startswith('attr:'): node[kind[5:]] = t
        elif kind == 'title': node.string = t
        elif kind == 'meta': node['content'] = t
        else:
            node.clear()
            for c in list(BeautifulSoup(t, 'html.parser').contents): node.append(c)
    soup.html['lang'] = 'hi'
    sw = soup.find('a', class_='lang')
    if sw:
        sw['href'] = fn; sw['hreflang'] = 'en'; sw['lang'] = 'en'; sw['aria-label'] = 'Read in English'; sw.string = 'English'
        sw['data-en'] = '1'
    out = str(soup)
    # hi/ sits one folder down: shared files come from the site root; pages stay in hi/.
    out = re.sub(r'(href|src|srcset|poster)="(?!https?:|/|#|mailto:|[a-z-]+\.html)', r'\1="../', out)
    out = re.sub(r'href="([a-z-]+\.html)"([^>]*data-en="1")', r'href="../\1"\2', out)
    out = re.sub(r'<a ([^>]*)data-en="1"', r'<a \1', out).replace(' data-en="1"', '')
    out = re.sub(r'(srcset="[^"]*?), (img/)', r'\1, ../\2', out)
    out = out.replace('content="https://pahun.in/"', f'content="https://pahun.in/hi/{fn if fn != "index.html" else ""}"')
    out = re.sub(r'<link rel="canonical" href="https://pahun.in/([^"]*)"', r'<link rel="canonical" href="https://pahun.in/hi/\1"', out)
    out = out.replace('../favicon.ico', '/favicon.ico')
    os.makedirs(os.path.join(ROOT, 'hi'), exist_ok=True)
    open(os.path.join(ROOT, 'hi', fn), 'w', encoding='utf-8').write(out)

def main():
    hi = json.load(open(DICT, encoding='utf-8')) if os.path.exists(DICT) else {}
    missing = {}
    for fn in PAGES:
        if os.path.exists(os.path.join(ROOT, fn)): translate(fn, hi, missing)
    if '--missing' in sys.argv:
        json.dump(missing, sys.stdout, ensure_ascii=False, indent=1)
    else:
        print(f'hindi: {len(PAGES)} pages, {len(missing)} lines still in English')

if __name__ == '__main__':
    main()
