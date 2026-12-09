#!/usr/bin/env python3
"""Generates the static HTML pages for the Chada Tech site.
Run from the repo root:  python3 tools/build.py  [--url https://your-domain]
You only need this if you change shared layout (header/footer/head). Day-to-day values live in assets/js/config.js.
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_URL = "https://chadatech.com"
if "--url" in sys.argv:
    SITE_URL = sys.argv[sys.argv.index("--url") + 1].rstrip("/")
VER = "6"

OG_TITLE = "Chada Tech: start with what you need, grow into AI"
OG_DESC = "AI for people new to AI. We solve your most urgent need with AI first, then grow your skills step by step. Free class to start."

def head(title, desc, path, R, noindex=False, og_title=None, og_desc=None):
    url = SITE_URL + "/" + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{'<meta name="robots" content="noindex,nofollow">' if noindex else ''}
<meta name="theme-color" content="#042D6A">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Chada Tech">
<meta property="og:title" content="{og_title or OG_TITLE}">
<meta property="og:description" content="{og_desc or OG_DESC}">
<meta property="og:image" content="{SITE_URL}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{R}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{R}icon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="{R}icon-16.png">
<link rel="apple-touch-icon" href="{R}icon-180.png">
<link rel="manifest" href="{R}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{R}assets/css/style.css?v={VER}">
</head>
"""

MENU_SVG = '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'

def header(R):
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="{R or './'}" aria-label="Chada Tech home"><img src="{R}assets/img/chada-tech-logo-horizontal-navy.svg" alt="Chada Tech" width="145" height="40"></a>
    <nav class="nav" aria-label="Main">
      <a href="{R}about/">Our approach</a>
      <a href="{R}audit/">Free AI audit</a>
      <a href="{R}inner-circle/">Classes</a>
      <a href="{R}store/">Ebooks</a>
      <a href="{R}free-class/">Free class</a>
      <a href="{R}account/" data-account-link>Sign in</a>
      <a class="btn btn-sm" href="{R}free-class/">Start free</a>
    </nav>
    <button class="menu-btn" aria-label="Open menu" aria-expanded="false">{MENU_SVG}</button>
  </div>
  <div class="mobile-nav">
    <a href="{R}about/">Our approach</a>
    <a href="{R}audit/">Free AI audit for your business</a>
    <a href="{R}inner-circle/">Classes (Inner Circle)</a>
    <a href="{R}store/">Ebooks</a>
    <a href="{R}free-class/">Free class</a>
    <a href="{R or './'}#faq">FAQ</a>
    <a href="{R}account/" data-account-link>Sign in</a>
    <a class="btn" href="{R}free-class/">Start with a free class</a>
  </div>
</header>
"""

def footer(R, bar=True, extra_js=""):
    sticky = f"""<div class="sticky-bar"><a class="btn" href="{R}free-class/">Start with a free AI class</a></div>""" if bar else ""
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="fgrid">
      <div>
        <img class="flogo" src="{R}assets/img/chada-tech-logo-horizontal-white.svg" alt="Chada Tech" width="145" height="40">
        <p>AI for people new to AI. We start with what you need today, tailor an AI solution to it, then grow your AI knowledge step by step.</p>
        <div class="footer-cta"><a class="btn btn-sm btn-white" href="#" data-c-href="whatsappCommunityLink" target="_blank" rel="noopener">Follow our WhatsApp channel</a></div>
      </div>
      <div>
        <h4>Learn AI</h4>
        <ul>
          <li><a href="{R}about/">Our approach</a></li>
          <li><a href="{R}audit/">Free AI audit</a></li>
          <li><a href="{R}free-class/">Free class</a></li>
          <li><a href="{R}store/">Ebooks</a></li>
          <li><a href="{R}account/">My library</a></li>
          <li><a href="{R}inner-circle/">Classes</a></li>
        </ul>
      </div>
      <div data-follow>
        <h4>Follow</h4>
        <ul>
          <li><a href="#" data-c-href="socials.instagram" target="_blank" rel="noopener">Instagram</a></li>
          <li><a href="#" data-c-href="socials.tiktok" target="_blank" rel="noopener">TikTok</a></li>
          <li><a href="#" data-c-href="socials.facebook" target="_blank" rel="noopener">Facebook</a></li>
          <li><a href="#" data-c-href="socials.x" target="_blank" rel="noopener">X</a></li>
          <li><a href="#" data-c-href="whatsappCommunityLink" target="_blank" rel="noopener">WhatsApp channel</a></li>
        </ul>
      </div>
    </div>
    <div class="copy">© <span data-year>2026</span> Chada Tech · <a href="{R}privacy/">Privacy notice</a> · <a href="{R}refund/">Refund policy</a></div>
  </div>
</footer>
{sticky}
<script src="{R}assets/js/config.js?v={VER}"></script>
<script src="{R}assets/js/app.js?v={VER}"></script>
<script src="{R}assets/js/auth.js?v={VER}"></script>
{extra_js}
</body>
</html>
"""

def consent(R, prefix=""):
    return f"""<label class="check"><input type="checkbox" name="consent_privacy" required> <span>I agree to Chada Tech using my details to register me and contact me about this, as explained in the <a href="{R}privacy/" target="_blank">Privacy notice</a>.</span></label>
<label class="check"><input type="checkbox" name="consent_updates"> <span>Send me free AI tips and class updates on WhatsApp. I can stop any time by replying STOP.</span></label>"""

HONEYPOT = '<div class="hp" aria-hidden="true"><label>Company<input type="text" name="company" tabindex="-1" autocomplete="off"></label></div>'

from home_v5 import need_options
NEED_FIELD = '<div class="field"><label for="need">What do you need help with most right now?</label><select id="need" name="need" required>' + need_options() + '</select><div class="hint">We start with this, then build your wider AI skills.</div><div class="err-msg">Choose the one that fits you best.</div></div>'

PHONE_FIELD = """<div class="field"><label for="whatsapp">WhatsApp number</label>
<input id="whatsapp" name="whatsapp" type="tel" inputmode="tel" autocomplete="tel" placeholder="0801 234 5678" required>
<div class="err-msg">Enter a Nigerian WhatsApp number, e.g. 0801 234 5678 or +234 801 234 5678.</div></div>"""

def page(path, html):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)

CHECK_SVG = '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'

