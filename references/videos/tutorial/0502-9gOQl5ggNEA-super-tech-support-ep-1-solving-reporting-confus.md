# Super Tech Support Ep. 1 | Solving Reporting Confusion

- **Link:** https://www.youtube.com/watch?v=9gOQl5ggNEA
- **Uploaded:** 2023-02-06 · **Length:** 18:19 · **Views:** 1,443
- **Category:** Tutorial (reporting troubleshooting, live problem-solving format) · **Rank:** #502 · **Tier:** P3
- **Speakers (as stated):** **(name omitted),** "the Blue Collar Nerd".
- **How I watched it:** full transcript only (triage said MIXED with seven cue times from 2:48 to 15:59 for the dashboard and report builder; frames could not be downloaded, so the report steps follow his narration and no screens were checked). Uploader chapters (3:10 adjustment invoices on the dashboard, 4:10 matching KPIs, 13:45 technician report, 16:30 average ticket) are aligned.
- **Age warning:** **February 2023.** The description carries a **correction:** you **don't need support** to count adjustment invoices in technician-scorecard revenue; toggle it yourself in **Settings > Dashboards > "Modular" tab > "Use adjustment invoices to calculate revenue in Technician Scorecards."**
- **Caption quality:** machine-generated, clean (some garbles such as "attack zone" for tax zone).

## Summary

A new, looser format: he takes **a real community question** ("why do we report revenue 55 different ways?") and **works through it on camera.** The takeaways: **numbers differ because KPIs and date filters differ,** not because something is broken; **count adjustment invoices** with the dashboard setting; **replace legacy reports with 2.0 reports,** where you can **pick the KPI** and **hover to see exactly how it's calculated;** use **"Completed revenue with adjustments"** for technician performance; and know that **average-ticket KPIs exclude adjustments.**

## What to take from it

- **Format (0:02 to 1:20).** He sees many individual support questions online but isn't a support person; instead he films himself solving a complex one so many people can learn from it. He wasn't sure he'd continue the series.
- **Why numbers don't match (1:20 to 3:03).** Different **KPIs** answer different questions (for example the dashboard's **converted jobs** counts jobs over your sold threshold, while a reporting job count includes **unconverted and $0 jobs**). Date filters differ too: **jobs started, completed or invoiced** in the range. "Flexibility inherently adds complexity," so **use an identical KPI and the same filtering** to make two numbers match.
- **Problem 1, average ticket and adjustment revenue on the dashboard (3:03 to 4:46).** For a home-warranty company that uses **adjustment invoices,** the dashboard didn't include that revenue. It's a **setting** (see the age note above). Don't fall back to a spreadsheet. **Gotcha:** the **adjustment invoice's date must fall in the range** you're viewing; he lost time when he left it blank. The scorecard then shows **"completed revenue with adjustments."**
- **Problem 2, tax numbers across reports (4:46 to 13:45).** Legacy reports (like the **tax zone** report) are **opaque;** he **builds a 2.0 report** instead: *Reports > create > invoices data set,* with **location ZIP** (and **tax zone**), **total** (includes taxes) versus **subtotal** (excludes them), a **tax** column and **taxable total,** and he **groups by tax zone** by dragging the column to the group bar and saves. **Hover the "i" icon** on any KPI to see its definition. Observations: the legacy report **only shows posted invoices** and groups unassigned items as non-taxable; results matched his report once he understood that. **Filter** the tax column to **not equal to zero** to clean the report. Counts, **sums,** average, min and max in the footer are a **gated feature** you can ask for.
- **Problem 3, technician report revenue (13:45 to 16:20).** Use the **2.0 technician performance report** and **edit columns** to swap the default **completed revenue** (excludes adjustments) for **"Completed revenue with adjustments"** (completed-job income plus adjustment-invoice income by invoice date; **doesn't require the invoice to be posted**). The alternative, **invoiced revenue,** requires **posted or exported** invoices. Save the change and it stays.
- **Problem 4, average ticket (16:20 to 17:40).** Almost all **average-ticket KPIs exclude adjustment revenue** (the last sentence of each definition says so). With the dashboard setting on, the dashboard's **total job average includes** adjustments, but it differs from **opportunity job average** (which excludes non-opportunity jobs and adjustments). No perfect fix.
- **Close (17:40 to 18:19).** He asks whether viewers want more of these.

## Timestamped walkthrough

- **1:20 The question** · **3:10 Adjustment invoices on the dashboard** · **4:10 Tax report matching** · **6:03 Why legacy reports lose flexibility** · **13:45 Technician performance revenue** · **16:30 Average ticket KPIs**

## Numbers (speaker's)

- Example report: subtotal **$160.62,** total **$162.19,** tax **$1.57;** adjustment invoice **$633.25;** technician revenue with adjustments **$793.87;** "55 different ways" (the poster's exaggeration).

## Tools and features mentioned

**Dashboard "modular" setting for adjustment invoices,** **Technician scorecards,** **2.0 reports (invoices data set, group-by bar, filters, save changes, KPI hover definitions),** **legacy tax zone report,** **completed revenue with adjustments, invoiced revenue, total job average, opportunity job average.**

## Action checklist

1. **Hover over each KPI** to read how it's calculated before comparing reports.
2. **Compare using identical KPIs and the same date filter.**
3. **Turn on the adjustment-invoice setting** if you use adjustments.
4. **Date adjustment invoices** inside the reporting range.
5. **Rebuild legacy reports as 2.0 reports** where you can.
6. **Use "Completed revenue with adjustments"** for technician revenue.
7. **Remember average ticket KPIs exclude adjustments.**

## Caveats

- February 2023; a conversational, unscripted session; some report names and settings have changed; no screens were checked.

## Topic tags

servicetitan, tutorial, reporting, kpis, adjustment-invoices, tax-reports, legacy-reports, technician-scorecards, troubleshooting, 2023

## Value rating

**4 / 5.** A clear model for reconciling mismatched reports (check the KPI definition and the date filter) with several concrete fixes; casual and a little rambling.
