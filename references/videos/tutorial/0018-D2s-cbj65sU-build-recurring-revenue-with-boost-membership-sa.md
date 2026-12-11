# Build recurring revenue with Boost Membership Sales in ServiceTitan

- **Link:** https://www.youtube.com/watch?v=D2s-cbj65sU
- **Uploaded:** 2026-04-03 · **Length:** 21:10 · **Views:** 419
- **Category:** Tutorial, "Todd Tune-Up" series (TitanAdvisor feature walkthrough) · **Rank:** #18 · **Tier:** P1
- **Speakers (as stated):** "Crystal," program facilitator at ServiceTitan (solo presenter)
- **How I watched it:** whole transcript (auto-captions, English). The presenter narrates every screen as she clicks ("let's pop into…"), so the settings paths and fields are all spoken; I did not review frames for this one.

## Summary

A 10-step TitanAdvisor checklist for getting **Boost Membership Sales** fully and correctly configured, with the success criterion for each step, where each setting lives in ServiceTitan, and the usage target that earns the points. Roughly half the checklist is about **deferred revenue accounting** (billing templates, plus and minus invoice items, general-ledger mapping, the "first visit complete" trap), which is where most membership setups quietly go wrong.

## What to take from it

- **Where to find it:** rocket-ship icon → Lead generation → Acceleration → **Boost Membership Sales** card (required to leave the Launch stage; worth **9 points** in total; the presenter says the usage tier below earns 2 or 4 of them and does not split out the rest) (0:58 to 1:48).
- **Why memberships:** smooths seasonal revenue, raises business valuation, keeps technicians busy in shoulder seasons; moves leads, revenue and average ticket (0:05 to 0:58).
- **The 10 setup steps and each success criterion:**
  1. **Add tags to membership types** (1:48 to 3:07). The tag auto-applies to the customer and location when sold, so a technician sees "Gold member" on the mobile app before knocking. Settings → search "membership" → Membership Types → edit → Basics → Tags. *Success: at least 50% of active membership types have a tag.*
  2. **Create duration and billing options** (3:07 to 4:53). Do not create separate types for "Gold monthly" and "Gold annual"; one type can hold an **ongoing monthly** option and a **fixed 12-month, billed upfront** option. Basics → Duration and billing. The customer chooses at sale (customer profile → Add membership → Sell membership → business unit → sales task → duration and billing). *Success: every active type has at least one option.*
  3. **Set membership discounts** (4:53 to 7:03). Three ways: a flat percentage on all services, by business unit, or by category (Basics → Discount tab). Alternatively set **member pricing per item in the price book** (a "member pricing" column on the Materials tab). If both exist, ServiceTitan applies the **greater** discount, not both. *Success: all active types have a discount, or the price book has service items with member pricing.*
  4. **Create a new sales task** (7:03 to 9:45). A membership cannot be sold as a generic line item; you need a specific **price book service item** that, when added to an invoice, **creates and activates** the membership. Settings: membership type → step 2, Billing → New sales task. Price-book checks for that item: a clear name that tells sale from renewal from billing, a description everyone understands, a **liability GL account**, a **category** (otherwise technicians cannot sell it from the mobile app), and the **Workflow tab set to create and activate the membership**. *Success: at least 90% of active types have a sales task.*
  5. **Create a billing template** (9:45 to 11:54). The engine that generates recurring invoices (bulk-bill hundreds in minutes). The task on it represents the **installment, not the sale**. In the example the price is **$0** because the price comes from the membership pricing table. Its price-book Workflow must be **"do nothing"** (it must not create, activate or renew). *Success: all active types have recurring billing with a template, and none of its tasks sell or renew the membership.*
  6. **Review billing templates for deferred revenue** (11:54 to 13:10). If you recognize revenue when service is performed, billing tasks are only for collecting cash and must not retrigger a new membership start date. **Pro tip: run the "Incorrect deferred revenue billing templates" report.**
  7. **Set up recurring services for deferred revenue** (13:10 to 15:17). The visit's invoice template needs **two tasks**: a **negative** amount linked to your **liability GL account** (pulls money from the bucket) and an equal **positive** amount linked to an **income GL account** (recognizes it). The customer's invoice nets to zero while the books move the money. In the demo they are a $1 positive "member visit" and a −$1 "membership savings", both with Workflow "do nothing", each with a GL account and a category. Path: membership type → step 3, Recurrences → Add recurring → edit existing service → invoice template. *Success: all deferred types have invoice templates with matching plus/minus items linked to GL accounts.*
  8. **Review invoice templates for active memberships** (15:17 to 16:09). Double-check step 7: positive item hits income, negative item hits liability. If both hit income, or both hit liability, the books are wrong. **Pro tip: run the "Incorrect GL setup for recurring services" report.**
  9. **Deferred sales and renewal revenue** (16:09 to 16:59). A sold membership is a liability until earned, so the **sales task and renewal task** must map to the deferred revenue liability account, not income. *Success: sale, renewal and billing tasks are all linked to liability GL accounts.*
  10. **Audit location recurring services** (16:59 to 18:18). On the recurring service, scheduling settings has a **"First visit already complete"** checkbox; for deferred-revenue memberships, **do not select it** or ServiceTitan may skip revenue recognition on the first visit. *Success: none of your active deferred-revenue memberships have recurring services with it checked.* **Pro tip: run the "Incorrect location recurring services marked as first visit complete" report.**
