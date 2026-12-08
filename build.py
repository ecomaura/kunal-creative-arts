"""Kunal Creative Arts site generator. Edit this file, then run: python3 build.py"""
import os
from html import escape as E
from urllib.parse import quote

V = "2.0.0"
PH = "919892346012"
TEL = "+91 98923 46012"
LAND = "022 3184 6995"
LAND_TEL = "+912231846995"
MAIL = "kunalcreativeart@gmail.com"
SITE = "www.kunalcreativearts.com"
PERSON = "Jitendra Gupta"
ADDR = "Shop No. 3 & 38, Jai Jawan Market, Sector 17, Vashi, Navi Mumbai - 400 703."
TAGS = ["Designing", "Printing", "Advertising", "Gifting"]

def ic(d):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'

I = dict(
    phone="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2",
    mail="M3 6h18v12H3zM3 7l9 7 9-7",
    pin="M12 21s7-6 7-12a7 7 0 0 0-14 0c0 6 7 12 7 12zM12 7a2 2 0 1 0 0 4 2 2 0 0 0 0-4",
    chat="M4 20l1.5-4.5A8.5 8.5 0 1 1 8.5 18.5zM9 9c0 3 3 6 6 6",
    truck="M2 6h12v10H2zM14 10h4l3 3v3h-7M6 16a2 2 0 1 0 .1 0M17 16a2 2 0 1 0 .1 0",
    award="M12 3a6 6 0 1 0 0 12 6 6 0 0 0 0-12M9 14l-2 7 5-3 5 3-2-7",
    layers="M12 3l9 5-9 5-9-5zM3 12l9 5 9-5M3 16l9 5 9-5",
    shake="M3 8l4-2 5 2 5-2 4 2v7l-3 1-5 4-7-5-3-1zM12 8l-4 4 2 2 4-3 5 5",
    pen="M4 20l4-1L20 7l-3-3L5 16z",
    user="M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0",
    globe="M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18",
)

# id, title, blurb, items, image key, image alt
G = [
    ("design", "Designing and digital print", "Artwork and everyday digital printing, from a single page to bulk runs.",
     ["Graphic Designing", "Multicolour Printing", "Digital Colour Print", "Digital B/W Print", "Barcode Printing"],
     "workshop", "Inside the print shop with offset press and paper stock"),
    ("stationery", "Cards and stationery", "Business, event and office printing that carries your name.",
     ["Business Cards", "Letter Head", "ID Card", "Wedding Card", "Brochure", "Leaflet & Flyers", "Paper Bag", "Conference Kit", "Wristband"],
     "card", "Business card mockup with colorful logo"),
    ("advertising", "Advertising and signage", "Boards, banners and displays for shops, events and campaigns.",
     ["Flex/Vinyl Print", "Oneway Vision", "Sunboard Signage", "Translit", "Banner/Poster", "Canopy", "Standy"],
     None, None),
    ("gifting", "Gifting and personalised items", "Printed and engraved items for teams, events and clients.",
     ["T-shirt Printing", "Mug Printing", "Pen Printing", "Cap Printing", "Keychain", "Umbrella Printing", "Laser Engraving"],
     "mug", "White mug printed with a colorful logo"),
]
ALL_ITEMS = [i for g in G for i in g[3]]

# name, description, image key, alt
PRODUCTS = [
    ("Business Cards", "Matte, gloss and textured cards.", "card", "Business card mockup with colorful logo"),
    ("Wedding Card", "Invitations with foil, embossing and custom layouts.", "wedding", "Maroon and gold wedding invitation with envelope"),
    ("Brochure", "Company profiles, catalogs and folded leaflets.", "brochure", "Corporate brochure cover and inside spread"),
    ("Barcode Printing", "Barcode labels and stickers for products and packs.", "stickers", "Printed round sticker sheets"),
    ("T-shirt Printing", "Custom tees for teams, events and gifting.", "tshirt", "White T-shirt with colorful paint splash print"),
    ("Mug Printing", "Photo and logo mugs, single pieces or in bulk.", "mug", "White mug printed with a colorful logo"),
    ("Laser Engraving", "Permanent marking for nameplates, tools and gifts.", "nameplate", "Laser engraved brushed metal nameplate"),
]

