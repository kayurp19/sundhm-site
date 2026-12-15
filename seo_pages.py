# ============ SEO LANDING PAGES (receivership, managing agent, Upstate PM, service areas, guide) ============
# Exec'd from build_pages.py so it shares head/header/FOOTER/write_page/breadcrumb_jsonld.
import json as _json

UPSTATE_DISTRICTS = [
    ("3rd Judicial District", "Capital Region & Catskills",
     ["Albany", "Columbia", "Greene", "Rensselaer", "Schoharie", "Sullivan", "Ulster"]),
    ("4th Judicial District", "North Country & Saratoga",
     ["Clinton", "Essex", "Franklin", "Fulton", "Hamilton", "Montgomery", "St. Lawrence", "Saratoga", "Schenectady", "Warren", "Washington"]),
    ("5th Judicial District", "Central New York",
     ["Herkimer", "Jefferson", "Lewis", "Oneida", "Onondaga", "Oswego"]),
    ("6th Judicial District", "Southern Tier",
     ["Broome", "Chemung", "Chenango", "Cortland", "Delaware", "Madison", "Otsego", "Schuyler", "Tioga", "Tompkins"]),
    ("7th Judicial District", "Finger Lakes & Rochester",
     ["Cayuga", "Livingston", "Monroe", "Ontario", "Seneca", "Steuben", "Wayne", "Yates"]),
    ("8th Judicial District", "Western New York & Buffalo",
     ["Allegany", "Cattaraugus", "Chautauqua", "Erie", "Genesee", "Niagara", "Orleans", "Wyoming"]),
    ("9th Judicial District", "Mid-Hudson Valley",
     ["Dutchess", "Orange", "Putnam", "Rockland", "Westchester"]),
]
UPSTATE_COUNTIES = [c for _, _, cs in UPSTATE_DISTRICTS for c in cs]
assert len(UPSTATE_COUNTIES) == 55

ARROW = '<svg class="arrow" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M5 12h14M13 5l7 7-7 7"/></svg>'

def county_grid(compact=False):
    blocks = []
    for jd, region, counties in UPSTATE_DISTRICTS:
        items = "".join(f"<li>{c}</li>" for c in counties)
        blocks.append(f'''      <div class="county-block">
        <p class="card__meta">{jd}</p>
        <h3 class="county-block__title">{region}</h3>
        <p class="county-block__sub">{len(counties)} counties</p>
        <ul class="county-list">{items}</ul>
      </div>''')
    return '<div class="county-grid">\n' + "\n".join(blocks) + '\n    </div>'

PROPERTY_TYPES = [
    ("Residential", "Homes and apartments", [
        "Single-family homes", "Two- to four-family houses", "Condos and townhomes", "Apartment buildings and complexes",
        "Student and workforce housing", "Manufactured-home and mobile-home parks"]),
    ("Hospitality", "Hotels and lodging", [
        "Branded and franchised hotels", "Independent hotels and motels", "Extended-stay properties", "Inns and bed-and-breakfasts",
        "Event venues and banquet halls"]),
    ("Retail", "Storefronts and shopping", [
        "Main Street storefronts", "Strip plazas and shopping centers", "Single-tenant retail buildings", "Restaurants and bars",
        "Convenience and service retail"]),
    ("Mixed-use", "Shops below, apartments above", [
        "Ground-floor retail with apartments above", "Downtown mixed-use blocks", "Office over retail", "Live-work buildings"]),
    ("Commercial", "Office, industrial and storage", [
        "Office buildings", "Medical and professional offices", "Warehouses and light industrial", "Flex space",
        "Self-storage facilities", "Auto service and car washes"]),
    ("Special situations", "Vacant, unfinished or distressed", [
        "Vacant or abandoned buildings", "Stalled or unfinished construction", "Code-violation and unsafe buildings",
        "Vacant land and lots", "Parking lots and garages", "Properties in estate or partnership disputes"]),
]

def property_type_grid():
    blocks = []
    for label, title, items in PROPERTY_TYPES:
        lis = "".join(f"<li>{i}</li>" for i in items)
        blocks.append(f'''      <div class="county-block">
        <p class="card__meta">{label}</p>
        <h3 class="county-block__title">{title}</h3>
        <ul class="spec-list" style="margin:0;">{lis}</ul>
      </div>''')
    return '<div class="county-grid" style="grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));">\n' + "\n".join(blocks) + '\n    </div>'

