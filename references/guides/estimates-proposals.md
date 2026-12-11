---
topic: estimates-proposals
title: Estimates and proposals
last_verified: 2026-12-10
newest_video_source: 2026-12-02
help_articles_checked: 33
---
# Estimates and proposals

## Quick answers
1. **What is the difference between an estimate and a proposal?** In ServiceTitan an estimate is one option (a priced list of services, equipment and materials); a proposal template is the menu that groups several estimate templates into good, better, best. See "Build estimate templates" and "Build proposal types and proposal templates". [D][V:0o6mfgTLzqA]
2. **Why don't my templates show up in the mobile app?** Estimate templates only appear in the Field Mobile App once they sit inside a published proposal template, the proposal's business unit matches the technician's, and the items have an active category. See Troubleshooting. [D]
3. **How do I make technicians present three options every time?** Build templates for your most repeated jobs, bundle them into proposal templates, and have technicians add the proposal in one tap. See "Present, e-sign and sell in the Field Mobile App". [D][V:BkpGUolWbyc]
4. **How do I stop a customer's signed price from changing?** Ask Support or your CSM to turn on sold estimate price protection. Items are then locked on sold estimates. See "Protect the price of a sold estimate". [D]
5. **How do I add an item to an estimate that is already sold?** With price protection on, unsell it, edit, then sell again. If it was signed, you duplicate it, delete the original and sell the copy. See "Unsell a sold estimate". [D]
6. **How do I block under-priced estimates?** Settings > Estimates > Estimate Revenue Protection > Estimate Margin Control: set a global minimum (hard block) and a higher warning threshold, plus optional rules by role, business unit and job type. See "Set up Sales Margin Control". [D]
7. **What happens when a technician does not sell?** An opportunity is created automatically and appears under Follow Up > Unsold Estimates. See "Work unsold estimates". [D]
8. **Should I dismiss the other options after one sells?** No. Estimates on a job are grouped under one opportunity and it converts when one sells; dismiss only when the customer says no. [V:hTTiUspdlIs][D]
9. **Can customers sign from a link?** Yes. Put the online estimate link placeholder in the estimate email template. See "Send online estimates and take e-signatures". [D]
10. **Can customers sign now and pay the deposit later?** Yes, with Settings > Estimates > Estimate Deposit set to "Allow deposit payment later" (account configuration needed). See "Collect deposits on online estimates". [D][V:BGaWU9Tg7YY]
11. **How do I schedule the work after a "sold for later" sale?** Follow Up > Sold Estimates, open the opportunity, pick the items, **Initiate Booking**. See "Book jobs from sold estimates". [D]
12. **How do I automate unsold-estimate follow-up?** Estimate email auto-resend, a Marketing Pro SMS campaign, or the Virtual Agent unsold-estimate goal; do not run Marketing Pro and Virtual Agent on the same customers. See "Automate unsold-estimate follow-up". [D]
13. **Can technicians see an estimate's gross margin?** Only with the "Display Gross Margin for Estimates" permission (off by default); the percentage is hidden until tapped. See "Show gross margin to technicians". [D]
14. **How do I put financing on an estimate?** Set the preferred and second-choice providers under Settings > Integrations > Financing, then add plans on the estimate in the Field Mobile App. See "Offer financing on estimates". [D][V:Wo89V2ijREE]

Contents: What this covers; Before you start; Procedures (templates, proposals, configurable services, spec-based, office and field building, online estimates, deposits, selling, booking, price lock, unsell, margin, follow-up, financing, permissions); Best practices; Troubleshooting; Changed over time; Variants; Related guides; Official docs; Sources; Unverified items.

## What this covers and who it is for
Building, presenting, signing, selling and following up on estimates in ServiceTitan Core, in the office and in the Field Mobile App. It applies to all trades; some features lean residential (margin control, financing, mobile gross margin), commercial or roofing (spec-based templates, contracts). [D]

Many estimate features need account configuration: ask Support or your Customer Success Manager (CSM) for sold estimate price protection, online estimates, estimate deposits, Estimate Restriction and spec-based templates (roofing accounts get spec-based templates by default). [D][V:VSYy3r-QaUs] Auto proposals and the Titan-suggested configurable-service variations need Pricebook Pro; the Virtual Agent and Marketing Pro follow-ups need those products. [D]

Who does what: administrators and managers build templates and settings; office staff and CSRs sell, book and follow up; technicians present and sell in the field. [D]

## Before you start
Settings live under **Settings > Estimates** (General, Sales Margin Control / Estimate Revenue Protection, Estimate Deposit, Online Estimates, Structures), plus **Settings > Operations > Booking Sold Estimate**, **Settings > Invoicing > Email > Estimate**, **Settings > Integrations > Financing** and **Settings > Integrations > Alerts**. Access to these pages itself requires a permission. [D][V:uP_XXhI2MKo]

