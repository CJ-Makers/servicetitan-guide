# How To Manage Happy Calls In ServiceTitan

- **Link:** https://www.youtube.com/watch?v=CmMptv_jcwA
- **Uploaded:** 2020-09-02 · **Length:** 6:20 · **Views:** 7,028
- **Category:** Tutorial (tags, forms and alerts) · **Rank:** #477 · **Tier:** P3
- **Speakers (as stated):** **(name omitted),** "the Blue Collar Nerd".
- **How I watched it:** full transcript only (triage said MIXED; frames could not be downloaded, so the click path follows his narration and no screens were checked). Uploader chapters (0:56 tag, 1:27 importance, 2:05 emojis, 2:56 done, 3:17 problem, 5:08 applying) run a few seconds off the spoken order; timestamps below come from the transcript.
- **Age warning:** **September 2020;** menu names and screens may have changed.
- **Caption quality:** machine-generated, clean.

## Summary

A short walkthrough of a **happy-call workflow** built from **two dispatch-board tags** (green "Happy Call Done," red "Happy Call Done (Action Required)"), and an **optional form plus alert** that tells a manager when a customer call goes badly. Emojis are used as the short codes so managers can scan the board at a glance.

## What to take from it

- **What a happy call is (0:01 to 0:51).** A call, usually by a CSR, **shortly after the technician closes the job** (sometimes while still at the house) to confirm the customer is happy. It **catches problems before they become negative reviews,** and is a chance to **ask for a review** and mention a **referral program.** There is no single right way to run it.
- **Tag 1, "Happy Call Done" (0:51 to 2:35).** *Settings > Tag types > add.*
  - Make it **green.**
  - Check **"Show on dispatch board"** so a manager sees at a glance which jobs have had their call.
  - Set **importance to High.** Only **high-importance tags with show-on-dispatch-board** appear **on the job bubble itself;** others require hovering.
  - The **Code** field is the short text shown on the board; use an **emoji** (copied from emojipedia) so it's quick to read and not cluttered. He also puts the emoji in the tag name.
  - Tip: emojis also work in **job types** and **customer notifications.**
- **Tag 2, "Happy Call Done (Action Required)" (2:35 to 3:01).** Same settings but **red,** with a worried-face emoji plus an alert symbol, so it stands out.
- **When the call goes well (3:01 to 3:27).** The CSR clicks the job on the dispatch board, hits the **edit pencil,** applies the green tag and saves; the board shows the green smiley.
- **When there's a problem, two options (3:27 to 3:52).**
  1. **A form** that automatically applies the red tag, so you can tie an **alert** to it (the manager is notified when the form is filled in).
  2. **No form:** apply the red tag, **pin a note** on the job explaining what went wrong, and have the CSR **go straight to the manager.**
- **Building the form (3:52 to 4:42).** *Settings > Forms > add:* name it "Happy Call Action Required," **publish** it, show it **on the office side only** (technicians shouldn't fill it in), **assign it to the job,** and have it **apply the red tag** when completed. Content: one **required open-text question** ("What went wrong; what do we need to do?") so the manager never gets a blank.
- **Building the alert (4:42 to 5:08).** *Settings > Alerts > add:* type **"Completed form on job,"** delivery **email, SMS or both** (he picks SMS), recipients of your choice, form = the action-required form, **any** business unit, campaign and job type.
- **Using it (5:08 to 5:55).** CSR opens the job, **Files,** finds the form, **Create,** describes the issue, **Save;** the red tag is applied automatically, the board shows it, and the manager gets the alert.

## Timestamped walkthrough

- **0:01 Concept** · **0:51 Tag type setup** · **1:16 Importance and board display** · **1:43 Emoji codes** · **2:35 Second tag** · **3:01 Applying the done tag** · **3:27 Problem handling options** · **3:52 Form** · **4:42 Alert** · **5:08 Using the form on a job**

## Numbers (speaker's)

- No performance figures; **2** tags, **1** form, **1** alert.

## Tools and features mentioned

**Tag types** (show on dispatch board, importance, code), **dispatch board job bubble,** **forms** (office-only, auto-apply tag), **alerts** (completed form on job; email/SMS), **job notes,** **emojipedia** (for emoji codes).

## Action checklist

1. Create the **green "done"** and **red "action required"** tags, both **High** importance and shown on the board.
2. Use **emoji codes** for quick scanning.
3. Decide whether a **form plus alert** or a **pinned note** fits your team.
4. Make the form's description question **required.**
5. Send the alert to **whoever handles unhappy customers.**
6. Use the same call to **ask for a review** and mention referrals.

## Caveats

- Dated to 2020; screens weren't checked; the guest-free format means no outcome data; manager-alert recipients and message wording are left to you.

## Topic tags

servicetitan, tutorial, happy-calls, customer-service, tags, dispatch-board, forms, alerts, csr, reviews, 2020

## Value rating

**3 / 5.** A simple, copyable setup for a customer-follow-up routine with a clean escalation path; dated and basic.
