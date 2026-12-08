V="1.1.0"; PH="919820012345"; TEL="+91 98200 12345"; MAIL="kunalcreativearts@gmail.com"
ADDR="Shop No. 3 & 38, Jai Jawan Co-op Housing Society / Market, Sector 17, Vashi, Navi Mumbai, Maharashtra 400703"
def ic(d): return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
I=dict(phone="M5 3h4l2 5-2.500 1.500a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2",
mail="M3 6h18v12H3zM3 7l9 7 9-7",pin="M12 21s7-6 7-12a7 7 0 0 0-14 0c0 6 7 12 7 12zM12 7a2 2 0 1 0 0 4 2 2 0 0 0 0-4",
chat="M4 20l1.500-4.500A8.500 8.500 0 1 1 8.500 18.500zM9 9c0 3 3 6 6 6",truck="M2 6h12v10H2zM14 10h4l3 3v3h-7M6 16a2 2 0 1 0 .1 0M17 16a2 2 0 1 0 .1 0",
award="M12 3a6 6 0 1 0 0 12 6 6 0 0 0 0-12M9 14l-2 7 5-3 5 3-2-7",layers="M12 3l9 5-9 5-9-5zM3 12l9 5 9-5M3 16l9 5 9-5",
shake="M3 8l4-2 5 2 5-2 4 2v7l-3 1-5 4-7-5-3-1zM12 8l-4 4 2 2 4-3 5 5",img="M3 4h18v16H3zM3 17l5-5 4 4 3-3 6 6M16 8h.1",pen="M4 20l4-1L20 7l-3-3L5 16z")
S=[("Visiting cards","Matte, gloss and textured cards that carry your brand."),("Wedding cards","Invitations with foil, embossing and custom layouts."),
("Catalogs and brochures","Company profiles, product catalogs and folded leaflets."),("Banners and posters","Standees, flex banners and posters for shops and events."),
("Labels and stickers","Die-cut and roll labels for packaging and promotions."),("T-shirt printing","Custom tees for teams, events and gifting."),
("Mug printing","Photo and logo mugs, single pieces or in bulk."),("Laser marking","Permanent marking for nameplates, tools and gifts.")]
IM={"Visiting cards":("card","Business card mockup with colorful logo"),"Wedding cards":("wedding","Maroon and gold wedding invitation with envelope"),
"Catalogs and brochures":("brochure","Corporate brochure cover and inside spread"),"Labels and stickers":("stickers","Printed round sticker sheets"),
"T-shirt printing":("tshirt","White T-shirt with colorful paint splash print"),"Mug printing":("mug","White mug printed with a colorful logo"),
"Laser marking":("nameplate","Laser engraved brushed metal nameplate"),"Business stationery":("card","Business card mockup with colorful logo"),
"Event printing":("wedding","Maroon and gold wedding invitation with envelope"),"Packaging":("stickers","Printed round sticker sheets"),
"Personalized gifts":("mug","White mug printed with a colorful logo"),"Marketing material":("brochure","Corporate brochure cover and inside spread"),
"Signage":("nameplate","Laser engraved brushed metal nameplate"),"Our workshop":("workshop","Inside the print shop with offset press and paper stock"),
"Visiting card":("card","Business card mockup with colorful logo"),"Wedding invitation":("wedding","Maroon and gold wedding invitation with envelope"),
"Brochure":("brochure","Corporate brochure cover and inside spread"),"Printed mug":("mug","White mug printed with a colorful logo"),
"Printed T-shirt":("tshirt","White T-shirt with colorful paint splash print"),"Engraved plate":("nameplate","Laser engraved brushed metal nameplate"),
"Labels and stickers ":("stickers","Printed round sticker sheets")}
def ph(t,k=None):
    k=k or t
    if k in IM:
        f,a=IM[k];return f'<div class="ph"><img src="assets/img/{f}.webp?v={V}" alt="{a}" width="1000" loading="lazy" decoding="async"></div>'
    return f'<div class="ph" role="img" aria-label="{t} image placeholder">{ic(I["img"])}<span>{t}</span></div>'
def wa(m="Hello, I would like a quote."):
    from urllib.parse import quote
    return f"https://wa.me/{PH}?text={quote(m)}"
