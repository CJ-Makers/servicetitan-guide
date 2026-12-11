# Measure Your Marketing with ServiceTitan: Integrating DNI, Google Analytics, and AdWords

- **Link:** https://www.youtube.com/watch?v=fkteNMEKzc8
- **Uploaded:** 2023-02-22 · **Length:** 58:19 · **Views:** 1,582
- **Category:** Tutorials (live customer workshop with Q&A, marketing analytics) · **Rank:** #33 · **Tier:** P1
- **Speakers (as stated):** a ServiceTitan marketing-analytics specialist who came from a digital agency serving the trades and helped design the Marketing Pro ads product, plus a ServiceTitan moderator and customer attendees asking questions (names omitted). The product link in the description is omitted.
- **How I watched it:** the video has no captions, so I **transcribed the audio locally with WhisperX** (small model) and read the whole transcript (about 9,000 words). It is a Zoom-style recording with live screen-sharing; the screens were **not checked**, so the steps follow the presenter's narration.
- **Age warning:** February 2023. Only Universal Analytics was supported (Google Analytics 4 was still being built), and some features were "coming soon."
- **Caption quality:** speech-to-text, mostly clean; a few words are garbled ("texts" for "techs", "Surface Titan"), and a few names of campaigns and tools are approximate.

## Summary

A workshop on how to **see which Google Ads campaigns actually produce revenue** by connecting Google Ads, Google Analytics and **dynamic number insertion (DNI, i.e. website call tracking)** to ServiceTitan, and how to read the resulting ads-measurement dashboard.

**The problem it solves (4:20 to 11:11)**
- Contractors spend heavily on Google Ads and often have **no idea whether it works.** At the last Pantheon, when the presenter asked a room of **200 to 300** people who could say **the ROI of their pay-per-click campaigns,** only **five or six** raised a hand (**about 2 to 3%**).
- The old setup sends all ad calls to **one tracking number tied to one campaign called "PPC,"** so the campaign summary report shows a **single lump sum.** The analogy: **sending ten technicians out with no idea who did which job, and getting back one bag of money.** You can't coach the weak ones or reward the stars.
- Real accounts have **hundreds of keywords and several campaigns** (HVAC vs plumbing, one city vs another), and you can't tell which ones book revenue-producing jobs.
- **Ads measurement is included with Marketing Pro at no extra cost** (it may need configuring).

**The dashboard (11:40 to 18:02)**
- The **ads tab** shows **revenue from ads, cost, and the ratio between them.** Example: **$56,000 revenue for $12,000 spend** (spend about 21% of revenue). **Rule of thumb: about 20% is a good return in a competitive market;** **100% or more means you are losing money** (spend is as large as the revenue).
- If you are building a customer base, you may accept a **higher ratio (the presenter would live with 50%) if the customers are new,** because you can remarket and sell memberships later. The dashboard and campaign summary report show **new vs returning customers.**
- It also shows **PPC metrics** (impressions, clicks, click-through rate, cost, cost per conversion) next to **business metrics** (leads, booked jobs, ran jobs, sold jobs, average and total revenue), a **trend chart,** and a **performance table broken out campaign by campaign.**

**Reading it like a PPC manager (23:26 to 29:15)**
- An agency normally picks winners by **cost per conversion** (example **$166**; a target of **$200** was mentioned). With revenue next to it, a campaign with a good cost per conversion may bring **little revenue,** and a pricier one may be your best.
- **Conversions vs leads.** In one campaign there were **21 to 22 conversions but only five leads** (a ServiceTitan lead is **a call longer than 60 seconds that was not excused or abandoned**). Drill into the campaign and **listen to the calls.** Causes the presenter has seen: **the business unit is booked out three weeks** so callers won't wait, and **keywords that trigger competitor searches by accident** (a keyword like "HVAC" matching a competitor with HVAC in its name). Clicks can cost **$20 to $50,** so paying for callers who dialed the wrong company is expensive. Fix by **excluding those search terms.**
- A **call reason report** (shown as a prototype) summarizes why calls were dismissed, **so make sure CSRs record call reasons.**
- Other reasons for a conversion/lead gap: **marketing message doesn't match what the office offers** when answering.