def hero(eyebrow, title, lead):
    return f'''
<section class="page-hero">
  <div class="container">
    <p class="eyebrow">{eyebrow}</p>
    <h1 class="serif">{title}</h1>
    <p class="lead" style="max-width: 780px; margin-top: 16px;">{lead}</p>
  </div>
</section>
'''

def cta(heading, text, subject):
    return f'''
<section class="section section--soft">
  <div class="container" style="max-width: 820px; text-align: center;">
    <h2 class="serif">{heading}</h2>
    <p class="lead" style="margin: 12px auto 24px; max-width: 640px;">{text}</p>
    <div class="cta-row">
      <a class="btn btn--gold" href="tel:+13157520155">Call (315) 752-0155 {ARROW}</a>
      <a class="btn btn--ghost" href="mailto:hello@sundhm.com?subject={subject}">Email hello@sundhm.com</a>
    </div>
  </div>
</section>
'''

def faq_block(faqs):
    items = "\n".join(f'''      <details class="faq-item">
        <summary>{q}</summary>
        <p>{a}</p>
      </details>''' for q, a in faqs)
    return f'<div class="faq-list">\n{items}\n    </div>'

def faq_jsonld(faqs):
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s).replace("&amp;", "&").replace("&nbsp;", " ")
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": strip(q),
                            "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faqs]}
    return '<script type="application/ld+json">\n' + _json.dumps(data, indent=2) + '\n</script>'

def service_jsonld(name, service_type, desc, url):
    data = {"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": service_type,
            "description": desc, "url": url, "provider": {"@id": "https://www.sundhm.com/#organization"},
            "areaServed": [{"@type": "State", "name": "New York"}, {"@type": "AdministrativeArea", "name": "Upstate New York"}]
                          + [{"@type": "AdministrativeArea", "name": f"{c} County, NY"} for c in UPSTATE_COUNTIES]}
    return '<script type="application/ld+json">\n' + _json.dumps(data, indent=2) + '\n</script>'

def related(links):
    cards = "\n".join(f'''      <a class="related-card" href="./{href}">
        <p class="card__meta">{meta}</p>
        <p class="related-card__title">{title}</p>
        <span class="related-card__go">Read more {ARROW}</span>
      </a>''' for href, meta, title in links)
    return f'''
<section class="section">
  <div class="container">
    <p class="eyebrow">Related</p>
    <div class="related-grid" style="margin-top: 16px;">
{cards}
    </div>
  </div>
</section>
'''

# ---------- 1. Court-appointed receiver ----------
RECEIVER_FAQS = [
    ("Is SUNdhm on the New York court fiduciary (Part 36) list?",
     "Yes. SUNdhm is a New York State approved receiver and property manager and is enrolled on the Unified Court System Part 36 list used by judges to appoint receivers."),
    ("Which counties does SUNdhm cover as receiver?",
     "All 55 counties outside New York City and Long Island &mdash; the 3rd through 9th Judicial Districts, from Buffalo and Rochester to Syracuse, the Southern Tier, the North Country, the Capital Region and the Mid-Hudson Valley."),
    ("What property types do you take on?",
     "Everything from a single-family home to a full-service hotel: houses and two- to four-family homes, condos, apartment buildings, hotels and motels, storefronts and retail plazas, restaurants, mixed-use buildings, offices, warehouses, self-storage, vacant buildings, unfinished construction and land. Hospitality is a specialty &mdash; we own and operate hotels ourselves."),
    ("How fast can you take possession after an order is signed?",
     "Once the order is signed and the bond or undertaking is filed, we move to secure the property, take over bank accounts and rent collection, and notify tenants, vendors and utilities right away."),
    ("Can SUNdhm serve as both receiver and managing agent?",
     "Where the court permits it, yes. Where the order requires a separate managing agent, we can serve in that role for another appointed receiver, subject to court approval."),
    ("What reporting do you provide?",
     "Monthly rent rolls, income and expense statements, bank reconciliations and occupancy reports, formatted for the court, plaintiff's counsel and the lender or special servicer."),
]

