#!/usr/bin/env python3
"""Build the Gulf Coast Limb and Brace static site.

Each file in src/pages/ is an HTML fragment (page body) that starts with
comment lines giving its metadata:

    <!-- title: Page title -->
    <!-- description: Meta description -->
    <!-- nav: home|services|wound-care|physicians|patients|about|contact -->

The fragment path maps to the output URL: src/pages/wound-care/index.html
becomes site/wound-care/index.html (served at /wound-care/).

Usage:  python3 build.py        (writes ./site)
"""
import json
import os
import re
import sys
from html.parser import HTMLParser
import shutil
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"
OUT = ROOT / "site"

# Launch switch. Draft builds (default) are hidden from search engines.
# GO_LIVE=1 python3 build.py  (or set GO_LIVE=1 in Netlify) builds the public site:
# indexing on, sitemap, canonical links, and the build FAILS while placeholders remain.
LIVE = os.environ.get("GO_LIVE") == "1"

SITE = {
    "name": "Gulf Coast Limb and Brace",
    "phone": "228-864-4512",
    "phone_href": "+12288644512",
    "fax": "228-864-5339",
    "email": "info@gclimbandbrace.com",
    "street": "3506 Washington Ave, Suite D",
    "city": "Gulfport, MS 39507",
    "hours": "Mon–Thu 9–11:30 AM & 1–5 PM · Fri 9–11:30 AM",
    "url": "https://gclimbandbrace.com",
}

NAV = [
    ("home", "/", "Home", None),
    ("services", "/prosthetics/", "Services", [
        ("/prosthetics/", "Prosthetics"),
        ("/orthotics/", "Custom Orthotics"),
        ("/bracing/", "Bracing"),
        ("/diabetic-footwear/", "Diabetic Footwear & Compression"),
        ("/activarmor/", "ActivArmor™ 3D-Printed Casts"),
    ]),
    ("wound-care", "/wound-care/", "Post-Op Wound Care", [
        ("/wound-care/", "GulfCoast PostOp Kit"),
        ("/wound-care/for-practices/", "For Practices"),
        ("/wound-care/for-patients/", "For Patients"),
        ("/wound-care/products/", "Products"),
        ("/wound-care/clinical-resources/", "Clinical Resources"),
    ]),
    ("physicians", "/physicians/", "Physicians", None),
    ("patients", "/patients/", "Patients", None),
    ("about", "/about/", "About", None),
    ("contact", "/contact/", "Contact", None),
]

HOURS_ROWS = [
    ("Monday", "9:00am–11:30am · 1:00pm–5:00pm"),
    ("Tuesday", "9:00am–11:30am · 1:00pm–5:00pm"),
    ("Wednesday", "9:00am–11:30am · 1:00pm–5:00pm"),
    ("Thursday", "9:00am–11:30am · 1:00pm–5:00pm"),
    ("Friday", "9:00am–11:30am"),
    ("Saturday", "Closed"),
    ("Sunday", "Closed"),
]
HOURS_TABLE = "<table>" + "".join(
    f"<tr><td>{d}</td><td>{h}</td></tr>" for d, h in HOURS_ROWS
) + "</table>\n<p class=\"form-note\">Closed for lunch 11:30am–1:00pm, Monday–Thursday.</p>"

WAVES_SVG = """<svg class="waves" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true">
  <path d="M0,40 C240,80 480,0 720,30 C960,60 1200,10 1440,40 L1440,90 L0,90 Z" fill="#0280b3" opacity=".35"/>
  <path d="M0,58 C260,20 520,90 780,55 C1040,20 1260,70 1440,50 L1440,90 L0,90 Z" fill="#5cc21e" opacity=".45"/>
  <path d="M0,72 C300,50 600,95 900,70 C1150,50 1300,80 1440,68 L1440,90 L0,90 Z" fill="#ffffff"/>
</svg>"""

