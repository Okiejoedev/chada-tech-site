# Home page v5: "Start with what you need. Grow into AI."
from home_v4 import ic, ICONS

ICONS.update({
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "wrench": '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.6 2.6-2.4-.6-.6-2.4z"/>',
 "growth": '<path d="M3 20h18"/><path d="M6 16v-3M11 16V9M16 16V5"/><path d="M14 5h4v4"/>',
 "compass": '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 "megaphone": '<path d="M3 11v2a2 2 0 0 0 2 2h1l4 4V5L6 9H5a2 2 0 0 0-2 2z"/><path d="M14 8a5 5 0 0 1 0 8M17 5a9 9 0 0 1 0 14"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
})

# need id, label, the problem in their words, what we set up first, matching ebook slug + title
NEEDS = [
 ("sell", "Find more customers", "“Sales are slow and I don't know how to reach new people.”", "A simple plan to reach new customers: offers, small-budget ads and follow-ups, written with AI.", "small-budget-ads", "Ads on a Small Budget", "target"),
 ("content", "Post content that brings customers", "“I don't know what to post, and posting takes forever.”", "A month of posts, captions and flyers planned in one afternoon.", "content-machine", "The 30-Day Content Machine", "megaphone"),
 ("money", "Know my profit and keep records", "“I'm busy every day but I can't tell if I'm making money.”", "A simple pricing check and a 10-minute daily sales record.", "know-your-profit", "Know Your Profit", "naira"),
 ("time", "Save time on repeat work", "“The same admin eats my whole day.”", "Prompts and free tools that draft, sort and remind for you.", "automate-boring-work", "Automate the Boring Work", "clock"),
 ("career", "Get a job or a scholarship", "“I keep applying and hearing nothing back.”", "A sharper CV, cover letter and statement, written with AI in your voice.", "cv-linkedin-ai", "CV, Cover Letter and LinkedIn with AI", "cap"),
 ("study", "Study smarter", "“I have too much to read and not enough time.”", "Summaries, flashcards and practice questions from your own notes.", "study-smarter", "Study Smarter with AI", "book"),
 ("start", "I'm new and not sure yet", "“Everyone talks about AI. I don't know where to start.”", "Your first useful prompts, on your phone, in plain language.", "prompting-from-zero", "Prompting from Zero", "compass"),
]

def need_options(selected=""):
    return '<option value="">Choose one</option>' + "".join(f'<option value="{n[0]}"{" selected" if n[0]==selected else ""}>{n[1]}</option>' for n in NEEDS)

