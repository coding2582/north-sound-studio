# Builds every page of the North Sound Studio site. Run: python build.py
# Facts live in research/BRIEF.md. The phone number, email and hours below come from the live site (research/current-site).
import html, json, os
OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
NAME, PHONE, TEL, EMAIL = 'North Sound Studio', '(425) 679-9325', 'tel:+14256799325', 'northsoundstudio1@gmail.com'
MAP = 'https://www.google.com/maps/search/?api=1&amp;query=Everett+WA'   # no street address exists, so the third button opens the Everett map
THEME = '#0a1424'
NAV = [('work.html', 'Work'), ('index.html#how', 'Process'), ('index.html#about', 'About'), ('book.html', 'Book a call')]
LD = {"@context": "https://schema.org", "@type": "ProfessionalService", "name": NAME, "telephone": "+14256799325", "email": EMAIL,
      "areaServed": ["Everett, WA", "Marysville, WA", "Mukilteo, WA"], "address": {"@type": "PostalAddress", "addressLocality": "Everett", "addressRegion": "WA"}}
ICON = {'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
        'map': '<path d="M12 22s7-6.3 7-12a7 7 0 0 0-14 0c0 5.7 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>',
        'cal': '<rect x="3" y="4" width="18" height="17" rx="1"/><path d="M3 9h18M8 2v4M16 2v4"/>'}
def I(n): return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">{ICON[n]}</svg>'
MARK = '<svg class="mark" viewBox="0 0 64 30" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M2 12C10 2 18 2 24 9S38 18 46 9 58 4 62 12"/><path d="M2 25h60"/></svg>'
WAVE_RULE = '<svg class="rule" viewBox="0 0 1200 20" preserveAspectRatio="none" aria-hidden="true"><path d="M0 10C50 0 100 0 150 10S250 20 300 10 400 0 450 10 550 20 600 10 700 0 750 10 850 20 900 10 1000 0 1050 10 1150 20 1200 10" fill="none" stroke="currentColor" stroke-width="2" vector-effect="non-scaling-stroke"/></svg>'

def page(f, title, desc, body, bodycls=''):
    nav = ''.join(f'<a href="{u}"{" aria-current=page" if u == f else ""}>{t}</a>' for u, t in NAV)
    bar = f'<a class="b" href="book.html">{I("cal")}Book</a><a class="b" href="{TEL}">{I("phone")}Call</a><a class="b" href="{MAP}">{I("map")}Map</a>'
    open(OUT + f, 'w', encoding='utf8', newline='\n').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}">
<meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="{THEME}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="img/og.jpg">
<link rel="icon" href="img/favicon.png"><link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="stylesheet" href="style.css"><script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{json.dumps(LD)}</script></head>
<body class="p-{f[:-5]} {bodycls}"><a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="logo" href="index.html">{MARK}<span><b>North Sound</b><i>Studio</i></span></a>
<nav class="links" aria-label="Main">{nav}</nav>
<button class="burger" type="button" aria-expanded="false" aria-controls="sheet">Menu</button></header>
<nav class="sheet" id="sheet" aria-label="Pages" hidden>{nav}<a href="{TEL}">Call {PHONE}</a></nav>
<div class="gauge" aria-hidden="true" data-check-skip><span class="gl"></span><span class="gm"><b>0</b> fm</span></div>
<main id="main">{body}</main>
<footer class="foot"><div class="wrap">
<a class="logo" href="index.html">{MARK}<span><b>North Sound</b><i>Studio</i></span></a>
<p class="fl"><a href="{TEL}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a><span>Everett, WA</span></p>
<p class="fl"><a href="work.html">Work</a><a href="book.html">Book a call</a><a href="legal.html">Legal</a></p>
<p class="credit">&copy; 2026 North Sound Studio</p></div></footer>
<nav class="bar" aria-label="Book, call or find the map">{bar}</nav>
<script src="site.js" defer></script></body></html>''')

# ------------------------------------------------------------------ HOME
page('index.html', 'North Sound Studio | Agency quality. Local pricing. Web design in Everett, WA',
 'Custom websites for local businesses around Everett and the North Sound. Agency quality, local pricing. Call (425) 679-9325.', f'''