RECEIVER_BODY = hero(
    "Court-Appointed Receivership &middot; Upstate New York",
    "Court-appointed receiver for New York real estate.",
    "SUNdhm is a New York State approved receiver and property manager on the court's Part 36 list. We take control of distressed property of every kind &mdash; from a single home to a full-service hotel, and the storefronts, apartments, retail and commercial buildings in between &mdash; for courts, lenders and their counsel across every Upstate New York county."
) + f'''
<section class="section">
  <div class="container" style="max-width: 860px;">
    <div class="case-detail__grid">
      <div class="case-detail__meta-block"><p class="card__meta">Status</p><p class="case-detail__meta-val">Part 36 listed receiver</p></div>
      <div class="case-detail__meta-block"><p class="card__meta">Coverage</p><p class="case-detail__meta-val">All 55 Upstate NY counties</p></div>
      <div class="case-detail__meta-block"><p class="card__meta">Asset types</p><p class="case-detail__meta-val">Homes to hotels &mdash; residential, retail, mixed-use, commercial</p></div>
      <div class="case-detail__meta-block"><p class="card__meta">Engaged by</p><p class="case-detail__meta-val">Courts, lenders, special servicers, counsel</p></div>
    </div>

    <h2 class="serif case-detail__h2">Why lenders and counsel request SUNdhm</h2>
    <ul class="spec-list">
      <li><strong>We are operators, not just fiduciaries.</strong> We own and run hotels, apartments and mixed-use buildings in New York, so we can stabilize a property from day one instead of hiring out the work.</li>
      <li><strong>Hospitality depth.</strong> Franchise compliance, PMS and OTA control, payroll and brand standards &mdash; the areas where a hotel receivership usually goes wrong.</li>
      <li><strong>Court-ready reporting.</strong> Clean books, separate receivership accounts and monthly statements your team can file without rework.</li>
      <li><strong>Upstate coverage.</strong> One receiver for a portfolio that spans Buffalo, Rochester, Syracuse, Albany and the Hudson Valley.</li>
    </ul>

    <h2 class="serif case-detail__h2">What we do after appointment</h2>
    <ol class="step-list">
      <li><strong>Qualify.</strong> File the oath and undertaking and the required Part 36 forms.</li>
      <li><strong>Take possession.</strong> Secure the site, change access, open receivership bank accounts, and notify tenants, guests, vendors, utilities and insurers.</li>
      <li><strong>Stabilize.</strong> Collect rents, keep payroll and essential vendors running, fix life-safety and code issues, and protect the brand or franchise.</li>
      <li><strong>Report.</strong> Monthly accountings, rent rolls and occupancy for the court and the plaintiff.</li>
      <li><strong>Exit.</strong> Support sale, deed-in-lieu, reinstatement or hand-off to the new owner, then file the final accounting.</li>
    </ol>

    <h2 class="serif case-detail__h2">Typical engagements</h2>
    <ul class="spec-list">
      <li>Rent receiver in a commercial or multi-family mortgage foreclosure</li>
      <li>Receiver for a single-family home or two- to four-family house in foreclosure</li>
      <li>Retail plaza or storefront receivership with tenants in place</li>
      <li>Hotel receivership with a franchise in default or a PIP outstanding</li>
      <li>Code-enforcement or building-condition receiverships</li>
      <li>Partnership or ownership disputes where the asset needs a neutral operator</li>
    </ul>
    <p style="margin-top: 18px;">See how a past workout played out in our <a href="./case-lender.html">lender-engaged hotel case study</a>, or read our plain-English <a href="./ny-rent-receivership-guide.html">guide to rent receivership in New York</a>.</p>
  </div>
</section>

<section class="section section--soft">
  <div class="container">
    <div style="max-width: 760px; margin-bottom: 28px;">
      <p class="eyebrow">Property types</p>
      <h2 class="serif" style="margin-top: 10px;">From a home to a hotel, and everything in between.</h2>
      <p class="lead" style="margin-top: 12px;">We accept receivership appointments on residential, hospitality, retail, mixed-use, commercial and special-situation property. If the property type is not listed, send us the details and we will tell you quickly whether we can take it.</p>
    </div>
    {property_type_grid()}
  </div>
</section>

<section class="section">
  <div class="container">
    <div style="max-width: 760px; margin-bottom: 28px;">
      <p class="eyebrow">Coverage</p>
      <h2 class="serif" style="margin-top: 10px;">Every Upstate county, by judicial district.</h2>
      <p class="lead" style="margin-top: 12px;">We accept appointments in Supreme Court in each county below. Full list on our <a href="./service-areas.html">service areas page</a>.</p>
    </div>
    {county_grid()}
  </div>
</section>

<section class="section">
  <div class="container" style="max-width: 860px;">
    <p class="eyebrow">FAQ</p>
    <h2 class="serif" style="margin: 10px 0 20px;">Receivership questions.</h2>
    {faq_block(RECEIVER_FAQS)}
  </div>
</section>
''' + cta("Need a receiver on an Upstate NY property?",
          "Send us the caption, property address and asset type. We'll confirm availability and conflicts quickly.",
          "Receivership%20Inquiry") + related([
    ("receiver-managing-agent.html", "For appointed receivers", "Managing agent for court-appointed receivers"),
    ("ny-rent-receivership-guide.html", "Guide", "How rent receivership works in New York"),
    ("case-lender.html", "Case study", "Lender-engaged hotel operating oversight"),
])

