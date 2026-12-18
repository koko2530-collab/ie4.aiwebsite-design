"""Generates the static pages of the ie4.ai labs site.
Edit content here, then run:  python3 build.py
Shared header/footer/icons live in this file so every page stays identical."""
from pathlib import Path

OUT = Path(__file__).parent

# ---------------------------------------------------------------- logo
# 9x7 pixel mark. I=i  E=e  F=4  D=accent squares  A=a  X=!
MARK = ["I.EEEFF.X",
        "..EDE.F.X",
        "I.EEEFF.X",
        "I.E...F.X",
        "I.E.DDA.X",
        "I.E.DDA..",
        "I.EAAAA.X"]

def logo(base="#8c8c8c", accent="#0b14b9", hi=None, dim="#cfcfcf", bg=None, mirror=False, label="ie4.ai labs"):
    u, gap = 10, 0
    rects = []
    for y, row in enumerate(MARK):
        for x, g in enumerate(row):
            if g == ".":
                continue
            if hi:
                fill = accent if g == hi else dim
            else:
                fill = accent if g == "D" else base
            rects.append(f'<rect x="{x*u}" y="{y*u}" width="{u-gap}" height="{u-gap}" fill="{fill}"/>')
    w, h = len(MARK[0]) * u, len(MARK) * u
    inner = "".join(rects)
    if mirror:
        inner = f'<g transform="translate({w-gap} 0) scale(-1 1)">{inner}</g>'
    pad = 8 if bg else 0
    bgr = f'<rect x="{-pad}" y="{-pad}" width="{w+2*pad-gap}" height="{h+2*pad-gap}" fill="{bg}"/>' if bg else ""
    return (f'<svg viewBox="{-pad} {-pad} {w+2*pad-gap} {h+2*pad-gap}" role="img" aria-label="{label}">'
            f'{bgr}{inner}</svg>')

# ---------------------------------------------------------------- icons (original line art)
def ic(body, sw=1.6, color="currentColor"):
    return (f'<svg viewBox="0 0 48 48" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')

