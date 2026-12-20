#!/usr/bin/env python3
"""Generates the static Kwick Graphics site into ./public (flat HTML, relative links)."""
import os, shutil, html, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "public")
SITE_URL = os.environ.get("SITE_URL", "").rstrip("/")  # e.g. https://www.kwickgraphics.com ; blank = relative URLs

EMAIL = "kwickdraw@gmail.com"
PHONE_DISPLAY = "715-614-2158"
PHONE_TEL = "+17156142158"
GFORM = "https://docs.google.com/forms/d/e/1FAIpQLSeaMpl8SRxQopRapccztGjCIGvWt0rR8MQJWftKTtss4-42Ng/viewform"
REVIEW = "https://g.page/r/CXoh_HWpmhqQEB0/review"
KOZY = "https://kozychaos.com"
TAG = "No Junk, Just Good Dern Ideas."
AREAS = ["Wausau", "Weston", "Stevens Point", "Rhinelander", "Eagle River", "Merrill", "Mosinee", "Marshfield"]

NAV = [("index.html", "Home"), ("services.html", "Services"), ("portfolio.html", "Portfolio"),
       ("pricing.html", "Pricing"), ("about.html", "About")]
SERVICES = [
    ("logo-design.html", "Logo Design", "Original logos built to work on a card, a sign, a shirt, and a screen.",
     '<path d="M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.5 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/>'),
    ("print-signs.html", "Print & Signs", "Business cards, flyers, brochures, posters, yard signs, and aluminum signs.",
     '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M12 16v5M8 21h8"/>'),
    ("decals-banners.html", "Decals & Banners", "Vinyl and reflective decals, stickers, vinyl banners, roll-up banners, and vehicle wraps.",
     '<path d="M4 5h16v11H4z"/><path d="M4 5l4 4M20 5l-4 4M8 20l2-4M16 20l-2-4"/>'),
    ("ai-art-to-vector.html", "AI Art to Vector", "Your AI image hand-redrawn into clean, print-ready vector files.",
     '<path d="M4 18C7 6 11 6 12 12s5 6 8-6"/><circle cx="4" cy="18" r="1.6"/><circle cx="20" cy="6" r="1.6"/>'),
]
def icon(p): return f'<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

LOGOS = [("pro-irrigation","Pro Irrigation"),("napa-mosinee","NAPA Mosinee"),("pro-air-photography","Pro Air Photography"),
 ("point-blank-outfitters","Point Blank Outfitters"),("gorilla-stix","Gorilla Stix"),("fighting-squirrel","Fighting Squirrel"),
 ("in-balance-chiropractic","In Balance Chiropractic"),("cliff-lake-resorts","Cliff Lake Resorts"),("beauty-by-v","Beauty by V"),
 ("bowhunting-freaks","Bowhunting Freaks"),("elderon-truck-equipment","Elderon Truck & Equipment"),
 ("fde-general-contractor","FDE General Contractor"),("koo-coos-nest-comedy-club","Koo Coos Nest Comedy Club"),("copperhead-band","Copperhead Band")]

def esc(s): return html.escape(s, quote=True)
def absu(path): return f"{SITE_URL}/{path}" if SITE_URL else path

def head(fname, title, desc, h1_img=None):
    full = f"{title} | Kwick Graphics" if fname != "index.html" else "Kwick Graphics | Logo Design, Print & Signs in Central Wisconsin"
    url = absu("" if fname == "index.html" else fname)
    canon = f'<link rel="canonical" href="{url}">\n' if SITE_URL else ""
    ogurl = f'<meta property="og:url" content="{url}">\n' if SITE_URL else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#000000">
{canon}<meta property="og:type" content="website">
<meta property="og:site_name" content="Kwick Graphics">
<meta property="og:title" content="{esc(full)}">
<meta property="og:description" content="{esc(desc)}">
{ogurl}<meta property="og:image" content="{absu('assets/og-image.jpg')}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Kwick Graphics: No Junk, Just Good Dern Ideas.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(full)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{absu('assets/og-image.jpg')}">
<link rel="icon" type="image/png" href="assets/favicon-64.png">
<link rel="apple-touch-icon" href="assets/logo-k-192.png">
<link rel="preload" href="fonts/roboto-condensed.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/style.css">
{ld_json()}
</head>
'''

def ld_json():
    import json
    d = {"@context":"https://schema.org","@type":"ProfessionalService","name":"Kwick Graphics",
         "description":"Logo design, print, signs, decals, banners, and AI-art-to-vector services for central Wisconsin and clients nationwide.",
         "telephone":PHONE_TEL,"email":EMAIL,"slogan":TAG,"foundingDate":"2010",
         "areaServed":AREAS,"openingHours":"Mo-Th 09:00-17:00","sameAs":[KOZY]}
    if SITE_URL: d["url"] = SITE_URL + "/"
    return '<script type="application/ld+json">' + json.dumps(d) + '</script>'

def header(fname):
    links = ""
    for f, label in NAV:
        cur = ' aria-current="page"' if (f == fname or (f == "services.html" and fname in [s[0] for s in SERVICES])) else ""
        links += f'<a href="{"/" if f == "index.html" else f}"{cur}>{label}</a>'
    cur = ' aria-current="page"' if fname == "contact.html" else ""
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="/" aria-label="Kwick Graphics home"><img src="assets/logo-k-192.png" width="44" height="44" alt=""><span>Kwick Graphics</span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span></span><span></span><span></span></button>
    <nav id="nav" class="nav" aria-label="Main">{links}<a class="btn btn-sm" href="contact.html"{cur}>Get a Quote</a></nav>
  </div>
</header>
<main id="main">
'''

