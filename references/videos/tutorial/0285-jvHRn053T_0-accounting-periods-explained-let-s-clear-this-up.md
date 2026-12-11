# Accounting Periods Explained | Let's Clear This Up!

- **Link:** https://www.youtube.com/watch?v=jvHRn053T_0
- **Uploaded:** 2024-11-21 · **Length:** 16:27 · **Views:** 2,345
- **Category:** Tutorial, ServiceTitan product explainer (Accounting: accounting periods, document-based vs touchless journal entry integration) · **Rank:** #285 · **Tier:** P2
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd". No uploader chapters.
- **How I watched it:** full transcript only (triage said MIXED, a screen share; I could not pull frames).
- **Age warning:** **November 2024.** He says several confusing behaviors would change in the **71.2 release** and the **spring 2025 release** (a "partially closed" status, a setting for whether exported documents lock, and a rollback of the auto-close default), so check the current product before acting.
- **Dollar-figure note:** the captions garble the write-off example ("$110,000 in AR"); the context shows the invoice is **$10,000.**

## Summary

Clears up confusion about **accounting periods,** which now exist **whether or not you use the "touchless journal entry" integration.** Periods let you **edit exported transactions (reopen a period)** while **locking history** so nobody can create **backdated transactions** that distort your financial statements. the presenter explains **why that matters** (with a bad-debt write-off example), **how periods behave on the document-based integration (confusingly: a transaction shows "period closed" when only that document is locked),** the **"open period" trick,** what happened to older **QuickBooks Desktop feature gates,** the **auto-close setting that will revert to default-off,** and **permissions.**

## What to take from it

- **Context (0:02 to 1:47).** There is now a **touchless journal entry integration** (changes sync in near real time; no exporting) and **journal-entry export** (instead of individual documents). With touchless sync, **accounting periods replace "exporting" as the way to lock transactions.** Periods also apply to **document-based** customers.
- **Benefits for document-based customers (1:47 to 3:04).** You can **edit transactions after export by reopening the period** (a long-requested feature), and you get protection against **historical-period changes.**
- **Why backdating is dangerous (3:04 to 6:33).** Example: a **$10,000** install in **October 2024** is booked as AR and revenue; the customer never pays, and in **March 2025** someone writes it off by creating a negative adjustment invoice **dated back to October 2024.** The October P&L absorbs the bad-debt expense, **March shows no expense,** balance sheets from October to March become inaccurate, **financials already shown to a bank change,** and the **tax write-off lands in the wrong year.** **Closed periods block this;** the right way is to **date the adjustment invoice when you decide to write it off.** Ops-minded users often don't realize these accounting effects.
- **How periods work on the document-based integration (6:33 to 8:42).** They mimic the old behavior: when a document is exported it shows **"accounting period closed"** and locks, but **the entire period isn't actually closed.** So the label can mean **the whole period is closed or just that document.** **A setting arriving in release 71.2** will let you choose whether exported documents lock; if you disable that, "open" will mean the whole period is open and exported transactions stay editable until you close the period.
- **Reopening a period (9:08 to 11:16).** In **Accounting, Accounting Periods tab,** a period (for example **November 2024**) may say **Open** even if some invoices are closed (**spring 2025 will show "partially closed"**). To edit an exported transaction, use the **kebab menu, Open Period** (nothing visibly changes, but the closed transactions become editable). **Only whole periods can be opened or closed, not individual documents;** reopening makes **all** invoices and payments in that month editable until you close it again.
- **Older feature gates (11:16 to 12:33).** **QuickBooks Desktop "export transaction updates"** still works (with the **sync button**) but you must **open the period first.** The **"allow exporting of exported data"** gate is **replaced** by accounting periods.
- **Auto-close setting (12:33 to 14:15).** Settings, Accounting, Accounting Periods, **Auto-close:** previously defaulted **on** for many; it is being **rolled back to off by default** (except if you changed the auto-close date to earlier than the 28th). If you want auto-close, **turn it back on.** the presenter (as "a friend") recommends **leaving auto-close on;** otherwise periods stay open and you're exposed to backdating. If you need to edit **month-old** transactions regularly, treat that as **an operational red flag.**
- **Permissions (14:41 to 15:06).** There are permissions to **open and close periods;** limit them to a few people.
- **Recap (15:06 to 15:57).** Document-based users gain **editable exported transactions** and **protection from historical changes;** gated-feature users gain **locking control** (you can edit some periods but not others).

## Timestamped walkthrough

- **0:02 Why this video** · **3:04 Backdating example** · **6:33 Document-based behavior** · **9:08 The accounting periods screen** · **11:16 Older feature gates** · **12:33 Auto-close setting change** · **14:41 Permissions** · **15:06 Recap**

## Numbers (speaker's)

- Example **$10,000** invoice (October 2024) written off in **March 2025;** auto-close date default **28th;** releases mentioned: **71.2** and **spring 2025.**

## Tools and features mentioned

ServiceTitan **Accounting > Accounting Periods tab (Open/Close Period),** **touchless journal entry integration,** document-based integration, QuickBooks Desktop feature gates (**export transaction updates, allow exporting of exported data**), **Settings > Accounting > Accounting Periods (auto-close),** accounting-period permissions.

## Action checklist

1. **Check Settings, Accounting, Accounting Periods and turn Auto-close on** if you want it (the default may revert to off).
2. **Restrict open/close permissions** to finance staff.
3. **Train staff to date write-offs and adjustments today,** never backdate.
4. **To edit an exported transaction, reopen the period, make the change, then close it.**
5. **If you rely on QuickBooks Desktop sync,** open the period first.
6. **Review the 71.2 and spring 2025 release notes** for the behavior changes mentioned.

## Caveats

- Explicitly time-bound: several quirks were "going to change." The write-off example is illustrative (not tax advice). Captions garble one dollar figure.

## Topic tags

tutorial, servicetitan, accounting, accounting-periods, journal-entries, touchless-integration, quickbooks-desktop, close-the-books, backdating, permissions, auto-close, financial-controls, 2024

## Value rating

**4 / 5.** Clear, practical explanation of why period controls matter and how to use them, with a memorable write-off example; some behavior has since changed.