B = "#0b14b9"
I = {
 # values
 "head": ic('<path d="M12 40V22a13 13 0 0 1 26 0c0 3 3 5 3 7h-4v7h-6v4"/>', 2),
 "squares": ic('<rect x="6" y="6" width="22" height="22"/><rect x="18" y="18" width="22" height="22"/><rect x="18" y="18" width="10" height="10" fill="currentColor"/>', 2),
 "fan": ic('<path d="M6 24h36M6 24l30-14M6 24l30 14M6 24l20-18M6 24l20 18"/>', 1.6),
 "hand": ic('<circle cx="24" cy="30" r="9"/><path d="M24 4v14M14 7l6 13M34 7l-6 13M7 14l10 10M41 14L31 24M18 31c2 3 10 3 12 0"/>', 1.6),
 # services (blue)
 "shield": ic('<path d="M24 5l15 6v11c0 10-7 17-15 21C16 39 9 32 9 22V11z"/><circle cx="24" cy="23" r="5"/><path d="M24 15v3M24 28v3M16 23h3M29 23h3M18.5 17.5l2 2M27.5 26.5l2 2M29.5 17.5l-2 2M20.5 26.5l-2 2"/>', 1.8, B),
 "doc": ic('<path d="M10 6h20l6 6v22"/><path d="M10 6v34h16"/><path d="M15 14h12M15 19h14M15 24h14M15 29h8"/><circle cx="34" cy="37" r="7"/><path d="M34 33v8M30 37h8"/>', 1.8, B),
 "coins": ic('<path d="M16 6l4 5h-8zM12 11c-6 6-7 18 4 18s10-12 4-18"/><path d="M16 15v10M13.5 17.5c0-2 5-2 5 0s-5 2-5 4 5 2 5 0"/><ellipse cx="33" cy="22" rx="8" ry="3"/><path d="M25 22v5c0 2 16 2 16 0v-5M25 27v5c0 2 16 2 16 0v-5M25 32v5c0 2 16 2 16 0v-5"/><circle cx="20" cy="38" r="7"/><path d="M20 34v8M18 36h3a1.5 1.5 0 0 1 0 3h-2a1.5 1.5 0 0 0 0 3h3"/>', 1.6, B),
 # capabilities
 "mesh": ic('<path d="M8 12l8 26 8 4 8-4 8-26-8 12h-16zM16 24l8 18 8-18M8 12l8 12M40 12l-8 12M16 24l8-10 8 10M24 14V6"/>', 1.6),
 "brain": ic('<path d="M14 42v-8c-4-3-6-7-6-12C8 13 15 6 24 6s16 6 16 15l4 7h-4v6c0 2-2 3-4 3h-4v5"/><circle cx="22" cy="21" r="4"/><path d="M22 15v2M22 25v2M16 21h2M26 21h2"/><circle cx="31" cy="15" r="3"/><path d="M31 10v2M31 18v2M26 15h2M34 15h2"/>', 1.6),
 "conveyor": ic('<rect x="13" y="6" width="22" height="18"/><path d="M19 11h10M8 30h32a5 5 0 0 1 0 10H8a5 5 0 0 1 0-10z"/><circle cx="12" cy="35" r="2.2"/><circle cx="24" cy="35" r="2.2"/><circle cx="36" cy="35" r="2.2"/>', 1.8),
 "burst": ic("".join(f'<path d="M24 24L{24+20*c:.1f} {24+20*s:.1f}"/>' for c, s in
             [(__import__("math").cos(a*__import__("math").pi/10), __import__("math").sin(a*__import__("math").pi/10)) for a in range(20)]), 1.4),
 "knot": ic('<path d="M24 6a9 9 0 0 1 9 9v10l-9 5M24 6a9 9 0 0 0-9 9M33 15a9 9 0 0 1 7 14l-9 5-9-5M40 29a9 9 0 0 1-12 11l-4-2V28M28 40a9 9 0 0 1-12 0M16 40a9 9 0 0 1-7-11l9-5 9 5M9 29a9 9 0 0 1 6-14v10l9 5"/>', 1.6),
 "arrow": ic('<path d="M8 8l32 32M40 18v22H18"/>', 1.6),
}
SOC = {
 "yt": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="4" fill="currentColor"/><path d="M10 8l6 4-6 4z" fill="#e9e9e9"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 22v-9h3l.5-3.5H14V7.5c0-1 .3-1.7 1.8-1.7H18V2.6A27 27 0 0 0 15.3 2.5C12.6 2.5 11 4 11 7v2.5H8V13h3v9z" fill="currentColor"/></svg>',
 "tw": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 5.8a8 8 0 0 1-2.4.6 4 4 0 0 0 1.8-2.2 8 8 0 0 1-2.5 1A4 4 0 0 0 12 8.9 11.4 11.4 0 0 1 3.7 4.6a4 4 0 0 0 1.2 5.4 4 4 0 0 1-1.8-.5 4 4 0 0 0 3.2 4 4 4 0 0 1-1.8.1 4 4 0 0 0 3.8 2.8A8 8 0 0 1 2 18a11.4 11.4 0 0 0 17.5-10.1A8 8 0 0 0 22 5.8z" fill="currentColor"/></svg>',
 "arrowR": '<svg width="40" height="16" viewBox="0 0 40 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M1 8h37M31 1l7 7-7 7"/></svg>',
}

# ---------------------------------------------------------------- shared parts
NAV = [("about.html", "About us"), ("services.html", "Our Services"), ("careers.html", "Careers"), ("contact.html", "Contact")]

def header(active, light=False):
    links = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a></li>' for h, t in NAV)
    if light:
        lg, cta = logo(), '<a class="btn btn-blue" href="contact.html">Get Connected</a>'
        cls = "h-light"
    else:
        lg = logo(base="#a3a4b8", accent="#ffffff")
        cta = '<a class="btn btn-ghost" href="contact.html">Lets talk <span class="dot"></span></a>'
        cls = "h-blue"
    return f'''<header class="site-header {cls}">
  <div class="wrap nav">
    <a class="logo" href="index.html">{lg}</a>
    <nav aria-label="Main"><ul class="nav-links" id="menu">{links}</ul></nav>
    <div class="nav-right">{cta}<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><span></span></button></div>
  </div>
</header>'''