def footer():
    areas = ", ".join(AREAS)
    svc = "".join(f'<li><a href="{f}">{l}</a></li>' for f, l, _, _ in SERVICES)
    return f'''</main>
<footer class="site-footer">
  <div class="wrap fgrid">
    <div>
      <a class="brand" href="/"><img src="assets/logo-k-192.png" width="52" height="52" alt=""><span>Kwick Graphics</span></a>
      <p class="tag">{TAG}</p>
      <p class="muted">Logo design, print, signs, decals, and banners. Based in Rothschild, Wisconsin, serving central Wisconsin and clients nationwide.</p>
      <p class="badge-vet">Veteran-owned small business</p>
    </div>
    <div>
      <h3>Services</h3>
      <ul class="plain">{svc}<li><a href="pricing.html">Pricing</a></li><li><a href="portfolio.html">Portfolio</a></li></ul>
    </div>
    <div>
      <h3>Contact</h3>
      <ul class="plain">
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li class="muted">Mon&ndash;Thu 9 AM&ndash;5 PM<br>Fri by appointment</li>
        <li><a href="contact.html">Get a quote</a></li>
        <li><a href="{REVIEW}" rel="noopener">Leave a Google review</a></li>
      </ul>
    </div>
    <div>
      <h3>Service area</h3>
      <p class="muted">{areas}, and nearby central Wisconsin. Remote clients welcome nationwide.</p>
      <h3>Sister brand</h3>
      <p><a href="{KOZY}" rel="noopener">KozyChaos: hand-drawn art &amp; apparel</a></p>
    </div>
  </div>
  <div class="wrap legal">&copy; 2026 Kwick Graphics. All rights reserved.</div>
</footer>
<script src="js/site.js" defer></script>
</body>
</html>
'''

def cta(title="Ready to get started?", text=None):
    text = text or f"Tell me what you need and I&rsquo;ll put together a quote. I&rsquo;ll email you back within 2 business days."
    return f'''<section class="cta">
  <div class="wrap cta-in">
    <div><h2>{title}</h2><p>{text}</p></div>
    <div class="cta-btns"><a class="btn btn-dark" href="contact.html">Get a Quote</a><a class="btn btn-outline-dark" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
  </div>
</section>
'''

def subnav(active):
    items = "".join(f'<a href="{f}"{" aria-current=\"page\"" if f==active else ""}>{l}</a>' for f, l, _, _ in SERVICES)
    return f'<nav class="subnav wrap" aria-label="Services">{items}</nav>'

def page_hero(h1, lead, eyebrow=None):
    eb = f'<p class="eyebrow">{eyebrow}</p>' if eyebrow else ""
    return f'''<section class="page-hero halftone"><div class="wrap">{eb}<h1>{h1}</h1><p class="lead">{lead}</p></div></section>
'''

pages = {}

