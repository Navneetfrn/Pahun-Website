# Partner sign-up, legal pages and account deletion. Run through tools/build.py (shares its
# header, footer and page()). Legal text is a careful draft: the owner (and ideally a lawyer)
# must confirm it before launch.

# ---------------- PARTNERS ----------------
pt = '''
<section class="wrap hero" style="align-items:start">
  <div>
    <p class="tag">PARTNER WITH PAHUN</p>
    <h1 style="margin-top:14px">Grow with India's artisans.</h1>
    <p class="lede">Deliver orders, bring artisans and patrons to Pahun as an agent, advertise to people who love handmade, or stock artisans' work in your shop.</p>
    <div class="g2" style="margin-top:30px;max-width:560px">
      <div><h2 class="h3">How it works</h2><p class="mut">Send the form. Our team checks every application, calls you, and may ask for papers. Nobody is approved automatically.</p></div>
      <div><h2 class="h3">Artisans</h2><p class="mut">Artisans join from the <a href="join.html#artisan">artisan form</a> or the app, so we can plan a verification visit.</p></div>
    </div>
  </div>
  <div class="wl" data-role="partner"><div class="formview">
  <h2>Apply as a partner</h2><p class="sub">It takes two minutes.</p>
  <form class="fX" data-role="partner" novalidate>
    <label class="fld">I want to<select name="type" required>
      <option value="delivery">Deliver orders (delivery partner)</option>
      <option value="agent">Bring artisans and patrons (agent)</option>
      <option value="advertiser">Advertise on Pahun</option>
      <option value="retailer">Stock artisans' work in my shop</option>
      <option value="collective">Join as a craft collective or NGO</option>
    </select></label>
    <label class="fld">Your name<input name="name" autocomplete="name" required maxlength="100"></label>
    <label class="fld">Organisation <small>Optional</small><input name="org" autocomplete="organization" maxlength="120"></label>
    <div class="fld">Phone (WhatsApp)<div class="ph"><input name="cc" value="+91" aria-label="Country code" inputmode="tel"><input name="phone" type="tel" autocomplete="tel-national" inputmode="numeric" required aria-label="Phone number"></div></div>
    <label class="fld">Email <small>Optional</small><input name="email" type="email" autocomplete="email" maxlength="120"></label>
    <div class="row">
      <label class="fld">City<input name="city" autocomplete="address-level2" required maxlength="80"></label>
      <label class="fld">State<input name="state" autocomplete="address-level1" required maxlength="60"></label>
    </div>
    <label class="fld">Tell us about you <small>Optional</small><textarea name="about" rows="3" maxlength="2000" placeholder="Areas you cover, vehicles, audience, shop size…"></textarea></label>
    <label class="ok"><input type="checkbox" name="consent" required> <span>Pahun may call or WhatsApp me about this application. I have read the <a href="privacy.html">privacy notice</a>.</span></label>
    <div class="human"></div>
    <button class="go" type="submit">Send application</button>
    <p class="err" role="alert"></p>
  </form></div>
  <div class="done" hidden><h2>Thank you</h2><p>We have your application. Our team will call or WhatsApp you within a few working days.</p><button class="btn ghost again" type="button">Send another</button></div>
  </div>
</section>
'''
page('partners.html', 'Partner with Pahun',
     "Partner with Pahun as a craft collective, mela organiser, courier, agent or shop, and help India's artisans reach patrons.",
     'A partner application page for Pahun: delivery partners, agents, advertisers, shops and collectives fill in a short form that the Pahun team reviews. Like a B2B partner sign-up page.',
     pt)

# ---------------- LEGAL ----------------
def legal(fn, title, desc, body):
    page(fn, title + ' | Pahun', desc, 'A plain-English legal page of the Pahun website: ' + desc,
         f'<section class="wrap legal" style="max-width:760px;padding:48px 20px"><p class="tag">LAST UPDATED 11 DECEMBER 2026</p><h1>{title}</h1>{body}</section>')

