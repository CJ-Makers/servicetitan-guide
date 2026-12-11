# Release #61 | ServiceTitan Release Notes Overview

- **Link:** https://www.youtube.com/watch?v=NsKCDNxa-mc
- **Uploaded:** 2022-07-26 · **Length:** 16:09 · **Views:** 3,612
- **Category:** Tutorial (release notes) · **Rank:** #485 · **Tier:** P3
- **Speakers (as stated):** **(name omitted),** "the Blue Collar Nerd".
- **How I watched it:** full transcript only (triage said VISUAL-LED with cue times 0:44 to 11:35 for the returns page, merge tool and attachment picker; frames could not be downloaded, so descriptions follow his narration and no screens were checked). Uploader chapters (with a cowboy-hat marker for "Y'all" items) match the spoken order.
- **Age warning:** **July 2022 release;** several features have since evolved, and the support-hours note was effective **July 25, 2022.** Names of thanked community members and customer companies are omitted.
- **Caption quality:** machine-generated, clean ("y'all" sometimes appears as "yaw").

## Summary

A broad release with **expanded returns** (statuses and return types), a **customer and location merge** audit trail with **undo,** **conditional logic in forms,** a **thumbnail picker for email attachments,** and **alerts for technician forms.** Smaller wins include **equipment links on mobile estimates,** **materials in item groups,** **inline job editing,** **tasks on projects,** **flexible overtime** (now ungated), **consume-on-transfer** inventory, plainer **error messages** and **later support hours.** Items built from customer requests are flagged **"Y'all"** (a "baby Y'all" for a partial fix).

## What to take from it

- **Returns (0:04 to 2:11).** Returns now have statuses **pending, returned and credit received** (not just created or canceled), quick filters, a full filter list and a search bar. A return is created as **pending,** moves to **returned** when items go back to the vendor, and to **credit received** once the vendor credit is confirmed; it appears on the **accounting page for export only in the credit-received state.** New **return types** (Settings): **requisition,** **return to vendor** and **auto-receive vendor credit,** plus your own. The **auto-receive** type (setting on the type) moves returns straight to credit received, which is **how it worked before.** Pick the type when creating a return and move it through statuses from the **Actions** menu.
- **Customer and location merge (2:11 to 3:28).** Clearer wording, an **audit trail** (who merged what and when) and an **"undo merge"** button (open the deactivated entity from the audit trail). Merges appear in the audit trail, but **undoing a merge does not yet.** Still unsolved ("baby Y'all"): **same-name customers can't be told apart in the merge tool,** so rename one first if it matters which is kept.
- **Recurring SMS tag (3:28 to 3:54).** Replies to **recurring maintenance SMS campaigns** (memberships) now carry a **"recurring" tag,** so you know the source of the thread.
- **Conditional logic in forms (3:54 to 5:11).** Show or hide **sections or questions** based on earlier answers (for example an HVAC inspection with **gas, electric or dual-fuel** branches). It consolidates forms, keeps them uncluttered and gathers only relevant data. Linked video; **prebuilt forms** are in **Titan Exchange > ServiceTitan best practices network** (search "conditional logic").
- **Email attachments (5:11 to 6:27).** A single **"Attach files"** button opens a picker with **thumbnails,** **filters (uploader, upload date, file type),** select/deselect all, hover-to-download and an **expanded viewer** with navigation and selection. The idea had **130 community votes.**
- **Technician-form alerts (6:27 to 7:20).** Non-job **technician forms** (van inspections, safety-meeting attendance) now support alerts: in *Settings > Alerts,* "completed form on job" is renamed **"completed forms"** with an option for non-job technician forms.
- **Marketing Pro Ads (7:20 to 7:56).** Ties **Google Ads and Google Analytics** to ServiceTitan and adds **dynamic number insertion** so you can see which **PPC campaign** drove each call; separate video.
- **Accounting (7:56 to 8:58).** **Export transaction updates** (edit exported jobs and invoices, then sync to **QuickBooks Desktop**) is now **on by default** for QuickBooks Desktop users, but the **permission stays off by default** ("you don't want just anybody changing exported invoices").
- **Community (8:58 to 9:25).** **Titan Advisor points** for visiting the community.
- **Equipment (9:25 to 10:27).** Link a **service or material to equipment on a mobile estimate** (**"Select equipment to service,"** pick existing or **add new**); the link carries to the **invoice** when sold, consistent with the "estimate first" best practice.
- **Estimates (10:27 to 11:10).** **Materials can now go in item groups** (previously only services and equipment); a "baby Y'all" for a niche limitation.
- **Jobs (11:10 to 12:04).** **Edit service location, bill-to and job summary inline** with the pencil icon; the summary gets **formatting** (bold, italic, underline, numbered and bulleted lists).
- **Tasks on projects (12:04 to 12:26).** Add tasks from **Actions > Add task** or **Log task** above a new **task table** on the project.
- **Schedule Assistant (12:26 to 12:53).** Sort results by **first technician available** instead of least additional drive time.
- **Flexible overtime (12:53 to 13:49).** Custom rules based on **hours per day, hours per week, consecutive days within a work week,** or **specific hours of the day,** optionally limited to certain days; **previously gated, now available to everyone.** Check with a professional on federal and state rules.
- **Consume on transfer (13:49 to 14:22).** A **materials setting** to consume an item when transferred to a truck, ideal for consumables (for example a box of PVC elbows) you'd rather just reorder than track down to the last piece.
- **Error messages (14:22 to 14:57).** Technical **database and connection errors** now explain **why** and **what to do** in plain English.
- **Support hours (14:57 to 15:11).** Effective **July 25:** Monday to Friday support stays open until **6 p.m. Pacific** (was 5 p.m.); **Saturday 5 a.m. to 4 p.m. Pacific** unchanged.
- **Sign-off (15:11 to 16:09).** Asks viewers to spread the word about the **Y'all** program and to comment on what to cover next.

