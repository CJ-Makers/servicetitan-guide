# Release #68 | Release Notes Overview Winter 2024

- **Link:** https://www.youtube.com/watch?v=ZTVZWwrtRFw
- **Uploaded:** 2024-01-10 · **Length:** 19:52 · **Views:** 9,810
- **Category:** Tutorial, ServiceTitan release notes (Release 68, Winter 2024) · **Rank:** #298 · **Tier:** P2
- **Speakers (as stated):** (name omitted) ("the Blue Collar Nerd," captioned "cobri"), ServiceTitan. Chapters from the uploader.
- **How I watched it:** full transcript only (triage said VISUAL-LED, a screen-share overview; I could not pull frames, so click paths are as narrated).
- **Age warning:** January 2024. Several items (the Wells Fargo waitlist, the Dispatch Pro launch, gated features) have moved on since.

## Summary

A walkthrough of the **Winter 2024 release notes.** Headlines: a **Wells Fargo financing early-access waitlist,** **invoice templates in the document template engine,** three **commercial billing** features (property management, multi-party and consolidated billing), **customer and location page** upgrades (and the end of the legacy pages), **dispatch board** enhancements, the **general availability of Dispatch Pro,** **AI auto proposals** for Pricebook Pro, **estimate** improvements, **maintenance reminders** in Fleet Pro, a **form submissions dataset,** and **template Price Book items.**

## What to take from it

- **Wells Fargo financing (0:29 to 1:06).** Not a full rollout: an **early-access waitlist** (link in the release notes and description) with access expected **early February 2024.**
- **Invoice templates (1:06 to 4:44).** Invoices now use the **document template engine,** the drag-and-drop builder already used for commercial service agreements. Create under **Settings, Operations, Document templates, Add template, New template,** pick type **invoice.** You can build **header and footer templates,** set **paper size, margins and orientation,** add text boxes, columns and images, and style them (background, padding, border). You can keep **multiple templates** and **choose one when printing or emailing.** (There is an older "invoice templates" feature, which is a different thing.) **Estimate templates on the same engine are coming.**
- **Commercial billing (4:44 to 9:02),** enabled in **Settings, Configurable billing** (admin only):
  - **Property management billing:** the **bill-to** name on an invoice **no longer has to match the job's customer** (a yellow alert shows the mismatch). A new **property owner** field on the location page **changes the bill-to on all invoices** for that location automatically.
  - **Multi-party billing:** select invoice items and **Move invoice items** to a new **adjustment invoice** with its own bill-to (for example a tenant's upgrade while the HOA pays for the rest), replacing a manual delete-and-re-add process.
  - **Consolidated billing:** **Invoices screen, select invoices, Actions, Add to project** lets you put invoices from different locations into one **project invoice** (for example a four-unit building with a location per unit). The speaker says this is **phase one** and doesn't solve everything yet.
- **Costing permission (8:58 to 9:20).** A new **Costing** employee permission controls who sees labor costing detail (payroll adjustments, performance pay, labor pay) in **job costing** and the **budget versus actuals** tables.
- **Customer and location pages (9:20 to 10:37).** **Edit columns** lets you **reorder, show or hide and freeze columns** in tables (a major request). The **legacy customer and location pages were sunset;** see his earlier video (linked) for the full demo.
- **Contact method syncing (10:37 to 11:27).** Editing a contact method that exists on several records prompts you to update it **everywhere,** including **sibling locations** under the same customer (not only customer and location).
- **Dispatch board (11:27 to 13:08).** Job detail fly-out shows **appointment start times;** **links to job records** appear in messages; technician menu reorganized; **teams collapse and expand;** hovering an appointment shows the **invoice subtotal;** a new setting opens job records in the **same tab or a new tab** (**Cog, Jobs detail fly-out**); **non-job events without a timesheet code now show on technicians' mobile.**
- **Dispatch Pro (13:08 to 14:42).** **General availability.** It uses **AI and machine learning** to assign technicians and manage the board, factoring in **technician performance, skills, zones and drive distance,** with settings to **weigh performance against efficient routing.** A per-job **troubleshooter** explains why a technician **wasn't chosen** (Dispatch Pro disabled for them, missing skills, or simply not the best fit). A separate Dispatch Pro video exists.
- **Estimates (14:42 to 16:09).** **Auto proposals** (a Titan Intelligence feature for **Pricebook Pro**) generate **good, better, best** proposal templates with AI. A new **Documents section** on estimates pulls in pictures (including Price Book pictures) and lets you **upload files** to attach when emailing (office and mobile). You can now **select individual estimates to email** instead of all or one.
- **Fleet Pro, forms, Price Book (16:09 to 18:33).** **Maintenance reminders** (oil changes, brake replacements) can **email automatically when due.** A new **Form submissions dataset** in reporting exposes the **data captured inside forms.** **Template Price Book items** (a gated feature, **Settings, Operations, Template pricebook items**) let one miscellaneous item be **editable by technicians** (optionally on mobile) so you can remove price-editing rights from everyone else. His warning: this is **"break glass in case of emergency,"** not a patch for an incomplete Price Book.
- **Support (18:33 to 19:08).** A **My Cases** view in the **Help Center** shows your past and open support cases; **administrators see the whole company's cases** and can filter by creator.

## Timestamped walkthrough

- **0:29 Wells Fargo waitlist** · **1:06 Invoice templates** · **4:44 Property management billing** · **6:36 Multi-party billing** · **7:22 Consolidated billing** · **8:58 Job costing permission** · **9:20 Customer and location pages** · **10:10 Legacy pages retired** · **10:37 Contact syncing** · **11:27 Dispatch board** · **13:08 Dispatch Pro** · **14:42 Auto proposals** · **15:00 Estimate documents** · **15:23 Email individual estimates** · **16:09 Fleet Pro maintenance** · **16:23 Form submissions dataset** · **16:46 Template Price Book items** · **18:33 My Cases**

## Numbers (speaker's)

- Wells Fargo access expected **early February 2024;** otherwise a feature list without metrics.

## Tools and features mentioned

ServiceTitan **document template engine and document templates, invoices, configurable billing (property management, multi-party, consolidated), projects, employee permissions (costing), customer and location pages, contact methods, dispatch board, Dispatch Pro, Pricebook Pro auto proposals, estimates, Fleet Pro, forms and reporting datasets, template Price Book items, Help Center.** Wells Fargo financing integration.

## Action checklist

1. **Join the Wells Fargo waitlist** if you want that financing option.
2. **Build branded invoice templates** and decide which to use for residential versus commercial.
3. **Enable the right commercial billing option** (admin) if you bill property managers, tenants or multi-unit buildings.
4. **Review the costing permission** so payroll detail isn't visible to everyone.
5. **Set the dispatch board's tab behavior** and review Dispatch Pro's troubleshooter if you adopt it.
6. **Use individual-estimate emailing and attachments** to cut manual work.
7. **Limit template Price Book items to rare cases.**

## Caveats

- A feature overview, not a deep demo of any single item. Gated features require your CSM. Everything reflects January 2024.

## Topic tags

tutorial, servicetitan, release-notes, release-68, winter-2024, invoice-templates, commercial-billing, dispatch-pro, auto-proposals, fleet-pro, price-book, wells-fargo-financing, 2024

## Value rating

**3 / 5.** A thorough release summary with a few useful workflow explanations (commercial billing, template items, estimate emailing); dated, and mostly an overview rather than a how-to.
