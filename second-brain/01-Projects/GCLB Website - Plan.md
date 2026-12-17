---
type: project
status: planning
created: 2026-12-17
tags: [gclb, website, wound-care, marketing]
---

# GCLB Website (O&P + Post-Op Wound Care) — Plan

Reference site: StrataHeal (stratasurgicalsupplies.com), a post-op wound care kit program aimed at surgical practices.
Goal: build a Gulf Coast Limb & Brace (GCLB) site with the same **structure and flow**. All copy, branding and images are GCLB's own. Do not reuse Strata's text or logo. GCLB will stock the same **CellEra Vitále®** products (see §5), so naming Vitále on the site is fine once GCLB has its own CellEra account. Ask CellEra for permission to use their marketing and product images.

---

## 0. Scope update (2026-12-17): full GCLB website

GCLB has **no website yet**. The project is now the **main Gulf Coast Limb and Brace website** for the orthotics and prosthetics business. The post-op wound care program (GulfCoast PostOp Kit) is **one section of it**.

- **Domain:** `gclimbandbrace.com`. GCLB already owns it; it's used for Microsoft 365 email (Alberto@gclimbandbrace.com).
  - Site URL: `https://gclimbandbrace.com` (and `www`)
  - Wound care section: `gclimbandbrace.com/wound-care`
- **DNS warning:** when pointing the domain at the web host, **add only the website records** (A/ALIAS for the root domain, CNAME for `www`). **Do not change the nameservers or MX/TXT records**, or Microsoft 365 email will break. First find out where the domain is registered (Microsoft 365 admin → Settings → Domains shows the DNS host).
- **Hosting:** Netlify (free tier is enough for a static site), connected to this GitHub repo.

### Full-site sitemap
```
/                           GCLB home: O&P practice, Gulfport MS
/prosthetics                Lower limb (BK, AK, hip disartic, partial foot, microprocessor knees, elevated vacuum, sport/high-activity); upper limb (myoelectric, body-powered, partial hand/finger); rigid dressings, shrinkers; repairs (confirmed 2026-12-17)
/orthotics                  Custom AFO, KAFO, **Ottobock C-Brace®** (microprocessor KAFO), **RGOs**, spinal (TLSO/LSO) incl. **scoliosis**, upper-extremity, custom foot orthotics
/bracing                    Off-the-shelf & post-op braces, CAM boots
/diabetic-footwear          Diabetic shoes & inserts, compression garments
/wound-care                 GulfCoast PostOp Kit landing page (layout from §4)
  /wound-care/for-practices   ordering, documentation, referral form
  /wound-care/for-patients    kit how-to, videos, FAQ
  /wound-care/products        Vitále products + HCPCS (§5)
  /wound-care/clinical-resources
/physicians                 Referrals for ALL services (O&P Rx requirements, fax, forms)
/patients                   What to expect at the first visit, insurance, forms, FAQ
/about                      Alberto Alvarez, CPO; team; GCLB story
/contact                    Address, map, phone, fax, email, hours
/privacy  /notice-of-privacy-practices  /accessibility
/portal                     (phase 2)
```
**Not offered (confirmed 2026-12-17): cranial helmets/remolding orthoses, protective helmets and mastectomy products (breast prostheses, post-mastectomy bras).** Don't mention them anywhere on the site. The four service categories above are kept unless the user says otherwise.

### Main home page (O&P)
1. Header: logo · Services menu · Wound Care · Physicians · Patients · About · Contact · **Call 228-864-4512**
2. Hero: "Prosthetics, orthotics and bracing on the Mississippi Gulf Coast." Buttons: Request an appointment / Send a referral
3. Services grid: Prosthetics · Custom Orthotics · Bracing · Diabetic Footwear · **Post-Op Wound Care (new)**
4. Why GCLB: a certified orthotist/prosthetist on staff, custom fabrication, local, insurance handled
5. Feature band: GulfCoast PostOp Kit + post-op brace bundle → /wound-care
6. How a visit works: Rx from your doctor → evaluation/casting → fitting → follow-up
7. Meet Alberto (CPO)
8. Insurance accepted (see list below)
9. Map + hours + contact
10. Footer (business-card swoosh)