def home_v5(head, header, footer, TRACKS_HTML, R, VER):
    needs = "".join(f'''<article class="need">
      <div class="need-top"><span class="nic">{ic(icon)}</span><h3>{label}</h3></div>
      <p class="quote">{quote}</p>
      <p class="fix"><b>We start by setting up:</b> {fix}</p>
      <div class="need-links"><a class="btn btn-sm" href="free-class/?need={nid}">Start free</a><a class="linkish" href="store/{slug}/">Ebook: {book}</a></div>
    </article>''' for nid,label,quote,fix,slug,book,icon in NEEDS)
    faq = [
        ("Do I need to know anything about AI?", "No. Chada Tech is built for people who are new to AI. We start from zero, in plain language, with free apps on your phone."),
        ("What does “start with your need” mean?", "Before we teach anything general, we ask what's slowing you down right now: finding customers, pricing, paperwork, your CV, your studies. We set up an AI solution for that first, so you get a real result early. Then we build your general AI knowledge from there."),
        ("Is this legit?", "Yes. You can see the curriculum, the prices and how classes run before you pay, and you can attend a free class first. We only take payment through our official Paystack page, never into a personal account."),
        ("What do I need?", "A phone and data. A laptop helps but isn't required. Every tool we teach has a free version."),
        ("How do classes work?", "Live on Google Meet every Saturday. We share our screen and you follow on your phone. You get the recording, a handout and a short task after each class."),
        ("How do I pay, and can I get a refund?", 'Through Paystack: card, bank transfer or USSD. Membership lasts 3 months per payment, with a full refund if you ask within <span data-c="refundDays">7</span> days of your first class. See the <a href="refund/">refund policy</a>.'),
    ]
    faq_html = "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
    return head("Chada Tech: AI for beginners, starting with what you need", "New to AI? We start with the one problem costing you time or money today, set up an AI solution for it with you, then grow your AI knowledge step by step. Live classes, ebooks and a free class to start.", "", R, og_title="Chada Tech: start with what you need, grow into AI", og_desc="AI for beginners. We solve your most urgent need with AI first, then build your skills step by step. Free class to start.") + '<body class="has-bar" data-page="home">\n' + header(R) + f"""
<main id="main">
<section class="hero4 dark">
  <div class="mesh"></div><div class="gridlines"></div>
  <div class="wrap hero4-grid">
    <div>
      <span class="pill-tag"><span class="dot"></span>For people new to AI</span>
      <h1>Start with what you need. <span class="hl">Grow into AI.</span></h1>
      <p class="sub">We begin with the one problem costing you time or money today, set up an AI solution for it with you, then grow your AI knowledge step by step until you can solve the next one yourself.</p>
      <div class="btns">
        <a class="btn btn-glow" href="audit/">Get a free AI audit</a>
        <a class="btn btn-line" href="free-class/">Start with a free class</a>
      </div>
      <div class="trust-row">
        <span>{ic("phone")}Works on your phone</span>
        <span>{ic("video")}Live classes every Saturday</span>
        <span>{ic("check")}No AI experience needed</span>
      </div>
    </div>
    <div class="journey" data-journey aria-label="How Chada Tech works: your need, a tailored AI solution, then growing AI knowledge">
      <div class="jcard j1"><span class="jstep">01 \u00b7 <span data-jwho>A shop owner's</span> need</span><p class="jq" data-jneed>\u201cI'm busy every day but I can't tell if I'm making a profit.\u201d</p></div>
      <div class="jline"></div>
      <div class="jcard j2"><span class="jstep">02 \u00b7 Tailored AI solution</span><p data-jsol><b>A simple pricing and sales sheet</b>, set up with AI on their phone.</p><span class="jwin">{ic("check")} <span data-jwin>Profit clear on every sale</span></span></div>
      <div class="jline"></div>
      <div class="jcard j3"><span class="jstep">03 · Growing AI knowledge</span>
        <div class="chips" data-jchips><span class="on">Prompting</span><span class="on">Spreadsheets</span><span class="on">Checking answers</span><span>Images</span><span>Automation</span></div>
        <div class="meter"><span style="width:60%"></span></div><small>3 of 5 core skills</small>
      </div>
    </div>
  </div>
</section>

<div class="tools"><div class="wrap">
  <span class="lbl">We teach free tools you already have:</span>
  <span class="tool">ChatGPT</span><span class="tool">Gemini</span><span class="tool">Claude</span><span class="tool">Meta AI</span><span class="tool">Canva</span><span class="tool">WhatsApp Business</span><span class="tool">Google Sheets</span>
</div></div>

<section class="section">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">Our approach</span><h2>Your need first. Then the knowledge.</h2><p>Most AI training starts with theory. We start with your problem, because a real result in week one is what keeps you learning.</p></div>
    <div class="approach">
      <div class="ap"><span class="apn">1</span><div class="apic">{ic("target")}</div><h3>Find your need</h3><p>We ask what's slowing you down right now. Running a business? Our free AI audit checks where AI can help it most.</p></div>
      <div class="ap"><span class="apn">2</span><div class="apic">{ic("wrench")}</div><h3>Tailor the solution</h3><p>We set up an AI solution for that one need, with you, on your phone. You leave with it working.</p></div>
      <div class="ap"><span class="apn">3</span><div class="apic">{ic("growth")}</div><h3>Grow your AI knowledge</h3><p>Step by step, we widen what you know: prompting, the main tools, checking answers, automating. Then your next need.</p></div>
    </div>
  </div>
</section>

<section class="section bg-soft" id="needs">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">Start here</span><h2>What do you need help with right now?</h2><p>Pick the one that sounds most like you. We'll start there.</p></div>
    <div class="needs">{needs}</div>
  </div>
</section>
<section class="section tight">
  <div class="wrap">
    <div class="audit-band">
      <div><span class="eyebrow" style="color:#8FB0E3">Free AI audit</span><h2>Not sure where AI fits in your business?</h2><p>Tell us how your business runs and the problems you're facing. We audit it and email you a free PDF report: where AI helps most, what to fix first, and a 30-day plan.</p></div>
      <div class="btns"><a class="btn btn-white" href="audit/">Get my free AI audit</a></div>
    </div>
  </div>
</section>


<section class="section dark">
  <div class="mesh"></div>
  <div class="wrap" style="position:relative">
    <div class="sec-head"><span class="eyebrow">Your journey</span><h2>From your first win to confident with AI</h2><p>Every learner follows the same three stages, at their own pace.</p></div>
    <div class="stages">
      <div class="stage-card"><span class="sn">Stage 1 · Week 1</span><h3>Your first win</h3><p>AI set up for your most urgent need. Real time or money saved in your first week.</p><ul><li>Your need, solved with AI</li><li>Working on your own phone</li><li>Saved so you can reuse it</li></ul></div>
      <div class="stage-card"><span class="sn">Stage 2 · Weeks 2–4</span><h3>Core AI skills</h3><p>The general knowledge that works for any problem, explained simply.</p><ul><li>Prompting that works for anything</li><li>Words, images and spreadsheets</li><li>Checking AI answers and staying safe</li></ul></div>
      <div class="stage-card"><span class="sn">Stage 3 · Ongoing</span><h3>Confident with AI</h3><p>A new practical topic every Saturday, and your next need solved each month.</p><ul><li>Automating repeat work</li><li>New tools as they come out</li><li>Solving new needs on your own</li></ul></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head center"><span class="eyebrow">Three ways to learn</span><h2>Start free. Go as far as you want.</h2></div>
    <div class="ways">
      <div class="way">
        <div class="step">Free</div><h3>Free live class</h3><p class="price-line">₦0</p>
        <ul><li>Tell us your need when you register</li><li>See an AI solution set up live</li><li>Ask your own questions</li></ul>
        <a class="btn btn-ghost" href="free-class/">Register free</a>
      </div>
      <div class="way feature">
        <span class="ribbon">Most complete</span>
        <div class="step">The full journey</div><h3>The Inner Circle</h3><p class="price-line">From ₦10,000 per 3 months</p>
        <ul><li>Your need solved in week one</li><li>A live class every Saturday after that</li><li>Recordings, handouts and tasks</li><li>Members' group and every ebook free</li></ul>
        <a class="btn" href="inner-circle/">Choose your path</a>
      </div>
      <div class="way">
        <div class="step">At your own pace</div><h3>Ebooks</h3><p class="price-line">From ₦2,500 · one free</p>
        <ul><li>One need, one step-by-step ebook</li><li>Copy-paste prompts and templates</li><li>Real naira examples</li></ul>
        <a class="btn btn-ghost" href="store/">Browse the ebooks</a>
      </div>
    </div>
  </div>
</section>

<section class="section dark" id="tracks">
  <div class="mesh"></div>
  <div class="wrap" style="position:relative">
    <div class="sec-head"><span class="eyebrow">Learning paths</span><h2>Pick the path that fits your life</h2><p>Each path starts with the needs people like you have most, then builds the same core AI skills.</p></div>
    <span class="places hidden" data-places></span>
    {TRACKS_HTML(R)}
  </div>
</section>

<section class="section bg-soft">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">Ebooks</span><h2>One need. One ebook.</h2><p>Each ebook solves one specific problem step by step, with copy-paste prompts, naira examples and a template. Start with a free one.</p></div>
    <div class="books" id="home-books"></div>
    <div class="btns"><button class="btn" type="button" data-open-signup>Get the free ebook</button><a class="btn btn-ghost" href="store/">See all 30 ebooks</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">Why learn with us</span><h2>Built for people new to AI</h2></div>
    <div class="mini">
      <div>{ic("target")}<span><b>Your need comes first</b>We solve something real before we teach anything general.</span></div>
      <div>{ic("compass")}<span><b>Plain language</b>No jargon. If you can use WhatsApp, you can follow along.</span></div>
      <div>{ic("phone")}<span><b>Phone-first</b>Everything works on a phone with free apps. A laptop is optional.</span></div>
      <div>{ic("naira")}<span><b>Nigerian examples</b>Prices in naira, local businesses, real situations.</span></div>
      <div>{ic("users")}<span><b>Taught by practitioners</b>Tutors who've trained people in tech for over 4 years and use AI at work every day.</span></div>
      <div>{ic("shield")}<span><b>Safe payments</b>Only through our official Paystack page, with a <span data-c="refundDays">7</span>-day refund.</span></div>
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
        <h2>Tell us your need. Your first class is free.</h2>
        <p>45 minutes, live, on your phone. See an AI solution set up for a real need, and ask your own questions.</p>
        <div class="btns"><a class="btn btn-glow" href="free-class/">Register for the free class</a><a class="btn btn-line" href="audit/">Get a free AI audit</a></div>
      </div>
    </div>
  </div>
</section>
</main>
""" + footer(R, extra_js=f'<script src="assets/js/pages.js?v={VER}"></script><script src="assets/js/catalogue.js?v={VER}"></script><script src="assets/js/store.js?v={VER}"></script>')


