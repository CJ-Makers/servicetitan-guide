---
topic: invoicing-payments-financing
title: Invoicing, payments and financing
last_verified: 2026-12-10
newest_video_source: 2026-11-20
help_articles_checked: 32
---
# Invoicing, payments and financing

## Quick answers

1. **Can I edit or delete an invoice after it was exported to accounting?** No. Exported invoices are locked; correct them with an adjustment invoice (and a negative payment if money is involved). Invoices are never deleted: if not exported, cancel the job or edit the balance to $0. See "How to edit an invoice" and "How to fix an exported invoice or payment". [D]
2. **How do I refund a customer?** Turn on the automated refund workflow once (**Settings > Invoicing > Payment Collections**), then click the refund icon next to the payment on the invoice. See "How to set up and issue refunds". [D]
3. **How does a technician take a card with Tap to Pay?** Job > **Invoice** tab > **Pay** > **Tap to Pay**, customer signs and taps. The phone needs NFC and a passcode; iPads cannot do it directly. See "How to take Tap to Pay payments". [D]
4. **Is there a way to add a credit card surcharge automatically?** No. ServiceTitan has no automatic card-fee feature; the best you get is a default service that reminds you to add a fee by hand. Product advice from ServiceTitan is to price card costs into the price book instead. See "Best practices". [D][V:D9G0Mwv32Mw]
5. **How do I let customers pay online from the invoice email?** **Settings > Invoicing > Online Payments**, then put the `{OnlinePaymentLink}` token in your invoice email template. Needs ServiceTitan Payments. See "How to set up online payments and payment links". [D]
6. **How do I charge many customers' overdue balances at once?** **Accounting > AR Management**, filter **Payment on File = Yes**, select customers, **Actions > Charge Balance**. Needs ServiceTitan Payments and the Bulk charge statement balance permission. [D]
7. **Does ServiceTitan add late fees automatically?** No. You set interest on a payment term, then run **Charge interest** on overdue invoices yourself each time. [D]
8. **How do I send statements?** From the customer record (**Balance Due** section) one at a time, or **Accounting > AR Management > Actions** in bulk. [D]
9. **How do I offer financing?** Get a merchant account with a lender, then **Settings > Integrations > Financing > Add Account**, map plans to business units, and technicians use **Apply for financing** in the mobile app. See "How to set up and offer financing". [D]
10. **What if the first lender declines?** Offer a second look (TURNS waterfall): tap **Prequalify with TURNS Financing** after a decline. See "How to use second-look financing". [D]
11. **Why is member savings missing from an invoice?** Check the customer's **Show Member Savings** setting, an active membership on the job date, and that the invoice item allows membership discounts. See "How to make member savings show on invoices". [D]
12. **A check bounced. What do I do?** Record a negative payment through an adjustment invoice (or the automated refund workflow if you use it). See "How to record a returned (NSF) check". [D]
13. **How do I take a deposit?** Turn on the **Deposit Workflow** in **Settings > Invoicing > Payment Collections**; technicians collect deposits on the estimate, not the invoice. See "How to take and track deposits". [D]
14. **What should the first price a customer hears be?** A monthly payment, not the total. Every financing source here says to lead with it. See "Best practices". [D][V:Wo89V2ijREE]

**Contents:** What this covers; Before you start; Procedures (invoices, taking payments, refunds and corrections, deposits and reconciliation, collections and statements, financing, member savings, recurring billing); Best practices; Troubleshooting; Changed over time; Variants by business type; Related guides; Official docs; Sources; Unverified items.

## What this covers and who it is for

This guide covers creating, editing and branding invoices; taking payments (card, Tap to Pay, card reader, check, cash, ACH, Pay by Bank, payment links and QR codes, deposits); refunds and corrections to payments, including after export; accounts receivable, statements and late fees; consumer financing; and member savings on invoices. It is for office managers, bookkeepers, owners and technicians in any trade.

- **Plan and add-ons.** Invoicing and recording payments are core. Taking cards, ACH, online payment links, bulk charging and card refunds inside ServiceTitan all need **ServiceTitan Payments** (the integrated processor). ServiceTitan says its financing features are free and the only fees are the lender's merchant fees by plan (a vendor claim), but you need your own merchant account with each lender. [D][V:tAmm8Om2SoE][V:v_mv9V3lraA]
- **Support or your Customer Success Manager (CSM) must enable** many of these: the invoice feature configuration, Payment Collections, automated refunds, Deposit Workflow, online payments, Pay by Bank, bulk charging, the financing integration and Membership Renewal Protection. The official articles say "account configuration is required; contact Technical Support". [D]
- **Roles.** Office: administrators, accountants, bookkeepers, office employees. Field: technicians for payments and financing in the mobile app (called the Field Mobile App, FMA). Most of the powerful actions are permission-gated (see next section).

## Before you start

**Permissions (ask an administrator to set them for a person or a role).** Names as they appear in the official articles:

- **Invoices** permissions to work on invoices; **Set Tax Status by Invoice Item** to mark single items taxable. [D]
- **Payments** permissions to collect and apply payments; **Can Edit Payments** to unapply, delete or re-collect; **Create payment** and **Delete payment** to delete a payment. [D]
- **Create payment refund** for the automated refund workflow. [D] (A 2021 video also named **refund transaction**. [V:ZdXNIHhnZOE])
- **Unapply exported transactions (Payment Collections)** to unapply a payment that is already exported. [D]
- **Open Period** and **Close Period** to reopen or close an accounting period. [D]
- **View/Email Customer Statements**, **AR Management**, **Bulk charge statement balance**, and **Edit Email Setting** for statements and bulk charging. [D]
- Technicians: the roles need the mobile payment permissions; one large rollout found new permissions after app updates and recommends re-checking roles after each update. [V:DVyS8QY0AVk]
- Because refunds, unapplies and exported-payment edits change your books, give them to a few people with accounting know-how. [D][V:ZdXNIHhnZOE]

**Settings and data to have ready.**

- **Payment types** set up under **Settings > Invoicing > Payment and Invoice Types > Payment Types** (name, **Export as**, **Account**, **Attributes**, **Hide From Mobile**, **Active**). A payment type used to record non-processed checks or cash in the mobile app must have its **Attribute** set to **None**. [D]
- **Payment Collections** turned on (needed for the refund workflow and deposits) and **General Ledger (GL) accounts** synced from your accounting software so refund and deposit settings can map to them. [D]
- Your payment processor must be connected to the business units that will take cards (a business unit that is not connected is one listed cause of a missing Tap to Pay button). [D]
- **Payment terms** (**Settings > Invoicing > Payment Terms**) if you want invoice aging, net terms or interest. [D][V:UAyxdVhglsE]
- For financing: an active merchant account with at least one lender and your plan list. [D]

## Step-by-step procedures

### How to work with an invoice (find, add items, update details)

1. Search for the invoice. By default the invoice number equals the job number; click **Invoice Details** to enter your own number. [D]
2. Read the header: **Status** is **Pending**, **Posted** or **Exported**; **Invoice Date** is the date that drives most accounting reports (revenue is recorded then); **Batch** shows the batch number or **Unbatched**. [D]
3. Use the actions menu on the left: **Update invoice details**, **Collect and apply payment** (or **Add a payment**), add a service, material or equipment, **Add a discount or fee**, add a purchase order, add an estimate, **Adjust splits**, add a payroll adjustment, **Add an adjustment invoice**, run **Job costing**. [D]
4. To add a service: **Add a service**, enter the details, tick **Taxable** if needed (needs **Set Tax Status by Invoice Item**), **Save**. [D]
5. To change or remove an item: click the pencil or **X** on the row. If the job was booked from an estimate, a pop-up asks whether the work will be done on a later job; answer **Yes** to remove it and re-book from the estimate. [D]
6. To change the business unit: **Update invoice details > Business Unit > Save**. [D]

**What to know.** You cannot delete an invoice or move it to a different job. If you need several invoices for one job, create a Project. One invoice cannot cover multiple locations, except membership and project invoices. The **Bill To** customer and service location can be changed only until export. Membership sale and renewal invoices fill their own summary from the membership type. [D]

