# Emergency Outage Plan | DO THIS NOW

- **Link:** https://www.youtube.com/watch?v=Q9T770vsguA
- **Uploaded:** 2022-02-10 · **Length:** 19:04 · **Views:** 2,544
- **Category:** Tutorial (outage preparedness: power, internet, phones, and ServiceTitan itself) · **Rank:** #310 · **Tier:** P2
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd", a ServiceTitan product educator. Chapters from the uploader.
- **How I watched it:** full transcript only (triage said SPEECH-LED, so nothing was lost). The final report walkthrough is on screen, but the speaker narrates every setting aloud.
- **Age warning:** February 2022. The Phones Pro emergency toggle was "not out yet" when recorded; the last section was re-recorded about four months later and adds new report columns. Check what exists in your account today.
- **Caption quality:** machine-generated and clean.

## Summary

A practical **"what if everything goes down"** playbook in four layers, **power, internet, phones, and ServiceTitan itself.** The first three are low-cost fixes (a UPS, a hotspot, emergency fallback numbers). The last and most important is **scheduling a daily "emergency outage dispatch report"** that emails you the day's scheduled appointments, so you can keep sending technicians to jobs even if ServiceTitan is unreachable. The speaker's biggest point: **drill the plan at least quarterly,** because setups rot.

## What to take from it

- **Power outages (0:57 to 3:20).**
  - Best protection is a **properly sized backup generator,** but it is an investment.
  - Cheaper stopgap: put **mission-critical devices on a UPS** (surge protector plus battery). Size it to the wattage you plug in. Computers usually need their **own UPS,** and networking gear (router, modem) a separate one.
  - A UPS only **buys time:** small ones give a few minutes (enough to save and shut down), larger ones up to a few hours. A decent one is **around $150.**
  - **Stretch it** with battery-powered devices (laptops, tablets) and a battery-powered hotspot, which can get you a full day or more.
- **Internet outages (3:20 to 4:50).**
  - Minimum: confirm your **mobile plan allows hotspot.** Phones typically connect **only 3 to 5 devices,** depend on signal, and are often throttled.
  - Step up: a **dedicated mobile hotspot** (he shows a Netgear Nighthawk as an example, not an endorsement), which can connect about **20 devices,** has better reception and throughput, and needs its own data plan.
- **Phone outages (4:50 to 12:24).**
  - **Some outages can't be planned around.** He describes a recent upstream carrier-network attack that took down numbers originating there, even landlines. Still have a plan ("wear your seatbelt anyway").
  - **Emergency fallback (non-Phones Pro).** In ServiceTitan settings under phones, add **up to 10 fallback numbers,** set the ring duration and a company voicemail, and flip a **toggle** to switch emergency mode on or off.
    - **Have the people whose cell phones are listed disable their personal voicemail** while it's on. ServiceTitan can't tell a person from a voicemail, so a call that rolls to personal voicemail counts as "answered."
    - It **rings all numbers at the same time** (as of recording), so two CSRs can pick up at once and only one connects. Warn your team.
    - There's a knowledge base article and FAQ for it (linked in the video description).
  - **Phones Pro:** use the **failover numbers in the call flow** (the dial settings that decide where calls go when no agents are available). A simple toggle for Phones Pro was planned but not released at recording.
  - **Drill it.** Put a test on the calendar **at least quarterly, monthly if possible.** For the toggle, flip it and confirm the right phones ring (not a deactivated phone of someone who left years ago). For Phones Pro, take all agents off duty and check calls reach the failover.
  - **Customer communication if calls truly can't connect:**
    - With **Marketing Pro,** you can send an email blast immediately; keep a **template and a full-customer audience** ready, then edit it for the situation.
    - Brief your **website chat** staff and have your web person keep a **banner graphic** ready with alternative contact methods.
    - Use a non-phone channel such as **Slack or Teams** to reach field staff.
    - **Assign someone to watch abandoned calls** (unanswered call bubbles) and call back or log them in a spreadsheet (though in a deep upstream outage those calls may not even register).