def about_page(head, header, footer, R, VER):
    return head("Our approach | Chada Tech", "Chada Tech helps people new to AI get real results: we start with your most urgent need, tailor an AI solution to it, then grow your general AI knowledge step by step.", "about/", R, og_title="Our approach | Chada Tech", og_desc="Start with what you need. Grow into AI.") + '<body data-page="about">\n' + header(R) + f"""
<main id="main">
<section class="phero dark">
  <div class="mesh"></div><div class="gridlines"></div>
  <div class="wrap">
    <span class="pill-tag"><span class="dot"></span>Our vision</span>
    <h1 style="font-size:clamp(2.1rem,7.5vw,3.6rem);max-width:880px">Everyone new to AI should get a real result from it, fast.</h1>
    <p class="sub">Chada Tech takes people who are new to AI and starts with what they need today. We tailor an AI solution to that need, then grow their general AI knowledge step by step, until they can solve the next problem on their own.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="grid grid-2" style="gap:40px;align-items:start">
      <div><span class="eyebrow">Why we exist</span><h2>AI is useful. Most people never get to the useful part.</h2></div>
      <div class="prose">
        <p>Most people meet AI through hype, theory or a long course, and give up before it does anything for them. Small businesses, workers and students in Nigeria have real problems to solve today: customers waiting, posts to make, prices to set, CVs to send, exams to pass.</p>
        <p>So we flip the order. We start with your problem, solve it with AI, and use that win to teach the knowledge behind it. One need at a time, your AI skills grow until AI is simply how you work.</p>
      </div>
    </div>
  </div>
</section>

<section class="section bg-soft">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">How we work</span><h2>Need. Solution. Knowledge. Repeat.</h2></div>
    <div class="approach">
      <div class="ap"><span class="apn">1</span><div class="apic">{ic("target")}</div><h3>Find your need</h3><p>Every learner starts by telling us what's costing them time or money right now. For businesses, our free AI audit maps where AI can help most.</p></div>
      <div class="ap"><span class="apn">2</span><div class="apic">{ic("wrench")}</div><h3>Tailor the solution</h3><p>We set up an AI solution for that need, with free tools, on the learner's own phone.</p></div>
      <div class="ap"><span class="apn">3</span><div class="apic">{ic("growth")}</div><h3>Scale the knowledge</h3><p>We teach the general AI skills behind the solution, so the learner can handle the next need alone.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">Who we help</span><h2>People new to AI, wherever they're starting from</h2></div>
    <div class="ways">
      <div class="way"><div class="step">Business path</div><h3>People who sell or run a business</h3><ul><li>Find more customers</li><li>Content that brings customers</li><li>Know your profit</li></ul><a class="btn btn-ghost" href="{R}join/?track=business">See the Business path</a></div>
      <div class="way"><div class="step">Professional path</div><h3>People who work, or are between jobs</h3><ul><li>Do your job faster</li><li>Stand out with a sharper CV</li><li>Automate repeat work</li></ul><a class="btn btn-ghost" href="{R}join/?track=professional">See the Professional path</a></div>
      <div class="way"><div class="step">Student path</div><h3>Students</h3><ul><li>Study smarter</li><li>Projects done honestly</li><li>Skills employers want</li></ul><a class="btn btn-ghost" href="{R}join/?track=student">See the Student path</a></div>
    </div>
  </div>
</section>

<section class="section bg-soft">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">What we believe</span><h2>Our principles</h2></div>
    <div class="mini">
      <div>{ic("target")}<span><b>Need before theory</b>A real result first. The knowledge sticks because it already paid off.</span></div>
      <div>{ic("compass")}<span><b>Plain language</b>We explain AI the way you'd explain it to a friend.</span></div>
      <div>{ic("phone")}<span><b>Phone-first, free tools</b>No expensive software, no laptop required.</span></div>
      <div>{ic("shield")}<span><b>Honest about AI</b>We teach where AI is wrong too, and how to check it.</span></div>
      <div>{ic("naira")}<span><b>Built for here</b>Nigerian examples, naira prices, WhatsApp-first.</span></div>
      <div>{ic("growth")}<span><b>Grow one need at a time</b>Every solved need adds to what you know.</span></div>
    </div>
  </div>
</section>

<section class="section tight">
  <div class="wrap">
    <div class="audit-band">
      <div><span class="eyebrow" style="color:#8FB0E3">Free AI audit</span><h2>Not sure where AI fits in your business?</h2><p>Tell us how your business runs and the problems you're facing. We audit it and email you a free PDF report: where AI helps most, what to fix first, and a 30-day plan.</p></div>
      <div class="btns"><a class="btn btn-white" href="{R}audit/">Get my free AI audit</a></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="cta-big"><div class="mesh"></div>
      <div style="position:relative">
        <h2>What do you need help with?</h2>
        <p>Tell us when you register for the free class. We'll start there.</p>
        <div class="btns"><a class="btn btn-glow" href="{R}free-class/">Register for the free class</a><a class="btn btn-line" href="{R}inner-circle/">See the Inner Circle</a></div>
      </div>
    </div>
  </div>
</section>
</main>
""" + footer(R, bar=False)
