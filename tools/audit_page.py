"""Free AI audit page (/audit/) and its thank-you page."""

def chips(name, items, kind="checkbox", required=False):
    req = ' data-req="1"' if required else ""
    return f'<div class="chips" data-group="{name}"{req}>' + "".join(
        f'<label class="chipbox"><input type="{kind}" name="{name}" value="{v}"><span>{t}</span></label>' for v, t in items) + "</div>"

CHANNELS = [("shop", "Physical shop or office"), ("whatsapp", "WhatsApp"), ("instagram", "Instagram"), ("facebook", "Facebook"), ("tiktok", "TikTok"), ("website", "Website"), ("marketplace", "Jumia, Konga or other marketplaces"), ("referrals", "Word of mouth")]
TASKS = [("customers", "Replying to customers"), ("content", "Creating posts and adverts"), ("records", "Keeping sales and expense records"), ("pricing", "Working out prices and costs"), ("stock", "Tracking stock"), ("payments", "Invoices and chasing payments"), ("documents", "Proposals, letters and documents"), ("staff", "Training or managing staff"), ("hiring", "Hiring people"), ("delivery", "Deliveries and logistics"), ("research", "Planning and research")]
TOOLS = [("whatsapp-business", "WhatsApp Business"), ("sheets", "Excel or Google Sheets"), ("canva", "Canva"), ("pos", "POS or inventory app"), ("accounting", "Accounting app"), ("chatgpt", "ChatGPT, Gemini or Meta AI"), ("none", "Pen and paper mostly")]
GOALS = [("customers", "Get more customers"), ("profit", "Make more profit"), ("time", "Save time"), ("organise", "Get organised"), ("team", "Build a team that runs well"), ("launch", "Launch something new")]

