# Utilizing ServiceTitan Automations in the Call Center | CSR / Dispatcher Lunch & Learn Sessions

- **Link:** https://www.youtube.com/watch?v=L7TWSohGdOM
- **Uploaded:** 2025-08-30 (session held July 2025) · **Length:** 41:40 · **Views:** 400
- **Category:** Tutorial / user-group "Lunch and Learn" (CSR and dispatcher automations, peer Q&A) · **Rank:** #128 · **Tier:** P2
- **Speakers (as stated):** **(name omitted)**, marketing and IT manager at **Gulf Shore Air Conditioning**, director of marketing for **Lady Titans**; ServiceTitan CSR moderators **(name omitted)** and (name omitted) (absent); a few other attendees in chat
- **How I watched it:** full transcript only. Frames were unavailable: video download is not possible in this setup (only metadata and captions). She shows screenshots and slides that I could not see; the settings paths come from her narration.
- **Age warning:** July 2025. Adaptive capacity was still "ask your CSM for early access"; that may have changed.

## Summary

A peer-led session on five native ServiceTitan automations for the call center and dispatch: **(1) smart tags** (auto-added from job types, memberships and form answers, shown on the dispatch board); **(2) adaptive capacity planning** (versus adjustable); **(3) SMS texting for recurring service memberships**, which **needs no Marketing Pro**, only your CSM to turn it on; **(4) forms with conditional logic** (show or hide questions, auto-add tags); and **(5) alerts** (settings, integrations). It ends with Gulf Shore's **first fully automated job** (virtual agent, adaptive capacity, Dispatch Pro, Sales Pro, **$1,185**) and open Q&A.

## What to take from it