# ------------------------------------------------------------------ HOME
def home():
    R = ""
    faq = [
        ("Is this legit?", "Yes. See the full curriculum, the tutor and the prices before you pay. You pay only through our official Paystack link, never into a personal account."),
        ("What do I need?", "A phone and data. A laptop is optional."),
        ("How do classes work?", "Live on Google Meet every Saturday. We share our screen and show every step. You get the recording and a short task after each class."),
        ("What if I miss a class?", "Watch the recording and ask questions in the members' group."),
        ("I'm new to AI. Is that okay?", "Yes. We start from zero."),
        ("How do I pay?", "Through Paystack: card, bank transfer or USSD."),
        ("Can I get a refund?", 'Yes, within <span data-c="refundDays">7</span> days of your first class. See the <a href="refund/">refund policy</a>.'),
        ("How long is membership?", "3 months per payment."),
    ]
    faq_html = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    return head("Chada Tech: learn to use AI on your phone", "Live online classes that show you how to use AI on your phone to reply faster, sell more and get paid. Free class Saturday 28 November.", "", R) + '<body class="has-bar" data-page="home">\n' + header(R) + f"""
<main id="main">
<section class="hero bg-navy">
  <img class="wm" src="assets/img/chada-tech-icon-white.svg" alt="" aria-hidden="true">
  <div class="wrap hero-grid">
    <div>
      <span class="label">Chada Tech Community</span>
      <h1>Use AI on your phone to <span class="hl">reply faster</span>, sell more and get paid.</h1>
      <p class="sub">Live online classes that show you exactly how, step by step, with free tools you already have.</p>
      <div class="btns">
        <a class="btn" href="free-class/">Join the free class, <span data-c="freeClass.shortLabel">Sat 28 Nov</span></a>
        <a class="btn btn-ghost" href="inner-circle/">See the Inner Circle</a>
      </div>
    </div>
    <div class="phone" aria-label="A WhatsApp chat where a customer asks how much and gets an instant reply">
      <div class="screen">
        <div class="bar"><span class="av"><img src="assets/img/chada-tech-icon-navy.svg" alt="" width="22" height="22"></span><span>Ada's Fabrics<small>online</small></span></div>
        <div class="chat">
          <span class="chip">TODAY</span>
          <div class="msg in">Good evening. How much?<span class="t">7:42 pm</span></div>
          <div class="msg out">Hi! Thanks for asking 😊 Our Ankara 2-piece sets cost ₦18,000 to ₦35,000. Which one caught your eye? Send me a screenshot and I'll confirm the exact price.<span class="t">7:42 pm</span></div>
          <div class="msg in">This green one 👇 Do you deliver to Abuja?<span class="t">7:43 pm</span></div>
          <div class="msg out">Yes, we do! 🚚 2 to 4 days, from ₦4,500. Where should we send yours?<span class="t">7:43 pm</span></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="label">Problems we fix</span>
    <h2>Small daily jobs, done in seconds.</h2>
    <div class="grid grid-4 compact mt2">
      <div class="card"><div class="icon-dot"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.8 7L4 20l1.1-4.6A8 8 0 1 1 21 12z"/><path d="M12 8v4l2.5 1.5"/></svg></div><h3>Reply ‘How much?’ in 10 seconds</h3><p>Ready replies for the questions customers ask every day.</p></div>
      <div class="card"><div class="icon-dot"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="6" width="18" height="14" rx="3"/><circle cx="12" cy="13" r="3.5"/><path d="M8 6l1.5-2h5L16 6"/></svg></div><h3>Turn a phone photo into a sale flyer</h3><p>Clean product photos and flyers, made on your phone.</p></div>
      <div class="card"><div class="icon-dot"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 19V5l10 14V5"/><path d="M4 10h16M4 14h16"/></svg></div><h3>Know your profit on every sale</h3><p>Simple pricing that covers your costs and pays you.</p></div>
      <div class="card"><div class="icon-dot"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/></svg></div><h3>Keep simple records without a notebook</h3><p>Track sales and orders with AI, in minutes a day.</p></div>
    </div>
  </div>
</section>

<section class="section bg-grey">
  <div class="wrap">
    <span class="label">Ebook store</span>
    <h2>Practical AI ebooks for Nigerian businesses and careers</h2>
    <p class="lead">30 step-by-step guides with copy-paste prompts, real naira examples and templates. Start with a free one.</p>
    <div class="books mt2" id="home-books"></div>
    <div class="btns"><button class="btn" type="button" data-open-signup>Get the free ebook</button><a class="btn btn-ghost" href="store/">Browse all 30 ebooks</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="label">How it works</span>
    <h2>Start free. Learn live. Use it the same day.</h2>
    <div class="steps mt2">
      <div class="card"><h3>Join the free community and class</h3><p>Come to the free live class and join our WhatsApp community.</p></div>
      <div class="card"><h3>Join the Inner Circle</h3><p>A live class every Saturday, one useful AI skill at a time.</p></div>
      <div class="card"><h3>Use it the same day</h3><p>Every class ends with a short task, so the setup works on your own phone.</p></div>
    </div>
  </div>
</section>

<section class="section bg-navy" id="tracks">
  <div class="wrap">
    <span class="label">The Inner Circle</span>
    <h2>One useful AI skill every Saturday, live.</h2>
    <p class="lead">Founding cohort starts <span data-c="cohortStartLabel">Saturday 5 December 2026</span>.</p>
    <span class="places hidden" data-places></span>
    {TRACKS_HTML(R)}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="label">Curriculum</span>
    <h2>The 4-week starter course</h2>
    <p class="lead">Business track. Every class ends with the setup working on your own phone.</p>
    {CURRICULUM_HTML}
  </div>
</section>

<section class="section bg-grey">
  <div class="wrap">
    <div class="grid grid-2" style="align-items:center">
      <div>
        <span class="label">Your tutor</span>
        <h2>Joseph Okeoma</h2>
        <p><strong>Chada Tech Tutor.</strong> Joseph has spent 4 years training people in tech. He teaches by live screen share, so you see every tap and every step.</p>
        <a class="btn btn-ghost" href="#" data-c-href="tutorLinkedIn" target="_blank" rel="noopener">See Joseph on LinkedIn</a>
      </div>
      <div class="card center" style="padding:48px 28px">
        <img src="assets/img/chada-tech-icon-navy.svg" alt="" width="96" height="96" style="margin:0 auto 16px;width:96px" loading="lazy">
        <p class="mb0"><strong>Live on Google Meet</strong><br>Every Saturday · recordings included</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <span class="label">Why trust us</span>
    <h2>Everything out in the open.</h2>
    <div class="grid grid-3 mt2">
      <div class="card"><h3>Published curriculum</h3><p>See every class before you pay.</p></div>
      <div class="card"><h3>Clear prices</h3><p>One price per track, every 3 months. No hidden fees.</p></div>
      <div class="card"><h3>Pay only through our Paystack link</h3><p>Never into a personal account.</p></div>
      <div class="card"><h3><span data-c="refundDays">7</span>-day refund</h3><p>Full refund within <span data-c="refundDays">7</span> days of your first class.</p></div>
      <div class="card"><h3>Free class first</h3><p>Try a live class before you decide.</p></div>
      <div class="card"><h3>Recordings of every class</h3><p>Missed a Saturday? Watch it later.</p></div>
    </div>
  </div>
</section>

<section class="section bg-grey hidden" id="testimonials">
  <div class="wrap">
    <span class="label">Member results</span>
    <h2>What members say</h2>
    <div class="grid grid-3 mt2" id="testimonial-list"></div>
  </div>
</section>

<section class="section bg-grey" id="faq">
  <div class="wrap narrow">
    <span class="label">FAQ</span>
    <h2>Questions people ask</h2>
    {faq_html}
  </div>
</section>

<section class="section bg-navy center">
  <div class="wrap narrow">
    <h2>Start free this Saturday.</h2>
    <p class="lead"><span data-c="freeClass.dateLabel">Saturday 28 November 2026</span> · <span data-c="freeClass.timeLabel"></span> · Google Meet</p>
    <a class="btn" href="free-class/">Join the free class</a>
  </div>
</section>
</main>
""" + footer(R, extra_js=f'<script src="assets/js/pages.js?v={VER}"></script><script src="assets/js/catalogue.js?v={VER}"></script><script src="assets/js/store.js?v={VER}"></script>')