# ---------------- HOME ----------------
cards = "".join(f'''<a class="card svc" href="{f}">{icon(i)}<h3>{l}</h3><p>{d}</p><span class="more">Learn more &rarr;</span></a>''' for f, l, d, i in SERVICES)
thumbs = "".join(f'<figure><img src="assets/{s}.webp" alt="{n} logo designed by Kwick Graphics" loading="lazy" width="600" height="265"></figure>' for s, n in LOGOS[:8])
pages["index.html"] = (head("index.html", "Kwick Graphics",
    "Kwick Graphics designs bold logos, business cards, signs, decals, banners, and print-ready vector art for Wausau, central Wisconsin, and clients nationwide. No Junk, Just Good Dern Ideas.")
  + header("index.html") + f'''
<section class="hero halftone">
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow">Graphic design &amp; print &middot; Rothschild, Wisconsin</p>
      <h1>Bold logos and graphics that make your brand <span class="gold">stand out</span>.</h1>
      <p class="lead">Hi, I&rsquo;m Martin. I&rsquo;ve been running Kwick Graphics since 2010, serving Wausau, Weston, Mosinee, central Wisconsin, and clients nationwide. {TAG}</p>
      <div class="btn-row"><a class="btn" href="contact.html">Get a Quote</a><a class="btn btn-outline" href="portfolio.html">See the Portfolio</a></div>
      <ul class="trust">
        <li>Designing since 2010</li><li>Work directly with Martin</li><li>You own your final logo files</li><li>Quote reply within 2 business days</li>
      </ul>
    </div>
    <div class="hero-art"><img src="assets/logo-k.png" width="450" height="450" alt="Kwick Graphics K logo" fetchpriority="high"></div>
  </div>
</section>

<section class="section"><div class="wrap">
  <div class="sec-head"><p class="eyebrow">What I can do for you</p><h2>Design, print, and signs under one roof</h2></div>
  <div class="grid4">{cards}</div>
</div></section>

<section class="section alt"><div class="wrap split">
  <div>
    <p class="eyebrow">Why Kwick Graphics</p>
    <h2>One designer, from first idea to finished piece</h2>
    <p>You work directly with me, Martin, from the first sketch to the final file. You own your final logo files, and I can help keep your logo, print, signs, decals, and banners looking consistent.</p>
    <p>Send a quote request and I&rsquo;ll email you back within 2 business days.</p>
    <div class="btn-row"><a class="btn" href="about.html">About Martin</a><a class="btn btn-outline" href="pricing.html">See Pricing</a></div>
  </div>
  <div class="photo"><img src="assets/martin.webp" width="600" height="758" alt="Martin Kwick, owner and graphic designer at Kwick Graphics" loading="lazy"></div>
</div></section>

<section class="section"><div class="wrap">
  <div class="sec-head"><p class="eyebrow">Recent work</p><h2>Logos designed by Kwick Graphics</h2></div>
  <div class="thumbs">{thumbs}</div>
  <p class="center"><a class="btn btn-outline" href="portfolio.html">View the full portfolio</a></p>
</div></section>

<section class="section alt"><div class="wrap split rev">
  <div class="kozy-logo"><img src="assets/kozychaos-logo.webp" width="450" height="440" alt="KozyChaos hand-drawn art and apparel logo" loading="lazy"></div>
  <div>
    <p class="eyebrow">Want hand-drawn goodies?</p>
    <h2>Check out KozyChaos</h2>
    <p>My hand-drawn art and apparel line: made-to-order designs for festivals, outdoor adventures, and everyday wear.</p>
    <a class="btn btn-outline" href="{KOZY}" rel="noopener">Shop KozyChaos</a>
  </div>
</div></section>

<section class="section"><div class="wrap areas-strip">
  <div><p class="eyebrow">Service area</p><h2>Serving central Wisconsin</h2>
  <p>{", ".join(AREAS)}, and the surrounding area, plus remote clients nationwide.</p></div>
  <div class="hours-card"><h3>Hours</h3><p>Monday&ndash;Thursday<br><strong>9 AM &ndash; 5 PM</strong></p><p>Friday<br><strong>By appointment</strong></p></div>
</div></section>
''' + cta() + footer())

# ---------------- SERVICES HUB ----------------
pages["services.html"] = (head("services.html", "Services",
    "Logo design, business cards, signs, decals, banners, stickers, vehicle wraps, and AI-art-to-vector conversion from Kwick Graphics in central Wisconsin.")
  + header("services.html") + page_hero("Services", "Everything your brand needs to look sharp, from the first logo sketch to the finished sign, decal, or banner.", "What I do")
  + f'''<section class="section"><div class="wrap">
  <div class="grid2">
  <a class="card svc" href="logo-design.html">{icon(SERVICES[0][3])}<h3>Logo Design</h3><p>Original logos for startups and small businesses. 3&ndash;4 concepts, revisions, and final files in vector and pixel formats. Packages from $400.</p><span class="more">Logo design details &rarr;</span></a>
  <a class="card svc" href="print-signs.html">{icon(SERVICES[1][3])}<h3>Print &amp; Signs</h3><p>Business cards, flyers, brochures, posters, yard signs, and aluminum signs, designed to match your brand and ready for print.</p><span class="more">Print &amp; signs details &rarr;</span></a>
  <a class="card svc" href="decals-banners.html">{icon(SERVICES[2][3])}<h3>Decals &amp; Banners</h3><p>Vinyl and reflective decals, stickers, vinyl banners, roll-up banners, and vehicle wraps for events, businesses, and job sites.</p><span class="more">Decals &amp; banners details &rarr;</span></a>
  <a class="card svc" href="ai-art-to-vector.html">{icon(SERVICES[3][3])}<h3>AI Art to Vector</h3><p>Midjourney, ChatGPT, or Canva AI image that falls apart in print? I redraw it by hand into clean vector and print-ready files.</p><span class="more">AI art to vector details &rarr;</span></a>
  </div>
  <div class="note"><h3>Not sure what you need?</h3><p>Tell me about your project and I&rsquo;ll point you in the right direction. Print, signs, decals, banners, and wraps are quoted per project based on size, material, quantity, and deadline.</p><a class="btn" href="contact.html">Get a Quote</a></div>
</div></section>
''' + cta() + footer())

