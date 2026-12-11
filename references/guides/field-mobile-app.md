---
topic: field-mobile-app
title: Technician field mobile app and Field Pro
last_verified: 2026-12-10
newest_video_source: 2026-11-12
help_articles_checked: 31
---
# Technician field mobile app and Field Pro

## Quick answers

1. **How do I move technicians to the new app?** Give each one the permission **(New) Field Mobile App Experience**, start with one to three pilot technicians, have them install "ServiceTitan Field" and sign in with their existing username. See "How to roll out the Field Mobile App". [D][V:f7KWEqbGGLk]
2. **Do we need new logins or a data migration?** No. Existing ServiceTitan Mobile credentials work as-is and there is no data migration; only brand-new companies create technician profiles. [D][V:QPTOc8D9xmM]
3. **What phones does it need?** iOS 18.4 or newer, Android 12 or newer. Tap to Pay has its own, stricter requirements and does not work on iPads. See "How to take payments". [D]
4. **Can a technician use the old and new app together?** Not recommended on the same job; do not give the **Classic Mobile Experience** and the new-app permission together to technicians working real jobs. [D]
5. **When is our cutoff date?** Unclear from sources: the late-2025 video said 45 to 120 days' notice and a hard cutoff, while the current help center says rollout continues through 2026 with an email before your upgrade date. Ask your Customer Success Manager (CSM). See "Unverified or conflicting items". [D][V:f7KWEqbGGLk]
6. **What can't the new app do yet?** Check the functionality comparison article; as of 2026-12-01 the gaps include non-job purchase orders, returns against POs, offline customer-specific and dynamic pricing, and a few third-party integrations. See "Differences from the legacy app". [D]
7. **How do I force a form before the technician can start or close?** Settings > Operations > Forms, add a form trigger (for arrival: event "When Arrive Button is Tapped", Required, Must complete at time of trigger). See "How to require a form on arrival or before close-out". [D]
8. **How do technicians add equipment fast?** Equipment tab > Add > Equipment > Scan Equipment Details; the camera reads the label (OCR) and fills model, serial, manufacturer and manufactured date. [D]
9. **How do I build good-better-best on a phone?** Estimates tab: add from a template (best), or build a custom estimate and duplicate it per tier; mark the recommended one; Present Estimate. [D][V:f7KWEqbGGLk]
10. **How is time tracked?** Four flexible modes (Simple, Manual, Automatic, Continuous) plus Legacy clock in/out; Automatic turns Dispatch into a Driving timesheet and Arrive into a Working one. See "How to set up and use timekeeping". [D]
11. **How do technicians take card payments?** Invoice tab > Payments > Pay > Payment Type, then Tap to Pay, a paired card reader, or manual entry. [D]
12. **Can technicians request parts and scan barcodes?** Yes, in Field Mobile App release 26.0 (rolling out in phases as of late 2026): Request Items from the invoice or a sold estimate, and a Scan button in the pricebook. Needs the Purchasing module and a CSM or Support to enable. [D]
13. **What is Field Pro and what turns it on?** An add-on in two tiers: Standard (Atlas equipment manuals, troubleshooting, parts finder, calculators) and Advanced (adds pre-job briefs, sales-call recording and coaching, per the video). Enable per technician in Settings > People > Technicians > Edit > Pro Products. [D][V:Cek08miiKT0]
14. **Does it work without signal?** Most core workflows do (status, time, notes, photos, signatures, estimates, most forms). Purchase orders, financing, contracts and inventory availability do not. [D]
15. **How should I train technicians?** Pilot pod of peer-respected technicians, an hour of hands-on practice, a completion checklist (three estimates, convert one to an invoice, take payment), drill the invoice screen, train dispatchers too. See "How to train technicians". [V:ptiPsuJuxUw][V:DVyS8QY0AVk]

## Contents

1. What this covers and who it is for
2. Before you start
3. Step-by-step procedures (roll out; permissions and license type; sign in and environments; settings; job from dispatch to close-out; required forms; conditional logic; completing forms; photos; equipment and OCR; estimates and good-better-best; spec-based estimates; invoices and payments; timekeeping; requisitions and barcodes; Field Pro; universal search; training)
4. Best practices and benchmarks
5. Troubleshooting and gotchas
6. Changed over time
7. Differences from the legacy app
8. Variants by business type
9. Related guides, official docs, sources, unverified items

## What this covers and who it is for

- The **Field Mobile App** (FMA, app name "ServiceTitan Field") is the native iOS, iPadOS and Android rebuild that replaces the legacy technician app, **ServiceTitan Mobile**. The help center says it is included for all customers. [D]
- It covers the whole technician day: calendar and jobs, dispatch to close-out, forms, photos, equipment, estimates, invoices, payments, timesheets, requisitions, and the Atlas AI assistant. **Field Pro** (Standard and Advanced) layers AI diagnostics, pre-job briefs and call coaching on top. [D][V:Cek08miiKT0]
- Who does what: administrators set permissions, license types, forms and timekeeping in Settings (the **Edit Employee** permission is needed to edit technician profiles); technicians use the app; dispatchers and managers need to understand it to coach. [D][V:ptiPsuJuxUw]
- Needs Support or your CSM: your upgrade date, timekeeping modes (Automatic and Continuous need account configuration), requisitions, universal search, spec-based estimate templates outside roofing, the estimate builder (private preview), Arrive by GPS configuration, and Field Pro (CSM or Pro Account Manager). [D][V:BGaWU9Tg7YY][V:VSYy3r-QaUs]
- Applies to residential, commercial (jobs are called work orders), roofing and construction, with differences in the "Variants" section.

## Before you start

- **Devices:** iOS 18.4+ or Android 12+. Technicians who use Tap to Pay need NFC, a device passcode or biometric, and (Adyen) iPhone XS or newer; iPads cannot do Tap to Pay. [D]
- **Technician profile and license type:** every user needs a technician profile with a username and password. Mark revenue-generating people **Managed Technician**; helpers, apprentices and parts runners are usually non-managed and have fewer abilities. [D]
- **Permissions (Settings > People, per role or per technician):** at minimum **(New) Field Mobile App Experience**. Then, by workflow: Create Estimate, Sell Estimate, Add Estimate and Invoice Item, View Total Price, View item prices, View forms, Dispatch to job, Edit Invoice Summary, Allow to edit timesheets, Upload photos and videos, Enable phone capture, Enable visit assistant. Many permissions are shared with the legacy app, not all. [D]
- **Office data to have ready:** published forms assigned to jobs; estimate and proposal templates; pricebook with barcodes (for scanning); timesheet activities; GPS provider devices (for Arrive by GPS). [D][V:f7KWEqbGGLk]
- **Training:** the help center asks every technician and administrator to take the Residential or Commercial Essentials course on Academy before going live. [D]
- **Download the administrator upgrade checklist** linked from the Administrator Guide. [D]

## Step-by-step procedures

### How to roll out the Field Mobile App (administrator)

