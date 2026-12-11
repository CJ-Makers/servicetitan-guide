# Appointments Are Coming! Here's What You NEED to know! | Admin Training

- **Link:** https://www.youtube.com/watch?v=qDysQmy0J5U
- **Uploaded:** 2021-01-26 · **Length:** 21:30 · **Views:** 22,950
- **Category:** Tutorial (admin training: the new Appointments model for multi-day jobs) · **Rank:** #344 · **Tier:** P2
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd."
- **How I watched it:** full transcript only (triage said VISUAL-LED, but he narrates every screen, so the logic is recoverable; I did not see the screen).
- **Age warning:** January 2021, recorded **before** the feature shipped (he expected late February or March). The model has been live a long time; confirm current permission names and menus.
- **Caption quality:** machine-generated and clean (one phrase about completing a job is truncated in the captions).

## Summary

A pre-release briefing on **Appointments,** which **changes what a job is:** a **job is now a container for one or more appointments** (each job has at least one), replacing workarounds for multi-day work (rescheduling one job, stretching one job across days, or booking several jobs). He walks through **new permissions,** **booking multiple appointments,** the **technician closeout menu,** **holds,** and what stays at the **job level.** Everything flips on for all accounts at once, so admins must prepare.

## What to take from it

- **It is foundational and can't be turned off (0:01 to 1:43).** Starting with the next release (he calls it release 51), appointments are enabled for everyone **at once,** so research ahead. **Old workflows still work** (reschedule the same job, stretch it across days), so you are not forced to change immediately.
- **The model change (1:43 to 4:21).** Before: an HVAC "no cool" call, a consultation job, then a three-day install booked as **three jobs** inside one **project.** After: **projects still group jobs;** jobs **contain appointments.** The no-cool and consultation jobs have **one appointment** each; the install job has **three.**
- **Permissions to review on day one (4:21 to 5:12).**
  - **Office:** **Create appointment on a job.**
  - **Technician:** **schedule additional appointments on a job, request an additional appointment, place job on hold, lead technician actions** (and a permission for pausing appointments).
- **Booking (5:12 to 8:10).** The **call screen is unchanged** (the first job gets one appointment). On the **job screen** the main status now just says Scheduled, and actions moved to the **scheduled appointments** section: **Add appointment** (or add **up to five** at once), **edit** all or one, and a **kebab menu.** The job shows a **percent-done status** (one of two appointments done is **50%**). **Dispatch** from the kebab menu (future date) or a **dispatch** button (same day), or **right-click the appointment bubble** (formerly the job bubble).
- **What stays at the job level (7:45 to 9:01, 19:17 to 20:07).** Appointments share the **same job number,** and a **job still has a single invoice.** **Form triggers fire once per job,** not per appointment (no per-appointment forms). **Technician skills** and **payroll splits** are also job-level.
- **Technician closeout menu (9:01 to 13:24).** Options depend on permissions:
  - **Mark as done** (appointment options): with **lead technician actions** he can mark **only himself** or the **entire appointment** done; without it, only **"mark only myself as done."**
  - **Complete the job** (job options): needs **signatures collected**; it **closes the entire job and all future appointments for every technician,** so technicians must learn the difference between finishing an **appointment** and **the job.** On the **last appointment,** closing the appointment means closing the job. For a **single-appointment job** the two are the same.
  - **Pause this appointment:** replaces "done for now" and is intended only for **short same-day trips** (a supply-house run).
- **Needing another appointment (13:24 to 17:36).** Three options: **place on hold, schedule another appointment** (the technician books it) or **notify the office** that another is needed (a text box for the reason). The **notify** option is likely the most common. In the office, a **red box** appears on the **bubble,** the hover shows who asked, and the request is in the **Alerts tab** of the job tray and in the **SMS feed.** He recommends an **alert (email or a separate phone)** for requests, and mentions **Zapier** for creating tasks.
- **Holds (16:20 to 17:36).** His personal view (not ServiceTitan's official line): holds should be rare and many companies can **disable the permission.** ServiceTitan's recommended practice for a **special-order part** is to **book a separate job.** A hold might fit a **permit** with an unknown date: the current appointment completes and a **new appointment in "hold" status** waits for the office to schedule it.
- **Keep the closeout screen simple (18:26 to 19:17).** His demo shows the *maximum* options. Most jobs are **one appointment, one technician,** where options reduce to pause (if enabled), request or hold (if enabled) and **complete the job,** and you can configure permissions so most technicians see **only "complete the job."**
- **Resources and rollout (19:42 to 20:58).** An **FAQ document** and a **change-management checklist** (with webinars) are linked in the description, plus an Academy learning path. At recording he expected **late February, possibly March 2021.**

## Timestamped walkthrough

- **0:01 Big news: Appointments** · **1:43 How jobs worked before and after** · **4:21 Permissions** · **5:12 Booking and the job screen** · **7:45 Mobile view and single invoice** · **8:36 Form triggers** · **9:01 Closeout menu** · **12:32 Pause and need-another-appointment options** · **14:39 Office view of a request** · **16:20 Holds** · **18:26 Don't be overwhelmed** · **19:42 Skills, payroll splits, resources**

## Numbers (speaker's)

- Up to **5** appointments added at once; **1** invoice per job; **50%** done after one of two appointments; demo job number **1799**; **2** days in the demo install; expected release in **late February to March 2021.**

## Tools and features mentioned

**Appointments,** projects and jobs, appointment bubbles on the dispatch board, technician permissions (lead technician actions, schedule additional appointments, request an additional appointment, place job on hold, pause appointment), the closeout menu, form triggers, technician skills, payroll splits, Alerts tab and SMS feed, **Zapier,** the appointments FAQ, a change-management checklist, ServiceTitan Academy.

## Action checklist

1. **Review office and technician permissions** on release day.
2. **Train technicians on "mark as done" versus "complete the job."**
3. **Decide whether to disable "place on hold"** and keep closeout options minimal.
4. **Set an alert for appointment requests** and watch the dispatch board's red boxes.
5. **Remember form triggers, skills and payroll splits stay at the job level.**
6. **Use the FAQ and change-management checklist** before the switch.

## Caveats

- A preview of a feature that has since shipped and evolved; menus and permission names may have changed. Some opinions (holds, disabling features) are the presenter's, not official policy. The phrase about the irreversibility of "complete the job" is cut off in the captions, but he warns it closes every future appointment.

## Topic tags

tutorial, admin-training, appointments, multi-day-jobs, jobs-and-projects, permissions, dispatch-board, technician-closeout, holds, form-triggers, release-notes, 2021

## Value rating

**4 / 5.** The clearest explanation of the job/appointment model and the technician closeout traps (appointment versus job), still useful for anyone training staff; pre-release and dated in its details.
