---
topic: roofing-exteriors
title: Roofing, exteriors and property care
last_verified: 2026-12-10
newest_video_source: 2026-12-02
help_articles_checked: 34
---
# Roofing, exteriors and property care

## Quick answers
1. **Is there a roofing and exteriors version of ServiceTitan, and does it cost extra?** There is a Roofing and Exteriors help section and feature set, described as included with ServiceTitan. Your Customer Success Manager (CSM) confirms which features are active on your account, and several are private preview or early access. See "What this covers". [D]
2. **How does a roofing lead become a job?** A call or lead comes in, the CSR books an estimate appointment (job) or logs a follow-up, the salesperson builds estimates, unsold estimates become an opportunity in Follow Up, and sold work becomes a project for production. See "How to book a lead and track unbooked leads" and "How to follow up on unsold estimates". [D]
3. **Where do I chase unsold estimates and cold leads?** In **Follow Up** on the navigation bar: **Leads** for callers who did not book, **Unsold Estimates** for estimates from booked jobs. You need the View Follow Ups permission. See the two follow-up procedures. [D]
4. **How do I get roof measurements into an estimate?** Connect EagleView or GAF QuickMeasure (Hover is early access), order a report from the job or location, and let it fill the form behind a spec-based estimate template. You can also import a report you already have. See "How to connect a measurement provider". [D]
5. **What is a spec-based estimate template?** A template that turns form answers (measurements, options) into priced services and materials for every good, better, best option, using formulas you build. Support must enable it. See "How to build a spec-based estimate template". [D][V:VSYy3r-QaUs]
6. **How do I handle shingle colors without a service for every color?** Use configurable materials: one generic "Color Required" material that holds all color variants, then swap in the real color on the estimate. See "How to set up configurable materials". [D]
7. **Can I order materials from my distributor inside ServiceTitan?** Yes for integrated suppliers (SRS Distribution, ABC Supply, QXO are named in the articles). Link your supplier account, add catalog items to the pricebook, then send electronic purchase orders. See "How to connect a supplier". [D]
8. **How do I keep markup consistent?** Link materials to services, then build a Dynamic Pricing rule (gross margin is the recommended method) and add margin guardrails. See "How to set up Dynamic Pricing" and "How to protect margin". [D]
9. **Can ServiceTitan handle insurance (storm) work?** It has insurance estimates with structures and Xactimate-style line items, in private preview, ask your CSM. See "How to set up and create insurance estimates". [D]
10. **How does the production team know a job is sold?** Project statuses and alerts, plus Production Queue tasks built from task templates. See "How to set up production settings" and "How to use Production Queue tasks". [D]
11. **Can customers sign now and pay the deposit later?** Yes, online estimates support a deposit, an override per estimate option, and a "pay later" path. See "How to collect deposits". [D]
12. **How do I see whether a roof made money?** Project Financials and Budget vs Actual on the project, plus a setting that stops cost being counted twice. See "How to read project financials". [D]
13. **What is Property Care, and how does Aspire fit?** Property Care is the help-center home for recurring, route-based work (routing, chemical tracking, service agreements). Aspire is a separate landscape operations product that ServiceTitan acquired in 2021. See "Property care and Aspire". [D][V:OEARI_LQ1KE]
14. **What is different from residential service?** Estimates are built from specs, a sold job becomes a project, subs and crews are modeled as technicians, materials are ordered per job, and insurance may be involved. See "Variants by business type". [D][V:1LCvIxpSB-E]

**Contents:** What this covers | Before you start | Procedures (setup, leads, estimating, materials, production, money, field, property care) | Best practices | Troubleshooting | Changed over time | Variants | Related guides | Official docs | Sources | Unverified items

## What this covers and who it is for
This guide is for roofing, siding, gutter and other exterior contractors on ServiceTitan, and (in the last section) for landscaping and property care companies. It covers the lead-to-signature-to-job flow, spec-based estimating, measurements, configurable materials, supplier ordering, production and projects, deposits, margin and job costing, and what the sources say about Aspire.

Roofing and Exteriors features are described as included with ServiceTitan; your CSM confirms which are active. Several are gated: spec-based templates and the Follow Up screen need account configuration from Technical Support or your CSM, insurance estimates, Production Queue tasks and supplier catalog variations are private preview or limited release, and Hover is early access. [D] Pro products (Contact Center Pro, Field Pro, Pricebook Pro, Dispatch Pro, Marketing Pro and others) are separate packages. [D]

Typical roles: administrators and managers (setup), CSRs and office staff (booking and Follow Up), sales reps and estimators (forms, measurements, estimates), production managers and field managers (projects, purchase orders, crews). [D]

## Before you start
**Permissions named in the articles** (an administrator grants them in **Settings > People > Role Permissions**):
- *Book Job*: schedule estimate appointments. [D]
- *View Follow Ups* and *Edit Estimates in Follow Ups*: open Follow Up, log follow-ups, manage opportunities. [D]
- *Manage Pricebook*: configurable materials, Dynamic Pricing. [D]
- *Access Setting*: create or import forms in the spec-based template builder. *Create and Edit Spec-Based Template*: build or change the templates. [D]
- *Edit Business Units*, *View or Update User Employee Permissions*, *Edit Employee/Technician*: the essential settings. [D]
- *Order measurements* and *Upload measurements*: new permissions for measurements, on by default. [D]
- *View History Tab*: lets field managers see the Previous tab of All Jobs in the mobile app. [D]

**Ask Support or your CSM to confirm** (these are not self-service): spec-based estimate templates, the Follow Up screen, Collect Deposits via Online Estimate, insurance estimates, Production Queue tasks, supplier integrations, Hover, Budget vs Actual forecasting. [D]

**Have ready:** your business divisions, job type list, the sizes and coverage of the materials you buy (squares per bundle, feet per roll), your waste percentage, supplier account details, a recent purchase history from your distributor, call reasons you use, and a description of how a sold job is handed to production. Experienced users say to map each role's workflow before go-live and build the price book properly from day one. [V:v6yGWKDdKiw][V:F8tL5OMe5Ng]

**Screen note:** articles say "top toolbar" or "navigation bar". Navigation changed in 2026 (standard left navigation, then Favorites and Go to), so use search or **Go to...** if a menu is not where an article says. [D]

## Step-by-step procedures

