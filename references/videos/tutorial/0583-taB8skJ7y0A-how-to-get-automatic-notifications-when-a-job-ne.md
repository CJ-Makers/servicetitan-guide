# How to get Automatic Notifications When A Job Needs A Return Visit | ServiceTitan Zapier Tutorial

- **Link:** https://www.youtube.com/watch?v=taB8skJ7y0A
- **Uploaded:** 2020-08-11 · **Length:** 5:57 · **Views:** 3,478
- **Category:** Tutorial (Zapier automation example) · **Rank:** #583 · **Tier:** P3
- **Speakers (as stated):** **(name omitted)** ("the Blue Collar Nerd," captioned "koberg").
- **How I watched it:** full transcript only (triage said MIXED, with one cue time at 1:19; frames could not be downloaded, so the on-screen Zapier steps follow his narration and no screens were checked). Chapters: 0:28 tutorial, 5:17 outro.
- **Age warning:** **August 2020,** during the Zapier integration's early days; he notes **"get jobs" was the only trigger available then,** and Zapier's and ServiceTitan's screens have likely changed.
- **Caption quality:** machine-generated, clean.

## Summary

A step-by-step **Zapier automation:** when a technician writes a **trigger word (for example "#return") in the invoice summary** of a **completed** job, ServiceTitan data flows into Zapier and a **Slack message** alerts the office to **schedule a return visit.** It is the second tutorial in his Zapier series (the first covers a part-order workflow).

## What to take from it

- **The problem (0:26 to 0:52).** Some jobs require **coming back another day,** and you want to be sure those **don't fall through the cracks.**
- **Step 1: trigger (0:52 to 1:42).** App: **ServiceTitan,** trigger **"Get Jobs"** (the only one then), choose your account, leave the filters blank, **test the trigger** to pull sample jobs.
- **Step 2: filter (1:42 to 3:22).** Use **Filter by Zapier** to continue only if **invoice summary contains your trigger phrase** (his: **"#return"**) **and status contains "completed."**
  - Use a **symbol in front of the word** so a normal word like "return" doesn't fire it by accident.
  - Tell technicians: **put "#return" at the end of the invoice summary** to notify the office.
  - His style: cover **odd edge cases** (such as the word appearing on an unfinished job) to make it "rock solid."
  - The test will say the zap **would not have continued** if the sample job lacks the phrase; that's expected.
- **Step 3: action (3:22 to 5:05).** **Slack, "Send channel message."** Message: the **technician's name,** the **customer's name and location address,** and "please **react with a thumbs up when this is done**" so a manager can check that follow-ups got scheduled. Choose a channel, optionally send **as a named bot,** test, and confirm the message appears.
- **Go live (5:05).** **Turn on the zap;** someone reacts with a thumbs up once the follow-up visit is booked.

## Timestamped walkthrough

- **0:26 Goal** · **0:52 Trigger: get jobs** · **1:42 Filter on "#return" and completed** · **3:22 Slack message action** · **5:05 Turn it on**

## Numbers (speaker's)

- None.

## Tools and features mentioned

**Zapier ("Get Jobs" trigger, Filter by Zapier),** **ServiceTitan invoice summary and job status,** **Slack channel message with a bot.**

## Action checklist

1. **Pick a trigger phrase with a symbol** (for example "#return") and train technicians to use it.
2. **Filter on both phrase and completed status.**
3. **Send the Slack alert with technician, customer and address.**
4. **Use a thumbs-up reaction** as a simple done marker.
5. **Re-check current Zapier and ServiceTitan options,** since triggers have expanded.

## Caveats

- A 2020 walkthrough; setup details may have changed; the first Zapier tutorial and the setup video are separate; transcript-only, so screens were not checked.

## Topic tags

servicetitan, tutorial, zapier, automation, slack, return-visits, invoice-summary, workflows, 2020

## Value rating

**3 / 5.** A clear, replicable automation pattern (trigger word in the invoice summary to a Slack alert) even though the platform details are dated.
