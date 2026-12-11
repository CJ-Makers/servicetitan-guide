# Release # 70 | Release Notes Overview Summer 2024

- **Link:** https://www.youtube.com/watch?v=PRk6Fzy8XiQ
- **Uploaded:** 2024-07-10 · **Length:** 22:14 · **Views:** 6,916
- **Category:** Tutorial / release notes (Summer 2024, ST-70) · **Rank:** #246 · **Tier:** P2
- **Speakers (as stated):** **(name omitted), "the Blue Collar Nerd"**, ServiceTitan product-education presenter, with his "y'all hat" gag for headline items.
- **How I watched it:** full transcript only (triage said VISUAL-LED; I could not pull frames, so the screens are from his narration). Chapters supplied by the uploader.
- **Age warning:** July 2024. Later releases changed several items.

## Summary

The Summer 2024 release. Headline ("y'all") items: the **accounting package** (touchless journal entry integration for Intacct and QuickBooks Online, journal entries, accounting periods, audit trail; briefly recapped and rolled out independently of the release), **Teams Management** for the dispatch board, **sold hours and estimated labor cost on office estimates**, **rich text in job summaries**, **SMS campaigns in Marketing Pro**, and **configurable services** for every price book. Also: Dispatch Pro tweaks, sync contact methods back, GoodLeap and ServiceChannel enhancements, suspended-membership alerts, service agreement improvements and purchase order assemblies.

## What to take from it

- **Accounting (0:29 to 1:56).** Not truly tied to the release; **rolling out slowly and separately**, so if you don't see it after ST-70 "nothing's wrong." Pieces: **touchless journal entry integration** for Intacct and QuickBooks Online (no manual batching, posting or exporting), **journal entries** (use ServiceTitan with any accounting software), **accounting periods** (control when invoices and payments can no longer be edited), and an enhanced **audit trail.** A separate deep-dive video exists.
- **Sync contact methods (1:56 to 4:15).** Editing a phone number or email that exists on several location or customer records now prompts which other records to update. It had been **rolled back from the winter release** because users who used **placeholder emails** (for example "no email" at a webmail address) blindly clicked the prompt and **propagated a real email across 100 customers.** Fixes: the boxes are **now unchecked by default**, and **contact info can be left blank**; his advice is to search for placeholder values and remove them.
- **Teams management (4:15 to 7:26).** Settings → Dispatch Board → **Teams Management.** Lists teams with technician counts and active or deactivated status; create, rename, expand and add technicians, assign **unassigned technicians** from a bottom row, **reorder teams** (move up and down, to top or bottom, multi-select) so the dispatch board order is controlled (no more asterisk-prefixed names), with an **audit trail.** The team field on the technician profile is now **grayed out** ("use teams management").
- **Dispatch Pro (7:26 to 10:11).** Date added to the **troubleshooter** (troubleshoot past jobs); an option to **not lock jobs until the technician is dispatched** (for all-day windows); a **redesigned setup checklist** with recommendations side by side with settings; a visible setting to match technicians **by zone, by business unit, or both** (**his advice: zones**, because a technician can be in many zones but only one business unit, and skills can narrow further; zones is the default); **custom technician start and end locations** instead of home address only.
- **Estimates (10:11 to 12:00).** Office-built estimates show **sold hours** (long requested) and **estimated labor cost** (inline editable; can be preset per price book service; totals on the estimate). Caveat: it was built for commercial **budget versus actuals**, so for residential it is a **manual back-of-the-napkin calculation** that does not touch job costing or payroll.
- **GoodLeap (12:00 to 12:26).** The financing flow is now **fully embedded in the mobile app** with the customer's name and address pre-filled. **ServiceChannel (12:26)**: all related actions managed in ServiceTitan (commercial).
- **Rich text in job summaries (12:38 to 13:24).** **Bold, italic, underline, bulleted and numbered lists** for CSR summaries (previously only possible with HTML).
- **SMS campaigns in Marketing Pro (13:24 to 14:03).** Promotional texts (not only appointment reminders) with audience building; **5,000 messages a month free**, then a small fraction of a cent per message; the cost is shown before launch.
- **Suspended membership alert (14:03 to 14:36).** An alert pops up when booking a **recurring service event tied to a suspended membership.**
- **Configurable services (14:36 to 19:32).** Now for **everyone, with or without Price Book Pro.** One service (for example "remove and replace capacitor") can be linked to a **generic configurable material** with all real SKU variations (enable on the material's Configurable material tab, add variations; inline-editable). When building an estimate (office or mobile), a fly-out asks which specific material; **dynamic pricing follows the exact material's cost** (or the default's, by a setting), and the chosen variation is **appended to the description.** Pro adds **Titan Intelligence continuous learning** so mapping is automated. The settings cog on the Materials tab controls **"Find more"** (search the whole price book) and **appending the variation name.**
- **Service agreements (19:32 to 20:48)** (commercial; residential uses memberships). Add **specific price book materials and services** to a visit to calculate labor and material cost (shown in the customer-facing agreement and prepopulating the invoice); **adjustment invoices** for deferred revenue changes through a form; **customer PO numbers** on agreements flow to invoices; **annual billing cadence** for multi-year agreements.
- **Assemblies for POs (20:48 to 21:19).** Group commonly used materials into an **assembly** (Settings → Inventory and Templates, next to Stock list) and add it to a purchase order in one step.

## Timestamped walkthrough

- **0:29 Accounting** · **1:56 Sync contact methods** · **4:15 Teams management** · **7:26 Dispatch Pro** · **10:11 Estimates** · **12:00 GoodLeap** · **12:26 ServiceChannel** · **12:38 Text formatting** · **13:24 SMS campaigns** · **14:03 Suspended membership** · **14:36 Configurable services** · **19:32 Service agreements** · **20:48 Assemblies**

## Numbers (speaker's)

- **5,000** free SMS marketing messages per month; no other KPIs.

## Tools and features mentioned

**ServiceTitan:** touchless journal entry integration (Intacct, QuickBooks Online), journal entries, accounting periods, audit trail, contact methods sync, teams management, dispatch board, Dispatch Pro (troubleshooter, setup checklist, zone/BU assignment, start/end locations), estimates (sold hours, labor cost), budget versus actuals, GoodLeap, ServiceChannel, job summaries, Marketing Pro SMS campaigns, memberships, price book (configurable services and materials, dynamic pricing, Price Book Pro, Titan Intelligence), service agreements, purchase order assemblies.

## Action checklist

1. **Clean up placeholder emails and phones**, then use contact sync safely.
2. **Rebuild your dispatch teams** in Teams Management and order them.
3. **Switch Dispatch Pro assignment to zones** unless you have a reason not to; use skills to narrow.
4. **Use configurable services** for materials with many SKUs to shrink the price book.
5. **Try SMS promotions** in Marketing Pro (watch the 5,000 free message allowance).
6. **Use assemblies** for commonly stocked job kits on POs.
7. **Don't expect residential labor cost** on estimates to reflect real job costing.

## Caveats

- Vendor-presenter release overview; the accounting rollout is described as ongoing, and details may differ from today's product. Written from narration without seeing the screen.

## Topic tags

tutorial, release-notes, release-70, summer-2024, accounting, journal-entries, touchless-integration, teams-management, dispatch-board, dispatch-pro, estimates, sold-hours, configurable-services, price-book, sms-marketing, service-agreements, purchase-orders, assemblies, 2024

## Value rating

**3 / 5.** A dense and practical release overview (Teams Management, configurable services and Dispatch Pro zone advice are the most reusable bits); dated by nature.