# ---------- 2. Managing agent for receivers ----------
AGENT_FAQS = [
    ("Why does a receiver need a managing agent?",
     "Many receivers are attorneys or financial professionals. Receivership orders commonly say the receiver may not hire a managing agent without court approval, so receivers apply to the court to retain an operator to run the property day to day."),
    ("What do you need from the receiver to get approved?",
     "We provide an engagement letter, fee proposal, insurance certificates and a short qualifications statement you can attach to your application to the court."),
    ("Do you manage hotels for receivers?",
     "Yes. Hotels are our core business. We handle front desk, revenue management, franchise compliance, housekeeping, maintenance and payroll."),
    ("Who controls the money?",
     "The receiver does. We collect into, and pay from, the receivership accounts under your authority, and give you a monthly package with bank reconciliations, rent rolls and invoices."),
]

AGENT_BODY = hero(
    "For Court-Appointed Receivers",
    "Managing agent for New York receivers.",
    "You've been appointed receiver. Now someone has to run the building. SUNdhm serves as managing agent for receivers on hotels, apartments, mixed-use and commercial property across Upstate New York &mdash; with reporting built for court filings."
) + f'''
<section class="section">
  <div class="container" style="max-width: 860px;">
    <h2 class="serif case-detail__h2">What we take off your desk</h2>
    <ul class="spec-list">
      <li><strong>Rent and revenue collection</strong> into the receivership account, including tenant notices and arrears tracking.</li>
      <li><strong>Operations</strong> &mdash; leasing, maintenance, vendors, utilities, insurance claims, and 24/7 emergency response.</li>
      <li><strong>Hotels</strong> &mdash; PMS, OTA and brand-channel control, rate strategy, staffing and franchise compliance.</li>
      <li><strong>Building condition</strong> &mdash; code violations, life-safety items and capital needs, with bids you can submit for approval.</li>
      <li><strong>Monthly reporting</strong> &mdash; income and expense statements, bank reconciliations, rent roll and occupancy, ready to attach to your accounting.</li>
    </ul>

    <h2 class="serif case-detail__h2">How the approval works</h2>
    <ol class="step-list">
      <li>Call us with the caption, property and order. We check conflicts the same day.</li>
      <li>We send a proposal, fee schedule, insurance certificates and qualifications.</li>
      <li>You apply to the court to retain a managing agent.</li>
      <li>Once approved, we take over day-to-day operations under your direction.</li>
    </ol>

    <h2 class="serif case-detail__h2">Why SUNdhm</h2>
    <p>We are a New York State approved receiver ourselves, so we know what the court expects and what your accounting needs to show. We own and operate hotels, apartments and mixed-use buildings in Upstate New York, and we cover all 55 Upstate counties. See the <a href="./service-areas.html">full county list</a>.</p>
  </div>
</section>

<section class="section section--soft">
  <div class="container" style="max-width: 860px;">
    <p class="eyebrow">FAQ</p>
    <h2 class="serif" style="margin: 10px 0 20px;">Managing agent questions.</h2>
    {faq_block(AGENT_FAQS)}
  </div>
</section>
''' + cta("Appointed receiver and need an operator?",
          "Tell us about the property and the order. We'll send what you need for your court application.",
          "Managing%20Agent%20for%20Receiver") + related([
    ("receivership-new-york.html", "Receivership", "Court-appointed receiver for New York real estate"),
    ("property-management-upstate-ny.html", "Property management", "Property management across Upstate New York"),
    ("ny-rent-receivership-guide.html", "Guide", "How rent receivership works in New York"),
])