### How to set up the roofing foundation (business units, job types, forms, roles, skills, teams)
1. Go to **Settings > Operations > Business Units** and click **Add**. Create separate units for Sales, Install and Warranty or Service. Examples from the article: *Location 1 - Retail Sales*, *Location 1 - Insurance Sales*, *Location 2 - Install*, *Warranty Service*. [D]
2. Review job types at **Settings > Operations > Job Types**. The setup checklist suggests types such as Estimate, Shingle Install, Flat Install, Warranty and Maintenance. [D]
3. Set up custom forms (for example Work Scope and Safety) in **Settings > Operations > Forms**. [D]
4. Create roles at **Settings > People > Role Permissions**. Technician roles typically cover salespeople, installers and field managers. Employee roles cover admins, CSRs, production managers and schedulers. [D]
5. Create skills at **Settings > Operations > Skills** (for example Shingles, Metal Roofing, Flat Roofing, Gutters, Siding) and attach them to technicians and job types so a flat-roof job only matches a crew with that skill. [D]
6. Create teams at **Settings > Dispatch Board > Teams Management > Create a Team** (for example Sales Team, Install Crew 1, Gutter Crew, Service Team) and add technicians. [D]
7. Import your services and materials into the pricebook and, if you use it, download Roofing Pricebook Pro and set up vendors. [D]

Tip: a person who works both in the office and the field can have an Employee and a Technician profile; the article suggests plus addressing in the email for the second one. [D] Several roofing operators model each subcontractor crew as a technician so subs can be dispatched, upload photos, see pay, submit change orders and collect payment in the app. [V:1LCvIxpSB-E]

### How to set up production settings (statuses, labels, alerts, tags, custom fields)
1. Go to **Settings > Operations > Project Statuses** and click **Add Substatus**. Main statuses are fixed; add sub-statuses such as Ready for Production, Pending Materials, Waiting for Install. [D]
2. Go to **Settings > Operations > Project Settings** and click **+ Add Label** to create color-coded labels (Color Required, Permit Item, Labor Item, Warehouse Item, Supplier Material). On the **Default Preferences** tab you can assign default labels for materials, equipment or services. [D]
3. Go to **Settings > Integrations > Alerts**, click **Add**, choose type **Project Status**, pick Email, SMS or both, pick recipients and filters, and save. Example: notify production when a project reaches *Ready for Production* or *Ready for Scheduling*. [D]
4. Go to **Settings > Operations > Tag Types > Add**. Give a name, color and importance, and tick **Conversation opportunity** to show the tag on the Dispatch Board. Examples: Gate Code, Pet on Site, Leak, Rescheduled. [D]
5. Go to **Settings > Operations > Custom Fields > Add**. Choose where it shows (**Job Record**, **Call Booking**, **Project Record**), whether it is required, and the type (Text, Numeric, Dropdown). Examples: Approx Age of Roof, Existing Roof Material. [D]
6. Go to **Settings > Operations > Job Types**, click **Edit** on a job type and set its summary fields and custom fields so the questions appear on the booking page. [D]

What you should see: after booking, the custom fields and tags appear on the job for everyone in production. [D]

### How to book a lead and track unbooked leads
Booked flow (Workflow 1):
1. A call arrives and counts as a lead. The CSR searches for the customer first to avoid duplicates, creates the customer if needed, and books a job for the estimate appointment (needs *Book Job*). [D]
2. The salesperson visits and creates estimates. If nothing sells right away, the estimates become an opportunity in **Follow Up > Unsold Estimates**. [D]

Not-booked flow (Workflow 2):
1. On the **Calls** screen, find the call, hover over it and click the classify icon. [D]
2. Choose a **Call Reason**. Reasons are set up in **Settings > Reasons** and each is marked as lead or not lead. Common roofing reasons: Wants to Think About It, Call Back Later, Not Ready to Schedule (leads); Out of Service Area, Wrong Number (not leads). [D]
3. Choose the **Marketing Campaign** (this field appears after the reason). [D]
4. Under *Follow Up Options* choose **Log a follow up** or **Don't Log a follow up**, enter the details and click **Submit and Close**. These options only show for lead reasons. [D]
5. When logging, set a **Start Date**. The article suggests one week for active considerers, two weeks for people comparing quotes, one month for seasonal timing, and three to six months for people waiting on an insurance settlement. Add a short **Summary** (for example "waiting on adjuster report"). [D]
6. Work the list at **Follow Up > Leads**. Filter by **Business Unit**, **Follow Up Start**, **Follow Up End** and **Campaign**. On a lead you can schedule the next follow-up (one week, one month, six months, custom date), add notes (pin the important one), or click **Convert Lead** to book the job. [D]
7. If an inquiry came by email, capture it as a lead with **Manual Call**. [D]

Worked example from the article: a caller asks about roof replacement costs but is not ready, the CSR picks "Wants to Think About It" (a lead reason), logs a follow-up two weeks out, and the lead shows in Follow Up. [D]

### How to follow up on unsold estimates
1. Click **Follow Up > Unsold Estimates**. [D]
2. Filter by **Business Unit**, **Job Type** (for example Estimate - Roofing), **Technician** (the salesperson), **Opportunity Status** and date range. [D]
3. Open an opportunity. Good, better and best options from one job are grouped into one opportunity, so sales are reported fairly. [D]
4. Click **Call the Customer**. If they want to buy, send them to the Customer Portal to sign the contract and log a follow-up to check it was done. If they decline, dismiss the opportunity. [D]
5. To log a follow-up, click **Log a follow-up**, pick a **Log Template** (for example Customer Contacted - Waiting on Decision) or type a note, set the next date, and tick **Successfully reached the customer** if you spoke to them. Optional ticks copy the note to the Customer or Location record. [D]
6. Use **Upload Attachments** for documents or photos and read the follow-up history at the bottom before calling. [D]

Statuses: *Open* (Not Attempted, Unreachable, Contacted), *Won*, *Dismissed*. If you do not tick "Successfully reached the customer" the status becomes Unreachable. [D] Review the list daily. [D]

Account configuration is required for the Follow Up screen: contact Technical Support or your CSM. [D] Sales reps can also see their own sales numbers in the mobile app under **Menu > Opportunities**. [D]