def cards(items): return '<div class="grid">'+"".join(f'<article class="card rv">{ph(n)}<h3>{n}</h3><p>{d}</p><a href="{wa("Hello, I need a quote for "+n+".")}" target="_blank" rel="noopener">Ask on WhatsApp</a></article>' for n,d in items)+'</div>'
def sec(h,body,p="",cls=""): return f'<section class="{cls}"><div class="wrap"><h2 class="rv">{h}</h2>'+(f'<p class="lead rv">{p}</p>' if p else "")+body+'</div></section>'
def tiles(items): return '<div class="grid">'+"".join(f'<div class="tile rv">{ic(I[i])}<h3>{a}</h3><p>{b}</p></div>' for i,a,b in items)+'</div>'
why=tiles([("truck","Fast turnaround","On-time delivery"),("award","Quality printing","Vibrant and durable"),("layers","Wide range","Print and customization"),("shake","Trusted service","For businesses and individuals")])
steps='<ol class="steps">'+"".join(f'<li class="rv"><h3>{a}</h3><p>{b}</p></li>' for a,b in [("Share your idea","Send your design or requirement on WhatsApp."),("Approve the proof","We confirm size, material, price and artwork."),("We print","Offset, digital or laser, as the job needs."),("Collect or receive","Pick up in Vashi or arrange delivery.")])+'</ol>'
faq="".join(f'<details class="rv"><summary>{q}</summary><p>{a}</p></details>' for q,a in [("Can you design the artwork?","Yes. Share your logo and text and ask us for a design."),("Which file formats should I send?","PDF, AI, CDR or high-resolution images work best."),("How long will my order take?","It depends on quantity and finish. We confirm the date with your quote.")])
cta=f'<section class="cta"><div class="wrap rv"><h2>Have something to print?</h2><p>Tell us the item, size and quantity.</p><a class="btn light" href="contact.html">Get a quote</a></div></section>'
prods=[("Business stationery","Letterheads, envelopes, bill books and ID cards."),("Event printing","Invitations, passes, backdrops and standees."),("Packaging","Boxes, tags, sleeves and product labels."),("Personalized gifts","Mugs, T-shirts, keychains and engraved items."),("Marketing material","Flyers, catalogs, posters and brochures."),("Signage","Nameplates, boards and shop branding.")]
def hero(h,p): return f'<section class="hero"><img class="bg" src="assets/img/hero.webp?v={V}" alt="" aria-hidden="true" fetchpriority="high"><div class="wrap"><h1>{h}</h1><p>{p}</p><a class="btn" href="contact.html">Get a quote</a> <a class="btn ghost" href="{wa()}" target="_blank" rel="noopener">{ic(I["chat"])} WhatsApp us</a></div></section>'
gal='<div class="filters">'+"".join(f'<button data-f="{f}" aria-pressed="{str(f=="All").lower()}">{f}</button>' for f in ["All","Cards","Marketing","Gifts"])+'</div><div class="grid">'+"".join(f'<button class="shot rv" data-c="{c}">{ph(n)}</button>' for n,c in [("Visiting card","Cards"),("Wedding invitation","Cards"),("Brochure","Marketing"),("Standee","Marketing"),("Printed mug","Gifts"),("Printed T-shirt","Gifts"),("Labels and stickers ","Marketing"),("Engraved plate","Gifts")])+'</div><dialog id="box"><div></div><button class="btn">Close</button></dialog>'
form='<form id="quote" class="rv"><label>Name<input name="Name" required></label><label>Phone<input name="Phone" type="tel" required></label><label>Service<select name="Service">'+"".join(f'<option>{n}</option>' for n,_ in S)+'</select></label><label>Details<textarea name="Details" rows="4" placeholder="Size, quantity, date needed"></textarea></label><button class="btn">Send on WhatsApp</button></form>'
info=f'<ul class="info rv"><li>{ic(I["phone"])}<a href="tel:+{PH}">{TEL}</a></li><li>{ic(I["mail"])}<a href="mailto:{MAIL}">{MAIL}</a></li><li>{ic(I["pin"])}<span>{ADDR}</span></li></ul>'
mp='<iframe title="Map" loading="lazy" src="https://www.google.com/maps?q=Kunal+Creative+Arts+Sector+17+Vashi&output=embed"></iframe>'
P={
"index":("Home",hero("Complete printing and branding solutions","Offset and digital printing, from business essentials to personalized gifts, with quality and speed.")+sec("Why print with us",why,cls="band")+sec("What we print",cards(S),"For individuals, businesses and events.")+sec("Products for every need",cards(prods[:3]),cls="band")+sec("How an order works",steps)+sec("Recent work",'<div class="grid">'+"".join(f'<div class="rv">{ph("Sample work "+str(i),k)}</div>' for i,k in enumerate(["Wedding invitation","Brochure","Labels and stickers ","Engraved plate"],1))+'</div><p><a class="btn" href="gallery.html">View gallery</a></p>',cls="band")+sec("Common questions",faq)+cta),
"about":("About Us",hero("A print shop in Vashi","Design, print and customization under one roof in Sector 17.")+sec("Who we are",f'<div class="split"><p class="rv">Kunal Creative Arts handles offset and digital printing, branding material, personalized gifts and laser marking for customers in Navi Mumbai.</p><div class="rv">{ph("Our workshop")}</div></div>')+sec("What you can expect",why,cls="band")+sec("How we work",steps)+cta),
"services":("Services",hero("Printing services","Choose a service and ask for a quote.")+sec("All services",cards(S))+sec("Common questions",faq,cls="band")+cta),
"products":("Products",hero("Products","Printed and customized items for work, events and gifting.")+sec("Browse by need",cards(prods))+cta),
"gallery":("Gallery",hero("Gallery","A look at the kinds of work we print.")+sec("Our work",gal)+cta),
"contact":("Contact Us",hero("Get a quote","Fill in the form and it opens in WhatsApp, ready to send.")+sec("Contact us",f'<div class="split">{form}<div>{info}{mp}</div></div>'))}
logo=f'<a href="index.html?v={V}" class="logo"><img src="assets/logo.svg?v={V}" alt="Kunal Creative Arts" width="220" height="60"></a>'
for k,(t,body) in P.items():
    def a(f,n): return f'<a href="{f}.html"'+(' aria-current="page"' if f==k else '')+f'>{n}</a>'
    drop='<div class="drop">'+a("services","Services ▾")+'<div>'+"".join(f'<a href="services.html">{n}</a>' for n,_ in S)+'</div></div>'
    nav=a("index","Home")+a("about","About Us")+drop+a("products","Products")+a("gallery","Gallery")+a("contact","Contact Us")
    open(k+".html","w").write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} | Kunal Creative Arts, Vashi</title><meta name="description" content="Offset and digital printing, cards, banners, gifts and laser marking in Vashi, Navi Mumbai."><link rel="icon" href="assets/mark.svg?v={V}"><link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="assets/style.css?v={V}"></head><body>
