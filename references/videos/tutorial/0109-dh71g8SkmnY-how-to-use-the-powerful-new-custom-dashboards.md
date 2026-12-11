# How To Use The Powerful NEW Custom Dashboards

- **Link:** https://www.youtube.com/watch?v=dh71g8SkmnY
- **Uploaded:** 2021-08-13 · **Length:** 30:56 · **Views:** 9,114
- **Category:** Tutorial (custom dashboards: packages, pre-built dashboards, KPI, report and visualization modules, filters, sharing and permissions) · **Rank:** #109 · **Tier:** P1
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd", who refers to the "Service Science" YouTube channel
- **How I watched it:** full transcript only. Triage said VISUAL-LED, but frames were unavailable (the YouTube download was blocked by a bot check), so I did not see the screen. His narration describes every click closely, so the steps below are reliable as spoken but not visually verified.
- **Age warning:** August 2021, for release ST54. What he calls "Reports 2.0" is simply Reports now; package names, permissions screens and module types have since evolved.

## Summary

A thorough walkthrough of the then-new **custom dashboards**: what each **package** gets (Starter, Essentials, the Works), the **pre-built dashboards** (and how to duplicate and edit them), building a **Field QA dashboard** (KPI modules, a report module that flags **completed jobs with blank invoice summaries**), building a **dispatcher dashboard** with **charts** (pie and bar), a classic **count versus sum** mistake, the **filter system** (including custom master filters), and **dashboard permissions**. His advice: lean on the pre-built dashboards, and play, because "the stakes are really low."

## What to take from it

- **Packages (0:39 to 1:41):** every package gets the new **pre-built dashboards** (business owner, sales manager or coordinator, CSR manager, service manager, a residential template, and construction and commercial versions).
  - **Starter:** pre-built only; no edits, no custom dashboards.
  - **Essentials:** can create dashboards but only **report modules** (no KPI or visualization modules).
  - **The Works:** everything. **Legacy customers** count as Works.
- **Pre-built dashboards (1:41 to 4:00):** the service manager dashboard, for example, has the revenue gauge, 18-month trend, technician job counts (completed, cancelled, recalled, warranty), zero-dollar jobs, technician-generated leads and conversion rate, the tech scorecard, membership information and a year-over-year section. **You cannot edit pre-built dashboards, but you can duplicate them:** Settings, search "dashboard," **custom dashboards** tab, **Duplicate** (checkbox to share with the same people); the copy has an **Edit dashboard** button. He recommends building off these.
- **Building from scratch (4:00 to 9:00):** dashboard dropdown, **Create dashboard**, name it. Dashboards have **sections** (three-dot menu to rename) holding **modules**. Four module types: **report, KPI, visualization, or a module from the old modular dashboard.**
  - **KPI module:** choose a **data set template** (the same ones as Reports); example **technician performance**, KPIs **recall jobs**, **recalls caused** (recalls caused in the week versus recall jobs actually run in the week), **warranty jobs**. Each KPI has an **aggregation** (sum by default; average, min or max for things like invoice total).
  - Resize from the lower right corner, drag from the upper right; the settings cog lets you rename or hide the title; the module filter button shows date and business unit grayed out because the **master filter** controls them.
  - Add the old **technician scorecards** module from the modular dashboard.
- **Blank invoice summary check (9:00 to 11:35):** a **report module** on the **invoices** data set using **invoice detail by date**: show **invoice summary, primary technician, job status**, remove clutter, filter **summary is empty** and **job status contains completed**. Result: a list of finished jobs with no summary and who closed them. Edits in a dashboard report module **do not change the underlying report.**
- **Share access (11:35 to 12:28):** set by **role or user**; check the box to apply to existing users; a warning appears if some users lack **dashboard permissions** for the data behind modules.
- **Dispatcher dashboard and visualizations (12:28 to 18:38):** chart types are **pie, bar, multiple bar, horizontal bar**.
  - **Pie of job types:** **dimension** (the slices) = job type; **measure** (slice size) = job ID **count distinct**. Count distinct counts a job once even if it has two appointments; hover shows count and percent (for example 5 no-AC jobs, 25%).
  - **Bars by technician name:** **SLM conversion rate** (SLM = sale, lead or membership: a technician gets credit if they convert, turn over a lead, or sell a membership), **completed revenue** (sum) and **unconverted jobs** (horizontal bar). Dispatchers can see who is "hot" and route high-potential jobs accordingly.
