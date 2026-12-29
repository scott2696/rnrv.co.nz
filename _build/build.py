#!/usr/bin/env python3
"""Builds the site into the repo root. Run: python3 _build/build.py"""
import json, html, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import TOOLS, GUIDES, CHECKED
ROOT = pathlib.Path(__file__).parent.parent
LINKS = json.loads((ROOT/"_build/links.json").read_text())
SITE = "https://rnrv.co.nz"; DATE = "2026-12-29"
e = html.escape
G = {g["slug"]: g for g in GUIDES}
def tool_url(t): return f"/reviews/{t['slug']}/"
def guide_url(g): return f"/guides/{g['slug']}/"
def lis(x): return "".join(f"<li>{e(i)}</li>" for i in x)
def page(path, title, desc, body, ld=None, noindex=False):
    url = SITE + path
    s = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    out = f"""<!doctype html>
<html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:type" content="website"><meta property="og:locale" content="en_NZ">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">{''.join(f'<link rel="icon" type="image/png" sizes="{n}x{n}" href="/assets/favicon-{n}.png">' for n in (48,96,144,192))}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gabarito:wght@600;800&family=Figtree:wght@400;600&display=swap">
<link rel="stylesheet" href="/assets/site.css">{s}</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="band top"><a class="logo" href="/"><svg viewBox="0 0 32 32" aria-hidden="true"><path d="M2 15 16 4l14 11-2 3-2-1.500V28H6V16.500L4 18z"/><ellipse cx="16" cy="21" rx="4" ry="5" fill="#fff"/></svg>Roost &amp; Rafter</a>
<nav aria-label="Main"><a href="/guides/">Guides</a><a href="/reviews/">Reviews</a><a href="/about/">About</a></nav></header>
<main id="main">{body}</main>
<footer class="band foot"><div><strong>Roost &amp; Rafter</strong><p>Backyard and home learning guides, written in New Zealand English for people who like making things.</p></div>
<div><strong>Guides</strong>{''.join(f'<a href="{guide_url(g)}">{e(g["name"])}</a>' for g in GUIDES)}</div>
<div><strong>Site</strong><a href="/reviews/">All reviews</a><a href="/about/">About</a><a href="/disclosure/">How we earn money</a><a href="/privacy/">Privacy</a></div>
<p class="fine">Some links on this site are affiliate links. We may earn a commission if you buy, at no extra cost to you. © 2026 Roost &amp; Rafter</p></footer>
</body></html>"""
    f = ROOT/"404.html" if path == "/404" else ROOT/path.strip("/")/"index.html"
    f.parent.mkdir(parents=True, exist_ok=True); f.write_text(out)
    if not noindex: URLS.append(url)
URLS = []
def crumbs(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(items)]}
def article(title, path):
    o = {"@type":"Organization","name":"Roost & Rafter","url":SITE+"/"}
    return {"@context":"https://schema.org","@type":"Article","headline":title,"datePublished":DATE,"dateModified":DATE,"author":o,"publisher":o,"mainEntityOfPage":SITE+path}
def rows(ts):
    return '<ul class="rows">'+"".join(f'<li><a href="{tool_url(t)}"><b>{e(t["name"])}</b><span>{e(t["line"])}</span><em>{"Not on sale when checked" if t.get("hold") else e(t["price"])}</em></a></li>' for t in ts)+"</ul>"
COOP = (ROOT/"_build/coop.svg").read_text()
YARD = (ROOT/"_build/yard.svg").read_text()
NOTE = '<p class="note">We earn a commission from some links. <a href="/disclosure/">How that works</a></p>'

