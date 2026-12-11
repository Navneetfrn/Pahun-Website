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
- `join.html` waitlist

Shared files: `css/site.css`, `js/site.js` (navigation, waitlist forms, map), `js/crafts.js` (craft data and India outline), `img/` (logo, icons, app screens, intro video), `site.webmanifest`, `favicon.ico`.

## The app at /app
`app/` is the Pahun app built for the browser (from the Pahun-App repository, `npm run build:web -- ../pahun-website`). Don't edit it by hand; rebuild it. `_redirects` makes every `/app/...` address open the app, and `_headers` sets caching for its files. On a computer it shows in a phone frame; on a phone it runs full screen.

## Editing
Edit the HTML files directly, or edit `tools/build.py` (which writes all seven pages with a shared header and footer) and run `python3 tools/build.py`.

Brand colours: #B83A24 (terracotta), #F7F5F0 (background), #EFECE4 (panels). Fonts: Fraunces, Inter, Montserrat (Google Fonts).

## Before launch
- Waitlist: set `WAITLIST_ENDPOINT` at the top of `js/site.js` to a form backend (Formspree, Google Apps Script, etc.). Each sign-up is POSTed as JSON with a `role` of patron, artisan or host. Until then, sign-ups stay only in the visitor's browser.
- App screens in `img/app/` are crops of design pictures; replace with real screenshots.
- Set up the `hello@pahun.in` mailbox used as the contact address.

## Hosting
Deployed with Netlify from this repository (publish directory: the repository root, no build command). Every push to `main` goes live automatically.
