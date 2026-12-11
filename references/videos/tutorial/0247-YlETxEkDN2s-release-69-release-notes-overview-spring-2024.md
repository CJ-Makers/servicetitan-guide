# Release #69 | Release Notes Overview Spring 2024

- **Link:** https://www.youtube.com/watch?v=YlETxEkDN2s
- **Uploaded:** 2024-04-05 · **Length:** 24:36 · **Views:** 5,995
- **Category:** Tutorial / release notes (Spring 2024, ST-69) · **Rank:** #247 · **Tier:** P2
- **Speakers (as stated):** **(name omitted), "the Blue Collar Nerd"**, ServiceTitan product-education presenter, with his "y'all hat" gag for headline items.
- **How I watched it:** full transcript only (triage said VISUAL-LED; I could not pull frames, so the screens are from his narration). Chapters supplied by the uploader.
- **Age warning:** April 2024; accounting features were mid-rollout and the SMS invoices feature was early access.

## Summary

The Spring 2024 release. The headline is the **"accounting reimagined"** package (journal entries, a **touchless journal entry integration** for QuickBooks Online and Intacct, accounting periods and an audit trail), which rolls out **slowly and independently of the release.** The other "y'all" items: **estimate notes** (office and mobile), **Services replacing "Tasks"** on estimates, **conditional tags from forms** (his favorite), **configurable services** (Price Book Pro), and **rounding in dynamic pricing.** There is also inventory (counts, units of measure, default warehouse), a **projects portfolio** and project types, a **Thumbtack integration**, Dispatch Pro changes, and commercial service agreement visit templates.

## What to take from it

