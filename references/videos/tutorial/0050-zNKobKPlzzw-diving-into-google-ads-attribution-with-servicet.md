# Diving into Google Ads Attribution with ServiceTitan

- **Link:** https://www.youtube.com/watch?v=zNKobKPlzzw
- **Uploaded:** 2022-11-13 (webinar follow-up Q&A) · **Length:** 58:01 · **Views:** 1,078
- **Category:** Tutorial (Marketing Pro ads measurement, DNI and Ads Optimizer beta) · **Rank:** #50 · **Tier:** P1
- **Speakers (as stated):** ServiceTitan marketing and product staff (named in captions as Dylan, Johnny, Sarah and Daniel; roles not stated clearly; one says he spent eight years at a marketing agency before ServiceTitan) plus attendees including agency-connected contractors
- **How I watched it:** whole transcript (auto-captions, English) plus 18 frames on two contact sheets: the Ads dashboard (performance tiles, campaign table, ad group table, calls generated), the Google Ads integration settings page, the Optimizer page, the add-campaign form with Source and Medium, and the Marketing Data Cleanup mapping screen. Much of the video is the speaker grid with no screen share.
- **Age warning:** recorded mid-2022 (uploaded November 2022). Ads Optimizer was in beta; ServiceTitan has since added more ad products (for example Meta Ads and multi-touch attribution per later keynotes), so screens and some limits (no keyword-level drilldown, LSA renaming) may have changed.

## Summary

How Marketing Pro **ties Google Ads spend to booked jobs and revenue**, so you can see **ROI by campaign** instead of one "PPC" bucket. Key mechanics: ServiceTitan's own **dynamic number insertion (DNI)** call tracking replaces CallRail-style tools, the Google Ads account connects by OAuth and its campaigns are mirrored in ServiceTitan, and **Optimizer** feeds revenue back to Google so smart bidding optimizes for **value** instead of phone calls. The Q&A covers agency buy-in, multiple DNI numbers, call extensions, uploading your customer list to Google, UTM parameters, source and medium categories, and the Marketing Data Cleanup tool.

## What to take from it

- **Who gets it (1:28 to 2:19):** included with **Marketing Pro full suite** (not the email-only package); no extra cost; talk to your CSM to be set up.
- **Why a different DNI (2:45 to 4:53):** classic call-tracking tools (CallRail, Call Tracking Metrics, others) end at the phone call and send that conversion to Google or Analytics; they cannot see whether the call became a booked job or revenue. ServiceTitan can follow the customer's whole journey. Recommendation: **switch to ServiceTitan's DNI and cancel the old one**; if an agency depends on theirs, a third-party DNI can be integrated, with less benefit.
- **Dashboard (5:18 to 12:09, frames):** top row shows **revenue from ads, spend and ROI ratio**; then impressions, clicks, CTR; then ServiceTitan data: **leads** (a lead is a phone call of **at least 60 seconds that the CSR has not dismissed**), cost per lead, **booked jobs**, booking rate, cost per booked job, jobs sold, estimates sold, revenue. A campaign table breaks it out per campaign; ServiceTitan auto-creates a matching campaign for every Google Ads campaign (same names).
- **How to use it (9:08 to 11:43):** where **impression share is low and ROI is good**, raise budget; when you are booked out, scale down the **least profitable campaigns first** rather than shutting ads off; find **wasted spend** (their example: nearly $1,000 spent, negative revenue). Claim: **20% to 50%** of spend in an account is wasted ("usually closer to 50"), and **50% to 80%** could be better allocated.
- **War story (12:35 to 14:40):** a campaign showed a **$60 cost per conversion** in Google that looked great; the search terms were competitor names, the calls were unbooked, and listening to them showed people had **called the wrong business**. Fix: add the competitor as a **negative keyword**. Google's smart bidding would have kept favoring those terms because it cannot see past the conversion.
- **Limits (15:39 to 17:22):** drilldown stops at **ad group** (no keyword level yet); jobs from **call extensions** (call button on the ad) are tracked at the **campaign** level and so do not appear in ad group rows, though they do show in campaign totals and the calls table.
- **Multiple numbers on a site (17:22 to 18:18):** supported now; add a number per site number under the same tracking code, but each needs **its own pool of numbers** (two numbers means two pools of 25).
- **Connecting Google (18:18 to 21:47):** Settings, Integrations, Marketing Integrations, Google Ads, add account, **OAuth** login; all campaigns then appear mapped. Work with your agency (or have them connect). Video guides exist. Pitch: "trade-sparency": both you and the agency see the data (example: a one-call-per-customer view hid second and third calls).
- **LSA accounts (22:13 to 23:05):** Google's API change started pulling **Local Services Ads** accounts in through the MCC; ServiceTitan could not yet rename them and was working on it.
- **Optimizer (23:30 to 31:00, frames):** sends **revenue** to Google Ads and Analytics, and helps you switch the **bid strategy** from manual CPC and "maximize conversions"/target CPA to **maximize conversion value** or **target ROAS**. The **Optimize bid strategy** button runs an **experiment**: a portion of traffic uses the new strategy while the rest keeps the old; ServiceTitan checks daily and switches automatically if the revenue-focused strategy clearly wins (maximize conversion value first, then target ROAS if needed; otherwise nothing changes). In their tests it matched or beat the original and they had not seen it hurt. In **beta for about a year** at the time (request to join).
- **Call extensions from inside ServiceTitan (28:44 to 29:40):** add a number on the Optimizer page and it creates the call extension in Google Ads for you.
- **History is backfilled (30:06 to 31:53):** DNI conversions collected before turning Optimizer on are stored and can be sent back to Google, so experiments can start sooner.
- **Agencies (31:53 to 39:46):** agencies often use CallRail numbers that forward into a ServiceTitan "Google PPC" campaign number; better to let ServiceTitan override those extension numbers (it removes theirs and adds its own). Expect initial hesitation ("we can't use our call tracking anymore"); the benefit is ROI visibility and revenue in Google. There is a **ServiceTitan Ads Measurement Agency Guide**, and a **Marketing Certified Provider** program for agencies was being built. Agencies are invited to the webinars and the Marketing Pro Facebook group and community.
- **What Optimizer sends (39:46 to 43:38):** **revenue** only (not booked or ran jobs), plus your **customer list** (matched by Google) so smart bidding can profile your ideal customer; usable as a **lookalike/similar audience** for display or YouTube, or as a **negative audience** on branded search to avoid paying for existing customers.
- **Advice on PPC (43:38 to 45:35):** you are probably wasting money, so keep identifying and reallocating it; be an expert or hire one; do not be casual.
- **UTMs, source and medium (45:35 to 50:28, frames):** set UTM links properly; ServiceTitan now has **Source** and **Medium** fields on campaigns that map to GA conventions (for example Facebook and CPC; pick from a fixed list or "other"), so a UTM-tagged landing URL lets DNI assign the visit to the right campaign automatically. A **URL builder** (clone the shared sheet) generates the links for Facebook ads, direct mail, etc.
- **Marketing Data Cleanup (50:28 to 54:14, frames):** assign a source and medium to historic categories and campaigns; it cannot "unbucket" old data where everything sat in one "PPC" or "Google" campaign, but you can then report by source and medium.
- **Close the coverage gaps (54:14 to 55:59):** also capture **web forms and bookings** (web scheduler, Schedule Engine, other) via **POST calls/API**, or 20% of leads may be bucketed into one campaign and skew numbers. Attribution will get harder (privacy), so build the capability now.
- **Wrap-up (55:59 to 58:01):** an agency webinar and a smart-bidding session were planned; the recording would go out by email and to the Facebook group and community.