### Service area (confirmed 2026-12-17)

**All of South Mississippi:** north to Hattiesburg, east to the Alabama line, west to the Louisiana line. **Mississippi only; no AL or LA patients listed.**

**Site wording:** "Serving South Mississippi, from the Gulf Coast to Hattiesburg and from the Louisiana line to the Alabama line, from our office in Gulfport."

**10 counties:** Hancock, Harrison, Jackson (coast) · Pearl River, Stone, George · Lamar, Forrest, Perry, Greene

**Cities for the Contact page and SEO:**
- **Coast:** Gulfport, Biloxi, D'Iberville, Long Beach, Pass Christian, Bay St. Louis, Waveland, Diamondhead, Ocean Springs, Gautier, Pascagoula, Moss Point
- **Inland:** Picayune, Poplarville, Wiggins, Lucedale, Leakesville, Hattiesburg, Petal, Purvis, Lumberton, Richton, Beaumont, New Augusta

Optional: a simple service-area map on the Contact page with the 10 counties shaded.

### Insurance accepted (received 2026-12-17)

| Group | Plans |
|---|---|
| Medicare & Medicare Advantage | Medicare · Humana · WellCare · HealthSpring · United (UnitedHealthcare) |
| Mississippi Medicaid & CCOs | MS Medicaid · Magnolia Health · Molina |
| Commercial | Blue Cross Blue Shield · Anthem · Aetna PPO plans · Cigna PPO plans · United · Ambetter · Curative |
| Military & Veterans | TRICARE · VA Community Care |
| Other | Workers' Compensation · Physician Care Network · Synapse · SAS |

*Grouping is a best guess; several plans span groups (e.g. United and Humana have both commercial and Medicare plans). Confirm the exact names of "SAS," "Synapse" and "Physician Care Network" before publishing.*

**On the website:**
- Heading: "Insurance we work with," followed by the list as **plain text**. Insurer logos need each company's permission.
- Add a line: "Coverage varies by plan. Call 228-864-4512 and we'll verify your benefits before your visit."
- Note "Aetna and Cigna: PPO plans" exactly as GCLB states it.
- Shown on: Home (short version with a link), /patients (full list), /physicians, /wound-care/for-practices.

### Email
- Public email on the site: **info@gclimbandbrace.com**. (The user typed "gclimbanbrace"; assumed to be a typo for the domain they own. Confirm.)
- Optional: a **shared mailbox** such as `referrals@gclimbandbrace.com` for referral-form notifications. Shared mailboxes are free (no license) in the Microsoft 365 admin center: Teams & groups → Shared mailboxes. Cathy and Jasmine can be given access. The user creates it; Claude can't create mailboxes through the connector.

---

## 1. The key change from Strata's model

Strata's pitch is "**your practice** bills the A-codes under **your** PTAN and earns revenue per surgical case." GCLB should **not** copy that pitch.

| | Strata's model | GCLB model |
|---|---|---|
| Who bills Medicare/payers | The referring practice | **GCLB**, under its own DMEPOS supplier number |
| What the surgeon gets | New revenue stream | Better patient outcomes, zero workload, one trusted supplier |
| Sales message | "Unlock revenue" | "We take post-op supplies off your plate" |

Why:
- GCLB is already an accredited DMEPOS supplier. Billing the dressings itself is the normal, defensible setup.
- If GCLB offers referring physicians money, free staff or free services tied to referrals, that raises **Anti-Kickback Statute** risk. Never promise revenue to referral sources.
- **Drop these Strata phrases entirely:** "revenue tied to surgical volume," "measure revenue per surgical case," "no-risk pilot," and "capture revenue."

**Before launch:** have healthcare counsel review the final copy, especially the "For Practices" page.

---

## 2. Audiences

