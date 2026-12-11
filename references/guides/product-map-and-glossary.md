---
topic: product-map-and-glossary
title: ServiceTitan product map, packages and glossary
last_verified: 2026-12-10
newest_video_source: 2026-11-25
help_articles_checked: 27
---
# ServiceTitan product map, packages and glossary

## Quick answers

1. **What is ServiceTitan?** Field-service software for home-service and commercial trades. It covers call booking, scheduling and dispatch, the technician's mobile app, estimates, invoicing and payments, memberships, inventory, accounting hand-off, reporting and marketing. The help center sorts it four ways: by job type, by product area, by industry and by package. See "Reference 1".
2. **What packages exist today?** The Release Hub filter and the Residential release notes name **Core** (which contains **Starter, Essentials and The Works**), **Field AI**, **Demand AI**, **Max** (everything in Field AI and Demand AI) and **Pro products** (bought on their own). Core is part of every package. [D] See "Reference 2".
3. **Which package do I have?** No in-app screen listing it was found in the sources. Use the Release Hub package filter, check the signs in your account (procedure B) and ask your Customer Success Manager (CSM). See "How to work out which package and add-ons you have".
4. **Does Core include the Pro products?** No. Scheduling Pro is described as a "Pro add-on product", Pricebook Pro as an "add-on subscription", and Fleet, Phones and Contact Center Pro as subscriptions. The ST-82 notes say Max includes the Pro products. [D]
5. **What is Max?** A newer, AI-native package built on a shared AI layer, including marketing, scheduling, contact center, dispatch, pricebook, field and optional fleet, plus Atlas. Some capabilities are Max-only. [D] See "Reference 3".
6. **Titan Intelligence, Atlas, Virtual Agent, Voice Intelligence: what is the difference?** Titan Intelligence (TI) is the AI engine and brand. Atlas is the chat assistant. The Virtual or Voice Agent answers phone calls. Voice Intelligence reviews recorded calls. See the product table.
7. **Phones Pro or Contact Center Pro?** Phones Pro is the older cloud phone system (set up per account). Contact Center Pro is the newer multi-account call-center platform and the recommended telecom for Max. Existing customers may keep Basic Phones or Phones Pro under Max. [D][V:yGYu_RQqROI]
8. **Sales Pro or Field Pro?** Field Pro is "the next generation of Sales Pro". Existing Sales Pro customers can ask to migrate. [D]
9. **What are the industry editions?** Six: Residential Service and Replacement, Residential Construction, Commercial Service and Replacement, Commercial Construction, Roofing and Exteriors, and Property Care. [D] See "Reference 4".
10. **What does ST-83 mean, and how often do releases come?** ST is the release series and the number counts up. In 2026 releases arrived about monthly after ST-78; before that they used season names (Winter, Spring and so on). See "Reference 6".
11. **What are NEXT, Go and Practice?** Go is your live account. NEXT previews the coming release. Practice is a stable training sandbox. New features appear in NEXT first. [D] See procedure E.
12. **Who do I ask to turn something on?** Usually your CSM. For Pro product demos, the Pro Account Manager (PAM). For errors, Technical Support. See procedure F.
13. **What do CSM, TAD, NTE, KPI, BU, GL, PO, CSR, EOS and ARPU mean?** See the Glossary near the end of this guide.
14. **Is an item marked "Early Access" or "Private Preview" safe to rely on?** Not yet: it needs enabling by your CSM or Support, may change, and may not be in your package. See procedure C.
15. **Is TitanAdvisor extra?** No. It is a Core feature for all customers, with no extra subscription. [D]

## Contents

- How to find out what you have and who to ask (procedures A to F)
- Reference 1 to 6: help center structure, packaging, Max, industries, product table, releases
- Best practices and benchmarks, Troubleshooting, Changed over time, Variants by business type
- Glossary, Related guides, Official docs, Sources, Unverified or conflicting items

## What this covers and who it is for

This is the orientation guide for the whole skill. It applies to every ServiceTitan customer, whatever the package or industry. It explains what each named product is, how the packages and industries are labelled, how releases and the NEXT preview work, how the help center is laid out, and what the common acronyms mean. It does not teach settings; each product row points to the guide that does.

Anything that a Pro product, Max, an Early Access item or a Private Preview item needs usually has to be switched on by your Customer Success Manager (CSM), the Pro Account Manager (PAM) or Technical Support. The permission names differ by feature, so each product guide lists its own. Owners, office managers, administrators and CSRs can all use this guide.

## Before you start

- Know your **industry** (which of the six), your **trades**, and which **telecom** you use (Basic Phones, Phones Pro or Contact Center Pro). The telecom choice changes what contact-center features are active under Max. [D]
- Know your **package** (Core with Starter, Essentials or The Works; Field AI; Demand AI; Max) and any **Pro products** you bought separately. If you do not know, procedure A is how to find out.
- Have your **CSM's** and **PAM's** contact details ready (from your onboarding emails or your account team). This guide gives no contact details.
- Permission to look: the Release Hub and help center are public and need no login. Seeing settings inside your account needs an administrator role.

## How to find out what you have and who to ask

### How to work out which package and add-ons you have (procedure A)