- **Smart tagging equals smart dispatching (6:24 to 12:58).**
  - **Setup:** Settings, **Job types**, use the **automatically add a tag** option, so the CSR never has to remember it and dispatchers can act on it from the board. Tick **show on dispatch board** when creating any tag.
  - **Her examples:** a **first-year program** tag (customers who don't enroll in a membership at install are auto-enrolled in a first-year plan: maintenance after six months, then a renewal prompt at the one-year anniversary); a **COD tag** (customers who try to avoid paying before the technician leaves) with **emojis and squirt guns** so it stands out and technicians don't leave without collecting or a card on file; and a **membership tag** added automatically from the **membership and recurring service**, so CSRs see on the booking screen that the customer is already a member and can **change the script** from "would you like our membership?" to a thank-you.
  - **Tips:** make tags **fun and colorful with emojis**; tags are **triggers, not just labels**; **Marketing Pro can filter by tag** to build niche campaigns, so think now about tags for price book items, locations, job types and memberships (also for SMS, email and direct mail).
- **Adaptive capacity planning (13:07 to 19:28).**
  - Newer feature (at that time about **6 to 8 months** old); a "sister" to **adjustable** capacity planning; **use one or the other**. It books only against **real technician availability**: hours on the schedule, **non-job events and PTO** included.
  - **On the call-booking screen** the job's duration shows (her example: **1 hour 15 minutes**); filter by **first available** or open **all availability** (a month view) to find an 8 to 10 window without flipping to the dispatch board.
  - **Access (July 2025):** she was told to **ask your CSM to be added to early access** (early access in Nov/Dec; she got on in April).
  - **Her main reason for switching:** technicians who serve **multiple business units** (commercial and residential service and maintenance). **Adjustable** lets a technician sit in **one business unit** (you can group units but it treats them as a group, not individuals). **Adaptive** looks at **each technician's schedule**, can **filter by skills**, and lets you **overbook specific skill types**: she allows **demand service to overbook by 25%** so a hot-day surge flags maintenance visits for rescheduling.
- **SMS for recurring services (19:28 to 24:46).**
  - **Native, no Marketing Pro needed:** ask your **CSM** to turn it on (Follow-up tab; ServiceTitan has webinars and a knowledge base article). Texts get better response than email or calls.
  - **Example text:** "time to schedule your next maintenance visit... appointments are filling up fast, reply here or call" with a **tracking number** for campaign attribution.
  - **Cadence** is your choice (for example **30 days before** or **30 days after it hasn't been booked**); it is a **mass text** to everyone at once; **recurring events only** (not general marketing, and she believes **not service agreements**, so check with your CSM).
  - **Her sequence:** **two courtesy phone calls first**, then Marketing Pro emails and texts.
  - **Registration:** you must be **registered for SMS**, but it is a different registration from marketing opt-in permission.
  - **Content portal booking:** without Scheduling Pro or Marketing Pro, customers can **request an appointment through the customer content portal**; it lands on the **booking tab** on the call booking screen, so you still approve and book it (not auto-booked).
- **Forms with conditional logic (24:46 to 28:10).** Show or hide questions based on the previous answer so technicians only see what applies (better accuracy, less complaining). It can also **automatically add tags** to the **job, location, customer or equipment**. Her key use: "Is the system operational?" or "parts needed, must return?" automatically adds an **"urgent repair needed"** tag that **puts the job back on the dispatch board** as a priority (no air can be life or death in South Florida). Conditional logic is about **1.5 years old**; she added it to all forms.
- **Alerts (26:55 to 34:56).**
  - **Settings, Integrations, Alerts.** Triggers include: a **job is booked**, a **specific form is completed**, a **specific estimate sold in a business unit**, a **task added to an invoice** (for tracking discount tasks in real time instead of running reports later).
  - **Choose who is notified** (only the relevant people).
  - **Limitations found live in the session:** the invoice alert works for **tasks from the price book, not discounts or fees** (she checked with a bad-debt discount). Alerts **cannot route to different people by form answer**, but a **completed-form trigger** can alert one manager (her example: a **fungal growth form** that alerts the service manager to call the homeowner). Alternative: a tag plus a **scheduled report** next day.
  - **Learning resources:** the **Blue Collar Nerd conditional logic video** on the ServiceTitan channel, **Academy**, and the **knowledge base**.
- **The first fully automated job (35:25 to 41:04).** Gulf Shore, on all the pro products, is one of the first companies with a job that ran start to finish **without staff touching it** (Contact Center Pro, Dispatch Pro, Sales Pro; recap webinar with the speaker). Timeline:
  - **9:46 a.m.:** the **virtual agent (named Finn)** answers, checks **adaptive capacity**, books a **2 to 5 arrival window**.
  - **9:48:** the **campaign** auto-matches the **tracking number (Google Local Services)** and a tag is added; **confirmation email and SMS** go out.
  - **10:21:** **Dispatch Pro** picks it from the unassigned tray and assigns the best technician using **skills, job value prediction and historical technician performance**.
  - **11:08:** technician dispatched; the technician bio is sent automatically (her "first time we spent a dollar").
  - **11:48:** technician arrives; **Sales Pro** starts recording; the job is sold and completed for **$1,185** (the completion time is garbled in captions, see Caveats).
  - Voice agent notes: it was demoed at Pantheon the year before (even adds **keyboard-click sounds**); you **control the script**, including whether to **disclose it is a virtual agent**.
- **Q&A (28:41 to 34:56).** An attendee could **not import PDF-based forms with conditional logic** (built in PDFescape, "wrong file" error nine times); the speaker said her conditional logic lives in **native ServiceTitan forms** and offered to test an old form that afternoon. **No resolution is on the recording.**

## Timestamped walkthrough

- **0:00 Introduction and meet the moderators** · **2:46 Upcoming events (Pantheon, women's block party)** · **6:24 Smart tagging and smart dispatching** · **13:07 Adaptive capacity planning** · **19:28 SMS texting for recurring memberships** · **24:43 Forms with conditional logic and alerts** · **35:25 A fully automated job, start to finish** · **~41:04 Break into mastermind groups (not recorded)**

## Numbers (speaker's)

- 14 years at her company (her work anniversary that day).
- Adaptive capacity: available about 6 to 8 months; early access since Nov/Dec; her overbook allowance for demand service: 25%.
- Example job duration: 1 hr 15 min; first available: Monday the 21st.
- Fully automated job: $1,185; timeline 9:46 a.m. to 11:48 a.m. arrival.
- Conditional logic: about 1.5 years old.

## Tools and features mentioned

Job types (auto-add tag), tags (show on dispatch board), memberships and recurring services, Marketing Pro (tag filters), adaptive and adjustable capacity planning, call booking screen (first available, all availability), SMS for recurring services (Follow-up tab), content portal booking, forms with conditional logic, alerts (Settings, Integrations), scheduled reports, Contact Center Pro and virtual agent, Dispatch Pro, Sales Pro, Google Local Services campaign matching, Lady Titans, Academy.

## Action checklist

1. Set **auto-add tags** on job types and memberships; tick **show on dispatch board**; add a loud COD or "must collect" tag.
2. Update your CSR booking script to thank members when the **membership tag** is present.
3. Ask your CSM about **adaptive capacity** (especially if technicians cross business units) and **SMS for recurring services**.
4. Add **conditional logic** to technician forms and have an answer add an **urgent repair** tag.
5. Build **alerts** for form completions, sold estimates and price-book discount tasks, sent only to the right people.
6. Watch the **Blue Collar Nerd conditional logic video** and the Academy course.

## Caveats

- Frames unavailable; slides and screens are as narrated. Chat answers from other attendees are only heard when read aloud.
- Captions garble names (the speaker "Christa", "Gulf for Air" for Gulf Shore Air) and "COOD" is her COD tag. The completion time of the fully automated job appears as "At 124"; it is probably 12:24 or 1:24 and I did not guess.
- The speaker says she is **not selling pro products**; the last segment is a customer story using all of them.
- Platform behavior and access (early access, alert limits) are as of July 2025.

## Topic tags

call-center, csr, dispatcher, tags, smart-dispatching, adaptive-capacity, adjustable-capacity, sms-recurring-services, memberships, forms-conditional-logic, alerts, content-portal, virtual-agent, contact-center-pro, dispatch-pro, sales-pro, automation, lunch-and-learn, 2025

## Value rating

**4 / 5.** A genuinely practical operator's tour with specific settings, tips and honest limits (what alerts can't do, the adjustable versus adaptive difference), plus a vivid end-to-end automation example; the access details are dated and the Q&A is unresolved in places.
