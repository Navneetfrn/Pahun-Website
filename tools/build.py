import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FONTS = '<link rel="preload" href="/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/fonts/fonts.css">'

NAV = [('artisans.html', 'For artisans'), ('patrons.html', 'For patrons'), ('crafts.html', 'Explore crafts'), ('melas.html', 'Melas and meets'), ('stories.html', 'Stories'), ('about.html', 'About'), ('/app/', 'Try the app')]

SITE = 'https://pahun.in'

def url_of(fn):
    return SITE + '/' if fn == 'index.html' else f'{SITE}/{fn}'

def head(title, desc, search, fn='index.html', extra='', og=None):
    og = og or ('img/og-image.jpg', 1200, 630)
    url = url_of(fn)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://pahun.in/{og[0]}">
<meta property="og:image:width" content="{og[1]}">
<meta property="og:image:height" content="{og[2]}">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:url" content="{url}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en-IN" href="{url}">
<link rel="alternate" hreflang="hi-IN" href="{SITE}/hi/{"" if fn == "index.html" else fn}">
<link rel="alternate" hreflang="x-default" href="{url}">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="img/icons/favicon.svg">
<link rel="icon" type="image/png" sizes="32x32" href="img/icons/favicon-32.png">
<link rel="apple-touch-icon" href="img/icons/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta name="theme-color" content="#b83a24">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' https://challenges.cloudflare.com; style-src 'self' 'unsafe-inline'; font-src 'self' data:; img-src 'self' data: blob: https://*.supabase.co; media-src 'self' blob: https://*.supabase.co; connect-src 'self' https://*.supabase.co; frame-src https://challenges.cloudflare.com; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="referrer" content="strict-origin-when-cross-origin">
{FONTS}
<link rel="stylesheet" href="css/site.css">
{extra}</head>
<body>
<header class="hd"><div class="wrap">
  <a class="logo" href="index.html" aria-label="Pahun home"><img src="img/logo.png" srcset="img/logo.png 1x, img/logo@2x.png 2x" alt="pahun" width="101" height="54"></a>
  <nav class="nav" aria-label="Main">{''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)}</nav>
  <a class="lang" href="hi/{fn}" hreflang="hi" lang="hi" aria-label="हिंदी में पढ़ें (Read in Hindi)">हिंदी</a>
  <a class="btn red" href="join.html">Join the waitlist</a>
</div></header>
<main>
'''

THREAD = '''<svg class="thread" viewBox="0 0 400 70" preserveAspectRatio="none" aria-hidden="true"><path d="M-20 10 C 120 46, 280 46, 420 10" fill="none" stroke="var(--red)" stroke-width="2" vector-effect="non-scaling-stroke"/></svg>'''

TASSEL = '''<svg aria-hidden="true" width="0" height="0" style="position:absolute"><defs><g id="ts"><line x1="0" y1="0" x2="0" y2="14" stroke="var(--gold)" stroke-width="1.5"/><circle cx="0" cy="18" r="6"/><rect x="-3" y="23" width="6" height="5" rx="1" fill="var(--navy)"/><path d="M-4 28 L4 28 L9 56 L-9 56 Z"/></g></defs></svg>'''

def tassels():
    return '''<div style="position:relative;height:92px" aria-hidden="true">''' + THREAD.replace('class="thread"', 'class="thread" style="position:absolute;inset:0 0 auto"') + '''
<svg style="position:absolute;left:16%;top:26px;width:24px;height:64px;overflow:visible"><g class="sw" fill="var(--gold)"><use href="#ts" x="12"/></g></svg>
<svg style="position:absolute;left:calc(50% - 12px);top:34px;width:24px;height:64px;overflow:visible"><g class="sw sw2" fill="var(--navy)"><use href="#ts" x="12"/></g></svg>
<svg style="position:absolute;right:16%;top:26px;width:24px;height:64px;overflow:visible"><g class="sw sw3" fill="var(--red)"><use href="#ts" x="12"/></g></svg></div>'''

CTA = '''<section class="cta"><div class="wrap">
  <div><h2>Be among the first on Pahun.</h2><p>Join the waitlist as a patron or as an artisan. It takes a minute.</p></div>
  <div class="btns" style="margin:0"><a class="btn" href="join.html#patron">Join as a patron</a><a class="btn ghost" href="join.html#artisan">Join as an artisan</a></div>
</div></section>'''

GETAPP = '''<div class="getapp">
      <a class="store web" href="/app/"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/></svg><span><small>Use it now</small><b>Open in browser</b></span></a>
      <span class="store" role="img" aria-label="App Store, coming soon"><svg viewBox="0 0 384 512" aria-hidden="true"><path fill="#F7F5F0" d="M318.7 268.7c-.2-36.7 16.4-64.4 50-84.8-18.8-26.9-47.2-41.7-84.7-44.6-35.5-2.8-74.3 20.7-88.5 20.7-15 0-49.4-19.7-76.4-19.7C63.3 141.2 4 184.8 4 273.5q0 39.3 14.4 81.2c12.8 36.7 59 126.7 107.2 125.2 25.2-.6 43-17.9 75.8-17.9 31.8 0 48.3 17.9 76.4 17.9 48.6-.7 90.4-82.5 102.6-119.3-65.2-30.7-61.7-90-61.7-91.9zm-56.6-164.2c27.3-32.4 24.8-61.9 24-72.5-24.1 1.4-52 16.4-67.9 34.9-17.5 19.8-27.8 44.3-25.6 71.9 26.1 2 49.9-11.4 69.5-34.3z"/></svg><span><small>Coming soon to the</small><b>App Store</b></span></span>
      <span class="store" role="img" aria-label="Google Play, coming soon"><svg viewBox="0 0 28 30" aria-hidden="true"><path fill="#00D7FE" d="M1.2.6C.9.9.7 1.5.7 2.2v25.6c0 .7.2 1.3.5 1.6l.1.1L15.6 15.2v-.4L1.3.5z"/><path fill="#FFCE00" d="M20.4 20l-4.8-4.8v-.4l4.8-4.8.1.1 5.7 3.2c1.6.9 1.6 2.4 0 3.4l-5.7 3.2z"/><path fill="#FF3A44" d="M20.5 19.9L15.6 15 1.2 29.4c.5.6 1.4.6 2.4.1l16.9-9.6"/><path fill="#00F076" d="M20.5 10.1L3.6.5C2.6-.1 1.7 0 1.2.6L15.6 15z"/></svg><span><small>Coming soon to</small><b>Google Play</b></span></span>
    </div>'''

FOOT = '''</main>
<footer class="ft"><div class="wrap">
  <div><img src="img/logo.png" srcset="img/logo.png 1x, img/logo@2x.png 2x" alt="pahun" width="120" height="65"><p class="mut">An app connecting India's artisans and patrons, with no middleman. Coming soon to Android and iPhone.</p></div>
  <div><h2>Pahun</h2><ul><li><a href="artisans.html">For artisans</a></li><li><a href="patrons.html">For patrons</a></li><li><a href="join.html">Join the waitlist</a></li><li><a href="partners.html">Partner with us</a></li><li><a href="/app/">Try the app</a></li><li><a href="https://admin.pahun.in/" rel="nofollow">Admin</a></li></ul></div>
  <div><h2>Discover</h2><ul><li><a href="stories.html">Stories</a></li><li><a href="crafts.html">Explore crafts</a></li><li><a href="melas.html">Melas and meets</a></li><li><a href="about.html">About the name</a></li></ul></div>
  <div><h2>Contact</h2><ul><li><a href="mailto:hello@pahun.in">hello@pahun.in</a></li><li><a href="privacy.html">Privacy</a></li><li><a href="terms.html">Terms</a></li><li><a href="refunds.html">Refunds</a></li><li><a href="delete-account.html">Delete your account</a></li><li><a href="safety.html">Stay safe from scams</a></li></ul></div>
  <div class="approw">
    <div><h2>Get the app</h2><p>Pahun is coming to iPhone and Android. You can use it today in your browser, and install it on your computer or phone from there.</p>
    <details class="webinfo"><summary>How to install the web app</summary><ol>
      <li>On a computer, open <a href="/app/">pahun.in/app</a> in Chrome or Edge and click the install icon at the right of the address bar.</li>
      <li>On Android, open it in Chrome, tap the ⋮ menu, then Add to home screen.</li>
      <li>On iPhone, open it in Safari, tap Share, then Add to Home Screen.</li>
    </ol></details></div>
    ''' + GETAPP + '''
  </div>
  <div class="base"><span>© 2026 Pahun</span><span>Connecting artisans &amp; patrons</span></div>