SWOOSH_SVG = """<svg class="swoosh" viewBox="0 0 1440 70" preserveAspectRatio="none" aria-hidden="true">
  <path d="M0,0 L1440,0 L1440,10 C1000,70 500,0 0,45 Z" fill="#ffffff"/>
  <path d="M0,45 C500,0 1000,70 1440,10 L1440,22 C1000,78 500,14 0,56 Z" fill="#5cc21e"/>
</svg>"""


def nav_html(active):
    items = []
    for key, href, label, children in NAV:
        cls = ' class="active"' if key == active else ""
        if children:
            sub = "".join(f'<a href="{h}">{l}</a>' for h, l in children)
            items.append(
                f'<div class="dropdown"><a href="{href}"{cls}>{label} ▾</a>'
                f'<div class="dropdown-menu">{sub}</div></div>'
            )
        else:
            items.append(f'<a href="{href}"{cls}>{label}</a>')
    return "\n".join(items)


def render(meta, body, canonical="/"):
    s = SITE
    title = meta.get("title", s["name"])
    full_title = title if s["name"] in title else f"{title} | {s['name']}"
    desc = meta.get("description", "")
    head_robots = (f'<link rel="canonical" href="{s["url"]}{canonical}">' if LIVE
                   else '<meta name="robots" content="noindex, nofollow"><!-- draft build: GO_LIVE=1 makes it public -->')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{head_robots}
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="/assets/gclb-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Text&family=Geologica:wght@300;400;500;600&family=Marcellus+SC&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/site.css">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"MedicalBusiness","name":"{s['name']}","telephone":"{s['phone']}","faxNumber":"{s['fax']}","email":"{s['email']}","url":"{s['url']}","address":{{"@type":"PostalAddress","streetAddress":"{s['street']}","addressLocality":"Gulfport","addressRegion":"MS","postalCode":"39507","addressCountry":"US"}},"openingHours":["Mo-Th 09:00-11:30","Mo-Th 13:00-17:00","Fr 09:00-11:30"]}}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="container">
  <span class="hours">{s['hours']} · Gulfport, MS</span>
  <a href="tel:{s['phone_href']}">Office {s['phone']}</a>
  <span class="fax">Fax {s['fax']}</span>
  <a class="email" href="mailto:{s['email']}">{s['email']}</a>
</div></div>
<header class="site-header"><div class="container">
  <a class="brand" href="/" aria-label="{s['name']} home">
    <img src="/assets/gclb-icon.png" alt="" width="58" height="58">
    <span class="brand-text"><span class="brand-name"><span class="gulf">Gulf</span><span class="coast">Coast</span></span><span class="brand-tag">LIMB AND BRACE</span></span>
  </a>
  <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
  <nav class="nav" id="site-nav" aria-label="Main">
{nav_html(meta.get('nav'))}
  </nav>
  <div class="header-actions">
    <a class="header-cta" href="/contact/#message">Request Appointment</a>
    <a class="header-call" href="tel:{s['phone_href']}" aria-label="Call {s['phone']}">&#9742;</a>
  </div>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer">
{SWOOSH_SVG}
<div class="container">
  <div class="footer-grid">
    <div class="footer-brand">
      <img src="/assets/gclb-icon.png" alt="{s['name']} logo">
      <p><strong style="color:#fff">{s['name']}</strong><br>{s['street']}<br>{s['city']}</p>
      <p>Office <a href="tel:{s['phone_href']}">{s['phone']}</a><br>Fax {s['fax']}<br><a href="mailto:{s['email']}">{s['email']}</a></p>
      <p><strong style="color:var(--heading)">Hours</strong><br>Mon–Thu: 9–11:30 AM, 1–5 PM<br>Fri: 9–11:30 AM<br>Sat–Sun: Closed</p>
    </div>
    <div>
      <h4>Services</h4>
      <ul>
        <li><a href="/prosthetics/">Prosthetics</a></li>
        <li><a href="/orthotics/">Custom Orthotics</a></li>
        <li><a href="/bracing/">Bracing</a></li>
        <li><a href="/diabetic-footwear/">Diabetic Footwear &amp; Compression</a></li>
        <li><a href="/activarmor/">ActivArmor™ 3D-Printed Casts</a></li>
        <li><a href="/wound-care/">Post-Op Wound Care</a></li>
      </ul>
    </div>
    <div>
      <h4>Resources</h4>
      <ul>
        <li><a href="/physicians/">For Physicians</a></li>
        <li><a href="/patients/">For Patients</a></li>
        <li><a href="/wound-care/for-practices/">Wound Care Ordering</a></li>
        <li><a href="/wound-care/for-patients/">Wound Kit How-To</a></li>
        <li><a href="/patients/#insurance">Insurance</a></li>
      </ul>
    </div>
    <div>
      <h4>Company</h4>
      <ul>
        <li><a href="/about/">About Us</a></li>
        <li><a href="/contact/">Contact</a></li>
        <li><a href="/privacy/">Privacy Policy</a></li>
        <li><a href="/notice-of-privacy-practices/">Notice of Privacy Practices</a></li>
        <li><a href="/accessibility/">Accessibility</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <span>© 2026 {s['name']}. All rights reserved.</span>
    <span>Serving South Mississippi from the Gulf Coast to Hattiesburg.</span>
  </div>