1. **Primary: referring surgeons and their staff** (ortho, podiatry, vascular, general surgery, wound clinics). They want an easy order, no inventory, documentation help and happy patients.
2. **Secondary: patients and caregivers.** They want to know what's coming, how to use it, who to call and what insurance covers.
3. **Tertiary: payers and case managers.** They want credentials, accreditation and contact information.

---

## 3. Sitemap

```
/                     Home (main landing page; mirrors Strata's single-page flow)
/for-practices        How referring works, documentation requirements, order form
/for-patients         What's in your kit, how-to videos/PDFs, insurance, reorders
/products             Kit contents + individual dressings (with HCPCS for reference)
/orthotics-prosthetics  Link to GCLB's core O&P services (cross-sell)
/about                GCLB story, locations, credentials/accreditation
/contact              Phone, fax, address, hours, secure referral options
/privacy  /notice-of-privacy-practices  /accessibility   (required footer pages)
```

---

## 4. Home page, section by section (follows Strata's order)

| # | Strata section | GCLB version |
|---|---|---|
| 1 | Top bar: phone, email, "Login to Portal" | Phone, fax, "Send a Referral" button. Add a portal later if needed. |
| 2 | Hero: "Better Healing Starts After Surgery" + 4 checkmarks | GCLB's own headline, e.g. *"Post-op wound care, delivered to your patient's door."* Checkmarks: physician-ordered · delivered locally along the Gulf Coast · insurance billed by GCLB · local support team. Kit photo on the right. |
| 3 | "Post-Op Care is Fragmented—and Costing You" (4 problem cards) | Keep 3 cards about patients and staff: inconsistent supplies · patients buying their own · staff time spent sourcing supplies. **Remove** the "missed reimbursement" card. |
| 4 | "The Right Care, Every Step of Recovery" (benefit list) | Benefit list in GCLB's words: right dressing from day one, home delivery, monthly follow-up, chronic wound support between visits. |
| 5 | Product strip with HCPCS codes | Kit components with plain-English names. Put the codes on /products, not the hero. |
| 6 | "Meet the Strata HealKit" | **"Meet the GulfCoast PostOp Kit"**. Patient-specific, instructions included, lot tracking. |
| 7 | 3-step "How it works" | 1) Practice sends order + wound notes → 2) GCLB verifies insurance and documentation, then delivers → 3) GCLB checks in monthly and refills only when needed. |
| 8 | "Built for Outcomes—and Operations" (2 columns) | Left column: clinical benefits. Right column: practice convenience (no inventory, no extra ordering work). **Remove** "revenue tied directly to surgical volume." |
| 9 | "Unlock Revenue Without Adding Work" | Replace with **"Why GCLB"**: local Gulf Coast team, ABC/BOC accredited (fill in), in-network payers, same-week delivery, one supplier for braces *and* dressings. |
| 10 | "Start With a No-Risk Pilot" | **"Getting started"**: a short intro call, then a referral packet and documentation checklist. |
| 11 | "Built for Compliance. Ready for Audit." | Keep the idea: Medicare-compliant documentation, proof of delivery, lot tracking, refills only on documented need. |
| 12 | FAQ | See §6. |
| 13 | Contact / referral form | See §7 (HIPAA). |
| 14 | Closing CTA + footer | GCLB address, phone, fax, NPI and accreditation, privacy links. |

### Differentiator Strata doesn't have
GCLB already fits post-op braces. Pitch a **post-op bundle**: brace + wound care kit, one delivery, one supplier (e.g. post-op knee brace with incision dressings, or CAM boot with foot/ankle dressings). Promote it on the home page and /for-practices.

---

## 5. Products page

**Decided 2026-12-17:** GCLB will carry the same line as StrataHeal, **Vitále® advanced wound care products by CellEra, LLC** (Cincinnati, OH; cellerallc.com / cellera.info).

The item numbers and HCPCS codes below come from CellEra's *2023 Vitále Product Guide* and its product listings. **Before launch, get CellEra's current product guide and check each code with PDAC (DMECS).** Dressing codes are set by **pad** size, not overall size, so one product line can span several codes.