def TRACKS_HTML(R):
    return f"""<div class="grid grid-3 mt2">
      <div class="track">
        <span class="badge" data-track-badge="business">Open</span>
        <h3>Business path</h3>
        <p class="for">You sell, run a business or are starting one. Learn to sell, market and run things faster with AI.</p>
        <p class="price" data-price="business">₦50,000</p>
        <p class="per">per 3 months · <span data-month="business"></span></p>
        <ul><li>Your most urgent business need solved with AI in week 1</li><li>A 50-minute live class every Saturday</li><li>Recording, handout and a practical task</li><li>Every Chada Tech ebook free (30 titles)</li><li>Founding members keep this price at renewal</li></ul>
        <a class="btn" data-track-btn="business" href="{R}join/?track=business">Join the Business path</a>
      </div>
      <div class="track">
        <span class="badge" data-track-badge="professional">Waitlist</span>
        <h3>Professional path</h3>
        <p class="for">You work, or you're between jobs. Use AI to do your job better and stand out.</p>
        <p class="price" data-price="professional">₦20,000</p>
        <p class="per">per 3 months · <span data-month="professional"></span></p>
        <ul><li>Live Saturday classes for work</li><li>Recordings and practical tasks</li><li>Monthly AI update</li></ul>
        <a class="btn btn-ghost" data-track-btn="professional" href="{R}join/?track=professional">Join the waitlist</a>
      </div>
      <div class="track">
        <span class="badge" data-track-badge="student">Waitlist</span>
        <h3>Student path</h3>
        <p class="for">You're a student (proof needed). Study smarter and build skills employers want.</p>
        <p class="price" data-price="student">₦10,000</p>
        <p class="per">per 3 months · <span data-month="student"></span></p>
        <ul><li>Live Saturday classes for study and side income skills</li><li>Recordings and practical tasks</li><li>Monthly AI update</li></ul>
        <a class="btn btn-ghost" data-track-btn="student" href="{R}join/?track=student">Join the waitlist</a>
      </div>
    </div>"""

CURRICULUM_HTML = """<div class="table-wrap mt2"><table class="curr">
<thead><tr><th>Class</th><th>Date</th><th>Topic</th><th>You leave with</th></tr></thead>
<tbody>
<tr><td>Class 1</td><td data-l="Date">Sat 5 Dec 2026</td><td data-l="Topic"><strong>Put your WhatsApp on autopilot</strong></td><td data-l="You leave with">Quick replies, greeting and away messages, catalogue and a short link with a ready first message</td></tr>
<tr><td>Class 2</td><td data-l="Date">Sat 12 Dec</td><td data-l="Topic"><strong>Turn posts and comments into orders</strong></td><td data-l="You leave with">Captions that sell, a week of posts scheduled in Meta Business Suite, and a plan to move comments into DMs</td></tr>
<tr><td>Class 3</td><td data-l="Date">Sat 19 Dec</td><td data-l="Topic"><strong>Get paid and track orders</strong></td><td data-l="You leave with">A Paystack payment link or free storefront, a payment message and a simple sales record done with AI</td></tr>
<tr><td>Class 4</td><td data-l="Date">Sat 9 Jan 2027</td><td data-l="Topic"><strong>Product photos, flyers and pricing for profit</strong></td><td data-l="You leave with">Clean product photos, 3 flyers, and a lowest-price check for your top products</td></tr>
</tbody></table></div>
<p class="small mt2">No classes on Sat 26 Dec and Sat 2 Jan (holidays). After Week 4, a new practical topic every Saturday.</p>"""

# ------------------------------------------------------------------ FREE CLASS
def free_class():
    R = "../"
    return head("Free live AI class | Chada Tech", "Free live AI class for people new to AI: tell us your need and see it solved with AI, live on Google Meet. Follow on your phone.", "free-class/", R, og_title="Free live AI class | Chada Tech", og_desc="45 minutes, live on Google Meet. Learn 3 AI skills you can use the same day.") + '<body data-page="free-class">\n' + header(R) + f"""
<main id="main">
<section class="phero dark">
  <div class="mesh"></div><div class="gridlines"></div>
  <div class="wrap">
    <div class="grid grid-2" style="align-items:start;gap:40px">
      <div>
        <span class="pill-tag"><span class="dot"></span>Free · Live · 45 minutes</span>
        <h1 style="font-size:clamp(2rem,7vw,3.2rem)">Tell us your need. See it solved with AI, live.</h1>
        <p class="sub">Your first class is free. Tell us what you need help with when you register, and we\'ll build the class around real needs like yours. Live on Google Meet, and you follow along on your phone.</p>
        <div class="next-chip"><span class="ic" style="width:34px;height:34px;border-radius:10px;display:grid;place-items:center;background:#EAF1FC">&#128197;</span><span><small>Next free class</small><span data-fc-date>Date coming soon</span></span></div>
        <div class="mini mt2" style="grid-template-columns:1fr">
          <div><span><b>You'll leave with</b>An AI solution for a real need, the skill behind it, and answers to your own questions.</span></div>
          <div><span><b>Bring</b>Your phone, data and the problem you want solved. No AI experience needed.</span></div>
        </div>
      </div>
      <form class="form-card" id="class-form" novalidate style="color:var(--ink)">
        <h2 style="font-size:1.5rem">Save your free seat</h2>
        <p class="small mt0" data-fc-note>We'll send the date, time and link to your WhatsApp.</p>
        <div class="form-alert" role="alert"></div>
        <div class="field"><label for="full_name">Full name</label><input id="full_name" name="full_name" type="text" autocomplete="name" maxlength="80" required><div class="err-msg">Please enter your name.</div></div>
        {PHONE_FIELD}
        {NEED_FIELD}
        <div class="field"><label for="what_they_do">What do you sell or do?</label><input id="what_they_do" name="what_they_do" type="text" maxlength="120" placeholder="e.g. fashion, food, skincare, I work in HR, I'm a student" required><div class="err-msg">Tell us what you sell or do.</div></div>
        <div class="field"><label for="email">Email <span class="opt">(optional, for the recording link)</span></label><input id="email" name="email" type="email" autocomplete="email" maxlength="120"><div class="err-msg">That email doesn't look right.</div></div>
        <div class="field"><label for="heard_from">How did you hear about us? <span class="opt">(optional)</span></label>
          <select id="heard_from" name="heard_from"><option value="">Choose one</option><option>Instagram</option><option>TikTok</option><option>WhatsApp status</option><option>WhatsApp channel</option><option>Facebook</option><option>A friend</option><option>Other</option></select></div>
        {consent(R)}
        {HONEYPOT}
        <button class="btn btn-block mt2" type="submit">Save my free seat</button>
        <p class="small mt2 mb0">Free. No payment, no account needed.</p>
      </form>
    </div>
  </div>
</section>
<section class="section tight">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">In 45 minutes</span><h2>How the free class works</h2></div>
    <div class="weeks">
      <div class="week"><span class="wk">Part 1</span><h3>Your needs</h3><p>We take the needs people shared when they registered, and pick the most common ones.</p></div>
      <div class="week"><span class="wk">Part 2</span><h3>Solved live</h3><p>We set up an AI solution for those needs on screen, step by step, on a phone.</p></div>
      <div class="week"><span class="wk">Part 3</span><h3>The skill behind it</h3><p>The prompt and the idea behind the solution, so you can use it for other problems.</p></div>
      <div class="week"><span class="wk">Part 4</span><h3>Your questions</h3><p>Bring your own situation. We'll answer live.</p></div>
    </div>
  </div>
</section>
</main>
""" + footer(R, bar=False, extra_js=f'<script src="{R}assets/js/pages.js?v={VER}"></script>')