FOOTER = f'''<footer class="site-footer">
  <div class="wrap">
    <a class="f-logo logo" href="index.html" aria-label="Home">{logo(base="#ffffff", accent="#0b14b9", bg="#000", mirror=True)}</a>
    <div class="f-grid">
      <div class="f-join">
        <a class="logo m-logo" href="index.html" aria-label="Home">{logo()}</a>
        <h3>Join a lab that values depth and impact.</h3>
        <form class="f-form" novalidate>
          <input type="email" id="f-email" name="email" placeholder="ENTER EMAIL" aria-label="Email address" autocomplete="email">
          <button type="submit" aria-label="Subscribe">{SOC["arrowR"]}</button>
        </form>
        <p class="f-msg" aria-live="polite"></p>
      </div>
      <ul class="f-links">
        <li><a href="about.html">about</a></li>
        <li><a href="services.html">work</a></li>
        <li><a href="careers.html#openings">openings</a></li>
        <li><a href="contact.html">get in touch</a></li>
      </ul>
      <ul class="f-links">
        <li><a href="index.html#testimony">Testimonial</a></li>
        <li><a href="index.html#values">Our values</a></li>
        <li><a href="careers.html#why">members discounts</a></li>
        <li><a href="contact.html#faq">FAQS</a></li>
      </ul>
      <div class="f-social">
        <h4>SOCIAL</h4>
        <a href="https://instagram.com" target="_blank" rel="noopener">{SOC["yt"]}INSTAGRAM</a>
        <a href="https://facebook.com" target="_blank" rel="noopener">{SOC["fb"]}FACEBOOK</a>
        <a href="https://twitter.com" target="_blank" rel="noopener">{SOC["tw"]}TWITTER</a>
      </div>
    </div>
    <div class="f-bottom">
      <nav><a href="#">Privacy policy</a><a href="#">Terms of service</a></nav>
      <span>+2019 TO 2025</span>
    </div>
  </div>
  <div class="copy">copyright ie4.ai @2025</div>
</footer>'''