</div>
</footer>
<script>
  const t=document.querySelector('.nav-toggle'),n=document.getElementById('site-nav');
  t.addEventListener('click',()=>{{const o=n.classList.toggle('open');t.setAttribute('aria-expanded',o);}});
</script>
<script src="/js/chat.js" defer></script>
</body>
</html>
"""


def parse(text):
    meta = dict(re.findall(r"<!--\s*(\w+):\s*(.*?)\s*-->", text.split("\n\n", 1)[0]))
    body = re.sub(r"^(\s*<!--\s*\w+:.*?-->\s*\n)+", "", text)
    for k, v in SITE.items():
        body = body.replace("{{" + k + "}}", v)
    body = body.replace("{{waves}}", WAVES_SVG).replace("{{hours_table}}", HOURS_TABLE)
    body = body.replace("{{box360}}", (SRC / "partials" / "box360.html").read_text())
    return meta, body


# Things that must not go public: draft notes and photo/video placeholders.
PLACEHOLDER_RE = re.compile(r'class="(?:draft-note|placeholder)[^"]*"[^>]*>\s*(?:<strong>)?([^<]{0,60})')


def write_robots_and_sitemap(urls):
    if LIVE:
        robots = f"User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: {SITE['url']}/sitemap.xml\n"
        entries = "".join(f"  <url><loc>{SITE['url']}{u}</loc></url>\n" for u in sorted(set(urls))
                           if not u.startswith("/contact/thanks"))
        (OUT / "sitemap.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + entries + "</urlset>\n")
    else:
        robots = "User-agent: *\nDisallow: /\n"
    (OUT / "robots.txt").write_text(robots)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(SRC / "static", OUT)
    (OUT / "assets").mkdir(exist_ok=True)
    for name in ("gclb-icon.png", "gclb-logo-web.png"):
        shutil.copy(ROOT / "assets" / "brand" / name, OUT / "assets" / name)
    count = 0
    urls, problems = [], []
    for page in sorted((SRC / "pages").rglob("*.html")):
        rel = page.relative_to(SRC / "pages")
        if rel.name != "index.html" and rel.name != "404.html":
            rel = rel.with_suffix("") / "index.html"
        meta, body = parse(page.read_text())
        dest = OUT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        url_path = "/" if rel.as_posix() == "index.html" else "/" + rel.parent.as_posix().strip("/") + "/"
        html = render(meta, body, url_path)
        dest.write_text(html)
        count += 1
        if rel.name != "404.html":
            urls.append(url_path)
        if LIVE:
            for found in PLACEHOLDER_RE.findall(html):
                problems.append((page.relative_to(SRC / "pages").as_posix(), found))
    print(f"Built {count} pages into {OUT}")
    write_robots_and_sitemap(urls)
    if LIVE and problems:
        print("\nGO_LIVE build blocked: placeholders still on the site:")
        for pg, what in problems:
            print(f"  - {pg}: {what}")
        sys.exit(1)
    write_chat_knowledge()


# ---------------------------------------------------------------------------
# Site text for the chat assistant (netlify/functions/chat). Regenerated on
# every build so the assistant only answers from what the site says.
CHAT_SKIP = {"404.html", "about.html", "privacy.html", "notice-of-privacy-practices.html",
             "contact/thanks.html"}


class _TextOut(HTMLParser):
    SKIP_TAGS = {"script", "style", "svg", "form", "noscript", "button"}
    BLOCKS = {"p", "li", "h1", "h2", "h3", "h4", "div", "section", "tr", "br", "summary", "figcaption"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.skip:
            if tag not in ("br", "img", "input", "meta", "link", "source", "hr"):
                self.skip.append(tag)
            return
        if tag in self.SKIP_TAGS or "draft-note" in (a.get("class") or ""):
            self.skip.append(tag)
            return
        if tag in self.BLOCKS:
            self.out.append("\n")
        if tag in ("h1", "h2", "h3"):
            self.out.append("#" * int(tag[1]) + " ")
        if tag == "li":
            self.out.append("- ")
        if tag == "a" and (a.get("href") or "").startswith(("/", "tel:")):
            self._href = a["href"]
        if tag == "img" and a.get("alt"):
            pass

    def handle_endtag(self, tag):
        if self.skip:
            self.skip.pop()
            return
        if tag == "a" and getattr(self, "_href", None):
            href = self._href
            self._href = None
            if href.startswith("/") and not href.endswith((".pdf", ".webp", ".png")):
                self.out.append(f" ({href})")
            elif href.endswith(".pdf"):
                self.out.append(f" ({href})")
        if tag in self.BLOCKS:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)

    def text(self):
        t = re.sub(r"[ \t]+", " ", "".join(self.out))
        t = re.sub(r" *\n *", "\n", t)
        return re.sub(r"\n{2,}", "\n", t).strip()


def write_chat_knowledge():
    s = SITE
    parts = [
        "# Practice facts",
        f"Name: {s['name']} (GCLB)",
        f"Address: {s['street']}, {s['city']}",
        f"Office phone: {s['phone']}",
        f"Fax (referrals and orders): {s['fax']}",
        f"Email: {s['email']} (patient information only by encrypted email)",
        f"Hours: {s['hours']}",
        f"Website: {s['url']}",
        "Referral forms (fillable PDFs): /forms/gclb-op-referral.pdf (orthotics & prosthetics) and "
        "/forms/gclb-wound-care-order.pdf (surgical dressings / GulfCoast PostOp Kit).",
    ]
    for page in sorted((SRC / "pages").rglob("*.html")):
        rel = page.relative_to(SRC / "pages").as_posix()
        if rel in CHAT_SKIP:
            continue
        meta, body = parse(page.read_text())
        url = "/" if rel == "index.html" else "/" + rel.removesuffix(".html").removesuffix("index") .rstrip("/") + "/"
        tp = _TextOut()
        tp.feed(body)
        parts.append(f"\n\n=== PAGE {url} — {meta.get('title', '')} ===\n{tp.text()}")
    text = "\n".join(parts)
    dest = ROOT / "netlify" / "functions" / "chat" / "knowledge.mjs"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("// Generated by build.py from the site pages. Do not edit by hand.\n"
                    f"export const SITE_KNOWLEDGE = {json.dumps(text, ensure_ascii=False)};\n")
    print(f"Wrote chat knowledge ({len(text):,} chars)")


if __name__ == "__main__":
    main()