# ---------------- LOGO DESIGN ----------------
pages["logo-design.html"] = (head("logo-design.html", "Custom Logo Design in Wausau, Wisconsin",
    "Original custom logo design for startups and small businesses in Wausau and central Wisconsin. Basic $400, Standard $650. You own your final logo files.")
  + header("logo-design.html") + page_hero("Custom Logo Design in Wausau, Wisconsin", "Your logo is the first thing people remember. I design original logos for startups and small businesses in Wausau, Marathon County, central Wisconsin, and beyond: bold, clean, and built to work wherever you need them.", "Logo design")
  + subnav("logo-design.html") + f'''
<section class="section"><div class="wrap">
  <div class="sec-head"><h2>How it works</h2></div>
  <ol class="steps">
    <li><strong>Tell me about your business.</strong> Your colors, style, and where the logo will be used.</li>
    <li><strong>I create 3&ndash;4 original concepts</strong> based on your input.</li>
    <li><strong>We choose a direction</strong> and refine it with revisions.</li>
    <li><strong>You receive final files</strong> in color and black and white, in vector and pixel formats. You own your final logo files.</li>
  </ol>
</div></section>
<section class="section alt"><div class="wrap">
  <div class="sec-head"><h2>Logo packages</h2><p>Simple, up-front pricing.</p></div>
  <div class="grid2 pkgs">
    <div class="card pkg"><h3>Basic Logo</h3><p class="price">$400</p><ul class="check"><li>3&ndash;4 initial logo concepts</li><li>Up to 4 revisions</li><li>Final files in color and black and white, vector and pixel formats</li><li>You own your final logo files</li></ul><p class="muted">A clear, confident starting point for a new business or refreshed brand.</p><a class="btn" href="contact.html">Start My Logo</a></div>
    <div class="card pkg featured"><span class="ribbon">Most complete</span><h3>Standard Logo</h3><p class="price">$650</p><ul class="check"><li>3&ndash;4 initial logo concepts</li><li>Unlimited revisions within reason</li><li>Final files in color and black and white, vector and pixel formats</li><li>Source files and simple brand guidelines</li><li>You own your final logo files</li></ul><p class="muted">A strong choice for businesses ready to level up their brand.</p><a class="btn" href="contact.html">Start My Logo</a></div>
  </div>
</div></section>
<section class="section"><div class="wrap split">
  <div><h2>Built to work everywhere</h2><p>A good logo should look great on a business card, sign, shirt, and screen. I design with strong contrast, clean shapes, and a practical color palette in mind. Every logo is original and unique.</p>
  <h3>Need your logo on something?</h3><p>Put your logo to work on business cards, flyers, brochures, posters, signs, decals, and banners. See <a href="print-signs.html">Print &amp; Signs</a> and <a href="decals-banners.html">Decals &amp; Banners</a>.</p></div>
  <div class="thumbs two"><figure><img src="assets/point-blank-outfitters.webp" alt="Point Blank Outfitters logo designed by Kwick Graphics" loading="lazy" width="600" height="265"></figure><figure><img src="assets/elderon-truck-equipment.webp" alt="Elderon Truck and Equipment logo designed by Kwick Graphics" loading="lazy" width="600" height="321"></figure><figure><img src="assets/gorilla-stix.webp" alt="Gorilla Stix logo designed by Kwick Graphics" loading="lazy" width="600" height="265"></figure><figure><img src="assets/beauty-by-v.webp" alt="Beauty by V logo designed by Kwick Graphics" loading="lazy" width="600" height="321"></figure></div>
</div></section>
''' + cta("Ready for a logo that turns heads?") + footer())

# ---------------- PRINT & SIGNS ----------------
pages["print-signs.html"] = (head("print-signs.html", "Custom Print Design and Signs in Wausau, Wisconsin",
    "Business cards, flyers, brochures, posters, yard signs, and aluminum signs designed by Kwick Graphics for Wausau and central Wisconsin businesses. Quoted per project.")
  + header("print-signs.html") + page_hero("Custom Print Design and Signs in Wausau, Wisconsin", "I design custom print pieces and signs for businesses in Wausau, central Wisconsin, and beyond. Tell me what you need, and I&rsquo;ll quote the project.", "Print & signs")
  + subnav("print-signs.html") + f'''
<section class="section"><div class="wrap grid2">
  <div class="card"><h2>Print design</h2><p>Business cards, flyers, brochures, and posters, designed to match your brand and ready for print.</p>
  <ul class="check"><li>Business cards</li><li>Flyers</li><li>Brochures</li><li>Posters</li></ul></div>
  <div class="card"><h2>Signs</h2><p>Yard signs and aluminum signs for businesses, events, properties, and more.</p>
  <ul class="check"><li>Yard signs</li><li>Aluminum signs</li></ul></div>
</div></section>
<section class="section alt"><div class="wrap grid2">
  <div><h2>How pricing works</h2><p>Every project is different. Size, quantity, material, and deadline all matter, so print and sign work is quoted per project. Send the details and I&rsquo;ll email you back within 2 business days.</p><a class="btn" href="contact.html">Request a Quote</a></div>
  <div><h2>Don&rsquo;t have a logo yet?</h2><p>I can design your logo first, then carry it across your business cards, flyers, brochures, posters, and signs.</p><a class="btn btn-outline" href="logo-design.html">See Logo Design</a></div>
</div></section>
''' + cta("Need cards, flyers, or signs?") + footer())