Permissions named in the official articles (assign in **Settings > People > Employees or Technicians > Permissions**, or role permissions): [D]
- **View estimate / Edit estimate**: office estimate work. **Edit Estimates**: edit estimate and proposal templates.
- **Sell/unsell estimate**: needed to unsell.
- **Sell Estimate, View Total Price, View item prices** (plus Add Estimate and Invoice Item, Edit Item Details, Edit Item Quantity, View/Edit Proposals and others): technicians selling in the app.
- **Edit margin thresholds**: set margin rules. **Display Gross Margin for Estimates**: technician sees margin (off by default).
- **Update Sold Estimate Price** (the Release Hub calls it "Update Estimate Price", under Job Booking and Dispatching > Estimates): accept a new total after a variation swap. Appears only after the price lock is on.
- **Access Follow Ups / View Follow Ups**, **Edit Estimates in Follow Up** (found under Lead Generation > Estimates & Follow Ups), **Allow editing Sold estimates**: follow-up work, including in the app's Opportunities tab.
- **Allow Estimates visibility**: when turned off for a role, that role sees only estimates it created (needs the Estimate Restriction configuration).
- **Configure financing plans in mobile**: add financing plans on estimates.
- **Access Setting** and **Create and Edit Spec-Based Template**: spec-based builder.

Have ready: a clean pricebook (every item in an active category), your five to ten most repeated jobs, the job type **sold threshold** (the amount above which a job counts as converted, typically a dollar above the diagnostic fee), and technicians on the Field Mobile App. [D][V:hTTiUspdlIs]

## Step-by-step procedures

### How to build estimate templates (one template per option)
1. Go to **Pricebook > Templates**, click **Create > Estimate template**. [D]
2. Enter **Internal Name** (staff only) and **Estimate Template Name** (what the customer sees); a **Summary** is optional. [D]
3. Under **Estimate Template Type** choose **Dynamic** (follows pricebook edits, prices included, most fields locked) or **Static** (keeps its own prices, editable). Dynamic is the usual choice. [D][V:0o6mfgTLzqA]
4. Click **Continue**, then **Add Service**, **Add Equipment**, **Add Material** or add **Item Groups**; search by code, name or description. [D]
5. Adjust quantities; turn on **Is Add on?** for optional add-on pricing. [D]
6. Click **Create Template**. [D]

Tips: materials linked to a service or equipment are added automatically and can only be removed by removing the parent item. The kebab (three-dot) menu duplicates a template, which is the quickest way to make "better" from "good". [D][V:0o6mfgTLzqA] ServiceTitan supplies no default estimate templates; you build or import your own. [D] Needs the **Edit Estimates** permission and account configuration. [D]

### How to build proposal types and proposal templates (the good-better-best menu)
1. **Pricebook > Templates > Proposal Templates** tab > **Proposal Types** > **Add Proposal Type**. Prebuilt types exist and are editable. [D]
2. Name the type; under **Progressive or Additive** choose how options sell; name each option label, pick a color, **Add option**, drag to reorder; **Save**. [D]
   - Progressive: each option builds on the last and the customer picks one (capacitor; capacitor plus contactor; and so on). Additive: separate pieces a customer can combine. [V:0o6mfgTLzqA][D]
3. Click **Create > Proposal Template**. Enter **Proposal Template Name** (staff-facing), optional **Business Units** (blank means all jobs), **Categories** and **Summary**, then **Continue**. [D]
4. Drag an estimate template into each option slot from the side library (dropping on a filled slot replaces it). [D]
5. Click **Save and Publish**, or **Save as Draft** to keep it hidden from technicians. [D]

A proposal type tied to an active spec-based template cannot be edited, deleted or deactivated. [D]

### How to generate proposal templates automatically (Pricebook Pro)
1. **Pricebook > Templates > Proposal Templates** tab, click **Generate Proposals**, then **Confirm**. [D]
2. Open the arrow under each estimate to review what Titan Intelligence suggested; deactivate any that make no sense. [D][V:O1Hi7ATJ7x8]

### How to set up configurable services and variations
Use this when one service (for example "replace capacitor") can use different real parts, or for roofing materials such as shingle colors. [D]
1. **Pricebook > Materials**, turn on **Edit Mode**, enable the **Configurable Material** field on the generic material; or open the material and use the **Configurable Material** tab > **Enable Configurable Material**. [D]
2. Add variations with **Add Variation** / **Add Material** (the service must already exist). Pricebook Pro adds Titan suggestions and an optional **Enable TI continuous learning**. [D]
3. Optional: **Settings** cog on the Materials screen: **Allow find more** (limits technicians to your preconfigured variations) and **Display variation name** (prints the choice in the description). [D]
4. On an estimate, click **+ Service**; a drawer asks which material; pick one or **Skip and Use Generic**. [D]
5. To price off the generic cost instead of the chosen part: **Pricebook > Pricing Builder > Dynamic Pricing** tab > **More > Edit > Markup > Configurable Services Price Rule**. [D]
6. To swap later: on the estimate, **More > Edit Variation**. [D]

Configurable services work on estimates, not invoices. [D] They became available with or without Pricebook Pro in 2024. [V:PRk6Fzy8XiQ]

