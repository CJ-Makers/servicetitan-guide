# Connect Your PPC Ads To ServiceTitan?? Introducing: Marketing Pro Ads

- **Link:** https://www.youtube.com/watch?v=v3S7Mbk4OiY
- **Uploaded:** 2022-06-06 · **Length:** 10:50 · **Views:** 5,240
- **Category:** Tutorial / product intro (Marketing Pro Ads: Google Ads integration and dynamic call tracking) · **Rank:** #400 · **Tier:** P2
- **Speakers (as stated):** **(name omitted),** "the Blue Collar Nerd", ServiceTitan.
- **How I watched it:** full transcript only (triage said MIXED). **No frames were extracted;** setup steps follow the narrator's narration, so button positions and dashboard visuals are not described.
- **Age warning:** **June 2022,** the **first phase** of Marketing Pro Ads. **Ads Optimizer was in closed beta** then. The Google Analytics "views" step refers to **Universal Analytics,** which Google retired in 2023 (now GA4); menus and features have likely changed. Treat as a concept guide.
- **Caption quality:** machine-generated, clean.

## Summary

Introduces **Marketing Pro Ads,** which **connects a contractor's Google Ads account directly to ServiceTitan.** It fixes two PPC tracking problems: you can now see **each PPC campaign separately** (not one "PPC bucket") with funnel metrics through to jobs and revenue, and **ad cost is pulled automatically** from Google Ads so **ROI stays accurate.** Attribution depends on **dynamic number insertion (DNI)** (dynamic call tracking). The video covers setup, the new **ads dashboard** and a preview of **Ads Optimizer,** which feeds revenue back to Google Ads for smarter bidding.

## What to take from it

- **Two problems solved (0:01 to 1:19).** **(1)** You get **per-campaign** performance in ServiceTitan: **impressions, clicks, leads, cost per lead, booked jobs, ran jobs, cost per ran job, sold jobs** and more. **(2)** Marketing cost for PPC is **always current:** normally ServiceTitan needs a **monthly cost** to calculate ROI, which is hard with variable PPC budgets; now the data **comes straight from Google Ads.** Attribution to the exact campaign uses **dynamic number insertion.**
- **Setup, three integrations (1:19 to 3:03).** **Settings, Integrations, Marketing Integrations.** You **must set up all three:** **Google Ads, Google Analytics and Dynamic Call Tracking.**
  1. **Google Ads:** authenticate your account; **all PPC campaigns import** and **matching ServiceTitan campaigns are created** (one-to-one). **New Google Ads campaigns sync automatically afterward.**
  2. **Google Analytics:** authenticate, **link the properties,** and pick the **view** to receive data. It is **two-way:** ServiceTitan pushes **revenue by PPC campaign** into Analytics. With multiple views, choose the one you use most or ask your ad agency.
  3. **Dynamic call tracking** (next bullet).
- **How DNI works (3:03 to 4:43).** All campaigns land on a website with **one phone number,** so you can't tell which campaign produced a call. DNI **swaps in a tracking number just for that visitor** for the length of their session; ServiceTitan and Google Ads **watch that number for a call,** and when the visitor leaves, **the number returns to the pool.** Two visitors from two different ads see **two different numbers.**
- **DNI setup (4:43 to 5:59).** Under **dynamic call tracking, "add new":** enter your **website domain exactly as it appears** (copy and paste from your homepage; **"www" matters**), enter the **phone number shown on your site** (the one to be replaced), then place the **JavaScript snippet** on the site (**best done by a professional;** give it to your web agency; a guide exists for DIY). Add a **pool of 25 tracking numbers** (**25 toll-free numbers can be added in bulk;** **local numbers one at a time**), then **run the test.**
- **The ads dashboard (5:59 to 8:09).** Top: **marketing revenue, marketing cost** and **expense-to-income ratio** (spend divided by income: **over 100 means you're losing money**). Then **funnel metrics** (impressions, clicks, web sessions), **ads performance** (leads, jobs, cost per lead, cost per ran job), a **performance-over-time chart** and a **table by campaign and ad group.**
- **Finding wasted spend (6:51 to 7:43).** Look for **expense-to-income over 100:** pause or reallocate. If a campaign has **many clicks or leads but few booked jobs,** **listen to the calls:** it may signal **CSR training needs,** or customers **outside your service area** or asking for **services you don't offer.**
- **Geography and lead quality (7:43 to 8:09).** **Performance by zip code;** **lead-quality metrics:** how many inbound calls are **opportunities,** **call reasons** for unbooked jobs, **average job value,** and **new vs existing customers.** **Filters** let you view a single campaign.
- **Ads Optimizer preview (8:09 to 10:16).** **Closed beta at the time.** It **sends revenue data back to Google Ads,** unlocking **revenue-based bidding;** by default, Google's smart bidding can only **maximize calls** because it cannot tell a valuable call from a worthless one. An **"optimize bid strategy"** switch **runs a tournament of bid strategies** to pick the best. **Warning: talk to your ad agency before flipping it,** because it changes bidding. He frames this as step one of more automation to come.

## Timestamped walkthrough

- **0:01 What Marketing Pro Ads solves** · **1:19 Settings and the three integrations** · **1:46 Google Ads (campaign mapping)** · **2:11 Google Analytics (view)** · **3:03 Dynamic call tracking (how it works)** · **4:43 DNI setup steps** · **5:59 Ads dashboard** · **6:51 Finding wasted spend** · **7:43 Geography and lead quality** · **8:09 Ads Optimizer (closed beta)**

## Numbers (speaker's)

- **25** tracking numbers in the pool (toll-free in bulk); expense-to-income **over 100** means a loss; no performance results are given.

## Tools and features mentioned

**ServiceTitan Marketing Pro Ads,** **Google Ads,** **Google Analytics,** **Dynamic Call Tracking (DNI),** **ads dashboard** (revenue, cost, expense-to-income, funnel, campaign and ad-group table, zip-code view, lead quality), **Ads Optimizer** (closed beta), JavaScript snippet, web or ad agency.

## Action checklist

1. **Connect Google Ads, Google Analytics and Dynamic Call Tracking** (all three).
2. **Copy the website domain exactly** (with or without "www").
3. **Have your web agency install the snippet** and run the test.
4. **Review expense-to-income by campaign and ad group;** stop what's over 100.
5. **Listen to calls from high-click, low-booking campaigns;** fix CSR, targeting or service-area issues.
6. **Talk to your ad agency** before enabling the optimizer's bid-strategy switch.

## Caveats

- **2022 first-phase product;** Analytics steps are for the retired Universal Analytics; Ads Optimizer was unreleased. Transcript-only, so dashboard visuals aren't described.

## Topic tags

tutorial, marketing-pro, ppc, google-ads, dynamic-call-tracking, dni, attribution, roi, ads-optimizer, 2022

## Value rating

**3 / 5.** A clear explanation of why PPC attribution needs DNI and how to read the ads dashboard for waste; dated (2022 beta features and Universal Analytics).