1. Read the functionality comparison and the before-and-after guide, and note anything you rely on that is marked unavailable. [D]
2. Confirm devices meet the minimum OS versions (iOS 18.4, Android 12). [D]
3. Pick one to three pilot technicians who are comfortable with technology and respected by peers. [V:f7KWEqbGGLk][V:QPTOc8D9xmM]
4. Give them the permission **(New) Field Mobile App Experience** (see next procedure). Do not also leave them on real jobs in the legacy app. [D]
5. Share the download instructions: search the App Store or Google Play for **ServiceTitan Field**, sign in with the existing username and password. [D][V:f7KWEqbGGLk]
6. Have pilot technicians practice in the **Next** environment first (see "How to sign in and switch environments"). [D][V:f7KWEqbGGLk]
7. Collect feedback through the in-app feedback link (thumbs up or down plus a note) and report bugs to your CSM. [V:QPTOc8D9xmM][V:DVyS8QY0AVk]
8. Expand department by department, starting with your best ServiceTitan users in each; keep checking permissions after each app update. [V:ptiPsuJuxUw][V:DVyS8QY0AVk]
9. Watch your email for your official upgrade date; after it, the legacy app stops being the technician app for your account. Confirm the date with your CSM. [D][V:f7KWEqbGGLk]

What you should see: pilot technicians open the app to a Home screen of today's jobs. Tip: the Mobile Device Console article explains how to track which app versions your team is running.

### How to set permissions and license type (administrator)

1. Click **Settings** in the top toolbar, then go to **People > Role Permissions** (for a whole role) or **People > Technicians > Edit** (for one technician). [D]
2. Turn on **(New) Field Mobile App Experience**. This is required for the other Field Mobile App permissions to take effect. [D]
3. Leave **Classic Mobile Experience** off for anyone working real jobs in the new app. [D]
4. Turn on the workflow permissions you want (see "Before you start"). Hover over a permission name to see its description. [D]
5. To mark a technician managed: **Settings > People > Technicians**, click **Edit** on the technician, on the **Profile** tab find **License Type**, click **Change**, choose **Managed Technician**, **Save**. [D]
6. Know the limits: non-managed technicians cannot create estimates or manual invoices, convert estimates, mark equipment serviced, or complete most jobs; there is a limit on how often you can change a license type, so ask Support first. [D]

Things to know: some permissions apply only to managed technicians (for example Create Estimate, Sell Estimate, Edit Item Quantity). Turning off **View Total Price** hides all totals, balances and estimate prices from the technician. [D]

### How to sign in, reset a password and switch environments (technician)

1. Install **ServiceTitan Field** from the App Store or Google Play. [D]
2. Tap **Sign in** and enter your username and password. Use the technician username, not an email address. [D][V:DVyS8QY0AVk]
3. Use the main Sign In button, not **Use Legacy Login**: Messages, Projects, Fleet Pro and Search require the main sign-in, and legacy login signs you out of other devices. [D]
4. To reset: **Forgot Password** on the sign-in screen, or **Menu > Change Password**; a code is emailed. Passwords need 10 or more characters with upper case, lower case and a number, and cannot repeat your last five; you are prompted to reset after one year. [D]
5. To practice: **Menu > Switch Environment**, choose **Next** and tap **Apply and Sign Out** (iOS) or **Apply and Relaunch** (Android), then sign in again. The office must first book a test job for you in Next. Switch back to **Go**, the live environment, for real work. [D]

Signing in on a second device signs you out of the first unless you used the main Sign In button on a phone and a tablet. [D]

### How to set app preferences (technician)

1. Tap **Menu > Settings**. [D]
2. Choose terminology: **Residential**, **Commercial** or (per the Fall 2025 tour) roofing; this renames screens such as Job versus Work Order. [D][V:-YFe_WC3gPg]
3. Pick appearance (light, dark or device setting). [V:-YFe_WC3gPg]
4. Set **Media Upload Quality** (Standard or High); High uses more data and time. [D][V:f7KWEqbGGLk]
5. Use **Clear external media** to remove the app's album from the camera roll without touching job attachments. [V:-YFe_WC3gPg]
6. Tap **Download price book** only if office price changes are missing; the app normally syncs automatically. [V:f7KWEqbGGLk][D]
7. **Menu > About** shows the app version; **Menu > Switch Environment** and **Change Password** live here too. [D]

Language: buttons and headings follow the device language, but content you author in the office (forms, tags, price book items) is not translated. [D][V:f7KWEqbGGLk]

### How to run a job from dispatch to close-out (technician)

1. On **Home**, tap **View all** to see tabs: **Today**, **Upcoming** (tomorrow onward, plus past jobs still Scheduled), **Previous** (completed or canceled) and **Paused** (paused or on-hold). Pull down to refresh. [D][V:-YFe_WC3gPg]
2. Open the job. Before leaving, read the job summary, notes, equipment and history; call or message the customer or tap **Directions** from the job card. [D]
3. Tap **Dispatch**. If your account has Field Pro job briefs, tap **Play Job Brief** to hear a recap while driving. [D]
4. Tap **Arrive** (or let Arrive by GPS do it within 125 meters of the job, if configured). A required arrival form opens now if one is set. [D]
5. Work the job: tabs for Job, Location info, Equipment, Forms, Estimates and Invoice (Work Order for commercial). Add photos, notes, equipment, estimates and invoice items. [D][V:f7KWEqbGGLk]
6. Tap **Close Out** when finished, then choose: **Complete Job** (Residential) or **Complete Work Order** (Commercial), **Pause Appointment**, **Hold and Reschedule Appointment**, **Schedule Another Appointment**, or **Mark myself as done** if others remain. [D]
7. Before completing, make sure required forms, required signatures and required equipment details are done; these block completion. [D]
8. Do not complete the job if other technicians or appointments remain; they would lose access. Use Complete Appointment or Mark myself as done instead. [D]
9. For a customer to sign on their own phone, a technician with **Enable visit assistant** can send required signatures by text or email. [D]

Status reference: Scheduled (button: Dispatch), Dispatched (Arrive), Working (Close Out), Paused (Dispatch again), Hold (Dispatch only with permission to take it off hold), Done and Canceled (no button). [D]

Worked rule from the docs: a job generally needs a managed technician with a timesheet to be completed, even at a $0 invoice. [D]

### How to require a form on arrival or before close-out (administrator)

1. Click **Settings > Operations > Forms**. [D]
2. Create the form with **Status: Published**, **Display on: Both Office and Technician Sides**, **Assigned to: Job**. [D]
3. Save, then add a form trigger with **Trigger Assignment: Job** and **Event: When "Arrive" Button is Tapped**. [D]
4. Tick **Required** and **Must complete the form at the time of trigger** (technicians cannot bypass it). [D]
5. Optional: **Require each tech to complete the form** (otherwise one assigned technician is enough) and **Trigger on all appointments** (instead of the first only). [D][V:B4V7lT41p0g]
6. Save the trigger and confirm it shows in the Forms list. [V:B4V7lT41p0g]