# ---------- 3. Upstate NY property management ----------
PM_FAQS = [
    ("What areas do you manage property in?",
     "Every county in Upstate New York, from Buffalo and Rochester through Syracuse, Utica, Binghamton, Ithaca, Watertown, Albany, Saratoga and the Hudson Valley. Our office is in Liverpool, outside Syracuse."),
    ("What types of property do you manage?",
     "Hotels and motels, apartments and multi-family, mixed-use buildings, commercial property, and Airbnb or short-term rentals."),
    ("Do you take over troubled or underperforming properties?",
     "Yes. Turnarounds are a large part of our work &mdash; high vacancy, deferred maintenance, poor books, franchise issues or lender pressure."),
    ("What reports will I get as the owner?",
     "A monthly owner package: income and expense statement, rent roll or occupancy and ADR for hotels, bank reconciliation, open work orders and a short written summary."),
]

PM_BODY = hero(
    "Property Management &middot; Upstate New York",
    "Property management across Upstate New York.",
    "Hotels, apartments, mixed-use and commercial property managed by an owner-operator. SUNdhm is based in Syracuse and manages for owners, lenders and receivers in every Upstate county."
) + f'''
<section class="section">
  <div class="container" style="max-width: 860px;">
    <h2 class="serif case-detail__h2">What we manage</h2>
    <ul class="spec-list">
      <li><strong>Hotel management</strong> &mdash; branded and independent hotels: revenue management, OTA and channel strategy, franchise compliance, staffing, F&amp;B and maintenance.</li>
      <li><strong>Apartments and multi-family</strong> &mdash; leasing, rent collection, maintenance, tenant relations and turnovers.</li>
      <li><strong>Mixed-use and commercial</strong> &mdash; retail and office leasing, CAM, vendor contracts and building systems.</li>
      <li><strong>Short-term rentals</strong> &mdash; Airbnb and VRBO listings, pricing, guest messaging and cleaning.</li>
      <li><strong>Distressed and transitional assets</strong> &mdash; turnarounds, lender-requested management and <a href="./receivership-new-york.html">court-appointed receivership</a>.</li>
    </ul>
    <p style="margin-top: 14px;">Every property we manage gets an online tenant portal where residents can report repairs with photos, check their rent balance, download receipts and get building notices. Owners, lenders and courts get clear monthly reporting.</p>
    <div class="callout" style="margin: 22px 0; padding: 18px 20px; border-left: 4px solid #F39200; background: #f7f8fb; border-radius: 6px;">
      <strong>Already a SUNdhm tenant?</strong> <a href="https://portal.sundhm.com/tenant">Sign in to the tenant portal</a> to report a repair or check your balance. For emergencies (flooding, no heat, gas smell) call <a href="tel:+13157520155">(315) 752-0155</a>.
    </div>

    <h2 class="serif case-detail__h2">Why owners choose SUNdhm</h2>
    <ul class="spec-list">
      <li><strong>We own what we manage.</strong> We operate our own hotels and buildings, so our systems are tested on our own money first.</li>
      <li><strong>One point of contact</strong> and a clear monthly owner report.</li>
      <li><strong>In-house restoration.</strong> Our PuroClean of Syracuse North franchise handles water, fire and mold damage fast.</li>
      <li><strong>Results you can check.</strong> See our <a href="./case-property-management.html">third-party management case study</a> and <a href="./case-mixed-use.html">mixed-use turnaround</a>.</li>
    </ul>
  </div>
</section>

<section class="section section--soft">
  <div class="container">
    <div style="max-width: 760px; margin-bottom: 28px;">
      <p class="eyebrow">Where we work</p>
      <h2 class="serif" style="margin-top: 10px;">Managing property in every Upstate region.</h2>
    </div>
    <div class="region-grid">
      <div class="region-card"><h3>Central New York</h3><p>Syracuse, Liverpool, Cicero, Clay, Oswego, Utica, Rome, Watertown.</p></div>
      <div class="region-card"><h3>Finger Lakes &amp; Rochester</h3><p>Rochester, Auburn, Geneva, Canandaigua, Corning.</p></div>
      <div class="region-card"><h3>Western New York</h3><p>Buffalo, Niagara Falls, Batavia, Jamestown, Olean.</p></div>
      <div class="region-card"><h3>Southern Tier</h3><p>Binghamton, Ithaca, Elmira, Cortland, Oneonta.</p></div>
      <div class="region-card"><h3>Capital Region &amp; North Country</h3><p>Albany, Troy, Schenectady, Saratoga Springs, Glens Falls, Plattsburgh.</p></div>
      <div class="region-card"><h3>Hudson Valley</h3><p>Kingston, Poughkeepsie, Newburgh, Middletown, Monticello.</p></div>
    </div>
    <p style="margin-top: 20px;">Every county we cover is listed on our <a href="./service-areas.html">service areas page</a>.</p>
  </div>
</section>

<section class="section">
  <div class="container" style="max-width: 860px;">
    <p class="eyebrow">FAQ</p>
    <h2 class="serif" style="margin: 10px 0 20px;">Property management questions.</h2>
    {faq_block(PM_FAQS)}
  </div>
</section>
''' + cta("Looking for a property manager in Upstate NY?",
          "Tell us the property type, size and location. We'll walk the property and send a proposal.",
          "Property%20Management%20Inquiry") + related([
    ("receivership-new-york.html", "Receivership", "Court-appointed receiver for New York real estate"),
    ("case-property-management.html", "Case study", "Third-party hotel property management"),
    ("services.html", "All services", "Everything SUNdhm does"),
])

