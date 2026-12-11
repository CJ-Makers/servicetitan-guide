# Marketing Pro - Ads: Demystifying Attribution in PPC

- **Link:** https://www.youtube.com/watch?v=GG3XvWJOIJQ
- **Uploaded:** 2022-11-21 · **Length:** 58:38 · **Views:** 580
- **Category:** Tutorial / workshop (Marketing Pro Ads beta Q&A: Google Ads integration, DNI, attribution) · **Rank:** #56 · **Tier:** P1
- **Speakers (as stated):** (name omitted) (product manager for ads), "Jacob" and "Johnny" (Marketing Pro Ads product team; Johnny runs the demo), (name omitted), plus beta customers and agency people asking questions
- **How I watched it:** whole transcript (auto-captions, English) plus 18 frames on two contact sheets. Sheet 1 is only webcam tiles on a "Marketing Pro Workshop" background (no content). Sheet 2 shows the DNI demo (a website, a short host-intro video) and the Marketing Overview and ads dashboard, running on sample data.
- **Age warning:** November 2022, recorded during the **Ads beta**. Several things described as "coming" (keyword and search-term tab, ad-extension number sync, projects-based attribution, Facebook Ads integration, renaming the "search" category) may have shipped or changed. Treat the product details as historical; the DNI logic and the best-practice advice still hold.

## Summary

A Q&A-style workshop for beta users of **Marketing Pro Ads**. It explains why ServiceTitan built its own **dynamic number insertion (DNI)** and a **Google Ads integration**: so each Google Ads **campaign** maps one-to-one to a ServiceTitan campaign and each call's **revenue** can be tied back to it, instead of stopping at "a call happened." It covers setup questions (WordPress, call-only ads, GLSA, categories), what DNI is and why a different front-end phone number cannot work, how it compares with CallRail, and a closing tour of the new **Marketing Overview** and ads dashboards (leads, booked, ran, sold, average ticket, expense-to-income ratio). One beta customer reportedly found a campaign spending over $6,000 a month with zero revenue.

## What to take from it

- **The problem being solved (0:05 to 1:20):** ServiceTitan's CRM data and marketing data "did not mesh" with what agencies run in Google Ads. The goal: make data **accurate, reliable and granular**, via an attribution system and a new dashboard in Marketing Pro.
- **How attribution works (1:47 to 2:38):** the Google Ads integration creates a **one-to-one mapping** between Google Ads campaigns and ServiceTitan campaigns. The **Google click ID and campaign ID** are passed to the DNI code snippet on your site, so a call is tied to a specific campaign rather than just "Google."
- **Today it is last-touch only (6:27 to 7:43):** attribution is limited to the **last-touch campaign**. The click ID lets you see more about the user; multi-touch and first-touch are on the roadmap. Meanwhile ad group and keyword performance can be cross-referenced in **Google Analytics**, because ServiceTitan imports lead data back into it.
- **Keywords and search terms (3:56 to 6:02):** CallRail showed the keyword that triggered the call; ServiceTitan's data is at the **ad group** level today (best with single-keyword ad groups), and a **keyword and search-term tab** was coming "as often as Google will allow." Beta users can see most of it through Google Analytics today.
- **Install the snippet (2:38 to 6:02):** it works via **Google Tag Manager or directly in the site header**; there was no known WordPress conflict. One agency person said that with CallRail, putting it in Tag Manager avoided JavaScript errors.
- **Campaign structure advice (8:10 to 9:27):** one campaign with 40-plus ad groups still reports at ad-group level, but best practice is to **split campaigns** (for example install versus repair) because you control **budget at the campaign level**, not ad group, and Google **smart bidding** works better when similar things are grouped. A marketing manager in the audience said agencies that charge heavily for setup are "probably the wrong agency."
- **Call-only ads and call extensions (9:53 to 15:06):**
  - Google must **crawl the website and see the phone number** to approve an extension, but DNI swaps numbers.
  - Two ways to avoid disapproval: connect **Search Console** to your Google Ads and Analytics accounts, or put the static numbers somewhere on the site (**hidden in the meta, or tiny in the footer**). Add them to the campaign mapped in ServiceTitan.
  - **Do not add DNI pool numbers directly into Google ad extensions yourself.** ServiceTitan could not see that yet and it could "mess with your attribution." A **number sync** was planned before general availability. The DNI pool was described as about **25 numbers**.