</div></footer>
''' + TASSEL + '''
<script src="js/config.js"></script>
<script src="js/crafts.js"></script>
<script src="js/craftmap.js"></script>
<script src="js/site.js"></script>
</body>
</html>
'''

def shot(name, alt):
    return f'<div class="shot"><img src="img/app/{name}.jpg" alt="{alt}" loading="lazy" width="520" height="1126"></div>'

def reel(rid, items, inset=False):
    figs = ''.join(f'<figure>{shot(n, a)}<figcaption><b>{t}</b><span>{s}</span></figcaption></figure>' for n, a, t, s in items)
    return (f'<div class="loopwrap{' inset' if inset else ''}"><div class="loop" id="{rid}" aria-roledescription="carousel" aria-label="Screens from the Pahun app"><div class="track">{figs}</div></div>'
            f'<button type="button" class="side prev" data-loop="{rid}" aria-label="Previous screen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>'
            f'<button type="button" class="side next" data-loop="{rid}" aria-label="Next screen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button></div>')

def reelnav(rid):
    return f'<div class="reelnav" data-loop="{rid}"><button type="button" class="prev" aria-label="Previous screen">←</button><button type="button" class="next" aria-label="Next screen">→</button></div>'

ICON = {
 'person': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--red)" stroke-width="2"><circle cx="22" cy="15" r="7"/><path d="M8 38c2-8 8-12 14-12s12 4 14 12"/></svg>',
 'play': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--navy)" stroke-width="2"><rect x="6" y="9" width="32" height="26" rx="4"/><path d="M19 16l9 6-9 6z" fill="var(--navy)"/></svg>',
 'award': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--gold)" stroke-width="2.2"><circle cx="22" cy="17" r="10"/><path d="M15 25l-3 13 10-5 10 5-3-13"/></svg>',
 'leaf': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--red)" stroke-width="2"><path d="M10 34C10 18 20 9 36 8c0 16-9 26-24 26z"/><path d="M10 34l14-14"/></svg>',
 'photo': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--navy)" stroke-width="2"><rect x="6" y="10" width="32" height="25" rx="4"/><circle cx="16" cy="19" r="3"/><path d="M8 32l10-9 7 6 5-4 7 6"/></svg>',
 'tent': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--gold)" stroke-width="2.2"><path d="M6 36L22 8l16 28z"/><path d="M22 8v28M16 36l6-10 6 10"/></svg>',
 'shield': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--gold)" stroke-width="2.2"><path d="M22 6l13 5v10c0 9-6 15-13 17C15 36 9 30 9 21V11z"/><path d="M16 22l4 4 8-8"/></svg>',
 'gift': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--red)" stroke-width="2"><rect x="8" y="17" width="28" height="19" rx="2"/><path d="M6 12h32v5H6zM22 12v24M22 12c-3-6-10-6-8-1M22 12c3-6 10-6 8-1"/></svg>',
 'share': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--navy)" stroke-width="2"><circle cx="12" cy="22" r="5"/><circle cx="32" cy="11" r="5"/><circle cx="32" cy="33" r="5"/><path d="M16.5 19.5l11-6M16.5 24.5l11 6"/></svg>',
 'book': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--gold)" stroke-width="2.2"><path d="M22 12c-5-4-11-4-15-3v25c4-1 10-1 15 3 5-4 11-4 15-3V9c-4-1-10-1-15 3zM22 12v25"/></svg>',
 'bell': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--red)" stroke-width="2"><path d="M12 30V20a10 10 0 0120 0v10l3 4H9z"/><path d="M19 38a3 3 0 006 0"/></svg>',
 'truck': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--navy)" stroke-width="2"><path d="M5 12h21v18H5zM26 18h7l6 6v6H26z"/><circle cx="12" cy="32" r="3.5" fill="var(--card)"/><circle cx="32" cy="32" r="3.5" fill="var(--card)"/></svg>',
 'globe': '<svg viewBox="0 0 44 44" fill="none" stroke="var(--gold)" stroke-width="2.2"><circle cx="22" cy="22" r="15"/><path d="M7 22h30M22 7c5 5 5 25 0 30M22 7c-5 5-5 25 0 30"/></svg>',
}

def feats(items, cols='g3'):
    return f'<div class="{cols}">' + ''.join(f'<div class="feat">{ICON[i]}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in items) + '</div>'

FLOW = '''<ol class="flow">
  <li><b>Patron pays</b><p>By UPI, card or netbanking, in India or abroad.</p></li>
  <li><b>Pahun holds it</b><p>The money waits safely with Pahun, not with a middleman.</p></li>
  <li><b>Artisan makes or packs</b><p>Pre-orders are made to order; ready pieces are packed.</p></li>
  <li><b>Ships with tracking</b><p>Both sides follow the parcel to the door.</p></li>
  <li><b>Paid in rupees</b><p>The patron confirms delivery and the payment goes to the artisan's bank.</p></li>