- **ServiceTitan outages (12:24 to 18:13).**
  - He calls ServiceTitan's uptime "industry leading and improving," but says outages happen and you must plan for them anyway.
  - **Best prep: a scheduled report of upcoming jobs** so you still know where to send technicians if the dispatch board is down.
  - **The fix he discovered (re-recorded segment, 13:42 to 16:42):** the old "next appointment" columns count an appointment as "next" only if its **start time hasn't passed.** An appointment at 2:00 p.m. where the technician hasn't dispatched by 2:01 would **drop off** a report that runs at 2:01. After a meeting with the reporting team, the **jobs data set now has "upcoming appointment" columns** (start date, start time, technicians, confirmed) that look at the next appointment **that hasn't been run yet.** The old columns remain.
  - **The "Emergency Outage Dispatch Report"** is already in every account. If you already schedule an upcoming-jobs report, he recommends **replacing it** with this one.
  - **How to schedule it (17:07):** click schedule, choose **flexible report,** set filter by to **jobs with appointment date** and the date range to **today.** Run it **at least daily, no more often than hourly.** It's pre-filtered to **status contains "scheduled"** (so cancelled, paused and on-hold jobs are excluded), which you can tweak. **Set an email filter** to file these report emails in a folder so they don't clutter your inbox.

## Timestamped walkthrough

- **0:02 Intro and the "watch to the end" note** · **0:57 Power outages (generator, UPS, laptops)** · **3:20 Internet outages (phone hotspot vs dedicated hotspot)** · **4:50 Phone outages** · **6:27 Emergency fallback numbers and voicemail warning** · **8:10 Simultaneous ring** · **8:35 Phones Pro failover** · **9:27 Drill it quarterly** · **10:19 Customer communication when phones are down** · **12:24 ServiceTitan outages** · **13:16 Upcoming jobs report and the re-recorded fix** · **16:42 The Emergency Outage Dispatch Report and how to schedule it** · **18:13 Closing ask**

## Numbers (speaker's)

- UPS about **$150;** small UPS gives **a few minutes,** large up to **a few hours;** phone hotspot **3 to 5 devices** vs dedicated hotspot about **20;** emergency fallback **up to 10 numbers;** drill **quarterly (monthly better);** report runs **at least daily, at most hourly.**

## Tools and features mentioned

UPS, generator, mobile hotspots (Netgear Nighthawk as an example), ServiceTitan **emergency fallback** (settings, phones), **Phones Pro** call flow and failover numbers, **Marketing Pro** immediate email, website chat, Slack or Teams, abandoned call list, **flexible reports** with the **jobs data set** and **upcoming appointment columns,** the pre-built **Emergency Outage Dispatch Report.**

## Action checklist

1. **Put routers, modems and key computers on UPS units** sized to their wattage.
2. **Confirm hotspot is on your phone plans;** consider a dedicated hotspot.
3. **Configure emergency fallback numbers** (or Phones Pro failover) and tell the people listed to **disable personal voicemail** during use.
4. **Schedule a recurring drill** (at least quarterly) of your phone fallback.
5. **Prepare an outage email template, a website banner and a Slack or Teams channel,** and assign someone to watch abandoned calls.
6. **Schedule the Emergency Outage Dispatch Report** (flexible report, jobs with appointment date, today) at least daily, and route the emails to a folder.

## Caveats

- Feature details are from early 2022 (simultaneous ring only, no Phones Pro toggle). Verify what has changed. The product claims (uptime, the report) are the vendor's own educator's. The upstream carrier incident is described only briefly.

## Topic tags

tutorial, outage-plan, business-continuity, ups, hotspot, emergency-fallback, phones-pro, marketing-pro, reporting, flexible-reports, upcoming-appointments, dispatch, disaster-recovery, 2022

## Value rating

**4 / 5.** A clear, immediately usable continuity checklist with a ready-made report and an honest warning to drill; 2022 vintage, so some phone-feature details may be superseded.