- **Multi-touch is the sore spot (15:06 to 19:47):** a customer who first calls a campaign number and later calls the main number, or who clicks an ad and then calls the Google Business Profile number the next day, credits the later touch. The team calls multi-touch a goal and says today the best stop-gap is pushing data into **Google Analytics and Google Ads** and using their multi-touch reports. The end state they describe is a customer profile showing the whole marketing journey.
- **GLSA (Google Local Services Ads) (20:06 to 22:23, 27:31 to 29:18):**
  - The call goes straight from Google and **skips DNI**. You can set a **tracking number that GLSA forwards to** and capture campaigns manually; a GLSA-specific page would aggregate them.
  - **Bug:** connecting a GLSA account through the Google Ads OAuth step **wiped campaign names and categories** (renamed to a long string, "uncategorized"). ServiceTitan would unhook it on the back end.
  - **Tracking numbers do not hurt GLSA ranking.** Ranking is driven by reviews, proximity, availability (you must be bookable), and responsiveness; the ServiceTitan booking integration may help the speed measure.
- **Categories (20:38 to 25:21):** ServiceTitan forced a standard category (Google "search" followed Google Analytics naming); it is moving toward **UTM-style source, medium and category** and would probably rename "search" to **PPC**. The new dashboard filters by category, medium or source, so you can see blended Google plus Bing PPC or each alone.
- **Mapping and sync (25:21 to 26:13, 29:18 to 30:16):** new Google Ads campaigns created the next day did not show up (called a bug to be fixed). Once mapped, an **auto-sync** keeps ServiceTitan current with new Google campaigns; a **Facebook Ads** integration beta was coming.
- **Why campaign-level data matters (26:13 to 27:31):** typical ServiceTitan campaigns were generic ("Google PPC") and built for the CSR dropdown. A customer was **spending 90% of the budget on campaigns bringing no revenue** and reallocated it.
- **What DNI is (30:16 to 36:02, demo):**
  - Clicking an ad adds a **Google click ID** to the URL; Google can say the keyword, search term, campaign, ad group, time and device behind it. If everyone saw one number you could not tell whose click ID led to a call.
  - So each visitor sees a **unique number that forwards to the real number**; when it is called, ServiceTitan knows which visit it came from, creates the customer, and sends the conversion to Google.
  - The difference from other DNI vendors: they do not have **booked, lead, or revenue** data; ServiceTitan can follow the call to the **booked job and revenue**.
- **Why ServiceTitan built its own (36:28 to 39:25):**
  - It is **included in Marketing Pro pricing** (previously an overage cost for some customers) and married to the existing marketing and telecom system.
  - **One fewer call hop** than CallRail or Call Tracking Metrics (about a second faster to ring).
  - CallRail-style per-minute line fees (said to run around **five cents a minute**, "hundreds of dollars a month") disappear.
  - Revenue ties automatically; with CallRail you had to listen to recordings and match jobs manually.
- **Can the front number differ from the tracking number? (39:52 to 48:29):** a longtime owner wanted a memorable front-page number with unique numbers behind it. Answer: **no, not possible**; if two people see the same number you cannot tell which one called. Unique numbers are the only offline-to-online link (also true for HomeAdvisor unless it forwards a number). The trade: you lose some phone-number branding and gain **visibility and revenue attribution**; the market is trending toward tracking over memorable numbers.
- **Dashboard tour (49:00 to 54:34, sample data):**
  - Marketing Overview has top metrics: **marketing revenue, total cost, expense-to-income ratio**, then ad metrics (impressions, clicks, sessions, conversions) and the funnel (click rate, conversion rate, website conversion rate, booking rate).
  - A performance table per campaign shows **leads** (calls over 60 seconds, not excused or abandoned), **booked jobs, booking rate, ran jobs, sold jobs, average ticket, expense-to-income ratio and total revenue**, plus a **performance by geography** table (ZIP code, ran jobs, average job value, revenue).
  - The point: agencies previously stopped at cost per lead; now they can say a "great month" for leads was or was not a great month for revenue.