## Timestamped walkthrough

- **0:02 Problem: spend with no clear return.**
- **1:28 Availability and DNI explanation.**
- **5:18 Dashboard walkthrough (revenue, leads, ROI by campaign).**
- **12:35 The competitor-keyword story.**
- **15:08 Q&A: drilldown limits, multiple DNI numbers, connecting Google.**
- **23:30 Ads Optimizer: bid strategy experiments.**
- **31:53 Agencies and call tracking tools.**
- **39:46 What data Optimizer sends; audiences.**
- **45:35 UTMs, source and medium, URL builder.**
- **50:28 Marketing Data Cleanup tool.**
- **54:14 Capturing web bookings and forms.**

## Numbers (speakers')

- A lead is a call of at least 60 seconds, not dismissed by a CSR.
- 20% to 50% of ad spend wasted; 50% to 80% could be better allocated (speaker's experience).
- Example of $60 cost per conversion that turned out to be wrong-number calls; nearly $1,000 spent with negative revenue in a campaign.
- Two DNI numbers need two pools of 25 numbers each.
- Optimizer beta had been running about a year; matched or improved performance in their tests.

## Tools and features mentioned

Marketing Pro full suite, dynamic number insertion (DNI) and number pools, Google Ads integration via OAuth, campaign mapping, Ads dashboard (campaign table, ad group table, calls generated), Ads Optimizer (bid strategy experiments, call extensions, revenue import, customer list upload), Google Local Services Ads, Google Analytics, UTM parameters, source and medium, URL builder, Marketing Data Cleanup, POST calls/API attribution, CallRail and Call Tracking Metrics (competitors), Marketing Certified Provider program, Ads Measurement Agency Guide, Marketing Pro Facebook group and community.

## Action checklist

1. Make sure you are on Marketing Pro full suite; ask your CSM to enable ads measurement.
2. Move call tracking to ServiceTitan DNI (or integrate your current tool) and install the tracking code with your agency.
3. Connect Google Ads through Settings, Integrations, Marketing Integrations.
4. Review campaign ROI, impression share and wasted spend weekly; shift budget to winners.
5. Check search terms against calls for wrong-business or competitor traffic; add negative keywords.
6. Join the Optimizer beta (or its current equivalent) to test value-based bidding.
7. Use UTM links, source/medium and the cleanup tool; attribute web bookings and forms too.
8. Give your agency the guide and the recording and loop them in.

## Caveats

- Recorded in 2022; Optimizer was a beta feature and the product has changed since. Treat feature limits (no keyword drilldown, LSA naming) as dated.
- Percent-wasted-spend claims come from the speaker's account reviews, not a study.
- Names and roles are caption-garbled; a lot of the video is Q&A with the speaker grid on screen.
- The URL builder and Facebook posts referenced in the chat were not visible.

## Topic tags

google-ads, attribution, dni, call-tracking, marketing-pro, ads-optimizer, roas, smart-bidding, lsa, utm, source-medium, data-cleanup, agencies, wasted-spend, negative-keywords, ppc

## Value rating

**3 / 5.** A thorough, honest tour of Google Ads attribution and the reasoning behind DNI plus revenue feedback; screens and limits are from 2022 and later videos in this channel likely supersede parts.