</ol>'''

def waitlist(role='patron', tabs=True, title='Join the waitlist', sub='Be among the first on Pahun when it opens.'):
    seg = '''<div class="seg" role="tablist" aria-label="I am joining as">
  <button type="button" role="tab" aria-selected="true" data-role="patron">I'm a patron</button>
  <button type="button" role="tab" aria-selected="false" data-role="artisan">I'm an artisan</button>
</div>''' if tabs else ''
    p = f'''<form class="fP" data-role="patron" novalidate{'' if role == 'patron' else ' hidden'}>
  <label class="fld">Your name<input name="name" id="p-name-{role}" autocomplete="name" required></label>
  <label class="fld">Email<input name="email" id="p-email-{role}" type="email" autocomplete="email" required></label>
  <label class="fld">Country<select name="country" id="p-country-{role}" autocomplete="country-name">
    <option>India</option><option>United States</option><option>United Kingdom</option><option>Canada</option><option>Australia</option><option>United Arab Emirates</option><option>Singapore</option><option>Germany</option><option>France</option><option>Other</option>
  </select></label>
  <div class="fld">Crafts you love <small>Optional</small><div class="chips crafts-love"></div></div>
  <label class="ok"><input type="checkbox" name="consent" required> Email me when Pahun opens. I can unsubscribe any time.</label>
  <button class="go" type="submit">Join as a patron</button>
  <p class="err" role="alert"></p>
</form>''' if (tabs or role == 'patron') else ''
    a = f'''<form class="fA" data-role="artisan" novalidate{'' if role == 'artisan' else ' hidden'}>
  <label class="fld">Your name<input name="name" id="a-name-{role}" autocomplete="name" required></label>
  <div class="fld">Phone (WhatsApp)<div class="ph"><input name="cc" value="+91" aria-label="Country code" inputmode="tel"><input name="phone" id="a-phone-{role}" type="tel" autocomplete="tel-national" inputmode="numeric" required aria-label="Phone number"></div></div>
  <div class="row">
    <label class="fld">Your craft<input name="craft" id="a-craft-{role}" list="cl-{role}" placeholder="e.g. Madhubani painting" required></label>
    <label class="fld">Language you prefer<select name="language" id="a-lang-{role}"><option>Hindi</option><option>English</option><option>Maithili</option><option>Bengali</option><option>Odia</option><option>Gujarati</option><option>Kannada</option><option>Marathi</option><option>Tamil</option><option>Telugu</option><option>Malayalam</option><option>Punjabi</option><option>Kashmiri</option><option>Urdu</option><option>Other</option></select></label>
  </div>
  <div class="row">
    <label class="fld">Village or town<input name="place" id="a-place-{role}" required></label>
    <label class="fld">State<input name="state" id="a-state-{role}" list="sl-{role}" required></label>
  </div>
  <label class="fld">Email <small>Optional</small><input name="email" id="a-email-{role}" type="email" autocomplete="email"></label>
  <label class="ok"><input type="checkbox" name="consent" required> Pahun may call or WhatsApp me about joining and arrange a verification visit.</label>
  <button class="go" type="submit">Join as an artisan</button>
  <p class="err" role="alert"></p>
  <datalist class="cl" id="cl-{role}"></datalist><datalist class="sl" id="sl-{role}"></datalist>
</form>''' if (tabs or role == 'artisan') else ''
    h = '''<form class="fH" data-role="host" novalidate>
  <div class="row"><label class="fld">Your name<input name="name" id="h-name" autocomplete="name" required></label>
  <label class="fld">City<input name="city" id="h-city" autocomplete="address-level2" required></label></div>
  <label class="fld">Email<input name="email" id="h-email" type="email" autocomplete="email" required></label>
  <label class="fld">What would you like to host?<select name="kind" id="h-kind"><option>A city meet with other patrons</option><option>A class with an artisan</option><option>A corporate or school workshop</option><option>A pop-up stall</option></select></label>
  <label class="fld">Craft you have in mind <small>Optional</small><input name="craft" id="h-craft"></label>
  <label class="ok"><input type="checkbox" name="consent" required> Email me about meets and classes in my city.</label>
  <button class="go" type="submit">Send my request</button>
  <p class="err" role="alert"></p>
</form>''' if role == 'host' else ''
    return f'''<div class="wl" data-role="{role}">
<div class="formview"><h2>{title}</h2><p class="sub">{sub}</p>{seg}{p}{a}{h}</div>
<div class="done" hidden>
  <div class="tickc"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div>
  <h2>You're on the list</h2><p></p>
  <div class="share" data-share="Pahun connects India's artisans directly with patrons. Join the waitlist:"><a class="wa" href="#" target="_blank" rel="noopener">Share on WhatsApp</a><button type="button" class="cp">Copy link</button></div>
  <button type="button" class="again">Add another sign-up</button>
</div></div>'''

PAGES = []

def page(fn, title, desc, search, body, extra='', og=None):
    PAGES.append(fn)
    open(os.path.join(OUT, fn), 'w').write(head(title, desc, search, fn, extra, og) + body + FOOT)

DICT = '''<div class="dict" role="group" aria-label="Dictionary entry: pahun">
    <p class="hw"><dfn lang="en">pahun</dfn> <span class="dev" lang="hi">(पाहुन)</span></p>
    <p class="pron"><span class="ipa" title="International Phonetic Alphabet">/ˈpaː.ɦʊn/</span><span class="say">say <b>PAA</b>-hoon</span><i>noun</i></p>
    <p class="def"><b>1.</b> An honoured guest.</p>
  </div>'''

# ---------------- HOME ----------------
ORG_LD = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Organization","name":"Pahun","url":"https://pahun.in/","logo":"https://pahun.in/img/icons/icon-512.png","description":"Pahun is an app that connects India's artisans directly with patrons, with no middleman.","email":"hello@pahun.in","areaServed":"IN","contactPoint":[{"@type":"ContactPoint","contactType":"customer support","email":"support@pahun.in","availableLanguage":["en","hi"]}]}
</script>
'''