- **How the usage points are earned** (18:18 to 18:45): measured as the **percent of invoices with a membership sales task on jobs completed by non-members in the past 30 days**; **over 10% earns 2 points, over 20% earns 4**.
- **Bonus: Titan Exchange dashboard** (18:45 to 20:27): Settings → Titan Exchange → Networks (subscribe to residential, commercial or construction) → Library → Dashboards → search "membership" → tick it and **Pull**. The **membership dashboard** then shows growth, retention, service events completed, sales conversions and the **value of your membership customers**.

## Timestamped walkthrough

- **0:05 Intro, why memberships, KPIs affected.**
- **0:58 Finding the TitanAdvisor card.**
- **1:48 Steps 1 to 3: tags, duration and billing, discounts.**
- **7:03 Step 4: sales task.**
- **9:45 Steps 5 and 6: billing template, deferred-revenue billing review.**
- **13:10 Steps 7 and 8: recurring services and invoice template GL check.**
- **16:09 Step 9: deferred sales and renewal revenue.**
- **16:59 Step 10: first-visit-complete audit.**
- **18:18 Usage points; Titan Exchange membership dashboard.**

## Numbers (speaker's)

- 10 setup items; 9 points for the feature; 2 points above 10% and 4 above 20% of non-member invoices with a membership sales task (past 30 days).
- Success thresholds: 50% of types tagged; 90% of types with a sales task; 100% for the rest.
- Demo amounts: $0 billing task; +$1 and −$1 recurring-visit items.

## Tools and features mentioned

TitanAdvisor (Titan Advisor), membership types, tags, duration and billing options, membership discount table, price book member pricing, sales/renewal/billing tasks, workflow tab, billing templates, recurring services and invoice templates, GL accounts (liability and income), three recurring-revenue reports, Titan Exchange (networks, library, dashboards), field mobile app.

## Action checklist

1. Run the three reports (incorrect deferred revenue billing templates, incorrect GL setup for recurring services, incorrect location recurring services marked first visit complete) and fix what they list.
2. For each membership type: add a tag, define duration and billing options, set a discount or member pricing, and attach a sales task.
3. Confirm each sales and renewal task is on the liability GL account with Workflow set to create/activate; confirm billing tasks use "do nothing".
4. For deferred revenue: build the plus/minus invoice template pair (income vs. liability) and uncheck "first visit already complete".
5. Pull the membership dashboard from Titan Exchange and watch retention and value of members.
6. Train CSRs and technicians to add the sales task on every non-member job to reach the usage target.

## Caveats

- April 2026 release of TitanAdvisor; point values, step names and report names may change.
- Accounting advice is the presenter's setup guidance for ServiceTitan, not tax or accounting advice; check with your accountant on deferred revenue treatment.
- Screen paths are as narrated; I did not verify them frame by frame.
- Captions are auto-generated; the sample membership "Ignite" appears with some spelling noise.

## Topic tags

memberships, recurring-revenue, deferred-revenue, titanadvisor, billing-templates, price-book, gl-accounts, recurring-services, titan-exchange, reports

## Value rating

**5 / 5.** A complete, ordered configuration checklist with success criteria and diagnostic reports; the deferred-revenue steps alone prevent costly accounting mistakes.