**Auto-sending invoices.** The office can set invoices to send automatically by business unit, job type or specific technicians; a "do not auto send invoice" tag on a job stops it, and the closeout screen shows "invoice will be sent to customer" when it will go out. (2022 walkthrough; the help center article is "Automatically email invoices".) [V:S9g0Ta1ap2k]

### How to edit an invoice after it is posted or exported

1. Find where the record is: **Pending** (edit directly), **Posted** (unpost the batch, fix, repost), **Exported** (cannot be edited), or in a **closed accounting period**. [D]
2. If edits are blocked and the invoice is not exported, the date is probably in a closed period. Go to **Accounting > Accounting Periods**, find the period, click **Actions > Open Period** (needs **Open Period**). Close it again when done (needs **Close Period**). Reopening does not unlock exported records; the period shows **Partially Closed**. [D]
3. For a **Posted** invoice: unpost the batch that contains it, correct the invoice, repost, export. [D]
4. For an **Exported** invoice: click **Add an adjustment invoice** and make the change there (extra items, negative quantities, a negative payment). Then make the same change in your accounting software so the two stay in sync. [D]
5. For invoices that were **bypassed** or **imported** (marked exported without being sent), see the official article on unlocking them; Support cannot unlock batches that were truly exported, so bypass the related invoice or payment instead. [D]

**Worked example from the official refund material.** A positive item on a refund adjustment invoice leaves the original invoice with a negative balance. To clear it, create another adjustment invoice on the refund adjustment invoice with a negative quantity, then unapply and reapply the payment on the first invoice. [D]

### How to brand invoices (business unit details and print templates)

*Business unit details (logo, header, legal wording):*

1. Run the report **Business unit best practices exceptions** to see gaps; "yes" means an item is missing, "0" means it is not. [V:GrtzGe69_Fg]
2. **Settings**, search "business units", open the unit, click **Edit**. [V:GrtzGe69_Fg]
3. Upload a **logo**; write an **invoice header** (business name, phone, or a thank-you line). [V:GrtzGe69_Fg]
4. Write the **customer authorization paragraph** and the **customer acknowledgement paragraph** using personalized tokens (customer name, total, service location address, terms and conditions, technician name) and check the preview. **Save.** [V:GrtzGe69_Fg]
5. Have your own legal wording reviewed; the sample wording is not legal advice. [V:GrtzGe69_Fg]

*Print templates (Template Manager):*

1. **Settings > Operations > Document Templates**. Pre-designed invoice templates cannot be edited. [D]
2. Search for one, **More > Make a copy**, name it and choose the **Template Type**, **Make a Copy**. [D]
3. **More > Edit**: change the name, **Template Details** (paper size, margins), and **Template Design** (components such as **Bill To**). A warning shows if a required component is missing. [D]
4. **Preview** to check, then **Save and Publish**. [D]
5. To make it the default (used for auto-sent invoices, bulk print and email, and the Customer Portal) set it as default in Template Manager or on an individual invoice. A default template cannot be removed; to change, create another and set it as default. [D]

Choosing a template when you print on an invoice overrides the default. Separate component guides exist for standard, project, consolidated and progress invoices and customer statements (see Official docs). [D]

### How to require an invoice summary

1. Pick the rule: a **job type** setting ("require an invoice summary to complete a job"), a technician **permission** (Invoicing: "invoice summary is required"), or a per-job edit. [V:eaIs2pnX1ug]
2. A job-type requirement overrides a technician whose permission is unchecked. Office users get an error on save if the summary is empty; technicians see a red mark and a completion task. [V:eaIs2pnX1ug][V:o0Ewlqb5_-A]

### How to collect a payment in the office

1. Open the invoice, customer record, sold estimate, project or **AR Management** row and click **Collect and apply payment**. [D]
2. Under **Payment Details** fill in **Payment Type**, **Amount**, **Date**, **Authorization Code** (card or ACH), **Check Number**, **Business Unit** (required if there is no invoice, so the money lands in the right bank account) and an optional **Memo**. [D]
3. Under **Apply Payment** choose **Apply to Invoice** (pick the invoices and **Amount Applied**; it cannot exceed the balance) or **Apply to Customer Profile** (saves it as a credit, for example a deposit). [D]
4. Without ServiceTitan Payments: click **Save & Batch** (pick an open batch) or **Save**. With ServiceTitan Payments: click **Charge & Batch** or **Charge**; the arrow next to it offers **Save & Batch without Charging**. [D]
5. For a card, enter owner name, number, CVC/CVV, expiration, ZIP and business unit; tick **Store card data for future payments** if you will reuse it. For ACH, enter the authorization method and proof, name on check, routing and account numbers (twice) and business unit. [D]

**What to know.** Credits can only be applied to invoices with a positive balance, not to other payments. A payment applied to a customer profile and exported is treated as a deposit and does not reduce accounts receivable. An invoice with an adjustment invoice netting it to $0 cannot take a payment. [D]

### How to take Tap to Pay payments in the field

1. On the technician's phone or NFC-enabled Android tablet, open the job and tap the **Invoice** tab (commercial: the **Work Order** tab). [D]
2. Scroll to **Payments** and tap **Pay**. [D]
3. On **Add Payment**, check the **Payment Amount**, pick the **Payment Type**, and select **Tap to Pay**. [D]
4. The customer reads the authorization, taps **Sign here**, signs, and the technician taps **Charge**. [D]
5. When the screen says it is ready, the customer holds a contactless card or phone (Apple Pay or Google Pay) against the technician's device. [D]
6. After approval tap **Close** (iOS) or **Done** (Android); the payment shows on the invoice. [D]

*First-time setup for each technician:* finish the on-screen tutorial and tap **Start accepting payments**. For Adyen processing accept the terms before the first customer: **Invoice > Pay > Tap to Pay > Continue**. Keep the phone away from other card readers when starting. [D]

*Requirements:* NFC, a device passcode or biometric, internet, not on a phone call, signed in to iCloud on iOS, and the job's business unit enabled for Tap to Pay. Adyen: iPhone XS or newer on iOS 18.4 or newer, or Android 12 or newer. TSYS: iOS 16.7 or newer, or Android 13 or newer. Overpayment is not supported with Adyen Tap to Pay. iPads are not supported because they lack NFC; NFC-enabled Android tablets are. [D]

*If the Tap to Pay button is missing:* sign out and back in; ask an administrator to confirm the processor is connected to the business unit; confirm NFC. On Android turn developer options off and set automatic date and time. On iOS a lock-screen passcode is required (error text includes "screenlock passcode" or "400"). If it persists, contact ServiceTitan's fintech support (possible incomplete onboarding). [D]

*Passcode rule (mandatory, release 76.3):* Adyen card reader and Tap to Pay sessions now require a device passcode; without one the technician sees "Set Up a Passcode to Use Tap-to-Pay". iOS: **Settings > Face ID & Passcode**; Android: **Settings > Security > Screen Lock**. [D]

### How to take Tap to Pay on a tablet without NFC (multi-device)

1. On the tablet, open the job, the **Invoice** tab, tap **Pay**, choose the full balance or another amount, and tap **Tap to Pay**. [V:I-vGDSB5Pco][V:kEykr-BFYtY]
2. A QR code with instructions appears; scan it with a second NFC-enabled phone (no separate ServiceTitan login on that phone). [V:I-vGDSB5Pco]
3. On the phone's payment screen tap **Tap to Pay** and finish the transaction. [V:I-vGDSB5Pco]
4. Back on the tablet tap **close** on the scan screen; the payment details refresh automatically. [V:I-vGDSB5Pco]

This was released in Summer 2025 and keeps the lower Tap to Pay fees. The current help article still says iPads are not supported and does not describe this flow, so confirm availability with Support (see Unverified items). [V:I-vGDSB5Pco][D]

### How to take card reader, manual-entry, cash and check payments