def thanks_class():
    R = "../../"
    return head("You're in! | Chada Tech", "You're registered for the free Chada Tech class.", "thanks/class/", R, noindex=True) + '<body data-page="thanks-class">\n' + header(R) + f"""
<main id="main">
<section class="section bg-soft">
  <div class="wrap narrow center">
    <div class="tick">{CHECK_SVG}</div>
    <h1 style="font-size:clamp(2rem,7vw,3rem)">Your seat is saved!</h1>
    <p class="lead" data-fc-thanks>We'll send you the date, time and Google Meet link on WhatsApp.</p>
    <div class="btns" style="justify-content:center">
      <a class="btn" href="#" data-c-href="whatsappCommunityLink" target="_blank" rel="noopener" id="wa-community">Follow our WhatsApp channel</a>
      <a class="btn btn-ghost hidden" href="#" id="gcal" target="_blank" rel="noopener">Add to Google Calendar</a>
      <button class="btn btn-ghost hidden" type="button" id="ics">Download calendar file (.ics)</button>
    </div>
    <div class="details-card" style="text-align:left;background:#fff">
      <p id="meet-line" class="mb0">We'll send the class link to your WhatsApp on the day, and post reminders on our WhatsApp channel.</p>
    </div>
    <p class="notice" data-if-set="businessWhatsapp">Save our number <strong data-c="businessWhatsapp"></strong> so you don't miss the link.</p>
    <div class="cta-card" style="text-align:left">
      <h3>While you wait: get a free ebook</h3>
      <p style="color:#D6E2F5">Create a free account and download <em>The 15-Minute AI Starter</em>: 15 prompts that save about an hour a day.</p>
      <div class="btns"><button class="btn btn-white" type="button" data-open-signup>Get the free ebook</button></div>
    </div>
  </div>
</section>
</main>
""" + footer(R, bar=False, extra_js=f'<script src="{R}assets/js/pages.js?v={VER}"></script>')

def inner_circle():
    R = "../"
    return head("Live AI classes: the Inner Circle | Chada Tech", "Live AI training every Saturday on Google Meet. Pick your path: business, professional or student. Recordings, tasks, a members' group and every ebook free.", "inner-circle/", R, og_title="Live AI classes every Saturday | Chada Tech Inner Circle", og_desc="Practical AI training on Google Meet. Recordings, tasks and every Chada Tech ebook free.") + '<body class="has-bar" data-page="inner-circle">\n' + header(R) + f"""
<main id="main">
<section class="phero dark">
  <div class="mesh"></div><div class="gridlines"></div>
  <div class="wrap">
    <span class="pill-tag"><span class="dot"></span>The Inner Circle · live AI classes</span>
    <h1 style="font-size:clamp(2.1rem,7.5vw,3.6rem);max-width:860px">Your need solved first. <span class="hl" style="background:linear-gradient(90deg,#8FB0E3,#c9dbf7);-webkit-background-clip:text;background-clip:text;color:transparent">Your AI skills grown every Saturday.</span></h1>
    <p class="sub">Every member starts with their own need: we solve it with AI in your first week. Then we grow your general AI knowledge one Saturday at a time, live on Google Meet. Paid once every 3 months.</p>
    <div class="trust-row">
      <span><b style="color:#fff">50-minute</b>&nbsp;live classes</span><span><b style="color:#fff">Recordings</b>&nbsp;+ handouts</span><span><b style="color:#fff">Members'</b>&nbsp;WhatsApp group</span><span><b style="color:#fff">30 ebooks</b>&nbsp;included</span>
    </div>
    <span class="places hidden" data-places></span>
    {TRACKS_HTML(R)}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">What members get</span><h2>Everything you need to actually use AI</h2></div>
    <div class="skills">
      <div class="skill"><h3>Live class every Saturday</h3><p>50 minutes on Google Meet, with live screen share. Ask questions as we go.</p></div>
      <div class="skill"><h3>Recordings and handouts</h3><p>Rewatch any class, and keep the steps written down.</p></div>
      <div class="skill"><h3>A practical task</h3><p>One short task after each class, so the skill sticks and starts paying off.</p></div>
      <div class="skill"><h3>Members' WhatsApp group</h3><p>Ask questions between classes and see what others are building.</p></div>
      <div class="skill"><h3>Every ebook free</h3><p>All 30 Chada Tech ebooks, including new ones as they come out. Worth over ₦130,000.</p></div>
      <div class="skill"><h3>Monthly AI update</h3><p>New free tools worth knowing, explained simply, once a month.</p></div>
    </div>
  </div>
</section>

<section class="section bg-soft">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">Starter course</span><h2>Your first 4 weeks</h2><p>Your need first, then the core AI skills that work for any problem. After week 4, a new practical topic every Saturday, and your next need.</p></div>
    <div class="weeks">
      <div class="week"><span class="wk">Week 1</span><h3>Your first win</h3><p>AI set up for the need you told us about, working on your own phone.</p></div>
      <div class="week"><span class="wk">Week 2</span><h3>Prompting that works for anything</h3><p>The simple pattern behind every good AI answer, practised on your own tasks.</p></div>
      <div class="week"><span class="wk">Week 3</span><h3>Your AI toolkit</h3><p>Words, images and spreadsheets: which free tool to use for what.</p></div>
      <div class="week"><span class="wk">Week 4</span><h3>Make it stick</h3><p>Check AI answers, stay safe, build a daily AI routine and pick your next need.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap narrow">
    <div class="sec-head"><span class="eyebrow">Founding offer</span><h2>The first <span data-c="foundingPlaces">10</span> Business members keep today's price</h2><p>Join as one of the first <span data-c="foundingPlaces">10</span> Business members and keep this price at every renewal, plus a Founding Member badge.</p></div>
    <span class="places on-white hidden" data-places></span>
    <h3 class="mt2">Refund</h3>
    <p>Full refund if you ask within <span data-c="refundDays">7</span> days of your first class. <a href="{R}refund/">Read the refund policy</a>.</p>
    <h3 class="mt2">Questions</h3>
    <details><summary>How do I pay?</summary><p>Through our official Paystack page: card, bank transfer or USSD. Never into a personal account.</p></details>
    <details><summary>How long is membership?</summary><p>3 months per payment.</p></details>
    <details><summary>When can I start?</summary><p>Any Saturday. You tell us your need when you join, and your starter course begins with it.</p></details>
    <details><summary>Do I need to know anything about AI?</summary><p>No. The Inner Circle is built for people new to AI.</p></details>
    <details><summary>What do I need?</summary><p>A phone and data. A laptop is optional.</p></details>
    <details><summary>What if I miss a class?</summary><p>Watch the recording and ask questions in the members' group.</p></details>
    <details><summary>I'm new to AI. Is that okay?</summary><p>Yes. We start from zero.</p></details>
    <div class="btns"><a class="btn" href="{R}join/?track=business">Join the Business path</a><a class="btn btn-ghost" href="{R}free-class/">Try a free class first</a></div>
  </div>
</section>
</main>
""" + footer(R, extra_js=f'<script src="{R}assets/js/pages.js?v={VER}"></script>')

def join():
    R = "../"
    return head("Join the Inner Circle | Chada Tech", "Join the Chada Tech Inner Circle.", "join/", R) + '<body data-page="join">\n' + header(R) + f"""
<main id="main">
<section class="section bg-grey" style="padding-top:40px">
  <div class="wrap" style="max-width:640px">
    <a href="{R}inner-circle/" class="small">← All tracks</a>
    <h1 class="mt2" id="join-title">Join the Business track</h1>
    <p class="lead" id="join-sub"></p>
    <form class="form-card" id="join-form" novalidate>
      <div class="form-alert" role="alert"></div>
      <div class="field"><label for="full_name">Full name</label><input id="full_name" name="full_name" type="text" autocomplete="name" maxlength="80" required><div class="err-msg">Please enter your name.</div></div>
      {PHONE_FIELD}
      <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" maxlength="120" required><div class="err-msg">Please enter a valid email (Paystack needs it for your receipt).</div></div>
      <div class="field"><label for="what_they_do">What do you sell or do?</label><input id="what_they_do" name="what_they_do" type="text" maxlength="120" placeholder="e.g. fashion, food, skincare" required><div class="err-msg">Tell us what you sell or do.</div></div>
      {NEED_FIELD}
      <div class="field hidden" id="proof-field"><label for="proof">Proof of studentship</label><input id="proof" name="proof" type="file" accept=".jpg,.jpeg,.png,.pdf,image/jpeg,image/png,application/pdf"><div class="hint">Student ID or admission letter. JPG, PNG or PDF, max 5 MB. Kept private and deleted 30 days after we check it.</div><div class="err-msg">Please add a JPG, PNG or PDF under 5 MB.</div></div>
      {consent(R)}
      {HONEYPOT}
      <button class="btn btn-block mt2" type="submit" id="join-btn">Continue to payment</button>
      <p class="small mt2 mb0" id="join-note">Next, you'll pay securely on our official Paystack page (card, bank transfer or USSD).</p>
    </form>
  </div>
</section>
</main>
""" + footer(R, bar=False, extra_js=f'<script src="{R}assets/js/pages.js?v={VER}"></script>')

