# Issuing Refunds Just Got Easier! ST-51 Refund Update

- **Link:** https://www.youtube.com/watch?v=ZdXNIHhnZOE
- **Uploaded:** 2021-03-15 · **Length:** 9:44 · **Views:** 5,818
- **Category:** Tutorial (release feature: automated refund workflow) · **Rank:** #521 · **Tier:** P3
- **Speakers (as stated):** **(name omitted),** "the Blue Collar Nerd".
- **How I watched it:** full transcript only (triage said MIXED with cue times 1:05, 2:49 and 5:54; frames could not be downloaded, so the screens follow his narration and no screens were checked). The uploader's chapters (0:29 setup, 2:39 issue a refund, 6:05 refund a customer credit, 7:12 refund permissions) match.
- **Age warning:** **March 2021 (release 51).** The sales-tax limitation he describes was "being worked on," so it may have changed; check current help articles.
- **Caption quality:** machine-generated, clean.

## Summary

A step-by-step look at the **optional automated refunds workflow:** how to **set it up** (refund price book tasks, negative payment types, GL accounts), how to **refund from an invoice** versus **from a customer credit,** what each **refund reason** does to your books and the **permissions and sales-tax caveat.**

## What to take from it

- **What it does (0:01 to 0:26).** Optional, in **Settings,** **off by default.** It **automates the ServiceTitan tasks needed to keep books accurate** when you refund: **negative refund tasks** and **negative payments.**
- **Setup (0:26 to 2:33).** Go to **Settings, search "payment collections"** (under Invoicing); **payment collections must be on first.** Toggle **Automated refunds workflow,** then:
  - **Refund price book tasks** for the two reasons (**customer complaint** and **billing error**): pick existing tasks or use the **ServiceTitan defaults** link (one task used for both is common). Map to a **GL account;** a **dedicated refund income GL** is recommended.
  - **Negative payment types:** pick existing ones or use defaults. Map the **credit-card** type to a **bank (asset) GL** and **check** to a **liability GL** (ideally a "refunds liability" account; his sample account lacked one, "don't do what I'm doing"). Save.
- **Refund from an invoice (2:33 to 6:00).** Click the **circular-arrow refund icon** next to an **applied payment.** In the flyout:
  - **Reason matters.** **Customer complaint on a completed job** creates a **negative payment** and a **new invoice with negative refund tasks** (to reverse the tasks). **Deposit taken on a canceled job** creates **only a negative payment** (no tasks to negate). **Other** behaves like the deposit case, so **any task reversal must be done manually.**
  - **Amount:** a flat dollar amount, a percentage, or tied to **specific invoice items** (entire task, specific amount or percentage).
  - **Method:** **cut a check in the accounting software** or **process a card refund outside ServiceTitan;** with **ServiceTitan Payments** you can process the card refund inside.
  - **Review screen:** shows a **negative check payment** (exports as a **journal entry**) and a **negative adjustment invoice** (exports as a **credit memo**) and why. Click **Process Refund;** a **"refunded"** tag appears on the payment and the **job audit trail** records everything.
- **Refund a customer credit (6:00 to 7:12).** For credits not applied to an invoice (for example deposits), use the **customer page > Available Credits >** three-dot menu **> Refund payment.** Fewer reasons are offered; a **refunded** tag appears.
- **Why use the customer page for credits (7:16 to 7:42).** If you start from the invoice, ServiceTitan **pulls from applied payments first,** touching completed-task payments before the credit, which is not what you want when only refunding a deposit.
- **Permissions (7:42 to 8:34).** Needs **refund transaction** and **create payment refund;** since refunds have accounting impact, limit to **a few people with accounting know-how.**
- **Sales-tax caveat (8:34 to 8:59).** At the time, **configured sales tax was added on top of the number you enter.** To refund $100 with 7% tax you would **enter $93** and the extra $7 is added automatically.

## Timestamped walkthrough

- **0:29 Setup** · **2:33 Refund from an invoice** · **3:24 What "Other" does** · **4:16 Amount and method** · **5:08 Review screen** · **6:00 Refund a customer credit** · **7:42 Permissions** · **8:34 Sales-tax caveat**

## Numbers (speaker's)

- Sales-tax example: **$100** refund at **7%** means entering **$93.**

## Tools and features mentioned

**Automated refunds workflow (release 51),** **payment collections (prerequisite),** **refund price book tasks and negative payment types,** **GL account mapping,** **refund flyout and review screen,** **job audit trail,** **refund permissions,** **ServiceTitan Payments.**

## Action checklist

1. **Turn on payment collections, then the automated refunds workflow.**
2. **Map refund tasks and negative payment types to the right GLs.**
3. **Pick the correct refund reason** (it changes the entries).
4. **Refund unapplied deposits from the customer page.**
5. **Restrict refund permissions** to accounting-savvy staff.
6. **Adjust the amount for sales tax** if the old behavior still applies.

## Caveats

- March 2021 behavior (especially sales tax); examples used a sample account; transcript-only.

## Topic tags

servicetitan, tutorial, refunds, payment-collections, accounting, gl-accounts, credit-memo, permissions, release-51, 2021

## Value rating

**3 / 5.** A thorough, well-explained accounting walkthrough, but the details are tied to a 2021 release.
