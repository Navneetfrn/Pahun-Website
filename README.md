# Pahun website (pahun.in)

Marketing website for Pahun, the app connecting India's artisans and patrons.
A static site: plain HTML, CSS and JavaScript, no build step needed to host it.

## Pages
- `index.html` home
- `artisans.html` for artisans
- `patrons.html` for patrons
- `crafts.html` Learn guide: craft map of India (state colours, a number per state, one box of 3 to 4 crafts) and the endangered crafts
- `melas.html` offline classes, city meets organised by patrons, and yearly melas
- `about.html` the name and principles
- `join.html` waitlist (artisans go to the partner approvals queue, patrons to the admin inbox)
- `partners.html` delivery partners, agents, advertisers, shops and collectives apply
- `safety.html` scam warning: Pahun never asks for your OTP, PIN or bank details (linked from the home page strip and the footer)
- `privacy.html`, `terms.html`, `refunds.html`, `delete-account.html` legal pages (drafts: the owner must confirm them)

Shared files: `css/site.css`, `js/site.js` (navigation, endless screen carousel, waitlist forms, map), `js/crafts.js` (endangered craft notes), `js/craftmap.js` and `img/crafts/` (state shapes and crafts from the app's catalogue: rebuild with `python3 tools/make_craftmap.py ../Pahun-App`), `img/` (logo, icons, app screens, intro video), `site.webmanifest`, `favicon.ico`.

## The app at /app
`app/` is the Pahun app built for the browser (from the Pahun-App repository, `npm run build:web -- ../pahun-website`, which also writes `404.html` and `.nojekyll` here). Don't edit them by hand; rebuild. On a computer the app shows in a phone frame; on a phone it runs full screen. On GitHub Pages, `404.html` opens the app for deep links like `/app/discover` and sends share links like `/ananya` to `/app/ananya`; `.nojekyll` stops GitHub from dropping the app's `_expo/` folder.

## Editing
`tools/build.py` also writes `sitemap.xml` and `robots.txt`, and gives every page its canonical, hreflang and og:url tags. The home page carries the Organization structured data (JSON-LD).

Edit the HTML files directly, or edit `tools/build.py` (which writes all seven pages with a shared header and footer) and run `python3 tools/build.py`.

Brand colours: #B83A24 (terracotta), #F7F5F0 (background), #EFECE4 (panels). Fonts: Fraunces, Inter, Montserrat, self-hosted in `fonts/` (SIL Open Font License; `fonts/fonts.css`).

## Before launch
- Forms: fill in `js/config.js` (Supabase address, publishable key, Cloudflare Turnstile site key). Sign-ups and applications then reach admin.pahun.in. Until then they stay only in the visitor's browser.
- Set up the `hello@pahun.in` mailbox used as the contact address.

## Hosting
pahun.in is served by **GitHub Pages** from the `main` branch of this repository (the `CNAME` file holds the domain). Every push to `main` goes live in a minute or two. No build step. Keep the empty `.nojekyll` file: without it GitHub runs Jekyll, which drops the app's `_expo/` folder.

`.htaccess` (Apache/GoDaddy) and `_headers` / `_redirects` (Netlify, Cloudflare Pages) are kept in case the site moves; GitHub Pages ignores them, so security headers there are not set.

## Checks and publishing
- `python3 tools/check.py` checks one H1 per page, links, image alt text and fonts. CI runs it on every pull request, and also checks that the pages match `tools/build.py`.
- `pahun.in/get` is the one link for printed QR codes: `js/get.js` sends phones to their store once the store links are filled in there.
- `.github/workflows/pages.yml` publishes the site without `README.md`, `tools/`, `.htaccess`, `_headers` and `_redirects`. It needs Settings > Pages > Source set to "GitHub Actions".