*Card reader:* the current help center covers **Adyen, BBPOS and ID TECH** readers for the mobile app. In a 2021 walkthrough of the Bluetooth reader: power on (blue LED means pairing), tap **Pay**, choose credit card, tap **Use swiper**, confirm the amount. The first connection took about 1.5 to 2 minutes (up to about 7 on weak internet), so have each technician pair before they are in front of a customer. Chip and contactless work; the mag stripe works only as a backup after three failed tries. [V:ubIZ2zxRj7s] Check the current pairing article for your reader model. [D]

*Manual (keyed) entry:* technicians can type the card number, expiration, CVV and billing ZIP; this works offline and the payment is queued until the phone is online. Tap to Pay and readers need an active connection. [D] Keyed cards take about 45 seconds to fully complete, so the technician should confirm the status before leaving. [V:QQOjPo38C5A]

*Record a check or cash without processing it (mobile):*

1. Open the **Invoice** tab (commercial: **Work Order**), scroll to **Payments**, tap **Pay**. [D]
2. Enter the **Payment Amount** and, recommended, a **Memo**. [D]
3. Choose the **Payment Type**: **Check** (then enter the **Check Number**) or **Cash**, or your office's third-party type. [D]
4. Tap **Pay**. This only records the payment; the office or the bank must still process a check. Works offline. Keep physical checks at least seven days after posting. [D]

*Check by ACH from the field:* a separate article, "Process payments through Automated Clearing House (ACH) in the ServiceTitan Field Mobile App", covers processing checks as ACH. [D, title only]

### How to set up online payments and payment links

1. **Optional first step:** **Settings > Invoicing > Payment and Invoice Types > Payment Types > Add** and create a type such as "Online Payments". [D]
2. **Settings > Invoicing > Online Payments.** An administrator must accept the legal terms the first time. [D]
3. Turn on **Enable Credit Card Payments**. Optional toggles: **Enable sending SMS payment links in desktop via ServiceTitan Office**; **Enable sending email invoice links in Mobile** (and **Also enable sending SMS payment links via Mobile**); **Allow partial payments**; **Hide individual line items**; **Let customers save credit cards in their Customer Portal**. [D]
4. Add emails to be notified on every payment; choose **Record payment item as**; edit **Payment link text** if you want; select the business units and customer type. [D]
5. **Settings > Invoicing > Email**: type `{OnlinePaymentLink}` once in the invoice email body, and again under the **Statement** tab for statement emails. The link appears whenever the invoice balance is above $0. [D]

**What to know.** Each link is unique to one invoice. Partial payments must be at least $1 and no more than the amount due. Payments show in the job's audit trail. [D] In the New Customer Portal (early access in Spring 2025) admins also choose accepted payment types and whether customers can save a card. [V:9cmCAZm_5wg] This setup is also a TitanAdvisor item (the measure was the share of residential invoices with a balance older than 5 days that were emailed with the link). [V:TZMMwTyLou4]

*QR code in the field:* **Pay > Choose payment type > Send invoice with payment link > Generate QR Code**; the customer scans it to reach the online payment screen. Needs ServiceTitan Payments; residential service; account configuration. [D]

*Pay by Bank:* **Settings > Invoicing > Online Payments**, turn on **Enable Pay-By-Bank Payments**, and optionally **Let customers save bank accounts in their customer portal**. Customers connect through a bank-link provider and see an error if funds are short, then can pay part or switch method. Needs account configuration; it helps avoid bounced checks. [D] Per ServiceTitan's payments lead it works only as a payment-link option and the linked account is stored for next time. [V:D9G0Mwv32Mw]

### How to take and track deposits

1. An administrator turns on the Deposit Workflow: **Settings > Invoicing > Payment Collections > Deposit Workflow = Active**, choose a **liability** GL account, **Save** (account configuration required; set up GL accounts first). [D]
2. The technician collects the deposit on the **Estimate** page (the button reads **Pay deposit**, not **Pay**); it goes to the customer's profile as credit, not to the invoice. [D][V:B11spT4YDlA]
3. The office can also use **Collect and apply payment** on the sold estimate, then **Apply to Customer Profile**. When the estimate is booked into a job, apply the credit to the new invoice. [D]
4. Exporting an unapplied payment treats it as a deposit: ServiceTitan debits undeposited funds and credits your liability account; when applied to the completed invoice it debits the liability and credits accounts receivable. [D]

A deposit without a task to balance it shows as a credit balance that looks like you owe a refund; the older manual method (a deposit item and liability account in QuickBooks Desktop) is the legacy alternative. [D]

### How to set up and issue refunds

*One-time setup (administrator):*

1. **Settings > Invoicing > Payment Collections** and toggle **Automated Refunds Workflow** to **Active**. Payment Collections must already be on. [D]
2. **Assign Service:** for each refund reason (**Customer Complaint**, **Billing Error**) pick a pricebook service and a GL account, or click "use ServiceTitan's default". [D]
3. **Assign Payment Type:** for each method (**Credit Card or ACH**, **Check**) pick a payment type and GL account (map checks to a liability account), or use the defaults. **Save.** [D]
4. The refund item should not be taxable; the default refund service is created with the taxable flag on, so open it in **Pricebook > View/Edit** and clear it if you do not want tax. [D]

*Issue a refund on a payment applied to an invoice* (needs **Create payment refund**):

1. Open the invoice and click the **Refund** icon next to the payment. [D]
2. Choose the **Refund Reason**. All reasons create a negative payment; **Customer Complaint** and **Billing Error** also create a negative adjustment invoice to reduce revenue; **Other** does not, so reverse items by hand if needed. [D]
3. Choose **Refund Amount**: a dollar amount or percentage, or specific **Invoice Item**s (non-inventory items only). [D]
4. Choose **Refund Method**: **Process through ServiceTitan** (only with ServiceTitan Payments), **Cut check in Accounting Software**, or **Process credit card refund outside of ServiceTitan**. [D]
5. **Save**, review the **Refund Record** (**Advanced Options** for a memo or refund date), **Save**, then **Process Refund** and refresh the page. [D]

*Refund an unapplied payment or credit (for example a deposit):* use the customer page, the available credit, the three-dot menu and **Refund payment** (2021 path); the current article "Refund an unapplied payment or customer credit" is the reference. Starting from an invoice pulls from applied payments first, which is why the customer page is preferred for deposits. [V:ZdXNIHhnZOE][D, title only]

**Things to know.** The refund invoice has an **R** after the original number and is not linked to the original, so print or email it separately; find it from the confirmation message, the job audit trail, job costing, or the customer's invoices. Refund amounts cannot be edited: delete the record and redo it (if it was already processed through ServiceTitan, recreate it as **Process credit card refund outside of ServiceTitan** so you do not refund twice; deleting a record does not reverse a card refund). Partial refunds of a payment spread over several invoices refund the invoice you started from first, then oldest to newest, as one refund. A refunded credit is no longer available to apply. The refunds FAQ says the workflow cannot be used for chargebacks, NSF or bank adjustments, yet the NSF article routes Payment Collections accounts through it (see Unverified items). [D]

### How to fix an exported invoice or payment

1. **Edit a payment before export.** A 2021 release added an edit pencil on a payment to change its amount and business unit; the presenter warned of accounting effects when a payment is split across invoices. [V:ppgZGY1Y2Gg] Exported payments are locked. [D]
2. **Move a payment to another invoice (not a refund).** Pending: **Unapply** and apply the credit elsewhere. Posted: unpost the batch first. Exported: allowed only with **Unapply exported transactions (Payment Collections)**, and you must update your accounting software too. [D]
3. **Reverse an exported payment or credit.** On the invoice click **Add an adjustment invoice**; add a placeholder task for the credit amount; on the original invoice click **Collect and apply payment**, apply the credit to the adjustment invoice, **Save**; on the adjustment invoice add a negative payment for the same amount (for example -100.00); remove the placeholder task and **Save**. If the credit does not appear, first unapply the payment so it becomes available credit. [D]
4. **Payment still prints on the invoice.** Create a placeholder no-charge job, move the payment there with **Unapply Payment** and reapply, remove the placeholder task and close the job. [D]
5. Typical error: "Payments that are posted or exported cannot be deleted." That is the signal to use an adjustment invoice, not a delete. [D]