<section class="hero" id="top">
 <div class="hero-copy wrap">
  <p class="kicker">Web design studio &middot; Everett, Washington <span class="coords">47&deg;58&prime;N 122&deg;12&prime;W</span></p>
  <h1><span>Agency quality.</span> <span>Local pricing.</span></h1>
  <p class="lede">Websites for businesses around Everett and the North Sound, built with the polish a big studio sells, at a price a local business can say yes to.</p>
  <div class="cta"><a class="btn pri" href="book.html">Book a call</a><a class="btn" href="{TEL}">Call or text</a></div>
  <p class="mail">Prefer email? <a href="mailto:{EMAIL}">{EMAIL}</a></p>
 </div>
 <div class="sea" id="sea" aria-hidden="true"><svg id="seaSvg" xmlns="http://www.w3.org/2000/svg"></svg></div>
</section>

<section class="band what" id="services">{WAVE_RULE}
 <div class="wrap">
  <p class="eyebrow">What you get</p>
  <h2>Everything your site needs, handled by one person.</h2>
  <p class="sub">No account managers and no upsells. Straightforward work, from the first call to launch day.</p>
  <ol class="legend">
   <li><svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="17" fill="none" stroke="currentColor" stroke-width="2"/><path d="M24 4v8M24 36v8M4 24h8M36 24h8" stroke="currentColor" stroke-width="2"/><path d="M24 14l5 10-5 10-5-10z" fill="currentColor"/></svg>
    <h3>Design</h3><p>A layout built around your business, not a template pulled off a shelf. Clean and easy to read on any screen.</p></li>
   <li><svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 6v28M16 14h16M8 28c0 9 7 14 16 14s16-5 16-14M8 28l6 2M40 28l-6 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="24" cy="9" r="3" fill="none" stroke="currentColor" stroke-width="2"/></svg>
    <h3>Build</h3><p>Written by hand with nothing bloated underneath, so it loads fast and holds up in search results.</p></li>
   <li><svg viewBox="0 0 48 48" aria-hidden="true"><path d="M17 42l3-30h8l3 30zM18 22h12M18 32h12M20 12l4-6 4 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/><path d="M4 18l9 3M44 18l-9 3M3 26l9 1M45 26l-9 1" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
    <h3>Launch</h3><p>Domain connection, full testing, and a walkthrough so you can make small updates yourself.</p></li>
  </ol>
 </div>
</section>

<section class="compare" id="pricing">
 <div class="wrap">
  <p class="eyebrow">Pricing</p>
  <h2>Agency work, without the agency invoice.</h2>
  <p class="sub">A custom site from a studio around here usually starts in the thousands. Pricing here is sized for a local budget, because small businesses are exactly who this is for.</p>
  <div class="table" role="table" aria-label="Typical agency compared with North Sound Studio">
   <div class="tr th" role="row"><span role="columnheader"></span><span role="columnheader">Typical agency</span><span role="columnheader" class="us">North Sound Studio</span></div>
   <div class="tr" role="row"><span role="rowheader">Who does the work</span><span role="cell" data-l="Typical agency">A team you never meet</span><span role="cell" class="us" data-l="North Sound">One point of contact, start to finish</span></div>
   <div class="tr" role="row"><span role="rowheader">Pricing</span><span role="cell" data-l="Typical agency">Hourly billing and change fees</span><span role="cell" class="us" data-l="North Sound">A written scope and a clear price up front</span></div>
   <div class="tr" role="row"><span role="rowheader">Timeline</span><span role="cell" data-l="Typical agency">6 to 12 weeks</span><span role="cell" class="us" data-l="North Sound">1 to 3 weeks</span></div>
   <div class="tr" role="row"><span role="rowheader">After launch</span><span role="cell" data-l="Typical agency">Extra invoices for every update</span><span role="cell" class="us" data-l="North Sound">A walkthrough, so small edits never leave you waiting</span></div>
  </div>
  <p class="note">Not sure what a project would cost? A quick call gets a straight answer.</p>
 </div>
</section>

<section class="band how" id="how">{WAVE_RULE}
 <div class="wrap">
  <p class="eyebrow">How it works</p>
  <h2>Simple from start to finish.</h2>
  <p class="sub">Most projects take one to three weeks. You are only pulled in when a decision actually matters.</p>
  <ol class="route" id="route">
   <li><span class="stop">01</span><h3>Getting started</h3><p>Describe the business, answer a few quick questions, and get a clear price. No pitch and no proposal deck.</p></li>
   <li><span class="stop">02</span><h3>A layout takes shape</h3><p>One round of rough wireframes. You say what to keep and what to change.</p></li>
   <li><span class="stop">03</span><h3>It gets built</h3><p>Hand-written HTML, CSS, and a little JavaScript. Fast, clean, and built to last.</p></li>
   <li><span class="stop">04</span><h3>Going live</h3><p>Domain, hosting, and a walkthrough so small edits never leave you waiting.</p></li>
  </ol>
 </div>