# ---------- 4. Service areas ----------
AREAS_BODY = hero(
    "Service Areas",
    "Serving all 55 Upstate New York counties.",
    "SUNdhm provides court-appointed receivership, managing-agent services for receivers, and hotel and property management in every county below, grouped by New York State judicial district."
) + f'''
<section class="section">
  <div class="container">
    {county_grid()}
    <div class="cta-row" style="margin-top: 36px;">
      <a class="btn btn--gold" href="./receivership-new-york.html">Receivership services {ARROW}</a>
      <a class="btn btn--ghost" href="./property-management-upstate-ny.html">Property management</a>
      <a class="btn btn--ghost" href="./receiver-managing-agent.html">Managing agent for receivers</a>
    </div>
  </div>
</section>
''' + cta("Property outside these counties?",
          "Call us anyway. We take engagements on properties across New York State.",
          "Service%20Area%20Question")

# ---------- 5. Guide ----------
GUIDE_FAQS = [
    ("Can a lender get a receiver without notice in New York?",
     "Often, yes. If the mortgage provides for appointment of a receiver, Real Property Law &sect;254(10) and RPAPL &sect;1325(1) allow the court to appoint one without notice and without regard to the adequacy of the security."),
    ("Who can be appointed receiver?",
     "Under Part 36 of the Rules of the Chief Judge, judges generally appoint from the court's list of qualified applicants. Off-list appointments require a written finding of good cause."),
    ("Does the receiver take title to the property?",
     "No. The receiver takes possession and control of rents and operations for the court. Title stays with the owner until the foreclosure sale or another resolution."),
    ("How long does a rent receivership last?",
     "Usually until the foreclosure sale, a settlement or reinstatement, or a further court order. On contested commercial foreclosures that can be many months."),
]