def thanks_join():
    R = "../../"
    return head("Thank you | Chada Tech", "Thank you for joining the Chada Tech Inner Circle.", "thanks/join/", R, noindex=True) + '<body data-page="thanks-join">\n' + header(R) + f"""
<main id="main">
<section class="section">
  <div class="wrap narrow center">
    <div class="tick">{CHECK_SVG}</div>
    <div id="paid-msg">
      <h1>Thank you!</h1>
      <p class="lead">Payment received? We'll add you to the members' WhatsApp group within 12 hours.</p>
    </div>
    <div id="wait-msg" class="hidden">
      <h1>You're on the list.</h1>
      <p class="lead">We'll message you on WhatsApp when your track opens.</p>
    </div>
    <p data-if-set="businessWhatsapp">Questions: <a href="#" data-c-href="businessWhatsappIntl" target="_blank" rel="noopener"><span data-c="businessWhatsapp"></span></a></p>
    <div class="btns" style="justify-content:center">
      <a class="btn" href="{R}store/">Browse the ebook store</a>
      <a class="btn btn-ghost" href="#" data-c-href="whatsappCommunityLink" target="_blank" rel="noopener">Join the WhatsApp community</a>
    </div>
  </div>
</section>
</main>
""" + footer(R, bar=False, extra_js=f'<script src="{R}assets/js/pages.js?v={VER}"></script>')

