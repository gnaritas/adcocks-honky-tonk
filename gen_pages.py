#!/usr/bin/env python3
"""gen_pages.py — build template-v2 pages for Adcock's Honky Tonk (t_0a41a1c7, 2026-12-02).
Reuses the header/footer blocks lifted verbatim from index.html so the identical-NAP
footer gate passes by construction. Hand-written: index.html. Clone source:
chai-caafi/gen_pages.py (rustico/ortaya/pho-mai-mai lineage).
Fact discipline (rule 3): every claim sourced to Dec-2026 press — countrynow (Gavin's
announcement quote, IG post, "details to be announced"), whiskeyriff (417 Broadway / Ernest
Tubb history, vibe quote, Country Q106 New Year's quote, record-holders ages 28/30/31/32),
holler.country (Dec 2026, Georgia native, 28). Geo from OpenStreetMap way 633979429
(417 Broadway). No hours/menu/phone published anywhere — none invented."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
ORIGIN = "https://adcocks-honky-tonk-demo.up.railway.app"
BUILT = "2026-12-02"

idx = open(os.path.join(PUB, "index.html"), encoding="utf-8").read()
m = re.search(r"(<header class=\"site\">[\s\S]*?</header>)", idx)
header = m.group(1)
m = re.search(r"(<footer class=\"site\">[\s\S]*?</footer>)", idx)
footer = m.group(1)

def head(title, desc, canonical, og_title, og_desc, ld_blocks):
    ld = "".join(f'<script type="application/ld+json">\n{blk}\n</script>\n' for blk in ld_blocks)
    return f'''<!DOCTYPE html>
<!-- BUILT-{BUILT} -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{ORIGIN}{canonical}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Adcock's Honky Tonk">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{og_desc}">
<meta property="og:url" content="{ORIGIN}{canonical}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
{header}
<main id="main">
{main}
</main>
{footer}
</body>
</html>
'''

MAP_IFRAME = ('<iframe src="https://www.google.com/maps?q=417%20Broadway%2C%20Nashville%2C%20TN&amp;output=embed" '
              'title="Map showing Adcock\'s Honky Tonk at 417 Broadway in Nashville, Tennessee"></iframe>')

def crumb(b):
    return f'<p class="crumbs"><a href="/">Home</a> · {b}</p>'

def bld(name, pos2):
    return json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":f"{ORIGIN}/"},
        {"@type":"ListItem","position":2,"name":name,"item":f"{ORIGIN}/{pos2}"}]}, ensure_ascii=False)

PROVIDER = {"@type":"BarOrPub","name":"Adcock's Honky Tonk","email":"info@adcocksnash.com",
            "address":{"@type":"PostalAddress","streetAddress":"417 Broadway","addressLocality":"Nashville","addressRegion":"TN","addressCountry":"US"}}

def service(name, desc):
    return json.dumps({"@context":"https://schema.org","@type":"Service","name":name,"description":desc,
        "areaServed":{"@type":"City","name":"Nashville","address":{"@type":"PostalAddress","addressRegion":"TN","addressCountry":"US"}},
        "provider":PROVIDER}, ensure_ascii=False)

def infocard(h3):
    return f'''
      <div class="infocard">
        <h3>{h3}</h3>
        <dl>
          <dt>Address</dt><dd>417 Broadway<br>Nashville, TN<br>Lower Broadway — the old Ernest Tubb Record Shop building</dd>
          <dt>Email</dt><dd><a href="mailto:info@adcocksnash.com">info@adcocksnash.com</a></dd>
          <dt>Find online</dt><dd><a href="https://www.instagram.com/adcocksnash/" rel="noopener">Instagram</a> · <a href="https://www.tiktok.com/@adcocksnash" rel="noopener">TikTok</a> · <a href="https://www.facebook.com/adcocksnash" rel="noopener">Facebook</a></dd>
          <dt>Opening</dt><dd>End of December 2026 — a couple of days before New Year's. Opening-week hours to be announced; email the bar to ask.</dd>
        </dl>
      </div>'''

def mapband(h3):
    return '''
<section class="band ink">
  <div class="wrap">
    <div class="mapgrid">
      <div class="mapframe">''' + MAP_IFRAME + '''</div>''' + infocard(h3) + '''
    </div>
  </div>
</section>
'''

pages = {}

# ---- what-to-expect hub ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("What to expect") + '''
    <h1>What to expect.</h1>
    <p class="lead">A western honky tonk, a couple of days before New Year's, in a building that has sold country music for 75 years. Here is everything the bar has published so far — and nothing it hasn't.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="cardgrid">
      <div class="card">
        <h3>Honky-tonk nights</h3>
        <p>Western honky tonk, not a club: songs requested and played by the crowd, Spotify on the wall — in Gavin's own words.</p>
        <a class="go" href="/honky-tonk-nights">Read the nights page →</a>
      </div>
      <div class="card">
        <h3>Opening &amp; New Year's</h3>
        <p>End of December 2026, a couple of days before New Year's — and Gavin plans to be there on New Year's to kick it off.</p>
        <a class="go" href="/opening-new-years">Read the opening page →</a>
      </div>
      <div class="card">
        <h3>Contact the bar</h3>
        <p>Questions about opening nights, the address, or the build-out? Email info@adcocksnash.com or use the contact form.</p>
        <a class="go" href="/contact">Send a note →</a>
      </div>
    </div>
  </div>
</section>

<section class="band ink">
  <div class="wrap">
    <p class="kick">Asked and answered</p>
    <h2>Questions people keep asking</h2>
    <hr class="rule">
    <div class="faq">
      <details open>
        <summary>When does Adcock's Honky Tonk open?</summary>
        <p>End of December 2026. The plan Gavin gave press interviews is a couple of days before New Year's, and he said he'll be there on New Year's to kick it off. The exact night hasn't been announced.</p>
      </details>
      <details>
        <summary>Where exactly is it?</summary>
        <p>417 Broadway on Lower Broadway in downtown Nashville — the building the Ernest Tubb Record Shop called home for the better part of 75 years.</p>
      </details>
      <details>
        <summary>Will there be live bands?</summary>
        <p>Not as many live bands every night as the Broadway clubs. In Gavin's description: Spotify on the wall, a place to request music, and a place to play music.</p>
      </details>
      <details>
        <summary>Who's behind the bar?</summary>
        <p>Gavin Adcock — the 28-year-old country artist behind &quot;Last One To Know&quot; and &quot;Run Your Mouth&quot; — set to become the youngest country artist to own a bar on Broadway.</p>
      </details>
    </div>
  </div>
</section>
''' + mapband("Find the bar")
pages["what-to-expect.html"] = head(
    "What to Expect — Adcock's Honky Tonk, Nashville TN",
    "Everything Adcock's Honky Tonk has published before opening: the western honky-tonk setup, music requests, the end-of-December opening on Lower Broadway, and answers to the questions people keep asking.",
    "/what-to-expect",
    "What to Expect — Adcock's Honky Tonk",
    "Western honky tonk, music requests, opening end of December 2026 at 417 Broadway, Nashville — everything published so far.",
    [json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"What to Expect — Adcock's Honky Tonk","url":f"{ORIGIN}/what-to-expect"}, ensure_ascii=False),
     json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":"When does Adcock's Honky Tonk open?","acceptedAnswer":{"@type":"Answer","text":"End of December 2026. The plan Gavin gave press interviews is a couple of days before New Year's, and he said he'll be there on New Year's to kick it off. The exact night hasn't been announced."}},
        {"@type":"Question","name":"Where exactly is it?","acceptedAnswer":{"@type":"Answer","text":"417 Broadway on Lower Broadway in downtown Nashville — the building the Ernest Tubb Record Shop called home for the better part of 75 years."}},
        {"@type":"Question","name":"Will there be live bands?","acceptedAnswer":{"@type":"Answer","text":"Not as many live bands every night as the Broadway clubs. In Gavin's description: Spotify on the wall, a place to request music, and a place to play music."}},
        {"@type":"Question","name":"Who's behind the bar?","acceptedAnswer":{"@type":"Answer","text":"Gavin Adcock — the 28-year-old country artist behind 'Last One To Know' and 'Run Your Mouth' — set to become the youngest country artist to own a bar on Broadway."}}]}, ensure_ascii=False),
     bld("What to expect","what-to-expect")])

# ---- honky-tonk-nights detail ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Honky-tonk nights") + '''
    <h1>Honky-tonk nights on Broadway.</h1>
    <p class="lead">&ldquo;We're going to have a different vibe then everybody else.&rdquo; Gavin's own description of the room — straight from press interviews — is a western honky tonk, not another Broadway club.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <p class="kick">In Gavin's words</p>
    <h2>The vibe he's describing</h2>
    <hr class="rule">
    <blockquote class="quote">“We're going to have a different vibe then everybody else. It's going to be more western honky tonk than a club vibe. It's not going to have as many live bands every night. It's gonna be like come in and we're going to have Spotify on the wall and we're gonna have a place where you can request music and play music and a lot of different things. So, I'm excited about it.”
      <cite>Gavin Adcock, press interview</cite>
    </blockquote>
  </div>
</section>

<section class="band ink">
  <div class="wrap">
    <p class="kick">Songs the crowd picks</p>
    <h2>Request it. Play it.</h2>
    <hr class="rule">
    <p>The plan leans toward coming in and hearing what the room wants: music on the wall you can request, and a place to play music yourself — rather than a booked band calendar every night. It's a honky tonk where the crowd runs the jukebox decisions, in a building that spent 75 years selling the records.</p>
    <p class="ctas">
      <a class="btn" href="/contact">Ask about opening nights</a>
      <a class="btn-ghost" href="/opening-new-years">Opening &amp; New Year's plans</a>
    </p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <p class="kick">The walls</p>
    <h2>Built in a country-music landmark</h2>
    <hr class="rule">
    <p>417 Broadway is the Ernest Tubb Record Shop's address — the shop ran from the building for the better part of 75 years, closed in 2022, reopened briefly in 2025, and closed again two months later. Whether Adcock's nods to the Record Shop in its theming hasn't been announced. What is confirmed: the address, the honky-tonk flag, and December.</p>
  </div>
</section>
''' + mapband("The address")
pages["honky-tonk-nights.html"] = head(
    "Honky-Tonk Nights on Broadway — Adcock's Honky Tonk, Nashville TN",
    "Adcock's Honky Tonk plans western honky-tonk nights on Lower Broadway, Nashville: fewer live bands every night, Spotify on the wall, music you request and play yourself.",
    "/honky-tonk-nights",
    "Honky-Tonk Nights on Broadway",
    "Western honky tonk, not a club — music requests, Spotify on the wall, at 417 Broadway, Nashville.",
    [service("Honky-Tonk Nights on Broadway","Western honky-tonk nights with crowd-requested music at Adcock's Honky Tonk, 417 Broadway, Nashville TN."),
     bld("Honky-tonk nights","honky-tonk-nights")])

# ---- opening-new-years detail ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Opening &amp; New Year's") + '''
    <h1>Opening week &amp; New Year's.</h1>
    <p class="lead">End of December 2026 — a couple of days before New Year's, with Gavin there for New Year's to kick it off. The plan, in his words, as the bar announced it.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <p class="kick">The plan, as announced</p>
    <h2>A couple of days before New Year's</h2>
    <hr class="rule">
    <blockquote class="quote">“It's gonna open up a couple days before New Year's, then I'm gonna be there on New Year's and kick it off.”
      <cite>Gavin Adcock, on Country Q106</cite>
    </blockquote>
    <p>The official announcement put it plainly: &ldquo;Nashville's newest honky tonk arrives December 2026, brought to you by Gavin Adcock. Officially the youngest country artist to own a Broadway bar… see y'all soon.&rdquo; Opening-week hours and the exact first night haven't been announced — the bar says more details are coming shortly.</p>
  </div>
</section>

<section class="band ink">
  <div class="wrap">
    <p class="kick">The record book</p>
    <h2>Youngest to own a bar on Broadway</h2>
    <hr class="rule">
    <p>At 28, Gavin is set to take the record for youngest country artist to own a bar on Broadway. The record has been held since Post Malone opened at 30; Morgan Wallen was 31 and Lainey Wilson 32 when their Broadway bars opened. The Georgia native — the artist behind &ldquo;Last One To Know&rdquo; and &ldquo;Run Your Mouth&rdquo; — is bringing his own name over the door of the old Ernest Tubb Record Shop.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <p class="kick">Still to come</p>
    <h2>Details are on the way</h2>
    <hr class="rule">
    <p>First-night date, opening-week hours, and everything else are expected to be announced soon, per the bar's announcements. Want the word the moment it lands, or have a question about the opening? Email the bar — a person reads it.</p>
    <p class="ctas">
      <a class="btn" href="/contact">Email the bar</a>
      <a class="btn-ghost" href="/honky-tonk-nights">The honky-tonk-nights plan</a>
    </p>
  </div>
</section>
''' + mapband("Find the bar")
pages["opening-new-years.html"] = head(
    "Opening Week & New Year's — Adcock's Honky Tonk, Nashville TN",
    "Adcock's Honky Tonk opens on Lower Broadway, Nashville at the end of December 2026 — a couple of days before New Year's, with Gavin Adcock there for New Year's night.",
    "/opening-new-years",
    "Opening Week & New Year's — Adcock's Honky Tonk",
    "Opening end of December 2026 on Broadway, Nashville — Gavin there for New Year's. Details coming.",
    [service("Opening Week & New Year's at Adcock's Honky Tonk","End-of-December 2026 opening week, with Gavin Adcock on hand for New Year's night, at 417 Broadway, Nashville TN."),
     bld("Opening &amp; New Year's","opening-new-years")])

# ---- contact ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Contact") + '''
    <h1>Contact the bar.</h1>
    <p class="lead">Opening-week details are still on the way — ask about opening nights, the address, anything. Email <a href="mailto:info@adcocksnash.com">info@adcocksnash.com</a> or use the form. A person reads every message.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <h2>Send a note</h2>
    <hr class="rule">
    <form class="cform" action="/contact" method="post">
      <label>Your name <input type="text" name="name" maxlength="120" required></label>
      <label>Phone (optional) <input type="tel" name="phone" maxlength="60"></label>
      <label>Email (optional) <input type="email" name="email" maxlength="120"></label>
      <label>Message <textarea name="message" maxlength="4000" required></textarea></label>
      <p class="formnote">Just name + message — phone and email are for us to get back to you. Nothing else is collected.</p>
      <p><button class="btn" type="submit">Send it</button></p>
    </form>
  </div>
</section>
''' + mapband("The bar")
pages["contact.html"] = head(
    "Contact — Adcock's Honky Tonk, 417 Broadway, Nashville TN",
    "Contact Adcock's Honky Tonk before opening: email info@adcocksnash.com or send the bar a note. 417 Broadway, Lower Broadway, Nashville, Tennessee.",
    "/contact",
    "Contact — Adcock's Honky Tonk",
    "Email info@adcocksnash.com or send the bar a note. 417 Broadway, Nashville.",
    [json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"Contact — Adcock's Honky Tonk","url":f"{ORIGIN}/contact"}, ensure_ascii=False),
     PROVIDER and json.dumps({"@context":"https://schema.org","@type":"ContactPage","mainEntity":PROVIDER,"url":f"{ORIGIN}/contact"}, ensure_ascii=False),
     bld("Contact","contact")])

# ---- privacy ----
main = '''
<section class="pagehero">
  <div class="wrap">
    ''' + crumb("Privacy") + '''
    <h1>Privacy policy.</h1>
    <p class="lead">Short version: the contact form sends your note to the bar. No trackers, no cookies, nothing sold. This page is shorter than most.</p>
  </div>
</section>

<section class="band">
  <div class="wrap prose">
    <h3>What the form collects</h3>
    <p>When you send the contact form, the bar receives your name and message — plus phone and email if you choose to fill them in, so it can reply. That's the whole list. The message is kept until it's answered, then it's just email history.</p>
    <h3>Hosting</h3>
    <p>This site is hosted on Railway, so basic server logs (IP address, requested page, browser string) exist the way they exist for every website. Demo-stage server headers also tell search engines not to index these pages; that flips when the site goes to its permanent home.</p>
    <h3>Analytics and ads</h3>
    <p>No third-party trackers, no cookies set by this site, no advertising scripts, no mailing list signups. Nothing is shared, sold, or piped to an analytics company.</p>
    <h3>Questions</h3>
    <p>Write to <a href="mailto:info@adcocksnash.com">info@adcocksnash.com</a> — a person reads it. If anything here changes, this page and its date change with it.</p>
    <p class="fine">Effective {BUILT}.</p>
  </div>
</section>
'''.replace("{BUILT}", BUILT)
pages["privacy.html"] = head(
    "Privacy Policy — Adcock's Honky Tonk, Nashville TN",
    "Plain-words privacy for the Adcock's Honky Tonk website — what the contact form collects, and the fact that no trackers or cookies are set. Adcock's Honky Tonk, Nashville, Tennessee.",
    "/privacy",
    "Privacy Policy — Adcock's Honky Tonk",
    "Name + message go to the bar and nowhere else. No trackers, no cookies, nothing sold.",
    [json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"Privacy Policy — Adcock's Honky Tonk","url":f"{ORIGIN}/privacy"}, ensure_ascii=False), bld("Privacy","privacy")])

# ---- 404 ----
main = '''
<section class="utilband">
  <div class="wrap">
    <h1>That page isn't on the block.</h1>
    <p>Head back to the home page, see what to expect, or email the bar — info@adcocksnash.com.</p>
    <p class="ctas">
      <a class="btn" href="/">Home</a>
      <a class="btn-ghost" href="/what-to-expect">What to expect</a>
      <a class="btn-ghost" href="/contact">Contact</a>
    </p>
  </div>
</section>
'''
pages["404.html"] = head(
    "Page not found — Adcock's Honky Tonk, Nashville TN",
    "That page isn't here — head back to the Adcock's Honky Tonk home page or what to expect. A western honky tonk opening on Broadway, Nashville.",
    "/404",
    "Page not found — Adcock's Honky Tonk",
    "That page isn't here — head back to the home page or what to expect, or email the bar.",
    [])

# ---- thanks ----
main = '''
<section class="utilband">
  <div class="wrap">
    <h1>Message sent — thank you.</h1>
    <p>Your note is on its way to the bar. Expect a reply when you can get one — or email info@adcocksnash.com and write direct.</p>
    <p class="ctas">
      <a class="btn" href="/">Back to the home page</a>
      <a class="btn-ghost" href="/what-to-expect">See what to expect</a>
    </p>
  </div>
</section>
'''
pages["thanks.html"] = head(
    "Message sent — Adcock's Honky Tonk, Nashville TN",
    "Your message is on its way to Adcock's Honky Tonk on Lower Broadway, Nashville. Email info@adcocksnash.com to write direct.",
    "/thanks",
    "Message sent — Adcock's Honky Tonk",
    "Thanks for writing — the bar will get back to you when it can.",
    [])

for fname, html in pages.items():
    out = os.path.join(PUB, fname)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", fname, os.path.getsize(out), "B")

# ---- sitemap + robots ----
loc_paths = ["/", "/what-to-expect", "/honky-tonk-nights", "/opening-new-years", "/contact", "/privacy", "/thanks"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for p in loc_paths:
    sm += f'  <url><loc>{ORIGIN}{p}</loc><lastmod>{BUILT}</lastmod></url>\n'
sm += "</urlset>\n"
open(os.path.join(PUB, "sitemap.xml"), "w").write(sm)
open(os.path.join(PUB, "robots.txt"), "w").write(
    f"User-agent: *\nDisallow: /open\nDisallow: /pixel.gif\nSitemap: {ORIGIN}/sitemap.xml\n")
print("wrote sitemap.xml + robots.txt")