### GulfCoast PostOp Kit components (same categories as StrataHeal)

| Kit role | Vitále product | Item # / size | HCPCS |
|---|---|---|---|
| Primary: wound filler | Vitále Collagen Powder (type 1 microfibrillar collagen, 1 g sterile packets) | 22000: 1 gm, box of 10 | A6010 |
| Primary: collagen sheet | Vitále Collagen Dressings (100% type 1 collagen) | 22011 1×1 · 22022 2×2 · 22044 4×4 | A6021 |
| | | 22077 7×7 (and the newer 5×10 size) | A6023 |
| Secondary: silicone border | Vitále Silicone Composite Dressings | 24203 2×3 · 24204 3.5×4 | A6203 |
| | | 24206 5×6 · 24207 6×7 | A6204 |
| | | 24209 9×9 | A6205 |
| Secondary: silicone cover | Vitále Silicone Cover Dressings | 24704 3.5×4 / 24707 6×7 | A6203 / A6204 |
| Secondary: adhesive island | Vitále Cover Dressings | 24502 2×2 · 24504 4×4 · 24506 6×6 | A6219 |
| | | 24544 4×14 | A6220 |
| Secondary: **post-op incision** | Vitále Composite Post-Op Dressings (long strips for incisions; good for TKA/spine) | 24106 4×6 | A6203 |
| | | 24110 4×10 · 24114 4×14 | A6204 |

### Other Vitále lines GCLB could add later (chronic wounds)
- Foam
- Silicone foam
- Super-absorbent
- Calcium alginate / silver alginate (STRONG)
- Gelling fiber
- Hydroconductive
- Hydrocolloid
- Hydrogel
- Skin tear dressings
- Skin protectant wipes