SCAM_STRIP = '''<div class="alert" role="note"><div class="wrap"><b>Beware of fake Pahun calls.</b> Pahun will never ask for your OTP, PIN or bank details. <a href="safety.html">How to stay safe</a></div></div>'''

home = f'''
{SCAM_STRIP}
<section class="wrap hero">
  <div>
    <p class="tag">Connecting artisans &amp; patrons</p>
    <h1 style="margin-top:14px">Buy straight from the hands that make it.</h1>
    <p class="lede">Pahun is an app that connects India's artisans with patrons around the world, with no middleman. Artisans tell their story, show their craft and sell worldwide. Patrons follow the makers they love, share their stories, and buy, gift or pre-order.</p>
    <div class="btns"><a class="btn red" href="join.html#patron">Join as a patron</a><a class="btn line" href="join.html#artisan">Join as an artisan</a></div>
    <div class="facts">
      <div><b>No middleman</b><span>Patrons buy from the maker</span></div>
      <div><b>Paid in ₹</b><span>Payment held until delivery</span></div>
      <div><b><span data-count="gi">419</span> crafts</b><span>From every corner of India</span></div>
    </div>
  </div>
  <div class="film"><video src="img/pahun-intro.mp4" poster="img/pahun-intro.jpg" autoplay muted loop playsinline aria-label="The pahun wordmark drawn with a tasselled thread"></video></div>
</section>

<section class="band white">
  <div class="wrap">
    <div class="head"><div><h2>Every maker gets a page. Every piece carries its story.</h2><p class="lede">The Pahun app as it is today. Try it in your browser at <a href="/app/">pahun.in/app</a>.</p></div></div>
    {reel('homereel', [
      ('profile', 'Artisan profile screen', 'Meet the maker', 'Story, village, GI tag and a short video of the craft.'),
      ('product', 'A piece with its story and price', 'The story of each piece', 'Why it was made, what the symbols mean, how long it took.'),
      ('map', 'Craft map of India', 'A craft map of India', 'Tap a state to see its crafts and the artisans who make them.'),
      ('learn', 'Learn screen with craft videos', 'Learn', 'Free craft videos, famous masters and artisans who teach.'),
      ('classes', 'Offline classes in your city', 'Classes in your city', 'Artisans teach in person. Book a seat before they fill up.'),
      ('meets', 'City meets organised by patrons', 'City meets', 'Patrons organise meets in their city and invite an artisan.'),
      ('melas', 'Melas screen', 'Melas, every year', 'Craft fairs that come back each year, with a reminder for yours.'),
      ('share', 'Share a maker\'s story', 'Share their story', 'Send a maker\'s story to friends on WhatsApp, Instagram or Facebook.'),
      ('upload', 'Add a new piece', 'Add work in minutes', 'Photos cleaned up automatically, story and price in one form.'),
      ('hub', 'Artisan home screen', 'Your artisan home', 'Followers, requests from patrons and updates you send them.'),
    ])}
  </div>
</section>

<section class="band"><div class="wrap">
  <div class="g2">
    <div class="card side">
      <p class="tag" style="color:var(--red)">For artisans</p>
      <h2 style="margin-top:10px">Your craft, your story, your price.</h2>
      <ul class="ticks"><li>Your own page with your story, video, awards and the history of your craft</li><li>Sell in India and abroad; you are always paid in rupees</li><li>Payment is held safely until the patron receives your work</li><li>Announce fairs, run classes, and thank the patrons who share your work</li></ul>
      <div class="btns"><a class="btn red" href="artisans.html">How it works for artisans</a></div>
    </div>
    <div class="card side n">
      <p class="tag">For patrons</p>
      <h2 style="margin-top:10px">Meet the maker before you buy.</h2>
      <ul class="ticks"><li>Follow artisans and see new work as it is made</li><li>Buy, gift with a story card, or pre-order a piece made for you</li><li>Share a maker's story with one link, like pahun.in/shruti</li><li>Know your money goes to the person who made it</li></ul>
      <div class="btns"><a class="btn line" href="patrons.html">How it works for patrons</a></div>
    </div>
  </div>
</div></section>

<section class="band white"><div class="wrap">
  <div class="head"><div><h2>Payment held safely, from order to doorstep</h2><p class="lede">Pahun holds each payment until the patron confirms delivery, so artisans make with confidence and patrons buy with trust.</p></div></div>
  {FLOW}
</div></section>

<section class="band"><div class="wrap split" style="align-items:start">
  <div><div class="mapbox" id="minimap" style="max-width:520px;width:100%;margin-inline:auto"></div></div>
  <div>
    <h2>India's crafts, state by state.</h2>
    <p class="lede">The Pahun guide covers <span data-count="gi">419</span> crafts from <span data-count="states">30</span> states and union territories, from Madhubani painting to Kanchipuram silk. Each state shows a photo of one of its crafts, and the number is how many crafts it has. <span data-count="Critically endangered">4</span> crafts are already down to a few families.</p>
    <div id="minibox" style="margin-top:22px"></div>
    <div class="btns"><a class="btn red" href="crafts.html">Explore the crafts</a></div>
  </div>
</div></section>

<section class="band white"><div class="wrap split">
  <div>
    <h2>Meet the makers at melas, classes and city meets.</h2>
    <p class="lede">Craft fairs come back every year, and Pahun reminds you when your artisans will be there. Artisans teach offline classes in your city, and patrons organise city meets where everyone can meet a maker.</p>
    <ul class="ticks"><li>Melas that repeat every year, with their next dates</li><li>Classes in person, with limited seats. Many are free</li><li>City meets organised by patrons, for patrons</li></ul>
    <div class="btns"><a class="btn line" href="melas.html">See melas, classes and meets</a></div>
  </div>
  {reel('meetreel', [
      ('classes', 'Offline classes in your city', 'Classes in your city', 'Artisans teach in person.'),
      ('class', 'Booking a seat at a class', 'Book a seat', 'Seats are limited, so book early.'),
      ('meets', 'City meets organised by patrons', 'City meets', 'Organised by patrons, for patrons.'),
      ('melas', 'Melas that come back every year', 'Melas, every year', 'A reminder when yours comes round.'),
      ('learn', 'Learn screen', 'Learn', 'Videos, masters and teachers.'),
    ], inset=True)}
</div></section>

<section class="band"><div class="wrap name">
  {DICT}
  <p>The word comes from Maithili, the language of Mithila, home of Madhubani painting. On Pahun, every patron is welcomed into the maker's world, and every maker is honoured for their craft. <a href="about.html">More about Pahun</a></p>
</div></section>
{CTA}
'''
page('index.html', 'Pahun: connecting artisans and patrons',
     "Pahun connects India's artisans and patrons, with no middleman. Artisans tell their story and sell worldwide; patrons follow, share, buy, gift and pre-order.",
     "The home page of a marketing website for an app that connects Indian artisans directly with patrons. It shows an animated terracotta wordmark, an endlessly turning carousel of app screens, how held payments work, a colour-coded craft map of India and links to waitlists. Like a startup landing page for a handmade crafts marketplace.",
     home, ORG_LD)