legal('privacy.html', 'Privacy notice', 'What Pahun collects, why, where it is kept, for how long, and your rights under India\'s data protection law.', '''
<p>Pahun (“we”) is run by Techshy Private Limited, 102, Avanti, IIT Delhi, Hauz Khas, New Delhi 110016, India, which runs the Pahun app and pahun.in. This notice explains what personal data we collect and what we do with it, under India's Digital Personal Data Protection Act, 2023. Questions or requests: <a href="mailto:privacy@pahun.in">privacy@pahun.in</a>.</p>
<h2>What we collect</h2>
<ul>
<li><b>Account</b>: your phone number (to sign in with a one-time code), your name, city and state, the role you chose (patron or artisan) and your language.</li>
<li><b>Artisans</b>: the page you publish (story, craft, village, photos, prices), the work you upload, and, once approved, your payout account and pickup address. Papers you send with an application (ID or registration) are kept privately for checking.</li>
<li><b>Partners</b> (delivery, agents, advertisers, shops, collectives): what you send in the application form and any papers.</li>
<li><b>Orders</b>: what you bought, the amount, the delivery address and phone for the courier, payment and tracking references. We never see or store your card or UPI details; Razorpay handles them.</li>
<li><b>Activity</b>: who you follow, requests you send to artisans, the days you opened the app, and your notification choices.</li>
<li><b>Phone</b>: a notification token if you allow notifications, and error reports when the app fails (with emails and phone numbers removed).</li>
<li><b>Website forms</b>: what you type into the waitlist, contact or partner forms.</li>
</ul>
<h2>Why we use it</h2>
<p>To run your account and show your page, to take payments and hold them until delivery, to ship orders, to send the notifications you allowed, to check partners and artisans before approving them, to prevent abuse (for example daily limits on codes and forms), to fix errors, and to meet tax and legal duties. We do not sell personal data and we do not show third-party ads based on it.</p>
<h2>Where it is kept</h2>
<p>On servers in India (Supabase, Mumbai region). Your phone also keeps a copy of your own lists so the app works offline; it is removed when you sign out or delete the app. Sign-in details on the phone are kept in the phone's secure storage.</p>
<h2>Who we share it with</h2>
<ul>
<li>Razorpay (payments and payouts), Shiprocket and its couriers (delivery: name, address and phone only), MSG91 (sign-in codes), Apple, Google and Expo (delivering notifications), Resend (emails from us), Cloudflare (“I'm not a robot” checks on the website).</li>
<li>Our team uses an AI service (Anthropic) to help tidy and translate artisans' uploads before staff publish them; phone numbers and links are removed and a person always checks.</li>
<li>Artisans see the name and delivery city of a paid order; couriers see the delivery address. Nobody sees your phone number except the courier for delivery.</li>
<li>Authorities, when the law requires it.</li>
</ul>
<h2>How long we keep it</h2>
<ul>
<li>Account data: while you have an account. When you delete it, it is removed within 30 days.</li>
<li>Orders and payment records: 8 years, as Indian tax law requires, with your name and phone removed after you delete your account.</li>
<li>App error reports: 90 days. Server logs: up to 365 days. Notification history: 30 days. Partner applications that are not approved: 2 years.</li>
</ul>
<h2>Your rights</h2>
<p>In the app, <b>Profile → Help &amp; account → Your data</b> lets you download everything we keep about you, correct it, name a nominee, withdraw consent, ask us to erase data or make a complaint, and see the answers. You can also switch off notifications, and delete your account from the app (Settings → Delete account) or from <a href="delete-account.html">this page</a>. You can also ask us for a summary of your data or raise a grievance with our Grievance Officer, Navneet Kumar (Techshy Private Limited, 102, Avanti, IIT Delhi, Hauz Khas, New Delhi 110016), at <a href="mailto:privacy@pahun.in">privacy@pahun.in</a>; we acknowledge within 24 hours and reply within 30 days. If you are not satisfied you may complain to the Data Protection Board of India.</p>
<h2>Children</h2>
<p>Pahun is for people aged 18 and over. We do not knowingly collect data from children.</p>
<h2>Security and breaches</h2>
<p>Data is encrypted in transit, each person's records are locked to them in the database, staff need a password and a second sign-in step, and every staff action is logged. If a breach affects you, we will tell you and the Data Protection Board as the law requires.</p>
''')

