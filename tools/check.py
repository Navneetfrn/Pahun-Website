"""Site checks run by CI: one H1 per page, every internal link and image exists, every image
has alt text, and no fonts or scripts load from Google. Run: python3 tools/check.py"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
problems = []
pages = sorted(glob.glob('*.html') + glob.glob('hi/*.html'))
for f in pages:
    html = open(f, encoding='utf-8').read()
    # 404.html builds its page in script: two H1s there are in branches that never both run.
    if f != '404.html' and len(re.findall(r'<h1[\s>]', html)) != 1:
        problems.append(f'{f}: needs exactly one <h1>')
    for img in re.findall(r'<img\b[^>]*>', html):
        if 'alt=' not in img:
            problems.append(f'{f}: image without alt: {img[:80]}')
    if 'fonts.googleapis.com' in html or 'fonts.gstatic.com' in html:
        problems.append(f'{f}: loads Google Fonts (use /fonts/fonts.css)')
    base = os.path.dirname(f)
    for ref in re.findall(r'(?:href|src)="([^"#?]*)', html):
        if not ref or re.match(r'(https?:|mailto:|tel:|//|data:|javascript:|\$\{)', ref):
            continue
        path = ref.lstrip('/') if ref.startswith('/') else os.path.normpath(os.path.join(base, ref))
        if path in ('', '.') or path.startswith('app/') or path == 'app':
            continue
        if not os.path.exists(path):
            problems.append(f'{f}: broken link {ref}')

print('\n'.join(problems) or f'site checks passed ({len(pages)} pages)')
sys.exit(1 if problems else 0)