### How to record a returned (NSF) check

1. If you use Payment Collections, you must have the automated refund workflow enabled and record the return through it. [D]
2. Without it, create a payment type once: **Settings**, name it **NSF Check**, **Export as = Journal Entry**, **Account** = your bank account, **Attributes = None**. [D]
3. On the invoice that the check paid (payment **Posted** or **Exported**), click **Add an adjustment invoice**, add a negative payment for the check amount with the **NSF Check** type, and add a memo (check number, reason). **Save.** The invoice shows a balance again. [D]
4. Optional fee: add a "Returned Check Fee" pricebook service on the adjustment invoice. When the customer pays again, apply the replacement payment. [D]
5. Do not use the **Bounced Check** button in QuickBooks; it duplicates the journal entry. [D]

### How to review payments, make bank deposits and batch

1. **Accounting > Customer Payments** has four tabs: **Payment Status** (Failed, Pending, Success for the last 30 days), **Applied Status**, **Refund Status** and **Ungrouped Payments** (successful payments not yet in a bank deposit). Filters and columns save per user. Without ServiceTitan Payments all payments show as successful. [D]
2. Create a bank account once: **Settings > Accounting > General Ledger Accounts > Add GL Account**, **Type** = Asset, **Sub-type** = Bank (the deposit-workflow article places the same screen under **Settings > Operations**; searching Settings for "General Ledger Accounts" finds it either way). [D]
3. **Accounting > Bank Deposits > Create Deposit**: **Deposit Name**, **Bank Account**, **Deposit Date**, **Post Date** (all required; the post date must be in an open period). [D]
4. Add payments to the deposit, open it, and use **Actions > Create Batch** to put every payment in a new batch for export. [D]
5. Presenter advice from 2023: pending card payments should clear in about one to three days; check failed and long-pending payments weekly; keep invoices and bills on **daily** auto-batching, group payments manually so batches match bank deposits (**Settings > accounting > autobatching**); a deposit can sit in only one batch. [V:UAyxdVhglsE]

### How to send customer statements

1. Open the customer record, go to **Balance Due**, and click **Print** or **Mail**; or **More > Statement Actions > Print Statement** or **Email Statement**. On a location record use **More > Print Statement** or **Email Statement**. [D]
2. Two types exist: **As Of Date** (outstanding items as of a date) and **Balance Forward** (a period plus a carried balance). [D]
3. Emailing: fill in the **From** name. In the bulk **Email Statements** window (AR Management) customers without an email address are highlighted in red. The email template is editable (**Edit Email Setting** permission). [D]
4. To limit how often bulk statements go out: **Settings > Invoicing > Customer Statement > Statement Send Frequency** (weeks). [D]
5. Statements cannot be sent by business unit from the customer record; use bulk actions in **Accounting > Invoices** and filter by business unit. [D]

### How to work accounts receivable and collect balances

1. **Accounting > AR Management.** Filter by **Date Range** (leave **From** blank), **Business Unit**, **Customer Type**, **Min Days Past Due**, **Payment on File**, **Email Preference** and **Status**. Only posted and exported invoices appear; a pending invoice will not show until posted. [D]
2. Act on one row (receive a payment, email or print a statement) or select several and use **Actions**: **Email Statements** (optional **Attach copy of the invoice(s)**, **Preview**, **Send**), **Print Statements**, **Print Statements and Mark as Sent**, **Charge Balance**. [D]
3. **Bulk charge:** filter **Payment on File = Yes**, **Apply**, select customers, **Actions > Charge Balance**, choose **Statement Balance** or **Outstanding Balance**, tick **I have authorization from my customer(s) and would like to process these transaction(s)**, **Charge**. Apply any customer credits first. Status goes from **Processing Payment** to **Paid**. If the balance changed during processing, the charge is skipped. Needs ServiceTitan Payments, account configuration and **Bulk charge statement balance**. [D]
4. **Late fees (manual):** create an interest service in **Pricebook > Services**; **Settings > Invoicing > Payment Terms**, open or create a term, **Interest** tab, turn on **Charge interest**, set the rate (flat, percentage with annual rate and charge method, or the larger of both), frequency, **Grace Period** and the task; review the legal disclaimer. Then **Accounting > Invoices**, select overdue invoices, **Actions > Charge interest**, pick the start date, **Continue**, review, **Charge Interest**. Repeat on your cadence (for example monthly). Each run creates an adjustment invoice. [D]
5. The **Invoices** module in the Transaction Hub also gives review-status tabs, invoice aging buckets (needs payment terms), and bulk email or print. [V:UAyxdVhglsE]

### How to set up and offer financing

*Connect a lender (administrator):*