# ---------------- ARTISANS ----------------
art = f'''
<section class="wrap hero">
  <div>
    <p class="tag">For artisans</p>
    <h1 style="margin-top:14px">Your craft, your story, your price.</h1>
    <p class="lede">Pahun gives every artisan a page of their own, like a shop and a museum label in one. Patrons in India and abroad find you, follow you and buy from you directly. You set your prices and you are always paid in rupees.</p>
    <div class="btns"><a class="btn red" href="#join">Join as an artisan</a><a class="btn line" href="#how">How joining works</a></div>
  </div>
  <div class="phones" style="max-width:520px;justify-self:center">{shot('profile', 'Artisan profile screen')}{shot('upload', 'Upload handicraft screen')}</div>
</section>

<section class="band white"><div class="wrap">
  <h2 style="margin-bottom:30px">What you get on Pahun</h2>
  {feats([
    ('person', 'Your own page', 'A cover, your photo, a verified badge, followers, and buttons to follow, message and share. Your page lives at a short link like pahun.in/yourname.'),
    ('play', 'Your story, in your words', 'A short video of you at work, with captions in the languages your patrons read.'),
    ('award', 'Showcase and awards', 'Your best work, and your awards shown with their certificates.'),
    ('leaf', 'The craft, explained', 'Its type, styles, materials, origin, history and GI tag, with sources, so patrons understand what they are buying.'),
    ('photo', 'Photos that look right', 'Add work from your phone. Pahun removes the background and corrects the colour for you.'),
    ('tent', 'Melas and classes', 'Tell patrons which mela you will be at and your stall. Ask for a class in a city: Pahun finds the place and fills the seats, and you only come and teach.'),
  ])}
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <h2>Paid in rupees, with the payment held safely</h2>
    <p class="lede">When a patron orders, Pahun holds the payment. You make or pack the piece, ship it with tracking, and once the patron confirms delivery the money goes to your bank account in rupees, wherever the patron lives.</p>
    <ul class="ticks"><li>Pre-orders let patrons commission work before it is made</li><li>Your dashboard shows what sold, what is on pre-order, what is held and what is paid out</li><li>Pahun's fees will be published before launch</li></ul>
  </div>
  <div class="card">
    <h3>Your dashboard</h3>
    <p class="small" style="margin-bottom:14px">Sample figures for illustration</p>
    <div class="dash">
      <div><b>14</b><span>Pieces sold this month</span></div>
      <div><b>3</b><span>Pre-orders to make</span></div>
      <div><b>₹18,400</b><span>Payment held</span></div>
      <div><b>₹42,750</b><span>Paid out to your bank</span></div>
    </div>
  </div>
</div></section>

<section class="band white"><div class="wrap split">
  <div class="phones" style="max-width:520px">{shot('thanks', 'Send thanks to a patron screen')}{shot('share', 'Patron sharing a story card')}</div>
  <div>
    <h2>Patrons who share your story bring new patrons</h2>
    <p class="lede">Patrons can send your story to friends on WhatsApp, Instagram and Facebook with one link. You can see who shared, and send them a thank-you card in your own words.</p>
  </div>
</div></section>

<section class="band" id="how"><div class="wrap">
  <h2 style="margin-bottom:30px">How joining works</h2>
  <ol class="flow f4">
    <li><b>Sign up</b><p>With your phone number and a one-time code, Google or email. Choose "I am an artisan".</p></li>
    <li><b>Tell us about your craft</b><p>Your craft, your village and the language you prefer.</p></li>
    <li><b>Verification visit</b><p>The Pahun team visits or calls to verify your work, so patrons can trust every page.</p></li>
    <li><b>Open your page</b><p>Add your story, your work and your prices, with our help if you want it.</p></li>
  </ol>
</div></section>

<section class="band white"><div class="wrap split" style="align-items:start">
  <div>
    <h2>Questions artisans ask</h2>
    <div class="faq" style="margin-top:24px">
      <details><summary>Do I need to speak English?</summary><p>No. You choose the app language in settings, and your story can have captions in other languages for patrons.</p></details>
      <details><summary>How do I get paid for orders from abroad?</summary><p>Patrons pay in their own currency, and you are always paid in rupees to your bank account after the patron confirms delivery.</p></details>
      <details><summary>Who ships the piece?</summary><p>You pack and ship it with tracking. Pahun is arranging shipping partners for India and abroad.</p></details>
      <details><summary>Can I take orders for work I have not made yet?</summary><p>Yes. Patrons can pre-order, and the day-by-day making timeline shows them how the piece is coming along.</p></details>
      <details><summary>Why is there a verification visit?</summary><p>So that every artisan on Pahun is real, and patrons know their money reaches the person who made the work.</p></details>
    </div>
  </div>
  <div id="join">{waitlist('artisan', tabs=False, title='Join as an artisan', sub='Our team will call or WhatsApp you to learn about your craft.')}</div>
</div></section>
{CTA}
'''
page('artisans.html', 'Pahun for artisans',
     'Sell your craft worldwide on Pahun with your own page, your story and your prices. Always paid in rupees, with payment held until delivery.',
     'A page for artisans on the Pahun website explaining what they get: their own profile, story video, showcase, photo tool, fairs and held payments in rupees. It has a sample dashboard, joining steps, questions and an artisan waitlist form. Like a seller sign-up page for a crafts marketplace.',
     art)