# ------------------------------------------------------------------ REPLY KIT
def reply_kit():
    R = "../"
    q = lambda n: f'<div class="kit-step" data-step="{n}">'
    return head("Free Customer Reply Kit | Chada Tech", "Answer 6 questions. Get ready-to-send WhatsApp replies for your customers, free.", "reply-kit/", R, og_title="Free Customer Reply Kit: your WhatsApp replies, ready in 2 minutes", og_desc="Answer 6 questions. Get ready-to-send replies for your customers, free.") + '<body data-page="reply-kit">\n' + header(R) + f"""
<main id="main">
<section class="section bg-grey" style="padding-top:40px">
  <div class="kit-shell wrap" style="padding:0 20px">
    <div id="kit-intro">
      <span class="label">Free Customer Reply Kit</span>
      <h1>Reply faster, sound professional, and stop typing the same answers every day.</h1>
      <p class="lead">Answer 6 short questions (about 2 minutes). Get ready-to-send WhatsApp replies in your tone, plus greeting and away messages, a business description, a payment message, a delivery policy and your own order link.</p>
      <button class="btn" id="kit-start">Start: it's free</button>
      <p class="small mt2">Works on weak data. Your bank details never leave your phone.</p>
    </div>

    <form id="kit-form" class="form-card hidden" novalidate autocomplete="on">
      <div class="progress"><span id="kit-prog"></span></div>
      <div class="step-count" id="kit-count">Question 1 of 6</div>

      {q(1)}<h2 style="font-size:1.4rem">Your business</h2>
        <div class="field"><label for="k_biz">Business name</label><input id="k_biz" name="biz" type="text" maxlength="80" placeholder="e.g. Ada's Fabrics" required><div class="err-msg">Add your business name.</div></div>
        <div class="field"><label for="k_item">What do you sell?</label><input id="k_item" name="item" type="text" maxlength="120" placeholder="ready-to-wear dresses" required><div class="hint">Write it as you'd say it in a sentence: "Our ready-to-wear dresses cost…"</div><div class="err-msg">Tell us what you sell.</div></div>
      </div>
      {q(2)}<h2 style="font-size:1.4rem">Who buys from you</h2>
        <div class="field"><label for="k_buyers">Your customers</label><input id="k_buyers" name="buyers" type="text" maxlength="120" placeholder="working women in Lagos" required><div class="err-msg">Describe who buys from you.</div></div>
      </div>
      {q(3)}<h2 style="font-size:1.4rem">Your prices</h2>
        <div class="row2">
          <div class="field"><label for="k_min">Lowest price (₦)</label><input id="k_min" name="min" type="text" inputmode="numeric" placeholder="5,000" required><div class="err-msg">Add your lowest price.</div></div>
          <div class="field"><label for="k_max">Highest (₦) <span class="opt">optional</span></label><input id="k_max" name="max" type="text" inputmode="numeric" placeholder="25,000"></div>
        </div>
      </div>
      {q(4)}<h2 style="font-size:1.4rem">Delivery</h2>
        <div class="field"><label for="k_city">Your city</label><input id="k_city" name="city" type="text" maxlength="60" placeholder="Lagos" required><div class="err-msg">Add your city.</div></div>
        <div class="row2">
          <div class="field"><label for="k_fee_city">City fee (₦)</label><input id="k_fee_city" name="fee_city" type="text" inputmode="numeric" placeholder="2,000" required><div class="err-msg">Add a fee.</div></div>
          <div class="field"><label for="k_time_city">City time</label><input id="k_time_city" name="time_city" type="text" placeholder="1 to 2 days" required><div class="err-msg">Add a time.</div></div>
        </div>
        <span class="legend">Do you deliver outside your city?</span>
        <div class="choice-grid" style="margin-bottom:16px">
          <label class="choice"><input type="radio" name="out" value="yes" checked> Yes</label>
          <label class="choice"><input type="radio" name="out" value="no"> No</label>
        </div>
        <div class="row2" id="out-fields">
          <div class="field"><label for="k_time_other">Time outside</label><input id="k_time_other" name="time_other" type="text" placeholder="2 to 4 days"><div class="err-msg">Add a time.</div></div>
          <div class="field"><label for="k_fee_other">Fee from (₦)</label><input id="k_fee_other" name="fee_other" type="text" inputmode="numeric" placeholder="4,500"><div class="err-msg">Add a fee.</div></div>
        </div>
      </div>
      {q(5)}<h2 style="font-size:1.4rem">Payment and hours</h2>
        <span class="legend">How can customers pay?</span>
        <div class="choice-grid field" id="pay-field">
          <label class="choice"><input type="checkbox" name="pay" value="bank transfer" checked> Bank transfer</label>
          <label class="choice"><input type="checkbox" name="pay" value="payment link"> Payment link (Paystack or similar)</label>
          <label class="choice"><input type="checkbox" name="pay" value="POS on delivery"> POS on delivery</label>
          <label class="choice"><input type="checkbox" name="pay" value="pay on pickup"> Pay on pickup</label>
          <div class="err-msg" style="grid-column:1/-1">Tick at least one.</div>
        </div>
        <div class="field"><label for="k_hours">Opening hours</label><input id="k_hours" name="hours" type="text" value="8am to 8pm, Monday to Saturday"></div>
        <details style="background:var(--grey)"><summary>Add bank details (optional)</summary>
          <p class="small">Kept on this phone only. Never sent or saved anywhere.</p>
          <div class="field"><label for="k_bank">Bank name</label><input id="k_bank" name="bank_name" type="text" autocomplete="off" data-local></div>
          <div class="field"><label for="k_acct">Account number</label><input id="k_acct" name="acct_no" type="text" inputmode="numeric" autocomplete="off" data-local></div>
          <div class="field"><label for="k_acctname">Account name</label><input id="k_acctname" name="acct_name" type="text" autocomplete="off" data-local></div>
        </details>
      </div>
      {q(6)}<h2 style="font-size:1.4rem">Your tone</h2>
        <div class="choice-grid" style="grid-template-columns:1fr;margin-bottom:16px">
          <label class="choice"><input type="radio" name="tone" value="friendly" checked> <span><strong>Friendly</strong> · warm, with a smile 😊</span></label>
          <label class="choice"><input type="radio" name="tone" value="professional"> <span><strong>Professional</strong> · polite and formal</span></label>
          <label class="choice"><input type="radio" name="tone" value="casual"> <span><strong>Casual</strong> · relaxed, a little Pidgin</span></label>
        </div>
        <label class="check"><input type="checkbox" name="original"> <span>I sell original branded items</span></label>
      </div>

      <div class="kit-nav">
        <button type="button" class="btn btn-ghost" id="kit-back">Back</button>
        <button type="submit" class="btn" id="kit-next">Next</button>
      </div>
    </form>

    <div id="kit-results" class="hidden">
      <span class="label">Your Customer Reply Kit</span>
      <h1 style="font-size:clamp(1.7rem,6vw,2.4rem)" id="res-title">Your replies are ready</h1>
      <div class="seg" role="group" aria-label="Tone">
        <button type="button" data-tone="friendly">Friendly</button>
        <button type="button" data-tone="professional">Professional</button>
        <button type="button" data-tone="casual">Casual</button>
      </div>

      <div id="preview" class="mt2"></div>

      <form id="unlock-form" class="lock-card hidden" novalidate>
        <h3>Unlock your full kit, free</h3>
        <p style="color:#D6E2F5">7 more replies, greeting and away messages, your business description, payment message, delivery policy and your own order link.</p>
        <div class="form-alert" role="alert"></div>
        <div class="field"><label for="u_first">First name</label><input id="u_first" name="first_name" type="text" maxlength="60" autocomplete="given-name" required><div class="err-msg">Add your first name.</div></div>
        <div class="field"><label for="whatsapp">WhatsApp number</label><input id="whatsapp" name="whatsapp" type="tel" inputmode="tel" autocomplete="tel" placeholder="0801 234 5678" required><div class="err-msg">Enter a Nigerian WhatsApp number, e.g. 0801 234 5678.</div></div>
        {consent(R)}
        {HONEYPOT}
        <button class="btn btn-block btn-white" type="submit">Show my full kit</button>
      </form>

      <div id="full" class="hidden">
        <div class="tabs" role="tablist">
          <button type="button" class="on" data-tab="replies">Replies</button>
          <button type="button" data-tab="profile">Profile and messages</button>
          <button type="button" data-tab="policy">Policy</button>
        </div>
        <div class="tabpane on" id="tab-replies"></div>
        <div class="tabpane" id="tab-profile"></div>
        <div class="tabpane" id="tab-policy">
          <p class="small">An example. Change any rule to match how you really work, then copy.</p>
          <textarea id="policy-text" rows="12" style="min-height:300px"></textarea>
          <button type="button" class="copy-btn" id="policy-copy">Copy policy</button>
        </div>

        <div class="btns">
          <button type="button" class="btn" id="copy-all">Copy all</button>
          <a class="btn btn-ghost" id="send-wa" href="#" target="_blank" rel="noopener">Send to my WhatsApp</a>
          <button type="button" class="btn btn-ghost" id="sound-me">Make it sound more like me</button>
        </div>
        <p class="small mt2" id="sound-note">Copies a ready prompt with your replies, then opens ChatGPT. Paste it in, add 3 messages you've sent customers before, and you're done.</p>

        <div class="howto">
          <h3>How to save these in WhatsApp Business</h3>
          <ol>
            <li>Open WhatsApp Business → <strong>Settings</strong> → <strong>Business tools</strong>.</li>
            <li><strong>Quick replies:</strong> tap +, paste a reply and use the shortcut shown (e.g. <span class="shortcut">/price</span>). In a chat, type / to use it.</li>
            <li><strong>Greeting message</strong> and <strong>Away message</strong>: paste the messages from the Profile tab.</li>
            <li><strong>Business profile:</strong> paste your business description.</li>
            <li><strong>Catalog:</strong> add each product with a short description.</li>
          </ol>
        </div>

        <div class="cta-card">
          <h3>Want us to set this up with you, live?</h3>
          <p style="color:#D6E2F5">Join the Inner Circle: Class 1 is <strong style="color:#fff">Put your WhatsApp on autopilot</strong>.</p>
          <div class="btns"><a class="btn btn-white" href="{R}inner-circle/" id="cta-ic">Join the Inner Circle</a><a class="btn btn-ghost" href="{R}free-class/">Join the free class</a></div>
        </div>
        <p class="center mt2"><button type="button" class="copy-btn" id="kit-restart">Start again with new answers</button></p>
      </div>
    </div>
  </div>
</section>
</main>
""" + footer(R, bar=False, extra_js=f'<script src="{R}assets/js/replykit.js?v={VER}"></script>')

# ------------------------------------------------------------------ PRIVACY / REFUND
def privacy():
    R = "../"
    return head("Privacy notice | Chada Tech", "How Chada Tech collects and uses your personal data.", "privacy/", R) + '<body data-page="privacy">\n' + header(R) + f"""
<main id="main">
<section class="section">
  <div class="wrap narrow prose">
    <span class="label">Privacy notice</span>
    <h1>How we use your details</h1>
    <p class="small">Last updated 9 December 2026. This notice follows the Nigeria Data Protection Act 2023 (NDPA), and the EU GDPR where it applies to you.</p>
    <h2>1. Who we are</h2>
    <p>Chada Tech (the Chada Tech Community, part of Chada Digital), Nigeria.<span data-if-set="contactEmail"> Contact: <a href="#" data-c-href="contactEmail"><span data-c="contactEmail"></span></a>.</span></p>
    <h2>2. What we collect</h2>
    <ul>
      <li>Your name, WhatsApp number and email.</li>
      <li>What you sell or do, what you need help with most, and how you heard about us. We use your need to tailor classes and recommendations to you.</li>
      <li>For the Student track: a proof of studentship (student ID or admission letter).</li>
      <li>For your Chada Tech account: your name, WhatsApp number, email, a securely stored password, and the ebooks you buy or ask to be told about.</li>
      <li>For ebook purchases: the amount, date and Paystack reference. Paystack handles your card or bank details; we never see them.</li>
      <li>For the free AI audit: your business details, how you work, the problems you describe, your name, email and (optionally) WhatsApp number, and the PDF report we prepare for you.</li>
    </ul>
    <h2>3. Why we use it (and our legal basis)</h2>
    <ul>
      <li>To register you for a class, process your payment and add you to classes and groups (to carry out what you asked for, and your consent).</li>
      <li>To prepare your AI audit report and email it to you (to carry out what you asked for, and your consent). An AI service may help write the report from your answers.</li>
      <li>To send free AI tips and class updates on WhatsApp, <strong>only if you ticked the box</strong> to agree. Reply STOP any time to stop them.</li>
    </ul>
    <h2>4. Who processes it for us</h2>
    <p>Supabase (our database), Paystack (payments), our email delivery provider, an AI provider that helps write audit reports (such as Google Gemini), and our website host. They process data only on our instructions. Some of these providers may store data outside Nigeria, with safeguards required by law. <strong>We never sell your data.</strong></p>
    <h2>5. How long we keep it</h2>
    <ul>
      <li>Free class sign-ups: 12 months.</li>
      <li>AI audit answers and reports: 12 months, unless you ask us to delete them sooner.</li>
      <li>Your account and library: until you ask us to delete your account. Purchase records are kept as long as the law requires for financial records.</li>
      <li>Member and payment records: <span data-c="memberRecordsRetention">as long as the law requires</span>.</li>
      <li>Student proofs: deleted 30 days after we check them.</li>
    </ul>
    <h2>6. Your rights</h2>
    <p>You can ask to see, correct or delete your data, object to how we use it, or withdraw your consent at any time. <span data-if-set="businessWhatsapp">Message us on WhatsApp at <a href="#" data-c-href="businessWhatsappIntl"><span data-c="businessWhatsapp"></span></a>. </span><span data-if-set="contactEmail">Email <a href="#" data-c-href="contactEmail"><span data-c="contactEmail"></span></a>. </span><span data-if-missing="businessWhatsapp">Send us a message on any of our social pages or in the WhatsApp community. </span>You can also complain to the Nigeria Data Protection Commission (NDPC).</p>
    <h2>7. Security</h2>
    <p>Our database only lets visitors add a registration. Only signed-in Chada Tech team admins can read it. Student proofs are stored in a private folder.</p>
    <h2>8. Cookies and analytics</h2>
    <p>We use a privacy-friendly visit counter to see which pages and posts bring visitors.</p>
  </div>
</section>
</main>
""" + footer(R, bar=False)