### How to add upgrades and recommendations to pricebook items
1. **Pricebook**, open a service; below pricing and categories find **Upgrades and Recommendations**. Upgrades are better versions (services and equipment); recommendations are add-ons (services). Add your membership as a recommendation. [V:dbp90FMoa3g]
2. For category defaults: **Pricebook > Categories > Edit additional details > Default recommendations**. For bulk: filter, turn on edit mode, select all, pencil. [V:dbp90FMoa3g]
3. Technicians must refresh the pricebook in the app to see them. [V:dbp90FMoa3g]

### How to build a spec-based estimate template (forms that generate estimates)
Best for roofing and exteriors; septic and other trades use it to choose the right items. [D][V:VSYy3r-QaUs]
1. **Pricebook > Templates > Create > Spec Based Template**; enter name, optional business unit and summary; **Continue**. [D]
2. Select or create a form (publish it; assign it to **Job**; use conditional logic). Each question's **Header** is the name your formulas reference; types are Number, Radio Buttons and Dropdown (radio and dropdown answers only work inside IF formulas). [D]
3. Optional: link a measurement integration (for example EagleView) and map its fields to your form. [V:VSYy3r-QaUs]
4. Choose a proposal type (good-better-best or a single option). [V:VSYy3r-QaUs]
5. Build items and formulas in the builder (test area included) or import an Excel file (**Pricebook > Spec Based Templates > Step 4 > Import**). [D][V:VSYy3r-QaUs]
6. Review, save, publish. The form locks while attached to an active template. [D]
7. Use it: complete the form on mobile (it shows "generates estimate on completion"; about 25 seconds to build), or from the office **Job actions > Add an estimate > Spec-based template** tab. [V:VSYy3r-QaUs]

Complex formulas are normally built with a ServiceTitan employee during onboarding. [V:VSYy3r-QaUs]

### How to add an estimate in the office
1. Search for the job, **Actions > Add an Estimate**. [D]
2. To use templates, check one or more (hover shows contents; **Search Template** filters), then **Done**. [D]
3. To build from scratch, click **+ Build Estimate**, fill **General Details**, **Price Details** (rate sheet for commercial client pricing, follow-up date) and **Sale Information**, **Save**. Add items from the item sections or **Item Group**. [D]
4. Without a job: on the customer's location page, kebab menu > **Build estimate**, pick the business unit and proposal templates, **Done**. [V:NqCknZO14BE]

If you create an estimate at call booking without booking a job, no opportunity is generated. [D] The business unit stays editable until the estimate is sold. [D]

