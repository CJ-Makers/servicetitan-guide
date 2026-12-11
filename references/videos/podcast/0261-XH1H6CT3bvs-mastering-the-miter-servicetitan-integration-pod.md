# Mastering the Miter-ServiceTitan Integration | Podcast Ep. 59 | Mastering ServiceTitan

- **Link:** https://www.youtube.com/watch?v=XH1H6CT3bvs
- **Uploaded:** 2025-10-23 · **Length:** 14:38 · **Views:** 165
- **Category:** Podcast, Mastering ServiceTitan (payroll integration: Miter, timesheets, activities, Fleet Pro, accounting sync) · **Rank:** #261 · **Tier:** P2
- **Speakers (as stated):** host **(name omitted)**; guest **(name omitted)**, **Controller at Logan Heating and Cooling** (recorded at Pantheon 2025). Chapters from the uploader.
- **How I watched it:** full transcript only (SPEECH-LED, about 165 words a minute).
- **Caption warning:** the captions read like machine translation ("hour sheets" for timesheets, "Service T" for ServiceTitan, "Checker" probably the Checkr background-check vendor), so details are paraphrased and a few terms are my best reading.
- **Age warning:** recorded fall 2025; Miter's roadmap items (401k, HSA/FSA) are as of then.

## Summary

the speaker describes moving Logan Heating and Cooling's payroll from **spreadsheets and several days of double entry** to **Miter**, a payroll company built for the trades that **syncs with ServiceTitan timesheets and with their accounting system (Sage Intacct)**. Payroll now takes **a few hours** instead of days. She gives practical advice: **work with your ServiceTitan CSM**, **keep time-tracking activity types minimal**, **split duties** (ServiceTitan handles activities and downtime; Miter handles PTO, holidays and overtime rules), and **don't touch the "sync employee data" button** without understanding it. They are among Miter's earliest users (started around **late April or early May 2025**).

## What to take from it

- **Before (1:21 to 2:36).** Technicians' timesheets were entered into an **Excel control sheet**, passed to a payroll company, then re-keyed as an accounting entry: "we worked on it every day" for **several days**.
- **After (0:02, 1:46 to 3:01).** Timesheets come **straight from ServiceTitan**. At the end of the pay cycle they **review for errors**, get **technician and manager approval**, it goes to Miter, and they just **review the final payroll and send it**: "from days to just a couple of hours." **Miter creates the accounting entries automatically** (she checks only for sync errors). Accounting runs on **Sage Intacct** (as captioned "Intacct").
- **Approval chain (10:14 to 11:58).** Manager quick-reviews timesheets and confirms technicians **clocked out after each job**; one click in ServiceTitan **sends it to the technician**, who signs an approval statement (or **contests it with a note**); then the manager approves again and the **controller does a final approval, after which it sends to Miter at 5:30 each morning.** In Miter she does a general check for sync issues, then sends payroll, with a manual backup if needed.
- **Advice 1 (3:26 to 4:17).** **Contact your ServiceTitan CSM first**; hers walked them through it and met with Miter several times.
- **Advice 2 (4:17 to 5:35).** **Expect technical details** to work out; once perfect, it's automatic. **Pitfall:** an integration setting labeled **"click here to sync employee data"** pushed **people who had been recruited but not yet onboarded** into the accounting system. Their process is to confirm a person shows up on day one before treating them as hired. ("Don't touch that button.")
- **Advice 3: keep activities minimal (5:35 to 7:17, 9:23 to 10:14).** Too many activity types clutter reports; **it's easier to add than to remove**; her CSM said to start simple. Their set: **clock in/out, driving, working, idle**, **paid time off, unpaid time off, public holidays**, **meeting or shop time** and **training** (to track training hours). **Different activities are not paid at different rates**; it is for tracking and reporting.
- **Division of labor (6:52 to 7:43).** They let **Miter manage PTO, holidays and overtime rules** (more detailed than ServiceTitan) and left **activities and downtime in ServiceTitan.**
- **Fleet Pro visibility (7:43 to 8:58).** **Fleet Pro** (GPS) shows where technicians are, how long on a job and how long idle; it flags a **discrepancy** if a technician has left a job but still appears on it (a **yellow warning triangle** on payroll), and Miter flags **payroll overlaps** (a technician who thinks they are being paid twice).
- **What's next (11:58 to 13:13).** They are waiting for **Miter's 401(k), HSA and FSA integrations.** Today, each pay period she **manually funds the HSA/FSA through the bank** and **downloads a Miter report, reformats it for the 401(k)** and uploads it.
- **Pantheon (13:13 to end).** She values the sessions and says her CSM will help implement anything new she discovers.

## Timestamped walkthrough

- **0:02 Teaser** · **0:28 What Miter is** · **1:21 Payroll before Miter** · **1:36 How Miter shortens payroll from days to hours** · **3:26 Advice for the integration** · **4:17 The sync-button snare** · **5:35 Keeping activity types minimal** · **6:52 What to leave to Miter** · **7:43 Fleet Pro** · **8:31 Tracking activities and handoff** · **10:14 Approval chain** · **11:58 Next: 401(k), HSA, FSA**

## Numbers (speaker's)

- Payroll time: **several days to a few hours**; Miter start about **late April or early May 2025**; automatic send at **5:30 a.m.** after final approval; roughly **9 activity types** at the start.

## Tools and features mentioned

**ServiceTitan:** timesheets, activity types, Fleet Pro (GPS discrepancy flags), Miter integration (payroll, PTO, overtime, accounting entries), Sage Intacct accounting integration, CSM support.

## Action checklist

1. **Call your CSM before connecting Miter** (or any payroll integration).
2. **Keep activity types to the basics**; add later.
3. **Decide who owns what:** ServiceTitan for activities and downtime; Miter for PTO, holidays, overtime.
4. **Test the "sync employee data" action** before using it, so recruits are not pushed to accounting.
5. **Build a three-step approval** (manager, technician, controller) with the technician's ability to contest.
6. **Use Fleet Pro to catch GPS and timesheet mismatches** before payroll.

## Caveats

- A single customer's experience on an integration that was new at the time; the machine-translated captions muddle some product terms. I have kept the named CSM and some small talk out.

## Topic tags

podcast, mastering-servicetitan, miter, payroll, timesheets, fleet-pro, accounting-integration, sage-intacct, activity-types, approval-workflow, implementation, csm, 2025

## Value rating

**4 / 5.** Short, concrete payroll-integration guidance with real pitfalls and a clear setup philosophy; narrow to Miter users and the captions are rough.