- **The count versus sum mistake (18:38 to 20:42):** every technician showed exactly one unconverted job because the technician performance data set has **one row per technician**, so **count** is always 1. **Use sum** to add the number inside the row. Lesson: **if every number shows as 1, switch count to sum.**
- **Filters (20:42 to 26:40):**
  - The **master filters** are date range and business unit and affect all modules unless a module is unchecked.
  - **Custom filters** menu: **manage custom filters** or **set default values** (for example an HVAC dispatcher dashboard defaults to HVAC business units only; rename it to match).
  - Opt a module out of the master filter to filter it separately (example: tech SLM set to the last seven days).
  - **Create a custom master filter:** report modules often have extra filters (membership type, status, deferred revenue as of date) that otherwise must be set module by module; **Edit dashboard, custom filters, manage custom filters, add new, select filters to combine** (for example membership type across three modules), name it (click the blue check mark) and save the dashboard. It then appears under the **custom filters** button. "The most advanced part"; do not let it stop you.
- **Dashboard permissions (26:40 to 29:30):** **Settings, dashboards.**
  - **General tab:** who can view, edit and export drill-downs, by role or user.
  - **Modular tab:** settings that change how the default dashboard is calculated (hover and read each) and **per-module visibility by role** (example: hide the 18-month trend or revenue gauge from CSRs; check apply to existing users).
  - **Custom dashboards tab:** the lock (share access), manage by individual user; an **alert icon** means that user lacks permission to the underlying template (for example technician performance); use **give all permissions**.
- **Close (29:30):** "this is a beast of a feature"; play around, duplicate pre-built ones, or use them as is.

## Timestamped walkthrough

- **0:02 Intro; new versus old custom dashboards.**
- **0:39 Packages.**
- **1:41 Pre-built dashboards and duplicating.**
- **4:00 Field QA dashboard: KPI modules.**
- **9:00 Blank invoice summary report module.**
- **11:35 Share access.**
- **12:28 Dispatcher dashboard and charts.**
- **18:38 The count-versus-sum mistake.**
- **20:45 Filters, defaults and custom master filters.**
- **26:40 Permissions.**
- **29:30 Closing tips.**

## Numbers (speaker's)

- Three packages (Starter, Essentials, the Works).
- Example job-type pie: 5 no-AC jobs = 25% of jobs.
- Released with ST54.

## Tools and features mentioned

Custom dashboards (new version), pre-built dashboards, Duplicate, sections, module types (report, KPI, visualization, modular dashboard), data set templates, aggregation (sum, count, count distinct, average, min, max), technician scorecards, invoice detail by date, share access (role or user), master and custom filters, default values, dashboard permissions (general, modular, custom tabs), SLM (sale, lead or membership) conversion rate.

## Action checklist

1. Check your package (Works or legacy) to know what you can build.
2. Duplicate the closest pre-built dashboard and edit the copy.
3. Add a report module that lists completed jobs with an empty invoice summary.
4. Build a dispatcher chart set: SLM conversion, completed revenue, unconverted jobs (use sum, not count).
5. Set a default business unit filter per role-specific dashboard.
6. Share by role, then review each user's alert icon for missing data permissions.

## Caveats

- Frames unavailable (YouTube bot check blocked the download): I did not see the screens; all click paths are as narrated.
- 2021 interface and release; names, permission screens and package rules may differ today.
- The uploader plugs his own channel at the end; otherwise no promotional content.

## Topic tags

custom-dashboards, dashboards, kpi-modules, visualizations, report-modules, pre-built-dashboards, filters, custom-filters, dashboard-permissions, share-access, invoice-summary, technician-performance, slm, dispatcher, count-distinct, packages, 2021

## Value rating

**4 / 5.** A clear, step-by-step dashboard build with practical examples and one memorable pitfall (count versus sum); dated to 2021 and not visually verified here.
