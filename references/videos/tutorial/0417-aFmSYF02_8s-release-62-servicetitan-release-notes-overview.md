# Release #62 | ServiceTitan Release Notes Overview

- **Link:** https://www.youtube.com/watch?v=aFmSYF02_8s
- **Uploaded:** 2022-10-05 · **Length:** 23:32 · **Views:** 2,776
- **Category:** Tutorial / release notes (release 62, fall 2022) · **Rank:** #417 · **Tier:** P2
- **Speakers (as stated):** **(name omitted),** "the Blue Collar Nerd".
- **How I watched it:** full transcript only (triage said VISUAL-LED, a screen walk-through). **No frames were extracted;** the notes follow the narrator's description of each change, so screens and button positions are not described. Uploader chapters are by feature.
- **Age warning:** **October 2022.** Pricing and forms features have since evolved. Community members the narrator thanks by name are omitted.
- **Caption quality:** machine-generated, mostly clean (a few names garbled).

## Summary

Release 62 begins with a **long-awaited feature: automatic invoicing on job completion,** and also covers **dynamic pricing** and **client-specific pricing** in the price book, a **call-linking confirmation,** a **redesigned forms page** (with copy and export), **default GL accounts,** an **email delivery status report** and several small "Y'all" (You Asked, We Listened) fixes.

## What to take from it

- **Automatic invoicing (0:10 to 3:30).** Under **settings > invoicing > automatic invoicing,** choose which jobs get invoices sent automatically: **by job type, business unit or specific technicians.** **Excluded customers** are handled with a new automatically generated **"do not auto-send invoice" tag** on a customer, location or job. **Limitation:** if a customer has **multiple emails,** it sends to the **most recently added email;** the workaround is to remove and re-add the correct email so it's last. It had been one of the **most-voted ideas** in the community.
- **Membership setup (3:30 to 4:13).** The membership type and recurring-service pages were **reorganized and redesigned;** no new capabilities, an easier workflow.
- **Call linking confirmation (4:13 to 6:03).** When a CSR is on a call linked to a job and takes an action on a **different customer's account,** the call can **re-link** to the wrong account (worse with Phones Pro, which has no call bubbles to click). A **pop-up now warns and lets the user cancel the re-link.** **Optional;** turn it on in **settings > operations > job booking.**
- **Equipment custom fields (6:03 to 6:30).** In **settings > operations > custom fields,** check **installed equipment,** then **"show on specific equipment types"** to limit a field to certain types.
- **GL accounts (6:30 to 7:48).** A new **edit mode** (inline and bulk edits like the price book), **quick filters,** a **description** field and an **associations** field. **Default GL accounts** supply a standard starter set for new customers or when enabling features such as **automated refunds;** existing customers need take no action.
- **Dynamic pricing (7:48 to 9:29).** Define **pricing formulas by category;** the **price is calculated on the fly** whenever someone views it in the field or office, so it stays current when **material costs or billable hours change.** Modifiers include **add-on, after-hours or difficulty** and **pricing levels** (for example easy, medium, hard) that give technicians limited flexibility without full control of the price. Best for **flat-rate** companies. (Separate video exists.)
- **Client-specific pricing (9:29 to 10:17).** Similar, but built for **time-and-materials, commercial or new-construction companies** with **negotiated deals per client.** A new **"honor estimate" or "true T&M"** pricebook setting (18:59) decides whether the estimate's pricing or actual time and materials is billed. (Separate video exists.)
- **Email delivery status report (10:17 to 10:55).** A **central report of delivered or bounced** outbound ServiceTitan emails (instead of relying on alerts or record-by-record checks).
- **Internal notes field removed (10:55 to 13:06).** The old **"internal notes" text box on customer records** (a relic that did nothing useful) is gone; **existing contents were converted into regular customer notes** (which are already internal).
- **Opportunity follow-ups (13:06 to 14:01).** The **call, log follow-up and attach buttons** moved **above the audit trail** (no more scrolling).
- **Search default (14:01 to 15:24).** The default is now **customer,** and **your selection is sticky** (stays through navigation, refresh and sign-out), so you can set it to jobs or forms permanently.
- **Forms page redesign (15:24 to 18:03).** **Search that persists,** a **status column** (public, draft), a **triggers column** you can edit, **make-a-copy** and **export** (to a file, optionally with **triggers and conditional logic**) instead of copying code, a more visible **published or unpublished status** in the builder, and a **scroll-to-top** button.
- **Permissions and projects (18:03 to 18:59).** A new **"assign user roles"** permission lets people change an office employee's or technician's role **without editing individual permissions.** The **project page** supports **editing project info in place** and a **collapsible right panel** for custom fields.
- **Support (19:21).** **Emergency callback** after hours.
- **Purchasing and inventory (19:34 to 22:18).** **Email an inventory return to the vendor as a PDF** (marked sent); **bulk-add items to inventory templates;** **purchase order list checkboxes** no longer open the PO when you slightly miss (selections aren't cleared).
- **Call recording (22:18 to 22:43).** **Administrators can manage call-recording settings directly;** the narrator reminds you to **check local recording laws.**

## Timestamped walkthrough

- **0:10 Automatic invoicing** · **3:30 Membership setup** · **4:13 Call-link confirmation** · **6:03 Equipment custom fields** · **6:30 GL accounts** · **7:03 Default GL accounts** · **7:48 Dynamic pricing** · **9:29 Client-specific pricing** · **10:17 Email delivery report** · **10:55 Internal notes removed** · **13:06 Follow-up buttons** · **14:01 Search default** · **15:24 Forms page** · **18:03 Assign user roles** · **18:38 Project page** · **18:59 Honor estimate vs true T&M** · **19:21 Emergency callback** · **19:34 Inventory returns and templates** · **19:59 PO checkboxes** · **22:18 Call recording**

## Numbers (speaker's)

- No metrics; configuration details only.

## Tools and features mentioned

**Automatic invoicing,** do-not-auto-send tag, membership setup, **call-link confirmation,** custom fields, **GL accounts,** **dynamic and client-specific pricing,** email delivery status report, forms page and export, **assign user roles** permission, project page, call recording settings.

## Action checklist

1. **Set up automatic invoicing** (start with simple job types) and **tag exceptions** with "do not auto-send."
2. **Check customers with multiple emails** before turning it on.
3. **Turn on the call-linking confirmation.**
4. **Evaluate dynamic or client-specific pricing** for your price book.
5. **Use the email delivery report** to catch bounces.
6. **Copy and export forms** instead of copying code.
7. **Review local call-recording laws** before changing settings.

## Caveats

- A 2022 snapshot; transcript-only (no screen frames); pricing features were covered in separate, more detailed videos.

## Topic tags

tutorial, release-notes, release-62, 2022, automatic-invoicing, dynamic-pricing, client-specific-pricing, forms, gl-accounts, call-linking, email-delivery-report

## Value rating

**3 / 5.** Covers headline features (automatic invoicing, dynamic pricing) and many small improvements; dated and transcript-only.
