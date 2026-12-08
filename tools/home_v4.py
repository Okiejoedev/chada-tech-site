# New home page (v4): Chada Tech as an AI training school.
ICONS = {
 "chat": '<path d="M21 12a8 8 0 0 1-11.8 7L4 20l1.1-4.6A8 8 0 1 1 21 12z"/>',
 "spark": '<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
 "camera": '<rect x="3" y="6" width="18" height="14" rx="3"/><circle cx="12" cy="13" r="3.5"/><path d="M8 6l1.5-2h5L16 6"/>',
 "naira": '<path d="M7 19V5l10 14V5"/><path d="M4 10h16M4 14h16"/>',
 "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "cap": '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
 "video": '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3z"/>',
 "phone": '<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.5 3.4-5 6.5-5s5.7 1.5 6.5 5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 15c2 .6 3.2 2 3.5 5"/>',
 "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "refresh": '<path d="M20 11a8 8 0 0 0-14.7-4M4 13a8 8 0 0 0 14.7 4"/><path d="M4 4v4h4M20 20v-4h-4"/>',
 "book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
}
def ic(name, cls=""):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

SKILLS = [
 ("spark", "Prompt like a pro", "Get clear, useful answers from ChatGPT, Gemini, Claude and Meta AI on the first or second try.", "Everyone"),
 ("chat", "Sell on WhatsApp with AI", "Ready replies, follow-ups and a catalogue that answer customers in seconds, even when you're busy.", "Selling"),
 ("camera", "Create content and flyers", "Turn a phone photo into a flyer, and plan a month of posts in one afternoon.", "Marketing"),
 ("naira", "Know your numbers", "Price for profit, keep simple sales records and see what's really making you money.", "Money"),
 ("bolt", "Automate repeat work", "Let free tools handle reminders, reports and the tasks you do every single day.", "Productivity"),
 ("cap", "Grow your career", "Stronger CVs, interview practice and scholarship statements, written with AI and in your voice.", "Career"),
]