# ---------------- DECALS & BANNERS ----------------
pages["decals-banners.html"] = (head("decals-banners.html", "Custom Decals and Banners in Wausau, Wisconsin",
    "Vinyl decals, reflective decals, stickers, vinyl banners, roll-up banners, and vehicle wraps from Kwick Graphics for Wausau and central Wisconsin. Quoted per project.")
  + header("decals-banners.html") + page_hero("Custom Decals and Banners in Wausau, Wisconsin", "I design custom decals and banners that make your message easy to see and help your brand stand out at events, businesses, and job sites.", "Decals & banners")
  + subnav("decals-banners.html") + f'''
<section class="section"><div class="wrap grid2">
  <div class="card"><h2>Decals</h2><p>Vinyl decals for windows, doors, equipment, and products.</p><p>Reflective decals for high visibility day and night.</p>
  <ul class="check"><li>Vinyl decals &amp; stickers</li><li>Reflective decals</li><li>Vehicle wraps</li></ul></div>
  <div class="card"><h2>Banners</h2><p>Vinyl banners in custom sizes for grand openings, sponsorships, job sites, festivals, and events.</p><p>Roll-up banners for trade shows, vendor booths, and events.</p>
  <ul class="check"><li>Vinyl banners</li><li>Roll-up banners</li></ul></div>
</div></section>
<section class="section alt"><div class="wrap grid2">
  <div><h2>How pricing works</h2><p>Decals, banners, stickers, and wraps are quoted per project based on size, material, quantity, and deadline. Send me the details and I&rsquo;ll email you back within 2 business days.</p><a class="btn" href="contact.html">Request a Quote</a></div>
  <div><h2>Need signs or print too?</h2><p>I can design your whole set so everything matches.</p><a class="btn btn-outline" href="print-signs.html">See Print &amp; Signs</a></div>
</div></section>
''' + cta("Need a decal or banner?") + footer())