def refund():
    R = "../"
    return head("Refund policy | Chada Tech", "Chada Tech Inner Circle refund policy.", "refund/", R) + '<body data-page="refund">\n' + header(R) + f"""
<main id="main">
<section class="section">
  <div class="wrap narrow prose">
    <span class="label">Refund policy</span>
    <h1>Full refund within <span data-c="refundDays">7</span> days of your first class</h1>
    <p>If the Inner Circle isn't right for you, ask for a refund within <span data-c="refundDays">7</span> days of your first class and we'll refund you in full.</p>
    <h2>How to ask</h2>
    <ol>
      <li>Message us on WhatsApp<span data-if-set="businessWhatsapp"> at <a href="#" data-c-href="businessWhatsappIntl"><span data-c="businessWhatsapp"></span></a></span> with your name and your Paystack payment reference.</li>
      <li>We confirm within 2 working days.</li>
      <li>Refunds go back through Paystack to the card or account you paid with, within 5 to 10 working days.</li>
    </ol>
    <h2>Good to know</h2>
    <ul>
      <li>Membership runs for 3 months per payment.</li>
      <li>After the <span data-c="refundDays">7</span>-day window, your membership continues until the end of the 3 months you paid for.</li>
      <li>We only ever take payment through our official Paystack page. If anyone asks you to pay into a personal account for Chada Tech, don't. Tell us.</li>
    </ul>
  </div>
</section>
</main>
""" + footer(R, bar=False)

# ------------------------------------------------------------------ STORE + ACCOUNT
import sys as _s; _s.path.insert(0, os.path.dirname(__file__))
from catalogue import COLLECTIONS, BOOKS, FREE, BUNDLES
STORE_JS = lambda R: f'<script src="{R}assets/js/catalogue.js?v={VER}"></script><script src="{R}assets/js/store.js?v={VER}"></script>'
def esc(t): return str(t).replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"',"&quot;")

def store():
    R = "../"
    nav = "".join(f'<a href="#{c}">{esc(n)}</a>' for c,n in COLLECTIONS) + '<a href="#bundles">Bundles</a>'
    return head("Ebook store | Chada Tech", "30 practical AI ebooks for Nigerian businesses, careers and side hustles, with copy-paste prompts, naira examples and templates.", "store/", R, og_title="Chada Tech ebook store: practical AI guides from ₦2,500", og_desc="WhatsApp sales, pricing, records, CVs, scholarships and more. Start with a free ebook.") + '<body data-page="store">\n' + header(R) + f"""
<main id="main">
<section class="section bg-grey" style="padding-top:40px">
  <div class="wrap">
    <span class="label">Ebook store</span>
    <h1>One need. One ebook.</h1>
    <p class="lead">Each ebook solves one specific need, step by step, written for people new to AI: copy-paste prompts, real naira examples and a template. Start with the need that matters most to you today.</p>
    <p class="small">Inner Circle members get every ebook free. <a href="{R}inner-circle/">See the Inner Circle</a></p>
    <nav class="store-nav" aria-label="Collections">{nav}</nav>
    <div id="shelves"><p class="small mt2">Loading the store…</p></div>
  </div>
</section>
</main>
""" + footer(R, bar=False, extra_js=STORE_JS(R))

def book_page(slug, title, label, audience, price, inside, items=None):
    R = "../../"
    is_bundle = items is not None
    if is_bundle:
        tmap = {b[0]: b[2] for b in BOOKS}
        body_list = "".join(f'<li><a href="{R}store/{i}/">{esc(tmap[i])}</a></li>' for i in items)
        what = f'<h2 style="font-size:1.3rem">What\'s in the bundle</h2><ul class="inside">{body_list}</ul>'
    else:
        what = '<h2 style="font-size:1.3rem">What\'s inside</h2><ul class="inside">' + "".join(f"<li>{esc(i)}</li>" for i in inside) + "</ul>" + \
               '<p class="small">Format: PDF that reads well on a phone. Includes copy-paste prompts that work in ChatGPT, Gemini, Claude and Meta AI.</p>'
    price_txt = "Free" if price == 0 else f"₦{price:,}"
    desc = (f"{title}: {label}. " + (", ".join(inside[:2]) if inside else ""))[:155]
    return head(f"{esc(title)} | Chada Tech ebooks", esc(desc), f"store/{slug}/", R, og_title=esc(title) + " | Chada Tech", og_desc=esc(desc)) + f'<body data-page="book" data-book="{slug}">\n' + header(R) + f"""
<main id="main">
<section class="section" style="padding-top:32px">
  <div class="wrap">
    <p class="small"><a href="{R}store/">← Ebook store</a></p>
    <div class="book-hero mt2">
      <div id="book-cover"></div>
      <div>
        <span class="label">{esc(label)}</span>
        <h1 style="font-size:clamp(1.8rem,6vw,2.6rem)">{esc(title)}</h1>
        <p class="lead">For: {esc(audience)}</p>
        <p class="price-big">{price_txt}</p>
        <div id="book-status" style="margin:8px 0 16px"></div>
        <div id="book-actions"><p class="small">Loading…</p></div>
        <div class="mt2">{what}</div>
      </div>
    </div>
  </div>
</section>
</main>
""" + footer(R, bar=False, extra_js=STORE_JS(R) + f'<script>document.getElementById("book-cover").innerHTML=CT.cover((window.CATALOGUE.books.concat(window.CATALOGUE.bundles).find(function(b){{return b.slug==="{slug}"}}))||{{title:{title!r},slug:"{slug}"}},"lg");</script>')

def account():
    R = "../"
    return head("My library | Chada Tech", "Your Chada Tech account and ebooks.", "account/", R, noindex=True) + '<body data-page="account" data-no-welcome>\n' + header(R) + f"""
<main id="main">
<section class="section bg-grey" style="padding-top:40px;min-height:60vh">
  <div class="wrap" id="account"><p class="small">Loading your account…</p></div>
</section>
</main>
""" + footer(R, bar=False, extra_js=STORE_JS(R))