# ---------------- PATRONS ----------------
pat = f'''
<section class="wrap hero">
  <div>
    <p class="tag">For patrons</p>
    <h1 style="margin-top:14px">Meet the maker before you buy.</h1>
    <p class="lede">On Pahun you follow artisans, not brands. Every piece comes with the story of why it was made and what its symbols mean, and your money goes to the person who made it.</p>
    <div class="btns"><a class="btn red" href="#join">Join as a patron</a><a class="btn line" href="crafts.html">Explore crafts</a></div>
  </div>
  <div class="phones" style="max-width:520px;justify-self:center">{shot('product', 'Product screen')}{shot('meets', 'City meets screen')}</div>
</section>

<section class="band white"><div class="wrap">
  <h2 style="margin-bottom:30px">What you can do on Pahun</h2>
  {feats([
    ('person', 'Follow artisans', 'A feed of new work from the makers you follow, with story rings for what they are making today.'),
    ('book', 'Learn the craft', 'The story of each piece in the artisan\'s words, free craft videos, and the famous masters of each craft.'),
    ('gift', 'Buy, gift or pre-order', 'Send a gift with your message and a story card, or commission a piece made for you.'),
    ('share', 'Share their story', 'Send a maker\'s page to friends on WhatsApp or Facebook, or copy the link.'),
    ('bell', 'Classes, meets and melas', 'Book a seat at an artisan\'s class in your city, organise a city meet with other patrons, and get a reminder when a mela comes round.'),
    ('truck', 'Track every order', 'Follow your order from the workshop to your door, wherever you live.'),
  ])}
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <h2>One link tells their whole story</h2>
    <p class="lede">Every artisan has a short pahun.in link. Share it and your friends see the maker, their village, their craft and their work, ready to follow.</p>
    <p class="small" style="margin-top:14px">Prices show in your currency, set in settings. Artisans are always paid in rupees.</p>
  </div>
  <div class="sharecard">
    <p class="small" style="color:#5a5f68">Sample share card</p>
    <div class="who"><div class="av">S</div><div><h3 style="color:#1d222b">Shruti</h3><p style="color:#5a5f68;font-size:15px">Madhubani painter, Mithila, Bihar</p></div></div>
    <p style="color:#1d222b">Painting the Tree of Life with natural colours, the way her grandmother taught her. Follow her on Pahun.</p>
    <p class="url">pahun.in/shruti</p>
    <div class="share" data-share="Meet Shruti, a Madhubani painter from Mithila, on Pahun:" data-url="https://pahun.in/shruti"><a class="wa" href="#" target="_blank" rel="noopener">WhatsApp</a><a class="fb" href="#" target="_blank" rel="noopener">Facebook</a><button type="button" class="cp">Copy link</button></div>
  </div>
</div></section>

<section class="band white"><div class="wrap">
  <div class="head"><div><h2>Your money is held until your piece arrives</h2><p class="lede">You pay once. Pahun releases the payment to the artisan only after you confirm delivery.</p></div></div>
  {FLOW}
</div></section>

<section class="band"><div class="wrap split" style="align-items:start">
  <div>
    <h2>Questions patrons ask</h2>
    <div class="faq" style="margin-top:24px">
      <details><summary>Can I buy from outside India?</summary><p>Yes. Pahun is built for patrons worldwide, with international cards, prices in a second currency of your choice and tracked shipping.</p></details>
      <details><summary>How do I know the artisan is real?</summary><p>Every artisan gets a verification visit before their page shows the verified badge.</p></details>
      <details><summary>What if my order does not arrive?</summary><p>Your payment stays held by Pahun until you confirm delivery, so it is not released for a parcel you have not received.</p></details>
      <details><summary>I know an artisan who should be on Pahun.</summary><p>Wonderful. Share the <a href="join.html#artisan">artisan waitlist</a> with them, or add them in the app once it opens.</p></details>
    </div>
  </div>
  <div id="join">{waitlist('patron', tabs=False, title='Join as a patron', sub='We will email you when Pahun opens.')}</div>
</div></section>
{CTA}
'''
page('patrons.html', 'Pahun for patrons',
     'Follow India\'s artisans, read the story of each piece, and buy, gift or pre-order directly from the maker on Pahun.',
     'A page for patrons on the Pahun website: follow artisans, read the story of each piece, buy, gift or pre-order, share a maker\'s link, and how held payments protect them. It has a sample share card, questions and a patron waitlist form. Like a buyer page for a handmade marketplace.',
     pat)

# ---------------- CRAFTS ----------------
cr = f'''
<section class="wrap" style="padding-block:clamp(28px,4vw,52px) 8px">
  <p class="tag">Learn</p>
  <h1 style="margin-top:14px;max-width:16em">Explore India's crafts, state by state</h1>
  <p class="lede">The Pahun guide covers <span data-count="gi">419</span> GI-registered crafts. Each state shows a photo of one of its crafts, and the number is how many crafts it has. Choose a state to see a few of them.</p>
</section>
<section class="wrap" style="padding-block:24px 56px">
  <div class="learn">
    <div><div class="mapbox" id="bigmap"></div>
      <p class="small" style="margin-top:14px">State boundaries: DataMeet India (CC BY 4.0). Crafts are from the GI Registry of India.</p></div>
    <div class="mapside">
      <div><input class="search" id="q" type="search" placeholder="Search a craft or state" aria-label="Search crafts"><ul class="qres" id="qres" aria-live="polite"></ul></div>
      <div id="bigbox"></div>
    </div>
  </div>
</section>
<section class="band white"><div class="wrap">
  <div class="head"><div><h2>Crafts down to a few families</h2><p class="lede"><span data-count="Critically endangered">4</span> crafts are critically endangered and <span data-count="Endangered">5</span> more are endangered. Tap one to read its story. Counts are published estimates; status is Pahun's reading of the sources.</p></div></div>
  <div class="risk" id="risk"></div>
</div></section>
<section class="band"><div class="wrap split">
  <div class="phones" style="max-width:520px">{shot('learn', 'Learn screen with craft videos')}{shot('map', 'Craft map in the app')}</div>
  <div>
    <h2>More in Learn, inside the app</h2>
    <p class="lede">Every craft has its own page with its history, how it is made and its GI tag. Learn adds free craft videos, the famous masters of each craft, and artisans who teach classes near you.</p>
    <div class="btns"><a class="btn red" href="/app/">Open the app</a></div>
  </div>
</div></section>
''' + CTA
page('crafts.html', 'Explore Indian crafts',
     "A map of India's GI-registered crafts, state by state, from Madhubani painting to Kanchipuram silk, and the crafts down to a few families.",
     'A craft guide with a map of India where each state is filled with a photo of one of its crafts and shows how many crafts it has. Choosing a state opens one box with three or four of its crafts and photos. Below are the endangered crafts. Like a heritage atlas or museum guide.',
     cr)