page("/", "Roost & Rafter: Hens, Sheds and Home Projects NZ",
 "Free guides to chicken coops, sheds, beginner woodworking, dog training and learning at home in New Zealand, with plain reviews of paid courses.",
 f"""<section class="hero"><div class="band"><h1>Good things to build, raise and learn at home</h1>
<p>Roost &amp; Rafter has free guides for the backyard, the shed and quiet evenings. Start with a coop for four hens.</p>
<p class="acts"><a class="btn" href="/guides/chicken-coop-nz/">Plan a chicken coop</a><a class="btn alt" href="/guides/">See all guides</a></p></div>{YARD}</section>
<section class="band"><h2>Pick a project</h2><div class="jobs">{''.join(f'<a href="{guide_url(g)}"><h3>{e(g["name"])}</h3><p>{e(g["line"])}</p></a>' for g in GUIDES)}</div></section>
<section class="band tint"><h2>Before you build anything</h2><ol class="steps"><li><b>Check the rules</b>Ask your council about boundaries, consent and animals.</li><li><b>Measure twice</b>Mark the full size on the ground with string and live with it for a day.</li><li><b>Price it all</b>Count screws, paint and delivery as well as timber.</li><li><b>Start small</b>Finish one simple job before you begin a big one.</li></ol></section>
<section class="band"><h2>Paid courses and plans, reviewed</h2><p class="lead">You won't need these for most projects. If you're thinking of buying one, read this first.</p>{rows(TOOLS)}</section>
<section class="band dark"><h2>How we review</h2><p class="lead">We read the seller's page, price and refund terms, then point out what's missing. We haven't used these products ourselves unless a review says so. We don't give star ratings, and we'll tell you when free advice is enough.</p><p><a href="/about/">More about this site</a></p></section>""",
 [{"@context":"https://schema.org","@type":"WebSite","name":"Roost & Rafter","url":SITE+"/"}])
page("/guides/", "Free Home and Backyard Guides | Roost & Rafter", "Free step-by-step guides: chicken coops, sheds, beginner woodworking, dog barking, piano and languages.",
 f'<article class="band"><h1>Free guides</h1><p class="lead">Clear steps for the backyard, the workshop and the living room.</p><div class="jobs">{"".join(f"""<a href="{guide_url(g)}"><h2>{e(g["name"])}</h2><p>{e(g["line"])}</p></a>""" for g in GUIDES)}</div></article>', [crumbs([("Home","/"),("Guides","/guides/")])])
page("/reviews/", "Home Course and Plan Reviews | Roost & Rafter", "Plain reviews of paid plans and courses for hens, sheds, woodworking, dogs, piano and languages.",
 f'<article class="band"><h1>Course and plan reviews</h1><p class="lead">Prices are in US dollars, as shown by each seller on {CHECKED}.</p>{NOTE}{rows(TOOLS)}</article>', [crumbs([("Home","/"),("Reviews","/reviews/")])])
for g in GUIDES:
    p = guide_url(g)
    page(p, g["title"], g["line"]+" A free guide from Roost & Rafter.",
     f'<article class="band read"><p class="crumb"><a href="/">Home</a> / <a href="/guides/">Guides</a></p><h1>{e(g["h1"])}</h1><p class="lead">{e(g["line"])}</p><p class="by">Roost &amp; Rafter, updated {CHECKED}</p>{g["body"].replace("__COOP__",COOP)}<h2>Thinking of paying for help?</h2>{NOTE}{rows([t for t in TOOLS if t["guide"]==g["slug"]])}</article>',
     [article(g["title"],p), crumbs([("Home","/"),("Guides","/guides/"),(g["name"],p)])])