GUIDE_BODY = hero(
    "Guide &middot; For Lenders, Owners &amp; Counsel",
    "How rent receivership works in New York.",
    "A plain-English overview of court-appointed receivers in New York mortgage foreclosures: the legal basis, who gets appointed, what happens after the order, and what lenders and owners should expect."
) + f'''
<section class="section">
  <div class="container" style="max-width: 820px;">
    <p class="guide-note">This guide is general information, not legal advice. Talk to New York counsel about your situation.</p>

    <h2 class="serif case-detail__h2">1. What a rent receiver is</h2>
    <p>A receiver is a neutral party appointed by the court to take control of a property while a case is pending. In foreclosures, the receiver collects rents, pays operating costs, keeps the property insured and in repair, and reports to the court. The goal is to stop the collateral from losing value before the case is resolved.</p>

    <h2 class="serif case-detail__h2">2. The legal basis</h2>
    <ul class="spec-list">
      <li><strong>CPLR 6401</strong> lets a court appoint a temporary receiver when property is in danger of being lost, materially injured or destroyed.</li>
      <li><strong>Real Property Law &sect;254(10) and RPAPL &sect;1325(1)</strong> apply when the mortgage itself allows a receiver. In that case the lender can usually get one without notice and without proving the property is at risk.</li>
      <li><strong>Part 36 of the Rules of the Chief Judge</strong> governs who can be appointed and what they must file.</li>
    </ul>

    <h2 class="serif case-detail__h2">3. Who gets appointed</h2>
    <p>Judges generally choose receivers from the Unified Court System's Part 36 list of qualified applicants. The order usually requires an oath and a bond or undertaking, and often bars the receiver from hiring a managing agent, attorney or accountant without separate court approval.</p>

    <h2 class="serif case-detail__h2">4. The first 30 days</h2>
    <ol class="step-list">
      <li>Receiver qualifies: oath, undertaking and Part 36 filings.</li>
      <li>Takes possession: access, keys, records, security deposits and bank accounts.</li>
      <li>Notifies tenants to pay rent to the receiver; notifies vendors, utilities and insurers.</li>
      <li>Assesses condition: life-safety, code violations, deferred maintenance and staffing.</li>
      <li>Sets a budget and starts the monthly reporting cycle.</li>
    </ol>

    <h2 class="serif case-detail__h2">5. What lenders should ask for</h2>
    <ul class="spec-list">
      <li>A receiver with real operating experience in the asset type, especially hotels.</li>
      <li>Monthly income and expense statements, rent rolls and bank reconciliations.</li>
      <li>Early notice of capital needs, code issues and insurance gaps.</li>
      <li>A clear plan for exit: sale, settlement, reinstatement or hand-off.</li>
    </ul>

    <h2 class="serif case-detail__h2">6. What owners should expect</h2>
    <p>Owners keep title but lose day-to-day control. Rents go to the receiver, and the owner must turn over records and access. Cooperating early usually lowers costs and can keep a workout or reinstatement on the table. See our <a href="./case-resolution.html">pre-foreclosure resolution case study</a>.</p>

    <h2 class="serif case-detail__h2">Questions</h2>
    {faq_block(GUIDE_FAQS)}

    <p class="guide-sources">Sources: <a href="https://ww2.nycourts.gov/rules/chiefjudge/36.shtml" rel="noopener" target="_blank">NY Courts, Part 36 Rules</a> &middot; <a href="https://nycourts.gov/reporter/3dseries/2022/2022_05682.htm" rel="noopener" target="_blank">HSBC Bank USA v Rubin, 210 AD3d 73 (2d Dept 2022)</a> &middot; <a href="https://www.nycourts.gov/ip/gfs/FAQsPart36.pdf" rel="noopener" target="_blank">Part 36 FAQ</a></p>
  </div>
</section>
''' + cta("Need a receiver or managing agent?",
          "SUNdhm is a Part 36 listed receiver covering every Upstate New York county.",
          "Receivership%20Inquiry") + related([
    ("receivership-new-york.html", "Receivership", "Court-appointed receiver for New York real estate"),
    ("receiver-managing-agent.html", "For appointed receivers", "Managing agent for court-appointed receivers"),
    ("case-lender.html", "Case study", "Lender-engaged hotel operating oversight"),
])

_home = ("Home", "https://www.sundhm.com/")