def audit_pages(head, header, footer, consent, HONEYPOT, PHONE_FIELD, VER, CHECK_SVG):
    R = "../"
    phone = PHONE_FIELD.replace('placeholder="0801 234 5678" required>', 'placeholder="0801 234 5678">').replace("WhatsApp number</label>", 'WhatsApp number <span class="opt">(optional)</span></label>')
    audit = head("Free AI audit for your business | Chada Tech", "Tell us about your business and the problems you face. We audit it and email you a free PDF report showing where AI can help most, and what to do first.", "audit/", R,
                 og_title="Free AI audit: where can AI help your business?", og_desc="Tell us your business and your problems. Get a free PDF report by email showing where AI helps most and what to do first.") + '<body data-page="audit" data-no-welcome>\n' + header(R) + f"""
<main id="main">
<section class="phero dark">
  <div class="mesh"></div><div class="gridlines"></div>
  <div class="wrap">
    <div class="grid grid-2" style="align-items:center;gap:40px">
      <div>
        <span class="pill-tag"><span class="dot"></span>Free · About 5 minutes · PDF report by email</span>
        <h1 style="font-size:clamp(2rem,7vw,3.2rem)">Where can AI help your business?</h1>
        <p class="sub">Tell us how your business runs and the problems you're facing. We audit it and email you a personal PDF report: where AI is useful for you, what to fix first, and a simple 30-day plan.</p>
        <div class="btns"><a class="btn btn-glow" href="#start">Start my free audit</a></div>
      </div>
      <div class="audit-preview" aria-hidden="true">
        <div class="ap-top"><small>YOUR AI OPPORTUNITY AUDIT</small><b>Where AI can help your business</b></div>
        <div class="ap-score"><span>78</span>/100 <em>AI opportunity score</em></div>
        <div class="ap-bars">
          <div><span>Customers and sales</span><i style="--w:86%"></i></div>
          <div><span>Marketing and content</span><i style="--w:74%"></i></div>
          <div><span>Money and records</span><i style="--w:62%"></i></div>
          <div><span>Operations</span><i style="--w:45%"></i></div>
        </div>
        <div class="ap-foot">Top opportunities · Your problems solved · 30-day plan</div>
      </div>
    </div>
  </div>
</section>

<section class="section tight">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">How it works</span><h2>Three steps to your audit</h2></div>
    <div class="weeks">
      <div class="week"><span class="wk">Step 1</span><h3>Tell us about your business</h3><p>What you sell, how you sell, and the work that takes your time.</p></div>
      <div class="week"><span class="wk">Step 2</span><h3>Tell us your problems</h3><p>In your own words. The more you share, the more useful your report.</p></div>
      <div class="week"><span class="wk">Step 3</span><h3>Get your report by email</h3><p>We audit your answers and send your PDF report, usually within a few hours.</p></div>
    </div>
  </div>
</section>

<section class="section bg-soft" id="start">
  <div class="wrap" style="max-width:760px">
    <form class="form-card audit-form" id="audit-form" novalidate>
      <div class="a-progress"><i></i></div>
      <div class="step-count" data-stepcount>Step 1 of 4</div>
      <div class="form-alert" role="alert"></div>

      <fieldset class="a-step" data-step="1">
        <legend class="a-title">Your business</legend>
        <div class="field"><label for="business_name">Business name</label><input id="business_name" type="text" name="business_name" maxlength="100" required placeholder="e.g. Ada's Kitchen"><div class="err-msg">Enter your business name.</div></div>
        <div class="field"><label for="industry">Industry</label>
          <select id="industry" name="industry" required><option value="">Choose one</option>
          <option>Fashion and beauty</option><option>Food and drinks</option><option>Retail and provisions</option><option>Health and pharmacy</option><option>Salon, spa or barbing</option><option>Education and training</option><option>Professional services</option><option>Real estate</option><option>Logistics and delivery</option><option>Events and media</option><option>Agriculture</option><option>Manufacturing</option><option>Tech and digital</option><option>Other</option></select><div class="err-msg">Choose your industry.</div></div>
        <div class="field"><label for="sells">What do you sell or do?</label><input id="sells" type="text" name="sells" maxlength="200" required placeholder="e.g. small chops and catering for events in Lagos"><div class="err-msg">Tell us what you sell or do.</div></div>
        <div class="grid grid-2" style="gap:0 16px">
          <div class="field"><label for="years">How long in business?</label><select id="years" name="years"><option value="">Choose</option><option value="idea">Not started yet</option><option value="<1">Under 1 year</option><option value="1-3">1 to 3 years</option><option value="3-10">3 to 10 years</option><option value="10+">Over 10 years</option></select></div>
          <div class="field"><label for="team_size">Team size</label><select id="team_size" name="team_size"><option value="1">Just me</option><option value="2-5">2 to 5 people</option><option value="6-20">6 to 20 people</option><option value="21+">More than 20</option></select></div>
        </div>
        <div class="field"><span class="legend">Where do you sell or meet customers? <span class="opt">(pick all that apply)</span></span>{chips("channels", CHANNELS)}</div>
      </fieldset>

      <fieldset class="a-step" data-step="2" hidden>
        <legend class="a-title">How you work</legend>
        <div class="field"><span class="legend">Which jobs take most of your time? <span class="opt">(pick all that apply)</span></span>{chips("tasks", TASKS)}</div>
        <div class="field"><label for="admin_hours">Hours a week on admin and repeat work</label><select id="admin_hours" name="admin_hours"><option value="">Choose</option><option value="0-5">Under 5 hours</option><option value="5-10">5 to 10 hours</option><option value="10-20">10 to 20 hours</option><option value="20+">More than 20 hours</option></select></div>
        <div class="field"><span class="legend">Tools you use now <span class="opt">(pick all that apply)</span></span>{chips("tools", TOOLS)}</div>
        <div class="field"><span class="legend">Have you used AI before?</span>{chips("ai_use", [("never", "Never"), ("tried", "Tried it once or twice"), ("sometimes", "Sometimes"), ("daily", "Almost every day")], "radio")}</div>
      </fieldset>

      <fieldset class="a-step" data-step="3" hidden>
        <legend class="a-title">Your problems</legend>
        <div class="field"><label for="problems">What problems is your business facing right now?</label>
          <textarea id="problems" name="problems" rows="6" minlength="10" maxlength="2000" required placeholder="Write them in your own words. One per line is great. e.g.&#10;Sales have been slow since September.&#10;I spend hours replying the same questions on WhatsApp.&#10;I don't know if I'm making profit."></textarea>
          <div class="hint">Be as specific as you can. This is the heart of your audit.</div><div class="err-msg">Tell us at least one problem (a sentence or two).</div></div>
        <div class="field"><span class="legend">Your main goal for the next 3 months</span>{chips("goal", GOALS, "radio")}</div>
        <div class="field"><label for="wish">If AI could fix one thing in your business tomorrow, what would it be? <span class="opt">(optional)</span></label><input id="wish" type="text" name="wish" maxlength="300"></div>
      </fieldset>

      <fieldset class="a-step" data-step="4" hidden>
        <legend class="a-title">Where should we send your report?</legend>
        <div class="field"><label for="full_name">Your name</label><input id="full_name" type="text" name="full_name" autocomplete="name" maxlength="80" required><div class="err-msg">Please enter your name.</div></div>
        <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" maxlength="120" required><div class="hint">Your PDF report goes here. Check spam if you don't see it.</div><div class="err-msg">Enter a valid email so we can send your report.</div></div>
        {phone}
        <label class="check"><input type="checkbox" name="consent_privacy" required> <span>I agree to Chada Tech using my answers to prepare my audit and contact me about it, as explained in the <a href="{R}privacy/" target="_blank">Privacy notice</a>. My answers may be processed by an AI service to write the report.</span></label>
        <label class="check"><input type="checkbox" name="consent_updates"> <span>Send me free AI tips and class updates. I can stop any time.</span></label>
        {HONEYPOT}
      </fieldset>

      <div class="a-nav">
        <button class="btn btn-ghost" type="button" data-back hidden>Back</button>
        <button class="btn" type="button" data-next>Next</button>
        <button class="btn" type="submit" hidden>Get my free AI audit</button>
      </div>
      <p class="small mt2 mb0">Free. No payment. Your answers stay private to the Chada Tech team.</p>
    </form>
  </div>
</section>

<section class="section tight">
  <div class="wrap narrow">
    <div class="sec-head"><span class="eyebrow">Questions</span><h2>About the audit</h2></div>
    <details class="faq-item"><summary>Is it really free?</summary><p>Yes. The audit and the PDF report are free. If you want help setting up what the report suggests, you can join a free class or the Inner Circle, but you don't have to.</p></details>
    <details class="faq-item"><summary>How long until I get my report?</summary><p>We take time to audit your answers properly, so it usually arrives within a few hours by email. Check your spam folder if you don't see it.</p></details>
    <details class="faq-item"><summary>I don't know anything about AI. Is this for me?</summary><p>Yes. That's exactly who it's for. The report is in plain English and suggests free tools you can use on your phone.</p></details>
    <details class="faq-item"><summary>What happens to my answers?</summary><p>They're used to prepare your audit and kept private to the Chada Tech team. An AI service may help write your report. See our <a href="{R}privacy/">Privacy notice</a>.</p></details>
  </div>
</section>
</main>
""" + footer(R, bar=False, extra_js=f'<script src="{R}assets/js/audit.js?v={VER}"></script>')

    R2 = "../../"
    thanks = head("Your audit is on its way | Chada Tech", "Your AI audit request was received.", "thanks/audit/", R2, noindex=True) + '<body data-page="thanks-audit" data-no-welcome>\n' + header(R2) + f"""
<main id="main">
<section class="section bg-soft">
  <div class="wrap narrow center">
    <div class="tick">{CHECK_SVG}</div>
    <h1 style="font-size:clamp(2rem,7vw,3rem)">Your audit is on its way</h1>
    <p class="lead">We're auditing your business now. Your PDF report will arrive at <b data-audit-email>your email</b>, usually within a few hours. Check your spam folder if you don't see it.</p>
    <div class="details-card" style="text-align:left;background:#fff">
      <h3 style="margin-top:0">What's in your report</h3>
      <ul class="ticks mb0">
        <li>Your AI opportunity score, and where AI can help each part of your business</li>
        <li>Your top AI opportunities, with free tools and a first step for each</li>
        <li>Our suggestions for the problems you told us about</li>
        <li>A simple 30-day plan to get started</li>
      </ul>
    </div>
    <div class="cta-card" style="text-align:left">
      <h3>Don't wait: see it solved live</h3>
      <p style="color:#D6E2F5">Join our free live class and we'll show you how to set up AI for needs like yours, step by step.</p>
      <div class="btns"><a class="btn btn-white" href="{R2}free-class/">Save a free seat</a><a class="btn btn-ghost" style="color:#fff;border-color:rgba(255,255,255,.5)" href="#" data-c-href="whatsappCommunityLink" target="_blank" rel="noopener">Follow our WhatsApp channel</a></div>
    </div>
  </div>
</section>
</main>
""" + footer(R2, bar=False, extra_js=f'<script src="{R2}assets/js/audit.js?v={VER}"></script>')
    return audit, thanks
