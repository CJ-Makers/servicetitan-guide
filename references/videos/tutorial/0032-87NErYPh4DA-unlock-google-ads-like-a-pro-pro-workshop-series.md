# Unlock Google Ads Like a Pro | Pro Workshop Series 7/26/24

- **Link:** https://www.youtube.com/watch?v=87NErYPh4DA
- **Uploaded:** 2024-11-07 (recorded July 2024) · **Length:** 55:05 · **Views:** 243
- **Category:** Tutorial (Pro Zoom workshop, Marketing Pro) · **Rank:** #32 · **Tier:** P1
- **Speakers (as stated):** Johnny (one of two product managers for Marketing Pro Ads and Optimizer; surname garbled in captions and on screen, the email read out is first initial plus a "w…" surname); Dylan, principal product manager, about five years at ServiceTitan; Lexi (content production manager, Marketing Pro: email templates, direct mail, playbooks); (name omitted) (content). Attendees: a handful of customers.
- **How I watched it:** whole transcript (auto-captions, English) plus 18 frames at cue times, viewed as contact sheets: slide decks, the stick-figure slides, the Optimizer result slide and the demo account's settings screens.
- **Age warning:** recorded in July 2024. Settings paths, the "coming in a week or two" job value prediction and the web-form lead integration have likely changed since.

## Summary

A product-manager walkthrough of **Marketing Pro Ads**: why your marketing reports are wrong by default (campaigns recorded as "Existing Customer," "Schedule Engine" or just "Google"), how **dynamic number insertion (DNI)** plus call tracking fixes attribution, how **Smart Attribution** cleans up manual and follow-up jobs, and how the **Ads Optimizer** sends booked-revenue data back to Google so it bids toward high-value customers. The last 10 minutes are a live setup demo (connect Google Ads, Google Analytics, install the DNI snippet, web-form capture, Schedule Engine switch). Strongest segments: the campaign-hygiene exercise and the explanation of how Optimizer works.

## What to take from it