To require a form only before closing, add a trigger with Required but without "Must complete at time of trigger"; required forms then block **Complete Job**. [D][V:B4V7lT41p0g]

### How to shorten forms with conditional logic and tags (administrator)

1. Build the form with every question for every situation first, including follow-ups. [V:8xsxHAmv-Wg][V:PpLhuSGrJc8]
2. Open the form in edit mode and click **Add conditional logic** (top right). Test in the **Next** environment first. [V:PpLhuSGrJc8][V:j_juV48yfJA]
3. Uncheck questions or sections that should be hidden by default; then add rules (a field, a condition and a value, with "any" or "all"). [V:8xsxHAmv-Wg][V:j_juV48yfJA]
4. Add tag actions: a form-level tag, or an answer-based tag (for example "second technician needed" or "built before 1980" on the location). Tags are reportable. [V:j_juV48yfJA][V:PpLhuSGrJc8][V:csYrd3YGfCI]
5. Preview, then save and publish (or save as draft). [V:8xsxHAmv-Wg]
6. Optional: create an alert for completed forms (for example "missing price book item" to the pricebook owner) and import ready-made forms from Titan Exchange after subscribing to your business-market networks. [V:j_juV48yfJA][V:PpLhuSGrJc8]

Pitfalls from the original 2022 walkthrough: "is not equal to" also fires on a blank answer (add a second "is filled" condition); when rules conflict the rule lower in the list wins; a question is required only if it is both required and currently shown. [V:8xsxHAmv-Wg]

In the app, forms with logic show a conditional-logic indicator and hide non-applicable questions. [D]

### How to complete and send forms (technician)

1. Open the job and tap the **Forms** tab (the **Invoice** or **Work Order** tab lists only required forms). Filter by business unit if needed. [D]
2. Tap a form, fill it in; tap **Next** to jump to the next blank field. [D]
3. Tap **Add > Note** for a field note, or **Add** to take or upload photos and video. [D]
4. Tap **More** to duplicate or delete a section; to duplicate a whole form (for example one per condenser), tap **More** beside the form > **Duplicate**, and choose blank or with entered data. [D]
5. Tap **Save**. Unfinished forms show an **Incomplete** label. [D]
6. To send: open the form, **Send > Email Form(s)**, turn on **Send from my email**, confirm the address, **Send**. The customer gets a PDF with photos and notes. [D]
7. Technician (non-job) forms, such as vehicle inspections, live under **Menu > My Forms**. [D][V:ws4Lqh7d4Lw]

Note: if **Edit Current Job Forms after Dispatch** is on, job forms stay locked until the technician dispatches. [D]

Native versus PDF forms: a 2023 walkthrough recommends native forms by default (mobile-friendly, photo uploads, conditional logic, bulk export) and PDF smart forms only for third-party documents such as permits or a branded proposal, with limits such as 18 estimate line items and the sold option needing to sit first. The 2026 comparison lists PDF-based forms as available in the new app; see "Complete and send PDF forms" in the help center. [V:XyyVXXgkeao][D]

Reporting: the **Form Submissions** data set lets you report on what was typed into forms (for example a happy-call form to the CSR manager, or an install closeout audit before warranty calls). [V:y0GFmPccV_A][V:PpLhuSGrJc8]

### How to capture photos and mark them up (technician)

1. On the job, tap **Add** at the bottom and choose **Take Photo or Video**, **Upload Photo or Video**, **Upload File**, or **Phone Capture** (a text-message link to upload from another phone). [D]
2. You can take several photos and then review them, unchecking any you do not want. [D][V:f7KWEqbGGLk]
3. To rename: open the **Media** section on the **Job** tab, tap the item, tap **Edit**, enter a name. [D]
4. To mark up: tap the item, tap **Tune / Edit**, on iOS tap **Markup**; draw, add text, shapes or a signature, then **Close** (iOS) or **Done** (Android). The marked-up copy is saved as a new image. [D]
5. Form photos are added to the job automatically; the job's photos also flow to its project. [D]

Settings: Standard or High upload quality is under **Menu > Media Upload Quality**. Photos taken in the app are not geotagged. Marking up PDFs works only on iOS. To add attachments to a completed or held job, the permission **Allow uploading attachments after the job is completed or put on hold** is required. [D]

Tip: circle the problem area on a photo for handoffs to a comfort advisor, and to brighten dark photos. [V:ptiPsuJuxUw][D]

Tip (2022 method, still a useful pattern): to email progress photos mid-job without sending an invoice or estimate, have the office build a form with a single picture field; the technician fills it with as many photos as needed and emails it, then duplicates it for the next batch. [V:7NoTn516yXU]

### How to add and scan equipment (technician)

1. Open the job and tap the **Equipment** tab. [D]
2. Tap **Add > Equipment**, then **Scan Equipment Details**. [D]
3. Point the camera at the data plate and capture it. Model number, serial number, manufacturer and manufactured date fill in automatically; tap a field to correct it. [D]
4. Optional: **Add to memo** to keep all scanned text. Tap **Save**, then name the equipment and tap **Add**. [D]
5. To search for existing equipment: tap **Scan** or **Search**, choose Text Scanner or Barcode scanner. If nothing matches, tap **Continue to map data** and tap **Select** beside each field to map it from the image. [D]
6. Use the **Installed** and **Replaced** lists; when swapping a unit, replace rather than remove it so history, notes and forms are kept. [D][V:5r3-M68CNpo]

Offline: retrieving existing equipment works, adding a new item needs a connection. Permissions to know: Mark Equipment As Serviced, Remove location equipment, Allow closing job without confirming findings. [D]

### How to build, present and sell good-better-best estimates (technician)