### How to present, e-sign and sell in the Field Mobile App
1. Open the job, tap **Estimates**, then **Add estimates from template** (proposal templates) or **Add custom estimate**. For fast options, three dots > **Duplicate** on an estimate and edit the copy. [D][V:ky7o3abSZMo]
2. Tap **Recommend** on the option(s) you favor. [D]
3. Tap **Present Estimate**. Phones scroll side to side; tablets show up to three at once. [D]
4. When the customer chooses, tap **Accept & Sign Estimate**; the customer reviews the Customer Authorization and signs under **Electronic signature**; tap to accept. [D]
5. Choose **Perform work now** (items go to this job's invoice) or **Perform work later** (optionally **Collect Deposit**; the office schedules it). A job-type default can preselect this. [D]
6. Customers can instead sign on their own device after you email or text the presentation. [V:f7KWEqbGGLk]

Until the job is complete or the items are booked on another job you can change now/later from the estimate's **More** menu; after that a lock icon shows. [D] Selling on a completed job is automatically "later". [D] California-compliant invoicing also requires the 3-Day Right to Cancel and technician acknowledgement signatures. [D] "Perform work now, need items" (requisitions) arrives with Field Mobile App 26.0. [D][V:rUTlUMUFJa8]

### How to send online estimates and take e-signatures
1. **Settings > Invoicing > Email**, **Estimate** tab. Set the default link expiration (30 days if left blank for new customers) and the resend schedule (resends until accepted or dismissed). [D]
2. Add the {OnlineEstimateLink} placeholder to the body, check the preview, **Save**. [D]
3. Send from the estimate with **Email Estimate** (office) or the app. Customers click **Accept Now** / **Sign & Accept**, review terms and sign (touchscreen on phones, typed on computers); you get an email confirmation and the audit trail shows sent, sold and signed. [D]
4. Create alerts **Customer Viewed Online Estimate** and **Customer Signed Online Estimate** under **Settings > Integrations > Alerts** (notify the estimate creator and chosen people by email and text). [D][V:uP_XXhI2MKo]
5. Choose the customer's view at **Settings > Estimates > Online Estimates**: **Estimate line-item view** or **PDF-based view** (use PDF if you rely on custom layouts). [D]

Estimates sold online credit "Sold By" to the creator, not the sender, and cannot be "perform work now" if payment is collected, the acknowledgement is signed, the job is complete or items are booked elsewhere. [D] Pricebook pictures show in the online view only, not in the emailed PDF. [D] Resend history is in the job History > Email or the opportunity history. [D]

### How to collect deposits on online estimates (sign now, pay later)
1. Confirm Online Estimates and Customer Portal are enabled (account configuration); the official article lists this feature as Private Preview. [D]
2. **Settings > Estimates > Estimate Deposit**: enter **Default deposit**, choose **Require deposit upon signature** or **Allow deposit payment later**, **Apply**. [D][V:BGaWU9Tg7YY]
3. Enable the deposit workflow so payments book correctly. [D]
4. Override per send: on **Email Estimate**, check the estimate card; use **Collect Deposit**, **Deposit Amount** (% or $) or **Adjust Selected Deposits** for several. Overrides apply only to that send. [D]

With "later," the customer signs, then chooses pay now or pay later and returns via **Pay Deposit**; no invoice is created. The customer record shows Estimate Status and Deposit Status columns. [D]

### How to sell an estimate in the office
1. From the estimate click **Sold / Convert**, pick the technician or employee who gets **Sold by** credit (the creator is the default), **Apply**. [D]
2. Or from the opportunity page, use the **Sold/Convert** dropdown. [D]
3. To schedule now, select the items and click **Book New Job**. [D]

An unsold estimate on a job becomes an open opportunity; it closes as Won only when sold above the job type sold threshold. [D] Sales margin hard blocks can disable Sell/Convert. [D]

### How to book jobs from sold estimates
1. **Follow Up > Sold Estimates** (filter by business unit and date), open the opportunity. [D]
2. Select items (**Select all** available), **Initiate Booking**, pick the tasks, **Book Job**; the **Call Booking** screen opens. [D]
3. Book each item separately to split one estimate across technicians; booked items show a job number and the opportunity leaves Sold Estimates when all are booked. [V:gyYBOzXR5PU][D]
4. Optional **Settings > Operations > Booking Sold Estimate**: **Copy estimate summary onto job summary** and **Copy job/location estimate attachments over to job**. Attachments from project estimates do not carry. [D]

You cannot book multiple sold estimates into one job from the office. [D] Construction: book from the project page, not the sold estimate, to avoid double costing; **No** on the progress billing prompt if you will bill progressively. [D]

### How to protect the price of a sold estimate
1. Have an administrator ask Support or your CSM to enable sold estimate price protection; technicians must use the Field Mobile App. [D]
2. Review who gets **Update Sold Estimate Price**; give it only to people who can approve a new price with the customer. On by default for Owner, Admin, Field Manager, Accounting, Dispatch, Sales Manager, CSR and General Office roles; not technicians. [D]
3. With the lock on you cannot add, delete or reprice items, change quantity, cost, taxable or non-chargeable settings; the Pricing Tool is read-only. You can still edit name, summary, business unit, project labels and budget codes. Imports and the API cannot change price (import error: "Import failed: pricing can't be changed on a sold estimate"). [D]
4. To swap a variation: on the sold estimate, find the material or equipment, **More > Edit Variation**, choose, **Save**. If price or cost is unchanged it saves. If different, "The estimate total changed" opens: **Keep Previous Price** (line item notes the difference), **Update Estimate Price** (permission needed), or **Cancel**; click **Continue**. [D]
5. For other changes, unsell, edit and resell. [D]

Vendor and sales tax still recalculate. The official KB says the lock applies in ServiceTitan, not inside the Field Mobile App. [D]

### How to unsell a sold estimate
1. Needs **Sell/unsell estimate**. The Unsell option appears if the estimate has a job, opportunity or signature and no Converted items. [D]
2. If a job was booked from it, first open the job invoice and delete each estimate-sourced task (**OK**, then **Yes** to free the estimate item; **No** keeps it Sold but un-bookable). [D]
3. Unsigned: **Follow Up > Sold Estimates**, open it, click the opportunity number, click **unsell** beside Status (or **Unsell** on the estimate page). Status returns to Open. [D]
4. Signed: from the opportunity click **View Sold Estimate**, **Duplicate** (opens Open), open the invoice via **Pending**, **Delete** the original sold estimate. [D]

Reports: the duplicate has a new creation date and "Created By" is the person who duplicated; Sold by credit is not copied, so reassign it when reselling. [D]

### How to set up Sales Margin Control
1. **Settings > Estimates > Estimate Revenue Protection > Estimate Margin Control** (needs **Edit margin thresholds**). [D]
2. Enter **Global Minimum Margin %** (hard block) and **Global Warning Threshold %** (must be higher), **Save**. [D]
3. Optional **+ Add Rule**: pick **Role** (Employee or Technician), **Business Unit**, **Job Type**, then **Minimum Margin %** and **Acceptable Margin %**, or **No Limit**; **Save**. The most specific match wins; No Limit disables enforcement including the global values. [D]

Hard block: cannot email or sell (can print); message shows the dollar gap. Soft warning: proceed after reviewing. The email screen disables checkboxes for below-minimum options; the opportunity's Sell/Convert button is disabled. [D] Example: global minimum 25%, a $10,000 estimate at 18% is blocked. [D] In the Field Mobile App checks need a connection; offline shows "Pricing not validated" and you can continue, then ServiceTitan checks after reconnect. [D] Margin excludes commissions and bonuses. [D]

### How to show gross margin to technicians
1. Turn on **Display Gross Margin for Estimates** per technician (off by default; works for managed, non-managed and installers). [D]
2. Technician opens **Estimates**, estimate details, taps **View** on the **Gross margin** row. It shows even without margin rules, recalculates live and needs internet. [D]

### How to work unsold estimates
1. **Follow Up > Unsold Estimates**; filter by business unit, job type, technician, status (Open: Not Attempted, Unreachable, Contacted; Won; Dismissed) and dates. [D]
2. Open the opportunity, **Call the customer**, then **Log a follow-up**: notes (templates available), next date, and **Successfully reached the customer** (sets Contacted; otherwise Unreachable, which cannot be undone). [D]
3. Edit estimates, **Add an estimate**, or **Sold/Convert**. [D]
4. If the customer declines one option, **Dismiss** that estimate; if they want no contact, **Dismiss** the opportunity; **Reopen** later (filter Dismissed). No bulk dismiss. [D]
5. To change the follow-up date, edit the estimate > Price Details > **Follow Up On**. [D]

Technicians can work opportunities in the app (**Account > Opportunities**), edit estimates and view the audit trail with the right permissions. [D]

### How to automate unsold-estimate follow-up
1. **Email auto-resend**: set in the estimate email template (step above); runs until accepted or dismissed; separate from Marketing Pro. [D][V:DxfjY6RZybw]
2. **Marketing Pro SMS**: **Marketing > Pro Campaigns > Create Campaign > SMS Text Message - Transactional Campaigns**, name it (60 characters), **Start Building**: set goal **Unsold Estimates**, add a tracking number, build the audience (Estimates, Customer and Location filters; Won and Dismissed are excluded automatically), write the message. Needs Chat on; launches the next day at the earliest; texts the oldest mobile number with Marketing updates and Job Notifications on. [D]
3. **Virtual Agent**: modes Notify and Handoff, Convert and Book, Convert/Hold/Parts-Arrival Reschedule; two-way texting from the estimate details with a secure approval link. Do not run it with Marketing Pro for the same customers. Convert and Book needs **Agent Settings > Job Types** booking enabled and a minimum wait. [D]
4. **View alert**: a "viewed" alert tells your inside sales rep to call while the customer is reading. [D][V:oLeaEeqsQQQ]

### How to offer financing on estimates
1. Office: search Settings for "financing" (Integrations). On **Providers** set the preferred provider; on **Settings** set the second-choice provider, how financing displays (total or monthly headline), estimated financing on printed estimates, hide ineligible plans, allow online applications. [V:Wo89V2ijREE]
2. Technician: **Estimates > Add or Edit Financing Provider** (one partner per job), then on an estimate **Financing Plans > Select**, tick plans, toggle the plan that shows the monthly payment, **Save**. Needs **Configure financing plans in mobile**. [D]
3. For pre-qualification in online estimates (Wells Fargo): **Settings > Integrations > Financing > Settings tab > Presentation** allow online applications, choose a second-look provider; only on emailed estimates with the link. [V:r2sr0yiFqAA]

### How to add estimates to a job after it closed (older workaround)
In 2021, a technician needed "Access Follow Ups" and "Edit Estimates In Follow Up", created even a blank estimate while open, answered No to deleting it at close-out, then duplicated it from Follow-Ups. [V:UNFLxaZCEGs] Current steps are in an official article; see Unverified items.

## Best practices and benchmarks
- **Make options easier than skipping them.** A 2020 argument from a ServiceTitan trainer: rewards and reprimands fade; one-tap proposal templates last. [V:YNAbTMnK4FM]
- **Start with 80/20.** Template the jobs technicians repeat; minimum good and better with the membership on better; have a technician "race" using templates (2025). [V:JWyTNCK1dY8]
- **Rule-based proposals.** A 2026 executive says few technicians build three options; rule-based builders can force good, better, best. [V:Lk7b-TFrNr8] One 2026 HVAC operator gets five options per job from size, SEER and type; technicians remove ones that do not fit. [V:j4r-fXNEAT8]
- **Anchoring (third-party, 2021).** A sales trainer claimed about 40% choose premium or mid with cheapest-first versus about 80% premium-first, and quote monthly payments first. [V:wq49rnQN4-M]
- **Online link.** An operator in 2026 said 20 to 25% of follow-up sales came from the accept button, and it cannot be replicated in third-party tools. [V:OqSXADwDxao][V:LFbi92kBPdM]
- **Cadence.** One 2025 office: email next day, 48 hours, day nine, SMS at day 30 (estimates good about 30 days). [V:qvrn1RGm5tA] A 2026 operator: one next day, three in week one, campaigns about 60 days; roughly a quarter of "no" customers change their mind. [V:LFbi92kBPdM]
- **Act on views.** Call on view alerts; one team aimed for under two minutes (2026). Debrief unsold jobs next morning. [V:v_WHMqOT3yo]
- **Financing.** Vendor figures (2025): 12% higher close rate, 13% higher average ticket, 32% choose best with good-better-best. Lead with the monthly price. [V:nAH0EWcY0X8][V:Wo89V2ijREE]
- **Titan Advisor measures (2024 to 2025; points changed January 2026):** over 60% of under-threshold jobs with an emailed estimate (4 points); three options per job; 25 items with upgrades and recommendations. [V:uP_XXhI2MKo][V:ky7o3abSZMo][V:dbp90FMoa3g][V:5mpOskNOeQE]
- **Margin.** Start with a realistic global minimum, keep the warning above it, reserve No Limit for trusted roles. [D]
- **Protect price.** Restrict the price-update permission. [D]

## Troubleshooting and gotchas
- **Template missing in the app:** not in a published proposal, business units do not match, or items lack an active category; technicians should refresh the pricebook. [D][V:dbp90FMoa3g]
- **Cannot edit a sold estimate:** price protection; unsell, edit, resell. [D]
- **Cannot unsell:** estimate tasks still on the job invoice, or you lack **Sell/unsell estimate**. [D]
- **Signature cannot be removed once items are invoiced;** recreate the estimate. [D]
- **Opportunity not created:** estimate built at call booking without a job. [D]
- **Dynamic price unchanged after editing material cost on the estimate:** it only lowers margin; update the pricebook, then remove and re-add the task (2023). [V:z8SUgFrsy3s]
- **Duplicate follow-up texts:** Marketing Pro and Virtual Agent both running. [D]
- **Flood of alerts:** a 2025 roofing owner reported 3,000 texts from an unsold-estimate email campaign with notifications on. [V:F8tL5OMe5Ng]
- **Cost double counts on a PO'd item:** use the price book item checkbox **exclude estimated cost from invoice** (Release 79, July 2026). [V:kmnc_PO3gRc]
- **Construction double costing:** book from the project. [D]
- **Custom PDF proposal:** a PDF smart form can fill from the estimate with codes (E1 i1n, i1d, i1p for item name, description, price; E1 t for the total), supports line items 1 to 18 only, and reads the first estimate on the job, so move the sold option to first position (2023). [V:XyyVXXgkeao]

## Changed over time
- **Before late 2020:** templates were built by booking a fake job and did not update with the pricebook; the new builder (Nov 2020) syncs and a converter followed in December. [V:bY1CeTOHc8w][V:b4RePGiZsbM]
- **2021:** estimate authorization versus invoice authorization signatures; a CSM could disable "enable separate authorization paragraph for estimates" (not re-verified). [V:0JxDB4Uiry8]
- **2022:** redesigned office builder with keyboard shortcuts (X then T/E/M/F/I) and a margin side panel; mobile presentation redesign with HVAC Pack. [V:CRxid2K0gks][V:kIaEfpIiqRs]
- **2023 to 2024:** proposal template categories; auto proposals (Jan 2024); email selected estimates; notes tabs; configurable services; link expiration was fixed at 60 days then became configurable (May 2024). [V:Mot6AO6VfYw][V:ZTVZWwrtRFw][V:DxfjY6RZybw]
- **Oct 2024:** Wells Fargo and Synchrony became integrated financing partners, with a financing dashboard. [V:7wMuBo0YAjg]
- **2025:** new customer portal (spring); new Field Mobile App (Oct). [V:9cmCAZm_5wg][V:f7KWEqbGGLk]
- **Jan 2026 (Release 76):** margin enforcement alerted only. **Aug 2026 (Release 80):** hard block plus warning tier and rules by role, business unit and job type. [V:xsi1AAMZJVI][V:r2sr0yiFqAA][D]
- **Sep to Nov 2026:** Virtual Agent unsold estimates (early access, then all Virtual Agent accounts); sign now pay deposit later (Release 82); price lock and mobile gross margin (Release 83). [V:WkE08NQoMGw][V:BGaWU9Tg7YY][V:rUTlUMUFJa8]

## Variants by business type
- **Residential:** options, financing, margin control, mobile gross margin; Virtual Agent unsold goal is residential, US and Canada. [D]
- **Commercial:** apply client-specific rate sheets on estimates; Estimate Restriction targets commercial; complex bids can be imported. [D]
- **Construction:** sold estimate items feed Budget vs. Actual by project and category label; project labels and budget codes stay editable on sold estimates; book jobs from the project. [D]
- **Roofing and exteriors:** spec-based templates, measurement integrations (EagleView, GAF QuickMeasure, Hover), Structures for insurance estimates, Contracts (early access). [D][V:sDZlgQabZQw][V:gmPwC74nLQo][V:cow04ray05M]

## Related guides
pricebook-pricing, field-mobile-app, invoicing-payments-financing, crm-leads-sales, customer-communication, marketing-pro, ai-atlas-agents, titan-advisor, roofing-exteriors, commercial-construction, booking-scheduling, memberships-agreements, job-costing-profitability, setup-admin, release-timeline.

## Official docs
- Protect the price of a sold estimate - https://help.servicetitan.com/docs/protect-the-price-of-a-sold-estimate.md
- Protect signed prices (Release Hub) - https://help.servicetitan.com/release-hub/docs/protect-signed-prices-with-the-enhanced-sold-estimate-price-editing-experience.md
- Unsell sold estimates - https://help.servicetitan.com/docs/unsell-sold-estimates.md
- Sell estimates in ServiceTitan - https://help.servicetitan.com/docs/sell-estimates-in-servicetitan.md
- Understanding ServiceTitan Vocabulary: Estimates - https://help.servicetitan.com/docs/understanding-servicetitan-vocabulary-estimates.md
- Manage Estimates settings - https://help.servicetitan.com/docs/manage-estimates-settings.md
- Set up and use Sales Margin Control - https://help.servicetitan.com/docs/set-up-and-use-sales-margin-control.md
- Use Sales Margin Control in the Field Mobile App - https://help.servicetitan.com/docs/use-sales-margin-control-in-fma.md
- See an estimate's gross margin percentage - https://help.servicetitan.com/release-hub/docs/see-an-estimate-s-gross-margin-percentage-in-the-field-mobile-app.md
- Create estimate templates - https://help.servicetitan.com/docs/create-estimate-templates.md
- Create and edit estimate proposal templates - https://help.servicetitan.com/docs/create-proposal-templates.md
- Add and edit proposal types - https://help.servicetitan.com/docs/add-proposal-types.md
- Use Configurable Services with Pricebook and Pricebook Pro - https://help.servicetitan.com/docs/configurable-services-with-pricebook-pro.md
- Set up spec-based estimate templates - https://help.servicetitan.com/docs/set-up-spec-based-estimate-templates.md
- Add and edit estimates in ServiceTitan - https://help.servicetitan.com/docs/add-and-edit-estimates-in-servicetitan.md
- Estimates and Proposals in ServiceTitan Max - https://help.servicetitan.com/docs/estimates-and-proposals-in-servicetitan-max.md
- Present and sell estimates in the Field Mobile App - https://help.servicetitan.com/docs/present-and-sell-estimates-in-fma.md
- Use Online Estimates - https://help.servicetitan.com/docs/use-online-estimates.md
- Set up Online Estimates View Preferences - https://help.servicetitan.com/docs/set-up-online-estimates-view-preferences.md
- Collect payment in online estimates - https://help.servicetitan.com/docs/collect-payment-in-online-estimates.md
- Follow up on opportunities - https://help.servicetitan.com/docs/follow-up-on-opportunities-1.md
- Follow up on unsold estimates for Roofing - https://help.servicetitan.com/residential-s-r/docs/follow-up-on-unsold-estimates-for-roofing.md
- Manage opportunity follow-ups (Release Hub) - https://help.servicetitan.com/release-hub/docs/manage-opportunityfollow-upswith-an-enhanced-interface.md
- Create Unsold Estimates Campaigns using SMS - https://help.servicetitan.com/docs/create-unsold-estimates-campaigns-using-sms.md
- Recover unsold estimates with your Virtual Agent - https://help.servicetitan.com/docs/recover-unsold-estimates-automatically-with-your-virtual-agent.md
- Update Booking Sold Estimate settings - https://help.servicetitan.com/docs/update-booking-sold-estimate-settings-1.md
- Manage double costing from booking a job from a sold estimate - https://help.servicetitan.com/docs/manage-double-costing-from-booking-a-job-from-sold-estimate.md
- Select a financing partner and add financing plans in the Field Mobile App - https://help.servicetitan.com/docs/select-a-financing-partner-and-add-financing-plans-in-fma.md
- Control estimate visibility (Estimate Restriction) - https://help.servicetitan.com/release-hub/docs/control-estimate-visibility-estimate-restriction-permission-competitive-sales.md
- Permission to edit an estimate of a completed job - https://help.servicetitan.com/docs/what-permission-is-needed-for-a-field-tech-to-edit-an-estimate.md
- Technicians cannot add estimates (permissions) - https://help.servicetitan.com/docs/what-permissions-are-missing-for-new-technicians-to-add-estimates-or.md
- When to use estimates and contracts in residential - https://help.servicetitan.com/docs/when-to-use-estimates-and-contracts-in-residential.md
- Not read, worth opening: Add estimates, notes, and more to completed jobs in the Field Mobile App (add-estimates-notes-and-more-to-completed-jobs-in-fma.md); Download and import estimate templates; Margin Granular Rules (Release Hub).

## Sources
- VSYy3r-QaUs | 2026-01-05 | Spec-based estimate templates
- 0o6mfgTLzqA | 2020-12-03 | Build estimate and proposal templates
- BkpGUolWbyc | 2025-06-26 | Pre-built estimate options (TAD Tune-Up)
- hTTiUspdlIs | 2023-03-15 | Do not dismiss every unsold estimate
- NqCknZO14BE | 2023-08-17 | Proposal templates from the office
- uP_XXhI2MKo | 2024-09-06 | Send online estimates
- FZDQ-gM7Md0 | 2026-07-29 | Estimate view alerts
- KNYtmZkRw3o | 2017-03-17 | Creating sold estimates
- Lk7b-TFrNr8 | 2026-11-21 | Why technician proposals fall short
- OqSXADwDxao | 2026-07-22 | Online estimate link benchmark
- ky7o3abSZMo | 2025-01-16 | Offer multiple options
- UNFLxaZCEGs | 2021-11-17 | Estimates after job closed
- qvrn1RGm5tA | 2025-10-30 | Marketing Pro and Scheduling Pro (unsold cadence)
- CRxid2K0gks | 2022-04-14 | Redesigned office estimate builder
- YNAbTMnK4FM | 2020-12-03 | Raise average ticket with templates
- JWyTNCK1dY8 | 2025-07-17 | TitanAdvisor wins
- LFbi92kBPdM | 2026-07-30 | Summer service calls podcast
- sDZlgQabZQw | 2025-07-10 | Roofing sales experience
- O1Hi7ATJ7x8 | 2025-03-20 | Getting your pricebook right
- gyYBOzXR5PU | 2017-03-17 | Converting sold estimates to jobs
- oLeaEeqsQQQ | 2026-07-16 | Follow up at the right moment
- kIaEfpIiqRs | 2022-01-15 | Mobile estimates redesign and HVAC Pack
- v_WHMqOT3yo | 2026-09-17 | Keeping the board full
- j4r-fXNEAT8 | 2026-11-26 | Dynamic pricing podcast
- f7KWEqbGGLk | 2025-10-09 | New Field Mobile App
- bY1CeTOHc8w | 2020-11-18 | Release notes ST-49
- b4RePGiZsbM | 2020-12-17 | Release notes ST-50
- dbp90FMoa3g | 2025-07-16 | Upgrades and recommendations
- z8SUgFrsy3s | 2023-02-23 | Quoting non-pricebook materials
- nAH0EWcY0X8 | 2025-08-06 | Leading with integrated financing
- Wo89V2ijREE | 2026-11-20 | Offer payment options
- 5mpOskNOeQE | 2025-10-07 | Going paperless
- wq49rnQN4-M | 2021-01-13 | Give customers options (podcast)
- 0JxDB4Uiry8 | 2021-11-30 | Fewer customer signatures
- 9cmCAZm_5wg | 2025-05-31 | New customer portal
- F8tL5OMe5Ng | 2025-09-09 | Scaling a roofing company
- gmPwC74nLQo | 2026-10-24 | Roofing estimates to Xactimate
- cow04ray05M | 2026-10-31 | Adjuster PDF to Xactimate estimate
- zty2QN5bSUo | 2026-12-02 | Roofing CRM overview
- rUTlUMUFJa8 | 2026-11-25 | Release 83
- BGaWU9Tg7YY | 2026-10-27 | Release 82
- WkE08NQoMGw | 2026-09-23 | Release 81
- r2sr0yiFqAA | 2026-08-31 | Release 80
- kmnc_PO3gRc | 2026-07-27 | Release 79
- xsi1AAMZJVI | 2026-01-08 | Release 76
- PRk6Fzy8XiQ | 2024-07-10 | Release 70
- ZTVZWwrtRFw | 2024-01-10 | Release 68
- Mot6AO6VfYw | 2023-10-05 | Release 67
- DxfjY6RZybw | 2024-05-14 | Automation features
- XyyVXXgkeao | 2023-06-15 | PDF smart forms
- 7wMuBo0YAjg | 2024-10-21 | Release 71 (financing partners)

## Unverified or conflicting items
1. **Permission name:** the Release Hub says "Update Estimate Price"; the knowledge base says "Update Sold Estimate Price". Check **Settings > Permissions** after the lock is on.
2. **Price lock scope:** the Release 83 walkthrough says nobody can change items regardless of permissions; the KB says the lock applies in ServiceTitan, not inside the Field Mobile App, and the Release Hub requires the Field Mobile App. How app edits behave is not confirmed.
3. **Margin control history:** Release 76 said alerts only; the current KB and Release 80 describe hard blocks. Current behavior is documented in this guide.
4. **Unsell wording:** the KB says a signed estimate cannot be unsold, then gives a duplicate-and-delete procedure; this guide follows that procedure.
5. **Virtual Agent third mode:** the KB (Nov 2026) says "coming soon"; Release 83 says available. Confirm in your account.
6. **Deposits:** KB labels the online deposit feature Private Preview; Release 82 describes it as a setting. Confirm with your CSM.
7. **Closed-job estimates:** the 2021 workaround is old; read the current official article before training.
8. **Signature settings (2021):** the CSM option to disable separate estimate authorization paragraphs and the Settings > Business Units paragraphs were not re-verified.
9. **Not covered in depth:** permission lists for each role, estimate document templates, rate-sheet setup, Contract Builder steps, estimate import format, and exact Titan Advisor point values today.