- **Why your campaign report is "diluted" (6:10 to 12:17):** the marketing scorecard shows "Existing Customer" (a customer type, not a campaign), "Schedule Engine" (a conversion tool, not a campaign; by default every web booking is labeled this, so the true source is lost), "Google Ads" (a platform) and "Google" (too broad: business profile, LSA, organic?). You cannot shift budget on categories like these.
- **Exercise 1 (10:36 to 11:52):** list **every source or channel where a customer could find you** and check you have a **campaign and a tracking number for each** (Yelp page, Google Business Profile, LSA, Facebook page and so on); put the unique number on that page so the call is attributable. Advice holds even without Marketing Pro.
- **Click inflation (13:14 to 15:47):** costs per click keep rising; the speaker's worst seen was **$850 for one AC-repair click**; typical AC clicks about $30 to $40, small markets $10 to $20, competitive markets $50 to $60 (his figures, from his own accounts).
- **Agencies (16:15 to 21:03):** he says about **nine in ten agencies** he has worked with embrace the integration; a minority resist (want to control the story or use their own tool). Trade-specific experience matters (a customer's own lesson: ask for HVAC-in-your-region experience). The data sent back to Google lets a junior pay-per-click person make good decisions without deep trade knowledge. Offers to help with a specific agency by email.
- **Fix for the five-places problem (21:29 to 24:03):** put the call tracking script on the website; the report then shows individual Google Ads campaigns, Google organic, DuckDuckGo organic, Angi referral traffic and so on, with **cost, revenue and ROI per row** (frames show leads, booked jobs, booking rate, ran jobs, sold, cost, revenue by campaign). "Marketing Pro Ads" is really "attribution": it also covers non-ad traffic.
- **Smart Attribution (24:53 to 30:31):**
  - Web visits and calls are **assigned automatically** to the right campaign.
  - **Manual call or job:** when a CSR books from a voicemail callback, the system **looks back seven days** for a form or inbound call from that customer and **overwrites** the manual campaign choice (CSRs usually pick whatever is at the top, like "Existing Customer").
  - **Revenue attribution window:** follow-up jobs within a configured window inherit the first job's campaign; they found follow-up jobs **42%** of the time were created without the right campaign.
  - **Prevent CSR interference:** a toggle blocks CSRs from changing a campaign set by tracking (his example: CSR changed a precise "plumbing city" campaign to just "Google" after the caller said "on Google"). Note the trade-off he admits: sometimes the CSR's note ("saw your yard sign") is the true source.
- **How Optimizer works (30:31 to 40:36):** Google's smart bidding removed advertiser control; Google "does not understand your business" and treats four calls as four equal successes. Example slide: four callers (price shopper, 100 miles away, 30-year-old unit, portable AC buyer) look identical to Google but only one became a $1,200 replacement. **Optimizer sends revenue data back to Google** so it learns which profiles (age, income, homeowner, zip) become big jobs and shows ads to similar searchers, cheaper or not at all to poor-fit ones. Result slide: users show about **2.9x ROAS** and **+27% average order value** versus non-users (his claim; vendor data, not independent).
- **Job value prediction, "coming in a week or two" (41:02 to 43:12):** because jobs take days or weeks to finish, Google gets revenue data late; the new feature predicts job revenue at booking and sends that immediately. Also mentioned: capacity awareness and a web-form integration.
- **Live setup demo (44:10 to 53:57):** Settings, Integrations, Marketing Integrations (needs a Marketing Pro package that includes Ads):
  1. **Connect Google Ads** (log in with Google; you need real access, not just an agency's; each Google campaign gets a matching ServiceTitan campaign).
  2. **Connect Google Analytics** (must be a **GA4** property, not old Universal Analytics).
  3. **Dynamic call tracking:** enter website domain, the permanent phone number to be swapped (must be a number in the account) and zip code; copy the generated **script to your web developer**; test, and the number swaps on page load while still routing to you.
  4. If your agency uses another DNI (such as CallRail) integrations exist, but without DNI web traffic cannot be assigned to a campaign.
  5. **Web form capture** (support must switch it on): contact-form submissions land as **leads** under Follow-Ups, Leads with the right campaign.
  6. **Schedule Engine / Scheduling Pro:** a switch "use Marketing Pro attribution" labels bookings with the real campaign instead of "Schedule Engine."
- **Q&A:** little; no substantive questions were asked.

## Timestamped walkthrough

- **0:05 Intro and team; reactions poll (who knows Ads/Optimizer).**
- **5:45 Slides: why marketing data is dirty; campaign exercise.**
- **12:49 Customer problems (trust, ROI, clicks, agencies, five places).**
- **21:54 Solution: DNI plus integrated data; new campaign report.**
- **24:28 Smart Attribution features.**
- **30:31 Click inflation, Google's control, Optimizer explained.**
- **39:20 Optimizer results; job value prediction.**
- **43:12 Audience votes for a setup demo.**
- **45:01 Live demo: Google Ads, GA4, DNI, forms, Schedule Engine.**
- **53:57 Close and contact email.**

## Numbers (speaker's)

- $850 worst single click seen; typical AC click about $30 to $40 (small market $10 to $20, large up to $50 to $60).
- 42% of follow-up jobs lacked the right campaign; seven-day lookback for manual calls.
- Optimizer users: about 2.9x ROAS, +27% average order value (vendor claim).
- Setup "can be done in 10 minutes" once you have account access (demo ran long because of slow internet).

## Tools and features mentioned

Marketing Pro Ads, Ads Optimizer, Smart Attribution (manual call attribution, revenue attribution windows, prevent CSR interference), dynamic number insertion and call tracking script, marketing scorecards and campaign summary reports, Google Ads, Google Analytics (GA4), Schedule Engine and Scheduling Pro, web-form capture and Follow-Ups leads, job value prediction (upcoming), capacity awareness, CallRail (competitor DNI), Rhino (named by an attendee as an agency partner), Titan Intelligence.

## Action checklist

1. List every place customers can find you; create a ServiceTitan campaign and tracking number for each.
2. Put the DNI script on the website (have your developer do it) and test the number swap.
3. Connect Google Ads and GA4 with accounts you control.
4. Set the revenue attribution window and consider the "prevent CSR changes" toggle.
5. Ask support to enable web-form lead capture; turn on the Schedule Engine attribution switch.
6. Turn on Optimizer if you spend a few thousand a month on ads; review campaign ROI by row.
7. Ask your agency about trade-specific experience and whether they will work with the integration.

## Caveats

- A vendor workshop by the product team; all performance figures (2.9x ROAS, +27% order value, 9 in 10 agencies) are unverified.
- Recorded July 2024; the "coming soon" items and menu paths may be out of date.
- Captions garble names ("Kesler/Kastle," "Rhino," company names) and a few sentences during the demo (slow connection).
- The demo account was half set up, so screens differ from a live account.

## Topic tags

marketing-pro, google-ads, ads-optimizer, attribution, dni, call-tracking, campaign-reporting, smart-attribution, ga4, schedule-engine, agencies, ppc

## Value rating

**4 / 5.** A clear explanation of why attribution fails and exactly how to set it up and clean it; Optimizer claims are vendor-reported and the content is dated (2024).