for t in TOOLS:
    p = tool_url(t); l = LINKS[t["slug"]]; aff = l["affiliate"]; href = aff or l["vendor"]
    if not href.startswith("https://"): sys.exit(f"Bad link for {t['slug']}")
    btn = "" if t.get("hold") and not aff else f'<p><a class="btn" href="{e(href)}" rel="{"sponsored " if aff else ""}nofollow noopener" target="_blank">Visit {e(t["name"])}</a></p>'
    g = G[t["guide"]]; alts = [x for x in TOOLS if x["guide"]==t["guide"] and x is not t]
    page(p, t["title"], f"{t['line']} See the price, what you get and what to check first.",
     f"""<article class="band read"><p class="crumb"><a href="/">Home</a> / <a href="/reviews/">Reviews</a></p><h1>{e(t["name"])} review</h1><p class="lead">{e(t["line"])}</p><p class="by">Roost &amp; Rafter, checked {CHECKED}. Based on the vendor's published information. We haven't used it ourselves.</p>
<dl class="facts"><div><dt>Price shown</dt><dd>{e(t["price"])}</dd></div><div><dt>Refund period</dt><dd>{e(t["refund"])}</dd></div><div><dt>Best for</dt><dd>{e(t["best"])}</dd></div></dl>
<h2>Our view</h2><p>{e(t["verdict"])}</p>{btn}{NOTE if aff else ''}
<h2>What it does</h2><ul>{lis(t["does"])}</ul><h2>What we like</h2><ul class="yes">{lis(t["good"])}</ul><h2>Check before you buy</h2><ul class="ask">{lis(t["watch"])}</ul>
<h2>Try the free guide first</h2><p>Our guide to <a href="{guide_url(g)}">{e(g["name"][0].lower()+g["name"][1:]) if not g["name"].startswith(("AI","Google")) else e(g["name"])}</a> covers the steps.</p>{"<h2>Alternatives</h2>"+rows(alts) if alts else ""}</article>""",
     [article(t["title"],p), crumbs([("Home","/"),("Reviews","/reviews/"),(t["name"],p)])])
page("/about/", "About Roost & Rafter", "What Roost & Rafter covers, how reviews are written and where our advice comes from.",
 '<article class="band read"><h1>About this site</h1><p class="lead">Roost &amp; Rafter is a site of free guides for home projects.</p><p>We cover hens, sheds, woodworking, dogs, and learning music or a language at home. We write with New Zealand in mind and link to official pages where rules matter. Rules change, so check them before you build.</p><h2>How reviews are written</h2><p>We work from the seller\'s public page, price and refund terms. If we have used a product ourselves, the review will say so. We don\'t publish star ratings or invented testimonials.</p><h2>Looking for motorhomes?</h2><p>This web address used to belong to a motorhome business. Roost &amp; Rafter doesn\'t sell or service vehicles and isn\'t part of that business.</p></article>')
page("/disclosure/", "How We Earn Money | Roost & Rafter", "Roost & Rafter earns commission from some links. Here is how it works and what it does not change.",
 '<article class="band read"><h1>How we earn money</h1><p class="lead">Some links on this site are affiliate links.</p><p>If you click one and buy, the seller may pay us a commission. You pay the same price. Many of the products we cover are sold through ClickBank, which tracks the sale.</p><h2>What it doesn\'t change</h2><p>Commission gives us a reason to want you to buy, so judge our reviews with that in mind. We list drawbacks on every review and point to free options when they do the job. Vendors don\'t see or approve reviews before they go up.</p></article>')
page("/privacy/", "Privacy | Roost & Rafter", "What information Roost & Rafter collects and what happens when you follow a link to a seller.",
 '<article class="band read"><h1>Privacy</h1><p class="lead">We don\'t ask for your details, and this site sets no advertising or analytics cookies of its own.</p><p>Our hosting and security providers, GitHub and Cloudflare, process technical data such as your IP address to deliver the site. Fonts load from Google, which receives your IP address too.</p><p>If you follow a link to a seller, that seller and its affiliate network may set cookies to record where you came from. Their own privacy policies apply.</p></article>')
page("/404", "Page not found | Roost & Rafter", "That page isn't here.", '<article class="band read"><h1>That page isn\'t here</h1><p class="lead">Try the <a href="/guides/">guides</a> or the <a href="/reviews/">reviews</a>.</p></article>', noindex=True)
(ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{u}</loc><lastmod>{DATE}</lastmod></url>" for u in URLS)+"</urlset>\n")
bots = ["AhrefsBot","SemrushBot","MJ12bot","DotBot","rogerbot","serpstatbot","SISTRIX Crawler"]
(ROOT/"robots.txt").write_text("".join(f"User-agent: {b}\nDisallow: /\n\n" for b in bots)+f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print(len(URLS), "pages;", sum(1 for k,v in LINKS.items() if isinstance(v,dict) and v["affiliate"]), "affiliate links set")