def home_v4(head, header, footer, TRACKS_HTML, R, VER):
    skills = "".join(f'<div class="skill"><div class="ic">{ic(i)}</div><h3>{t}</h3><p>{d}</p><span class="tag">{tag}</span></div>' for i,t,d,tag in SKILLS)
    faq = [
        ("Is this legit?", "Yes. You can see the full curriculum, the prices and how classes run before you pay, and you can attend a free class first. We only take payment through our official Paystack page, never into a personal account."),
        ("I'm new to AI. Is that okay?", "Yes. Classes start from zero and every step is shown on screen. If you can use WhatsApp, you can follow along."),
        ("What do I need?", "A phone and data. A laptop helps but isn't required. All the tools we teach have free versions."),
        ("How do classes work?", "Live on Google Meet every Saturday. We share our screen and you follow on your phone. You get the recording, a short handout and a practical task after each class."),
        ("What if I miss a class?", "Watch the recording and ask questions in the members' WhatsApp group."),
        ("How do I pay, and can I get a refund?", 'Through Paystack: card, bank transfer or USSD. Membership lasts 3 months per payment, with a full refund if you ask within <span data-c="refundDays">7</span> days of your first class. See the <a href="refund/">refund policy</a>.'),
    ]
    faq_html = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    return head("Chada Tech: practical AI training, live on Saturdays", "Learn to use AI for real work: live online classes, step-by-step ebooks and a community. Sell more, save time and grow your career with ChatGPT, Gemini, Claude and Meta AI.", "", R, og_title="Chada Tech: learn AI the practical way", og_desc="Live online AI classes every Saturday, practical ebooks and a free class to start.") + '<body class="has-bar" data-page="home">\n' + header(R) + f"""
<main id="main">
<section class="hero4 dark">
  <div class="mesh"></div><div class="gridlines"></div>
  <div class="wrap hero4-grid">
    <div>
      <span class="pill-tag"><span class="dot"></span>Live AI classes every Saturday</span>
      <h1>Learn AI the practical way. <span class="hl">Use it the same day.</span></h1>
      <p class="sub">Live online classes, step-by-step ebooks and a community that shows you exactly how to use AI to reply faster, sell more, save hours and grow your career.</p>
      <div class="btns">
        <a class="btn btn-glow" href="free-class/">Start with a free class</a>
        <a class="btn btn-line" href="inner-circle/">See the classes</a>
      </div>
      <div class="trust-row">
        <span>{ic("video")}Live on Google Meet</span>
        <span>{ic("phone")}Follow on your phone</span>
        <span>{ic("refresh")}Recording of every class</span>
      </div>
    </div>
    <div class="stage" aria-hidden="true">
      <div class="phone"><div class="screen">
        <div class="bar"><span class="av" style="background:linear-gradient(135deg,#2F5FAE,#8FB0E3);color:#fff">{ic("spark")}</span><span>Meta AI<small>in your WhatsApp</small></span></div>
        <div class="chat">
          <div class="msg out">Write 3 short captions for my ₦18,000 Ankara set. Friendly, Nigerian tone, end with "DM to order".<span class="t">9:02</span></div>
          <div class="msg in">1. Owambe-ready and under ₦20k 😍 This Ankara set fits like it was made for you. DM to order!<br><br>2. Monday meeting or Saturday party? One set, two looks…<span class="t">9:02</span></div>
          <div class="msg out">Love the first one. Make a flyer headline too.<span class="t">9:03</span></div>
        </div>
      </div></div>
      <div class="float f1"><span class="ic">{ic("clock")}</span><span><b>8 seconds</b>3 captions written</span></div>
      <div class="float f2"><span class="ic">{ic("naira")}</span><span><b>₦2,500 profit</b>per sale, worked out</span></div>
      <div class="float f3"><span class="ic">{ic("camera")}</span><span><b>Photo to flyer</b>in 10 minutes</span></div>
    </div>
  </div>
</section>

<div class="tools"><div class="wrap">
  <span class="lbl">We teach the free tools you already have:</span>
  <span class="tool">ChatGPT</span><span class="tool">Gemini</span><span class="tool">Claude</span><span class="tool">Meta AI</span><span class="tool">Canva</span><span class="tool">WhatsApp Business</span><span class="tool">Google Sheets</span>
</div></div>

<section class="section">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">What you'll learn</span><h2>Skills you use at work the same day</h2><p>No theory for its own sake. Every class ends with something working on your own phone.</p></div>
    <div class="skills">{skills}</div>
  </div>
</section>

<section class="section bg-soft">
  <div class="wrap">
    <div class="sec-head center"><span class="eyebrow">Three ways to learn</span><h2>Start free. Go as far as you want.</h2></div>
    <div class="ways">
      <div class="way">
        <div class="step">Step 1 · Free</div><h3>Free live class</h3><p class="price-line">₦0</p>
        <ul><li>A 45-minute live class on Google Meet</li><li>Learn 3 things you can use straight away</li><li>Ask your questions live</li></ul>
        <a class="btn btn-ghost" href="free-class/">Register free</a>
      </div>
      <div class="way feature">
        <span class="ribbon">Most popular</span>
        <div class="step">Step 2 · Learn properly</div><h3>The Inner Circle</h3><p class="price-line">From ₦10,000 per 3 months</p>
        <ul><li>A live class every Saturday</li><li>Recordings, handouts and practical tasks</li><li>Members' WhatsApp group for questions</li><li>Every Chada Tech ebook free</li></ul>
        <a class="btn" href="inner-circle/">Choose your path</a>
      </div>
      <div class="way">
        <div class="step">Learn at your pace</div><h3>Practical ebooks</h3><p class="price-line">From ₦2,500 · one free</p>
        <ul><li>30 step-by-step guides with copy-paste prompts</li><li>Real naira examples and templates</li><li>Read on your phone, keep forever</li></ul>
        <a class="btn btn-ghost" href="store/">Browse the ebooks</a>
      </div>
    </div>
  </div>
</section>

<section class="section dark" id="tracks">
  <div class="mesh"></div>
  <div class="wrap" style="position:relative">
    <div class="sec-head"><span class="eyebrow">Learning paths</span><h2>Pick the path that fits your life</h2><p>Each path has its own classes and examples, so what you learn fits what you do every day.</p></div>
    <span class="places hidden" data-places></span>
    {TRACKS_HTML(R)}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">Starter course</span><h2>Your first 4 weeks</h2><p>New members start here. After week 4, a new practical topic every Saturday.</p></div>
    <div class="weeks">
      <div class="week"><span class="wk">Week 1</span><h3>Put your WhatsApp on autopilot</h3><p>Quick replies, greeting and away messages, a catalogue and an order link.</p></div>
      <div class="week"><span class="wk">Week 2</span><h3>Turn posts into orders</h3><p>Captions that sell, a week of posts scheduled, and comments moved into DMs.</p></div>
      <div class="week"><span class="wk">Week 3</span><h3>Get paid and track orders</h3><p>Payment links, a payment message and a simple sales record done with AI.</p></div>
      <div class="week"><span class="wk">Week 4</span><h3>Photos, flyers and pricing</h3><p>Clean product photos, 3 flyers and prices that leave you real profit.</p></div>
    </div>
  </div>
</section>

<section class="section dark">
  <div class="mesh"></div>
  <div class="wrap" style="position:relative">
    <div class="sec-head"><span class="eyebrow">How a class works</span><h2>Learn it live. Use it that afternoon.</h2></div>
    <div class="flow">
      <div class="st"><h3>Join live</h3><p>Saturday on Google Meet. We share our screen and show every tap.</p></div>
      <div class="st"><h3>Follow on your phone</h3><p>Do each step with us, using free apps you already have.</p></div>
      <div class="st"><h3>Do the task</h3><p>A short practical task, so the skill sticks and starts paying off.</p></div>
      <div class="st"><h3>Get help</h3><p>Ask in the members' group, and rewatch the recording any time.</p></div>
    </div>
  </div>
</section>

<section class="section bg-soft">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">Ebooks</span><h2>Study material you'll actually use</h2><p>Step-by-step guides with copy-paste prompts, naira examples and templates. Start with a free one.</p></div>
    <div class="books" id="home-books"></div>
    <div class="btns"><button class="btn" type="button" data-open-signup>Get the free ebook</button><a class="btn btn-ghost" href="store/">See all 30 ebooks</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">Why learn with us</span><h2>Practical, honest and built for here</h2></div>
    <div class="mini">
      <div>{ic("users")}<span><b>Taught by practitioners</b>Our tutors have trained people in tech for over 4 years and use these tools at work every day.</span></div>
      <div>{ic("naira")}<span><b>Nigerian examples</b>Prices in naira, real local businesses, WhatsApp-first selling.</span></div>
      <div>{ic("phone")}<span><b>Phone-first</b>Everything works on a phone with free apps. A laptop is optional.</span></div>
      <div>{ic("book")}<span><b>Published curriculum</b>See every class and every price before you pay.</span></div>
      <div>{ic("shield")}<span><b>Safe payments</b>Only through our official Paystack page, with a <span data-c="refundDays">7</span>-day refund.</span></div>
      <div>{ic("refresh")}<span><b>Never miss a class</b>Every class is recorded, with a handout and a task.</span></div>
    </div>
  </div>
</section>

<section class="section bg-soft" id="faq">
  <div class="wrap narrow">
    <div class="sec-head center"><span class="eyebrow">FAQ</span><h2>Questions people ask</h2></div>
    {faq_html}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="cta-big"><div class="mesh"></div>
      <div style="position:relative">
        <h2>Your first AI class is free</h2>
        <p>45 minutes, live, on your phone. Leave with replies, a flyer and answers to your questions.</p>
        <div class="btns"><a class="btn btn-glow" href="free-class/">Register for the free class</a><a class="btn btn-line" href="inner-circle/">See the Inner Circle</a></div>
      </div>
    </div>
  </div>
</section>
</main>
""" + footer(R, extra_js=f'<script src="assets/js/pages.js?v={VER}"></script><script src="assets/js/catalogue.js?v={VER}"></script><script src="assets/js/store.js?v={VER}"></script>')