# ---------------- MELAS ----------------
EV = [
  ('Late Jan to mid Feb', 'Every year', 'Surajkund International Crafts Mela', 'Faridabad, Haryana', 'One of India\'s biggest craft fairs, with artisans from every state and partner countries.'),
  ('Early February', 'Every year', 'Kala Ghoda Arts Festival', 'Mumbai, Maharashtra', 'Nine days of art, crafts stalls and workshops in south Mumbai.'),
  ('All year', 'Rotating stalls', 'Dilli Haat', 'INA and Pitampura, Delhi', 'Open-air craft bazaar where artisans take stalls in turn, a fortnight at a time.'),
  ('October or November', 'Kartik month', 'Pushkar Fair', 'Pushkar, Rajasthan', 'The camel fair\'s lanes are full of Rajasthani textiles, leather and silver.'),
  ('14 to 27 November', 'Every year', 'India International Trade Fair', 'Bharat Mandapam, New Delhi', 'State pavilions bring handloom and handicraft makers from across India.'),
  ('1 to 10 December', 'Every year', 'Hornbill Festival', 'Kisama, Kohima, Nagaland', 'Naga crafts, weaving and woodwork alongside music and food.'),
  ('Late December', 'Every year', 'Shilpgram Utsav', 'Udaipur, Rajasthan', 'A crafts village fair in the Aravalli foothills with folk artists from western India.'),
  ('November to February', 'Every winter', 'Rann Utsav', 'Dhordo, Kutch, Gujarat', 'Kutch embroidery, Ajrakh and Rogan in the tent city on the white desert.'),
  ('Late February', 'Every year', 'Taj Mahotsav', 'Agra, Uttar Pradesh', 'Ten days of crafts, food and music at Shilpgram near the Taj Mahal.'),
]
# One-off exhibitions and events with real dates. The page is built with each one under "On now and
# coming up" or "Past events" as of the build day; js/site.js moves it to Past by itself the day after
# it ends, so nothing has to be rebuilt. Photos are the Pahun team's own, taken at each event.
import datetime as _dt
DATED = [
  ('2026-12-04', '2027-03-21', '4 Dec 2026 to 21 Mar 2027', 'Doyennes of Mithila Painting', 'National Museum, Janpath, New Delhi',
   'From mud walls to paper, 1970s. India Biennale \'26, Ajanta Gallery, 1st floor. Open 10 am to 9 pm.', 'img/mela-mithila.jpg', 'The stone gateway in the National Museum garden'),
  ('2026-12-08', '2026-12-14', '8 to 14 Dec 2026', 'Cottage Celebrating Handicraft Week', 'Central Cottage Industries Emporium, Janpath, New Delhi',
   'A week of handicrafts from across India: stone inlay, brass, carved wood and textiles.', 'img/mela-cottage.jpg', 'Marble inlay plates at the Cottage'),
]
_today = _dt.date.today().isoformat()
def _dated(a, b, w, n, p, d, img, alt):
    st = 'Ended' if b < _today else 'On now' if a <= _today else 'Coming up'
    return (f'<div class="ev dated" data-start="{a}" data-end="{b}"><img src="{img}" alt="{alt}" loading="lazy" width="96" height="96">'
            f'<p class="when">{w}<small>{st}</small></p><div><h3>{n}</h3><p>{p}. {d}</p></div></div>')
dnow = ''.join(_dated(*x) for x in sorted(DATED) if x[1] >= _today)
dpast = ''.join(_dated(*x) for x in sorted(DATED, key=lambda x: x[1], reverse=True) if x[1] < _today)
evs = ''.join(f'<div class="ev"><p class="when">{w}<small>{r}</small></p><div><h3>{n}</h3><p>{p}. {d}</p></div><a class="btn line" href="join.html#patron">Remind me</a></div>' for w, r, n, p, d in EV)
mel = f'''
<section class="wrap hero">
  <div>
    <p class="tag">Melas, classes and city meets</p>
    <h1 style="margin-top:14px">Meet the makers at melas, in classes and in your city.</h1>
    <p class="lede">Craft has always been sold face to face. On Pahun, melas come back every year with a reminder for the ones you care about, artisans teach classes in your city, and patrons organise city meets where everyone can meet a maker.</p>
    <div class="btns"><a class="btn red" href="#meets">Organise a city meet</a><a class="btn line" href="#fairs">See the mela calendar</a></div>
  </div>
  <div class="phones" style="max-width:520px;justify-self:center">{shot('melas', 'Melas screen')}{shot('classes', 'Offline classes screen')}</div>
</section>

<section class="band white"><div class="wrap">
  <h2 style="margin-bottom:30px">Three ways to meet an artisan</h2>
  {feats([
    ('tent', 'At a mela, every year', 'Most craft fairs come back every year. Artisans post the mela and their stall, and Pahun reminds you when it comes round.'),
    ('book', 'In a class near you', 'Artisans teach in person in your city. Seats are limited and many classes are free. Book early.'),
    ('person', 'At a city meet', 'Patrons organise meets in their own city. Everyone nearby is told and can join, and the group can invite an artisan.'),
  ])}
</div></section>

<section class="band" id="classes"><div class="wrap split">
  <div class="phones" style="max-width:520px">{shot('class', 'Booking a seat at a class')}{shot('learn', 'Learn screen')}</div>
  <div>
    <p class="tag">Offline classes</p>
    <h2 style="margin-top:10px">Learn the craft from the person who makes it</h2>
    <ol class="steps">
      <li><b>An artisan asks for a class</b><p>They choose the city and how many seats.</p></li>
      <li><b>Pahun finds the place</b><p>We book a good venue and tell patrons nearby.</p></li>
      <li><b>You book a seat</b><p>Seats are limited and booking closes two days before the class, so decide early.</p></li>
      <li><b>Come and learn</b><p>Take home what you make. Afterwards you can choose to become the artisan's patron.</p></li>
    </ol>
    <div class="btns"><a class="btn red" href="/app/melas">See classes in the app</a><a class="btn line" href="artisans.html">Teach a class</a></div>
  </div>
</div></section>

<section class="band white" id="meets"><div class="wrap split" style="align-items:start">
  <div>
    <p class="tag">City meets</p>
    <h2 style="margin-top:10px">Organised by patrons, for patrons</h2>
    <ol class="steps">
      <li><b>Anyone can organise one</b><p>Pick a place and a date in your city, at home, in a gallery or at the office.</p></li>
      <li><b>Patrons nearby are told</b><p>Every patron in the city hears about it and can say they are coming.</p></li>
      <li><b>Invite an artisan together</b><p>The group can share the cost of an artisan's travel and stay through a paid pass.</p></li>
      <li><b>Meet the maker</b><p>See a demonstration, hear the story and buy straight from the hands that made it.</p></li>
    </ol>
  </div>
  {waitlist('host', tabs=False, title='Organise a city meet or class', sub='Tell us your city. We will help you set it up when Pahun opens.')}
</div></section>

<section class="band white" id="events"><div class="wrap">
  <div class="head"><div><h2>Exhibitions and events</h2><p class="lede">Craft exhibitions and one-off events the Pahun team has been to. When one is over it moves to past events.</p></div></div>
  <div class="events" id="ev-now"{' hidden' if not dnow else ''}>{dnow}</div>
  <h3 class="evpast" id="ev-past-h"{' hidden' if not dpast else ''}>Past events</h3>
  <div class="events" id="ev-past"{' hidden' if not dpast else ''}>{dpast}</div>
</div></section>

<section class="band" id="fairs"><div class="wrap">
  <div class="head"><div><h2>Melas that come back every year</h2><p class="lede">The big craft fairs where Pahun artisans will tell you their stall. These are their usual seasons; the app shows next year's dates once the organisers confirm them.</p></div></div>
  <div class="events">{evs}</div>
</div></section>
{CTA}
'''
page('melas.html', 'Pahun melas and meets',
     "Meet India's artisans at melas that come back every year, at classes in your city, and at city meets organised by patrons.",
     'A page about meeting artisans in person: offline classes taught by artisans, city meets organised by patrons with a form to organise one, and a calendar of yearly craft fairs such as Surajkund and Hornbill. Like an events page for a crafts community.',
     mel)