- **Projects and attribution (54:34 to 56:41):** location and job location are tracked; revenue goes back to the initiating campaign even over multiple jobs. If the tech cancels the first job and creates a **brand-new job**, the **attribution chain breaks**. Support for jobs connected **through projects** was being added to the beta.
- **Example result (57:07 to 57:34):** an early beta user had a campaign costing **more than $6,000 a month** that produced few good leads, few booked jobs and **zero revenue**; they reallocated the budget.

## Timestamped walkthrough

- **0:00 Introduction and goals.**
- **1:40 Campaign mapping and setup (WordPress, keywords, ad groups).**
- **7:05 Managing attribution issues (campaign structure, call extensions).**
- **15:10 Customer journey tracking and multi-touch.**
- **20:06 Google Ads and GLSA integration; categories and UTM direction.**
- **25:53 Optimization, mapping bugs, GLSA ranking.**
- **30:16 Understanding DNI (live demo) and why ServiceTitan built its own.**
- **37:00 Business value and branding (CallRail comparison, front-number question).**
- **49:00 Dashboard tour and summary.**

## Numbers (speakers')

- A customer spent **90%** of their budget on campaigns bringing no revenue; one beta campaign cost **over $6,000 a month** with **zero** revenue.
- DNI pool: about **25** numbers; call-tracking line fees: about **5 cents a minute**.
- Lead definition in the report: a call **over 60 seconds**, not excused and not abandoned.
- Sample dashboard figures on screen (demo data, partly cropped): about 390 leads, 330 booked jobs, 179 ran jobs, 88 sold jobs, marketing revenue near $411K; the ads dashboard showed zeros.

## Tools and features mentioned

Marketing Pro and the Ads dashboard, ServiceTitan DNI, Google Ads integration (one-to-one campaign mapping, auto-sync), Google click ID, Google Analytics, Google Tag Manager, Search Console, call-only ads and call extensions, GLSA (Local Services Ads), HomeAdvisor, CallRail, Call Tracking Metrics, UTM source and medium, Marketing Overview, performance by geography, ServiceTitan Projects, Facebook Ads integration (beta soon), WordPress.

## Action checklist

1. Install the DNI snippet via Tag Manager or the site header; test on your CMS.
2. Map every Google Ads campaign to a ServiceTitan campaign through the integration (and rely on auto-sync for new ones).
3. Split campaigns by job type (install versus repair) so budget and smart bidding can be controlled separately.
4. Keep static ad-extension and call-only numbers somewhere on the site; connect Search Console to Ads and Analytics; do not paste DNI pool numbers into Google yourself.
5. Do not connect a GLSA account through the Google Ads integration; give GLSA a dedicated forwarding tracking number.
6. Use categories, medium and source consistently for blended PPC reporting.
7. Review revenue and expense-to-income ratio per campaign, not just cost per lead, and move budget away from campaigns with no revenue.
8. When a job is cancelled and recreated, check how it connects back to the first job so attribution is not broken.

## Caveats

- A beta-era Q&A (November 2022); roadmap items and bugs described have likely changed. Verify current behavior in the product.
- The dashboard demo used sample or zero data on purpose ("use your imagination"); the figures above are not performance benchmarks.
- Frame sheet 1 contained only webcams; screen content was limited to sheet 2.
- Names are caption-spelled ("Sarah gerardo", "(name omitted)", "Johnny", "Jacob"); the on-screen caption supports "(name omitted)."
- Vendor-side claims about CallRail cost and speed are the speakers' own.

## Topic tags

marketing-pro, ads, google-ads, ppc, attribution, dni, call-tracking, click-id, glsa, local-services-ads, call-extensions, utm, categories, multi-touch, campaign-mapping, dashboard, expense-to-income-ratio, callrail, projects, beta-2022

## Value rating

**3 / 5.** A clear explanation of why DNI and campaign-level attribution matter and good Google Ads structure advice; much of the Q&A is beta-specific and dated, so rank #56 was somewhat generous.
