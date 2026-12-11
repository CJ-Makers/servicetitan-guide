# Maintain steady year-round revenue with Recurring Services in ServiceTitan (TAD Tune-Up)

- **Link:** https://www.youtube.com/watch?v=2E16gnl3rR4
- **Uploaded:** 2026-03-20 · **Length:** 20:36 · **Views:** 527
- **Category:** Tutorial (TitanAdvisor "TAD Tune-Up" series: membership recurring services, deferred revenue, follow-ups) · **Rank:** #72 · **Tier:** P1
- **Speakers (as stated):** (name omitted)"), program facilitator at ServiceTitan; solo presenter
- **How I watched it:** whole transcript (auto-captions, English) plus one contact sheet of cue frames. The frames show a screen recording (the TitanAdvisor pop-up listing success criteria; the price book list) with the presenter in a corner, consistent with the narration. Frame resolution was too low to read small text, so field labels come from her narration.
- **Age warning:** March 2026. TitanAdvisor criteria and point values change over time.

## Summary

A step-by-step setup guide for the TitanAdvisor feature "Use recurring services to keep your revenue steady." It shows how to make **membership recurring services** (such as a cooling and a heating tune-up) generate **recurring service events** that appear on the **Follow-Up** screen so CSRs and dispatchers can call members and book visits in slow periods. It walks through **six setup criteria** (membership types with recurring services, recurring service types with business unit and job type, a job-type flag that forces booking against the recurring event, balanced deferred-revenue invoice templates, liability GL accounts, and the "first visit already complete" setting) and the **utilization score** (percent of recurring events in the last 90 days that were scheduled, in progress, completed or dismissed).

## What to take from it

- **What the feature is for (0:38 to 2:38):** attach recurring services to every membership so they show on the follow-up screen; applies to **residential and commercial** memberships. Affected KPIs: **leads, revenue, membership revenue realized, technician utilization**. Booking recurring visits recognizes deferred revenue and fills slow-season schedules.
- **The six setup pieces and their success criteria (2:38 to 6:27):**
  1. **Membership types with recurring services:** at least one membership type with at least one recurring service.
  2. **Recurring service types:** every recurring service type has a **business unit and a job type**.
  3. **Job types for recurring services:** at least **60%** of job types attached to recurring services have **"make selecting a recurring service event required when booking"** checked, so calls attach to the existing recurring event instead of creating a new job. This option must be **enabled by your CSM or implementation manager**.
  4. **Balanced deferred revenue on invoice templates:** every deferred-revenue membership type has an invoice (billing) template with both a **plus and a minus sales task tied to GL accounts**. Also enabled by the CSM.
  5. **Payments assigned to liability GL accounts:** the sale, renewal and billing tasks for deferred-revenue memberships point to a **liability** GL account.
  6. **Configure recurring services for deferred revenue:** none of your active membership types may use a recurring service with **"first visit already complete"** selected when you use the deferred revenue model.
  - If you recognize revenue at point of sale instead of deferred, some of these steps (4 to 6) do not apply.
- **Utilization score (6:27 to 6:53):** counts recurring events dated in the **last 90 days** that have jobs scheduled, in progress, completed or dismissed; **above 31% earns 2 points, above 60% earns 4 points**.
- **Where to click (6:53 to 17:20):**
  - **Membership types:** settings gear, search membership types, edit (the membership wizard; recurring services are in step three, section one). New services can be created there.
  - **Recurring service types:** settings gear, search recurring service types; each has name, display name, tags, **business unit and job type**.
  - **Job types:** settings, Operations, job types; open a maintenance member visit job type, in the details tab tick **"make selecting a recurring service event required when booking jobs if recurring service events exist for that location."** This is a different box from "first visit already complete."
  - **Billing template:** edit the membership, step two (billing templates); confirm positive and negative sales tasks (the demo used codes ending IGNIN and IGNLIA), then open each task in the **price book** and verify a **general ledger account** is set (membership revenue for the positive task, and the liability account for deferred tasks).
  - **First visit already complete:** edit the membership's **recurrences** step or the recurring service type, and make sure the box is **not** checked for deferred revenue memberships.
- **Booking and monitoring (17:20 to 20:22):** open the **Follow-Up tab** (it opens on unsold estimates by default), switch to **recurring service events**, click an event (such as a cooling tune-up), call the customer and book the job; if you cannot reach them, **log a follow-up** from the same screen. Booking from there raises the utilization metric.
- **Resources:** the Memberships 101 and 102 webinars linked in the description.

## Timestamped walkthrough

- **0:02 Intro and TitanAdvisor overview.**
- **0:52 Finding the feature (customize plan, or lead generation, acceleration).**
- **2:38 Six setup pieces and success criteria.**
- **6:27 Utilization points.**
- **6:53 Membership types and recurring services (demo).**
- **9:02 Recurring service types.**
- **10:46 Job type flag for recurring events.**
- **12:30 Deferred-revenue invoice templates and GL accounts.**
- **15:10 Liability GL accounts.**
- **16:03 "First visit already complete" check.**
- **18:10 Booking from the Follow-Up tab.**

## Numbers (presenter's)

- Six setup criteria; **60%** of recurring-service job types with the required-selection flag.
- Utilization window: **90 days**; **over 31% = 2 points**, **over 60% = 4 points**.

## Tools and features mentioned

TitanAdvisor (customize plan, lead generation, acceleration tab, points), memberships and the membership wizard, recurring service types and events, job types, invoice and billing templates, plus and minus sales tasks, price book and GL accounts, deferred revenue, Follow-Up tab, CSM or implementation manager enablement.

## Action checklist

1. Verify each membership type has its recurring services attached.
2. Give every recurring service type a business unit and a job type.
3. Ask your CSM to enable the "required recurring event selection" option and the balanced deferred revenue option, then tick the flag on at least 60% of your recurring-visit job types.
4. For deferred revenue: add plus and minus sales tasks to billing templates, tie them to GL accounts, and use liability accounts for membership sale, renewal and billing tasks.
5. Make sure "first visit already complete" is not selected for deferred revenue memberships.
6. Have CSRs work the Follow-Up recurring service event list during slow periods.

## Caveats

- Screen frames were low resolution; button and field names are taken from the narration.
- Presenter's demo account uses sample data ("Ignite" memberships).
- Describes ServiceTitan's current build as of March 2026; success criteria may change.
- A vendor-produced tutorial; no customer results.

## Topic tags

titanadvisor, tad-tune-up, memberships, recurring-services, recurring-service-events, deferred-revenue, gl-accounts, job-types, follow-up-tab, utilization, csm-enablement, 2026

## Value rating

**4 / 5.** A precise checklist for setting up recurring membership visits with deferred revenue accounting, including the less obvious flags that need CSM enablement.