legal('terms.html', 'Terms of use', "The terms of use for the Pahun app and pahun.in: accounts, orders, held payments, artisans' pages and your rights.", '''
<p>By using Pahun you agree to these terms. If you do not agree, please do not use the app or the website.</p>
<h2>Who can use Pahun</h2><p>You must be 18 or older and give true details. One person, one account. Artisans and partners are checked by our team before they can sell or work with us.</p>
<h2>Buying</h2><p>Prices are set by artisans and shown in rupees (other currencies are estimates). When you pay, Pahun holds the money and releases the artisan's share when you confirm delivery, or 7 days after the courier marks it delivered. Pahun keeps a platform fee from each sale, shown at checkout. Handmade pieces vary a little from their photos; that is not a defect.</p>
<h2>Selling (artisans)</h2><p>You must own or have made what you list, describe it honestly, ship within the time shown, and pack it well. Pahun may edit uploads for clarity (with your story kept) and may decline or remove listings. Payouts go to the account you gave after your verification.</p>
<h2>Not allowed</h2><p>Fake or copied work, wrong GI claims, abuse or harassment, sharing contact details to avoid Pahun's protection, automated access or scraping, and anything illegal. We have zero tolerance for objectionable content (nudity, hate, threats, harassment or abuse) and for people who post it. Anyone can report a post, note or person, or block them, from inside the app; we review reports within 24 hours, remove the content and remove the person who posted it.</p>
<h2>Liability</h2><p>Pahun connects patrons and artisans and holds payments. To the extent the law allows, we are not liable for indirect losses, and our liability for an order is limited to the amount paid for it.</p>
<h2>Changes and law</h2><p>We may update these terms and will tell you in the app before big changes take effect. Indian law applies; courts in India have jurisdiction. Contact: <a href="mailto:hello@pahun.in">hello@pahun.in</a>.</p>
''')

legal('refunds.html', 'Refunds and cancellations', 'Pahun refund and cancellation rules: when you can cancel, how held payments are refunded, and how long it takes.', '''
<p>Your payment is held by Pahun until you confirm delivery, so you are protected if something goes wrong.</p>
<h2>Cancelling</h2><p>You can cancel an order for a full refund until the artisan marks it packed. Made-to-order and personalised pieces can be cancelled only before the artisan starts work.</p>
<h2>Damaged, wrong or not delivered</h2><p>Tell us within 48 hours of delivery with photos, from the order page or at <a href="mailto:hello@pahun.in">hello@pahun.in</a>. We hold the payment while we check, and refund in full, replace, or arrange a return at our cost.</p>
<h2>Change of mind</h2><p>Handmade pieces are usually not returnable for a change of mind. Where an artisan offers returns, it says so on the piece.</p>
<h2>How refunds are paid</h2><p>To the same card, UPI or bank account, within 5–7 working days of approval (banks may take longer for international cards).</p>
''')

