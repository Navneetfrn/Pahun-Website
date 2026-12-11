# Pahun website (pahun.in)

Marketing website for Pahun, the app connecting India's artisans and patrons.
A static site: plain HTML, CSS and JavaScript, no build step needed to host it.

## Pages
- `index.html` home
- `artisans.html` for artisans
- `patrons.html` for patrons
- `crafts.html` Learn guide: map and list of 29 crafts
- `melas.html` craft fairs, city meets and classes
- `about.html` the name and principles
- `join.html` waitlist (artisans go to the partner approvals queue, patrons to the admin inbox)
- `partners.html` delivery partners, agents, advertisers, shops and collectives apply
- `privacy.html`, `terms.html`, `refunds.html`, `delete-account.html` legal pages (drafts: the owner must confirm them)

Shared files: `css/site.css`, `js/site.js` (navigation, waitlist forms, map), `js/crafts.js` (craft data and India outline), `img/` (logo, icons, app screens, intro video), `site.webmanifest`, `favicon.ico`.

## The app at /app
`app/` is the Pahun app built for the browser (from the Pahun-App repository, `npm run build:web -- ../pahun-website`, which also writes `404.html` and `.nojekyll` here). Don't edit them by hand; rebuild. On a computer the app shows in a phone frame; on a phone it runs full screen. On GitHub Pages, `404.html` opens the app for deep links like `/app/discover` and sends share links like `/ananya` to `/app/ananya`; `.nojekyll` stops GitHub from dropping the app's `_expo/` folder.

## Editing
Edit the HTML files directly, or edit `tools/build.py` (which writes all seven pages with a shared header and footer) and run `python3 tools/build.py`.

Brand colours: #B83A24 (terracotta), #F7F5F0 (background), #EFECE4 (panels). Fonts: Fraunces, Inter, Montserrat (Google Fonts).

## Before launch
- Forms: fill in `js/config.js` (Supabase address, publishable key, Cloudflare Turnstile site key). Sign-ups and applications then reach admin.pahun.in. Until then they stay only in the visitor's browser.
- App screens in `img/app/` are crops of design pictures; replace with real screenshots.
- Set up the `hello@pahun.in` mailbox used as the contact address.

## Hosting
pahun.in is served by **GitHub Pages** from the `main` branch of this repository (the `CNAME` file holds the domain). Every push to `main` goes live in a minute or two. No build step. Keep the empty `.nojekyll` file: without it GitHub runs Jekyll, which drops the app's `_expo/` folder.

`.htaccess` (Apache/GoDaddy) and `_headers` / `_redirects` (Netlify, Cloudflare Pages) are kept in case the site moves; GitHub Pages ignores them, so security headers there are not set.