</section>

<section class="work-teaser" id="work">
 <div class="wrap">
  <p class="eyebrow">Work</p>
  <h2>What a local site can look like.</h2>
  <p class="sub">Concept builds made for local businesses, to show what their site could be. They are samples, not paid client work.</p>
 </div>
 <ul class="strip" aria-label="Concept builds">
  <li><figure><img src="img/work-burgers-640.webp" srcset="img/work-burgers-640.webp 640w, img/work-burgers-1100.webp 1100w" sizes="(min-width:900px) 40vw, 80vw" width="640" height="400" alt="Concept site for a burger shop, with a cartoon mascot holding a burger" loading="lazy"><figcaption><b>Sheet 1</b> Burger shop</figcaption></figure></li>
  <li><figure><img src="img/work-seafood-640.webp" srcset="img/work-seafood-640.webp 640w, img/work-seafood-1100.webp 1100w" sizes="(min-width:900px) 40vw, 80vw" width="640" height="400" alt="Concept site for a seafood restaurant with a statue and oysters" loading="lazy"><figcaption><b>Sheet 2</b> Seafood house</figcaption></figure></li>
  <li><figure><img src="img/work-roaster-640.webp" srcset="img/work-roaster-640.webp 640w, img/work-roaster-1100.webp 1100w" sizes="(min-width:900px) 40vw, 80vw" width="640" height="400" alt="Concept site for a coffee roaster showing a drawn red roaster" loading="lazy"><figcaption><b>Sheet 3</b> Coffee roaster</figcaption></figure></li>
  <li><figure><img src="img/work-mechanic-640.webp" srcset="img/work-mechanic-640.webp 640w, img/work-mechanic-1100.webp 1100w" sizes="(min-width:900px) 40vw, 80vw" width="640" height="400" alt="Concept site for an auto shop with a carved wooden bear on a pegboard" loading="lazy"><figcaption><b>Sheet 4</b> Auto shop</figcaption></figure></li>
 </ul>
 <div class="wrap"><a class="btn" href="work.html">See all concept builds</a></div>
</section>

<section class="band about" id="about">{WAVE_RULE}
 <div class="wrap">
  <div class="cartouche">
   <svg class="rose" id="rose" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="40" fill="none" stroke="currentColor" stroke-width="2.5"/><circle cx="50" cy="50" r="31" fill="none" stroke="currentColor" stroke-width="1" stroke-dasharray="1 4"/><path d="M50 4v10M50 86v10M4 50h10M86 50h10" stroke="currentColor" stroke-width="2.5"/><text x="50" y="-1" font-size="0"></text><g class="needle"><path d="M50 14L58 50H42z" fill="#e0459e"/><path d="M50 86L42 50H58z" fill="currentColor"/></g><circle cx="50" cy="50" r="4" fill="#0a1424" stroke="currentColor" stroke-width="2"/></svg>
   <p class="eyebrow">About</p>
   <h2>One project at a time, done right.</h2>
   <p>North Sound Studio designs and builds websites for small businesses around Everett and the North Sound. Every project gets close, hands-on attention from first sketch to launch.</p>
   <p>The studio is run by a high school student at Everett High, which makes it about as local as it gets. You deal directly with the person who builds your site, never with an agency.</p>
   <p>Staying small and focused keeps overhead low, and that shows up directly in the price: a custom, professionally built site stays within reach for a small local business, without cutting corners on quality.</p>
   <ul class="places" aria-label="Places served"><li>Everett</li><li>Marysville</li><li>Mukilteo</li><li><i>the North Sound</i></li></ul>
   <p class="small">Clients throughout Everett, Marysville, Mukilteo, and the greater North Sound area are welcome to meet in person to talk through a project.</p>
   <dl class="facts"><div><dt>Hand-written</dt><dd>code, 100%</dd></div><div><dt>1 to 3 wk</dt><dd>typical turnaround</dd></div><div><dt>Everett</dt><dd>based</dd></div></dl>
  </div>
 </div>
</section>

<section class="close" id="contact">
 <div class="wrap">
  <h2>Let&rsquo;s talk about your project.</h2>
  <p class="sub">A quick call is the fastest way to get a price. A text or an email works too. Expect a reply within a day.</p>
  <div class="cta"><a class="btn pri" href="book.html">Book a call</a><a class="btn" href="{TEL}">{PHONE}</a><a class="btn" href="mailto:{EMAIL}">Email</a></div>
 </div>