def img(key, alt):
    return f'<div class="ph"><img src="assets/img/{key}.webp?v={V}" alt="{E(alt)}" width="1000" loading="lazy" decoding="async"></div>'

def wa(m="Hello, I would like a quote."):
    return f"https://wa.me/{PH}?text={quote(m)}"

def sec(h, body, p="", cls="", id=""):
    i = f' id="{id}"' if id else ""
    lead = f'<p class="lead">{p}</p>' if p else ""
    return f'<section class="{cls}"{i}><div class="wrap"><h2>{h}</h2>{lead}{body}</div></section>'

def checklist(items, cls="spec"):
    return f'<ul class="{cls}">' + "".join(
        f'<li><a href="{wa("Hello, I need a quote for " + n + ".")}" target="_blank" rel="noopener">{E(n)}</a></li>' for n in items) + '</ul>'

def pcards(items):
    return '<div class="grid">' + "".join(
        f'<article class="card">{img(k, a)}<h3>{E(n)}</h3><p>{E(d)}</p><a href="{wa("Hello, I need a quote for " + n + ".")}" target="_blank" rel="noopener">Ask on WhatsApp</a></article>'
        for n, d, k, a in items) + '</div>'

def tiles(items):
    return '<div class="grid">' + "".join(f'<div class="tile">{ic(I[i])}<h3>{a}</h3><p>{b}</p></div>' for i, a, b in items) + '</div>'

why = tiles([("truck", "Fast turnaround", "On-time delivery"), ("award", "Quality printing", "Vibrant and durable"),
             ("layers", "Wide range", "Print and customization"), ("shake", "Trusted service", "For businesses and individuals")])
steps = '<ol class="steps">' + "".join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in [
    ("Share your idea", "Send your design or requirement on WhatsApp."),
    ("Approve the proof", "We confirm size, material, price and artwork."),
    ("We print", "Digital, offset or laser, as the job needs."),
    ("Collect or receive", "Pick up in Vashi or arrange delivery.")]) + '</ol>'
faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in [
    ("Can you design the artwork?", "Yes. Share your logo and text and ask us for a design."),
    ("Which file formats should I send?", "PDF, AI, CDR or high-resolution images work best."),
    ("How long will my order take?", "It depends on quantity and finish. We confirm the date with your quote.")])
cta = (f'<section class="cta"><div class="wrap"><h2>Have something to print?</h2>'
       f'<p>Call {PERSON} on <a href="tel:+{PH}">{TEL}</a> or tell us the item, size and quantity.</p>'
       f'<a class="btn dark" href="contact.html">Get a quote</a></div></section>')

def panels():
    out = ""
    for gid, t, b, items, _, _ in G:
        lis = "".join(f"<li>{E(x)}</li>" for x in items[:4])
        out += f'<article class="panel"><h3>{t}</h3><p>{b}</p><ul class="spec">{lis}</ul><a href="services.html#{gid}">See all {len(items)} items</a></article>'
    return f'<div class="grid four">{out}</div>'

def tagline():
    return '<p class="tag">' + " ".join(f"<span>{t}</span>" for t in TAGS) + '</p>'

def hero(h, p, home=False):
    wedge = f'<div class="wedge" aria-hidden="true"><img src="assets/mark-black.svg?v={V}" alt="" width="200" height="220"></div>' if home else '<div class="wedge" aria-hidden="true"></div>'
    tag = tagline() if home else ""
    return (f'<section class="hero{"" if home else " sm"}">{wedge}<div class="wrap"><div>'
            f'<h1>{h}</h1>{tag}<p>{p}</p>'
            f'<a class="btn" href="contact.html">Get a quote</a> '
            f'<a class="btn ghost" href="{wa()}" target="_blank" rel="noopener">{ic(I["chat"])} WhatsApp us</a></div></div></section>')