1. Open the **Release Notes** page in the Release Hub (the help center's "What's New" area). [D]
2. Find the **Package** filter and read its note: Starter, Essentials and The Works are part of Core; Max includes everything in Field AI and Demand AI; if you bought Pro products on their own, choose **Pro products**. [D]
3. Click the button that matches what you believe you have. The list then shows only updates labelled for that package. [D]
4. Cross-check with the signs in your account (procedure B). For example, a **Dispatch Pro** or **Atlas** settings page proves nothing alone, but a working feature in several places is a good sign.
5. Ask your CSM to confirm in writing: package name, Pro products, industry, telecom, and which Early Access or Private Preview items are enabled. The sources do not show an in-app screen that lists these, so this is the dependable route.
6. Save the answer in your admin notes, because every help article and release note is filtered by it.

What you should see: after you pick a package, the page says how many of the updates are showing. [D]

Common mistakes:
- Reading the "All packages" view and assuming everything listed is yours.
- Forgetting that **legacy** customers who signed up before packages existed were treated as having The Works for dashboards and API access in 2020 and 2021. [V:dh71g8SkmnY][V:RoDG7dJngpc]
- Assuming a **Pro** label means "included": it means you can get it by buying the Pro product (or through Max). [D]

### How to check which products and features are switched on (procedure B)

Use this as a checklist. A menu showing up is a hint, not proof that a feature is licensed and fully enabled; features can be staged.

| Product | Where to look | Source |
|---|---|---|
| TitanAdvisor | The rocket-ship icon at the top right; every customer has it | [D][V:kGgSfXTxDuw] |
| Scheduling Pro | **Settings > Integrations > Marketing Integrations**. If you have not bought it, **Try Now** opens a demo version | [D] |
| Phones Pro | **Settings > Phones Pro > Account Setup** and **Phone Numbers** | [D] |
| Contact Center Pro | Needs an Enterprise Hub account with at least one admin; agents work in the Contact Center Pro screen | [D] |
| Dispatch Pro | **Settings > Dispatch Pro** (modes, technician settings). Work-stream controls are under console settings | [D][V:WkE08NQoMGw] |
| Voice Agent | **Settings > Voice Agent Settings > Skills and Capabilities** | [D] |
| Atlas | **Settings > Atlas > Access & Capabilities** (administrators choose who gets which capability) | [D] |
| Field Pro | A "view Field Pro" permission and a **Field Pro** settings area (signals and recording profiles) | [V:BGaWU9Tg7YY] |
| Fleet Pro | Permissions **View Fleet Pro** and **Fleet Pro Access** | [D] |
| Marketing Pro | Permission **Can access ServiceTitan Marketing Pro module** | [D] |
| Voice Intelligence | Settings for call playbooks and scorecards; permissions are managed inside ServiceTitan | [V:BGaWU9Tg7YY][D] |
| Enterprise Hub | A separate Enterprise Hub sign-in; needs at least two tenants | [D] |
| Practice | Profile icon, then **Train in Practice** (office users) | [D] |

If a page is missing, ask your CSM whether the product is enabled, then check the permission with your administrator.

### How to read a help article's availability labels (procedure C)

**Release Hub lists (the Release Notes page and each "ST-NN Release Hub")**
1. Read the **type** before each title: **New**, **Enhancement**, **Fix**, or **Coming soon**. [D]
2. Read the **package tags** after the title, such as Core, Field AI, Demand AI, Max, Pro. An item tagged "Core, Demand AI, Max, Pro" applies to any of those. Core is part of every package. [D]
3. On the ST-82 hub, items are grouped under Core Products, Pro Products, Max (exclusive, then "also included"), Fintech, Early Access and Field Mobile App. [D]

**An individual Release Hub article**
1. Find the block near the top: **Available with** (packages, then a stage such as Private Preview), **Feature type**, **Industry**, **Roles**, **Region**. [D]
2. Check the **stage**:
   - **Private Preview**: you must ask your CSM to join. [D]
   - **Early Access**: opt-in; some pages say to ask your Pro Account Manager. [D][V:WkE08NQoMGw]
   - **Coming soon**: not in accounts yet. [D]
   - **General Availability**: released to all users. [D]
3. Read **How to prepare**: typically have an administrator ask Support or the CSM to enable it, then confirm new permissions in **Role Permissions**. [D]
4. Use **Try the current workflow** or **Test changes in NEXT** to see the old and new behaviour. [D]

**Ordinary help articles**
1. Read **Who uses this feature** (roles, business types, trades) and **Feature configuration** (often "contact your CSM or PAM" or "Technical Support"). [D]
2. On product home pages, read the badge (**Pro Product** or **Core Product**) and **Required access**. [D]
3. In the glossary, the **Tags** line shows the area (for example Core, Marketing Pro, ServiceTitan Max, AI-Powered). [D]

### How to tell your industry and read the right notes (procedure D)

1. On the Release Notes page, use the **Industry** filter: Residential Service & Replacement, Residential Construction, Commercial Service & Replacement, Commercial Construction, Roofing & Exteriors, Property Care. [D]
2. Or open **Release Notes by Industry** and pick your page. Each lists the updates with scenarios written for that industry, and each update names the packages it is available with. [D]
3. In the help center, search inside the section that matches (Residential, Commercial, Construction, Roofing, plus Mobile for the Field Mobile App). When unsure, use General Home. The same article often exists in several sections under different web addresses. [D]
4. Do not confuse industry with the home page's "Browse by job type" tiles (On-Demand and Emergency, Memberships and Service Agreements, Installs and Small Projects, Construction and Large Projects). Those describe kinds of work. [D]

### How to tell whether a release is in your account, and preview it (procedure E)

1. Open the Release Notes page and note the latest release number and its banner. A banner reads "Available in the NEXT environment" with a date while a release is in preview. Some older pages (ST-74) say "Available in your account now", but the ST-78 to ST-82 pages still show their NEXT date, so the banner alone does not prove your account has the release. [D]
2. For your own go-live dates, use the **Release Calendar in TitanAdvisor**, which the Release Hub links to. [D]
3. To try the new version, switch to **NEXT** from the profile menu (office) or **Test in Next** (mobile). [D][V:KyP6SE_Z21Y]
4. To train staff on today's version, use **Practice**: profile icon, then **Train in Practice**. On mobile it is also called **Train in Practice**. [D]
5. Click **Follow** on the Release Notes page to be told whenever it is updated. [D]

Rules of the sandboxes:
- New features appear first in NEXT, then in Go (Live) and Practice. Practice is updated at the end of a release. [D]
- Emails and text messages are not delivered from Practice. [D]
- Accounting exports from Practice to Sage Intacct still land in your real Intacct, so avoid exporting. [D]
- You cannot contact Support from a sandbox. [D]
- Do not build your price book in NEXT: a 2023 trainer warned that NEXT is overwritten from a snapshot of live roughly weekly. [V:KyP6SE_Z21Y]

### How to decide who to ask (procedure F)

| Need | Ask | Why and what to bring |
|---|---|---|
| Turn on a feature, join Early Access or Private Preview, plan a new division, "what do we do next" | **CSM** | Most "feature configuration" notes say to contact the CSM. The CSM is proactive; copy them on escalated support cases. [D][V:FJU8cEZFym0][V:Ykb9lEX-wkI] |
| Demo, price or add a Pro product | **PAM**, or request a demo on the Pro Products page | Named in Dispatch Pro, Field Pro, Pricebook Pro, Fleet Pro and Enterprise Hub articles. [D] |
| An error or something broken | **Technical Support** | Bring screenshots, job numbers, a video and steps to repeat. [V:Ykb9lEX-wkI] |
| Enterprise Hub account | CSM or **Onboarder (OB)** | Needs at least two tenants. [D] |
| Pro rollout help (Contact Center Pro, Field Pro cutover) | **Pro Product Specialist** | A role named in two 2026 videos. [V:yGYu_RQqROI][V:BGaWU9Tg7YY] |
| Training | **ServiceTitan Academy**, free role-based certification (STCU), CSR lunch-and-learns | [V:HfREq47726I][V:Ykb9lEX-wkI] |
| Paid on-site review | A ServiceTitan-certified consultant | Called STCP in 2026 and "Professional Service Partner" in 2023. [V:Ykb9lEX-wkI][V:r4TRfuJUbbE] |
| Quick "how does this work" answers | **Atlas in support** (help inside the platform) and the help center | [D] |

Rule of thumb from a customer: use support first for quick bugs; use your CSM for process design and bigger questions. [V:FJU8cEZFym0]

## Reference 1: What ServiceTitan is and how the help center is laid out

ServiceTitan is one account (called a **tenant**) in which a home-service or contractor business runs the whole job: the call, the booking, the dispatch, the technician's visit, the estimate, the invoice and payment, the membership, the parts, the books and the reports. Larger or multi-location companies add **Enterprise Hub** to manage several tenants together. [D]

**The main areas of the product** (from the help center's "Product Areas" page) [D]:

| Area | What is in it | Guide |
|---|---|---|
| Core Operations | Call booking, dispatching, jobs and projects, estimates and sales, invoicing, payments, customer and location records, leads, customer notifications | booking-scheduling, dispatch, estimates-proposals, invoicing-payments-financing, crm-leads-sales, customer-communication |
| Pricebook and Agreements | Pricebook, Pricebook Pro, memberships, service agreements | pricebook-pricing, memberships-agreements |
| Field and Mobile | Field Mobile App, Field Pro, forms, Fleet Pro, installed equipment | field-mobile-app, pro-products |
| Scheduling and Dispatch | Scheduling Pro, Dispatch Pro | booking-scheduling, dispatch |
| Phones and Communication | Phones, Phones Pro, ServiceTitan CRM, Contact Center Pro | contact-center-csr, crm-leads-sales |
| Marketing | Marketing Pro, Marketing Pro v2 | marketing-pro, call-tracking-attribution |
| Accounting and Finance | Accounting, accounting integrations, payroll and timekeeping | accounting-integrations, payroll-timekeeping, job-costing-profitability |
| Inventory and Procurement | Inventory and purchase orders, full procurement integration | inventory-purchasing |
| Intelligence and Analytics | Atlas, Atlas in mobile, dashboards and scorecards, reports | ai-atlas-agents, reporting-kpis, titan-advisor |
| Industry Solutions | Project management, Enterprise Hub | commercial-construction, setup-admin |
| Platform and Settings | Settings (permissions, business units, integrations), partner integrations | setup-admin, integrations-api |

**How the help center is organized** [D]
- **Home** ("How can we help you?") offers: *Browse by job type* (On-Demand and Emergency Work; Memberships and Service Agreements; Installs and Small Projects; Construction and Large Projects), *Browse by Functionality* (Accounting, Phones, Reports, Marketing Pro, Phones Pro, Scheduling Pro, plus "View all products"), a **Package** panel for ServiceTitan Max, and **What's New** (Release Hub, blog, news).
- **Sections** in the site map: General Home, Residential, Commercial, Construction, Roofing, Mobile, and Release Hub. The same article is often repeated in several sections with different addresses, so check the "updated" date at the top of the page you land on.
- **Home pages for products** ("Scheduling Pro Home", "Marketing Pro Home" and so on) show a **Pro Product** or **Core Product** badge, a setup checklist, a **Required access** line and a quick-start guide. Some also say whether a try-before-you-buy demo exists.
- **Glossaries**: one main glossary ("Glossary") plus smaller ones for Contact Center Pro, Phones Pro, memberships, dispatching icons and alerts, and procurement.
- **In-product help**: Atlas answers questions about ServiceTitan features from inside the platform ("Atlas in support"). [D]
- **Other places**: Academy courses, the TitanAdvisor LaunchPad and Training View, the Customer Resource Hub (from the profile icon), Toolbox, office hours, a customer forum on Facebook and an Ideas Portal. [D][V:Ykb9lEX-wkI]

## Reference 2: Packaging as the official pages describe it today

**What the newest official pages say** (Release Hub ST-83 Release Notes page, 2026-11-25; Residential release notes, 2026-11-20) [D]:
- Package filter choices: **Core, Field AI, Demand AI, Max** and **Pro products**.
- "Starter, Essentials, and The Works are part of Core."
- "Max includes everything in Field AI and Demand AI."
- "Bought Pro products on their own? Choose Pro products."
- "Core is part of every package."
- Each update lists the packages it is available with.

**What the labels imply (our reading, not a stated list).** In the ST-83 notes, Field Pro updates carry Field AI, Max and Pro; Contact Center Pro, Voice Intelligence, Marketing Pro and Marketing Pro Ads updates carry Demand AI, Max and Pro; Virtual Agent updates carry Core, Demand AI, Max and Pro; estimates, jobs, service agreements and Field Mobile App updates carry Core. So Field AI appears to be the field-side AI and Pro bundle and Demand AI the call-and-marketing-side one. No page I read lists exactly what Starter, Essentials, The Works, Field AI or Demand AI contain; see "Unverified or conflicting items". [D]

**How the package tiers still show up in older and current sources**
- Starter, Essentials and The Works were the three packages in 2020 and 2021. In 2021, Starter had only the pre-built dashboards; Essentials could create dashboards from report modules only; The Works got everything; legacy customers counted as The Works. [V:dh71g8SkmnY][V:jccivtOJjYw]
- Configurable payroll was The Works only in 2021. [V:hrngH2FAhHA]
- In 2020, API access was not in every package ("The Works" or legacy). [V:RoDG7dJngpc]
- In 2025 the custom-report builder button was only for The Works or legacy packages. [V:9NiLvwaC0kQ]
- In October 2026 the official AI voice agent FAQ still names "The Essentials + The Works" as the target packages for residential companies using Basic Phones or Phones Pro. [D]

**Pro products** are separate subscriptions: Dispatch Pro, Scheduling Pro, Marketing Pro, Phones Pro, Contact Center Pro, Fleet Pro, Pricebook Pro, Field Pro (and Sales Pro before it). Their articles say to request a demo on the Pro Products page or ask your CSM or PAM. [D] Max "also includes the Pro products" (ST-82 notes), although the Max guide calls Fleet optional. [D]

## Reference 3: What Max is

- **Positioning.** The Max onboarding article calls it "a brand-new experience", not a re-bundle: built on ServiceTitan's foundation with a native AI layer, designed to work as one connected system. [D]
- **What it brings together.** Marketing and lead generation; booking and lead recovery (AI Voice Agent, online booking widget); contact center (Contact Center Pro is the recommended telecom); scheduling and capacity; dispatching; field execution (pre-job briefs, diagnostics, recordings); pricing and estimates; fleet (optional); and a unified workspace to watch demand against capacity. [D]
- **Max-only capabilities** named in the sources: AI, capacity-aware demand orchestration; end-to-end customer-communication automation across channels; a workspace to manage every automation; Benchmark+ (peer comparison); the Max Workspace with its 14-day demand-versus-capacity forecast; AI alerts and recommended actions. [D]
- **Telecom choice.** New customers get the full Contact Center Pro capability. Existing customers may keep Basic Phones or Phones Pro, or move to Contact Center Pro; what is included differs for existing customers, so your implementation team confirms it. Voice Agent and Second Chance Leads work on all three telecom systems; Abandoned Call Recovery works on all three. [D]
- **Admin prerequisites.** An Enterprise Hub network is required for the recommended user-creation workflow. [D]
- **How the vendor describes it (October 2026 keynote).** A package of "30-plus AI agents" sharing a "company brain", with Atlas as the chat interface. Announced there: a standalone Atlas mobile app for office users, an Automation Hub for no-code automations, and a ServiceTitan MCP server so outside AI tools can work with your data. These are marketing claims and announcements; check the Release Hub for what has shipped. [V:WPv8Ob4ML0Q]
- **Speed of rollout, one customer.** A 35-truck HVAC company signed in February and went live in March 2026; Dispatch Pro ran in a couple of days and fully automated in about a week because job types and adaptive capacity were already clean. [V:AEss1EzOpbU]

## Reference 4: Industries ("editions")

The Release Hub uses six **industries**. Each has its own release-notes page. [D]

| Industry | What the sources tie to it | Guide |
|---|---|---|
| Residential Service and Replacement | The home of Dispatch Pro ("primarily for" this type), memberships, call-booking tools; examples centre on HVAC, plumbing, electrical | dispatch, memberships-agreements, estimates-proposals |
| Residential Construction | No feature list specific to this industry was found in the sources read; use its release-notes page and the construction help section | commercial-construction |
| Commercial Service and Replacement | Work orders from outside systems, service agreements and visit templates, Not-to-Exceed (NTE) limits (ST-83, Core, Private Preview) | commercial-construction |
| Commercial Construction | Project tracking with the option to lock transactions on completed or canceled projects (ST-81); progress billing for large jobs; a Construction Administrator certification add-on exists | commercial-construction |
| Roofing and Exteriors | Contract Builder (Early Access in 2026), crew and production scheduling, material tracking, insurance supplements and lien waivers (glossary tags) | roofing-exteriors |
| Property Care | Routing and route optimization, recurring service agreements, Chemical Tracking (limited rollout to pest control, lawn, and pool and spa accounts, needs the Purchasing module) | setup-admin (no dedicated guide) |

Sources: [D] for the industry names, the commercial, roofing and Property Care rows; [V:WkE08NQoMGw] for project locking and Contract Builder. The help center's own sections (Residential, Commercial, Construction, Roofing) do not map one-to-one onto these six; see "Unverified or conflicting items".

## Reference 5: Product and module table

Package labels are what the Release Hub or help article says, not a price list. "Guide" means the skill guide that teaches it.

### Core areas (no Pro subscription named)

| Product | What it does | Guide |
|---|---|---|
| Call booking and Leads | Inbound calls become leads or booked jobs; call classification (booked, unbooked, excused) feeds booking-rate reporting [D] | booking-scheduling, crm-leads-sales |
| Dispatch Board | Grid or map of jobs, technicians and appointments; manual or drag-and-drop assignment [D] | dispatch |
| Jobs and Projects | The job is the "centre of gravity"; projects group large jobs with budgets and billing [D] | commercial-construction |
| Estimates and Sales | Estimates from Pricebook items, good-better-best, digital proposals [D] | estimates-proposals |
| Invoicing, Payments and Financing | Invoices; **ServiceTitan Payments** for card, ACH and check in the office and field (card readers are ordered through ServiceTitan's payment setup team); third-party financing [D] | invoicing-payments-financing |
| Pricebook | Catalog of services, materials and equipment and their prices [D] | pricebook-pricing |
| Memberships and Service Agreements | Recurring services and contracts; recurring service events appear in Follow Ups [D] | memberships-agreements |
| Field Mobile App | Technician app; the new fully native app began replacing the legacy one in late 2025, and it has its own version numbers (25.0, 26.0) [D][V:f7KWEqbGGLk] | field-mobile-app |
| Chat | Two-way texting with customers for dispatchers and CSRs; needs account configuration and permissions; listed under Core Products in ST-82 [D] | customer-communication |
| Forms, Installed Equipment | Custom checklists and equipment records [D] | field-mobile-app |
| Inventory and Purchasing | Parts, trucks and warehouses, purchase orders, procurement integrations [D] | inventory-purchasing |
| Accounting, Payroll, Reports | Chart of accounts, journal entries, integrations; timesheets and commissions; reports, dashboards, Rollup Reporting [D] | accounting-integrations, payroll-timekeeping, reporting-kpis |
| TitanAdvisor (TAD) | Automated best-practice guide with a score, four stages, training and a release calendar; free for all customers [D][V:kGgSfXTxDuw] | titan-advisor |

### Pro products and AI products

| Product | What it does | Who it is for | Packaging | Guide |
|---|---|---|---|---|
| **Dispatch Pro** | AI dispatching: picks the technician and sequence from predicted job value, skills, performance and drive time. **Assist Mode** (dispatcher approves) or **Auto Mode** (assigns on its own). Works only with managed technicians; value builds over a few weeks [D] | Administrators, managers, dispatchers; "primarily for Residential Service and Replacement" and dispatch-for-dollars trades [D] | Pro product; part of Max [D] | dispatch, pro-products |
| **Scheduling Pro** | Online booking widget with real-time availability, question logic and job-type mapping; Reserve with Google; book-before-you-buy demo [D]. One customer booked 20 to 25 percent of jobs this way in 2025 [V:WM-l7BX69BU] | Marketing and office staff; any trade with web traffic | Pro add-on [D] | booking-scheduling |
| **Marketing Pro** (v1 and v2) | Email, SMS and direct-mail campaigns, audiences, reputation and review requests, campaign ROI; **Ads Optimizer** tunes Google Ads spend from real revenue and capacity; **Marketing Pro Ads** covers the Meta pixel and event mapping; Atlas builds audiences in plain language [D] | Marketing managers, owners | Demand AI, Max, Pro [D] | marketing-pro, call-tracking-attribution |
| **Phones Pro** | Cloud phone system built into ServiceTitan: routing, recording, call tracking, Standard or Advanced seats; PowerDialer outbound calling (2021) [D][V:FZHa1hI-RCg]. Originally built on a third-party phone service [V:yGYu_RQqROI] | CSRs and call managers on one account | Subscription [D] | contact-center-csr, call-tracking-attribution |
| **Contact Center Pro (CCP)** | Multi-account call-center platform: queues, routing, guided booking, call monitoring, messages, voicemail, Voice Agent, Second Chance Leads; Poly desk phones supported; needs an Enterprise Hub account (free if you have one account) [D][V:c6jj_G9tqg0] | Call centers, multi-location companies, any company wanting one shared call staff | Demand AI, Max, Pro; its home page also carries an Early Access note [D] | contact-center-csr |
| **Fleet Pro** | GPS and AI-camera fleet management with telematics partner Azuga: live map, driver scores, alerts, geofences, maintenance. Hardware must be installed first; 2023 packages were Track, View and Smart View [D][V:YYmbsxkj72g] | Operations managers, dispatchers | Pro subscription; optional in Max [D] | pro-products |
| **Pricebook Pro** | Pre-built catalog of services with generic materials and equipment, updated monthly by ServiceTitan; Price Insights shows regional average prices (2022). **Pricebook Connect** is separate: vendor and manufacturer catalogs [D][V:yCx1XfWyHco] | Administrators, managers | Add-on subscription; Connect needs a supply-chain integration or Pricebook Pro [D] | pricebook-pricing |
| **Field Pro** | Records technician-customer conversations, pre-job briefs, Atlas for technicians (equipment, troubleshooting, calculators). **Standard** gives Atlas tools; **Advanced** adds recordings and briefs. "Field Pro v2" runs inside the Field Mobile App (ST-82) [D][V:BGaWU9Tg7YY] | Technicians, sales managers, owners | Field AI, Max, Pro [D] | field-mobile-app, pro-products |
| **Sales Pro** | Predecessor of Field Pro: separate app that recorded in-home sales conversations with AI summaries and coaching; one CEO reported about 30 percent higher average ticket (2025) [D][V:9HVT7Emz9Kk][V:z7o-nobnliA] | Sales technicians and managers | Migrate to Field Pro via the form on the Field Pro overview [D] | crm-leads-sales, pro-products |
| **Titan Intelligence (TI)** | "AI for the trades": ServiceTitan data turned into insights and features, with a Data Preferences control center; powers Dispatch Pro, Voice Agent, Atlas and more [D] | Everyone | Platform brand, not a SKU | ai-atlas-agents |
| **Atlas** | Conversational AI assistant inside ServiceTitan; administrators choose capabilities per person; used in mobile, in support, in Field Pro and in Marketing Pro; also being developed for capacity rules (Private Preview) and as a standalone app [D][V:WkE08NQoMGw] | Technicians, managers, office staff | Varies by product; each integration has its own enablement path [D] | ai-atlas-agents |
| **Virtual Agent / Voice Agent** | AI that answers inbound calls, books and reschedules jobs (also after hours), recognizes memberships, escalates to people and can text a payment link; **Outbound Virtual Agents**, **Rehash** and **Second Chance Leads** follow up unbooked demand [D][V:c6jj_G9tqg0] | Call centers, small offices | Virtual Agent items are labelled Core, Demand AI, Max, Pro; the FAQ names Essentials and The Works residential accounts [D] | ai-atlas-agents, contact-center-csr |
| **Voice Intelligence** | AI review of recorded calls with scorecards, call playbooks, Coaching Hub and exports to Rollup Reporting; in Max it reviews every recorded call [D][V:WkE08NQoMGw] | Call-center managers, CSR coaches | Demand AI, Max, Pro [D] | ai-atlas-agents, contact-center-csr |
| **Command Center / Max Workspace** | Single view of demand against capacity and AI-recommended actions, including demand orchestration that launches campaigns when a business unit is short of work [D][V:WkE08NQoMGw] | Owners, operations managers | Max [D] | ai-atlas-agents, reporting-kpis |
| **Enterprise Hub** | Manage several tenants: roles, users, rollup reports, centralized pricebook, template push, audit trail. Needs at least two tenants; ask your CSM or Onboarder [D] | Multi-location owners | Separate account, free for one-account Contact Center Pro [D] | setup-admin, reporting-kpis |
| **ServiceTitan CRM** | Opportunities, custom staging, notifications, mobile CRM; a Service CRM for commercial was announced in 2025 and some CRM items were Private Preview in 2026 [D][V:dLjnhjQ-SLo][V:WkE08NQoMGw] | Sales teams, commercial | Check the Release Hub label per item | crm-leads-sales |
| **Fintech (Ramp)** | Ramp Expense Management and Ramp Bill Pay inside ServiceTitan; needs CSM or Support enablement and accounts payable turned on [D][V:BGaWU9Tg7YY] | Owners, accountants | Release Hub "Fintech" category | accounting-integrations |
| **Automations** | A screen to set up and monitor your own automations; announced as an Automation Hub in 2026 [D][V:WPv8Ob4ML0Q] | Administrators | Private Preview then wider rollout | integrations-api |

"Chat Pro" appears in no help article title or Release Hub heading; Chat is listed as a Core product. [D]

## Reference 6: How releases work

**Numbering.** Releases are named **ST-NN** (ST-82, ST-83) and count up. Fixes come as point releases such as ST-77.1 to ST-77.3. [D]

**Cadence over time.** ST-42 appeared in April 2020 and releases came roughly every month or two through 2022. Names were given for a while (ST-57 "Zeus", ST-58 "Amber", ST-59 "Bongo"). From ST-67 (Fall 2023) releases carried seasons: Winter, Spring, Summer, Fall, four a year, through ST-78 (Summer 2026). From ST-79 (July 2026) they became numbers only and arrived about monthly (video overview dates: ST-79 27 July, ST-80 31 August, ST-81 23 September, ST-82 27 October, ST-83 25 November 2026). [V:UklaCtiMGEw][V:JnFIPNIZUW0][V:bEfY020uuCE][V:Mot6AO6VfYw][V:kmnc_PO3gRc][V:WkE08NQoMGw][V:BGaWU9Tg7YY][V:rUTlUMUFJa8][D]

**NEXT preview.** Each release page shows a date for when it is put in the **NEXT** environment: ST-78 on 23 June, ST-79 on 26 July, ST-80 on 30 August, ST-81 on 22 September, ST-82 on 25 October and ST-83 on 30 November 2026. NEXT shows how ServiceTitan will look and work after the release; live accounts get it afterwards. [D][V:NUb22nyz3W4]

**Release Hub.** A section of the help center, not a separate product. It has:
- **Release Notes**: latest release, filterable by package and industry, with a Follow button and a **Maintenance Log** ("Enhancements and Bug Fix Log"). [D]
- **Release Notes by Industry**: one page per industry. [D]
- **ST-NN Release Hub** pages: grouped as Core Products, Pro Products, Max, Fintech, Early Access and Field Mobile App, with Maintenance and Bug Fixes and a release overview video. [D]
- **Previous Releases** and a **Page Changelog**. [D]
- The **Field Mobile App** has its own versions (25.0 shipped with ST-82; a 26.0 release note exists). [D]
- A **Release Calendar** is in TitanAdvisor. [D]

**What to do each release.** Read the notes for your package and industry, watch the overview video, try the new items in NEXT, tell the affected team in a short meeting, and train on Practice. One customer's habit: a personal newsletter, a 30-minute department meeting, and assigned Academy courses. [V:NUb22nyz3W4]

## Best practices and benchmarks

Numbers below are what speakers or the vendor reported, not guarantees.

- **Max out what you own before buying another Pro product.** A roofing-and-exteriors delivery manager said a customer's owner asked exactly that; use Academy, the knowledge base and webinars. (2026) [V:GsVzlK9NzY0]
- **Name a ServiceTitan champion.** They read release notes, take Academy courses, and bring new releases to manager meetings. Good picks: a call-center manager, dispatcher, marketing manager or operations lead; avoid a manager tied up with field staff. (2026) [V:GsVzlK9NzY0]
- **Triage when you start.** A customer's first CSM asked for "the top 10 processes we need just to survive"; she adapted to ServiceTitan rather than bending it to the old way, kept a monthly CSM cadence, emailed the agenda in advance and copied the CSM on escalated support cases. (2025) [V:FJU8cEZFym0]
- **Prepare for every release.** Read the notes, watch the overview video, try items in NEXT, write a short newsletter, and hold a 30-minute meeting with the affected department. Existing users got training about every six months; new users got the full rollout each time. Expect about 80 percent of what you did before and 20 percent new. (2024) [V:NUb22nyz3W4]
- **Fix the foundations before Dispatch Pro.** A 2026 operations manager had Dispatch Pro running in days and fully automated in about a week because job types and adaptive capacity were already clean; others without that foundation took longer. [V:AEss1EzOpbU]
- **Scheduling Pro and Dispatch Pro together (2025 customer).** About 20 to 25 percent of booked jobs came through online booking; about 65 to 75 percent of jobs were assigned by Dispatch Pro; start with one job type per trade and keep the booking flow under five steps. [V:WM-l7BX69BU]
- **Sales Pro (2025 CEO).** About 30 percent higher average ticket after adoption; "a couple of hours" to implement; revenue up 73 and 84 percent in January and February year over year, driven by all Pro products together. [V:z7o-nobnliA]
- **Phones Pro (2020 customer).** A booking-rate rise of "at least 10 percent" was the speaker's own estimate. [V:cORCt3jzfLA]
- **Contact Center Pro (2026 customer).** One shared call staff for four companies; cross-company reports in half the time. Plan users, headsets and number porting first, because porting can cause big delays. [V:yGYu_RQqROI]
- **Voice Agent (2026 customer).** Budget several weeks to decide what the agent should and should not book; go-live was smooth after that. [V:f-vt83taLck]
- **Keynote benchmark (vendor, October 2026).** "Revenue realization" (revenue made versus what the day could have made): room average about 60 percent, best businesses high 80s to low 90s; vendor claim of 2x faster revenue growth for Pro and Max customers. [V:WPv8Ob4ML0Q]
- **Enterprise implementations (2025).** About 12 to 16 weeks including roughly 4 weeks of hypercare; smaller customers follow a shorter path. [V:KgWTLeX2_i4]
- **Certification (vendor figures, 2024).** After 30 days, support cases down 35 percent; 92 percent solved in one contact; TitanAdvisor score up 4 percent at 30 days and 11 percent at 120 days. [V:HfREq47726I]

## Troubleshooting and gotchas

- **"I read about it but cannot find it."** Check, in order: the package tags on the item, its stage (Private Preview, Early Access, Coming soon), whether your CSM must enable it, and whether your role has the new permission. [D]
- **Release banners can mislead.** Several older release pages still show their NEXT date after later releases shipped. Use the TitanAdvisor Release Calendar or ask your CSM when a release lands in your live account. [D]
- **Similar names.** Marketing Pro v1 and v2 are different product versions; Field Pro (Standard, Advanced) and Field Pro v2 are not the same thing; "Phones Pro" and "Contact Center Pro" are different systems. Check the version in the article. [D]
- **Old names in videos.** "Sales Pro" now leads to Field Pro; "FieldAssist" (2025) became Atlas in Field Pro; "Schedule Assistant" is legacy; "Adjustable Capacity Planning (ACP)" is a sunsetting tool replaced by Adaptive Capacity. [D][V:wZHscwbGkrg]
- **Telecom mismatch.** Features differ across Basic Phones, Phones Pro and Contact Center Pro; the Voice Agent FAQ for Basic Phones and Phones Pro targets residential companies in the US and Canada. [D]
- **Sandbox surprises.** No text or email goes out from Practice, but Intacct exports from Practice land in your real Intacct. Do not store real work in NEXT. [D][V:KyP6SE_Z21Y]
- **Residential versus commercial classification.** ServiceTitan treated a door on a house as residential whatever the customer; one company had to redo onboarding around projects when its work shifted to commercial construction. [V:FJU8cEZFym0]
- **Enterprise Hub needs two tenants** (and is free for a one-account Contact Center Pro customer). [D]
- **Field Mobile App versions are separate from ST numbers.** Items need a minimum app version (for example 25.0 for universal search). [V:BGaWU9Tg7YY]
- **Duplicate articles.** The same help article sits in several sections; trust the one with the newest "updated" date. [D]

## Changed over time

| Year | What was true | Source |
|---|---|---|
| 2020 | Three packages (Starter, Essentials, The Works); API access limited by package. Phones Pro was already in customer use (June testimonials about working remotely on it). Release ST-42 came out in April. | [V:RoDG7dJngpc][V:cORCt3jzfLA][V:UklaCtiMGEw] |
| 2021 | PowerDialer added to Phones Pro (June). Custom dashboards and configurable payroll arrived with ST-54, gated by package. Named releases began to appear (ST-57 "Zeus", December). | [V:FZHa1hI-RCg][V:dh71g8SkmnY][V:hrngH2FAhHA][V:JnFIPNIZUW0] |
| 2022 | Price Insights (January) gave regional average prices to Pricebook Pro users. Releases ST-58 "Amber" and ST-59 "Bongo". | [V:yCx1XfWyHco][V:bEfY020uuCE][V:g8P5CoS60IA] |
| 2023 | NEXT and Practice could be switched from the profile menu and mobile app (March). Fleet Pro was in early access (May). Seasonal release names began with ST-67, Fall 2023. | [V:KyP6SE_Z21Y][V:YYmbsxkj72g][V:Mot6AO6VfYw] |
| 2024 | TitanAdvisor was described in four stages; the free role-based certified-user program launched (September). "Pro Products" was a standard term. | [V:kGgSfXTxDuw][V:HfREq47726I][V:VWuz-7Fvuu4] |
| 2025 | Sales Pro (February) and Dispatch Assist (March) promoted; FieldAssist early access (spring) became Atlas in Field Pro (fall); the new native Field Mobile App began replacing the legacy app (September). | [V:9HVT7Emz9Kk][V:ofX0gTEQRFg][V:wZHscwbGkrg][V:xX5Uqy_iN9g][V:f7KWEqbGGLk] |
| 2026 | Contact Center Pro presented as Phones Pro's successor. Seasonal names ended after ST-78; Max appeared as its own Release Hub category from ST-79; Field Pro v2 and Voice Intelligence updates in ST-82; Release Hub filter switched to Core, Field AI, Demand AI, Max and Pro in ST-83. Certified Technician launched in July; keynote announcements in October. | [V:yGYu_RQqROI][D][V:BGaWU9Tg7YY][V:synBmlMhYaA][V:WPv8Ob4ML0Q] |

How to recognise an older setup: if your notes talk about "Sales Pro", "FieldAssist", "ACP" daily caps, "Starter/Essentials/The Works" only, or seasonal release names, you are reading pre-2026 material; compare with the current article before acting.

## Variants by business type

| Topic | Residential | Commercial | Construction | Roofing and Exteriors | Property Care |
|---|---|---|---|---|---|
| Recurring work | Memberships [D] | Service agreements and visit templates (not the same as memberships); NTE limits on work orders (Core, Private Preview, US) [D][V:WkE08NQoMGw] | Projects with budgets and billing [D] | Contract Builder (Early Access), crew and production scheduling [V:WkE08NQoMGw][D] | Recurring service agreements, minimum spacing between visits [D] |
| Special features | Voice Agent target market: US and Canada residential [D] | CMMS work orders (ServiceChannel, Corrigo examples) [D] | Project transaction locking [V:WkE08NQoMGw] | Insurance supplements, lien waivers (glossary) [D] | Chemical Tracking for pest, lawn, pool and spa, needs Purchasing [D] |

Other differences: Dispatch Pro is primarily for residential service and replacement, roofing has crew and production scheduling, and Property Care has routing with Advanced Route Optimization. [D] Prescreen financing is U.S. only (early access in 2026). [V:WkE08NQoMGw]

## Glossary

Meaning notes: **[D]** official glossary or article; **[V:id]** a video; **(general)** a standard business or trade meaning not defined by a ServiceTitan source.

### ServiceTitan people, programs and accounts

| Term | Plain-English meaning |
|---|---|
| ServiceTitan, ST | The company and the product; "ST" prefixes releases (ST-83) and "ST Payments" [D] |
| Tenant | One ServiceTitan account for one company or brand; Enterprise Hub manages several [D] |
| Network (Enterprise Hub) | The group of tenants an Enterprise Hub administrator manages [D] |
| EH | Enterprise Hub [D] |
| CSM | Customer Success Manager: your ServiceTitan guide for setup, features and process questions [D][V:FJU8cEZFym0] |
| PAM | Pro Account Manager: your contact for Pro products [D] |
| OB | Onboarder: helps a new account or Enterprise Hub get set up [D] |
| Pro Product Specialist | ServiceTitan person who helps roll out a Pro product [V:yGYu_RQqROI] |
| Technical Support | Reactive help for errors; cannot be reached from sandboxes [D][V:Ykb9lEX-wkI] |
| Academy | ServiceTitan's training site [D][V:HfREq47726I] |
| STCU | ServiceTitan Certified User: free, role-based certification with levels Explorer, Navigator, Commander [V:HfREq47726I] |
| STCP / PSP | Paid consultants certified by ServiceTitan (STCP in 2026); "Professional Service Partner", formerly "Certified Providers" (2023) [V:Ykb9lEX-wkI][V:r4TRfuJUbbE] |
| Ignite, Ember, Spark, Torch | Free ServiceTitan programs: group onboarding, TitanAdvisor coaching, peer sessions and a members' network [V:Ykb9lEX-wkI] |
| Pantheon | ServiceTitan's yearly customer conference; Toolbox Live is a smaller event [V:Ykb9lEX-wkI] |
| COE | Center of Excellence: an internal team at a bigger customer that owns ServiceTitan processes [V:XOgQOwi7T8w] |
| RT3 | An industry association that helps contractors adopt technology [V:dOyDagV8EwY] |
| EOS | Entrepreneurial Operating System, also called Traction: a leadership-team management framework some owners adopt; not a ServiceTitan feature [V:b71OOtwFsL0] |
| CEO, COO, CFO, CTPO, VP | Chief executive, operating, financial, technology-and-product officers; vice president (general) |

### Packages, stages and environments

| Term | Plain-English meaning |
|---|---|
| Core | The base ServiceTitan product, part of every package; contains Starter, Essentials and The Works [D] |
| Starter, Essentials, The Works | The three Core tiers; The Works is the fullest (2021: Starter pre-built dashboards only, Essentials report modules, Works everything) [D][V:dh71g8SkmnY] |
| Legacy package | A customer who signed up before packages existed; treated like The Works for some features [V:dh71g8SkmnY] |
| Field AI, Demand AI | The two AI packages that Max combines [D] |
| Max (ServiceTitan Max, "MAX") | The AI-native package including Field AI, Demand AI and the Pro products [D] |
| Pro product / Pro products | A separately bought add-on such as Dispatch Pro [D] |
| Add-on | Any extra subscription on top of your package (general) |
| Fintech | Release Hub category for payables and money tools such as Ramp [D] |
| Private Preview | Invitation-only early use; ask your CSM [D] |
| Early Access | Opt-in pre-release; may change [D] |
| Closed beta / Open beta | Limited-approval pre-release / open to any user who wants to try [D] |
| General Availability (GA) | Official release open to all users [D] |
| Coming soon | Announced but not yet in accounts [D] |
| Go | Your live ServiceTitan account (go.servicetitan.com) [D][V:KyP6SE_Z21Y] |
| NEXT | The preview environment showing the coming release [D] |
| Practice, Train in Practice | Stable training sandbox; mobile calls it Train in Practice; Test in Next is the mobile NEXT mode [D] |
| ST-NN, point release | Release number (ST-83); point release (ST-77.1) is a follow-up fix release [D] |
| Release Hub | Help-center section for release notes and the maintenance log [D] |
| Maintenance Log | Enhancements and Bug Fix Log [D] |
| Field Mobile App (FMA) | The technician app, with its own versions (25.0, 26.0) [D] |
| Release Calendar | Dates listed in TitanAdvisor [D] |

### Products and AI

| Term | Plain-English meaning |
|---|---|
| TI (Titan Intelligence) | ServiceTitan's AI engine and brand for trades data [D] |
| Atlas, Ask Atlas | Chat assistant; "Ask Atlas" is the in-app button for technicians and managers (also "Ask Field Pro") [D] |
| Voice Agent, Virtual Agent, VA | AI that answers inbound calls and books jobs without a person; other names: AI receptionist, Virtual CSR [D] |
| AI Concierge, Agent Studio | Places where you set up agents such as the inbound SMS opening message [V:WkE08NQoMGw] |
| Outbound Virtual Agents | AI agents that run outbound campaigns [D] |
| Rehash | Follow-up on unbooked Voice Agent calls [D] |
| Second Chance Leads | AI flags unbooked calls worth calling back [V:c6jj_G9tqg0][D] |
| Speed to Lead | Reaching a new lead fast, by agent or CSR [D] |
| Abandoned Call Recovery | Automatic callback task when a caller hangs up before reaching a CSR [D] |
| Voice Intelligence | AI scoring and review of calls [D] |
| Call Playbook | Descriptions of job types, business units and tags that Voice Intelligence uses to spot mismatched bookings [V:BGaWU9Tg7YY] |
| Coaching Hub | Voice Intelligence area for coaching CSRs [D] |
| CCP | Contact Center Pro [D] |
| Max Workspace, Command Center | Hub for demand, capacity and recommended actions [D][V:WkE08NQoMGw] |
| Demand Orchestration | Forecasts the next two weeks of bookings per business unit and suggests a campaign when short; needs Adaptive Capacity [V:WkE08NQoMGw] |
| Benchmark+ | Peer comparison tool, Max [D] |
| Assist Mode, Auto Mode | Dispatch Pro: dispatcher approves suggestions / system assigns by itself [D] |
| Console (Dispatch Pro) | Rules and alerts screen showing what Dispatch Pro could not handle [V:AEss1EzOpbU] |
| Work stream | Group of business units, zones and teams a dispatcher is limited to [V:WkE08NQoMGw] |
| Pre-Job Brief | Short audio or text summary of a customer's history before a visit [D][V:xX5Uqy_iN9g] |
| Field Pro Standard / Advanced | Atlas tools only / adds recordings and briefs [D] |
| Pricebook Connect | Vendor and manufacturer catalog marketplace [D] |
| Smart Start | Pricebook Pro's guided starting point [D] |
| Ads Optimizer | Marketing Pro tool that tunes Google Ads spend [D][V:6l0fhvf0o7w] |
| Autopilot Library | Ready-made campaign templates [D] |
| Azuga | Telematics hardware partner for Fleet Pro [D] |
| Fleet SmartView, AI Camera | Live fleet map; dual-facing AI dash camera [D] |
| Geofencing | Map boundaries that trigger alerts or Auto-Arrive [D] |
| Titan Score | Account health score for how fully you use ServiceTitan [D] |
| TAD (TitanAdvisor) | Rocket-ship best-practice guide with score and stages; "TAD Tune-Up" are short feature videos [D][V:Ykb9lEX-wkI] |
| LaunchPad | TitanAdvisor setup path before go-live [D] |
| TitanExchange | Library of pre-built reports, dashboards and forms [V:Ykb9lEX-wkI] |
| Rollup Reporting | Cross-tenant reports in Enterprise Hub [D] |
| MCP | Standard way outside AI tools connect to a system; ServiceTitan announced a server for it [V:WPv8Ob4ML0Q] |

### Operations and sales

| Term | Plain-English meaning |
|---|---|
| BU (Business Unit) | Internal division used to segment work, reporting and accounting, set under **Settings > Business Units** [D] |
| CSR | Customer Service Representative: answers calls and books jobs [D] |
| Job, Job Type, Appointment | The work record; its category; a scheduled visit (one job can have several) [D] |
| Dispatch Board | Main grid or map of jobs and technicians [D] |
| Arrival window, OMW (On My Way), Auto-Arrive | Customer arrival range; heading-to-you text; automatic arrival at the site [D] |
| Zone | A group of zip codes used to organize bookings and the board [D] |
| Adaptive Capacity (ADCAP) | Real-time engine that limits bookings to real technician availability [D][V:araZMYyoND8] |
| ACP | Adjustable Capacity Planning: legacy daily booking limits, being replaced [D] |
| Capacity Rules, Availability Threshold | Booking limits; buffer minutes added to jobs [D] |
| Skills | Tags saying which jobs a technician can do [D] |
| Managed technician | A technician type Dispatch Pro requires [D] |
| Tags | Labels on jobs or customers for filtering and automation [D] |
| Estimate, Sold estimate, Closed estimate | Quote; sold but possibly below threshold; sold at or above the sold threshold [D] |
| Sold threshold | Minimum subtotal that counts as converted or closed [D] |
| Converted job, No-charge job | Job at or above the threshold; recall or warranty job not charged [D] |
| Opportunity, Open / Won / Dismissed | Group of estimates; status [D] |
| Lead, Call lead, Marketing lead, Booked, Unbooked, Excused call | Lead types and call outcomes [D] |
| TGL (Technician-Generated Lead) | A technician convinces a customer to book another job or estimate [D][V:hrngH2FAhHA] |
| CBR (Call Booking Rate) | Percent of inbound calls that become booked jobs [D] |
| ACW | After Call Work Time: wrap-up time after a call [D] |
| Split | Credit share between technicians on a job [D] |
| Debrief | Technician's end-of-job review [D] |
| Membership, Service Agreement | Recurring plan; commercial-style contract [D] |
| Membership type, Recurring service, Recurring service event | Template; the visits included; a visit due to be booked in Follow Ups [D] |
| Sale task, Renewal task, Billing task | Pricebook items that sell, renew or bill a membership [D] |
| Deferred revenue | Money collected before services are delivered, recognized later [D] |
| Customer record, Location record | The account; the property [D] |
| Recall job | Return visit to fix a prior job [D] |
| After Hours Modifier | Automatic surcharge for nights and weekends [D] |
| Aggregator | Lead site such as Angi or Thumbtack [D] |
| Audit Trail | Log of who changed what and when [D] |
| Batch | Group of audited invoices ready to post [D] |
| GTV | Gross Transaction Value processed through ServiceTitan [D] |
| Supplement, Insurance restoration, Lien waiver, Production schedule, Progress billing | Roofing and project terms [D] |

### Phones, texting and marketing

| Term | Plain-English meaning |
|---|---|
| IVR | Phone menu that routes callers [D] |
| Screen pop | Caller's record opens automatically when the call is answered [D] |
| Whisper coaching | Supervisor coaches a CSR without the customer hearing [D] |
| Queue Management | Hold music, overflow and priority routing [D] |
| DNI | Dynamic Number Insertion: shows different tracking numbers by traffic source [V:6l0fhvf0o7w] |
| 10DLC, A2P, TCR | Business texting registration: approved ten-digit number; carrier rules for app-to-person texts; The Campaign Registry [D][V:QKw4WgoSjzQ] |
| CNAM | Caller-ID name shown on calls [V:pAxb1RFddHk] |
| SMS, MMS | Text and picture messages [D] |
| LSA, Reserve with Google | Google Local Services Ads; booking from Google Search and Maps [V:mw7WhMy1qVw][D] |
| PPC, ROAS, ROI, CAC, UTM, GA4, SEO | Paid clicks; return on ad spend; return on investment; cost to win a customer; tracking tags on links; Google Analytics 4; search optimization (general) |
| Smart Attribution | Marketing Pro Ads feature for cleaner source credit [D title] |

### Money and business

| Term | Plain-English meaning |
|---|---|
| KPI | Key performance indicator: a number you manage by, such as booking rate or average ticket (general) |
| GL | General ledger: the books; GL accounts code each charge for accounting export (general) |
| PO | Purchase order sent to a vendor [D] |
| AR, AP | Accounts receivable (owed to you); accounts payable (you owe) (general) |
| P&L, GM, EBITDA | Profit and loss; gross margin; earnings before interest, taxes, depreciation and amortization (general) |
| ARPU | Average revenue per user (or unit); not defined or used in the sources read; general finance term |
| WIP, COD | Work in progress; cash on delivery (general) |
| M&A, PE, LOI | Mergers and acquisitions; private equity; letter of intent (general) |
| ACH | Bank-to-bank electronic payment [D] |
| NPS | Net promoter score: customer-satisfaction survey (general) |

### Trade and technology acronyms

| Term | Meaning |
|---|---|
| NTE | Not-to-Exceed: a spending cap on a work order; ServiceTitan tracks it with alerts and increase requests [D][V:WkE08NQoMGw] |
| CMMS | Computerized maintenance management system, such as ServiceChannel or Corrigo, that sends commercial work orders [D] |
| RFI | Request for information (construction) (general) |
| RTU | Rooftop unit (HVAC) (general) |
| HVAC, SEER, A2L, IAQ, BTU | Heating and cooling; efficiency rating; a newer refrigerant class; indoor air quality; heat unit (general) |
| ACCA, NATE, AHRI, HARDI, PHCC, SMACNA, MCAA, NCCER, GAF | Trade associations, certification bodies and a roofing manufacturer named in videos (general) |
| EPA, OSHA, MEP, BIM, BMS, WQA | Regulators; mechanical-electrical-plumbing; building models; building management systems; Water Quality Association (general) |
| FSM, ERP, CRM | Field service, enterprise resource planning and customer relationship software (general) |
| MFA, SSO | Extra sign-in step; one sign-in across systems; more sensitive permissions always require MFA [V:BGaWU9Tg7YY] |
| MDM | Mobile device management for company phones [V:mh-gH6mgb8o] |
| UAT | User acceptance testing before go-live [V:KgWTLeX2_i4] |
| SOP, SLA, QA, OEM, PTO, PM | Standard operating procedure; service-level agreement; quality assurance; manufacturer; paid time off; project manager or preventive maintenance (general) |
| API, OCR, QR, NFC | Software connection; text scanning from photos; QR codes; tap-to-pay (general) |
| CSP | Client-specific pricing: customer-based rule for time-and-materials pricing [V:ldzdEb8WJss] |
| ISR, BDR | Inside sales rep; business development rep (general) |
| DISC, VARK | A behavior assessment; four learning styles, used in training sessions [V:rx6I9Jj999E] |
| LMS | Learning management system (general) |

## Related guides

setup-admin, pro-products, ai-atlas-agents, release-timeline, titan-advisor, contact-center-csr, booking-scheduling, dispatch, marketing-pro, call-tracking-attribution, field-mobile-app, pricebook-pricing, estimates-proposals, memberships-agreements, invoicing-payments-financing, accounting-integrations, reporting-kpis, crm-leads-sales, customer-communication, commercial-construction, roofing-exteriors, integrations-api.

## Official docs

- ServiceTitan help center home - https://help.servicetitan.com/
- Product Areas Home - https://help.servicetitan.com/docs/product-areas
- Glossary - https://help.servicetitan.com/docs/glossary-overview
- Release Notes (ST-83) - https://help.servicetitan.com/release-hub/docs/st-release-notes
- Previous Releases - https://help.servicetitan.com/release-hub/docs/past-releases
- ST-82 Release Hub - https://help.servicetitan.com/release-hub/docs/st-82-release-hub
- Residential Service and Replacement Release Notes - https://help.servicetitan.com/release-hub/docs/residential-service
- Catch work order overruns early with Not-to-Exceed (NTE) limits - https://help.servicetitan.com/release-hub/docs/catch-work-order-overruns-early-with-not-to-exceed-nte-limits
- An introduction to ServiceTitan Max - https://help.servicetitan.com/docs/an-introduction-to-servicetitan-max-what-it-is-and-why-it-matters
- ServiceTitan Max cross-feature workflow reference guide - https://help.servicetitan.com/docs/servicetitan-max-cross-feature-workflow-reference-guide
- Titan Intelligence Overview - https://help.servicetitan.com/docs/titan-intelligence-overview
- Atlas Home - https://help.servicetitan.com/docs/atlas
- TitanAdvisor Home - https://help.servicetitan.com/docs/titanadvisor
- Field Pro overview - https://help.servicetitan.com/docs/field-pro-overview
- Dispatch Pro overview - https://help.servicetitan.com/docs/dispatch-pro-overview
- Scheduling Pro Home - https://help.servicetitan.com/docs/scheduling-pro
- Marketing Pro Home - https://help.servicetitan.com/docs/marketing-pro
- Phones Pro Home - https://help.servicetitan.com/docs/phones-pro-1
- Contact Center Pro Home - https://help.servicetitan.com/docs/contact-center-pro-home
- Fleet Pro Home - https://help.servicetitan.com/docs/fleet-pro
- Pricebook Pro vs. Pricebook Connect - https://help.servicetitan.com/docs/pricebook-pro-and-pricebook-connect-differences
- Enterprise Hub Home - https://help.servicetitan.com/docs/enterprise-hub
- Payments Home - https://help.servicetitan.com/docs/payments-overview
- Chat benefits and use cases - https://help.servicetitan.com/docs/chat-benefits-and-use-cases
- AI Voice Agent for Basic Phones and Phones Pro - FAQ - https://help.servicetitan.com/docs/ai-voice-agent-for-basic-phones-and-phones-pro-faq
- Using ServiceTitan Practice - https://help.servicetitan.com/docs/using-servicetitan-practice
- Property Care home - https://help.servicetitan.com/docs/property-care-home
- Not read but useful: Enhancements and Bug Fix Log - https://help.servicetitan.com/release-hub/docs/st-bug-fix-log

## Sources

- WM-l7BX69BU | 2025-10-09 | Scheduling Pro and Dispatch Pro customer story
- AEss1EzOpbU | 2026-11-06 | Maximizing and Implementing Dispatch Pro
- z7o-nobnliA | 2025-10-15 | How We Grew 100% With Sales Pro
- 9HVT7Emz9Kk | 2025-02-18 | Introducing Sales Pro
- YYmbsxkj72g | 2023-05-04 | Introducing Fleet Pro (2023 demo)
- VWuz-7Fvuu4 | 2024-05-15 | Pro Product Referrals (term only)
- xX5Uqy_iN9g | 2025-10-31 | Field Pro Advanced mobile AI features
- WkE08NQoMGw | 2026-09-23 | Release #81 overview
- BGaWU9Tg7YY | 2026-10-27 | Release #82 overview
- NUb22nyz3W4 | 2024-09-13 | Safely Test and Prep for Future Updates
- KyP6SE_Z21Y | 2023-03-20 | Next vs Practice sandbox environments
- yGYu_RQqROI | 2026-04-30 | How Contact Center Pro Improves Booking Rates
- c6jj_G9tqg0 | 2026-04-30 | Say Goodbye to Abandoned Calls (Contact Center Pro)
- f-vt83taLck | 2026-05-14 | AI Voice Agent for a 65-person team
- FJU8cEZFym0 | 2025-11-13 | How to Develop a Great CSM Relationship
- KgWTLeX2_i4 | 2025-08-14 | Implementation, Unfiltered
- kGgSfXTxDuw | 2024-08-21 | Get to know Titan Advisor
- VPVveD7mMEw | 2025-03-23 | Enterprise Hub user role reports
- HfREq47726I | 2024-09-26 | The ServiceTitan Certified User Advantage
- synBmlMhYaA | 2026-09-03 | The ServiceTitan Certified Technician
- f7KWEqbGGLk | 2025-10-09 | The New Field Mobile App Is Here
- cORCt3jzfLA | 2020-06-18 | ServiceTitan Customers on Phones Pro
- FZHa1hI-RCg | 2021-06-25 | Introducing PowerDialer
- yCx1XfWyHco | 2022-01-27 | Price Insights
- ofX0gTEQRFg | 2025-03-06 | Dispatch Assist
- wZHscwbGkrg | 2025-05-27 | FieldAssist (Spring 2025)
- GsVzlK9NzY0 | 2026-05-28 | ServiceTitan Exteriors lessons
- dh71g8SkmnY | 2021-08-13 | Custom dashboards (packages)
- jccivtOJjYw | 2021-08-13 | ST-54 release notes overview
- hrngH2FAhHA | 2021-08-13 | Configurable payroll
- RoDG7dJngpc | 2020-08-11 | Setting up Zapier with ServiceTitan
- 9NiLvwaC0kQ | 2025-11-24 | Custom reporting (TAD Tune-Up)
- dLjnhjQ-SLo | 2025-09-29 | Pantheon 2025 commercial and construction keynote
- WPv8Ob4ML0Q | 2026-10-17 | Pantheon 2026 keynote
- Ykb9lEX-wkI | 2026-05-07 | Get More Out of ServiceTitan: resources
- UklaCtiMGEw | 2020-04-09 | ST-42 release notes (title and date only)
- JnFIPNIZUW0 | 2021-12-14 | Release #57 (title and date only)
- bEfY020uuCE | 2022-02-14 | Release 58 (title and date only)
- g8P5CoS60IA | 2022-04-13 | Release #59 (title and date only)
- Mot6AO6VfYw | 2023-10-05 | Release #67 Fall 2023 (title and date only)
- kmnc_PO3gRc | 2026-07-27 | Release #79 (title and date only)
- rUTlUMUFJa8 | 2026-11-25 | Release #83 (title and date only)
- r4TRfuJUbbE | 2023-11-14 | Key Indicators That Your Data Is Broken (term context only)
- dOyDagV8EwY | 2025-09-30 | Roofers' playbook for tech onboarding (term context only)
- XOgQOwi7T8w | 2023-07-27 | Center of Excellence (term context only)
- b71OOtwFsL0 | 2021-11-16 | Building a $50M service company (term context only)
- 6l0fhvf0o7w | 2023-11-09 | Ads Optimizer (term context only)
- QKw4WgoSjzQ | 2025-01-15 | Texting registration warning (term context only)
- pAxb1RFddHk | 2022-01-04 | Outbound calls shown as spam (term context only)
- ldzdEb8WJss | 2024-09-25 | Pricebook Fundamentals (term context only)
- mw7WhMy1qVw | 2020-12-07 | Google Local Services integration (term context only)
- araZMYyoND8 | 2026-11-19 | Mastering AI Adoption With ADCAP, Virtual Agent, and Dispatch Pro (term context only)
- rx6I9Jj999E | 2025-10-18 | Developing a Plan for Ongoing Training (term context only)
- mh-gH6mgb8o | 2020-12-09 | Protecting mobile devices (term context only)

## Unverified or conflicting items

1. **What each package contains.** No page I read lists what Starter, Essentials, The Works, Field AI or Demand AI include. The Release Hub tags and the 2021 videos give only partial hints, and 2021 gating (dashboards, payroll, API) may have changed.
2. **How to see your own package.** The sources name no in-app screen that shows it; asking the CSM is the only dependable route found.
3. **What Max includes exactly.** The ST-82 notes say Max includes the Pro products, the Max guide says Fleet is optional, and what is included differs for existing customers versus new ones. Prices are not in any source.
4. **When a release reaches live accounts.** Pages show a NEXT date; ST-78 to ST-82 pages still show those dates after later releases, and no live date was found. "About monthly" comes from video upload dates.
5. **NEXT and Practice refresh rules conflict.** Official article: Practice is updated at the end of a release. A 2023 trainer: NEXT is overwritten weekly from live and Practice refreshes monthly. A 2024 customer: Practice is static and does not reset on Fridays. Treat the official article as current.
6. **Adaptive Capacity and ACP.** The glossary tags Adaptive Capacity as Scheduling Pro, while Scheduling Pro's setup lists it as one of four capacity options; the Max guide writes "Ad Cap (ACP)" where the glossary defines ACP as legacy Adjustable Capacity Planning.
7. **"Sold Pro" in the glossary.** It tags Digital Proposals, Good-Better-Best, Visual Pricebook and Upsell Tracking as "Sold Pro", a name not seen elsewhere; other guides treat estimates as Core.
8. **Dispatch Pro refresh timing.** Official overview and glossary: about every 10 minutes in business hours (hourly outside); a 2026 customer said it ran every minute. Check the Dispatch Pro settings article.
9. **Contact Center Pro status.** Its home page carries an Early Access note while the Release Hub labels it Demand AI, Max and Pro.
10. **"Chat Pro" and "ARPU".** Neither appears in the help center or video sources; Chat is a Core product. ARPU is defined here only as a general term.
11. **Industries versus help sections.** Six release industries versus Residential, Commercial, Construction and Roofing sections; the mapping (for example Residential Construction) is not stated.
12. **Voice Agent settings path.** Official: **Settings > Voice Agent Settings**; a 2026 video: Settings, Phones, Voice agent settings. Both may be valid in different telecom setups.
13. **STCP and PSP.** Possibly the same consultant program under different names; not confirmed.
14. **Property Care** has only a home page and release notes in the sources; no video covers it.
15. Items from keynote and early-access videos (Atlas mobile app, Automation Hub, MCP server, Field Pro v2 cutover details) were announcements or previews and may have changed.