def page(fname, title, desc, active, body, light=False, extra=""):
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{desc}">
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&family=Urbanist:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
{header(active, light)}
<main>
{body}
</main>
{FOOTER}
<script src="js/main.js"></script>{extra}
</body>
</html>
'''
    (OUT / fname).write_text(html)

# ---------------------------------------------------------------- reusable sections
VALUES_STAGE = f'''<div class="v-stage">
      <div class="v-card v-grey v-champ">{I["head"]}<span>Champion<br>Human-Centric AI</span></div>
      <div class="v-card v-blue v-embed">{I["squares"]}<span>Embed Trust and<br>Transparency</span></div>
      <div class="v-card v-white v-accel">{I["fan"]}<span>Accelerate Idea-<br>to-Impact</span></div>
      <div class="v-card v-blue v-foster">{I["hand"]}<span>Foster Collaborative<br>Ecosystems</span></div>
      <div class="v-title"><h2 class="boxed">Our Values</h2></div>
    </div>'''

SVC_TEXT = ("Empowering financial inclusion with AI-driven solutions for lending and microfinance."
            "We help institutions streamline processes and deliver smarter financial services.")
def svc(icon, title, items):
    lis = "".join(f"<li>{i}</li>" for i in items)
    return f'<article class="s-card">{I[icon]}<h3>{title}</h3><p>{SVC_TEXT}</p><ul>{lis}</ul></article>'

SERVICES_GRID = f'''<div class="wrap s-grid">
      {svc("shield", "Security Operations", ["Real-time threat detection", "Automated response"])}
      <div class="s-mid"><h2 class="boxed">Our Services</h2>{svc("doc", "Document Intelligence", ["Smart data extraction", "Faster compliance"])}</div>
      {svc("coins", "Fintech Microfinance", ["AI-driven risk checks", "Financial inclusion"])}
    </div>'''

CAPS = [
 ("mesh", "Core ML &amp; Feature Engineering", ["Extensive domain-driven feature pipelines", "Classical ML (trees, ensembles, CRF)", "Predictive analytics at scale"]),
 ("brain", "Deep Learning &amp; Transformers", ["CRNNs for time-series &amp; structured docs", "Transfer learning &amp; distillation of LMs", "Multimodal transformer systems"]),
 ("conveyor", "MLOps &amp; Deployment", ["GPU-enabled APIs on Kubernetes", "Observability, retraining, scaling pipelines", "Secure production-grade environments"]),
 ("burst", "Multi-Agentic &amp; LLM Frameworks", ["Multi-agent workflows for summarization, decision-support &amp; automation", "Integration with LangChain, Semantic Kernel ."]),
 ("knot", "Generative &amp; Advanced Architectures", ["GANs for data synthesis", "Variational and custom architectures"]),
]
CAPS_HTML = f'''<section class="caps">
  <div class="wrap center">
    <h2 class="boxed">Our Capabilities</h2>
    <div class="c-grid">{"".join(f'<div class="c-item rv">{I[i]}<h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for i, t, xs in CAPS)}</div>
  </div>
</section>'''

def how(light=False, btn="Lets talk"):
    cls = "how light" if light else "how band"
    b = "btn-blue" if light else "btn-white"
    return f'''<section class="{cls}">
  <div class="wrap">
    <h2>How We Work</h2>
    <p>We start with business problems preferrably with first-hand experience. We focus on research, prototyping and product building. Our partner ecosystem takes it to scale.</p>
    <a class="btn {b}" href="contact.html">{btn} <span class="dot"></span></a>
  </div>
</section>'''

LOREM = "Amet minim mollit non deserunt ullamco est sit aliqua dolor do amet sint. Velit officia consequat duis enim velit mollit. Exercitation veniam consequat sunt nostrud amet."

# ================================================================= HOME
home = f'''
<section class="hero maze">
  <div class="wrap">
    <h1>Imagination<br>to Impact</h1>
    <p>At ie4.ai labs, we harness the power of AI to create transformative solutions for businesses in fintech and security. Join us on this revolutionary journey.</p>
    <a class="btn btn-blue" href="contact.html">Get Connected</a>
  </div>
</section>

<section class="band band-about on-blue" id="about">
  <div class="wrap">
    <h2>About us</h2>
    <p>At <b>ie4 ai labs</b> a next-gen research and development space built for engineers who don&rsquo;t just want to follow the future they want to shape it.<br>
    We believe in open collaboration, rapid iteration, and fearless exploration. If you&rsquo;re a young engineer hungry to work on problems that matter from climate to healthcare to human-AI interaction this is where your journey begin.</p>
    <a class="btn btn-white" href="about.html">Get Connected</a>
  </div>
</section>

<section class="values home" id="values">
  <div class="wrap">{VALUES_STAGE}</div>
</section>

<section class="band services on-blue">
  {SERVICES_GRID}
</section>

{CAPS_HTML}

<section class="testi" id="testimony">
  <div class="wrap">
    <div class="center"><h2 class="boxed b-blue">Client Testimony</h2></div>
    <div class="t-grid">
      <article class="t-card t-a"><img src="assets/testi-istiak.jpg" alt="Istiak Ahmed"><div class="t-body"><p>{LOREM}</p><div class="t-name">Istiak Ahmed</div><div class="stars">★★★★★</div></div></article>
      <article class="t-card t-b"><img src="assets/testi-rahul.jpg" alt="Rahul Deb"><div class="t-body"><p>Amet minim mollit non deserunt ullamco est sit aliqua dolor do amet sint. Velit officia consequat duis enim velit mollit. Exercitation veniam</p><div class="t-name">Rahul Deb</div><div class="t-role">CEO, Avito</div><div class="stars">★★★★★</div></div></article>
      <article class="t-card t-c"><div class="who"><img src="assets/av-ahmed.jpg" alt=""><div><div class="t-name">Ahmed Salmoon</div><div class="t-role">CEO, Avito</div><div class="stars">★★★★★</div></div></div><p>{LOREM}</p></article>
      <article class="t-card t-d"><div class="who"><img src="assets/av-nazmul.jpg" alt=""><div><div class="t-name">Nazmul Karim</div><div class="t-role">CEO, Avito</div><div class="stars">★★★★★</div></div></div><p>Amet minim mollit non deserunt ullamco est sit aliqua dolor do amet sint. Velit officia consequat duis enim velit mollit. Exercitation veniam consequat sunt</p></article>
      <article class="t-card t-e"><div class="who"><img src="assets/av-amir.jpg" alt=""><div><div class="t-name">Amir Khan</div><div class="t-role">CEO, Avito</div><div class="stars">★★★★★</div></div></div><p>Amet minim mollit non deserunt ullamco est sit aliqua dolor do amet sint.</p></article>
    </div>
  </div>
</section>

<section class="partners">
  <div class="wrap center">
    <h2 class="boxed b-blue">Our Partners</h2>
    <div class="p-row">
      <a href="#" aria-label="Turiance AI"><img src="assets/p-turiance.jpg" alt="Turiance AI"></a>
      <a href="#" aria-label="PartnerSolve Consulting"><img src="assets/p-partnersolve.jpg" alt="PartnerSolve Consulting"></a>
      <a href="#" aria-label="ath:neo"><img src="assets/p-athneo.jpg" alt="ath:neo"></a>
    </div>
  </div>
</section>

{how()}
'''
page("index.html", "ie4.ai labs — Imagination to Impact",
     "Home page of ie4.ai labs, an AI research and development lab working in fintech and security. Shows services, capabilities, values, client testimonials and partners in a bold blue and white minimalist design with boxed headings.",
     "", home, light=True)

# ================================================================= ABOUT
TEAM = [
 ("mandar", "Mandar Waghmode", "CEO", "Mandar Waghmode is an expert in artificial intelligence and machine learning, with over eight years as Head of AI at Turiance AI. His career includes R&amp;D, entrepreneurship, and leadership roles at leading tech firms, where he has fostered innovation and delivered impactful solutions. Mandar earned a Master&rsquo;s in Computer Engineering from Texas A&amp;M University and is known for his practical approach to AI product development and dedication to advancing the field through research."),
 ("drumil", "Drumil Khambete", "CSO", "Drumil boasts more than 20 years of extensive experience in planning and executing intricate software development projects. In his role as Chief Strategy Officer, he is responsible for spearheading innovation by leveraging AI and various cutting-edge technologies. His exceptional strength lies in delivering the technical leadership essential for successfully realizing our product roadmap and vision, ensuring that we stay ahead in a rapidly evolving industry."),
 ("avinash", "Avinash Thite", "CTO", "Avinash Thite is an accomplished technology leader specializing in scalable AI solutions and innovative product development. As Head of Product &amp; Platform (AI) at Turiance AI, he leverages his extensive experience across startups and multinational enterprises to drive impactful AI platforms from concept to market."),
]
STORY = [
 ("l", "2015", "The Spark", "The journey began with a shared vision: to transform imagination into impact. Our founders, driven by curiosity and problem-solving, started experimenting with AI and emerging technologies to bridge the gap between research and real-world applications."),
 ("r", "2017", "Foundation of ie4 Labs", "ie4 Labs was officially founded as a boutique R&amp;D unit with a clear mission: to simplify the complex, convert potential into reality, and help businesses innovate with confidence."),
 ("l", "2020", "Building Partnerships", "We expanded our network across India and the USA, collaborating with universities, startups, and enterprises. These partnerships strengthened our expertise in AI, automation, and scalable digital solutions."),
 ("r", "2023", "Scaling Impact", "From prototypes to market-ready platforms, we began delivering measurable value across industries&mdash;streamlining processes, empowering decision-making, and accelerating digital transformation."),
 ("l", "2024 and Beyond", "Today &amp; Beyond", "Today, ie4 Labs continues to push boundaries in AI-driven innovation. Our team thrives on research, experimentation, and entrepreneurship, staying true to our promise of turning the imaginary into the real&mdash;and the complex into the positive."),
]
VARS = [("I", "i"), ("E", "e"), ("F", "4"), ("D", "."), ("A", "a"), ("X", "i")]
about = f'''
<section class="page-hero"><h1>About Us</h1></section>

<section class="what maze">
  <div class="wrap">
    <div class="math">
      <p class="c">Mathematically,</p>
      <div class="eq">i<sup>4</sup> = +1</div>
      <p class="c">represents the transformation:</p>
      <div class="row"><span>imaginary &amp;<br>complex i<sup>4</sup></span><span aria-hidden="true">&rarr;</span><span>real &amp;<br>positive +1</span></div>
    </div>
    <div class="what-text">
      <h2>what is ie4?</h2>
      <p>With that inspiration, at <b>ie4.ai labs</b>, we focus on converting potential into reality. Imagination into Impact.<br>
      We build with purpose &mdash; driven by creative problem-solving, engineering rigor and entrepreneurial grit. We cut through the AI hype to deliver sharper decisions, smarter processes, and measurable value.<br>
      We are a boutique R&amp;D unit with partner network in USA and India.</p>
    </div>
  </div>
</section>

<section class="team">
  <div class="wrap">
    <div class="center"><h2 class="boxed">Our Team</h2></div>
    <div class="tm-grid">{"".join(f'<article class="tm rv"><div class="ph"><img src="assets/team-{k}.jpg" alt="{n}"></div><h3>{n}</h3><div class="r">{r}</div><p>{b}</p></article>' for k, n, r, b in TEAM)}</div>
  </div>
</section>

<section class="story">
  <div class="wrap">
    <div class="center"><h2 class="boxed">Our Story</h2></div>
    <div class="tl">{"".join(f'<div class="tl-i {s} rv"><div class="tl-y">{y}</div><div class="tl-c"><h3>{t}</h3><p>{b}</p></div></div>' for s, y, t, b in STORY)}</div>
  </div>
</section>

<section class="ourlogo">
  <div class="wrap">
    <div class="center"><h2 class="boxed">Our Logo</h2></div>
    <div class="lg-wrap">
      <div class="lg-big">{logo(base="#8c8c8c", accent="#8c8c8c")}</div>
      <div class="lg-side">
        <h3>we identify the patterns<br>hidden in plain sight</h3>
        <div class="lg-var">{"".join(f'<figure>{logo(hi=g)}<figcaption>{c}</figcaption></figure>' for g, c in VARS)}</div>
      </div>
    </div>
  </div>
</section>

<section class="band amb">
  <div class="wrap">
    <button class="amb-box" aria-label="Flip the logo" type="button" style="border:0;padding:0">{logo(base="#7d7d7d", accent="#1a22ff")}</button>
    <p>the logo is an ambigram.<br>We believe in doing more with less</p>
  </div>
</section>

{how(light=True)}
'''
page("about.html", "About Us — ie4.ai labs",
     "About page for ie4.ai labs explaining the name i to the fourth equals plus one, the leadership team, a timeline of the lab's story from 2015 onward, and the pixel ambigram logo. Blue and white minimalist layout with boxed headings.",
     "about.html", about)

# ================================================================= CAREERS
JOB_UL = "<ul><li>Creating and posting job descriptions</li><li>Sourcing, screening, and interviewing candidates</li><li>Coordinating with department heads to understand hiring needs</li><li>Onboarding new employees</li></ul>"
def job(t):
    return f'''<article class="job">{JOB_UL}<h3>{t}</h3><div class="ft">Full time position</div>
      <div class="act"><a class="btn btn-blue" href="contact.html?role={t.replace(" ", "+").replace("/", "")}#apply">Apply now</a><span class="arrow">{I["arrow"]}</span></div></article>'''
careers = f'''
<section class="page-hero has-box"><h1>Careers</h1></section>
<div class="hero-box" id="why"><h2 class="boxed">Why ie4.ai Labs ?</h2></div>

<section class="why">
  <div class="wrap w-grid">
    <div class="c-item rv">{I["mesh"]}<h3>Learn by Building</h3><p>Work on real ML projects that solve actual business problems</p></div>
    <div class="c-item rv">{I["brain"]}<h3>Research Freedom</h3><p>Explore cutting-edge AI/ML techniques with guidance from experts</p></div>
    <div class="c-item rv">{I["conveyor"]}<h3>Impact at Scale</h3><p>See your prototypes become products through our partner ecosystem</p></div>
  </div>
</section>

<section class="values careers">
  <div class="wrap">{VALUES_STAGE}</div>
</section>

<section class="openings on-blue" id="openings">
  <div class="wrap">
    <div class="op-title"><h2 class="boxed">Open Positions</h2></div>
    <div class="op-grid">
      <div class="op-col side">{job("Front End Developer")}</div>
      <div class="op-col mid">{job("Sales Executive")}{job("Sales Executive")}</div>
      <div class="op-col side">{job("Ux /Ui Designer")}</div>
    </div>
  </div>
</section>
'''
page("careers.html", "Careers — ie4.ai labs",
     "Careers page for ie4.ai labs listing why to join the lab, its values and open positions such as front end developer, sales executive and UX/UI designer, each with an apply button. Blue and white minimalist design.",
     "careers.html", careers)

# ================================================================= SERVICES
STEPS = [("Problem", "We start with business problems, preferably with first-hand experience."),
         ("Research", "We study the problem and the state of the art before writing code."),
         ("Prototype", "Fast, measurable prototypes that prove the idea works."),
         ("Product", "Production-grade builds with MLOps, observability and security."),
         ("Scale", "Our partner ecosystem takes it to market and to scale.")]
services = f'''
<section class="page-hero"><h1>Our Services</h1></section>

<section class="intro">
  <div class="wrap"><p>We cut through the AI hype to deliver sharper decisions, smarter processes, and measurable value for businesses in fintech and security.</p></div>
</section>

<section class="band svc-band on-blue">
  {SERVICES_GRID}
</section>

<section class="steps">
  <div class="wrap">
    <div class="center"><h2 class="boxed">How We Work</h2></div>
    <div class="st-row">{"".join(f'<div class="st rv"><b>{n:02d}</b><h3>{t}</h3><p>{d}</p></div>' for n, (t, d) in enumerate(STEPS, 1))}</div>
  </div>
</section>

{CAPS_HTML}

{how(btn="Get Connected")}
'''
page("services.html", "Our Services — ie4.ai labs",
     "Services page for ie4.ai labs covering security operations, document intelligence and fintech microfinance, a five-step way of working from problem to scale, and the lab's machine learning capabilities. Blue and white minimalist design.",
     "services.html", services)

# ================================================================= CONTACT
FAQ = [("What does ie4.ai labs do?", "We are a boutique AI R&amp;D unit. We turn business problems into research, prototypes and products in fintech and security, and our partner ecosystem takes them to scale."),
       ("Which industries do you work with?", "Mostly fintech, microfinance and security operations, with document intelligence that applies across regulated industries."),
       ("Where are you based?", "We are a boutique R&amp;D unit with a partner network in the USA and India, and we work with clients remotely."),
       ("How do I apply for an open position?", "Pick a role on the Careers page and press Apply now, or send us a note with the form above and choose &ldquo;Careers&rdquo;."),
       ("Can young engineers join the lab?", "Yes. If you&rsquo;re a young engineer hungry to work on problems that matter, ie4 labs is where your journey begins.")]
contact = f'''
<section class="page-hero"><h1>Contact</h1></section>

<section class="contact" id="apply">
  <div class="wrap ct-grid">
    <form class="ct-form" id="ct-form" novalidate>
      <label>Name<input id="c-name" name="name" required autocomplete="name"></label>
      <label>Email<input id="c-email" name="email" type="email" required autocomplete="email"></label>
      <label>Company<input id="c-company" name="company" autocomplete="organization"></label>
      <label>I&rsquo;m interested in
        <select id="c-topic" name="topic">
          <option>Security Operations</option><option>Document Intelligence</option><option>Fintech Microfinance</option><option>Partnership</option><option>Careers</option><option>Something else</option>
        </select></label>
      <label class="full">Message<textarea id="c-msg" name="message" required></textarea></label>
      <button class="btn btn-blue" type="submit">Send message <span class="dot"></span></button>
      <p class="ct-ok" aria-live="polite"></p>
    </form>
    <div class="ct-info">
      <div class="ct-card blue"><h3>Let&rsquo;s talk</h3><p>Tell us about the business problem. We&rsquo;ll reply with how research and prototyping could move it forward.</p></div>
      <div class="ct-card"><h3>Email</h3><p>hello@ie4.ai</p></div>
      <div class="ct-card"><h3>Where we work</h3><p>USA &middot; India</p></div>
      <div class="ct-card"><h3>Careers</h3><p><a href="careers.html#openings">See open positions &rarr;</a></p></div>
    </div>
  </div>
</section>

<section class="faq" id="faq">
  <div class="wrap">
    <div class="center"><h2 class="boxed">FAQS</h2></div>
    {"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)}
  </div>
</section>
'''
page("contact.html", "Contact — ie4.ai labs",
     "Contact page for ie4.ai labs with a message form, contact details, a link to open positions and frequently asked questions. Blue and white minimalist design with boxed headings.",
     "contact.html", contact)

print("built")