# ---------------- AI ART TO VECTOR ----------------
faq = [
 ("Can you convert a Midjourney image to vector?", "Yes. Midjourney to vector is a common request, and I also work with art from ChatGPT/DALL-E, Stable Diffusion, Canva AI, Adobe Firefly, and other tools."),
 ("What&rsquo;s the difference between upscaling and vectorizing?", "Upscaling makes a pixel image bigger by guessing at detail. It&rsquo;s still pixels, so it still has limits. Vectorizing rebuilds the art as shapes that scale to any size without blurring. If you need to upscale AI art for print, a vector redraw is the cleaner route, and I can export high resolution AI art as a PNG at whatever size you need."),
 ("Can I use the files with my Cricut or vinyl cutter?", "Yes. Tell me you&rsquo;re cutting vinyl and I&rsquo;ll set up the SVG with clean, closed shapes for Cricut Design Space and most vinyl cutter software."),
 ("What file do I need for a large banner or sign?", "A vector file (PDF, EPS, AI, or SVG) prints sharp at any size. Ask your print shop what they prefer. If they want a pixel file, I&rsquo;ll export a print-ready file sized to fit."),
 ("Can you fix the weird text in my AI logo?", "Yes. I replace garbled letters with clean, matching type or redraw the lettering by hand so it reads right."),
 ("Why not just use a free online vectorizer?", "Auto-trace is fine for simple shapes, but on AI art it usually leaves lumpy edges and leftover junk text. A hand redraw is clean to print, cut, or stitch."),
 ("How much does it cost?", "Every image is different, so conversions are quoted per project based on the detail and the files you need. Send your image and I&rsquo;ll put together a quote."),
]
faqh = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq)
pages["ai-art-to-vector.html"] = (head("ai-art-to-vector.html", "AI Art to Vector: Print-Ready Files",
    "Convert AI art to clean vector files. Martin hand redraws Midjourney, ChatGPT, and Canva AI images into print-ready SVG, AI, EPS, and PDF files.")
  + header("ai-art-to-vector.html") + page_hero("Convert AI Art to Vector and Print-Ready Files", "Got an image from Midjourney, ChatGPT, or Canva AI that looks great on screen but falls apart in print? I convert AI images to vector by hand and deliver high resolution, print-ready files for shirts, signs, banners, and decals. I work with clients anywhere, remotely.", "AI art to vector")
  + subnav("ai-art-to-vector.html") + f'''
<section class="section"><div class="wrap">
  <div class="sec-head"><h2>Why AI images fall apart at print size</h2></div>
  <div class="grid4 sm">
    <div class="card"><h3>Low resolution</h3><p>AI images are sized for a screen, not a 4-foot banner. Blow them up and they go soft and pixelated.</p></div>
    <div class="card"><h3>Blurry edges</h3><p>Lines that should be crisp come out fuzzy, so vinyl cutters and screen printers can&rsquo;t get a clean edge.</p></div>
    <div class="card"><h3>Weird text</h3><p>AI loves letters that almost spell something, and made-up words don&rsquo;t belong on your sign.</p></div>
    <div class="card"><h3>Gradients and noise</h3><p>Soft shading, glows, and speckles won&rsquo;t separate into clean colors for shirts, vinyl, or embroidery.</p></div>
  </div>
</div></section>
<section class="section alt"><div class="wrap split">
  <div><h2>Hand redrawn, not auto-traced</h2><p>Auto-trace tools and AI upscalers just guess. You get lumpy curves and the same garbled text, only bigger. I vectorize AI art by hand: clean lines, smooth curves, real lettering, and simplified colors. I keep the look you liked and fix what the AI got wrong.</p></div>
  <div><h2>What you get</h2>
  <ul class="check"><li><strong>Vector files:</strong> SVG, AI, EPS, and PDF that scale to any size, from a business card to a banner.</li>
  <li><strong>High resolution files:</strong> transparent PNG and JPG for print shops, mockups, and online use.</li>
  <li><strong>Files set up for the job:</strong> cut-ready shapes for vinyl and Cricut, clean color separations for shirts, and simplified art ready for your embroidery digitizer.</li></ul></div>
</div></section>
<section class="section"><div class="wrap grid2">
  <div><h2>Who it&rsquo;s for</h2><ul class="check"><li>Small businesses that need an AI logo to vector for signs and shirts.</li><li>Shirt makers, crafters, and Cricut users who need an AI image to SVG.</li><li>Events, bands, teams, and clubs that need banners and decals.</li></ul></div>
  <div><h2>How it works</h2><ol class="steps compact"><li><strong>Send your image.</strong> Use the <a href="contact.html">quote form</a> or email {EMAIL}. Attach the largest version you have and tell me where it&rsquo;s going.</li><li><strong>I redraw it.</strong> Once you okay the quote, I redraw your art by hand, fixing text, edges, and colors.</li><li><strong>You get print-ready files</strong> for your printer, sign shop, vinyl cutter, or embroidery digitizer.</li></ol></div>
</div></section>
<section class="section alt"><div class="wrap narrow">
  <div class="sec-head"><h2>Questions about converting AI art</h2></div>
  <div class="faq">{faqh}</div>
</div></section>
''' + cta("Got AI art that needs to print right?", f"Send it from anywhere. Email {EMAIL}, or call {PHONE_DISPLAY}.") + footer())

# ---------------- PORTFOLIO ----------------
figs = "".join(f'<figure><img src="assets/{s}.webp" alt="{n} logo designed by Kwick Graphics" loading="lazy" width="600" height="300"><figcaption>{n}</figcaption></figure>' for s, n in LOGOS)
pages["portfolio.html"] = (head("portfolio.html", "Portfolio: Logo Designs",
    "Selected logo designs by Kwick Graphics: Pro Irrigation, NAPA Mosinee, Point Blank Outfitters, Gorilla Stix, Elderon Truck & Equipment, and more.")
  + header("portfolio.html") + page_hero("Portfolio", "Here&rsquo;s a look at selected work from Kwick Graphics. Every piece is original and designed around the business or project it&rsquo;s for.", "Selected work")
  + f'''<section class="section"><div class="wrap">
  <div class="sec-head"><h2>Logo designs</h2></div>
  <div class="gallery">{figs}</div>
</div></section>
<section class="section alt"><div class="wrap">
  <div class="sec-head"><h2>More client logos</h2><p>A collage of additional logos designed by Kwick Graphics.</p></div>
  <figure class="collage"><img src="assets/client-logos-collage.webp" width="1280" height="746" alt="Collage of client logos designed by Kwick Graphics" loading="lazy"></figure>
</div></section>
<section class="section"><div class="wrap grid2 center-cards">
  <div class="card"><h2>Hand-drawn art</h2><p>Explore KozyChaos designs and hand-drawn artwork on apparel.</p><a class="btn btn-outline" href="{KOZY}" rel="noopener">Shop KozyChaos</a></div>
  <div class="card"><h2>Like what you see?</h2><p>Let&rsquo;s make yours next.</p><a class="btn" href="contact.html">Get a Quote</a></div>
</div></section>
''' + footer())