# ------------------------------------------------------------------ ADMIN
def admin():
    R = "../"
    return head("Admin | Chada Tech", "Chada Tech team admin.", "admin/", R, noindex=True) + '<body data-page="admin" class="admin">\n' + f"""
<header class="site-header"><div class="wrap"><a class="logo" href="{R}"><img src="{R}assets/img/chada-tech-logo-horizontal-navy.svg" alt="Chada Tech" width="145" height="40"></a><span class="small">Team admin</span></div></header>
<main id="main" class="section" style="padding-top:32px">
  <div class="wrap" style="max-width:1300px">
    <div id="signin" class="form-card hidden" style="max-width:480px;margin:0 auto">
      <h1 style="font-size:1.6rem">Team sign in</h1>
      <p class="small">We'll email you a sign-in link. Only emails in the admins list can see data.</p>
      <div class="form-alert" role="alert"></div>
      <div class="field"><label for="a_email">Email</label><input id="a_email" type="email" autocomplete="email"></div>
      <button class="btn btn-block" id="a_send">Email me a sign-in link</button>
    </div>

    <div id="dash" class="hidden">
      <div class="admin-bar" style="justify-content:space-between">
        <h1 style="font-size:1.6rem;margin:0">Registrations</h1>
        <span class="small"><span id="who"></span> · <a href="#" id="signout">Sign out</a></span>
      </div>
      <div class="tabs">
        <button class="on" data-at="class_registrations">Class registrations <span class="pill" id="n-class_registrations">0</span></button>
        <button data-at="memberships">Inner Circle <span class="pill" id="n-memberships">0</span></button>
        <button data-at="profiles">Members <span class="pill" id="n-profiles">0</span></button>
        <button data-at="purchases">Purchases <span class="pill" id="n-purchases">0</span></button>
        <button data-at="products">Store <span class="pill" id="n-products">0</span></button>
        <button data-at="book_interest">Notify me <span class="pill" id="n-book_interest">0</span></button>
        <button data-at="audits">AI audits <span class="pill" id="n-audits">0</span></button>
      </div>
      <details class="audit-settings hidden" id="audit-settings">
        <summary>Audit settings (email and AI keys)</summary>
        <div style="padding-bottom:18px">
          <p class="small">Audits are processed every 10 minutes, once they are older than the waiting time. Without an email key, reports are made and kept here (status "ready") but not emailed. Keys are stored privately and only shown masked.</p>
          <div class="grid grid-2" style="gap:0 16px">
            <div class="field"><label for="s_resend_api_key">Resend API key <span class="opt" data-st="resend_api_key">not set</span></label><input id="s_resend_api_key" data-set="resend_api_key" type="password" autocomplete="off" placeholder="re_..."></div>
            <div class="field"><label for="s_gemini_api_key">Gemini API key <span class="opt" data-st="gemini_api_key">not set</span></label><input id="s_gemini_api_key" data-set="gemini_api_key" type="password" autocomplete="off" placeholder="AIza..."></div>
            <div class="field"><label for="s_email_from">Send emails from <span class="opt" data-st="email_from"></span></label><input id="s_email_from" data-set="email_from" placeholder="Chada Tech &lt;audit@chadatech.com&gt;"></div>
            <div class="field"><label for="s_reply_to">Replies go to <span class="opt" data-st="reply_to">not set</span></label><input id="s_reply_to" data-set="reply_to" type="email" placeholder="you@example.com"></div>
            <div class="field"><label for="s_audit_delay_minutes">Wait before auditing (minutes) <span class="opt" data-st="audit_delay_minutes"></span></label><input id="s_audit_delay_minutes" data-set="audit_delay_minutes" type="number" min="0" max="1440"></div>
          </div>
          <button class="btn btn-sm" id="save-settings" type="button">Save settings</button>
        </div>
      </details>
      <div class="admin-bar">
        <input type="text" id="search" placeholder="Search name, number, business…">
        <select id="filter" style="max-width:220px;min-height:44px;padding:8px 12px"></select>
        <label class="check mb0" style="margin:0"><input type="checkbox" id="only-updates"> Only opted in to updates</label>
        <button class="btn btn-sm" id="export">Export CSV</button>
        <button class="btn btn-sm btn-ghost" id="copy-nums">Copy WhatsApp numbers</button>
        <button class="btn btn-sm btn-ghost" id="refresh">Refresh</button>
      </div>
      <div class="form-alert" id="dash-alert"></div>
      <div class="table-wrap"><table id="tbl"></table></div>
      <input type="file" id="upload-input" accept="application/pdf" class="hidden">
      <p class="small mt2">"Copy WhatsApp numbers" copies the numbers of the rows shown. Tick "Only opted in to updates" before copying numbers for a broadcast.</p>
    </div>
  </div>
</main>
<script src="{R}assets/js/config.js?v={VER}"></script>
<script src="{R}assets/js/app.js?v={VER}"></script>
<script src="{R}assets/js/vendor/supabase.js"></script>
<script src="{R}assets/js/admin.js?v={VER}"></script>
</body></html>
"""

def notfound():
    R = "/"  # 404 is served at any depth; absolute to site root (fix if hosted in a sub-folder)
    R = SITE_URL + "/"
    return head("Page not found | Chada Tech", "Page not found.", "404.html", R, noindex=True) + '<body data-page="404">\n' + header(R) + f"""
<main id="main"><section class="section"><div class="wrap narrow center">
<h1>We can't find that page.</h1><p class="lead">The link may be old. Try one of these:</p>
<div class="btns" style="justify-content:center"><a class="btn" href="{R}free-class/">Join the free class</a><a class="btn btn-ghost" href="{R}store/">Ebook store</a><a class="btn btn-ghost" href="{R or './'}">Home</a></div>
</div></section></main>
""" + footer(R, bar=False)

if __name__ == "__main__":
    from home_v5 import home_v5, about_page
    page("index.html", home_v5(head, header, footer, TRACKS_HTML, "", VER))
    page("about/index.html", about_page(head, header, footer, "../", VER))
    from audit_page import audit_pages
    _a, _t = audit_pages(head, header, footer, consent, HONEYPOT, PHONE_FIELD, VER, CHECK_SVG)
    page("audit/index.html", _a)
    page("thanks/audit/index.html", _t)
    page("free-class/index.html", free_class())
    page("thanks/class/index.html", thanks_class())
    page("inner-circle/index.html", inner_circle())
    page("join/index.html", join())
    page("thanks/join/index.html", thanks_join())
    page("privacy/index.html", privacy())
    page("refund/index.html", refund())
    page("admin/index.html", admin())
    page("404.html", notfound())
    page("store/index.html", store())
    page("account/index.html", account())
    col = dict(COLLECTIONS)
    for slug, c, title, aud, price, wave, inside in BOOKS:
        page(f"store/{slug}/index.html", book_page(slug, title, col[c], aud, price, inside))
    for slug, title, sub, price, items in BUNDLES:
        page(f"store/{slug}/index.html", book_page(slug, title, "Bundle", sub, price, [], items))
    page(f"store/{FREE[0]}/index.html", book_page(FREE[0], FREE[1], "Free ebook", "Everyone with a free account", 0, ["15 copy-paste prompts for the jobs that eat your day: customers, content, pricing, records and planning", "Each prompt with a Nigerian example and how to adapt it", "A 15-minute daily routine that saves about an hour", "Free with a Chada Tech account"]))
    print("Built pages for", SITE_URL)