### How to connect a measurement provider and order or import measurements
1. Go to **Settings > Integrations > Measurement Integrations**. The GAF article words this as **Integrations > Measurement**. [D]
2. Click **Configure** on EagleView, GAF QuickMeasure or Hover. [D]
3. Connect the account. EagleView and Hover: turn on **Account Setup** or click **Sign in to** and enter the provider credentials. GAF QuickMeasure: enter the email tied to your GAF account, click **Connect**, then **Save**. [D]
4. In **Form Source Mapping** click **Create**, pick the form you use for spec-based estimates, click **Next**, and map each provider placeholder (for example [Roof Area SQ], [Eaves], [Rakes], [Ridges], [Valleys], [Hips], [Drip Edge], [Suggested Waste]) to your form field. Hover adds siding and soffit placeholders. [D]
5. Add an alert at **Settings > Integrations > Alerts** with type **EagleView Status** so you hear about failed reports. Only the assigned technicians and the person who ordered get the alert. [D]
6. To order, open the job and scroll to **Measurements**, or open the Location record and go to **Files > Measurements**, then click **Order Measurement**, pick the provider and fill the order screen (report option, delivery window, instructions, address or map pin). [D]
7. Watch the **Measurements** table: status goes from Processing to Ready. In **More** you can Create Estimate, Download (PDF, XML, JSON), View, Upgrade Report or Deactivate. A rejected order shows its reason in the job Audit Trail. [D]
8. To use a report you already have, open the measurements table on the job or location, click **Import**, choose a connected provider or **Upload from Device** (JSON, XML, PDF or Sketch), confirm the source and name, and finish. [D]

Notes: ordering from the Location record lets you start before a job exists. Maps allow up to 30 pins per order and multiple pins are only for commercial or multi-family property types. [D] The [Predominant Pitch] value is text (such as "3/12"), so use it in IF statements, not in arithmetic. [D] Hover captures photos on site and is early access (waitlist). [D] In the mobile app, reps can order and view measurements from the job; see the mobile article listed under Official docs. [D][V:sDZlgQabZQw]