# ---------------- PRICING ----------------
pages["pricing.html"] = (head("pricing.html", "Pricing: Logo Packages and Quotes",
    "Simple logo design pricing from Kwick Graphics: Basic $400, Standard $650. Print, signs, decals, and banners are quoted per project.")
  + header("pricing.html") + page_hero("Pricing: Logo Packages and Quotes", "Simple logo design pricing from Kwick Graphics in central Wisconsin. Print, signs, decals, and banners are quoted per project.", "Pricing")
  + f'''<section class="section"><div class="wrap">
  <div class="sec-head"><h2>Logo packages</h2></div>
  <div class="grid2 pkgs">
    <div class="card pkg"><h3>Basic Logo</h3><p class="price">$400</p><p>3&ndash;4 initial logo concepts, up to 4 revisions, and final logo files in color and black and white, in vector and pixel formats. You own your final logo files.</p><a class="btn" href="contact.html">Request a Quote</a></div>
    <div class="card pkg featured"><span class="ribbon">Most complete</span><h3>Standard Logo</h3><p class="price">$650</p><p>3&ndash;4 initial logo concepts, unlimited revisions within reason, final logo files in color and black and white, source files, and simple brand guidelines. You own your final logo files.</p><a class="btn" href="contact.html">Request a Quote</a></div>
  </div>
</div></section>
<section class="section alt"><div class="wrap grid2">
  <div><h2>Print, signs, decals, and banners</h2><p>Every project depends on size, quantity, material, and deadline, so I quote each one. Tell me what you need and I&rsquo;ll get back to you within 2 business days.</p></div>
  <div><h2>AI art to vector</h2><p>Every image is different, so conversions are quoted per project based on the detail and the files you need.</p></div>
</div></section>
<section class="section"><div class="wrap narrow center"><h2>Questions about pricing?</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>, or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>.</p>
<div class="btn-row c"><a class="btn" href="contact.html">Request a Quote</a><a class="btn btn-outline" href="logo-design.html">See Logo Design</a></div></div></section>
''' + footer())

# ---------------- ABOUT ----------------
pages["about.html"] = (head("about.html", "About Martin Kwick",
    "Meet Martin Kwick, the graphic designer behind Kwick Graphics in Rothschild, Wisconsin. Veteran-owned, designing logos, print, signs, and banners since 2010.")
  + header("about.html") + page_hero("About Kwick Graphics", "Hi, I&rsquo;m Martin, your central Wisconsin graphic designer.", "About")
  + f'''<section class="section"><div class="wrap split">
  <div>
    <p>Kwick Graphics creates bold, eye-catching logos and graphics that help your brand stand out. I&rsquo;ve been running Kwick Graphics since 2010, serving Wausau, Rothschild, Weston, Mosinee, central Wisconsin, and clients nationwide.</p>
    <p>When you hire Kwick Graphics, you work directly with me, Martin, from the first idea to the finished piece. You own your final logo files, and I can help keep your logo, print, signs, decals, and banners looking consistent.</p>
    <p>I&rsquo;m a veteran and an artist, and I run Kwick Graphics as a small, veteran-owned business. My motto says it all: <strong>{TAG}</strong></p>
    <p>I also draw: <a href="{KOZY}" rel="noopener">KozyChaos</a> is my hand-drawn art and apparel line, inspired by the vibrance and serenity of woods to waters.</p>
    <div class="btn-row"><a class="btn" href="contact.html">Get a Quote</a><a class="btn btn-outline" href="portfolio.html">See My Work</a></div>
  </div>
  <div class="photo"><img src="assets/martin.webp" width="600" height="758" alt="Martin Kwick, owner and graphic designer at Kwick Graphics" loading="lazy"></div>
</div></section>
<section class="section alt"><div class="wrap grid3">
  <div class="card"><h3>Direct from the designer</h3><p>No account managers, no hand-offs. You talk to me from the first idea to the finished piece.</p></div>
  <div class="card"><h3>You own your logo files</h3><p>Final logo files are yours, in color and black and white, vector and pixel formats.</p></div>
  <div class="card"><h3>Consistent across everything</h3><p>Logo, print, signs, decals, and banners that all look like one brand.</p></div>
</div></section>
''' + cta() + footer())