1. Open the job > **Estimates** tab. [D]
2. With no estimates yet, tap **Add estimates from template** (best: the office builds proposal templates so one tap adds a full package) or **Add custom estimate**. With existing estimates, tap **From Template** or **Custom Estimate**. [D][V:f7KWEqbGGLk]
3. For a custom estimate, add items, then tap **Back** to finish. To make the next tier, tap the **Copy** icon beside the estimate > **Duplicate Estimate** and change items. [D][V:f7KWEqbGGLk]
4. Give each option a name and summary. If your office enabled Titan Intelligence, **Enhance with Titan Intelligence** rewrites rough notes into clean customer-ready text; it needs the permission **Generate Estimate Name and Summary with AI**. [V:f7KWEqbGGLk][D]
5. Tap **Recommend** on the option you want flagged (you can flag more than one). [D]
6. Add findings (link a form answer or equipment finding as proof), photos and documents; HVAC accounts with the HVAC product pack can add rebates and energy savings. [V:f7KWEqbGGLk][V:synBmlMhYaA]
7. Add financing plans if applicable (partner list in the comparison article). [D]
8. Tap **Present Estimate**. On a phone, swipe sideways between options; on a tablet up to three show at once. Tap an option to expand. [D]
9. When the customer chooses, tap **Accept & Sign Estimate**, have them sign the Customer Authorization, tap to accept. [D]
10. Choose **Perform work now > Continue** (items go onto this job's invoice), or **Perform work later** then **Continue** or **Collect Deposit** (the office schedules another job). If the job type has a default, the app follows it. [D]
11. To change the choice later, tap **More** beside the estimate; a lock icon appears once the job is complete or items are booked to another job. [D]

Related: the estimate builder (private preview, HVAC replacement only) asks guided questions and generates tiers from your pricebook templates; contact your CSM. [D] Sales Margin Control shows a gross margin row and below-margin banners before you present (release 25.1). [D]

Online estimate deposits (from release 82): **Settings > Estimates > Estimate deposit** now offers **require deposit upon signature** (default) or **allow deposit payment later**. [V:BGaWU9Tg7YY]

### How to create estimates from a form (spec-based estimates)

1. Office: spec-based templates live under **Price book > Templates > spec-based templates**; roofing accounts have them by default, others must ask their CSM. They tie a form to rules and formulas that turn answers (such as measurements) into item quantities. [V:VSYy3r-QaUs][D]
2. Technician: open the job > **Forms** tab, tap a form labeled **Generates estimate on completion**. [D]
3. Check or change measurements (**Change** or **Select measurement**), complete the rest of the form, and tap **Complete**. [D]
4. If estimates exist already, choose **Add to Existing** or **Replace**, then **Stay Here** or **View Estimates**. [D]
5. A form whose estimate was already sold cannot create new estimates; duplicate the form instead. [D]

In the video demo, estimates generated in about 25 seconds. A septic company used the feature only to pick the right items, with no math. [V:VSYy3r-QaUs]

### How to build the invoice, use AI summaries and take payment (technician)

1. Open the job > **Invoice** tab (**Work Order** for commercial). To add items: **Invoice Items > View > + Add Items**, pick from the pricebook (Materials, Equipment, Chemicals) or scan a barcode. [D]
2. For the invoice summary: tap **Add** or **Edit** in the **Invoice Summary** section; if generative summaries are on, tap **Enhance summary with Ti**, check the prompt, optionally include job summary, work summary, completed forms and item descriptions, then **Generate**, then **Save Summary** (or **Regenerate**). [D]
3. The office enables the feature at **Settings > Invoicing > Generative Content Rules** and can edit the prompt; you need **Edit Invoice Summary**. [D][V:f7KWEqbGGLk]
4. Have the customer review and sign the invoice acknowledgement; email or present the invoice. [V:f7KWEqbGGLk][D]
5. To pay: **Payments** section > **Pay**. Check **Payment Amount** and **Payment Type**. [D]
6. For **Tap to Pay**: choose it, have the customer read the authorization and tap **Sign here**, then **Charge**, then hold the card or phone against your screen; tap **Close** (iOS) or **Done** (Android). [D]
7. Other options: card readers (Adyen, BBPOS, ID TECH, TSYS), manual card entry, check or ACH, mobile check capture, cash or check recorded without processing, payment link by text. [D]
8. Finish with **Close Out > Complete Job**. [D]

Tap to Pay requirements: online, not on a phone call, signed in to iCloud on iOS, NFC on; Adyen needs iPhone XS+ and iOS 18.4+ or Android 12+; TSYS needs iOS 16.7+ or Android 13+; no iPads; the job's business unit must be enabled; overpayment is not supported with Adyen Tap to Pay. First use runs a tutorial; accept Adyen terms ahead of time at **Invoice > Pay > Tap to Pay > Continue**. [D]

Offline payments: keyed-in cards, check, ACH, mobile check and cash work offline and process on reconnect (see **Deferred Payments**); card swipe and Tap to Pay need a connection. [D]

### How to set up and use timekeeping

Office (administrator):
1. Choose a mode per technician group. **Simple**: Clock In and Out for the day. **Manual**: add timesheets by hand. **Automatic**: Dispatch, Arrive and Close Out create timesheets. **Continuous**: Automatic plus quick actions (Meal Break, Review, Waiting on Next Job) and custom activities. Different technicians can use different modes. [D]
2. Automatic: turn on at **Settings > People > Payroll > Timesheet Connection**. [D]
3. Continuous: **Settings > People > Payroll**, in *Time Settings* click **Edit** by **Continuous Timekeeping Settings**, choose **Connect all**, **Connect some** (by role) or **Do not connect**. [D]
4. Map the mobile actions to timesheet activities (recommended: Dispatch to Driving, Arrive to Working or Onsite). Each of the five actions needs an activity. [D]
5. Then, per technician: **Settings > People > Technicians > Edit > Payroll** tab > **Connect Technician To Continuous Timekeeping** (greyed out until mapping is done). [D]
6. Grant permissions such as **Allow to edit timesheets**, **Allow to create manual timesheets**, **Enable payroll approval module in mobile** and **Technician is able to dispute payroll**. [D]

Technician:
1. Manual entry: **Time > Add Timesheet** (iOS) or **Clock** (Android), enter Activity, Date, Start and End, **Save**; or add time from inside a job. [D]
2. Automatic: tap Dispatch and Arrive; for a meal break, **Close Out > Pause Appointment**, add the meal timesheet, then Dispatch and Arrive again. [D]
3. Continuous: tap **Time > Meal Break**; end it by starting the next activity. [D]
4. Review and approve payroll, or dispute a timesheet, in the app. [D]

Gotchas: forgetting to close out can trigger an auto clock-out with a push notification and a screen you must acknowledge; close out each job. [D]

### How to request parts and scan barcodes (release 26.0)

Prerequisites (administrator): Support or your CSM enables the Purchasing module and the requisition workflow for service jobs; technicians have **Allow technician to create item requests** (optionally **Allow job completion with open requisition**) under **Settings > People > Role Permissions > Purchasing and Inventory**; each technician is assigned to a truck that belongs to a warehouse; barcodes are added to pricebook materials and equipment. [D]

Technician steps:
1. Open the job > **Invoice** tab > *Requested Items* > **Request Items**. [D]
2. Tap **Add Items**, choose Equipment or Materials (and Chemicals if tracked), tap **Select**, set **Qty to Order**. [D]
3. Tap **Request Items**, then **Submit**. You cannot edit or cancel after submitting. [D]
4. From a sold estimate: choose **Perform work now, need items**, or open the estimate's **More** > **Request Items**. [D]
5. To scan: in the invoice's **Add Items** screen open **Materials**, **Equipment** or **Chemicals**, tap **Scan**, then **Barcode Scanner**, point at the barcode, review and tap **Add**. [D]
6. If **Barcode not found** appears, tap **Try again** or **Search**. [D]

How a match works: your truck's serial numbers first, then the pricebook barcode (needs Purchasing), then an exact one-item name match. Matching runs on the device so it works offline. Serial matches are case-sensitive; scanning works only for active Equipment and Materials items, not Services. [D]

An open request made from a sold estimate can block **Complete Job** unless the technician has the open-requisition permission; requests from the invoice do not block. [D]

Warehouse staff can also use the separate **Inventory mobile app** for receiving POs, pick lists and counts (permission **Access Inventory Mobile App**; needs full Inventory). [D][V:r4LJOtwWk0A]

### How to turn on and use Field Pro (administrator and technician)

Administrator:
1. Contact your CSM or Pro Account Manager to buy and enable Field Pro. [D]
2. **Settings > People > Technicians > Edit**; in *Pro Products* turn on **Enable Field Pro - Standard**; save. [D]
3. In *Assist Platform*, confirm **Enable Atlas in Mobile for Technician** (on by default for managed technicians). Atlas in Field Pro works only for managed technicians. [D]
4. Give **View Field Pro** and **Enable job briefs**; for pre-job brief content, office users also need **View Field Pro Settings** and **Edit Field Pro Settings** and choose sources at **Settings > Field Pro > Pre-Job Brief**. [D]
5. Run the *Field Pro Standard: Usage Overview* and *Atlas Questions* report templates to see who uses it. [D]
6. For Advanced (recording and coaching), an office admin enables the account; Field Pro v2 (Oct 2026) runs inside the Field Mobile App and the switch is account-wide, planned with your Pro product specialist. Technicians need the latest app, the main sign-in button and View Field Pro. [V:xX5Uqy_iN9g][V:BGaWU9Tg7YY]

Technician:
1. **Ask Atlas** on the job page has modes: information in ServiceTitan (free), equipment information, troubleshooting, replacement part finder, and calculators and diagnostics. Only the first works without Field Pro Standard. [D][V:Cek08miiKT0]
2. Equipment information: pick installed equipment or search by model number (four characters minimum; add manufacturer or line to narrow), read manuals and spec sheets, ask a question, and check the cited page. [V:xX5Uqy_iN9g][V:Cek08miiKT0]
3. Troubleshooting: choose the equipment (or scan the data plate) and describe the symptom; the tool suggests what to check first and next, and you can reply to follow-ups. [V:Cek08miiKT0][V:ScSgcsOylds][V:YhhI6hJp5KQ]
4. Calculators: airflow, superheat, subcool, duct sizing, nitrogen test, pressure set points, TXV size. [V:Cek08miiKT0]
5. Pre-job brief: tap **Dispatch**, then **Play Job Brief**, or **Show more** on the Home job card, or the **Play** icon next to **Job Brief** on the Job tab. A brief is created about 5 minutes after assignment and only once. [D]
6. Recording: tap **Arrive**; if consent is required, tap the blue bar and play the consent message, then **Consent Received**; recording starts. The red bar pauses or stops if your office allows it. It saves to the job automatically and syncs when back online. [D][V:xX5Uqy_iN9g]
7. For a general (free) Atlas question: open the job, tap **Ask Atlas > Information in ServiceTitan**, type or pick a sample question, rate the answer. Say "estimate" not "proposal", and name the customer or the location. [V:UEa3Vw8mWsk]

### How to find any job with universal search (release 25.0)

1. Ask your CSM to enable it; the app must be version 25.0 or newer. [V:BGaWU9Tg7YY][D]
2. Grant the search permissions: Search & View My Jobs, Search & View All Jobs, Search & View My Projects, Search & View All Projects, Search & View Customers & Locations, and Take Action on Searched Jobs & Equipment. Only "my jobs" is on by default (per the video). [D][V:BGaWU9Tg7YY]
3. Technicians search from Home or the calendar by name, address or job number; with the action permission they can add notes, photos, forms or send invoices on a teammate's job. [D][V:BGaWU9Tg7YY]

### How to train technicians

1. Phase 1: brief managers and trainers on what the app unlocks. Phase 2: pilot with champions. Phase 3: everyone. [V:DVyS8QY0AVk]
2. Run an hour in a room, everyone logged in, hands-on in a practice job, clicking along tab by tab. [V:ptiPsuJuxUw][V:DVyS8QY0AVk]
3. End with a checklist: dispatch, arrive, view contact details, make three estimates, convert one to an invoice, collect payment and signature. [V:ptiPsuJuxUw]
4. Spend extra time on the invoice screen (balance, signatures, why summaries matter); this is where technicians stall. [V:ptiPsuJuxUw][V:hsPcSDmBjKw]
5. Include dispatchers, coordinators and warehouse staff so they can coach in "parking lot" moments. [V:hsPcSDmBjKw][V:DVyS8QY0AVk]
6. Record short clips in your own job types (about 90 seconds each). [V:DVyS8QY0AVk]
7. Enroll technicians in Academy's Essentials course and, optionally, the free **ServiceTitan Certified Technician** certification (Explorer, Navigator, Commander levels in order; about 5 to 6 hours; ten curriculum sections; launched July 2026). [D][V:synBmlMhYaA]
8. Use the Content Portal (office: gear icon, search "content portal", Create post) to push SPIFF rules, videos or safety info to technicians by audience and expiration date; posts cannot be pinned, so republish. [V:xYaa3zGPCKQ]

## Best practices and benchmarks

- **Lead with what is in it for the technician:** Tap to Pay, equipment scanning and financing integration. A 1,000-plus-technician rollout reported 86 percent adoption using this pitch (company's figure, 2026). [V:DVyS8QY0AVk]
- **Pilot pod of peer-respected technicians:** technicians prefer asking a peer to asking management (ServiceTitan's mobile product lead, 2025). [V:QPTOc8D9xmM]
- **Flip the usual pilot:** make your least tech-comfortable technician the champion so nobody has an excuse (certification program lead, 2026). [V:synBmlMhYaA]
- **Build estimate templates in the office** so technicians add a full package with one tap. [V:f7KWEqbGGLk]
- **Keep forms short and purposeful:** checklists of 10 items or fewer (one HVAC owner cut a 30-item list, 2025); ask technicians which forms they dislike and add conditional logic there first; turn each recurring mistake into a photo checklist item (for example "is the outdoor unit level"). [V:X_bKY3J70dQ][V:PpLhuSGrJc8][V:WdcyAvhpdmQ]
- **Titan Advisor benchmark:** the mobile forms quick win rewards more than 83 percent of completed jobs in the last 30 days having at least one completed form (4 points, May 2026). Conditional logic is a separate 4-point item (Sept 2025). [V:B4V7lT41p0g][V:j_juV48yfJA]
- **Use pre-job briefs while driving** and keep CSR notes clean, since briefs draw on booking-call content and notes. [D][V:BZg3iN_2RoM]
- **Document installed equipment** so true age is known and findings can be attached to estimates. [V:synBmlMhYaA]
- **Open jobs while online** before heading to a no-signal site to cache history. [D]
- **Recheck permissions after each app update:** one rollout found five technicians could not add notes until the role got the note permission. [V:DVyS8QY0AVk]
- **Frame it as a tool:** one garage-door manager sold technicians on the app as a power tool that helps them connect with customers and sell comfortably. [V:R5D_15vNNEs]
- **Claims to treat as vendor or customer figures:** crash-free rate about 99.99 percent and 60 to 70 percent of technicians preferring phones (product lead, 2025); a 10 percent close-rate gain after Field Pro coaching (customer testimonial, 2025). [V:QPTOc8D9xmM][V:YhhI6hJp5KQ]

## Troubleshooting and gotchas

- **Cannot sign in:** use the technician username, not email; use the main Sign In button; a new device signs out the old one. [D][V:DVyS8QY0AVk]
- **"Managed Technician Not Detected" or cannot complete job:** a valid active managed technician with a timesheet must be on the job or its project; check Complete Job blockers (forms, signatures, equipment details, open requisition). [D]
- **Missing jobs on Home:** Today and Upcoming need **Show all assigned/dispatched/working appointments**; Previous needs **View History Tab**. [D]
- **Technician cannot dispatch:** needs **Dispatch to job**; on-hold appointments need permission to take them off hold (the video says the office must update first). [D][V:-YFe_WC3gPg]
- **Cannot add notes, view prices or forms:** the matching permission is off (Set notes on customer, location or job; View item prices or View Total Price; View forms). [D][V:DVyS8QY0AVk]
- **Form invisible before dispatch:** **Edit Current Job Forms after Dispatch** is on. [D]
- **Tap to Pay missing:** iPad, NFC off, no passcode, business unit not enabled, or on a call. [D]
- **Barcode scan finds nothing:** barcode not synced yet, item inactive, Purchasing module missing, or item is a Service. [D]
- **Cannot request items:** technician has no truck in a warehouse, or lacks the item-request permission. [D]
- **Auto clock-out surprise:** close out each job; contact the office to fix the timesheet. [D]
- **Using both apps on one job:** causes issues; keep each job in one app. [D]
- **Atlas answers:** may be inaccurate or outdated; verify against the cited manual page. [D][V:Cek08miiKT0]
- **Recording consent:** consent laws vary by place; follow your own rules. [V:xX5Uqy_iN9g]
- **Legacy-era conditional logic traps:** see the procedure above. [V:8xsxHAmv-Wg]
- **New 26.0 features not visible:** releases roll out in phases over two weeks; check **Menu > About** for your version. [D]
- **Office and field disagree:** the help center has a dedicated troubleshooting article on office and field view discrepancies.

## Changed over time

- **2017:** a "ServiceTitan Mobile 2.0" release appears in the video catalog (title only). The legacy app was tablet-oriented and described as effectively a web page in a shell. [V:htpp4X5tmHA][V:QPTOc8D9xmM][V:f7KWEqbGGLk]
- **2021 to 2022:** Phone Capture let a technician upload photos from a personal phone without signing in. Technician (non-job) forms and a **My Forms** tab arrived in early 2022; form triggers on "perform work now or later" choices, then on every appointment, followed; "replace equipment" instead of remove (keeps history); conditional logic reached the mobile forms in mid-2022 along with equipment on estimate service tasks and materials as sub-items; automatic invoice sending with a "do not auto send invoice" job tag arrived in the fall; a job-specific equipment filter and a stand-alone EMV card reader update came in December. [V:oODb6agi9Zw][V:ws4Lqh7d4Lw][V:UYH3uTmXxOY][V:Oxm0sjlNmd0][V:5r3-M68CNpo][V:7S1-bj_49sI][V:8xsxHAmv-Wg][V:bEfY020uuCE][V:S9g0Ta1ap2k][V:JmA-5cgb8yI]
- **2023:** training mode became **Next** (updates weekly) and **Practice** (updates rarely); estimate button renamed **Pay deposit**; required invoice summaries; Inventory mobile app with barcode scanning (Oct). [V:086mtah5x_E][V:B11spT4YDlA][V:o0Ewlqb5_-A][V:r4LJOtwWk0A]
- **2024:** emailable estimate PDF attachments (January); internal estimate notes, Price Book Pro item choices and answer-based form tags (May); Form Submissions reporting data set. At that point the office-side app was early access and the field app rebuild was the priority. [V:G3Fw7R_h2EM][V:csYrd3YGfCI][V:y0GFmPccV_A][V:887qftOnLJM]
- **Sept to Nov 2025:** the new native FMA arrived with a late-2025 plan of 45 to 120 days' notice and a target of all companies moved by early 2026; non-job forms, PDF forms, payroll sign-off, chat and requisitions were listed as missing. The AI helper called Field Assistant was being renamed Atlas. [V:f7KWEqbGGLk]
- **2026:** the current comparison shows non-job forms, PDF forms, conditional logic, payroll sign-off and Flexible Timekeeping as available; rollout is described as continuing through 2026; universal search (25.0) and requisitions, barcode scanning and NTE tracking (26.0) were added. [D]
- **Doodle became painting tools** (Markup on iOS, Draw tools on Android). [D]
- **Navigation:** the Fall 2025 video describes an Account tab; the 2026 articles use **Menu**. [V:-YFe_WC3gPg][D]
- **Sales Pro became Field Pro Advanced**, now inside the ServiceTitan interface; Field Pro v2 runs in the Field Mobile App (Oct 2026). [V:Cek08miiKT0][V:BGaWU9Tg7YY]
- **Titan Advisor:** points for the "going paperless" mobile-action item ended in January 2026. [V:5mpOskNOeQE]

## Differences from the legacy app

Layout and workflow (before-and-after guide): [D]
- Overview, All Jobs and History became **Home** with **Today, Upcoming, Previous, Paused** tabs. My Forms and Follow Up moved to **Menu**. Book Job moved to **Menu > Book Job** (Create Work Order for commercial).
- Clock In and Out was manual in the legacy app; the new app adds Automatic and Continuous timekeeping from the Dispatch, Arrive and Close Out buttons.

Only in the new app (comparison table, 2026-12-01): [D]
- Phone-friendly native app, background price book download, automatic sync, dark mode, per-job sync icons.
- Calendar, non-job event creation, 7-day offline calendar.
- Multi-photo capture, PDF markup, document folders, equipment attachments, OCR and barcode data entry, asset IDs.
- Contract Builder and contract discounts, sales margin warnings, Affirm and prescreen financing, TURNS single-application waterfall.
- Mandatory arrival forms, Edit Current Job Forms after Dispatch, Work Summary permission.
- Flexible Timekeeping (manual entry), task-level time, universal search, project search and project media, roofing measurement ordering, equipment-based service agreement tasking.

Still legacy-only or not available in the new app (as of 2026-12-01): [D]
- In-app Academy integration, create returns against POs, non-job PO management, offline customer-specific and dynamic pricing, iManifold and Clopay integrations; and the table marks some Titan Intelligence generators and multi-day customer acknowledgements as legacy-only (see Unverified items).

Equal in both: forms basics, memberships, financing partners, Tap to Pay, card readers, MRDC, scorecard, content portal viewing, Atlas "information in ServiceTitan." [D]

## Variants by business type

- **Residential:** estimates, financing, memberships, Tap to Pay, pre-job briefs, spec-based templates; terminology set at **Menu > Settings**. [D]
- **Commercial:** jobs are work orders; Work Order tab replaces Invoice; work performed logs, equipment-based service agreement tasking, Template Manager for work orders; 26.0 adds Not-to-Exceed tracking (alerts at 75, 90, 99 and 100 percent, request an increase) with permissions **Request NTE Increase** and **View NTE Dollar Amounts**. Commercial versions of certification skip creating estimates. [D][V:synBmlMhYaA]
- **Roofing and exteriors:** order and view measurements from EagleView, GAF QuickMeasure or Hover with **Order Measurements**; spec-based templates are on by default. A ServiceTitan exteriors product leader describes the handoff from a rep's inspection photos to whoever builds the estimate as the real gap, so label photos and capture measurements and damage notes in a form. [D][V:VSYy3r-QaUs][V:QBN7v-2n0rM]
- **Construction and projects:** search and act on projects, project media, daily logs, RFIs, consolidated project invoices and project schedules (on Home and the calendar in 26.0). [D]

## Related guides

estimates-proposals, pricebook-pricing, invoicing-payments-financing, payroll-timekeeping, inventory-purchasing, dispatch, booking-scheduling, memberships-agreements, setup-admin, titan-advisor, ai-atlas-agents, pro-products, commercial-construction, roofing-exteriors, customer-communication, release-timeline, product-map-and-glossary.

## Official docs

- Field Mobile App: Administrator Guide - https://help.servicetitan.com/docs/field-mobile-app-admin.md
- Field Mobile App Home (Technician Guide) - https://help.servicetitan.com/docs/field-mobile-app.md
- Field Mobile App and ServiceTitan Mobile (Legacy App) Functionality Comparison - https://help.servicetitan.com/docs/field-mobile-app-and-legacy-servicetitan-mobile-comparison.md
- Before and after guide - https://help.servicetitan.com/docs/before-and-after-guide-fma.md
- Explanation of Field Mobile App technician permissions - https://help.servicetitan.com/docs/explanation-of-field-mobile-app-technician-permissions.md
- Managed and non-managed technicians - https://help.servicetitan.com/docs/managed-and-non-managed-technicians-in-fma.md
- Download, sign in, reset password, update - https://help.servicetitan.com/docs/download-sign-in-reset-your-password-update-fma.md
- Switch between Next and Go - https://help.servicetitan.com/docs/switch-between-next-and-go-environments-in-fma.md
- Job statuses and technician actions - https://help.servicetitan.com/docs/servicetitan-field-mobile-app-job-statuses-technician-actions.md
- Complete a job - https://help.servicetitan.com/docs/complete-a-job-in-fma.md
- Set up required arrival forms - https://help.servicetitan.com/docs/set-up-required-arrival-forms-in-fma.md
- Enable or disable Arrive by GPS - https://help.servicetitan.com/docs/enable-or-disable-arrive-by-gps-for-technicians-in-fma.md
- Complete and send forms - https://help.servicetitan.com/docs/complete-and-send-forms-in-fma.md
- Manage photos, videos and files - https://help.servicetitan.com/docs/manage-photos-videos-and-files-in-fma.md
- Add equipment using OCR - https://help.servicetitan.com/docs/add-equipment-quickly-to-a-service-location-in-fma.md
- Create estimates - https://help.servicetitan.com/docs/create-estimates-in-fma.md
- Present and sell estimates - https://help.servicetitan.com/docs/present-and-sell-estimates-in-fma.md
- Create spec-based estimates from forms - https://help.servicetitan.com/docs/create-spec-based-estimates-from-forms-in-fma.md
- Generate invoice summaries using TI - https://help.servicetitan.com/docs/generate-invoice-summaries-using-ti-in-fma.md
- Process credit card payments with tap-to-pay - https://help.servicetitan.com/docs/process-credit-card-payments-with-tap-to-pay-in-fma.md
- Compare Flexible Timekeeping methods - https://help.servicetitan.com/docs/compare-the-ways-to-use-flexible-timekeeping-in-fma.md
- Configure Continuous Timekeeping - https://help.servicetitan.com/docs/configure-continuous-timekeeping-in-fma.md
- Request items (requisitions) - https://help.servicetitan.com/docs/request-items-requisitions-in-the-servicetitan-field-mobile-app.md
- Scan pricebook barcodes - https://help.servicetitan.com/docs/scan-pricebook-barcodes-in-the-servicetitan-field-mobile-app.md
- Release hub: requisitions and barcode scanning - https://help.servicetitan.com/release-hub/docs/request-parts-with-requisitions-and-barcode-scanning-in-the-field-mobile-app.md
- Offline capabilities - https://help.servicetitan.com/docs/servicetitan-field-mobile-app-offline-capabilities.md
- Enable Atlas in Field Pro for technicians - https://help.servicetitan.com/docs/enable-atlas-in-field-pro-for-technicians-2.md
- Listen to pre-job briefs with Field Pro - https://help.servicetitan.com/docs/listen-to-pre-job-briefs-with-field-pro-in-the-servicetitan-field-mobile-app.md
- Record sales conversations with Field Pro - https://help.servicetitan.com/docs/record-sales-conversations-with-field-pro-in-the-servicetitan-field-mobile-app.md
- 25.0 Field Mobile App Release - https://help.servicetitan.com/docs/25-0-field-mobile-app-release.md
- 26.0 Field Mobile App Release - https://help.servicetitan.com/docs/26-0-field-mobile-app-release.md
- Not read, but useful: Use Sales Margin Control - https://help.servicetitan.com/docs/use-sales-margin-control-in-fma.md ; Track app versions with the Mobile Device Console - https://help.servicetitan.com/docs/track-your-team-s-field-mobile-app-versions-with-the-mobile-command-center.md ; Add technician forms - https://help.servicetitan.com/docs/add-technician-forms-in-fma.md ; Complete and send PDF forms - https://help.servicetitan.com/docs/complete-and-send-pdf-forms-in-fma.md ; Use conditional logic in forms - https://help.servicetitan.com/docs/use-conditional-logic-in-forms.md ; Troubleshoot tap-to-pay - https://help.servicetitan.com/docs/troubleshoot-tap-to-pay-in-fma.md ; Pair an Adyen, BBPOS or ID TECH card reader - https://help.servicetitan.com/docs/pair-an-adyen-bbpos-or-id-tech-card-reader-in-fma.md ; Select a financing partner - https://help.servicetitan.com/docs/select-a-financing-partner-and-add-financing-plans-in-fma.md

## Sources

- f7KWEqbGGLk | 2025-10-09 | The New Field Mobile App Is Here
- -YFe_WC3gPg | 2025-11-09 | All-new Field Mobile app (Fall Release 2025)
- QPTOc8D9xmM | 2025-11-20 | Discover the Field Mobile App (podcast)
- DVyS8QY0AVk | 2026-06-04 | The Field Mobile App at Scale: 1,000-tech rollout
- ptiPsuJuxUw | 2025-11-06 | Pro tips for mobile training and adoption
- hsPcSDmBjKw | 2026-06-04 | How to train your technicians on the mobile app
- Cek08miiKT0 | 2026-02-04 | Field Pro: AI troubleshooting and virtual ride-alongs
- ScSgcsOylds | 2025-11-25 | AI diagnostics for techs (Field Pro clip)
- YhhI6hJp5KQ | 2025-10-22 | How Field Pro's AI diagnostics transformed two companies
- xX5Uqy_iN9g | 2025-10-31 | Access mobile AI features with Field Pro Advanced
- UEa3Vw8mWsk | 2025-10-27 | Atlas in Mobile (Fall Release 2025)
- BZg3iN_2RoM | 2026-09-19 | Voice summaries closed the gap between CSRs and techs
- R5D_15vNNEs | 2026-04-17 | Field service mobile app lessons (garage-door company)
- BGaWU9Tg7YY | 2026-10-27 | Release 82 release notes overview
- synBmlMhYaA | 2026-09-03 | ServiceTitan Certified Technician (podcast)
- xYaa3zGPCKQ | 2026-11-12 | Use the Content Portal (TAD Tune-Up)
- QBN7v-2n0rM | 2026-11-01 | Roofing inspection to estimate handoff
- VSYy3r-QaUs | 2026-01-05 | Spec-based estimate templates
- B4V7lT41p0g | 2026-05-15 | Mobile forms (TAD Tune-Up)
- j_juV48yfJA | 2025-09-08 | Conditional logic for forms (TAD Tune-Up)
- 5mpOskNOeQE | 2025-10-07 | Going paperless (TAD Tune-Up)
- PpLhuSGrJc8 | 2025-02-06 | ServiceTitan Forms beyond the basics (podcast)
- X_bKY3J70dQ | 2025-04-18 | Tags, alerts, Zaps and forms (podcast)
- WdcyAvhpdmQ | 2025-04-20 | Consistent customer experience with forms
- y0GFmPccV_A | 2024-05-08 | Forms Submissions report
- csYrd3YGfCI | 2024-05-06 | Field Features ST-69 Mobile Features
- G3Fw7R_h2EM | 2024-01-24 | Field Features ST-68 Mobile Features
- 887qftOnLJM | 2024-02-14 | The Office App isn't done
- r4LJOtwWk0A | 2023-10-22 | New Inventory app with barcode scanning
- o0Ewlqb5_-A | 2023-08-03 | Field Features ST-66 Release
- B11spT4YDlA | 2023-04-25 | Field Features ST-65 Release
- 086mtah5x_E | 2023-01-27 | Field Features ST-64 Release
- S9g0Ta1ap2k | 2022-10-20 | Field Features ST-62 Release
- 7S1-bj_49sI | 2022-07-26 | Field Features ST-61 Mobile Features
- 8xsxHAmv-Wg | 2022-07-26 | Conditional logic forms
- 5r3-M68CNpo | 2022-06-08 | Field Features ST-60 Mobile Features
- ws4Lqh7d4Lw | 2022-05-18 | Collect non-job technician forms
- 7NoTn516yXU | 2022-05-10 | Send photos of a job in progress from mobile
- Oxm0sjlNmd0 | 2022-04-11 | Field Features ST-59 Mobile Features
- bEfY020uuCE | 2022-02-14 | Release 58 overview
- UYH3uTmXxOY | 2022-02-07 | Field Features ST-58 Mobile Features
- oODb6agi9Zw | 2021-10-22 | Use Phone Capture
- JmA-5cgb8yI | 2022-12-02 | Field Features ST-63 Release
- XyyVXXgkeao | 2023-06-15 | Custom PDF smart forms
- htpp4X5tmHA | 2017-03-16 | ServiceTitan Mobile 2.0 (title only)

## Unverified or conflicting items

1. **Upgrade timeline and cutoff.** The late-2025 video describes 45 to 120 days' notice, a hard cutoff and completion by early 2026; the current Administrator Guide says rollout continues through 2026, you get an email before your date, and you keep the legacy app until your date or full eligibility. The Download article still says "limited release" while the Administrator Guide says the app is available to all customers. Confirm your date and status with your CSM. [V:f7KWEqbGGLk][D]
2. **Comparison table versus how-to articles.** The table marks Titan Intelligence invoice summaries, estimate name and summary generation, TI work summaries and multi-day customer acknowledgements as legacy-only, yet this guide's invoice-summary article, the "Generate Estimate Name and Summary with AI" permission and separate how-to articles describe them in the new app. Check on your own account which are live. [D]
3. **Chat.** The comparison lists two-way technician chat, but the permissions article says chats are read-only in the Field Mobile App. Treat chat as read-only until confirmed. [D]
4. **Field Pro recording.** The comparison says recording opens the standalone Field Pro app at arrival; the how-to article and the Release 82 video describe recording inside the Field Mobile App (Field Pro v2). Which applies depends on your v2 cutover. [D][V:BGaWU9Tg7YY]
5. **Pre-job brief tier.** The video lists pre-job briefs under Field Pro Advanced; the how-to article does not name a tier. Confirm what your plan includes, and pricing, with your CSM. [V:xX5Uqy_iN9g][D]
6. **Purchase orders.** The permissions article says technicians can only view and receive POs in the app; the comparison lists create and send POs as available. [D]
7. **On-hold jobs.** The Fall 2025 video says an on-hold job must be updated by the office first; the job-status article says Dispatch works if the technician has permission to take the appointment off hold. [V:-YFe_WC3gPg][D]
8. **Alerts menu path.** One video says Settings, Integrations and alerts; another says Tools, Alerts. Neither was confirmed in an article. [V:PpLhuSGrJc8][V:X_bKY3J70dQ]
9. **Conditional-logic details** (rule order, the "is not equal to" blank trap) come from a 2022 walkthrough and were not re-checked against the current article. [V:8xsxHAmv-Wg]
10. **Release 82 details from one video only:** universal search defaults (only "search and view my jobs" on by default) and the 25.0 plus CSM-enable requirement; the menu path for the estimate deposit option (Settings, Estimates, Estimate deposit); the Field Pro v2 cutover steps. The narrator showed no screens. [V:BGaWU9Tg7YY]
11. **Practice environment.** Older videos mention Next and Practice; the current article lists only Go and Next. [V:086mtah5x_E][D]
12. **Release 26.0 features** (requisitions, barcode scanning, NTE, margin percentage, sold hours) are described as "coming soon" and roll out in phases; they may not be visible on every account as of 2026-12-10. [D]
13. **Not covered by sources read:** exact Sales Margin Control setup, financing partner setup, card reader pairing, PDF forms and technician forms in the new app (only listed in the comparison), Mobile Device Console steps, Field Pro supported-equipment list beyond January 2026 (residential HVAC, commercial HVAC, water heaters), and plan or add-on pricing.
