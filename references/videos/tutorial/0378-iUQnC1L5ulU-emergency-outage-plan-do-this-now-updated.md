# Emergency Outage Plan | DO THIS NOW (Updated)

- **Link:** https://www.youtube.com/watch?v=iUQnC1L5ulU
- **Uploaded:** 2023-02-14 · **Length:** 18:56 · **Views:** 2,319
- **Category:** Tutorial (business continuity: power, internet, phone and ServiceTitan outages) · **Rank:** #378 · **Tier:** P2
- **Speakers (as stated):** (name omitted) (the "Blue Collar Nerd"), ServiceTitan; the video was originally published in **March 2022** and re-issued with an updated ending.
- **How I watched it:** full transcript only (triage said SPEECH-LED, so little was lost). Chapters from the uploader.
- **Age warning:** Original body recorded **March 2022;** the last section was updated about four months before the **Feb 2023** re-release. The "planned" phone-fallback toggle and the quoted outage were current then; check the product for changes.
- **Caption quality:** machine-generated, mostly clean; one filter name is ambiguous (see Caveats).

## Summary

A practical **"what to do before things go down" plan** for four outage types: **power, internet, phone and ServiceTitan.** The core ideas are **UPS battery backups, hotspots, ServiceTitan's emergency-fallback phone numbers, a customer-communication plan,** and a **scheduled upcoming-appointments report** you can still read if you can't open the dispatch board. His strongest point is to **test the plan regularly.**

## What to take from it

- **Power outages (0:59 to 3:22).** The best fix is a **properly sized generator** (an investment). Meanwhile put **mission-critical devices on a UPS** (surge protector plus battery). **Size it to the wattage,** use **separate UPS units** (for example one for a computer, one for the router and modem). A small UPS buys **minutes** (enough to save and shut down); larger ones **a few hours.** A decent unit costs **about $150.** Combine a UPS with **laptops, tablets and a battery-powered hotspot** to stretch the time to a full day.
- **Internet outages (3:22 to 4:52).** At minimum, **confirm your mobile plan allows phone hotspots.** Limits: usually **three to five devices,** dependent on signal, and often throttled. A **dedicated hotspot** handles about **20 devices** with better reception (the Netgear Nighthawk M1 is shown as an example, **not endorsed**) and **needs its own data plan.**
- **Phone outages (4:52 to 12:26).**
  - **Context:** a recent upstream outage at the carrier **Bandwidth** (a DDoS attack) took phones down for many providers; **nothing on the customer side could prevent it** (even landlines pass through such networks). Still, have a plan: "you can still die in a car accident if you wear your seatbelt."
  - **Emergency fallback (non-Phones Pro):** **Settings → Phones** lets you enter **up to 10 numbers,** set **ring duration,** upload a **voicemail** and flip an **on/off toggle** for emergency mode. **Tip:** the system **can't tell a person from a voicemail,** so staff must **disable personal voicemail** on their cell phones while those numbers are in use; the ringing is **simultaneous,** so two people might answer at once.
  - **Phones Pro:** set **failover numbers** in the **call flow (dial pad settings);** a **simple fallback toggle** was **planned** for Phones Pro at the time.
  - **Drill it:** **test at least quarterly (monthly is better)** so you don't discover the fallback rings a former employee's phone.
  - **Communicate:** with **Marketing Pro,** keep an **email template and audience** ready to send immediately; tell your **chat service,** have a **website banner** ready, use **Slack or Teams** to reach the field if cell service is affected, and **assign someone to watch the abandoned-call list** and call back.
- **ServiceTitan outages (12:26 to 18:05).** He acknowledges that outages happen (uptime is high but felt strongly when down). **Best prep: schedule a daily "upcoming jobs" report** so you still know where technicians should go.
  - **Updated segment (about 13:43 to 18:05):** he found that the old **"next appointment"** columns drop an appointment once its **start time passes,** even if the technician hasn't dispatched yet (his 2:00 appointment example at 2:01). He had ServiceTitan add **"upcoming appointment"** columns (**start date, start time, technicians, confirmed**) that look at the next appointment **not yet run,** and he built a **ready-made report** now in your account. **Replace any older upcoming-jobs report with it.**
  - **Scheduling steps (as he gives them):** **Schedule → flexible report;** choose the filter field and set the **date range to today;** run it **at least daily and no more than hourly;** make no changes at the filter step; send to one or more emails and create an **email filter that files them in a folder.**
- **Ask (18:05).** Share with others and comment with video ideas; engagement is how his work is measured.

## Timestamped walkthrough

- **0:00 Note about updates** · **0:59 Power outages** · **3:22 Internet outages** · **4:52 Phone outages** · **6:28 Emergency fallback numbers** · **9:29 Test it regularly** · **10:44 Customer communication plan** · **12:26 ServiceTitan outages** · **13:43 Updated: upcoming-appointment report** · **17:14 How to schedule it**

## Numbers (speaker's)

- UPS about **$150;** hotspot: phone **3 to 5** devices vs dedicated **about 20;** emergency fallback **up to 10** numbers; test **quarterly or monthly;** run the report **daily to hourly.**

## Tools and features mentioned

**UPS devices,** generator, phone and dedicated hotspots (Netgear Nighthawk M1 example), ServiceTitan **Phones** (emergency fallback), **Phones Pro** (failover numbers, dial pad), **Marketing Pro,** chat service, Slack or Teams, **jobs report with upcoming-appointment columns,** scheduled flexible reports, email filters.

## Action checklist

1. **Put critical devices on right-sized UPS units** (separate for computers and networking).
2. **Verify your mobile plan allows hotspot** and consider a dedicated hotspot.
3. **Set up emergency fallback numbers** (or Phones Pro failover) and **write down the toggle procedure.**
4. **Disable personal voicemails** on fallback phones when activated.
5. **Test the fallback at least quarterly.**
6. **Prepare an outage email, website banner and Slack/Teams channel,** and assign abandoned-call follow-up.
7. **Schedule the upcoming-appointments report** to your email, daily to hourly, and file it in a folder.

## Caveats

- The report-filter wording is ambiguous in the captions ("next appointment start date" vs the "upcoming" columns he says to use); follow the instructions in the report's description. Phone features he calls "planned" may have shipped since.

## Topic tags

tutorial, business-continuity, outage-plan, ups, hotspot, emergency-fallback, phones-pro, abandoned-calls, upcoming-appointments-report, scheduled-reports, 2023

## Value rating

**4 / 5.** A clear, concrete checklist with a drill habit and a useful scheduled report; a few product specifics may be out of date.