### How to build a spec-based estimate template
1. Ask Support or your CSM to enable spec-based templates (roofing onboarding normally sets up default templates). [D][V:VSYy3r-QaUs]
2. Click **Pricebook > Templates**, open the **Create** dropdown and choose **Spec Based Template**. Enter a **Spec Based Template Name** (for example *Roofing* or *Roofing and Gutters*), optionally a **Business Unit** and a summary, then **Continue**. [D]
3. **Step 1, Select Form.** Pick, import or add a form. For a new form, set Status to **Published**, choose Office Side Only or Both Office and Technician Sides, tick **Job** under Assigned to, optionally add tags, then **+Add new item** for each question. The **Header** you type (for example [LF Eaves]) is what formulas refer to. Types: Number, Radio Buttons, Dropdown. Conditional logic is recommended for roofing. [D]
4. **Step 2, Select Source (optional).** Choose a connected measurement integration or click **Setup**. [D]
5. **Step 3, Select Proposal Type.** Pick Good-Better-Best or add your own with **+ Add Proposal Type**. [D]
6. **Step 4, Set Up Estimate and Create Formula.** Add Services, Materials, Other Direct Costs, Discounts and Fees, or Item Groups. For each item click **+ Create Formula**. Use the **Roofing Formula Glossary** for starter formulas (red fields: replace with your form field; orange fields: enter the manufacturer's coverage per unit), type **[** to pick form fields, and test in **Test Formula**. Use **Copy** to apply items to the other options. [D]
7. Or fill an Excel rules file: **Pricebook > Spec Based Templates > Step 4 > Import**, and review **Import History** afterwards. [D]
8. **Step 5, Review and Finalize.** Click **Save and Publish** (or **Save as Draft**). [D]

Item groups: a parent service with hidden child materials appears as one line to the customer but all children still count toward cost and material lists. Set the parent formula to 1. Linked child items show a chain icon and inherit the parent's formula. [D]

Example of a dropdown formula from the article: IF([drip edge] = "yes", 14, IF([drip edge] = "no", 10, IF([drip edge] = "", 0, 20))). Radio and dropdown answers only work inside IF statements. [D]

What it looks like in the field: the form shows a **Generates estimate on completion** tag; after **Complete**, estimates arrived in about 25 seconds in the presenter's demo, with a link icon back to the template. [D][V:VSYy3r-QaUs] A non-roofing example (septic) used a single estimate and "on if answer is 1" formulas just to choose the right items. [V:VSYy3r-QaUs]

### How to create, edit and duplicate spec-based estimates
1. Open the job, scroll to *History* and click the **Files** tab. [D]
2. Find the form tagged **Generates estimate on completion** and click **Create**. If measurement integration is on, pick **Existing Measurements** (choose the provider) or **Manual Input**. [D]
3. Fill the form and click **Save**. Estimates generate in the background; refresh the job page to see them. [D]
4. The older route still works: **Job Actions > Add an Estimate**, then the spec-based tab, pick the template. [D][V:VSYy3r-QaUs]
5. To change a finished form, click **Edit**, update, **Save**, then choose **Replace Existing Estimates** (old ones become Dismissed, new ones Open) or **Create Additional Estimates** (old stay Open). New names get a number, such as Good 1, Better 1, Best 1. [D]
6. To start a fresh set, click **Duplicate** and choose **Create Blank Copy** or **Retain All Data**. [D]
7. A spec-based template is locked: forms attached to an active template cannot be edited, and a proposal type or option tied to one cannot be edited, deleted or deactivated. Changing the form or proposal type on a built template removes its pricebook items and formulas (a warning appears). [D]

Best practice from the article: use Replace when the customer wants updated pricing, Create Additional to offer scenarios. [D]

### How to set up configurable materials (colors and variants)
1. In **Pricebook > Materials > Add Material**, create one material per color with a full name (brand, product, color, for example *GAF - Timberline HDZ Weathered Wood*), category, unit and vendor. Enter the vendor cost on the Primary Vendor section. Use duplicate to speed this up. [D]
2. Create one generic material named with no color plus "Color Required" (for example *GAF - Timberline HDZ - Color Required*). Optionally add a Color Required project label. [D]
3. Open the **Configurable Materials** tab, tick **Enable Configurable Materials**, click **Set Cost As** (min, max, average or manual), then **Add Material** and select all color variants, **Save**. [D]
4. In **Pricebook > Services > Add Service**, create a service per generic material (for example *Shingles - GAF Timberline HDZ*) and attach the generic material on its **Materials** tab. Variants do not need their own services. [D]
5. Test: add the service to an estimate, then **Action > Select Variant** next to the material and confirm the price follows the variant. [D]

If a supplier catalog is connected, importing the generic item brings its variants automatically, and all variants link themselves. [D] Do not use the Centralized Pricebook when creating roofing configurable items under Enterprise Hub. [D] If prices do not change: check each variant has a vendor cost, that Dynamic Pricing uses **Exact Cost Variation** for configurable services, that the toggle is on, and that every variant is linked. [D]

Since ST-83, swapping a color on a sold estimate keeps the signed total and shows a dialog if the new color changes the price, so you choose to absorb or change it deliberately. [D]

### How to connect a supplier, add catalog items and send purchase orders
1. Request the integration (SRS Distribution is listed as private preview with an interest form; ABC Supply, QXO and others are named elsewhere), then activate it at **Settings > Integrations > Vendor Integrations > Full Procurement**. [D]
2. Work the three setup steps: **Link Vendors** (only replenishment vendors not used in another integration), **Verify Supplier Account Number**, **Map Account** (click **Manage Accounts**, assign Business Units to each branch, choose a **Primary** account), then **Activate**. [D]
3. Go to **Pricebook > Pricebook Connect > Catalogs**. Either click **Upload Purchase History** (request it from the supplier first) or browse categories and **Add to Pricebook**. Adding a parent item also adds its variants. [D]
4. Under the Materials **Settings** (next to Edit Mode), set **Set cost as** to Minimum, Maximum, Average or Manual. Manual stops automatic updates. [D]
5. In **Pricebook Connect > Updates > Auto**, turn on **Auto Update** for costs (recommended). Costs update nightly. [D]
6. Create a PO in the **Inventory** or **Purchasing** tab > **Purchase Orders > Create New**, add items from the Pricebook or the vendor catalog, then click **Send as Electronic Delivery**. Use **Check Vendor Inventory** and **Review Stock Levels** to compare quantity and price with the branch. [D]
7. Track status in **Purchase Orders**: rejected POs show under **Pending**, accepted under **Sent**. Add alerts at **Settings > Integrations > Alerts**, type **Purchase Order**, status *Electronic Purchase Order Rejected* or *Accepted*. [D]
8. Enterprise accounts can map supplier branches to Business Units in step 3 so costs follow the division; with no match, costs come from the default branch. [D]

To use materials on an estimate they must be linked to a service (Pricebook Pro links base materials to services through Titan Intelligence, plain Pricebook needs manual linking). [D] Commercially, field teams describe the estimate's material list turning into the PO and crew pick lists, with drop-shipped materials and no inventory carried. [V:sDZlgQabZQw][V:1LCvIxpSB-E]

### How to set up Dynamic Pricing for roofing
1. Enable *Dynamic Pricing* in Feature Configurations (multi-account customers contact Support) and make sure you have *Manage Pricebook*. Link materials to services first and make sure they have costs. [D]
2. Go to **Pricebook > Pricing Builder > Dynamic Pricing > Create Rule > Dynamic Pricing**. [D]
3. Assign categories (one rule per category). [D]
4. Set the **Billable Rate**: enter $0.01 if you pay subs or piecework (labor comes from linked materials); with hourly installers enter an average or highest crew wage. [D]
5. Configure markup: **Individual** (recommended), materials by **Gross margin** (recommended), and enable **Equipment** with the same rule (required even if unused). Example tiers: items $0 to $200 at 40% gross margin, $200.01 to $1,000,000 at 45%; adjust to your market. Set the Configurable Services Price Rule to **Exact Cost Variation**. [D]
6. Optional: add a surcharge (flat dollar or percent of project cost) and apply the rule to specific Business Units. Review, name and save. [D]

All new estimates pick up changes to the rule. A service with no amount in the Dynamic Price column has no material cost or is outside the rule's categories. [D]

### How to protect margin (Estimate Margin Control)
1. Go to **Settings > Estimates > Estimate Revenue Protection > Estimate Margin Control**, **Margin %** tab. [D]
2. Enter a **Global Minimum** and a higher **Global Warning Threshold**. [D]
3. Click **Add Rule** to set a different floor for a role, business unit, job type or any combination, or **No Limit** to turn enforcement off for that work. [D]
4. Between warning and minimum the seller sees a warning and can continue. Below the minimum the estimate cannot be emailed or sold and the tool shows the dollars needed; printing still works. [D]

Reps can also see an estimate's gross margin percentage in the mobile app when the permission is on. [D]

### How to set up and create insurance estimates
Private preview: ask your CSM. [D]
1. **Settings > Estimates > Structures**: review the pre-filled structure names (Dwelling, Detached Garage and others common in Xactimate), add your own, drag to set the order they print. [D]
2. Optional, with spec-based templates: in the template's proposal type, create two options (a standard estimate from your pricebook and an insurance estimate holding Xactimate catalog items). In the insurance tab, create item groups and link each to one or more structures; choose whether the group name shows the structure or the group name. [D]
3. In **Settings > Operations > Forms** add a **Checkbox** question to the form (for example "What structures are you servicing on this estimate?"). Then in **Settings > Estimates > Structures > Form Mapping** click **+ Add Form**, choose the form and question so checkboxes stay in sync with active structures. [D]
4. To create one manually: **Job Actions > Add an Estimate > Build Estimate**, set **Estimate Type** to **Insurance**, add item groups and choose a structure for each. [D]
5. To create from the template: **Job Actions > Add an Estimate > Spec Based Estimate**, pick the form, tick structures and **Save**. You get a good-faith (retail) estimate and an insurance estimate with groups per structure. [D]
6. Collect the customer's insurance details on the job first. The insurance estimate has an **Insurance Financial** section (ACV, RCV, O&P, Tax, NRD, Supplement Totals) that fills after pricing is applied. [D]

Expect $0 on Xactimate catalog lines until priced through the Xactimate integration or the optional AI PDF parser, which reads an adjuster PDF and highlights differences (always review its output). [D] Setup and use articles for the Xactimate integration are referenced but were not available to read. [D] Videos describe a guided inspection form that turns photos and damage notes into line items, a two-way Xactimate link that creates a project there and brings prices back, and a supplement tracking tool still being built. [V:gmPwC74nLQo][V:cow04ray05M][V:UrbVt2JgcIU]

Why the inspection form matters: a 2026 product leader said reps often are not experienced, follow a formula and do not build the adjuster scope, so the weak point is the handoff from inspection photos to whoever builds the estimate. Add a handoff checklist (damage notes, measurements, labeled photos) and have the estimator review reps' photos. [V:QBN7v-2n0rM] The same speaker said ServiceTitan positions AI to package photos with the right line items so reps can spend time with adjusters, and asks owners to test any CRM against insurance work (scope upload, supplements, carrier tracking). [V:rOe6p4LktRM][V:RRKG4mbM74w]

### How to use Production Queue tasks
Private preview: ask your CSM; also needs account configuration. [D]
1. Open **Production Queue** on the navigation bar. It opens filtered to your tasks; switch **Task View** or **Project View**. Filter by due date, assignee, status, customer, production or project manager, work stage, job type, sold by, job or project number. [D]
2. On the job, scroll to **Tasks > Production Tasks tab > More > Apply Task Template**, pick the template (for example Roof Install, Siding Install) and **Apply**. Tasks arrive in sequence with dependencies. [D]
3. Assign each task to a user and set due dates. Unassigned tasks do not appear in the Field Mobile App. [D]
4. Open a task to edit stage, assignee, due date, description, subtasks and attachments, chat or email from it, and set status: In Progress, Waiting for Reply, Completed or Won't Do. [D]

The pipeline stages shown are Review and Approval, Order and Schedule, Execution and Closeout, each with a count. [D] An operator running many roofing companies described a similar flow by hand: the sold alert reaches production by text and email, who pull the permit, order the dumpster and materials, schedule the sub, and aim for a roof on within 48 hours. [V:1LCvIxpSB-E]

### How to collect deposits on online estimates
1. Ask Support or your CSM to enable *Collect Deposits via Online Estimate*. [D]
2. Set the global default at **Settings > Estimates > Estimate Deposit**. [D]
3. On the **Email Estimate** screen, edit the percentage or enter a dollar amount per estimate option, use **Adjust Selected deposit** for several at once, or switch the deposit off if it was collected on site. Sold estimates are locked. [D]
4. The customer signs online and can choose **Pay later**, returning through the same link to **Pay Deposit**. To prompt payment on a sold estimate with no deposit, resend it from the Estimate Email screen. [D]

Examples from the notes: 20% on a standard shingle option and 30% on premium metal, or a flat $3,000 matching the insurance deductible. [D] Release headlines also mention overriding deposit defaults and resending contracts for signature in the Field Mobile App (ST-81). [D]

### How to read project financials and keep job costing clean
1. Open the project and view **Project Financials** (needs Budget vs Actual enabled and account configuration from Support). It shows Contract Value, Total Budgeted Expense, Cost to Complete, Change Orders, Cost Adjustments, Actual Expense by category (Material, Equipment, Labor, Subcontractor, Permit, Other Direct Costs, Rentals), Actual and Budgeted Margin, Earned Revenue, open invoices and payments, and labor hours and cost. [D]
2. Use the **Actual / Forecasted** toggle; it resets to Actual on each load. Forecast values are saved in the Budget vs Actual table. [D]
3. To stop double counting of procured materials, turn on **Exclude Estimated Cost from Invoice** for the pricebook material, equipment or other direct cost. The price still carries to the invoice, the cost does not, so only the requisition or PO cost counts. [D]
4. Card spend can flow to a job or project with Ramp Expense Management (ST-82). [D]

Outcomes reported by users: tying vehicle arrival to timesheets for labor accuracy, and a roofing company with about 42 staff and $14 million revenue saying job costing is accurate "to the penny" for on-site hours (2026, testimonial). [V:bWklfV-B0TE]

### How to manage a roofing job as a field manager in the mobile app
1. Open **View all** next to Today's schedule. Tabs: Today, Upcoming, Previous (needs *View History Tab*), Paused. [D]
2. Open the job to see technicians, summary, special instructions, tags (for example *Purchase Order Pending*), measurement PDFs and media. [D]
3. Dispatch and arrive; status moves Scheduled, Dispatched, Arrived. [D]
4. Open **Purchase Orders**, check vendor, amount and status, and tap **Start Receiving** when materials arrive. [D]
5. Complete and **Send** required forms before collecting payment, add photos with **Add > Take Photo or Video / Upload**, then email the invoice. [D]

A 2026 product update said the "do the job now or later" prompt can be switched off per job type for reps who sell and finish work; the setting location was not stated. [V:iAdQYfXi8Eo]

### Property care and Aspire
**What the help center calls Property Care.** The Property Care home describes recurring, route-based work. Setup checklist: customer and location records, **Zones**, **recurring service types**, tags for the route map, business units, and Chemical Tracking in the pricebook. Routing needs the *View Dispatch Board* permission; new addresses are auto-verified for GPS. Chemical Tracking is rolling out to a limited number of pest control, lawn, and pool and spa accounts and needs the Purchasing module and account setup. [D] Service agreement templates and minimum spacing between visits are also listed. [D] The ST-83 notes use pool, pest, lawn and landscaping examples for this industry: guided booking question steps, campaign scripts, a gross margin percentage in the mobile app, and protected sold-estimate prices. [D]

**Aspire.** Aspire is landscape operations software (estimating, work tickets, contracts, scheduling, billing). [V:DMAJZMfPufI] ServiceTitan announced it would acquire Aspire in June 2021, and Aspire said it would keep operating as it does today. [V:OEARI_LQ1KE] Later episodes call it a sister product. [V:tm0oUXPMOAw][V:LN8gfZFMAk4] The only help-center article found is that Convex (a commercial prospecting tool) can push *Qualified* leads to Aspire. [D]

**How to send Convex leads to Aspire** (needs your CSM):
1. Give your CSM the Aspire API client ID and secret and your Convex Org ID; optionally a lead source ID, branch ID and user matching on or off. [D]
2. In Convex go to **Targets**, open a target list, select the *Qualified* leads, click **Export**, then **CRM**. [D]
3. In Aspire go to **Properties** and open the pushed target. A Property, its Contacts and Property Issues (tasks) are created, not an opportunity; promote an issue to an opportunity yourself. [D]

**Aspire rollout lessons from landscape operators (2025 to 2026).**
- A contractor reached live use in about 90 days (improvements division by March 1, maintenance by April 1) with an owner-level commitment, a weekly standing meeting with rotating leaders and a countdown clock. [V:DMAJZMfPufI][V:eryCmWqQo4k]
- The hardest part was the sales-to-operations handoff: checked boxes, photos and descriptions decide whether crews can execute and finance can invoice. [V:DMAJZMfPufI]
- Set up direct and indirect time on tickets to see drive-time loss; they plan snow season in summer with zero-dollar tickets. [V:DMAJZMfPufI]
- Name the problems first, do the basics, understand your contracts before configuring, and track labor hours and gross margin. [V:09Qcav8789U]
- Use a super user per office, ask for the end goal, run old and new systems in parallel only briefly, and train before go-live because bad data is slow to clear. [V:LN8gfZFMAk4]
- A cross-department SOP group mapped inquiry to maintenance handoff; check in weekly after a change, then at six months. [V:tm0oUXPMOAw]
- A commercial landscape CEO (2025) did a three-month re-implementation of his Aspire lead-to-invoice processes because the SOPs dated from his 2021 go-live, and cited an industry survey where 54% called client retention vital; his own retention fell to 84% in 2024 and recovered to about 96% in 2025. [V:3nGiKgHi6aE]
- Aspire leadership said it plans customer success managers specialized by company size, one-on-one implementation managers and a data import team (plans as of September 2025). [V:d7EsQNNjlJk]

## Best practices and benchmarks
- **Speed to lead.** A 2026 vendor-cited report says 51% of contractors take over two hours to follow up on a lead; be the first call or text, including evenings. [V:Wj6V_Fv7OyE] Feed every lead source (ad portals, chat, forms) into ServiceTitan so the CSR follows up at once. [V:1LCvIxpSB-E]
- **Cost of a lost lead.** An operator-side guest put a roofing lead at $300 to $700 and a wrong rep assignment at up to $30,000 on one roof (2025 and 2026, self-reported). [V:1LCvIxpSB-E][V:FgLGaTh4e2E]
- **Let CSRs only book.** Rep assignment by Dispatch Pro using conversion history, then an instant sold alert to production. [V:1LCvIxpSB-E]
- **Itemize.** Itemized materials let you mark up for overhead and profit rather than guess per square. [V:sDZlgQabZQw]
- **Measure reps by close rate and gross profit.** Owners in 2026 testimonials found top revenue sellers had the lowest close rate and gross profit. [V:6X8BEGUlvTY]
- **Daily numbers.** One founder keeps three things on a 6 a.m. text report: sales, bookings and cash, with leads reviewed weekly (2026). [V:f2LetHEuASU] A roofing sales funnel (lead, appointment, inspection, estimate, sold) was previewed in August 2026. [V:UJfT6qP1jlE]
- **Profit, not revenue.** Set revenue and profit targets together and watch the field-to-office headcount ratio (2026 vendor leader). [V:AA2ee6gZtFg]
- **Plan cash for insurance work.** A 2026 ServiceTitan product leader said average roof claims take 45 to 90 days. Documentation shortens scope arguments. [V:g3hrro7Fitc]
- **Adoption is the metric.** Get the core flow live, then analytics; name a champion, read every release note, and pilot with one or two people. [V:sDZlgQabZQw][V:GsVzlK9NzY0] Build time reported: about six weeks (commercial roofer, live September 2024), just under two months (a roofing partner, 2026), about three months by cloning a finished setup. [V:fzkx1NgDxKE][V:PRdX6a3MuQU][V:1LCvIxpSB-E]
- **Test automations small.** An unsold-estimate email campaign with notifications on sent managers 3,000 texts (2025). [V:F8tL5OMe5Ng]
- **Photos.** One early adopter used CompanyCam through the integration; a commercial roofer said dispatch connects to it automatically (2025, 2026). [V:F8tL5OMe5Ng][V:fzkx1NgDxKE]
- **Short online booking forms.** Send a Scheduling Pro link right after a web form, keep the form short and phone to confirm (2025). [V:v6yGWKDdKiw]
- **Start fleet tools early.** Begin telematics when the fleet is small, framed as routine (2025). [V:c_VkUnupt7k]
- **Adopt on purpose.** A roofing-industry association leader (2025) named two common failures: not knowing what to ask vendors (integrations, data export, who owns your website and customer data) and having no internal champions; no one tool does everything, so ask how tools work together. [V:dOyDagV8EwY][V:7P-lIEI66wc]
- **What roofers say changed (2026 testimonials, vendor-selected).** Live visibility into leads, jobs, KPIs and stage time; booking from one screen instead of several calendars; documents, accounting and marketing in one place rather than bolted-on tools; fewer data-entry roles and about $500K overhead saved in one company's account. Treat as claims, not benchmarks. [V:OJacK9L-KNc][V:7wVjfH9Msog][V:LOtYyVMATXo][V:qUDkvLxNSn4][V:JATvupmVSa0]
- **What the December 2026 promos say the flow covers.** Automatic lead follow-up, rep scheduling by availability, proximity and performance, measurement orders in seconds, an inspection report from the phone, proposals and insurance-ready quotes without re-keying, proposal to signature to deposit, and live prices and inventory before ordering. Several of these are described only in marketing clips, so confirm each with your CSM. [V:zty2QN5bSUo][V:uVInapKwn88][V:FHe4tR2_oQE]

## Troubleshooting and gotchas
- **No spec-based forms on the job.** The feature is not enabled; contact Technical Support. [D]
- **New estimates do not appear.** Refresh the job page after saving the form. [D]
- **A template lost its items.** You changed the form or proposal type on a built template; this removes items and formulas. [D]
- **Cannot edit a form or proposal type.** It is locked to an active template. [D]
- **A formula using pitch fails.** [Predominant Pitch] is text; use it in IF conditions. [D]
- **Generic material shows $0.** Parent items have no cost of their own; costs load 24 hours after adding and variants carry the prices. Also check the default vendor and that Pricebook Connect Updates is not set to Auto Dismiss. [D]
- **Dynamic Pricing shows no amount.** Link a costed material to the service and include its category and Equipment in the rule. [D]
- **Colors do not change price.** See the configurable materials checklist. [D]
- **Production tasks missing in the app.** They must be assigned. [D]
- **Insurance estimate shows $0.** Expected until Xactimate pricing or the AI parser applies. [D]
- **Cannot add or delete items on a sold estimate.** Office staff are blocked from deleting; unsell, change, then sell again. [D]
- **MFA prompts.** From ST-82, users holding more sensitive permissions (such as Access Command Center or Manage Automations) must set up multi-factor authentication. [D]
- **Software swap pain.** Early roofing adopters said implementers sometimes did not understand roofing workflows; ask to meet the implementer and walk through your process. [V:F8tL5OMe5Ng]

## Changed over time
- **2021:** ServiceTitan announced the Aspire acquisition. [V:OEARI_LQ1KE]
- **Early 2025:** roofing was described as not officially supported; one operator cloned an HVAC tenant, ran roofing under it, made subs technicians, and later reached a repeatable model tenant. [V:1LCvIxpSB-E]
- **May 2025:** a roofing manufacturer named ServiceTitan its preferred software provider. [V:tewzAvhXT_s]
- **Mid-2025:** early adopters used workarounds and outside tools; spec-based templates and some Pro features were still rolling out. [V:F8tL5OMe5Ng][V:v6yGWKDdKiw]
- **Late 2025 to 2026:** Roofing section articles, insurance estimates, Production Queue tasks, supplier catalog variations and a dedicated exteriors delivery team arrive. [D][V:GsVzlK9NzY0]
- **July 2026 (ST-79):** import existing measurements; control cost carry-over. Before, reports had to be re-keyed and costs were counted twice. [D]
- **July 2026:** deposits could previously only use one global percentage; now per estimate. [D]
- **August 2026 (ST-80):** margin control was one global minimum that only warned; now it blocks and supports rules by role, business unit and job type. [D]
- **2026:** navigation moved to standard left navigation, then Favorites and Go to. [D]
- **Product naming:** the Margin screen was **Settings > Estimates > Sales Margin Control**, now **Estimate Revenue Protection > Estimate Margin Control**. [D]

## Variants by business type
- **Residential service and replacement:** flat-rate, repair-first; jobs and technicians as the center. Roofing instead builds estimates from specs and measurements, groups options as one opportunity, and manages sold work as a project. [D]
- **Terms (from the roofing glossary):** a crew lead, subcontractor or estimator is a *technician*; a *job* is a visit with an invoice, not "sold work"; an *opportunity* is a set of unsold estimates in Follow Up; a *project* is the folder for sold work; *equipment* can track roof, siding or gutter age for replacement offers. [D]
- **Commercial roofing:** one commercial roofer used ServiceTitan with a one-person service department, automated profit reporting and CompanyCam; commercial articles call jobs work orders. [V:fzkx1NgDxKE][D]
- **Construction:** projects, progress billing and Application for Payment are listed in the roofing help section; see commercial-construction. [D]
- **Insurance-heavy roofers:** structures, supplements, long claim times. Some acquirers pass on insurance-only businesses in non-insurance markets (2026, one buyer's view). [V:hdYNB2e0M74]
- **Property care and landscaping:** recurring routes, zones, chemical tracking, service agreements; Aspire for landscape operations. See the last procedure.

## Related guides
estimates-proposals, pricebook-pricing, crm-leads-sales, booking-scheduling, contact-center-csr, call-tracking-attribution, marketing-pro, dispatch, field-mobile-app, inventory-purchasing, job-costing-profitability, invoicing-payments-financing, reporting-kpis, pro-products, setup-admin, integrations-api, commercial-construction, memberships-agreements, ai-atlas-agents, release-timeline, product-map-and-glossary

## Official docs
- Roofing and Exteriors Home - https://help.servicetitan.com/docs/roofing-and-exteriors-home.md
- Roofing sales lifecycle overview in ServiceTitan - https://help.servicetitan.com/docs/roofing-sales-lifecycle-overview-in-servicetitan-1.md
- Manage unbooked leads from inbound calls for Roofing - https://help.servicetitan.com/docs/manage-unbooked-leads-from-inbound-calls-for-roofing.md
- Follow up on unsold estimates for Roofing - https://help.servicetitan.com/residential-s-r/docs/follow-up-on-unsold-estimates-for-roofing.md
- Create customers and book jobs from inbound calls for Roofing (not read) - https://help.servicetitan.com/docs/create-customers-and-book-jobs-from-inbound-calls-for-roofing.md
- Essential settings overview for Roofing - https://help.servicetitan.com/docs/essential-settings-overview-for-roofing-1.md
- Set up production settings for Roofing - https://help.servicetitan.com/docs/set-up-production-settings-for-roofing-1.md
- Set up spec-based estimate templates - https://help.servicetitan.com/docs/set-up-spec-based-estimate-templates.md
- Create estimates with spec-based template forms on the job page - https://help.servicetitan.com/docs/create-estimates-with-spec-based-template-forms-on-the-job-page.md
- Create spec-based estimates from forms in the Field Mobile App (not read) - https://help.servicetitan.com/docs/create-spec-based-estimates-from-forms-in-fma.md
- Create estimates with EagleView - https://help.servicetitan.com/roofing/docs/create-estimates-with-eagleview.md
- Create estimates with GAF QuickMeasure - https://help.servicetitan.com/roofing/docs/create-estimates-with-gaf-quickmeasure.md
- Create estimates with Hover - https://help.servicetitan.com/roofing/docs/create-estimates-with-hover-in-servicetitan-and-servicetitan-mobile.md
- Order and view roofing measurements in the Field Mobile App (not read) - https://help.servicetitan.com/docs/order-and-view-roofing-measurements-in-fma.md
- Import measurements you already have (Release Hub) - https://help.servicetitan.com/release-hub/docs/import-measurements-you-already-have-instead-of-re-ordering-them.md
- Set up configurable materials for Roofing - https://help.servicetitan.com/docs/set-up-configurable-materials-for-roofing.md
- Manage supplier catalog material variations in ServiceTitan - https://help.servicetitan.com/docs/manage-supplier-catalog-material-variations-in-servicetitan.md
- Onboarding guide: Supply Chain Integration for ServiceTitan Roofing Customers - https://help.servicetitan.com/docs/onboarding-guide-supply-chain-integration-for-servicetitan-roofing-customers.md
- Link materials to services for Roofing (not read) - https://help.servicetitan.com/docs/link-materials-to-services-for-roofing.md
- Set up Dynamic Pricing for Roofing - https://help.servicetitan.com/docs/set-up-dynamic-pricing-for-roofing.md
- Set up insurance estimates - https://help.servicetitan.com/docs/set-up-insurance-estimates.md
- Create insurance estimates in ServiceTitan - https://help.servicetitan.com/docs/create-insurance-estimates-in-servicetitan.md
- Use tasks in Production Queue - https://help.servicetitan.com/docs/use-tasks-in-production-queue.md
- Manage roofing jobs as a field manager in the Field Mobile App - https://help.servicetitan.com/docs/manage-roofing-jobs-as-a-field-manager-in-fma.md
- Customize deposit amounts per estimate (Release Hub) - https://help.servicetitan.com/release-hub/docs/customize-deposit-amounts-per-estimate-to-close-roofing-deals-faster.md
- Protect job profitability with Margin Granular Rules (Release Hub) - https://help.servicetitan.com/release-hub/docs/protect-job-profitability-with-margin-granular-rules-block-underpriced-estimates.md
- Control cost carry-over from estimates to invoices (Release Hub) - https://help.servicetitan.com/release-hub/docs/control-cost-carry-over-from-estimates-to-invoices-to-keep-job-costing-accurate.md
- Understand project financials - https://help.servicetitan.com/roofing/docs/understand-project-financials.md
- Best practice playbook: Maximize roofing - https://help.servicetitan.com/docs/best-practice-playbook-maximize-roofing-1.md
- Roofing and Exteriors Release Notes (ST-83 and earlier: ST-82, ST-81, ST-80, ST-79, ST-78) - https://help.servicetitan.com/release-hub/docs/roofing-and-exteriors-release-notes.md
- Property Care home - https://help.servicetitan.com/docs/property-care-home.md
- Property Care Release Notes - https://help.servicetitan.com/release-hub/docs/property-care-release-notes.md
- Aspire integration overview in Convex - https://help.servicetitan.com/commercial/docs/aspire-integration-overview-in-convex.md

## Sources
- v6yGWKDdKiw | 2025-07-31 | Onboarding ServiceTitan: what exterior contractors need to know
- sDZlgQabZQw | 2025-07-10 | Tech-forward roofing: faster sales experience
- 1LCvIxpSB-E | 2025-03-18 | Mastering roofing success with ServiceTitan
- VSYy3r-QaUs | 2026-01-05 | Spec-based estimate templates tutorial
- GsVzlK9NzY0 | 2026-05-28 | ServiceTitan Exteriors: lessons from a customer turned employee
- zty2QN5bSUo | 2026-12-02 | Roofing CRM: first lead to finished job (promo)
- uVInapKwn88 | 2026-12-01 | Roofing CRM: lead to signature (promo)
- iAdQYfXi8Eo | 2026-08-31 | Cut friction for roofing sales reps
- UJfT6qP1jlE | 2026-08-30 | Reporting tools for roofing sales teams
- RRKG4mbM74w | 2026-10-29 | Is your CRM built for roofing insurance work
- QBN7v-2n0rM | 2026-11-01 | Inspection to estimate handoff
- gmPwC74nLQo | 2026-10-24 | Roofing estimates to Xactimate
- cow04ray05M | 2026-10-31 | Adjuster PDF to priced estimate
- UrbVt2JgcIU | 2026-10-25 | Roofing supplement problem
- g3hrro7Fitc | 2026-10-31 | Why roofing claims take so long
- rOe6p4LktRM | 2026-10-27 | What AI does for roofing insurance reps
- JATvupmVSa0 | 2026-03-10 | Boss Roofing overhead savings
- bWklfV-B0TE | 2026-03-11 | Boss Roofing job costing
- OJacK9L-KNc | 2026-09-26 | Biggest change for roofers switching software
- fzkx1NgDxKE | 2026-05-07 | Commercial roofing fleet expansion
- 7wVjfH9Msog | 2026-09-21 | Roofing owners on day-to-day ops
- FgLGaTh4e2E | 2026-01-29 | Best roofing software for 2026
- tewzAvhXT_s | 2025-05-11 | GAF and ServiceTitan partnership
- 6X8BEGUlvTY | 2026-09-21 | Roofing gross profit breakthrough
- AA2ee6gZtFg | 2026-04-29 | Revenue for vanity, profit for sanity
- Wj6V_Fv7OyE | 2026-05-01 | Roofing companies closing leads overnight
- PRdX6a3MuQU | 2026-01-30 | Blue Moon Roofing customer story
- FHe4tR2_oQE | 2026-11-30 | Roofing CRM software office admin (promo)
- qUDkvLxNSn4 | 2026-09-20 | Roofing on spreadsheets (testimonials)
- LOtYyVMATXo | 2026-09-19 | Roofers on bolted-on CRM tools
- F8tL5OMe5Ng | 2025-09-09 | From whiteboard to $30M roofing company
- hdYNB2e0M74 | 2026-08-11 | Three pillars of roofing growth
- f2LetHEuASU | 2026-06-24 | Roofing founder tracks sales, bookings, cash
- c_VkUnupt7k | 2025-11-01 | Fleet management should start now
- dOyDagV8EwY | 2025-09-30 | Roofers' playbook for tech onboarding
- 7P-lIEI66wc | 2025-10-23 | Number one reason technology fails in roofing
- OEARI_LQ1KE | 2021-06-30 | ServiceTitan and Aspire Software
- DMAJZMfPufI | 2026-11-24 | 90-day Aspire implementation
- eryCmWqQo4k | 2026-11-24 | Modernized operations in 90 days
- d7EsQNNjlJk | 2025-09-26 | Built for landscapers: Aspire and AI
- tm0oUXPMOAw | 2026-01-06 | Making of an Aspire super user
- 09Qcav8789U | 2026-02-03 | Aspire technology simplifies chaos
- LN8gfZFMAk4 | 2025-08-05 | Digital dirt: smarter landscaping operations
- 3nGiKgHi6aE | 2025-12-09 | Commercial landscape industry report (read only)

## Unverified or conflicting items
1. **Xactimate integration steps.** Insurance articles link to Xactimate setup and use articles, and an Insurance Queue article, but none were available in the help map, so how to send estimates, bring prices back and use the queue is unverified. The AI PDF parser exists in the insurance article but its availability by plan is not stated. [D] Video descriptions of the two-way link, the guided inspection form and a supplement tracker are promotional or roadmap. [V:gmPwC74nLQo][V:cow04ray05M][V:UrbVt2JgcIU]
2. **Aspire and ServiceTitan.** No help article explains whether Aspire data syncs with ServiceTitan, which landscapers should use ServiceTitan Property Care versus Aspire, or whether Property Care and Aspire are formally linked. The only help article is the Convex to Aspire lead push. The 2021 acquisition and "sister product" wording come from videos only.
3. **Spec-based templates availability.** A January 2026 video says roofing accounts get the feature automatically and others request it; the articles say account configuration through Support is required. Permission wording also differs (*Create and Edit Spec-Based Template* versus *Create and Edit Spec Based Estimate* in a release note).
4. **Per-job-type "do the job now or later" setting** was described in a clip with no location. [V:iAdQYfXi8Eo]
5. **Which suppliers are live.** The home page lists SRS Distribution as private preview with an interest form, while other articles treat SRS, ABC Supply and QXO as supported; ask your CSM which are active for you.
6. **Menu labels.** GAF article says **Integrations > Measurement**, EagleView and Hover say **Measurement Integrations**; the project labels path appears as **Operations > Project Settings** with a "Project Labels" screen. Navigation also changed in 2026.
7. **Release notes ST-78 to ST-81** were read at headline level only (for example Contracts Discounts, resending contracts, overriding deposit defaults in the app, Findings on estimates); details unverified.
8. **Not read** (titles only): book jobs from inbound calls for Roofing, standardize job booking with job types, link materials to services, order and view measurements in the mobile app, spec-based estimates from mobile forms, Roofing Pricebook Pro, progress invoicing and Application for Payment, permits and capacity articles, ST-82 Property Care notes.
9. **Promotional or vendor figures:** 51% slow follow-up, $500K overhead savings, 80% of roofers closing within two years, lead cost and misassignment losses, and automatic rep assignment by availability, proximity and performance. [V:Wj6V_Fv7OyE][V:JATvupmVSa0][V:7wVjfH9Msog][V:1LCvIxpSB-E][V:uVInapKwn88]
10. **Roofing funnel report and sales KPI reporting** were previews in 2026; release status unverified. [V:UJfT6qP1jlE][V:GsVzlK9NzY0]
11. **Help articles were checked at 34**, slightly above the usual budget, because four release-note pages were opened only for headings.