### Notes for the website
- On /products, show product name, sizes, item # and HCPCS code. **Leave prices off.**
- Link to CellEra's instructions for use (IFUs), or host copies with permission. The collagen powder IFU lists **bovine collagen sensitivity** as a contraindication, so put that on the patient page and the order form ("allergy to bovine collagen? Y/N").
- The patient how-to videos (feature #2) should follow the IFU steps: cleanse → apply collagen powder or sheet → cover with a composite or cover dressing.
- Ask CellEra for a **distributor/supplier agreement**, current pricing, product images and spec sheets.

**Write the kit description as "contents are selected per wound by the ordering physician."** Do not promise a fixed 30-day supply. The Surgical Dressings LCD limits change frequency and quantities, and it doesn't allow automatic refills.

---

## 6. FAQ (draft questions)

**For practices**
- What documentation do you need with an order? (wound type, location, size, drainage, debrided/surgical, dressing and change frequency)
- Who bills insurance? → GCLB.
- Which payers do you accept?
- How fast is delivery, and what area do you cover?
- How do refills work? → monthly check-in; refills only when the wound still needs them.
- Can you supply a post-op brace and dressings together?

**For patients**
- What will I receive, and how do I use it? (link to how-to PDFs/videos)
- What will I owe? (deductible/coinsurance language)
- Who do I call with questions or a problem with my wound? → *Call your surgeon for wound concerns; call GCLB for supply questions.*
- How do I request more supplies?

---

## 7. Forms and HIPAA

- **Public contact form:** collect practice name, contact name, phone, email and message. **No patient information.**
- **Referrals with PHI:** use secure fax, or a HIPAA-compliant form service with a signed BAA (e.g. Jotform HIPAA, Formstack HIPAA, or the EHR's referral portal). Don't send PHI through a plain website form or regular email.
- Put the Notice of Privacy Practices in the footer.

---

## 8. Information needed from GCLB

### Received 2026-12-17 (from business card + logo files)

**Business:** Gulf Coast Limb and Brace
**Address:** 3506 Washington Ave, Suite D, Gulfport, MS 39507 *(current. The business-card image provided was an old design from the previous 4420 15th St location; its address and cableone.net email are outdated. The logo is unchanged.)*
**Office:** 228-864-4512 · **Fax:** 228-864-5339 · **Email:** gclimb@cableone.net
**Team:**
- Alberto Alvarez, Certified Orthotist/Prosthetist
- Cathy Collins, Office Manager
- Jasmine Swanier, Administrative Assistant

**Logo files** (in `gclb-website/assets/brand/`):
- `gclb-logo-stacked.png`: white background, 2812×2041
- `gclb-logo-stacked-gray-bg.jpg`
- `gclb-logo.eps`: vector master; convert to SVG for the web
- `gclb-business-card.png`

**Still needed:** a horizontal logo version (icon left, wordmark right, like the business card) for the site header, and a transparent PNG/SVG.

**Brand colors** (sampled from the logo):

| Role | Color | Hex (approx.) |
|---|---|---|
| Primary / headings ("Gulf") | Deep navy | `#062942` |
| Accent blue (wave highlight) | Gulf blue | `#0280B3` |
| Dark ocean | Ocean navy | `#05324F` |
| Secondary ("Coast", buttons) | Coast green | `#3A9A1C` (light `#5CC21E`, dark `#0C520B`) |
| Accent / tagline / CTA highlights | Sunset orange | `#F08A35` (deep `#F1632E`) |
| Sun highlight (sparingly) | Sun yellow | `#FDDE16` |
| Background | White / off-white | `#FFFFFF` / `#F4F5F4` |

Footer/section dividers can reuse the business card's **green-and-blue swoosh**.

**Fonts** (closest free web fonts; confirm with the logo designer if possible):
- Headings: a classical small-caps serif like the "GulfCoast" wordmark → **Marcellus SC** or **Cinzel**. Use only for large headings.
- Body / UI / tagline style: geometric sans like "LIMB AND BRACE" → **Montserrat**.

### Checklist

- [x] Logo files, brand colors, fonts *(horizontal + transparent versions still wanted)*
- [x] Official name, address, phone, fax, email
- [x] Hours (updated): **Mon–Thu 9–11:30 AM & 1–5 PM** (closed for lunch 11:30–1) · **Fri 9–11:30 AM** (Friday afternoon appointments are not shown on the website) · Sat–Sun closed
- [x] Service area: South Mississippi, Gulf Coast to Hattiesburg, LA line to AL line (10 counties, §0)
- [x] Email for website: info@gclimbandbrace.com (see §0; optional referrals@ shared mailbox)
- [ ] Short bio / photo of Alberto (CPO credentials, years of experience) for /about
- [ ] NPI, accreditation body and status, licensed states
- [x] Payers in network: see §0 "Insurance accepted"
- [x] Wound care products: CellEra Vitále® line (see §5). *Still need: CellEra account/agreement + current product guide.*
- [x] Kit name: **GulfCoast PostOp Kit** (decided 2026-12-17). Brace bundle: **GulfCoast PostOp Kit + Brace**. Run a USPTO search before printing labels.
- [ ] Photos: kit, team, location (or stock photos)
- [x] Domain: gclimbandbrace.com (owned, email only; no website yet). Wound care at /wound-care
- [x] O&P services: four categories in §0; **no cranial helmets, no mastectomy**
- [ ] Where the domain's DNS is hosted (for pointing it at Netlify)
- [ ] Who receives contact-form and referral submissions

---

## 9. How to build it (options)

1. **Static site on Netlify (recommended).** Hand-built HTML/CSS following the layout above. Fast, cheap, easy to edit; a Netlify connector is already available.
2. **WeInc "Copy Any Design".** Copies the reference site's layout and fills in GCLB's own text. Quickest draft, but check the result for any leftover Strata wording.
3. **Add a page to GCLB's existing website**, if there is one, so all SEO stays on one domain.

---

## 9b. Second reference: MiroDX (mirodx.com)

MiroDX makes and ships its own "CareKits." Like Strata, it leaves billing to the prescribing practice. Its site is more polished and patient-friendly than Strata's. Borrow these **ideas**, but not its wording or trademarks (VERIS™, CareKit, CareKit Connect, "Angel"):

| MiroDX feature | GCLB version | Section to update |
|---|---|---|
| **"Who are you?" split** right after the hero: *I'm a Provider* / *I'm a Patient* cards | Add as section 2b on Home. Each card links to /for-practices or /for-patients. | §4 |
| **4-stage onboarding:** Discover → Evaluate → Onboard → Order | Use for "Getting started" on /for-practices: intro call → referral packet → set up fax/e-order → first patient | §4 row 10 |
| **Order by fax or email, "arrives in about 2 days"** | State GCLB's real turnaround (local delivery is a selling point) | §4, /contact |
| **Patient page:** what's in my kit, step-by-step videos, printed instructions, 4-step "Rx → Deliver → Use → Connect" | Build /for-patients the same way. Record short dressing-change videos per kit type. | §3 |
| **Patient FAQ** (getting it wet, how often to change, what if it sticks, redness/heat → call your provider, disposal) | Add these to the patient FAQ in §6 | §6 |
| **Virtual nurse check-ins** ("CareKit Connect"): delivery confirmation, concerns sent to the clinic | **GCLB follow-up program:** a staff call or text after delivery, then monthly. Confirms supplies, sends wound concerns to the surgeon, and documents ongoing need for refills. This also produces the refill documentation the LCD requires. | §4 row 7, §6 |
| **Clinical resources page** that labels evidence honestly (component studies vs. whole-kit data vs. single cases) plus references | Add /clinical-resources later. Only cite studies for products GCLB actually supplies, and copy MiroDX's "individual results vary / not FDA-cleared claims" honesty. | §3 |
| **ERAS® angle:** kit carries enhanced-recovery goals into the home | Good hook for ortho/spine surgeons. Write GCLB's own version and include the ERAS® trademark disclaimer. | §4 |
| **"Do not submit PHI through site forms" notice** | Use the same notice on GCLB's contact form | §7 |
| **Leadership/credentials section** | /about: CPO credentials, accreditation, years serving the Gulf Coast | §3 |

**Skip:** MiroDX's "Ask yourself" comparison table (pure marketing) and its line "Improving Provider Economics." The second has the same kickback concern noted in §1.

Updated sitemap additions: `/clinical-resources`, plus a `/for-patients/videos` section.

---

## 9c. Confirmed feature list (decided 2026-12-17)

All eight candidate features are **in**. The provider portal goes in phase 2.

| # | Feature | Where it lives | What it needs | Phase |
|---|---|---|---|---|
| 1 | **Provider / Patient split**: two cards under the hero | Home | Two card graphics + short blurbs | 1 |
| 2 | **Patient how-to page**: kit contents, dressing-change videos, printable instructions, patient FAQ | /for-patients, /for-patients/videos | One video per kit type (phone video is fine), PDF instruction sheets, FAQ from §6 + §9b | 1 |
| 3 | **Follow-up check-ins**: GCLB staff call/text after delivery, then monthly; wound concerns go to the surgeon; refill need documented | Described on Home ("How it works" step 3), /for-practices, /for-patients | Internal process: who calls, script, where notes are logged, how concerns reach the surgeon. The website only *describes* it. | 1 (process must exist before launch) |
| 4 | **Clinical resources**: references, case photos (with consent), ERAS® section, evidence-type labels | /clinical-resources | Studies for the products GCLB actually stocks; signed photo consents; ERAS® trademark disclaimer; "individual results vary" language | 1 (can start small) |
| 5 | **Online referral form**: HIPAA-compliant, plus fax/email backup | /for-practices (form), /contact (fax/email) | HIPAA form vendor with a signed **BAA** (e.g. Jotform HIPAA or Formstack); secure fax number; who gets notified. Fields: practice/NPI, patient demographics + insurance, surgery date, wound type/location/size/drainage, primary + secondary dressing, change frequency, brace order (optional), signature. | 1 |
| 6 | **Provider portal login**: practices track orders and deliveries | /portal (separate app) | Either use the ordering portal from GCLB's billing/DME software, if it has one (cheapest), or build a custom app later. Needs logins, HIPAA hosting and a BAA. | **2** (a "Portal coming soon" link or hidden until ready) |
| 7 | **Products + HCPCS page** | /products | Final stocked product list; codes checked against the current HCPCS file (§5) | 1 |
| 8 | **Brace + wound care bundle** | Home highlight section, /for-practices, /orthotics-prosthetics | List of bundle examples (e.g. TKA: post-op knee brace + incision kit; foot/ankle: CAM boot + dressings); a checkbox on the referral form to add a brace | 1 |

### Updated home page order
1. Top bar (phone · fax · **Send a Referral** · *Provider Login* in phase 2)
2. Hero
3. **I'm a Provider / I'm a Patient** cards (#1)
4. Problem cards
5. Benefits
6. **Brace + wound care bundle** highlight (#8)
7. Meet the kit → link to /products (#7)
8. How it works: Order → Deliver → **Follow-up check-ins** (#3)
9. Why GCLB
10. ERAS® / clinical evidence teaser → /clinical-resources (#4)
11. Compliance / audit-ready
12. FAQ
13. Referral CTA (#5) + contact
14. Footer

### Final sitemap
```
/  /for-practices  /for-patients  /for-patients/videos  /products
/clinical-resources  /orthotics-prosthetics  /about  /contact
/privacy  /notice-of-privacy-practices  /accessibility
/portal   (phase 2)
```

---

## 9d. Local competitor: ForMotion Gulfport (reviewed 2026-12-17)

formotion.com/en-us/locations/formotion-clinic-gulfport-ms. The clinic is 10382 Express Dr, Gulfport (formerly AALOS), part of a global O&P network. Hours are M–F 8–4:30. Practitioners are shared with Mobile and Daphne.

**What their page does well (borrow the ideas, not the wording):**
- Long, specific service lists (AFO, KAFO, scoliosis, myoelectric, microprocessor, etc.). Good for Google searches.
- Local-SEO copy ("serving the Mississippi Gulf Coast").
- FAQ: free consultation, follow-ups included, easy to find/parking, digital scanning.
- "Request an appointment" form.
- Patient testimonials section.

**Where GCLB can stand out:**
- Locally owned, with one practitioner who sees you every time (confirm GCLB is independent and locally owned).
- Post-op wound care + brace bundle. ForMotion has nothing like it.
- Insurance list on the page. ForMotion's location page has none.
- Open until 5 PM.

**Done 2026-12-17:** free consultation, digital scanning + traditional hand casting, independent/local messaging, testimonials section (awaiting real quotes), full prosthetics list.

**Design restyle (2026-12-17):** the whole site now follows ForMotion's *layout*: floating rounded header with a Request Appointment pill, outlined pill labels, DM Serif Text headings over a light Geologica body, a hero with clinic hours table + map card, service accordions, rounded tinted panels, a serif FAQ, and a light rounded footer. GCLB colors, logo and original wording only; no ForMotion text, images or branding.

**Original proposals:**
1. Expand the Prosthetics/Orthotics pages with detailed item lists, **only for items GCLB provides**.
2. Add FAQ answers on free consultation, digital scanning, parking/directions, and follow-ups being included.
3. Add a non-PHI "Request an appointment" form.
4. Add a testimonials section, **real patient quotes only, with written permission**.
5. Add a "Locally owned in Gulfport" message, if true.

---

## 10. Next steps

1. Fill in §8.
2. Decide the kit name and build option (§9).
3. Write the final copy for Home, For Practices and For Patients.
4. Build a draft and review it.
5. Compliance review of the copy (AKS, Medicare LCD, HIPAA).
6. Launch, then send the referral packet to target surgeons.

Related: [[gclimb - Healthcare IoT Hub]] · [[Projects MOC]]