write_page("receivership-new-york.html",
           "Court-Appointed Receiver in New York · Part 36 Listed · SUNdhm",
           "New York State approved, Part 36 listed receiver for homes, apartments, hotels, storefronts, retail, mixed-use and commercial property. Serving courts, lenders and counsel in all 55 Upstate NY counties.",
           "/receivership-new-york.html", RECEIVER_BODY, active="receivership",
           extra_jsonld=breadcrumb_jsonld([_home, ("Receivership", "https://www.sundhm.com/receivership-new-york.html")])
             + "\n" + service_jsonld("Court-Appointed Receivership — New York", "Court-Appointed Receivership",
                                     "Part 36 listed receiver for distressed homes, multi-family, hotels, retail, mixed-use and commercial real estate in Upstate New York.",
                                     "https://www.sundhm.com/receivership-new-york.html")
             + "\n" + faq_jsonld(RECEIVER_FAQS))

write_page("receiver-managing-agent.html",
           "Managing Agent for Court-Appointed Receivers · New York · SUNdhm",
           "Managing agent for New York receivers: rent collection, operations, hotel management and court-ready monthly reporting. Hotels, apartments, mixed-use and commercial across Upstate NY.",
           "/receiver-managing-agent.html", AGENT_BODY, active="receivership",
           extra_jsonld=breadcrumb_jsonld([_home, ("Receivership", "https://www.sundhm.com/receivership-new-york.html"), ("Managing Agent for Receivers", "https://www.sundhm.com/receiver-managing-agent.html")])
             + "\n" + service_jsonld("Managing Agent for Court-Appointed Receivers", "Property Management",
                                     "Day-to-day operation of receivership properties under court-approved managing-agent engagements in New York.",
                                     "https://www.sundhm.com/receiver-managing-agent.html")
             + "\n" + faq_jsonld(AGENT_FAQS))

write_page("property-management-upstate-ny.html",
           "Property Management Upstate NY · Hotels, Apartments, Commercial · SUNdhm",
           "Hotel, apartment, mixed-use and commercial property management across Upstate New York — Syracuse, Rochester, Buffalo, Albany, Binghamton and the Hudson Valley. Owner-operator, monthly reporting.",
           "/property-management-upstate-ny.html", PM_BODY, active="services",
           extra_jsonld=breadcrumb_jsonld([_home, ("Services", "https://www.sundhm.com/services.html"), ("Property Management — Upstate NY", "https://www.sundhm.com/property-management-upstate-ny.html")])
             + "\n" + service_jsonld("Property Management — Upstate New York", "Property Management",
                                     "Hotel, multi-family, mixed-use, commercial and short-term rental management across Upstate New York.",
                                     "https://www.sundhm.com/property-management-upstate-ny.html")
             + "\n" + faq_jsonld(PM_FAQS))

write_page("service-areas.html",
           "Service Areas · All 55 Upstate New York Counties · SUNdhm",
           "SUNdhm serves every Upstate New York county for receivership and property management — the 3rd through 9th Judicial Districts, from Buffalo to Albany and the Hudson Valley.",
           "/service-areas.html", AREAS_BODY, active="",
           extra_jsonld=breadcrumb_jsonld([_home, ("Service Areas", "https://www.sundhm.com/service-areas.html")]))

write_page("ny-rent-receivership-guide.html",
           "How Rent Receivership Works in New York · Guide · SUNdhm",
           "Plain-English guide to court-appointed rent receivers in New York foreclosures: CPLR 6401, RPL 254(10), RPAPL 1325, Part 36 appointments, and the first 30 days.",
           "/ny-rent-receivership-guide.html", GUIDE_BODY, active="receivership",
           extra_jsonld=breadcrumb_jsonld([_home, ("Receivership", "https://www.sundhm.com/receivership-new-york.html"), ("Rent Receivership Guide", "https://www.sundhm.com/ny-rent-receivership-guide.html")])
             + "\n" + case_study_jsonld("How Rent Receivership Works in New York", "Plain-English guide to court-appointed rent receivers in New York mortgage foreclosures.", "https://www.sundhm.com/ny-rent-receivership-guide.html")
             + "\n" + faq_jsonld(GUIDE_FAQS))