# ---------------- CONTACT / QUOTE ----------------
checks = ["Logo design","Business cards","Flyers","Brochures","Posters","Yard signs","Aluminum signs","Vinyl decals / stickers","Reflective decals","Vinyl banners","Roll-up banners","Vehicle wrap","AI art to vector","Other"]
chk = "".join(f'<label class="chk"><input type="checkbox" name="svc" value="{c}"><span>{c}</span></label>' for c in checks)
areas_li = "".join(f"<li>{a}</li>" for a in AREAS)
pages["contact.html"] = (head("contact.html", "Get a Quote",
    "Request a quote from Kwick Graphics. Tell me about your logo, print, sign, decal, or banner project and I'll email you back within 2 business days.")
  + header("contact.html") + page_hero("Get a Quote", "Tell me a little about your project and I&rsquo;ll email you back within 2 business days. Email is the best way to reach me, but you&rsquo;re welcome to call.", "Contact")
  + f'''<section class="section"><div class="wrap contact-grid">
  <div class="form-col">
    <h2>Quote request</h2>
    <p>Share your project details below. Submitting opens a ready-to-send email to Kwick Graphics in your email app. Just press send.</p>
    <form id="quote-form" novalidate>
      <fieldset><legend>About you</legend>
        <div class="row2">
          <label>Your name *<input name="name" autocomplete="name" required></label>
          <label>Business name<input name="business" autocomplete="organization"></label>
        </div>
        <div class="row2">
          <label>Email *<input type="email" name="email" autocomplete="email" required></label>
          <label>Phone<input type="tel" name="phone" autocomplete="tel"></label>
        </div>
        <div class="row2">
          <label>Best way to reach you<select name="contact"><option>Email</option><option>Phone</option></select></label>
          <label>City and state<input name="location" autocomplete="address-level2" placeholder="e.g. Wausau, WI"></label>
        </div>
      </fieldset>
      <fieldset><legend>Your project</legend>
        <p class="hint">What do you need? Select all that apply.</p>
        <div class="chks">{chk}</div>
        <label>Quantity and/or size<input name="qty" placeholder="e.g. 500 business cards, 10 yard signs, one 3 x 6 ft banner"></label>
        <div class="row2">
          <label>Do you already have a logo or artwork?<select name="art"><option value="">Choose one</option><option>Yes, I&rsquo;ll send files</option><option>Yes, but it needs updating</option><option>No, I need one</option></select></label>
          <label>Deadline<input name="deadline" placeholder="Leave blank if there&rsquo;s no rush"></label>
        </div>
        <label>Tell me about your project *<textarea name="details" rows="5" required placeholder="What is it for, where will it be used, and what else should I know?"></textarea></label>
      </fieldset>
      <button class="btn" type="submit">Open Email to Send Quote Request</button>
      <p class="hint">No form server: this builds an email to {EMAIL} using your own email app. Attach any logo or artwork files to that email.</p>
      <div id="form-fallback" class="fallback" hidden>
        <p><strong>Didn&rsquo;t your email app open?</strong> Copy this message and email it to <a href="mailto:{EMAIL}">{EMAIL}</a>:</p>
        <textarea id="fallback-text" rows="9" readonly></textarea>
        <button class="btn btn-outline btn-sm" type="button" id="copy-btn">Copy message</button>
      </div>
    </form>
    <p class="alt-form">Prefer the original quote form? <a href="{GFORM}" rel="noopener">Use the Google Form</a>.</p>
  </div>
  <aside class="side">
    <div class="card"><h3>Contact Kwick Graphics</h3><p>Martin Kwick, Owner</p>
      <p><span class="lbl">Email (preferred)</span><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p><span class="lbl">Call</span><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
      <a class="btn btn-block" href="mailto:{EMAIL}">Email Kwick Graphics</a>
      <a class="btn btn-outline btn-block" href="tel:{PHONE_TEL}">Call Kwick Graphics</a></div>
    <div class="card"><h3>Hours</h3><p>Monday&ndash;Thursday: 9 AM&ndash;5 PM<br>Friday: by appointment</p></div>
    <div class="card"><h3>Service area</h3><ul class="areas">{areas_li}</ul><p class="muted">Within about 2 hours of Rothschild, plus remote clients nationwide.</p></div>
    <div class="card"><h3>What happens next</h3><ol class="steps compact"><li>You send the form or an email.</li><li>I review your project and email you back within 2 business days with questions or a quote.</li></ol></div>
  </aside>
</div></section>
''' + footer())

# ---------------- build ----------------
def build():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    for d in ("assets", "fonts", "css", "js"):
        shutil.copytree(os.path.join(ROOT, d), os.path.join(OUT, d))
    for fname, content in pages.items():
        with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f: f.write(content)
    urls = [absu("" if f == "index.html" else f) or "./" for f in pages]
    base = SITE_URL or ""
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        if SITE_URL:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write("User-agent: *\nAllow: /\n" + (f"Sitemap: {SITE_URL}/sitemap.xml\n" if SITE_URL else ""))
    if not SITE_URL: os.remove(os.path.join(OUT, "sitemap.xml"))
    print("built", len(pages), "pages ->", OUT)
build()