<header><div class="wrap top"><a href="tel:+{PH}">{ic(I["phone"])}{TEL}</a><a href="mailto:{MAIL}">{ic(I["mail"])}{MAIL}</a></div><div class="wrap bar">{logo}<button class="menu" aria-label="Menu" aria-expanded="false">{ic("M4 7h16M4 12h16M4 17h16")}</button><nav>{nav}<a class="btn" href="contact.html">Get a quote</a></nav></div></header>
<main>{body}</main>
<footer><div class="wrap split"><div>{logo}<p>Design, print and customize.</p></div>{info}</div></footer>
<a class="float" href="{wa()}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{ic(I["chat"])}</a>
<div class="dock"><a href="tel:+{PH}">{ic(I["phone"])}Call</a><a href="{wa()}" target="_blank" rel="noopener">{ic(I["chat"])}WhatsApp</a><a href="contact.html">{ic(I["pen"])}Get a quote</a></div>
<script src="assets/main.js?v={V}"></script></body></html>''')
import os; os.makedirs("assets",exist_ok=True)
K='<path fill="#f6b21b" d="M4 4h12v26L4 40z"/><path fill="#3346a8" d="M16 28L38 4h16L22 38z"/><path fill="#951b3f" d="M4 40l18-14 30 30H36L16 38v18H4z"/>'
open("assets/mark.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 60">{K}</svg>')
open("assets/logo.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 60">{K}<g font-family="Arial" fill="#151a38"><g font-size="21" font-weight="bold"><text x="62" y="21">Kunal</text><text x="62" y="42">Creative Arts</text></g><text x="62" y="56" font-size="10">Design | Print | Customize</text></g></svg>')