- **Accounting (0:25 to 5:35).** **Journal entries** appear on the accounting screen and can be **exported**, so ServiceTitan can work with **almost any accounting platform**; for **QuickBooks Online and Intacct**, the **touchless integration** removes batching, posting and exporting, **eliminates 99.9% of export errors** (his words), allows **edits to exported transactions until the accounting period closes**, and syncs **about every 2 minutes.** Only the **GL account** must match between systems (one possible error). **Nothing changes unless you opt in.** **Accounting periods** define when transactions can be created, edited or deleted; admins can **reopen** closed periods. The **accounting audit trail** (tab at the bottom of the accounting screen) was already live. **SMS invoices** were in early access, aimed for 69.3. Minor: filter **invoices by batch status and batch number.**
- **Dispatch Pro (5:35 to 8:38).** Jobs booked with an assigned technician are **no longer technician-specific** by default (so Dispatch Pro may still move them; keeps capacity accurate with adjustable capacity planning; a feature gate, on by default from ST-69, can be turned off to restore the old behavior). **Link tags to technician skills** (Dispatch Pro settings, page 4.2): his example is a "ladder" tag on locations requiring a ladder tied to a "ladder" skill so a technician without a ladder isn't sent. **Technician ranking** improvements, a new **Technician ranking settings tab**, and a **new report template.** His full Dispatch Pro video was released alongside this one (see the rank-220 write-up).
- **Estimates (8:38 to 10:22).** **Notes tab** on office estimates (pinnable) and a **Notes section on mobile estimates**; **edit business unit on unsold estimates**; **estimate resend events** now appear in opportunity and job history logs (auto-resend if an estimate hasn't been opened or accepted in X days); **"Task" button renamed "Services"** to match the price book.
- **Payments (10:22 to 10:44).** Payment status updates **almost instantly** (was up to several minutes).
- **Conditional tags from forms (10:44 to 12:56).** A **y'all item** he's wanted "forever": add **tags to the job, customer, location or equipment** based on form answers. Examples: record the **filter size** on a tune-up form as a tag (for example "16x25x1") so the next technician brings the right filter; a **happy-call** form that tags "completed" or, if a manager callback is needed, a **red-X tag with an alert** to the manager; a location tag "bring dog treats" from a dog question.
- **Inventory (12:56 to 15:00).** **Inventory counts** (initiated in the office, performed in the inventory mobile app with barcode scanning) to correct drift; **units of measure** (for example a PVC "20 foot stick" with base unit foot; set on the material's inventory settings; used for purchasing with a primary vendor and default per vendor; **inventory still counts in the base unit**, so moving one stick reduces by 20 ft); **default warehouse per business unit** for purchase orders (Settings → Operations → Business Units).
- **Custom fields (15:00).** Dropdown limit raised to **1,000 options.**
- **Projects (15:12 to 17:34).** **Project portfolio** (Projects in the main nav; filter and search, edit columns, **save views and set a default**); **business unit toggle** for whether transactions must match a project's business unit; **bid status** to track open bids and unsold estimates; **project types** (Settings → Operations → Project Types) that control which sections show (for example hide task management on installs).
- **Thumbtack (17:34).** Receive and manage **Thumbtack booking requests** in ServiceTitan (setup in a knowledge base article).
- **Configurable services, Price Book Pro (17:52 to 19:52).** Mark a generic material (for example a two-handle chrome kitchen faucet) as **configurable**; when a service tied to it is added to an estimate, a fly-out offers specific materials (suggested by **Titan Intelligence**), "find more items," or skip to the generic one.
- **Customer specific pricing savings (19:52 to 21:10)** (commercial). New options to **show customer savings** (compare to another rate sheet) and **show new customers' potential savings** on invoices; requires the **new document template engine** and merge tags.
- **Rounding in dynamic pricing (21:10 to 22:11).** Round up or down to the nearest **$1, $10 or $100**, applied **after member pricing**, so the final discount may deviate slightly from the stated percentage (you must acknowledge it).
- **Commercial service agreements (22:11 to 23:48).** **Visit templates** (for example spring and fall: default window, job type, estimated labor and material, equipment types; Settings → Service Agreement Templates → Visit Templates, used in the scope-of-work step) and **setting the total agreement price directly** (or keep the markup and surcharge calculation).

## Timestamped walkthrough

- **0:25 Accounting** · **5:43 Dispatch Pro** · **8:38 Estimates** · **10:22 Payment statuses** · **10:44 Tags from forms** · **12:56 Inventory** · **15:00 Custom field dropdowns** · **15:12 Projects** · **17:34 Thumbtack** · **17:52 Configurable services** · **19:52 CSP savings** · **21:10 Dynamic pricing rounding** · **22:11 Commercial service agreements**

## Numbers (speaker's)

- Touchless sync about every **2 minutes**; export errors cut by **99.9%** (his claim); **1,000** custom field dropdown options; rounding to **$1, $10, $100**; SMS invoices targeted for release **69.3.**

## Tools and features mentioned

**ServiceTitan:** journal entries, touchless integration (QuickBooks Online, Intacct), accounting periods, accounting audit trail, Dispatch Pro (technician ranking, tags and skills), estimate notes, forms with conditional tags, inventory counts, units of measure, default warehouse, project portfolio, project types, bid status, Thumbtack, Price Book Pro (configurable services, dynamic pricing), customer specific pricing, document template engine, service agreement visit templates.

## Action checklist

1. **Plan your accounting move** (journal entries and touchless integration) and decide when to opt in.
2. **Use form-based tags** (filter size, callback flags, pets) to carry field knowledge to the next visit.
3. **Add estimate notes** for internal handoffs.
4. **Set up units of measure** for materials bought in different sizes than they are used.
5. **Tie skills to tags** (for example ladders) so Dispatch Pro doesn't mis-send.
6. **Use saved project views**, project types and bid status if you use projects.
7. **Test rounding** carefully against member discount percentages.

## Caveats

- Vendor-presenter overview; the accounting claims (99.9% fewer export errors) are the product team's. Rollout timing was staged. Written from narration without seeing the screen.

## Topic tags

tutorial, release-notes, release-69, spring-2024, accounting-reimagined, journal-entries, touchless-integration, accounting-periods, dispatch-pro, estimates, forms, conditional-tags, inventory, units-of-measure, projects, thumbtack, configurable-services, dynamic-pricing, service-agreements, 2024

## Value rating

**3 / 5.** A solid, well-chaptered release walkthrough; the form-tags tips and accounting overview are the reusable parts. Dated by nature.