## Timestamped walkthrough

- **0:12 Returns** · **2:01 Merge improvements** · **3:18 Recurring SMS tag** · **3:38 Conditional logic in forms** · **5:54 Attachment picker** · **6:26 Technician form alerts** · **7:26 Marketing Pro Ads** · **7:56 Accounting** · **9:25 Equipment** · **10:27 Estimates** · **11:21 Jobs** · **12:04 Tasks on projects** · **12:26 Schedule Assistant** · **12:53 Flexible overtime** · **13:49 Consume on transfer** · **14:22 Error messages** · **14:57 Support hours**

## Numbers (speaker's)

- **3** return statuses; **3** premade return types; **130** community votes on the attachment picker; support to **6 p.m. Pacific** from **July 25;** no performance data.

## Tools and features mentioned

**Returns and return types,** **customer/location merge audit trail and undo,** **recurring SMS tag,** **conditional logic forms (Titan Exchange templates),** **attach-files picker,** **technician forms and alerts,** **Marketing Pro Ads (dynamic number insertion),** **export transaction updates (QuickBooks Desktop),** **Titan Advisor points,** **equipment links on estimates,** **item groups,** **inline job editing,** **project tasks,** **Schedule Assistant sort,** **flexible overtime,** **consume on transfer.**

## Action checklist

1. Choose a **return type** (use auto-receive to keep the old behavior).
2. Use the **merge audit trail** and know **undo** exists.
3. Build **conditional-logic forms** or import the Titan Exchange ones.
4. Set **alerts for technician forms** that matter (van inspections).
5. Link **equipment on estimates** so history flows to invoices.
6. Review **flexible overtime** if you avoided ServiceTitan payroll.
7. Turn on **consume on transfer** for consumables.

## Caveats

- Dated July 2022; a visual-led tour whose screens weren't checked; some features were plan- or permission-dependent.

## Topic tags

servicetitan, release-notes, returns, merge, conditional-logic-forms, attachments, technician-forms, flexible-overtime, equipment, inventory, quickbooks-desktop, tutorial, 2022

## Value rating

**3 / 5.** A dense, well-organized release tour with several genuinely useful changes (returns, forms logic, attachments); dated and visual-led.