GAL = [("Business cards", "Cards", "card", "Business card mockup with colorful logo"),
       ("Wedding card", "Cards", "wedding", "Maroon and gold wedding invitation with envelope"),
       ("Brochure", "Marketing", "brochure", "Corporate brochure cover and inside spread"),
       ("Barcode labels", "Marketing", "stickers", "Printed round sticker sheets"),
       ("Mug printing", "Gifts", "mug", "White mug printed with a colorful logo"),
       ("T-shirt printing", "Gifts", "tshirt", "White T-shirt with colorful paint splash print"),
       ("Laser engraving", "Gifts", "nameplate", "Laser engraved brushed metal nameplate")]
gal = ('<div class="filters">' + "".join(f'<button data-f="{f}" aria-pressed="{str(f == "All").lower()}">{f}</button>' for f in ["All", "Cards", "Marketing", "Gifts"]) +
       '</div><div class="grid">' + "".join(f'<button class="shot" data-c="{c}">{img(k, a)}</button>' for n, c, k, a in GAL) +
       '</div><dialog id="box"><div></div><button class="btn">Close</button></dialog>')

opts = "".join(f'<optgroup label="{E(t)}">' + "".join(f"<option>{E(x)}</option>" for x in items) + '</optgroup>' for _, t, _, items, _, _ in G)
form = (f'<form id="quote" data-wa="{PH}"><label>Name<input name="Name" required></label>'
        f'<label>Phone<input name="Phone" type="tel" required></label>'
        f'<label>Item<select name="Item">{opts}</select></label>'
        f'<label>Details<textarea name="Details" rows="4" placeholder="Size, quantity, date needed"></textarea></label>'
        f'<button class="btn">Send on WhatsApp</button></form>')
info = (f'<ul class="info"><li>{ic(I["user"])}<span>{PERSON}</span></li>'
        f'<li>{ic(I["phone"])}<a href="tel:+{PH}">{TEL}</a></li>'
        f'<li>{ic(I["phone"])}<a href="tel:{LAND_TEL}">{LAND}</a></li>'
        f'<li>{ic(I["mail"])}<a href="mailto:{MAIL}">{MAIL}</a></li>'
        f'<li>{ic(I["globe"])}<span>{SITE}</span></li>'
        f'<li>{ic(I["pin"])}<span>{E(ADDR)}</span></li></ul>')
mp = '<iframe title="Map" loading="lazy" src="https://www.google.com/maps?q=Jai+Jawan+Market+Sector+17+Vashi&output=embed"></iframe>'

recent = '<div class="grid">' + "".join(f'<div>{img(k, a)}</div>' for _, _, k, a in GAL[1:5]) + '</div><p><a class="btn" href="gallery.html">View gallery</a></p>'
spec_all = f'<ul class="spec cols">' + "".join(
    f'<li><a href="{wa("Hello, I need a quote for " + n + ".")}" target="_blank" rel="noopener">{E(n)}</a></li>' for n in ALL_ITEMS) + '</ul>'

def service_sections():
    out = ""
    for n, (gid, t, b, items, k, a) in enumerate(G):
        media = f'<div>{img(k, a)}</div>' if k else ""
        cls = "dark" if n % 2 else ""
        body = f'<div class="split{" one" if not k else ""}">{media}{checklist(items)}</div>'
        out += sec(t, body, b, cls, gid)
    return out

P = {
    "index": ("Home", hero("Kunal Creative Arts", "Design, print, advertise and gift from one shop in Vashi, Navi Mumbai.", True)
              + sec("What we do", panels()) + sec("Our specialities", spec_all, "Tap any item to ask for a quote on WhatsApp.", "dark")
              + sec("Recent work", recent) + sec("Why print with us", why, cls="band") + sec("How an order works", steps)
              + sec("Common questions", faq, cls="band") + cta),
    "about": ("About Us", hero("A print shop in Vashi", "Designing, printing, advertising and gifting under one roof in Sector 17.")
              + sec("Who we are", f'<div class="split"><p>Kunal Creative Arts handles graphic designing, digital and multicolour printing, signage, branded gifts and laser engraving for customers in Navi Mumbai. Visit Shop No. 3 &amp; 38 in Jai Jawan Market, or call {PERSON} to discuss your job.</p><div>{img("workshop", "Inside the print shop with offset press and paper stock")}</div></div>')
              + sec("What you can expect", why, cls="band") + sec("How we work", steps) + cta),
    "services": ("Services", hero("Everything we print and make", "Pick an item and ask for a quote on WhatsApp.") + service_sections() + sec("Common questions", faq, cls="band") + cta),
    "products": ("Products", hero("Products", "A few of the things we print and customize.") + sec("Popular products", pcards(PRODUCTS)) + sec("Need something else?", f'<p>The full list is on the <a href="services.html">services page</a>, or send us what you need on <a href="{wa()}" target="_blank" rel="noopener">WhatsApp</a>.</p>', cls="band") + cta),
    "gallery": ("Gallery", hero("Gallery", "A look at the kinds of work we print.") + sec("Our work", gal) + cta),
    "contact": ("Contact Us", hero("Get a quote", "Fill in the form and it opens in WhatsApp, ready to send.") + sec("Contact us", f'<div class="split">{form}<div>{info}{mp}</div></div>')),
}