legal('delete-account.html', 'Delete your Pahun account', 'How to delete your Pahun account from the app or by email, what is removed, and the little we must keep by law.', '''
<h2>From the app (fastest)</h2>
<ol><li>Open Pahun and sign in.</li><li>Go to Profile → Help &amp; account → <b>Delete account</b>.</li><li>Confirm. If you signed in more than 10 minutes ago, the app asks you to sign in again first.</li></ol>
<p>Your profile, artisan page, uploads, follows, requests and notification tokens are deleted straight away. Order and payment records are kept for 8 years because tax law requires it, with your name and phone removed.</p>
<h2>Without the app</h2>
<p>Send the request below from the phone number or email on your account. We will confirm it is you and delete the account within 30 days.</p>
<div class="wl" data-role="delete"><div class="formview">
<form class="fD" data-role="delete" novalidate>
  <label class="fld">Your name<input name="name" autocomplete="name" required maxlength="100"></label>
  <label class="fld">Phone on your account<input name="phone" type="tel" autocomplete="tel" maxlength="20"></label>
  <label class="fld">or email<input name="email" type="email" autocomplete="email" maxlength="120"></label>
  <div class="human"></div>
  <button class="go" type="submit">Ask to delete my account</button>
  <p class="err" role="alert"></p>
</form></div>
<div class="done" hidden><h2>Request received</h2><p>We will contact you to confirm, then delete your account within 30 days.</p><button class="btn ghost again" type="button">Back</button></div></div>
''')

# ---------------- SAFETY ----------------
page('safety.html', 'Stay safe from scams | Pahun',
     'Pahun will never ask for your OTP, PIN or bank details. How to spot fake Pahun calls and messages, and how to report them.',
     'A plain safety page of the Pahun website warning about fake calls and messages that pretend to be from Pahun, with a list of what Pahun never asks for and how to report a scam.',
     '''<section class="wrap legal" style="max-width:760px;padding:48px 20px"><p class="tag">STAY SAFE</p>
<h1>Pahun will never ask for your OTP</h1>
<p class="lede">Some people pretend to be from Pahun to steal money. Read this before you share anything with a caller.</p>
<h2>Pahun will never</h2>
<ul>
<li>Ask for the one-time code (OTP) we send you. That code is only for you to type into the Pahun app.</li>
<li>Ask for your UPI PIN, card number, CVV, net-banking password or bank details on a call, SMS or WhatsApp.</li>
<li>Ask you to pay a fee to join Pahun, to get approved as an artisan, or to receive a payout.</li>
<li>Ask you to install a screen-sharing or "remote support" app.</li>
<li>Send you money by mistake and ask you to send it back.</li>
</ul>
<h2>If someone calls or messages you</h2>
<ol>
<li>Do not share any code, PIN or password. Hang up.</li>
<li>Open the Pahun app yourself and check there. Real orders, payouts and messages from Pahun always show inside the app.</li>
<li>Payments to artisans are made only to the bank account saved in the app, and only after the patron confirms delivery.</li>
</ol>
<h2>Report a scam</h2>
<p>Write to <a href="mailto:support@pahun.in">support@pahun.in</a> with the phone number or link that contacted you. If you lost money, call the national cyber crime helpline <b>1930</b> straight away, or report it at <a href="https://cybercrime.gov.in" rel="noopener">cybercrime.gov.in</a>.</p>
</section>''')

# ---------------- GET THE APP (/get) ----------------
# One link for printed QR codes and posters. js/get.js sends Android and iPhone visitors to their
# store once the store links are set there; until then everyone sees this page.
page('get.html', 'Get the Pahun app',
     "Get the Pahun app for Android or iPhone, or open it in your browser today. Connect with India's artisans directly.",
     'A short page of the Pahun website that sends phones to the right app store, and shows store badges and an Open in browser button to everyone else. Like a download landing page.',
     '''<section class="wrap getpage" style="max-width:760px;padding:64px 20px;text-align:center">
  <p class="tag">GET THE APP</p>
  <h1 style="margin:14px 0 12px">Get Pahun on your phone</h1>
  <p class="lede" style="margin:0 auto 28px;max-width:34em">Pahun is coming to iPhone and Android. You can use it today in your browser, and install it on your computer or phone from there.</p>
  ''' + GETAPP + '''
  <p class="mut" style="margin-top:26px"><a href="index.html">More about Pahun</a></p>
</section>''', extra='<script src="js/get.js" defer></script>\n')
