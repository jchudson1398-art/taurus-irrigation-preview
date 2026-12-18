#!/usr/bin/env python3
"""Builds the static pages of the Taurus Irrigation concept site.

Run from the repository root:  python3 tools/build_pages.py
Shared header/footer live here; the homepage body is tools/home-main.html.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
JOBBER = "https://clienthub.getjobber.com/client_hubs/b98403da-4b73-4b3d-b58d-b611b95be5ef"
NEW_CLIENT = JOBBER + "/public/work_request/new?source=social_media"
EXISTING_CLIENT = JOBBER + "/login/new"

NAV = [("services.html", "Services", "services"), ("about.html", "Our Story", "about"), ("contact.html", "Contact", "contact")]


def header(active):
    links = "".join(
        f'<a href="{h}" data-nav="{key}"{" aria-current=\"page\"" if key == active else ""}>{t}</a>' for h, t, key in NAV)
    moblinks = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if key == active else ""}>{t}</a>' for h, t, key in NAV)
    return f'''<div class="topbar"><div class="wrap"><span>Locally owned · Austin, Texas · Since 2007</span><a href="tel:+15122330267">512.233.0267</a></div></div>
<header class="site"><div class="wrap">
  <a class="logo" href="index.html" aria-label="Taurus Irrigation home"><img src="assets/logo.png" alt="Taurus Irrigation" width="1000" height="435"></a>
  <nav class="main" aria-label="Main">
    {links}
    <a class="btn solid" href="contact.html">Request Service</a>
    <button type="button" class="menubtn" aria-label="Open menu" aria-expanded="false" aria-controls="mobnav"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="bars" d="M4 7h16M4 12h16M4 17h16"/><path class="close" d="M6 6l12 12M18 6L6 18"/></svg></button>
  </nav>
</div>
<div class="mobnav" id="mobnav" hidden><div class="wrap">
  <a href="index.html"{' aria-current="page"' if active == "home" else ""}>Home</a>
  {moblinks}
  <div class="mobcontact"><a href="tel:+15122330267">Call 512.233.0267</a><a href="sms:+15128831172">Text 512.883.1172</a></div>
</div></div>
</header>'''


TOUCH = '''<section class="touch" id="contact"><div class="wrap split">
  <div class="reveal"><p class="eyebrow both">Get in touch</p><h2>Make the most of your outdoors.</h2><p>Whether it's a repair, a new irrigation system or lighting that changes how you enjoy your garden, we'd love to hear from you.</p></div>
  <div class="reveal"><div class="stack">
    <a class="btn light" href="contact.html">New &amp; Existing Client Requests</a>
    <a class="btn ghost" href="tel:+15122330267">Call 512.233.0267</a>
    <a class="btn ghost" href="sms:+15128831172">Text 512.883.1172</a>
  </div><p class="hours">Monday – Friday, 7:30 AM – 4:30 PM</p></div>
</div></section>'''

FOOTER = '''<footer><div class="wrap">
  <div class="cols">
    <div><img src="assets/logo-footer.png" alt="Taurus Irrigation" width="1000" height="435"><div>Austin, Texas · Since 2007<br>Licensed &amp; insured · #16729</div></div>
    <div><h4>Explore</h4><ul><li><a href="services.html">Services</a></li><li><a href="drip-irrigation.html">Drip irrigation</a></li><li><a href="maintenance.html">Maintenance plans</a></li><li><a href="repairs.html">Repairs</a></li><li><a href="services.html#lighting">Outdoor lighting</a></li><li><a href="about.html">Our story</a></li></ul></div>
    <div><h4>Contact</h4><ul><li><a href="tel:+15122330267">Call 512.233.0267</a></li><li><a href="sms:+15128831172">Text 512.883.1172</a></li><li><a href="mailto:info@taurusirrigation.com">info@taurusirrigation.com</a></li><li><a href="contact.html">Contact page</a></li></ul></div>
  </div>
  <div class="fine"><span>Private website concept · Team and job-site photos from Taurus Irrigation's existing website; some service imagery is illustrative.</span><a href="https://www.taurusirrigation.com/" target="_blank" rel="noopener">Original Taurus website</a></div>
</div></footer>'''


def page(filename, active, title, desc, main, touch=True):
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="assets/site.css">
</head>
<body id="top">
{header(active)}

<main>
{main.strip()}

{TOUCH if touch else ""}
</main>

{FOOTER}
<script src="assets/site.js"></script>
</body>
</html>
'''
    (ROOT / filename).write_text(html)
    print("wrote", filename, len(html))


def hero(eyebrow, h1, lede, img, alt="", pos="center"):
    return f'''<section class="pagehero">
  <img src="assets/photos/{img}" alt="{alt}" style="object-position:{pos}">
  <div class="wrap"><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="lede">{lede}</p></div>
</section>'''


def row(id_, eyebrow, h, body, img, alt, flip=False, link=None, small=False):
    more = f'<a class="link" href="{link[0]}">{link[1]}</a>' if link else ""
    fig = f'<div class="ph{" small" if small else ""} reveal"><img src="assets/photos/{img}" alt="{alt}" loading="lazy"></div>'
    txt = f'<div class="reveal"><p class="eyebrow">{eyebrow}</p><h3>{h}</h3>{body}{more}</div>'
    return f'<div class="svcrow{" flip" if flip else ""}" id="{id_}">{fig}{txt}</div>'


def faq(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)


# ---------------------------------------------------------------- home
home = (ROOT / "tools/home-main.html").read_text()
for a, b in [
    ('href="#contact"', 'href="contact.html"'),
    ('<a href="#smart-water"><div class="th">', '<a href="services.html#irrigation"><div class="th">'),
    ('<a href="#conserve"><div class="th">', '<a href="services.html#landscaping"><div class="th">'),
    ('<a href="#top" id="barNight">', '<a href="services.html#lighting">'),
    ('<a class="link" href="#smart-water">Explore irrigation</a>', '<a class="link" href="services.html#irrigation">Explore irrigation</a>'),
    ('<a class="link" href="#conserve">Explore landscaping</a>', '<a class="link" href="services.html#landscaping">Explore landscaping</a>'),
    ('<a class="btn" href="https://www.taurusirrigation.com/about" target="_blank" rel="noopener">Meet Taurus Irrigation</a>', '<a class="btn" href="about.html">Meet the team</a>'),
    ('src="assets/team.jpg"', 'src="assets/photos/team-fence.jpg"'),
    ("<figcaption>The Taurus Irrigation team. Photo from their existing website.</figcaption>", "<figcaption>Lori Glidden and the Taurus Irrigation team.</figcaption>"),
]:
    assert a in home, a
    home = home.replace(a, b)
home = home.replace("</details>\n  </div>\n</div></section>", '</details>\n    <p class="more"><a class="link" href="services.html#faq">More questions answered</a></p>\n  </div>\n</div></section>')
page("index.html", "home", "Taurus Irrigation — Austin irrigation, landscape installation and outdoor lighting (concept)",
     "Website concept for Taurus Irrigation: smart irrigation, landscape installation and outdoor lighting in Austin, Texas.", home)

# ---------------------------------------------------------------- services
services = hero("Services", "Irrigation, landscaping and lighting — done with care.",
                "Residential and commercial work across the greater Austin area, designed around water conservation and what your property actually needs.",
                "yard-mist.jpg", "Sprinkler mist catching morning light across a backyard lawn", "center 60%") + '''
<section class="band" id="irrigation"><div class="wrap">
  <div class="sechead reveal"><p class="eyebrow">Irrigation systems &amp; services</p><h2>Every drop, where it counts.</h2></div>
''' + row("wifi", "Smart controllers", "Wi-Fi controller installation",
          "<p>We install Rachio Smart Sprinkler Controllers, which run over Wi-Fi and serve up to 16 zones. Manage your residential or commercial watering directly and easily from the Rachio app.</p>",
          "rachio.jpg", "Rachio smart sprinkler controller beside a phone showing the Rachio app", small=True) + \
    row("drip", "Drip irrigation", "Drip installation &amp; conversion",
        "<p>Drip systems conserve water, resources and money. They water slowly and precisely at the roots, with virtually no evaporation. We install new drip systems and convert sprinkler zones to drip where it makes sense.</p>",
        "drip-garden.jpg", "Drip irrigation lines running through a mulched bed of Texas wildflowers beside a limestone border", flip=True, link=("drip-irrigation.html", "Learn more about drip irrigation")) + \
    row("sprinkler", "Sprinkler systems", "Sprinkler system installation",
        "<p>Taurus Irrigation installs, repairs and services automatic sprinkler systems throughout Austin, from basic layouts to highly complex ones. A professional installation keeps your lawn beautiful and saves you money and time.</p>",
        "sprinkler-leaves.jpg", "Pop-up sprinkler head spraying across a lawn") + \
    row("maintenance", "Maintenance plans", "Irrigation system maintenance",
        "<p>An improperly maintained system can devastate your lawn and gardens, waste water, and even risk contaminating drinking water if it was installed without the right permits and equipment. Our maintenance plan gives you peace of mind.</p>",
        "crew-sprinkler-check.jpg", "Taurus crew member checking a sprinkler zone as it runs in a backyard", flip=True, link=("maintenance.html", "Learn more about maintenance")) + \
    row("repairs", "Repairs", "Irrigation system repairs",
        "<p>We repair existing sprinkler and drip systems: broken pipes and wires, rotors, controllers, hidden valve boxes, heads that need adjusting or replacing, and more.</p>",
        "crew-valve-repair.jpg", "Taurus crew member repairing a valve box in a front lawn", link=("repairs.html", "Learn more about repairs")) + '''
</div></section>

<section class="band sage" id="landscaping"><div class="wrap">
  <div class="sechead reveal"><p class="eyebrow">Landscaping &amp; landscape lighting</p><h2>Outside, made better.</h2></div>
''' + row("landscape-install", "Landscaping", "Landscape installation",
          "<p>We install landscape designs tailored to your needs: water features, stepping stone and rock paths, lawn and sod, trees and plants, and rainwater collection and distribution.</p><p>We don't design landscape plans ourselves, but we'll happily recommend local Austin landscape designers.</p>",
          "garden-blooms.jpg", "Flowering garden bed in an Austin yard") + \
    row("lighting", "Outdoor lighting", "Landscape lighting",
        "<p>We design and install custom low-voltage lighting plans with energy-efficient LED and halogen components, so you can enjoy your yard after dark without raising your utility bill.</p><p>Options include moonlighting, focal point lighting, shadow lighting and spotlighting.</p>",
        "string-light.jpg", "Warm outdoor bulb glowing among trees at dusk", flip=True) + '''
  <figure class="widefig reveal"><img src="assets/photos/fence-flowers.jpg" alt="Yellow and pink flowers planted along a wooden fence with a white stone border" loading="lazy"></figure>
</div></section>

<section class="teamshot"><img class="reveal" src="assets/photos/poppies.jpg" alt="Red poppies in bloom under a bright sun" loading="lazy"></section>

<section class="faq" id="faq"><div class="wrap split">
  <div class="reveal"><p class="eyebrow">Frequently asked questions</p><h2>Good to know.</h2></div>
  <div class="reveal">''' + faq([
    ("What services do you offer?", "Drip and sprinkler irrigation installation, sprinkler-to-drip conversion, and irrigation maintenance and repair for residential and commercial customers. We also provide landscaping installation and landscape lighting."),
    ("How long does it take to install an irrigation system?", "On average, 1–2 days. Timing varies with the season and our workload, and with the difficulty and size of your project."),
    ("How much does it cost to install an irrigation system?", "We can't say without a site visit and a conversation about your goals. There are many variables we need to understand before we can give you an estimate."),
    ("Can I get a free estimate?", "Absolutely. We happily provide free estimates for new installations and irrigation redesigns."),
    ("How do I schedule a repair?", 'Submit a request through our <a href="contact.html">contact page</a>, or call us at 512.233.0267.'),
    ("What are smart water solutions?", "Solutions dedicated to promoting effective land development while preserving the quality of our natural resources."),
    ("What areas of Austin do you service?", "The greater Austin, Texas metropolitan area."),
    ("Do you offer a warranty?", "Yes. We provide a three-year warranty on craftsmanship and a one-year warranty on parts for irrigation systems designed and installed by our team. The warranty is void if the system is neglected or abused, and it doesn't cover damage from severe weather such as flooding or lightning."),
]) + '''</div>
</div></section>'''
page("services.html", "services", "Services — Taurus Irrigation (concept)",
     "Sprinkler and drip irrigation, smart controllers, maintenance, repairs, landscape installation and landscape lighting in Austin, Texas.", services)

# ---------------------------------------------------------------- about
about = '''<section class="intro"><div class="wrap split">
  <div class="reveal">
    <p class="eyebrow">Our beginnings</p>
    <h1>Lori Glidden wanted to get her hands dirty and revitalize Austin's landscapes.</h1>
    <figure class="mobonly"><img src="assets/photos/lori-hat.jpg" alt="Lori Glidden, owner of Taurus Irrigation, smiling beside a garden trellis"><figcaption>Lori Glidden, owner-operator.</figcaption></figure>
    <p class="big">Taurus Irrigation was born.</p>
    <p>Lori, the local owner-operator of Taurus Irrigation, set out to create a woman-owned, get-er-done business that designs, installs, repairs and maintains irrigation systems. Her licensed and insured commercial and residential irrigation company has served the greater Austin metropolitan area since 2007.</p>
  </div>
  <figure class="reveal deskonly"><img src="assets/photos/lori-hat.jpg" alt="Lori Glidden, owner of Taurus Irrigation, smiling beside a garden trellis"><figcaption>Lori Glidden, owner-operator.</figcaption></figure>
</div></section>

<section class="teamshot"><img class="reveal" src="assets/photos/team-wide.jpg" alt="The four members of the Taurus Irrigation team standing together" loading="lazy"></section>

<section class="band"><div class="wrap split">
  <div class="reveal"><p class="eyebrow">Our staff and philosophy</p><h2>A small team that loves working outdoors.</h2></div>
  <div class="reveal prose">
    <p>Our engineering and general staff are committed to exceptional customer service and delivering quality products, because — really — what else is there? We are a small business with team members who truly enjoy working outdoors and revitalizing Austin's greater landscapes.</p>
    <p>Taurus Irrigation focuses on client satisfaction, keeping Austin green, and smart water solutions that conserve water and protect our natural resources. Those are in no particular order, because they are all equally important to Lori and her team.</p>
    <p>A hyper-focus on water conservation may seem a contrary position for an irrigation company. We believe the opposite: good irrigation and landscape design not only looks better, it directs water flow and infiltration. That kind of thinking minimizes or virtually eliminates wasted water — and saves on utility bills.</p>
  </div>
</div></section>

<section class="band sage" id="team"><div class="wrap">
  <div class="sechead reveal"><p class="eyebrow">Meet the team</p><h2>The people in your yard.</h2></div>
  <div class="people">
    <img class="reveal" src="assets/photos/portrait-lori.jpg" alt="Taurus Irrigation team member" loading="lazy">
    <img class="reveal" src="assets/photos/portrait-zach.jpg" alt="Taurus Irrigation team member" loading="lazy">
    <img class="reveal" src="assets/photos/portrait-3.jpg" alt="Taurus Irrigation team member" loading="lazy">
    <img class="reveal" src="assets/photos/portrait-4.jpg" alt="Taurus Irrigation team member" loading="lazy">
  </div>
  <div class="duo">
    <img class="reveal" src="assets/photos/team-trees.jpg" alt="The Taurus Irrigation team standing together under trees" loading="lazy">
    <img class="reveal" src="assets/photos/team-laughing.jpg" alt="The Taurus Irrigation team laughing together" loading="lazy">
  </div>
</div></section>

<section class="band"><div class="wrap split center">
  <img class="reveal" src="assets/photos/crew-planting-tall.jpg" alt="Taurus crew member planting flowers along a fence" loading="lazy">
  <div class="reveal"><p class="eyebrow">On the job</p><h2>Hands-on, start to finish.</h2>
    <p class="prose">A small crew full of knowledge they're happy to share!</p>
    <a class="btn" href="services.html">See what we do</a></div>
</div></section>'''
page("about.html", "about", "Our Story — Taurus Irrigation (concept)",
     "Taurus Irrigation is a locally owned, woman-owned irrigation company that has served Austin landscapes since 2007.", about)

# ---------------------------------------------------------------- contact
contact = f'''<section class="intro"><div class="wrap split">
  <div class="reveal">
    <p class="eyebrow both">Get in touch</p>
    <h1>Contact us.</h1>
    <p>The best way to contact our team for repairs, new installations, or redesign requests is through our online forms.</p>
    <p>If you have used Taurus Irrigation in the past, be sure to choose the first option below for existing clients.</p>
  </div>
  <div class="hourscard reveal"><p class="eyebrow">Hours</p><p class="big">Monday – Friday<br>7:30am – 4:30pm CST</p><p>Licensed and insured (License #16729)<br>Austin, Texas</p></div>
</div></section>

<section class="teamshot"><img class="reveal" src="assets/photos/team-wide.jpg" alt="The four members of the Taurus Irrigation team standing together"></section>

<section class="band"><div class="wrap">
  <div class="choices">
    <a class="choice reveal" href="{EXISTING_CLIENT}" target="_blank" rel="noopener"><p class="eyebrow">Existing clients</p><h3>Schedule through the client portal</h3><p>If you are an existing client, please visit our client portal to schedule your appointment today. Thank you for your repeat business.</p><span class="link">Existing clients — open the client portal</span></a>
    <a class="choice reveal" href="{NEW_CLIENT}" target="_blank" rel="noopener"><p class="eyebrow">New clients</p><h3>Fill out a new client request</h3><p>If you are a new client, please visit our client portal to fill out our new client request form. We look forward to serving you for many years to come.</p><span class="link">New clients — open the request form</span></a>
  </div>
  <p class="also reveal">You are also welcome to contact us with any questions or requests by phone call, text, or email. We look forward to hearing from you today!</p>
  <div class="reach">
    <div class="reveal"><p class="eyebrow">Call</p><a href="tel:+15122330267">512.233.0267</a></div>
    <div class="reveal"><p class="eyebrow">Text</p><a href="sms:+15128831172">512.883.1172</a></div>
    <div class="reveal"><p class="eyebrow">Email</p><a href="mailto:info@taurusirrigation.com">info@taurusirrigation.com</a></div>
    <div class="reveal"><p class="eyebrow">Hours</p><span>Monday – Friday<br>7:30am – 4:30pm CST</span></div>
  </div>
</div></section>

<section class="band sage"><div class="wrap split center">
  <img class="reveal" src="assets/photos/team-laughing.jpg" alt="The Taurus Irrigation team laughing together" loading="lazy">
  <div class="reveal"><p class="eyebrow">Who you'll hear from</p><h2>A real person, from a small local team.</h2>
    <p class="prose">Taurus Irrigation is locally owned, licensed and insured (License #16729), and has served the greater Austin area since 2007.</p>
    <a class="btn" href="about.html">Meet the team</a></div>
</div></section>'''
page("contact.html", "contact", "Contact — Taurus Irrigation (concept)",
     "Request irrigation service in Austin: new client request form, client portal, call 512.233.0267 or text 512.883.1172.", contact, touch=False)

# ---------------------------------------------------------------- detail pages
def qa(items):
    return "".join(f'<div class="qa reveal"><h3>{q}</h3>{a}</div>' for q, a in items)


drip = hero("Drip irrigation", "Drip irrigation installation &amp; conversions",
            "Drip delivers water straight to the roots, where it is needed most.", "water-drop.jpg", "A water droplet landing in still water") + '''
<section class="band"><div class="wrap split">
  <div class="prose reveal"><p class="big">Many Austin homes use a mix of traditional sprinkler heads and drip irrigation, and the trend keeps moving toward drip — especially as drought conditions continue and more customers see the importance of water conservation.</p>
  <figure class="inlinefig wide"><img src="assets/photos/drip-garden.jpg" alt="Drip irrigation lines running through a mulched bed of Texas wildflowers beside a limestone border" loading="lazy"></figure></div>
  <div>''' + qa([
    ("Why drip?", "<p>Drip irrigation conserves water, resources and money. The tubing emits water at a slow, consistent rate with virtually no evaporation, which eliminates the run-off that is common with sprinkler heads — especially ones that haven't been properly adjusted and maintained.</p>"),
    ("When should drip irrigation be used?", "<p>Drip is ideal for awkwardly shaped areas, trees, shrubs and gardens, and long narrow landscapes that traditional sprinklers would over-water.</p>"),
    ("What is drip conversion?", "<p>Conversion changes all or part of your traditional sprinkler system to drip. The process is similar to a new installation; the difference is that we use specific parts that reduce flow and have a self-contained filter.</p>"),
    ("What materials do we use?", "<p>Every installation is different. For trees and shrubs we recommend Irritrol or Rain Bird bubblers; for gardens and flower beds, Rain Bird Coppershield drip tubing.</p>"),
]) + '''</div>
</div></section>
<section class="teamshot"><img class="reveal" src="assets/photos/crew-fence-bed.jpg" alt="Taurus crew member working in a planting bed along a cedar fence" loading="lazy"></section>'''
page("drip-irrigation.html", "services", "Drip Irrigation — Taurus Irrigation (concept)",
     "Drip irrigation installation and sprinkler-to-drip conversions in Austin, Texas.", drip)

maint = hero("Maintenance plans", "Irrigation system maintenance",
             "Peace of mind for your lawn, your garden and your water bill.", "crew-sprinkler-check.jpg",
             "Taurus crew member checking a sprinkler zone as it runs", "center 55%") + '''
<section class="band"><div class="wrap split">
  <div class="reveal"><img src="assets/photos/crew-planting-tall.jpg" alt="Taurus crew member tending a flower bed along a fence" loading="lazy"></div>
  <div>''' + qa([
    ("Why is maintenance required?", "<p>Breakdowns are unavoidable with any mechanical system. Children at play or lawn mowers can disturb, break or misalign heads. Heavy rains can sink heads, and debris can upset seals or clog nozzles. The larger problem we find, especially on self-installed or improperly installed systems, is underground leaks that waste hundreds of gallons.</p>"),
    ("What do your maintenance plans include?", "<ul><li>Seasonal adjustments to sprinkler and drip systems</li><li>Scheduling watering for cooler parts of the day to limit evaporation</li><li>An inspection of all zones, matched to precipitation levels</li><li>Checking that coverage is complete and not redundant</li><li>Timer adjustments for efficient operation</li><li>Testing wiring from controller to valves</li><li>Checking rain sensors, wire connections, backup batteries and backflow valves</li><li>Inspecting, cleaning or replacing screens</li></ul>"),
    ("How much does this cost?", "<p>Cost varies with the frequency of visits, the scale of your system and the scope of work. We set up an arrangement that fits your system and keeps it running for the long term.</p>"),
    ("Should I schedule irrigation system service?", "<p>If your system was properly installed, a plan that follows proper winterization practices may be sufficient. Many clients still prefer to leave timer and spray-arc adjustments to us.</p>"),
    ("How does maintenance save money long-term?", "<p>Misaligned or poorly calibrated heads can add up to hundreds of gallons of annual loss and unnecessarily high bills, and can damage plants that then need replacing. Regular maintenance protects the investment.</p>"),
]) + '''</div>
</div></section>'''
page("maintenance.html", "services", "Irrigation Maintenance — Taurus Irrigation (concept)",
     "Irrigation system maintenance plans in Austin, Texas: seasonal adjustments, zone inspections, leak checks and more.", maint)

repairs = hero("Repairs", "Irrigation system repairs",
               "We repair existing sprinkler and drip systems across the Austin area.", "crew-valve-repair.jpg",
               "Taurus crew member repairing a valve box in a front lawn", "center 45%") + f'''
<section class="band"><div class="wrap split">
  <div class="reveal"><p class="eyebrow">Common issues</p><h2>What we fix most often.</h2>
    <p class="prose">In addition to installing and redesigning irrigation systems, we repair and modify the one you already have.</p>
    <a class="btn solid" href="contact.html">Schedule a repair</a></div>
  <ul class="checks reveal"><li>Broken pipes</li><li>Broken wires from the controller to sprinkler valves</li><li>Broken or malfunctioning rotors</li><li>Controllers needing repair or replacement</li><li>Hidden valve boxes</li><li>Sprinkler heads: adjustment, redirection, relocation or replacement</li><li>Sprinkler system reactivation (spring start-up)</li><li>Sprinkler system winterization</li><li>Water shut-off for automatic sprinkler systems</li><li>Wired or wireless rain sensor installation</li></ul>
</div></section>
<section class="teamshot"><img class="reveal" src="assets/photos/grass-dew.jpg" alt="Dew on a healthy green lawn" loading="lazy"></section>'''
page("repairs.html", "services", "Irrigation Repairs — Taurus Irrigation (concept)",
     "Sprinkler and drip irrigation repairs in Austin, Texas: pipes, wiring, rotors, controllers, valves and heads.", repairs)