1. Have an active financing merchant account (ServiceTitan's financing team can help you set one up through your CSM or Support). [D]
2. **Settings > Integrations > Financing**, find the partner, **Add Account**, enter your **Merchant ID**, map plans to business units and job types, **Save**. [D]
3. Set rules by job size: **Custom Financing** for the partner, **Add financing rule** for the **Default Rule**, select plans, **Next**, **Save**. [D] (A rule can also be set per business unit and tiered by estimate amount; see Best practices for the profit logic. [V:4qc48QPfn8s])
4. Display options (from the TitanAdvisor card walk-through): a **Providers** tab (preferred provider) and a **Settings** tab with the **preferred provider** (used for the monthly payment estimate), a **second-choice provider**, how financing displays (headline total or **monthly price**), **show estimated financing on printed estimates**, **hide ineligible plans** and **allow customers to apply for financing online**. [V:Wo89V2ijREE]

*Offer it (technician):*

1. Open the estimate in the mobile app; in **Financing Plans** tap **Select**, choose plans that fit the job total, turn on the toggle for the plan whose "as low as" monthly payment should show, **Save**. Present financing before the total price. [D]
2. Tap **Apply for financing** (on the estimate, the invoice, or **Request financing** on an individual estimate); the customer reviews terms and applies on the device, or receives a link to apply on their own phone. [D][V:Wo89V2ijREE][V:v_mv9V3lraA]
3. If approved, the financing details attach to the invoice automatically; if declined, offer a second look or another plan or payment method. [D]
4. To collect: after the job open the invoice, **Pay**, choose the financing payment type (for example **GreenSky Direct Funding**), confirm the amount, **Charge**. Not every partner lets you apply the credit in the app. Track funding in **Accounting > Customer Payments**. [D]

*Online estimates:* the office can add an apply-for-financing button on online estimates (2023: GreenSky and GoodLeap; the help center now lists Financeit, Service Finance, Synchrony and TURNS online-estimate articles too). [V:o0Ewlqb5_-A][D, title only]

*Affirm (small tickets, US only):* an administrator enables Affirm as a provider in **Settings** and sets the estimate range where it appears (default $100 to $3,000). Online estimates show "as low as $X/month with Affirm"; the homeowner pre-qualifies and pays the online invoice through the customer portal. Available in Core for residential service, replacement and residential construction; generally available in Release 79 (July 2026). [D][V:kmnc_PO3gRc]

*If financing options are not showing:* check **Settings > Integrations > Financing** shows **Active** (not **Disconnected**); plans are mapped to the technician's business unit and job type; the app is the latest version; the estimate meets the lender's minimum loan. [D]

### How to use second-look financing (TURNS waterfall)

1. Run the first-look application as usual. [D]
2. If declined, tap **Prequalify with TURNS Financing**; the application is pre-filled from the first one. [D][V:FoN7qrtfbbA]
3. Confirm the loan amount, first and last name, email, phone and income; the customer reviews disclosures and agrees; tap **Submit Application**. [D]
4. If approved, the customer reviews offers; tap **Select Offer**, review details, **Confirm Selection**. A link goes to the customer's email and phone to finish. A decision took about 10 to 30 seconds in the demo; the Spring 2025 release walkthrough shows the same steps. [D][V:FoN7qrtfbbA][V:M6xGvaUAOZo]
5. If TURNS also declines, **View Additional Options** sends the customer to a page of no-credit options. [D]

Works behind Wells Fargo, GoodLeap, GreenSky, Financeit and Service Finance first-look integrations. If you already have the TURNS integration the waterfall is automatic; otherwise look for a TURNS tab in the financing settings or ask your CSM. US only. Vendor figures: first-look approval around 59 to 60 percent, waterfall approval up to 94 percent, average contractor fee about 6.7 percent and maximum 9.9 percent. [D][V:hIzLcayaplw][V:XnDmRkdmjts]

### How to read the Financing Dashboard

1. **Settings > Invoicing > Payment and Invoice Types**, edit each financing payment type and set **Attribute** to the matching integration (or **Financing (Other)**) so revenue is credited to the right lender. [D]
2. **Accounting > Financing > Dashboard**. It refreshes every two hours and needs at least one financing integration. [D]
3. Filter by **Date range**, **Partner**, **Business Units**, **Job Type**, **Technician**, **Job Amounts**; **Save Filters** to keep them. [D]
4. Read **Overview** (financing revenue, estimated approval rate, average financed ticket, conversion rate), **Revenue**, **Operating Metrics** (how often technicians build three or more estimates, present them, click **Apply for Financing**, submit an application) and plan and technician views. The approval rate is an estimate. A **Request management** tab lists every application with status. [D][V:Wo89V2ijREE]

### How to make member savings show on invoices

1. Customer profile > **Additional Info** > **Edit** > confirm **Show Member Savings** is checked. [D]
2. Confirm an active membership on both the invoice date and the job completion date. [D]
3. On the invoice item check it has a **Static Price**, **Static Member Price** and **Allow membership discounts**; check the membership type's discount is tied to the pricebook category or business unit of the item. [D]
4. Still missing: remove the task and add it again; then contact Support. [D]
5. To hide the "potential savings" line for non-members: **Settings > Invoicing > Membership Types**, **Edit**, **Basics > Discount**, uncheck **Show membership savings on customer-facing invoices**, **Save & Next**. [D]

**How the numbers work.** Member Savings equals standard pricing minus discounted pricing of the discountable items. For non-members the invoice shows Potential Savings as a range across all membership types (for example, a $100 item with a 50 percent and a 20 percent plan shows $20 to $50). A $0 member price is treated as no price; **Do not discount if percentage is set to 0%** blocks the discount entirely. [D]

### How to bill memberships and agreements on a schedule (summary)

Setup of membership types is in the memberships guide; the payment side is:

1. Create a membership type with a billing cycle (monthly, quarterly, bi-annual or annual; fixed or ongoing). [V:WBx8KVwCFFw]
2. Run billing in the office (**Accounting, Recurring billing**) with a date range that includes each agreement's start day, then **Generate and charge invoices**; or create **Automatic billing rules** (date window, day to generate, day to bill, membership types). One rule applies to all service agreement invoices (as of March 2026); a rule for every day of the month is safest. Wide date ranges can double bill. [V:WBx8KVwCFFw][V:7ch4kRu4-Gc]
3. Fix failures first: the **Action required** tab lists expired or missing cards. TitanAdvisor targets at least 96 percent successful billing runs and at least 83 percent of recurring memberships with a stored or preferred payment method. [V:WBx8KVwCFFw]
4. Order of cards charged: the membership's preferred method, then the customer's primary, then saved methods oldest first until one works. To stop automatic charging, set **cash** as the preferred method. [V:WBx8KVwCFFw]
5. **Membership Renewal Protection** (paid) refreshes stored Visa, Mastercard and Discover card numbers and expiry dates monthly; it does not update American Express, and lost or stolen cards update only if the bank reissued one. Enablement is by request to ServiceTitan's payments setup team; you get a monthly emailed report. [V:k1EeGyqt0y0]
6. Turning on "save card by default" (**Settings**, Invoicing and Online Payments) removes dependence on a technician ticking the box before memberships auto-renew. [V:7wMuBo0YAjg]

## Best practices and benchmarks

**Payments**

- Lean toward card-present (tap, chip, swipe, Tap to Pay): lower interchange and instant authorization. Keyed cards and payment links are card-not-present with higher fees and fraud risk. ServiceTitan's payments lead, 2025. [V:D9G0Mwv32Mw]
- Train technicians to ask "card or debit?" first, because people anchor on the first option offered. [V:D9G0Mwv32Mw]
- Checks cost more than they look. Figures differ by speaker: up to $75 for a bounce and 20 to 30 days to resolve (2025 podcast); about $88 of office labor per bounce and about a quarter of checks taking about 14 days (2026 clip); up to $20 per check in fees and labor (2025 keynote). Treat them as vendor estimates. [V:D9G0Mwv32Mw][V:XjNP4Ix0JbE][V:x-cttVNIzkQ]
- On surcharging, the same payments lead says it is restricted (illegal in a few states, capped by the card networks at 3 percent, not allowed on debit, must be disclosed first) and unpopular, and recommends recovering cost in the price book: price for card and give about 3 percent off for bank or Pay by Bank. Not legal advice; confirm with your processor and counsel. [V:D9G0Mwv32Mw]
- Tap to Pay is safer than keying a card: the technician never sees the card number, even on a personal phone. Presenters' assurance, not a certification. [V:hOu7TQMrS70]
- Stop writing card numbers on paper; offer card, financing and pay-in-four style options and send a payment link after the visit. [V:ae6n9Rcf6zc][V:Ju4dhKrop3s]
- Vendor figures: 92 percent of customers used a digital payment in the past 12 months and 25 percent of US card transactions are contactless (2026); integrated payments claimed to speed cash flow up to 40 percent. [V:Eb-NKLB4p_g][V:x-cttVNIzkQ]

**Financing**

- Lead with the monthly price on every estimate; a total can end the sale before it starts. Three contractors at one 2025 panel said they had given no quote without a monthly payment all year. [V:Wo89V2ijREE][V:TBVi_Ipd6EQ]
- Offer it to everyone: even wealthy customers use it to stretch cash, and technicians often under-offer by judging with their own wallet. A new system can run $10,000 to $15,000, so the offer should be ready before the emergency. [V:3UdF2YVnP-8][V:PgnG-7wM0Y4]
- Financing lets you hold price instead of discounting; one contractor said a reminder email that financing is available sold about $44,000 of work in 30 days (recollection). A 2021 pricing coach also said to quote the monthly payment first. [V:NeoQJA7hPZI][V:wq49rnQN4-M]
- Demand (vendor and partner figures): 41 percent of major-purchase shoppers always seek financing, and a lender's before-and-after analysis of small businesses showed double-digit growth after adding it. [V:MyQW5neTVtY][V:9wSubRvaKE8]
- Vendor numbers (2025): technicians who lead with financing see about 12 percent higher close rates and 13 percent higher average ticket; 32 percent pick "best" when financing is paired with good-better-best. A 2025 keynote cited 15 percent and 20 percent. An HVAC analyst cited an average ticket near $3,300 without financing and $10,100 with it (correlation, not proof). [V:nAH0EWcY0X8][V:x-cttVNIzkQ][V:TBVi_Ipd6EQ]
- A heating and cooling company (2024): about 30 percent of revenue through financing and a 41 percent install close rate; it uses several lenders so every credit tier has an option, shows only its top three plans, and uses 0 percent APR sparingly (mostly in slow seasons) because many 0 percent takers could pay cash. [V:v_mv9V3lraA]
- Plan mix: lead with installment plans (higher terms lower the monthly cost), use no-interest, no-payment plans of 6, 12 or 18 months instead of expensive 0 percent for 60 months, and tier plans by job price so bigger jobs get better offers. ServiceTitan financing specialist, 2025. [V:Q8EKwwOEjmc]
- Mind fees in dollars, not percent: a $4,800 job at 50 percent margin with a 17 percent merchant fee ($816) nets $1,584 gross profit (33 percent); an $18,000 job nets $5,940. Set thresholds so high-fee plans are not offered on small jobs (the lender's own minimums can be raised but not lowered). 2021 example with a hypothetical fee. [V:4qc48QPfn8s]
- Dealer fees: price them in; one company disclosed them to customers and its lender audited two years of loans and recovered the fees. Follow your lender agreement. [V:v_mv9V3lraA]
- Cheaper on or off the platform? ServiceTitan says its financing features are free, negotiated lender rates are honored, and the only fees are the plan merchant fees. Ask your account manager to confirm in writing. [V:tAmm8Om2SoE][V:hIzLcayaplw]
- Train in small steps: one standard sentence ("we offer low monthly payments"), early in the call, weekly practice for three to four weeks. [V:6qq8brvReng]
- Measure it instead of assuming ("we offer it all the time"): the dashboard's technician offer rate and plan conversion show who is not offering. [V:aWWLxieIuTk]
- TitanAdvisor scoring (2025 to 2026, points since changed): more than 1 financing request per technician in 30 days gives 2 points, more than 3 gives the full 4; offering a second look on over 80 percent of declined first looks in the last 7 days earns 2 points. [V:Wo89V2ijREE][V:FoN7qrtfbbA][V:sHQ0StWpggY]
- Start with one lender and implement in your busy season. [V:v_mv9V3lraA]

**Invoicing and collections**

- Move invoice and payment review into the Transaction Hub; assign reviewers; click the row, not the number, to open the review flyout. [V:UAyxdVhglsE]
- Fill logo, header and the two legal paragraphs on at least 80 percent of active business units (TitanAdvisor target in 2024). [V:GrtzGe69_Fg]
- Keep refund permissions to a few people and map refunds to dedicated GL accounts. [V:ZdXNIHhnZOE][D]

## Troubleshooting and gotchas

- **Edit pencil missing or option grayed out:** the record is posted, exported or in a closed period. Check status and the accounting period first. [D]
- **"Can't edit invoice, edit job date, complete job or unapply payment" and nothing is exported:** closed accounting period; reopen it. [D]
- **"Payments that are posted or exported cannot be deleted":** use an adjustment invoice with a negative payment. [D]
- **Refund option missing or refund will not process:** there is a dedicated help article (title only here). First check that the automated refund workflow is set up and that the person has **Create payment refund**. [D, title only]
- **Refunded tax:** the default refund service is taxable; clear it if you do not want tax added, and use the tax option in the refund screen. [D]
- **Card refund fails with "Insufficient in-process funds" on Adyen processing:** a dedicated article explains it. [D, title only]
- **Customer charged twice, wrong customer or invoice on a payment, failed card payment, missing online payment link, ACH-only or card-only link options:** each has its own help article (see Official docs). [D, titles only]
- **Online payment link missing from emailed invoices:** the invoice email template needs exactly one `{OnlinePaymentLink}`, and the link shows only when the balance is above $0. [D]
- **Bulk charge not processed:** the customer's balance changed while it was processing (the charge is skipped to avoid overcharging), or the customer has unapplied credit that should be applied first. [D]
- **AR Management does not show an invoice:** it only lists posted or exported invoices. [D]
- **No late fee appeared:** interest is manual; rerun **Charge interest**. Interest set up on the old Batching screen does not carry over. [D]
- **Technician left before a keyed card failed:** keyed payments need about 45 seconds; confirm status before closing the job. [V:QQOjPo38C5A]
- **Tap to Pay unavailable on iPad:** no NFC; use an NFC phone (multi-device flow, if enabled) or a reader. [D][V:I-vGDSB5Pco]
- **Overpayment is not supported with Adyen Tap to Pay.** [D]
- **Member savings wrong:** a $0 member price counts as blank; "Allow Discounts" on a pricebook item blocks both membership discounts and member price. [D]
- **Financing declines:** call the lender and check for a data-entry error before giving up. [V:v_mv9V3lraA]

## Changed over time

- **Payment collections (2020).** Customer credits and deposits arrived in release 45 (then called "payment actions"), replacing the old workaround of a $0 deposit line on an invoice. [V:jlrKovhMN6g]
- **Bulk charge (2021).** Release 51 introduced charging outstanding or statement balances in bulk for customers with a registered payment method; today it lives under AR Management. [V:wlVtgiXPaR8][D]
- **Refunds (2021 to now).** In 2021 the automated refund workflow was optional and new; a refund amount had tax added on top (enter $93 to refund $100 at 7 percent). Today reasons are **Customer Complaint**, **Billing Error** and **Other**, the refund screen has a tax option, and the method list is credit card or ACH, check, or outside ServiceTitan. [V:ZdXNIHhnZOE][D]
- **Editing exported invoices (2021 to now).** A 2021, QuickBooks Desktop-only, gated feature let you edit exported invoices with a permission ("allow edit and update of previously exported invoices") and **save and sync** or **save and bypass**. The current help center says exported invoices cannot be edited and tells you to use an adjustment invoice. [V:ika4EK6kReA][D]
- **Financing rules.** 2021: **Settings > Financing > Loan Options** tab with default and custom rules (GreenSky, then Service Finance). 2024: the same path with an AI plan optimizer (conservative, balanced, aggressive) that recommends tiered rules by ticket size. Now the article path is **Settings > Integrations > Financing > Custom Financing**. [V:4qc48QPfn8s][V:7wMuBo0YAjg][D]
- **Lenders.** GreenSky (2017 mobile), Service Finance (2021), GoodLeap and GreenSky on online estimates (2023), Synchrony and Wells Fargo (2024), TURNS second-look waterfall (2025), Affirm (early access 2026, general availability July 2026). [V:yJwOqO-bcpA][V:eaIs2pnX1ug][V:7wMuBo0YAjg][V:hIzLcayaplw][V:kmnc_PO3gRc]
- **Second look.** It used to be a single subprime lender (consumer rates 20 to 30 percent); the TURNS waterfall now passes a decline through four levels from backup prime to no-credit. [V:XnDmRkdmjts]
- **Financing dashboard** shipped in 2024 and is in the Accounting menu. [V:7wMuBo0YAjg][D]
- **Card hardware and Tap to Pay.** 2017: ServiceTitan Payments with mobile check capture, and photographing a card or check in the app. 2021: BBPOS Bluetooth reader. 2024: a new reader and "save card by default". 2025: Tap to Pay on mobile and the multi-device QR flow. 2026: mandatory device passcode for Adyen readers and Tap to Pay; TSYS Tap to Pay for iOS also exists. [V:eUkmKJEpFdM][V:K8e3nPMe9VQ][V:ubIZ2zxRj7s][V:7wMuBo0YAjg][V:I-vGDSB5Pco][D]
- **Reviewing invoices and payments.** 2023: the Transaction Hub (Invoices, Customer Payments, Bank Deposits) became the recommended place, replacing the batch and export page. Locking an accounting period also locks bank deposits (2024). [V:UAyxdVhglsE][V:7wMuBo0YAjg]
- **Invoice templates.** Winter 2024 moved invoices onto the drag-and-drop document template engine (**Settings > Operations > Document templates**); an older, different "invoice templates" feature existed before. [V:ZTVZWwrtRFw][D]
- **Mobile deposit button.** 2023: the sold-estimate button was renamed **Pay deposit**; an **Apply for financing** button was added to the invoice screen. [V:B11spT4YDlA]
- **Late fees.** The interest workflow moved from the Batching screen to the Invoices module. [D]
- **Release cadence.** Quarterly releases (2023 on) returned to monthly major releases from Release 79 (July 2026), so features appear more often. [V:eaIs2pnX1ug][V:kmnc_PO3gRc]
- **TitanAdvisor points** were updated in January 2026; older point values in videos may be off. [V:FoN7qrtfbbA]
- **App name.** "Mobile 2.0" and ServiceTitan Mobile were followed by the Field Mobile App; the help center still carries articles for both names. [V:yJwOqO-bcpA][D]

## Variants by business type

- **Residential service and replacement:** the primary audience for Tap to Pay, the QR payment code, the Financing Dashboard (revenue counts only residential jobs), Affirm (also residential construction) and the financing flow on estimates. [D]
- **Commercial:** jobs are called **work orders**, so technicians use the **Work Order** tab to take payments. Net terms, statements, consolidated and project invoices, multi-party billing and property-owner bill-to are the usual tools; recurring billing runs for service agreements and the TitanAdvisor card for it appears only if the company profile is tagged commercial service and replacement. [D][V:7ch4kRu4-Gc][V:ZTVZWwrtRFw]
- **Construction:** progress invoices, retainage and Application for Payment invoices exist in the help center (titles only here); the same refund, deposit and payment-link steps apply. [D, titles only]
- **Roofing:** the help center has a separate roofing section with articles for SMS payment links, payment-link troubleshooting and SmartPay check and ACH status and returns; the core steps above are the same ones listed for other trades. [D, titles only]

## Related guides

- accounting-integrations (exports, batching, GL mapping, QuickBooks and Intacct behavior)
- memberships-agreements (membership types, discounts, billing templates)
- field-mobile-app (technician screens, permissions, offline behavior)
- estimates-proposals (good-better-best, deposits, online estimates, financing on estimates)
- pricebook-pricing (card cost in prices, default services, member prices)
- titan-advisor (points and measures mentioned here)
- customer-communication (invoice emails, payment link texts, customer portal)
- reporting-kpis (payment and AR reports)
- job-costing-profitability (adjustment invoices and costs)
- commercial-construction (progress billing, AFP, consolidated invoices)
- setup-admin (permissions, settings)
- crm-leads-sales (selling with financing)

## Official docs

- Invoice walkthrough - https://help.servicetitan.com/docs/invoice-walkthrough-1.md
- Edit an invoice - https://help.servicetitan.com/docs/edit-an-invoice.md
- Fix a mistake on a posted, exported, or closed-period invoice or payment - https://help.servicetitan.com/docs/fix-a-mistake-on-a-posted-exported-or-closed-period-invoice-or-payment.md
- Can't edit an invoice or job, or unapply a payment - https://help.servicetitan.com/docs/unable-to-edit-invoice-or-job-or-unapply-payment.md
- Exported payment or credit can't be deleted - https://help.servicetitan.com/docs/how-to-delete-an-exported-payment.md
- Copy and customize invoice print templates - https://help.servicetitan.com/docs/copy-and-customize-invoice-print-templates.md
- Collect a payment - https://help.servicetitan.com/docs/collect-a-payment.md
- Guide to Online Payments - https://help.servicetitan.com/docs/guide-to-online-payments.md
- Collect payments with Pay-by-Bank - https://help.servicetitan.com/docs/collect-payments-with-pay-by-bank.md
- Process credit card payments with tap-to-pay in the Field Mobile App - https://help.servicetitan.com/mobile/docs/process-credit-card-payments-tap-to-pay-servicetitan-field-mobile-app.md
- Troubleshoot tap-to-pay in the Field Mobile App - https://help.servicetitan.com/mobile/docs/troubleshoot-tap-to-pay-in-the-field-mobile-app.md
- Prepare your technicians for the Adyen passcode requirement (Release Hub) - https://help.servicetitan.com/release-hub/docs/prepare-your-technicians-for-adyen-passcode-requirement-card-reader.md
- Display QR code for payment on ServiceTitan Mobile - https://help.servicetitan.com/mobile/docs/display-qr-code-for-payment-on-servicetitan-mobile.md
- Record check, cash, or other payments without processing them in the Field Mobile App - https://help.servicetitan.com/docs/record-payments-without-processing-them-in-fma.md
- Manage Customer Deposits: recommended workflow - https://help.servicetitan.com/docs/manage-customer-deposits-recommended-workflow.md
- Set up automated refund workflow - https://help.servicetitan.com/docs/set-up-automated-refund-workflow.md
- Refund payment applied to an invoice - https://help.servicetitan.com/docs/refund-payment-applied-to-an-invoice.md
- Refunds - FAQ - https://help.servicetitan.com/docs/refunds-faq.md
- Customer's check payment returned for non-sufficient funds (NSF) - https://help.servicetitan.com/docs/accounting-process-for-bounced-checks-recommended-workflow.md
- Use Customer Payments and Bank Deposits modules with the Transaction Hub - https://help.servicetitan.com/docs/use-customer-payments-and-bank-deposits-modules-with-txn-hub.md
- Send customer statements - https://help.servicetitan.com/residential-s-r/docs/send-customer-statements.md
- Manage accounts receivable with the AR Management tool - https://help.servicetitan.com/docs/ar-management-tool-guide-recommended-workflow.md
- Bulk charge customers - https://help.servicetitan.com/docs/bulk-charge-customers.md
- No automatic late fee on overdue invoices - https://help.servicetitan.com/docs/applying-late-fees-to-overdue-invoices.md
- How do I add a default task for credit card fees in ServiceTitan? - https://help.servicetitan.com/docs/add-a-default-task-for-credit-card-fees-in-servicetitan.md
- Offer Financing to Close Bigger Jobs - https://help.servicetitan.com/docs/offer-financing-to-close-bigger-jobs.md
- Second-look financing with TURNS Financing overview - https://help.servicetitan.com/docs/second-look-financing-with-turns-financing-overview.md
- Financing Dashboard overview - https://help.servicetitan.com/docs/financing-dashboard-overview.md
- Offer Affirm financing to give homeowners more ways to pay for your services (Release Hub) - https://help.servicetitan.com/release-hub/docs/offer-affirm-financing-to-give-homeowners-more-ways-to-pay-for-your-services-1.md
- Why is the member savings not showing on the invoice? - https://help.servicetitan.com/residential-s-r/docs/why-is-the-member-savings-not-showing-on-the-invoice.md
- Member Savings and Potential Savings don't match Membership Discounts - https://help.servicetitan.com/residential-s-r/docs/member-savings-and-potential-savings-don-t-match-membership-discounts.md
- What is the setting to remove potential savings on customer-facing invoices? - https://help.servicetitan.com/residential-s-r/docs/what-is-the-setting-to-remove-potential-savings-on-customer-facing-invoices-in-s.md

*Titles worth opening next (not read for this guide):* Refund an unapplied payment or customer credit; Create an adjustment invoice; Create payment terms; Use Invoices module in the Transaction Hub; Make Invoice Summaries a required field; Automatically email invoices; Process payments through ACH in the Field Mobile App; Pair an Adyen, BBPOS, or ID TECH credit card reader; Use invoice payment links in the Field Mobile App; Customer may have been charged twice for an invoice; Enable Deposit Workflow; Offer multiple financing programs per business unit with concurrent rate sheets; Identify pre-approved financing customers with Prescreen Financing; and the per-lender articles.

## Sources

- D9G0Mwv32Mw | 2025-09-04 | Swipe, Tap, Done: Optimizing Payments (payments podcast)
- Wo89V2ijREE | 2026-11-20 | Offer Payment Options in ServiceTitan (TitanAdvisor financing card)
- I-vGDSB5Pco | 2025-08-22 | Tap to Pay multi-device feature
- kEykr-BFYtY | 2026-01-11 | Tap to Pay on Mobile multi-device (re-upload)
- hOu7TQMrS70 | 2026-01-10 | Tap to Pay Security
- QQOjPo38C5A | 2026-01-08 | The reality of keying in credit card transactions
- XjNP4Ix0JbE | 2026-01-07 | The hidden cost of outdated payment methods
- Eb-NKLB4p_g | 2026-01-09 | Customer demand for contactless payments
- v_mv9V3lraA | 2024-08-01 | Integrated Financing podcast
- Q8EKwwOEjmc | 2025-08-09 | Best practices for first-look financing
- XnDmRkdmjts | 2025-08-01 | Close more jobs when financing declines
- nAH0EWcY0X8 | 2025-08-06 | Impact of leading with integrated financing
- FoN7qrtfbbA | 2025-05-13 | Second look financing (TAD Tune-Up)
- sHQ0StWpggY | 2025-08-02 | Monitor and optimize your financing strategy
- tAmm8Om2SoE | 2025-08-03 | Is it cheaper to offer financing on or off the platform
- hIzLcayaplw | 2025-05-19 | TURNS waterfall approval rates
- M6xGvaUAOZo | 2025-06-01 | Second-Look Waterfall by Turns (Spring Release 2025)
- aWWLxieIuTk | 2025-08-08 | Use the Financing Dashboard
- 4qc48QPfn8s | 2021-06-04 | Custom financing rules
- 6qq8brvReng | 2025-07-22 | Training CSRs to offer financing
- ae6n9Rcf6zc | 2025-11-15 | Why payment flexibility matters
- 9wSubRvaKE8 | 2025-11-21 | Flexible payment options (consumer trends)
- Ju4dhKrop3s | 2025-11-11 | Pantheon 2025 consumer report podcast
- MyQW5neTVtY | 2026-01-05 | Consumer trends data excerpt
- PgnG-7wM0Y4 | 2025-12-18 | Avoiding financing costs you money
- 3UdF2YVnP-8 | 2025-12-14 | Why financing boosts sales
- TBVi_Ipd6EQ | 2025-12-16 | HVAC profit and financing podcast
- NeoQJA7hPZI | 2024-06-11 | Keeping profits high when spending is low
- x-cttVNIzkQ | 2025-09-29 | Pantheon 2025 residential roadmap (payments section)
- DVyS8QY0AVk | 2026-06-04 | Field Mobile App at scale (permissions, tap to pay)
- WBx8KVwCFFw | 2026-04-10 | Automate recurring membership payments
- 7ch4kRu4-Gc | 2026-05-01 | Generate invoices for service agreements in bulk
- k1EeGyqt0y0 | 2025-09-29 | Membership Renewal Protection
- TZMMwTyLou4 | 2025-09-25 | 7 quick TitanAdvisor wins (online payment links)
- GrtzGe69_Fg | 2024-08-28 | Customizing invoices by business unit
- ZdXNIHhnZOE | 2021-03-15 | Issuing refunds (automated refund workflow, 2021)
- ika4EK6kReA | 2021-06-25 | Editing exported invoices (2021)
- UAyxdVhglsE | 2023-01-19 | Transaction Hub and auto-batching
- ubIZ2zxRj7s | 2021-03-09 | Bluetooth card readers
- 9cmCAZm_5wg | 2025-05-31 | New Customer Portal (online payment settings)
- kmnc_PO3gRc | 2026-07-27 | Release 79 notes (Affirm, payment terms push)
- 7wMuBo0YAjg | 2024-10-21 | Release 71 notes (financing dashboard, plan optimizer, save card by default)
- ZTVZWwrtRFw | 2024-01-10 | Release 68 notes (invoice templates, commercial billing)
- eaIs2pnX1ug | 2023-07-12 | Release 66 notes (required invoice summaries, online estimate financing)
- o0Ewlqb5_-A | 2023-08-03 | Field Features ST-66
- B11spT4YDlA | 2023-04-25 | Field Features ST-65 (Pay deposit)
- S9g0Ta1ap2k | 2022-10-20 | Field Features ST-62 (auto-send invoices)
- jlrKovhMN6g | 2020-07-16 | Release 45 notes (payment collections)
- wlVtgiXPaR8 | 2021-03-23 | Release 51 notes (refund workflow, bulk charge)
- ppgZGY1Y2Gg | 2021-05-25 | Release 52 notes (rules-based financing, payment edits)
- wq49rnQN4-M | 2021-01-13 | Give customers options (monthly payment first)
- yJwOqO-bcpA | 2017-03-17 | GreenSky in Mobile 2.0
- K8e3nPMe9VQ | 2017-12-18 | Payment capture (card and check photo)
- eUkmKJEpFdM | 2017-03-16 | Integrated payment processing tour

## Unverified or conflicting items

1. **Multi-device Tap to Pay on iPads.** The 2025 videos describe scanning a QR code with a second NFC phone from a tablet; the November 2026 help article says Tap to Pay is not available on iPads and never mentions this flow. Whether it is still offered, and how it is turned on, needs Support or a screen check. [V:I-vGDSB5Pco][D]
2. **Card fee recovery.** The payments lead describes a price book capability to add about 3 percent for card payments and a 3 percent bank discount; no help article describes it, and the help center says there is no automatic card-fee feature (only a default service reminder). Surcharge and cash-discount rules are not covered by any source; use your processor and counsel. [V:D9G0Mwv32Mw][D]
3. **Check cost figures conflict** ($75, $88 and $20 per check or bounce) and are vendor estimates. [V:D9G0Mwv32Mw][V:XjNP4Ix0JbE][V:x-cttVNIzkQ]
4. **Which card is charged first.** Recurring membership billing: preferred method, then primary, then oldest first (video). Bulk charge from AR Management: primary first, then others, most recently added first (article). They are different workflows but the "oldest versus newest" ordering should be tested before relying on it. [V:WBx8KVwCFFw][D]
5. **Recurring billing screen path.** One presenter says **Accounting, Recurring billing**; another (earlier the same spring) says **Accounting, Batch/export transactions**, then the **Recurring billing** button. No help article was read to settle it. [V:WBx8KVwCFFw][V:7ch4kRu4-Gc]
6. **Refund an unapplied payment or credit.** The path (customer page, Available Credits, three-dot menu, Refund payment) comes from a 2021 video; the current article was not read. [V:ZdXNIHhnZOE]
7. **Pantheon 2025 roadmap items** (optional tip collection, deposits inside estimates that auto-create an invoice, one-screen financing prequalification, an application management hub, QR checkout, Apple Pay and Google Pay in the customer portal) were described as new or coming in September 2025; shipping status is unconfirmed here, apart from the deposit workflow and QR code (documented). [V:x-cttVNIzkQ][V:D9G0Mwv32Mw]
8. **Card reader steps.** The only walkthrough read is a 2021 Bluetooth reader video; the current Adyen, BBPOS and ID TECH pairing articles were not read, so pairing screens may differ. [V:ubIZ2zxRj7s]
9. **TitanAdvisor point values and thresholds** (financing 4 points, second look 2 points, billing 96 percent, 83 percent) are from 2025 to 2026 videos; points were revised in January 2026. [V:FoN7qrtfbbA][V:WBx8KVwCFFw][V:Wo89V2ijREE]
10. **Financing statistics** (12 percent and 13 percent, 15 percent and 20 percent, 32 percent, 59 to 60 percent and up to 94 percent approval, $3,300 versus $10,100) are vendor or partner figures with no stated method; the lender-disclosure audit story is one company's account and lender rules vary. [V:nAH0EWcY0X8][V:x-cttVNIzkQ][V:TBVi_Ipd6EQ][V:XnDmRkdmjts][V:v_mv9V3lraA]
11. **Financing settings on the TitanAdvisor card** (second-choice provider, headline monthly price, hide ineligible plans, online applications) are from a transcript-only video (captions partly garbled); the current Settings tab labels should be confirmed on screen. [V:Wo89V2ijREE]
12. **Whether Payment Collections, Deposit Workflow and other gated features are on** for a given account cannot be seen from outside; ask Support or your CSM. Pricing for ServiceTitan Payments, Membership Renewal Protection and card readers was not found in any source.
13. **Adjustment invoice and payment terms articles** were referenced but not read in full; steps for those come from the troubleshooting articles listed above. [D]
14. **NSF through the refund workflow.** The refunds FAQ says the automated refund workflow cannot be used for NSF, chargebacks or bank adjustments; the NSF article says accounts using Payment Collections must record a returned check through the automated path. Ask Support which applies to your account before recording one. [D]
15. **Invoice aging and statement-by-business-unit details** (aging buckets need payment terms; request form to enable) come from a 2023 video and were not checked against the current Invoices module article. [V:UAyxdVhglsE]