</section>''')

# ------------------------------------------------------------------ WORK
WORK = [('burgers', 'Burger shop', 'a cartoon mascot holding a burger'), ('seafood', 'Seafood house', 'a statue and oysters'), ('roaster', 'Coffee roaster', 'a drawn red roaster'),
        ('coffee', 'Coffee tasting room', 'a tasting table seen from above'), ('mechanic', 'Auto shop', 'a carved wooden bear on a pegboard'), ('diner', 'Diner', 'a tuba blowing out a plate'),
        ('bakery', 'Bakery', 'a big round sign on a block wall'), ('tires', 'Tire shop', 'a tire size finder')]
cards = ''.join(f'<li><figure><img src="img/work-{k}-640.webp" srcset="img/work-{k}-640.webp 640w, img/work-{k}-1100.webp 1100w" sizes="(min-width:900px) 45vw, 92vw" width="640" height="400" alt="Concept site for a {n.lower()}: {a}"{' fetchpriority=high' if i<2 else ' loading=lazy'}><figcaption><b>Sheet {i+1}</b> {n}</figcaption></figure></li>' for i, (k, n, a) in enumerate(WORK))
page('work.html', 'Work | North Sound Studio', 'Concept websites North Sound Studio built for local businesses around Everett, WA.', f'''
<section class="pagehead wrap"><p class="eyebrow">Work</p><h1>Concept builds for local businesses.</h1>
<p class="sub">Each one starts from what the business really has: its sign, its tools, its food. They are samples made to show what a site could be, not paid client work.</p></section>
<ul class="sheets wrap">{cards}</ul>
<section class="close"><div class="wrap"><h2>Want to see what yours could look like?</h2><p class="sub">Tell me about your business. A quick call is the fastest way to a price.</p>
<div class="cta"><a class="btn pri" href="book.html">Book a call</a><a class="btn" href="{TEL}">Call or text</a></div></div></section>''')

# ------------------------------------------------------------------ BOOK
page('book.html', 'Book a call | North Sound Studio', 'Pick a time for a 15 minute call about your website. North Sound Studio, Everett, WA.', f'''
<section class="pagehead wrap" id="book"><p class="eyebrow">Book a call</p><h1>Pick a time that works for you.</h1>
<p class="sub">Fifteen minutes on the phone, no pitch and no pressure. Pick a day and a time and you will get a text or an email to confirm.</p></section>
<section class="wrap book-grid">
 <div class="cal">
  <div class="cal-head"><button type="button" class="cal-nav" id="calPrev" aria-label="Previous month">&larr;</button><span class="cal-month" id="calMonth" aria-live="polite"></span><button type="button" class="cal-nav" id="calNext" aria-label="Next month">&rarr;</button></div>
  <div class="cal-dow" aria-hidden="true"><span>Mon</span><span>Tue</span><span>Wed</span><span>Thu</span><span>Fri</span><span>Sat</span><span>Sun</span></div>
  <div class="cal-grid" id="calGrid" role="group" aria-label="Choose a day"></div>
  <p class="cal-legend" id="calLegend"><b></b> Today. All times shown are Pacific.</p>
 </div>
 <form class="book-form" id="bookForm" action="https://formsubmit.co/{EMAIL}" method="POST">
  <input type="hidden" name="_subject" value="Call request: North Sound Studio"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
  <input type="hidden" name="Requested time" id="bookTime" value=""><input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
  <span class="slot-day" id="slotDay">Choose a day</span>
  <p class="slot-hint" id="slotHint">Weekdays 9 to 6, Saturday mornings. Sundays off.</p>
  <div class="slots" id="slots" role="group" aria-label="Choose a time"></div>
  <label>Name<input type="text" id="bookName" name="name" autocomplete="name" required></label>
  <label>Email<input type="email" id="bookEmail" name="email" autocomplete="email" required></label>
  <label>Phone<input type="tel" id="bookPhone" name="phone" autocomplete="tel" required></label>
  <label>What is it about? (optional)<input type="text" id="bookAbout" name="about" placeholder="New site, redesign, something else"></label>
  <button class="btn pri" type="submit" id="bookSubmitBtn"><span id="bookBtnLabel">Request this time</span></button>
  <p class="form-note" id="bookNote" role="status">You will get a text or an email to confirm.</p>
 </form>