# ---------------- ABOUT ----------------
ab = f'''
<section class="wrap" style="padding-block:clamp(36px,5vw,72px) 0">
  <div class="name">
    <div><p class="tag" style="margin-bottom:14px">About Pahun</p>{DICT.replace('<p class="hw">', '<h1 class="hw">', 1).replace('</span></p>', '</span></h1>', 1)}</div>
    <p>The word comes from Maithili, the language of Mithila in Bihar, home of Madhubani painting. That is the spirit of the app: every patron is welcomed into the maker's world, and every maker is honoured for their craft.</p>
  </div>
  {tassels()}
</section>

<section class="band white"><div class="wrap">
  <h2 style="margin-bottom:30px">What we believe</h2>
  {feats([
    ('person', 'No middleman', 'Patrons buy from the person who made the piece. The artisan sets the price and is paid in rupees.'),
    ('book', 'The story is part of the piece', 'Why it was made, what its symbols mean and who made it travel with every sale and every share.'),
    ('shield', 'Trust on both sides', 'Artisans are verified with a visit. Payments are held until delivery. Awards are shown with their certificates.'),
    ('globe', 'Local craft, worldwide patrons', 'A maker in a village can sell to a patron in any country, with prices in the patron\'s currency.'),
    ('leaf', 'Crafts worth keeping alive', 'Our Learn guide tracks which crafts are down to a few families, and asks patrons to help find their artisans.'),
    ('award', 'Consent first', "Every artisan's photos, videos and story are shared only with their consent."),
  ])}
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <h2>Where Pahun is today</h2>
    <p class="lede">Pahun is preparing to launch on Android and iPhone. We are visiting our first artisans, setting up held payments that accept international cards, and arranging shipping partners for India and abroad.</p>
    <p class="lede">If you are an artisan, a patron, a craft organisation or a fair organiser and want to work with us, write to <a href="mailto:hello@pahun.in">hello@pahun.in</a>.</p>
  </div>
  <div class="film" style="aspect-ratio:16/10"><img src="img/pahun-intro.jpg" alt="The pahun wordmark with tasselled threads" loading="lazy" width="960" height="540"></div>
</div></section>
{CTA}
'''
page('about.html', 'About Pahun',
     "Pahun means honoured guest in Maithili. Learn what Pahun believes and where the app is today.",
     'The about page of the Pahun website: the meaning of the name in Maithili, the principles behind the artisan and patron app, where the project is today and how to get in touch. Like a company about page with a mission statement.',
     ab)

# ---------------- JOIN ----------------
jn = f'''
<section class="wrap hero" style="align-items:start">
  <div>
    <p class="tag">Join the waitlist</p>
    <h1 style="margin-top:14px">Be among the first on Pahun.</h1>
    <p class="lede">Pahun opens soon on Android and iPhone. Join as a patron to hear the moment it opens, or as an artisan and our team will get in touch about your craft.</p>
    <div class="g2" style="margin-top:30px;max-width:560px">
      <div><h2 class="h3">Patrons</h2><p class="mut">Follow artisans, read the story of each piece, and buy, gift or pre-order directly. <a href="patrons.html">Learn more</a></p></div>
      <div><h2 class="h3">Artisans</h2><p class="mut">Your own page, your own prices, paid in rupees, with payment held until delivery. <a href="artisans.html">Learn more</a></p></div>
    </div>
  </div>
  <div>{tassels()}{waitlist('patron')}</div>
</section>
'''
page('join.html', 'Join the Pahun waitlist',
     "Join the Pahun waitlist as a patron or an artisan. Be among the first to buy from, and sell to, real makers.",
     'A waitlist page for the Pahun app with a hanging sign-up card. Visitors choose patron or artisan and fill in a short form; patrons give name, email, country and favourite crafts, artisans give phone, craft, language, village and state. Like an early-access sign-up page.',
     jn)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pages_more.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stories.py')).read())

# ---------------- sitemap.xml and robots.txt ----------------
LOW = {'privacy.html', 'terms.html', 'refunds.html', 'delete-account.html'}
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{url_of(fn)}</loc><priority>{"0.3" if fn in LOW else "1.0" if fn == "index.html" else "0.7"}</priority></url>\n' for fn in PAGES)
    + ''.join(f'  <url><loc>{SITE}/hi/{"" if fn == "index.html" else fn}</loc><priority>0.5</priority></url>\n' for fn in PAGES if fn not in LOW)
    + f'  <url><loc>{SITE}/app/</loc><priority>0.8</priority></url>\n</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w').write(
    'User-agent: *\nAllow: /\n# Not pages: build tools and server files.\nDisallow: /tools/\nDisallow: /js/config.js\n\n'
    f'Sitemap: {SITE}/sitemap.xml\n')
print('ok')

# Hindi pages (hi/), from tools/hi.json
import subprocess, sys
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hindi.py')], check=True)