**Setup (39:17 to 52:33)**
A three-step process; all three are needed:
1. **Google Ads.** Go to **Marketing, then Integrations** (or Settings, Integrations, Marketing Integrations), add the account (you need **edit access;** read-only won't work). Every campaign in the account is **automatically created in ServiceTitan** under Settings, Operations, Campaigns, including local service ads campaigns (which get an odd name).
2. **Google Analytics.** Pick the account, property and view. This **sends lead and phone-call conversions back into Google Ads and Analytics,** not just into ServiceTitan. **Only Universal Analytics works for now; GA4 support was being built** (and Google was expected to delay its cutoff).
3. **Dynamic call tracking (DNI).** Enter the **website domain exactly as it appears** (with or without "www"), and the **real phone number on the site,** then **add the code to the header of the website** (send it to whoever manages your site). The system **swaps the number a visitor sees for a unique tracking number from a pool,** tied to that visitor's session and **Google click ID,** so each call can be traced to a click. You need **25 numbers** in the pool (the safe number even for large shops or e-blasts); local numbers are usually used rather than toll-free. Run the **test page** after the code is live.
- **Test gotchas.** The test may show **"fail" even when swapping works** (some sites block the test code). **Remove CallRail, CallTrackingMetrics or any other call-swapping tool first;** otherwise the two fight and you get half the data in each.
- **Verify** on **Marketing, Attributed Calls,** which lists every call that came through a tracking number. Test numbers can be forwarded to your main line, including through a phone system like Dialpad (import the numbers as usual).

**Q&A highlights**
- **No revenue showing?** Usually the **DNI step was not configured** (the tool will make this clearer).
- **Booked installs and recalls counted as "manual leads"** (an attendee's problem): no clean fix yet; **lead-management work is underway,** and custom reports or projects may help.
- **Not an automated ad manager.** You **can't add or remove keywords** yet; a future **Optimizer** feature would recommend actions (for example pausing a keyword with spend and no revenue). It is meant to work **with agencies,** who should be able to see your ServiceTitan data (**no paid seat needed**); an agency you don't trust with that is a relationship problem.
- **ROI of Marketing Pro itself:** treat it like **a marketing employee/overhead,** and optionally split its cost across email and direct mail (for example 50/50). Direct mail is easy to cost per piece (about **65 cents** was mentioned).
- **Can I keep CallRail?** Not recommended (it charges per minute and per number; this is included in Marketing Pro), but an **API connection** lets an agency keep its tool and send data in.
- **Web forms and chat** are not tracked natively, but **can be sent in through the API** with campaign information (also from Schedule Engine).
- **Reputation reporting:** an **export button** is the first feature designed and is coming.

## What to take from it

- **Measure ad revenue by campaign, not as one "PPC" lump (7:44 to 11:11).** Without DNI, ServiceTitan cannot tie revenue to a campaign.
- **Judge ads on revenue and lead quality, not cost per conversion alone (23:26 to 29:15).** Compare conversions with real leads.
- **Targets (14:35):** around **20%** ad cost to revenue is healthy; **100%** means you are losing money; accept a higher ratio only for new-customer acquisition.
- **Set up all three integrations and the 25-number pool (39:17 to 50:37),** and remove any other call-swapping tool.
- **Give your agency access to ServiceTitan (31:44)** so both sides see revenue per campaign.
- **Make CSRs record call reasons (34:37)** so problem campaigns can be diagnosed quickly.

## Timestamped walkthrough

- **0:01 Introductions** · **1:52 Format and polls** · **4:20 Why the ads product was built** · **6:15 How it works (DNI, call tracking poll)** · **7:44 The "single PPC campaign" problem and the technician analogy** · **10:41 Included with Marketing Pro** · **11:40 Dashboard tour** · **12:39 ROI poll and example** · **14:35 What is a good ratio** · **15:35 New vs returning customers** · **16:04 PPC metrics and performance table** · **18:02 Q&A: no revenue showing; manual leads** · **23:26 Case study: reading campaigns** · **26:19 Conversions vs leads; listening to calls; competitor-keyword leak** · **29:46 Q&A: managing campaigns; Optimizer; agencies** · **34:09 Call reason report** · **36:08 Costing email and direct mail** · **39:17 Setup walkthrough: Google Ads** · **42:14 Google Analytics (UA vs GA4)** · **44:38 Dynamic call tracking: code and number pool** · **50:37 Testing and pitfalls** · **52:33 Attributed Calls page** · **53:23 Q&A: keep your DNI vendor; forms and chat; reputation export** · **57:37 Close**

## Numbers (speaker's)

- **2 to 3%** of Pantheon attendees knew their PPC ROI (5 or 6 of 200 to 300).
- Example dashboard: **$56,000** revenue, **$12,000** spend; **~20%** healthy, **100%+** losing; **50%** acceptable for new customers.
- Example: cost per conversion **$166**; target **$200**; clicks **$20 to $50**; **21 to 22** conversions but **5** leads; a lead is a call over **60 seconds.**
- DNI pool: **25** numbers. Direct mail example: about **65 cents** a piece.

## Tools and features mentioned

ServiceTitan **Marketing Pro, ads measurement dashboard, campaign summary report, Attributed Calls, call reason report, marketing integrations, Optimizer (coming), Schedule Engine;** Google Ads, Google Analytics (Universal; GA4 coming), CallRail, CallTrackingMetrics, Dialpad, Podium, Constant Contact.

## Action checklist

1. **Confirm you have Marketing Pro** (ads measurement is included).
2. **Complete all three integrations:** Google Ads (edit access), Google Analytics, DNI with 25 numbers; add the code to your site header.
3. **Remove other call-tracking scripts** before testing; check Attributed Calls.
4. **Review the performance table monthly:** compare cost, revenue, conversions and leads per campaign.
5. **Listen to calls** for any campaign with many conversions but few leads; fix hold times, messaging and competitor-name keywords.
6. **Train CSRs to log call reasons.**
7. **Give your agency read access to ServiceTitan.**

## Caveats

- 2023 content: only Universal Analytics was supported; Optimizer, GA4, Facebook and Bing integrations and the reputation export were "coming." Screens were not checked. Transcribed with WhisperX, so some names and terms may be misheard. Speaker and attendee personal details are omitted.

## Topic tags

servicetitan, marketing-pro, ads-measurement, dni, call-tracking, google-ads, google-analytics, ppc, roi, campaigns, attribution, workshop, 2023

## Value rating

**4 / 5.** A complete, actionable marketing-measurement how-to with real benchmarks and setup steps, held back by its 2023-era product details.