</section>
<section class="band contact" id="message">{WAVE_RULE}<div class="wrap">
 <p class="eyebrow">Contact</p><h2>Would rather not pick a time?</h2>
 <p class="sub">Call, text or write. Expect a callback the same day and an email reply within 24 hours.</p>
 <div class="contact-grid">
  <ul class="how-to"><li><span>Call or text</span><a href="{TEL}">{PHONE}</a></li><li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><span>Where</span>Everett, WA &middot; North Sound</li><li><span>Reply</span>Within 24 hours</li></ul>
  <form class="c-form" id="contactForm" action="https://formsubmit.co/{EMAIL}" method="POST">
   <input type="hidden" name="_subject" value="New project inquiry: North Sound Studio"><input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">
   <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
   <label>Name<input type="text" id="name" name="name" autocomplete="name" required></label>
   <label>Email<input type="email" id="email" name="email" autocomplete="email" required></label>
   <label>Message<textarea id="message-box" name="message" rows="4" required placeholder="A little about your business and what you need"></textarea></label>
   <button class="btn pri" type="submit" id="formSubmitBtn"><span id="formBtnLabel">Send message</span></button>
   <p class="form-note" id="formNote" role="status">No spam and no sales calls.</p>
  </form>
 </div></div></section>''')

# ------------------------------------------------------------------ LEGAL (the user's own text, unchanged)
T = {
 'Terms of Service': [('Scope of work', 'Each project starts with a written scope. Anything outside that scope is a new project.'), ('Payment', 'I charge 50% upfront and 50% on delivery. Both are due before launch. Monthly maintenance plans are billed in advance each month.'), ('Timeline', 'Projects take 1 to 3 weeks from deposit to launch, depending on scope. Delays caused by missing client content extend the timeline.'), ('Revisions', 'Each project includes two rounds of revisions. Extra rounds are billed at $75/hour.'), ('Cancellation', 'You can cancel before design approval. The 50% deposit is non-refundable. After design approval, the full amount is due.'), ('Ownership', 'Once paid in full, you own the final website. I keep the right to display the work in my portfolio.'), ('Liability', 'I am not responsible for losses caused by third-party services (hosting, domains, plugins).'), ('Contact', f'{EMAIL} &middot; {PHONE}')],
 'Privacy Policy': [('What I collect', 'When you use the contact form, I collect your name, email, and message. That&rsquo;s it. No tracking, no analytics cookies, no third-party scripts.'), ('How I use it', 'I use your email to reply to your inquiry. I do not sell, share, or send marketing emails.'), ('Payments', 'Payments are processed by Stripe. I never see or store your card details. Stripe&rsquo;s privacy policy: stripe.com/privacy'), ('Hosting', 'This site is hosted on Vercel. Vercel may collect basic server logs (IP address, browser type) for security and performance.'), ('Your rights', 'Email me to see, change, or delete any data I have about you. I&rsquo;ll respond within 7 days.'), ('Contact', f'{EMAIL} &middot; {PHONE}')],
 'Refund Policy': [('Deposits', 'The 50% project deposit is non-refundable once work starts.'), ('Before design approval', 'If you cancel before approving the first design round, you owe only the deposit. No further charges.'), ('After design approval', 'Once you approve the design, the full project amount is due even if you cancel.'), ('Monthly maintenance', 'You can cancel anytime. No refunds for the current month. Cancellation takes effect at the end of the billing cycle.'), ('Disputes', f'Email me first at {EMAIL}. I respond within 24 hours and want to make things right before any chargeback.')]}
secs = ''.join(f'<section class="doc" id="{h.split()[0].lower()}"><h2>{h}</h2><p class="upd">Last updated June 2026</p>' + ''.join(f'<h3>{a}</h3><p>{b}</p>' for a, b in v) + '</section>' for h, v in T.items())
page('legal.html', 'Legal | North Sound Studio', 'Terms of Service, Privacy Policy, and Refund Policy for North Sound Studio.', f'''
<section class="pagehead wrap"><p class="eyebrow">Legal</p><h1>Legal documents.</h1><p class="sub">Last updated June 2026 &middot; Everett, WA</p>
<p class="jump"><a href="#terms">Terms of Service</a><a href="#privacy">Privacy Policy</a><a href="#refund">Refund Policy</a></p></section>
<div class="wrap docs">{secs}</div>''')

# ------------------------------------------------------------------ 404
page('404.html', 'Off the chart | North Sound Studio', 'That page is not on the chart.', f'''
<section class="pagehead wrap lost"><p class="eyebrow">Sounding: no bottom found</p><h1>That page is off the chart.</h1>
<p class="sub">The link may be old, or the page may have moved. The harbor is this way.</p>
<div class="cta"><a class="btn pri" href="index.html">Back to the harbor</a><a class="btn" href="book.html">Book a call</a></div></section>''')
print('built')