def logo():
    return (f'<a href="index.html" class="logo"><img src="assets/mark-white.svg?v={V}" alt="" width="44" height="48">'
            f'<span><b>Kunal Creative Arts</b><small>{" | ".join(TAGS)}</small></span></a>')

for k, (t, body) in P.items():
    def a(f, n): return f'<a href="{f}.html"' + (' aria-current="page"' if f == k else '') + f'>{n}</a>'
    drop = '<div class="drop">' + a("services", "Services ▾") + '<div>' + "".join(f'<a href="services.html#{g[0]}">{g[1]}</a>' for g in G) + '</div></div>'
    nav = a("index", "Home") + a("about", "About Us") + drop + a("products", "Products") + a("gallery", "Gallery") + a("contact", "Contact Us")
    open(k + ".html", "w").write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} | Kunal Creative Arts, Vashi</title><meta name="description" content="Designing, printing, advertising and gifting in Vashi, Navi Mumbai. Business cards, wedding cards, flex, T-shirts, mugs and laser engraving."><meta name="theme-color" content="#050505"><link rel="icon" href="assets/mark.svg?v={V}"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;600&display=swap" rel="stylesheet"><link rel="stylesheet" href="assets/style.css?v={V}"></head><body>
<header><div class="top"><div class="wrap"><a href="tel:+{PH}">{ic(I["phone"])}{TEL}</a><a href="tel:{LAND_TEL}">{ic(I["phone"])}{LAND}</a><a href="mailto:{MAIL}">{ic(I["mail"])}{MAIL}</a></div></div><div class="wrap bar">{logo()}<button class="menu" aria-label="Menu" aria-expanded="false">{ic("M4 7h16M4 12h16M4 17h16")}</button><nav>{nav}<a class="btn" href="contact.html">Get a quote</a></nav></div></header>
<main>{body}</main>
<footer><div class="wrap split"><div>{logo()}<p>Shop No. 3 &amp; 38, Jai Jawan Market, Sector 17, Vashi.</p></div>{info}</div></footer>
<a class="float" href="{wa()}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ic(I["chat"])}</a>
<div class="dock"><a href="tel:+{PH}">{ic(I["phone"])}Call</a><a href="{wa()}" target="_blank" rel="noopener">{ic(I["chat"])}WhatsApp</a><a href="contact.html">{ic(I["pen"])}Get a quote</a></div>
<script src="assets/main.js?v={V}"></script></body></html>''')

# Brand marks, traced from the business card monogram
os.makedirs("assets", exist_ok=True)
vb, d = open("assets/kc-path.txt").read().split("\n", 1)
x, y, w, h = map(float, vb.split())
def mark(fill): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"><path fill="{fill}" fill-rule="evenodd" d="{d}"/></svg>'
open("assets/mark-black.svg", "w").write(mark("#050505"))
open("assets/mark-white.svg", "w").write(mark("#ffffff"))
s = 44 / max(w, h)
open("assets/mark.svg", "w").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#FFA10F"/>'
    f'<path transform="translate({32 - (x + w / 2) * s:.2f} {32 - (y + h / 2) * s:.2f}) scale({s:.4f})" fill="#050505" fill-rule="evenodd" d="{d}"/></svg>')
