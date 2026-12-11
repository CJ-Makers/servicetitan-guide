---
topic: booking-scheduling
title: Booking jobs and scheduling
last_verified: 2026-12-10
newest_video_source: 2026-11-19
help_articles_checked: 34
---
# Booking jobs and scheduling

## Quick answers

1. **How do I book a job from a phone call?** Go to **Calls**, click the green call bubble, confirm the customer, fill in job type, business unit, date/time, campaign, priority, tags and summary, then click **Book Job**. See "How to book a job from an inbound call". [D]
2. **What do I do when a call does not turn into a job?** Wait for the bubble to turn gray, click the **X**, and pick a call reason. The "Is Lead" box on that reason decides whether the call counts against the CSR. See "How to close out a call that did not book". [D]
3. **Adaptive Capacity or Adjustable Capacity Planning (ACP)?** They are two separate engines with different math; adjustments do not carry across. Adaptive Capacity is the newer, rule-based one and is the one ServiceTitan's AI agents and the newest Scheduling Pro use. Your Customer Success Manager (CSM) turns it on. [D][V:dKjmJ1QWH5o]
4. **Why does availability show zero everywhere?** The usual cause is Technician Shifts being switched on with no shifts created. Create shifts (or have Support turn the shifts setting off so business hours are used). See Troubleshooting. [D]
5. **How do I keep afternoons open for emergency/demand calls?** Build a Strategic Rule that multiplies maintenance capacity (for example 80%, or 0% for the last two windows) during your busy months. See "How to create a strategic rule". [D][V:KKxe0Xv6TBc]
6. **What is the CSR's availability button?** **Get Adaptive Availability** on the call booking screen (**Get Availability** for ACP). It lists first-available and all-available slots for the chosen job type and business unit. See "How to book or reschedule with Get Adaptive Availability". [D]
7. **How do I take bookings from my website?** Scheduling Pro (a Pro add-on) built in **Settings > Integrations > Marketing Integrations**. See "How to build a Scheduling Pro scheduler". [D]
8. **What happens to an online booking?** By default it lands as a job in the **Unassigned** area of the Dispatch Board; you can instead send it to **Calls > Bookings** for a CSR to confirm. [D]
9. **How do I cover after-hours and overflow calls?** Options are an AI voice agent (needs shifts, a defined after-hours window and arrival windows), Live Services (human agents) or an answering service plus a "standby" promise. See "How to cover after-hours and overflow bookings". [D][V:q9lFQyLk5sg][V:ED7pKJ4O4tc]
10. **How do I reschedule or cancel?** Edit the appointment on the job (or drag it on the Dispatch Board) to reschedule; use **Cancel** on the job with a cancel reason to cancel. A job with payments on its invoice cannot be canceled. See "How to reschedule, cancel or reopen". [D]
11. **How do I book the work after a sold estimate?** **Follow Up > Sold Estimates**, check the estimate, click **Book Job**. See "How to book a job from a sold estimate". [D]
12. **How do I book membership visits?** **Follow Up > Recurring Service Events**, open the event, click **Book Job** (or **Actions > Book Event**). See "How to book recurring service events". [D]
13. **Multi-day job: appointments, hold, pause or separate jobs?** One job with several appointments for multi-day work; hold for long waits; pause only for same-day trips; separate jobs inside a project for special-order parts or multiple trades. See "How to choose between appointments, hold, pause and separate jobs". [V:Myuc6Bz3Xu8][D]
14. **What priority should jobs get?** Priority pre-fills from the job type. Keep most jobs at Normal so true High/Urgent jobs stand out. [D]
15. **Can I confirm bookings automatically?** Yes: **Settings > Communications > Customer Notifications > Booking Confirmations**. It sends once, at first scheduling. See "How to set up booking confirmations and reminders". [D]

## Contents

- What this covers and who it is for; Before you start
- **Booking calls:** book a job from an inbound call; close out a call that did not book; set up job types
- **Time frames and technician data:** arrival windows; technician shifts; zones
- **Adaptive Capacity:** prepare your account; book or reschedule with Get Adaptive Availability; configure settings; create a strategic rule; Capacity Reporting and manual adjustments
- **Online booking:** build a Scheduling Pro scheduler; Scheduling Pro capacity, buffers and blocked dates; handle online bookings in Calls > Bookings
- **Confirmations, after-hours and overflow:** booking confirmations and reminders; cover after-hours and overflow bookings
- **Changing and special bookings:** reschedule, cancel or reopen; appointments vs hold vs pause vs separate jobs; recurring service events; recall, warranty and tech-generated lead jobs; book from a sold estimate; why dispatchers reschedule
- Then: Best practices and benchmarks; Troubleshooting; Changed over time; Variants by business type; Related guides; Official docs; Sources; Unverified items

## What this covers and who it is for

This guide covers the path from a customer wanting work to a job on the board: the Call Booking screen, job types, business units, tags, campaigns and priority; capacity (Adaptive Capacity, the older ACP, shifts, arrival windows, zones); online booking with Scheduling Pro; after-hours and overflow coverage; recurring, recall, warranty and sold-estimate bookings; and rescheduling and cancelling.

- **Included in Core:** Call Booking, job types, arrival windows, zones and rescheduling are core features. [D]
- **Needs your CSM:** Adaptive Capacity (account configuration), Live Services and AI voice agents (CSM or Pro Account Manager). [D]
- **Needs Technical Support:** Technician Shifts, ACP, technician zones, call reasons, Duplicate Job and the Bookings tab sources. [D]
- **Pro add-on:** Scheduling Pro (a demo and a try-before-you-buy version exist). [D]
- **Best fit:** Adaptive Capacity mainly benefits Residential and Commercial Service (and replacement) business types; it is a poor fit for multi-day construction or large commercial projects. [D][V:dKjmJ1QWH5o][V:pGzAy4sUjF0]
- **Roles:** CSRs book; administrators configure; managers own rules and adjustments; dispatchers reschedule and assign.

## Before you start

- **Permissions** (ask your account administrator; set under **Settings > People > Employees** or **Role Permissions**): [D]
  - Adaptive Capacity: *Access Get Adaptive Availability Filters*, *Access Adaptive Capacity Settings*, *Edit Adaptive Capacity Settings*, *Access Adaptive Capacity Rules*, *Edit Adaptive Capacity Rules*, *Apply Manual Adjustments*, and *Allow Job Duration Adjustment* (to change duration inside availability). The capacity manager typically gets all; supervisors may only need access. [D][V:dKjmJ1QWH5o]
  - Shifts: *View technician shifts*, *Edit technician shifts*, *Allow bulk deletion of technician shifts*. [D]
  - Arrival windows: *Edit arrival window* on the person's profile. [D]
- **Data to have ready:** active technician profiles, business hours, job types with realistic durations (the system default is two hours if you set none), business units, skills, zones with ZIP codes, tracking numbers and campaigns. [D]
- **Adaptive Capacity is not available in the Next or Practice environments**, so plan to test with one or two CSRs in live. [D]
- **Turn off GPS-based technician zones** (the "Set technician zone using gps" configuration) before using Adaptive Capacity, because zone changes constantly. Ask your administrator or Support. [D]
- **Train first:** arrival windows change booking, jobs and customer notifications, so enable outside business hours and train CSRs before switching on. [D]

## Step-by-step procedures

### How to book a job from an inbound call

1. In the navigation bar click **Calls** (the Call Booking screen). [D]
2. Click the **green incoming call bubble**. Known numbers open the Customer Record. Green bubbles only appear for numbers ported to ServiceTitan. [D]
3. If the number matched the wrong customer, use the message to unlink it; if the caller is new, create the customer record; if it is a new address, add a service location. [D]
4. If the caller is not booking, go to the next procedure. If booking, first check for an existing lead and convert it if there is one. [D]
5. In **Overview**, enter: [D]
   - **Job Type** and **Business Unit** (job type narrows the business unit list, and any job type tied to a business unit only shows once that unit is chosen).
   - **Start Date** and **Start Time**, or an **Arrival Window** if you use them (or click **Get Adaptive Availability**).
   - **Marketing Campaign**: pre-fills from the tracking number the caller dialed.
   - **Priority**: pre-fills from the job type; most jobs stay **Normal**.
   - **Technician** (optional; the first technician assigned gets 100% of splits).
   - **Tags** (some pre-fill from membership status, job type and job details) and **Summary** (pre-fills from the job type, often used as a call script).
6. Optionally click **Map It** to see the caller's location with technicians and jobs, pre-filtered by business unit, skills and date. [D]
7. Click **Book Job**. The call clears itself from the screen; you can hang up. [D]

- **No incoming call** (email or walk-in): click **Manual job** and search for the customer. [D]
- **Duplicate a similar job:** on the job, **Job Actions > Duplicate Job**, change the date, **Book job**. Needs account configuration from Technical Support. [D]
- **Equipment on the job:** turn on **Attach Equipment to Job** in **Settings > Operations > Job Booking**, then use **Attach Equipment**. [D]
- **Only show business units matching the customer's ZIP:** ask your success or implementation manager. [D]
- Dispatchers can't book from the Dispatch Board; booking is done on this screen. [D]
- The first appointment copies date, time, arrival window and technicians from the booking, so you enter them once. [D]
- A CSR can book without assigning a technician; the dispatcher assigns later. [D][V:dKjmJ1QWH5o]
- **Campaign rule of thumb:** the help article says you may pick a different campaign if more accurate, but one CSR-desk presenter advised never changing it, because marketing needs the number actually dialed. [D][V:3xLTA7OOsHk]
- **Common mistakes:** not clicking the green bubble (the call becomes "abandoned" and someone must attribute it); setting everything High or Urgent; making the booking screen "two feet long" with custom fields. [D][V:3xLTA7OOsHk]

### How to close out a call that did not book

1. When the call ends the bubble turns gray and stays on screen. Click the **X** on it. [D]
2. Choose a **call reason**; capture a lead if there is one. [D]
3. **How the reason counts:** if **Is Lead** is checked on the reason, the call is an *Unbooked Call* and counts against the CSR. If unchecked it is an *Excused Call* and does not. Calls over 60 seconds are treated as potential leads unless a not-a-lead reason excuses them. [D]
4. **Set up reasons (admin):** **Settings > Call Reasons**, add each reason and tick **Is Lead** where it applies. You can deactivate but not delete a reason. Account configuration from Technical Support is required. [D]
5. Keep the list short and specific. Price-shopping and "nothing on the schedule that works" are leads. Telemarketers, vendors and wrong numbers are not. [D][V:3xLTA7OOsHk]
6. **Managers:** review unbooked calls in the CSR scorecards, listen to the recording, and mark **Correct** or **Reclassify** (assign a job number, or pick a different reason). [V:7KQvKVUc-xA]

An *abandoned* call is one nobody clicked the bubble on (or nobody answered); an *unbooked* call is one a CSR took that did not book. Every call answered in the office is still recorded. [D]

### How to set up job types so booking works

1. **Settings > Operations > Job Types > Add.** [D]
2. Fill in: **Name**, **Business Unit** (default, optional), **Priority**, **Duration** (what it occupies on the board), **Sold Threshold**, **Class**, **Tags** (auto-added to every job of the type), **Summary** (preloaded text), **No Charge/Unconvertible**, **Tune up**, **Upload** (image). [D]
3. Set the **sold threshold** at least $1 above your diagnostic or dispatch fee, or every completed job counts as converted. [D]
4. Set priority sensibly. Typical examples from the help center: warranty Low; service call, estimate and most plumbing/electrical Normal; emergency call, power outage Urgent; no heat, no AC, no hot water High. [D]
5. Use default services on job types if you charge a standard diagnostic fee. [D]
6. To make CSRs pick a recurring service event when one exists, use the option on the job type. [D]
7. Split high-value work into separate job types (for example by equipment age: 0 to 5, 6 to 9, 10 to 14, 15 plus years) so rules, skills and routing can treat them differently. [D][V:WM-l7BX69BU]

### How to turn on and use arrival windows

1. **Settings > Operations > Job Booking**, tick **Arrival Windows**, **Save**. [D]
2. **Settings > Operations > Arrival Windows > Add Arrival Window.** Choose business units (none means all), start and end time, **Save**. [D]
3. To change what job start time defaults to, pick **Start time of Arrival Window** or **End time of Arrival Window** in the dropdown and click **Save Configuration**. [D]
4. To edit or remove one, click **Edit**; **Deactivate** hides it (**Show inactive** brings it back). Jobs already booked on it convert to custom windows. [D]
- **Rules:** windows can overlap each other, cannot cross midnight (use a custom window for that job), and turning the feature off later hides windows already given to customers, even in the audit trail. [D]
- **Pairing with capacity:** Adaptive Capacity can use arrival windows instead of business hours. It does not work with the legacy Open Capacity Planning. [D]
- A job can run across several windows; adaptive capacity looks for continuous time rather than slot boundaries. [V:KKxe0Xv6TBc]

### How to set up technician shifts

1. Ask Technical Support to enable Technician Shifts (account configuration). [D]
2. Go to **Schedule > Technician Shifts** and click **Create Shift**. [D]
3. Leave type blank for **Regular**, or choose **On Call**, **Overnight**, or **Create Shift > Time Off** (time off needs a timesheet code to make a non-job timesheet). [D]
4. Enter title, start date, start and end time; set **repeat** and end date if needed; select technicians (filter by business unit to add many at once); **Add to schedule**. [D][V:wpz8DbMb3HU]
5. Use the copy icon on an existing shift to copy it to other days. [V:wpz8DbMb3HU]
- **Dispatch board colors:** orange on-call, white regular/overnight, gray time off. [D]
- **Precedence:** time off first, then regular, then on-call. Off-duty hours need no shift. [D]
- **Repeat series** are independent copies; editing one does not change the others. [D]
- **Best practice:** put a shift on everyone who appears on the dispatch board, even people you do not want counted; use technician exclusions instead of leaving shifts off. [V:dKjmJ1QWH5o]
- Use shifts rather than non-job events for time off; keep non-job events for real work such as truck stocking. [D]
- If you also run legacy Open Capacity Planning, technicians need regular shifts in both places. [D]

### How to prepare your account for Adaptive Capacity

1. Ask your CSM to enable it; grant the permissions listed above. [D]
2. Confirm **active technician profiles** and **business hours** (the minimum; everyone is then assumed available during business hours). [D]
3. Optionally add **arrival windows** (capacity then uses windows) and **Technician Shifts** (capacity then uses shifts, even if none exist). [D]
4. Decide your eligibility model. Eligibility is matched on business unit, skill and zone; a technician with none assigned counts for all. [D]
   - **Simple:** by business unit (or business unit groups when technicians span service and maintenance). [V:dKjmJ1QWH5o]
   - **Advanced (recommended by one presenter and by the FAQ for cross-unit technicians):** use skills, turn off **Default to include Business Units in Availability Calculation**, and make sure every job type has the skills it needs. A job type with no skills is open to everyone, and a technician needs all of a job type's skills. [D][V:dKjmJ1QWH5o]
5. Skill design: under about 20 technicians, start with Maintenance, Service, Sales, Install per trade; over 20, add levels (Level 1, Level 2); mixed-trade shops create the same skills per trade. Keep rare skills for truly specific work. [D]
6. Give each job type a duration and keep technician skills current when people are hired or promoted, or they will not appear. [D][V:dKjmJ1QWH5o]
7. Test it by booking a job normally and clicking **Get Adaptive Availability** before telling the team; one customer found only one plumber carried the needed skill so the board looked full. [V:DFYCOnzDyh4]
8. Run old and new side by side with one or two CSRs, then retire ACP. [D]

### How to book or reschedule with Get Adaptive Availability

1. On the Call Booking screen select the customer or location, then **Job Type** and **Business Unit**. [D]
2. Click **Get Adaptive Availability**. [D]
3. Use **First Available** (first four slots within 30 days, best one starred) or **All Available** (calendar with dots on days that have openings). [D]
4. Optionally filter by **Weekday**, **Technician**, **Skill**, **Zone** (needs *Access Get Adaptive Availability Filters*). Technicians in the **Matched** list are eligible; choosing an unmatched one may return nothing. [D]
5. For an *Unavailable* slot, select it and click **Availability Details** to see why. [D]
6. Change duration with **Edit** beside it if you have *Allow Job Duration Adjustment*. [D]
7. Click **Select Window**; arrival window or business-hours times fill in. Finish the details and **Book job**. [D]
- **Reschedule:** open the appointment (flyout **More > Reschedule**, or **Edit** on the full job), change the date, click **Get Adaptive Availability**, **Select Window**, then **Save Changes**. [D]
- **Recurring events, recall, warranty and lead jobs** can use the same button. [D]
- A warning triangle can appear on slots that are open only because of a rule or adjustment; whether CSRs may override is a setting. [D]
- **Workflow tip:** book a slot and leave the technician blank for the dispatcher or Dispatch Pro; all technicians still show in the technician filter. [D][V:dKjmJ1QWH5o]
- Saves roughly 30 seconds per call versus checking the board (presenter's estimate). [V:dKjmJ1QWH5o]
- If your account has the drive-time option, CSRs can see drive time, stop counts and technicians before assigning. [D]

### How to configure Adaptive Capacity settings

Go to **Settings > Adaptive Capacity > Settings** and choose **Basic Settings** or **Advanced Settings** (needs *Access* and *Edit Adaptive Capacity Settings*). [D]

1. **Calculation Defaults** (toggles): include non-managed technicians; include on-call shifts; include zones; include business units; honor business unit groups over business units. Zone and business-unit filters in reports only work if included here. [D]
2. **Technician Exclusions:** list owners, installers or anyone who should not count. [D][V:dKjmJ1QWH5o]
3. **Display drive time and assign technicians during booking** (if configured): turns off the availability threshold because drive time is calculated live. [D]
4. **Availability Threshold:** toggle **Apply Availability Threshold** and add buffer minutes. A 2-hour job with a 30-minute buffer needs 2.5 hours of continuous space. [D]
5. **Tag Selections:** pick tags (priority, membership, no cool, do-not-service) so they can be used in rules and report filters. [D]
6. **Warning for Exceeding Natural Capacity:** show a warning on slots open only because of a rule or adjustment, and optionally let CSRs override. [D]
7. A downloadable audit trail shows who changed settings. [D]
- Excluding managed technicians: an ongoing 0% rule, a throwaway business unit or zone, or a "Default" skill they lack. A 0% rule still allows overbooking if you place jobs on those technicians. [D]
- Turn off the buffer if arrival windows already cover drive time; adjust by trial and error. [V:KKxe0Xv6TBc]
- A max drive-time limit (up to 240 minutes) for non-Dispatch Pro shops was announced in spring 2026. [V:z3zdmIzWmoA]

### How to create a strategic rule

Needs *Access* and *Edit Adaptive Capacity Rules*. Rules apply across Capacity Reporting, Get Adaptive Availability and integrations such as Scheduling Pro. [D]

1. **Settings > Adaptive Capacity > Strategic Rules > Create Rule.** [D]
2. Enter **Rule Name** and an optional **Description**. [D]
3. Pick **Activation Period**: **Ongoing**, **Fixed Date Range**, or **Relative Date Range** (Today, Tomorrow, Next 3 Days, Next 7 Days, or custom). [D]
4. Tick **Enable the rule upon creation** if it should be live now. [D]
5. **Add Date/Time Criteria** (days of week or time range), then **Add conditions**: Business Unit, Job Type, Technician, Zone, Technician Type, Tag Type, Skill, Shift Type or Job Type Group. All conditions must match. [D]
6. Set the **Action** percentage and click **Create Rule**. Use **Duplicate** for similar rules and the status toggle to switch rules on or off. [D]
- **Default is 100%**: only write rules for exceptions. Overlaps: the most restrictive wins (0% beats 50%). [D]
- **Math:** target hours divided by natural hours. Two maintenance technicians, 8 hours each, 16 natural hours; to book 12 hours, use 75%. [D]
- **Tag-based rules** work only if the tag is on the job before clicking Get Adaptive Availability. [D]
- **Ideas:** zone-by-weekday blocks (0% on non-service days); throttle maintenance in summer; no maintenance after hours; 85% from tomorrow for same-day emergencies using a relative range; a skill condition to cover 20 job types at once. [D]
- A do-not-service tag at 0% forces a manager conversation. [V:dKjmJ1QWH5o]
- Atlas can draft rules from plain language (an **Ask Atlas** button in Strategic Rules). Example prompt: cut HVAC capacity 20% for July. [D][V:hjZmypNHzJ0][V:xsi1AAMZJVI]
- Start small, build one rule at a time and test; review biweekly early on. [D][V:dKjmJ1QWH5o]

### How to read Capacity Reporting and adjust capacity by hand

1. **Schedule > Capacity Reporting**, click through the intro pop-ups (tick "Don't show this again"), choose **Simple** or **Advanced** under Reporting Mode. [D]
2. **Daily** shows time slots; **weekly** shows five days. Set **Time Frame** to **Arrival Windows**, **Business Hours** or **Custom Hour Increments**. [D]
3. Click **Edit** to set primary, secondary and tertiary hierarchies (for example business unit, then job type, then technician) and **Apply**. Filters and hierarchies are personal to you. [D]
4. Manual adjustments need *Apply Manual Adjustments* and apply to everyone. Plus and minus buttons on a cell (daily view) add or remove hours, for example to overbook a very hot day. [D][V:KKxe0Xv6TBc]
5. **Export** to CSV; a red parenthetical number marks a rule's reduction. [D][V:KKxe0Xv6TBc]
- The report is in **hours**, not job counts. [D]
- If business unit and zone filters do not appear, enable them in Calculation Defaults. [D]
- To find why cells are red, add a technician level, then compare capacity produced (shifts) with capacity consumed (jobs and non-job events). [D]

### How to set up zones

1. **Settings > Operations > Zones > Add.** [D]
2. Set **Color**, **Name**, **ZIP Codes** (wildcards like 912* work), **Cities**, **Business Units** and optionally **Service Days Enabled**. [D]
3. Click **Set Zones** to apply new or edited zones to locations you imported. [D]
4. Technicians: **Settings > People > Technicians > Edit > Profile > Dispatching**, set **Main Zone** and extras in **All Zones** (technician zones need Support configuration). [D]
- A ZIP or city belongs to one zone. ZIP codes are more accurate than cities. [D]
- Service Days only highlight the date picker and warn CSRs; they do not block booking, and they do not feed Schedule Assistant or ACP. [D]
- Scheduling Pro reads zones and their service days; zones with no ZIPs make customers unable to book. [D]

### How to build a Scheduling Pro scheduler

Scheduling Pro is a Pro add-on. Prerequisites in ServiceTitan: zones, job type mapping, business hours, campaigns, a Scheduling Pro tag, a phone number. Use a desktop computer. [D]

1. **Settings > Integrations > Marketing Integrations**, **Edit** on Scheduling Pro, then **Create Scheduler > +Create New** (or **Create from Import** to migrate). [D]
2. **Scheduler Details:** brand, scheduler name, website(s) allowed to host it, **Scheduler Mode** (**Online Booking** or **Call Center** for CSRs), **Workflow**, colors, logo. [D]
3. **Workflow:** **Standard** (trade and issue, date/time, customer info; best conversion), **Express** (fewest steps), **Contact Info First**, **Delayed Location**, **Classic**. [D]
4. **Booking Preferences:** auto-advance; send appointments **as jobs to the Dispatch Board** (default, lands in Unassigned) or to **Calls > Bookings**; send abandoned sessions to Bookings or **Follow ups > Leads**; optional SMS follow-up (prefilled link or AI agent; text registration required). [D]
5. **Zones:** choose bookable zones; edit the out-of-area message. Use separate schedulers when offices have different capacity. [D]
6. **Services Offered:** use **Standard Job Type Mode** (your **Settings > Integrations > Job Type Mapping**) or **Customize Question Mode** (up to four question levels; each answer leads to another question, a dead-end message or a job type). Set a **Default Job Path** to reduce clicks. [D]
7. **Advanced Settings:** campaign assignment, welcome message, capacity (next procedure), emergency button (title up to 24 characters), customer info, membership, dispatch fees, confirmation message. [D]
8. **Test and Preview**, book a real test job, then install the script on your site (allowlist the domain; add a button or link; it only opens as an overlay). [D]
9. In ServiceTitan, create a default **Scheduling Pro** tag so online jobs are visible. [V:xVJV_JaWD2E][D]
- **Configuration Alerts:** under **Integrations > Alerts**, add a *Scheduling Pro Config Alert* to be warned about inactive job types, units, zones without ZIPs, campaigns, tags or technicians. [D]
- **Campaign attribution:** turn on **Marketing Pro assign campaigns to jobs** (uses UTM, referrer, Google click ID; falls back to **Direct Web Traffic**). Rules are unavailable with the Marketing Pro Ads integration. [D]
- **Job priority** comes from the job type. [D]
- **Compare tools:** Scheduling Pro is fully integrated; Schedule Engine is legacy and standalone; Live Services is human agents. [D]

### How to set Scheduling Pro capacity, buffers and blocked dates

1. In **Advanced Settings**, open **Capacity** and pick a mode: **Adaptive Capacity** (most flexible; ask your CSM), **ACP**, **Business Hours** (no limit; always shows open) or **Custom Capacity**. [D]
2. Set **Date Range** (default 3 months). Turn on **First Available** to show the next four slots. [D]
3. Add **Buffers** to limit how soon customers can book: name, zones, job types, days or hours, start and optional end. Examples: a one-day universal buffer; a two-week HVAC maintenance buffer. [D]
4. Add **Blocked Dates** for holidays or training; can repeat daily, weekly, monthly or yearly. [D]
5. **Skill Based Availability** (ACP mode only) uses technician skills. **Appointment Duration**, when on, makes jobs last the whole arrival window instead of the job type duration. [D]
6. **Dispatch fee rules:** **Dispatch Fee and Terms > Advanced**, rules checked in order, first match wins. A **Smart Dispatch Fee** uses AI within your min and max. [D]
- Custom Capacity (2024 workshop): non-tech mode counts jobs per trade per window; tech mode subtracts a slot per booked appointment, so jobs must be assigned. Start broad. [V:xVJV_JaWD2E]
- Available online-booking channels also include Reserve with Google (the wizard's next step). [D]
- After you finish, check availability in the scheduler test; wrong availability usually means buffers, blocked dates or missing shifts. [D]

### How to handle online bookings that land in Calls > Bookings

1. Go to **Calls**, open the **Bookings** section (they also appear in Unassigned on the Dispatch Board). [D]
2. Click the request, add the customer, confirm job and time with them, and book it as usual, or dismiss (optionally as a lead). [D]
3. Reclassify the job type; web bookings default to unknown. [D]
- Sources include the web scheduler, Reserve with Google, Angi, Thumbtack and other lead integrations. Account configuration from Support is needed. [D]
- Use **Follow Up > Leads** for abandoned sessions. [D]

### How to set up booking confirmations and reminders

1. **Settings > Communications > Customer Notifications > Booking Confirmations** (text opens first; switch to **Email** if wanted). [D]
2. Review or **Customize** the message; set **Arrival Window** source, **Exclusion Settings** (business units, job types) and whether **Send booking confirmation** is pre-checked on the call screen. [D]
3. Turn the toggle on (green) and **Save**. Text needs a default SMS number. [D]
4. To resend: **More > Send booking confirmation** on the appointment. [D]
- Confirmation sends once; rescheduling does not re-send. [D]
- **Reminders:** **Settings > Communications > Customer notifications > Reminder notifications**; default time 24 hours before; text and email independent; add the reply-to-confirm token so a "C" reply confirms and the board bubble turns darker blue. [V:0pkJZbG7fQc][V:zUmZkiOMKrQ]
- **Titan Advisor scoring** (from the video, 2025 to 2026): over 66% of jobs booked in 30 days with a confirmation, and over 99% of booked jobs with an email address. [V:zUmZkiOMKrQ][V:vhceKByr7D8]

### How to cover after-hours and overflow bookings

1. **Decide your path.** AI voice agent, Live Services (human voice and chat, 24/7, books to the Dispatch Board, CSM configures), answering service, or on-call dispatcher. [D][V:ED7pKJ4O4tc]
2. **Voice agent without Dispatch Pro:** all four must exist: after-hours booking enabled in voice agent settings, technician shifts in that window, an after-hours timeframe (custom window, or anything outside business hours), and arrival windows for after-hours. The agent books and assigns to an available technician. [D]
3. **Limit what can be booked after hours** with a Strategic Rule (for example no maintenance). [D]
4. **Roll out overflow first:** forward calls after 1 to 3 minutes unanswered, then after-hours, then mix by caller type. [V:q9lFQyLk5sg][V:DFYCOnzDyh4]
5. **Prerequisites:** correct shifts, skills, job types and dispatch fees, since the agent reads adaptive capacity. [V:DFYCOnzDyh4][V:cx46Q2ytXLk]
6. **Test:** book a job and click Get Adaptive Availability before go-live. [V:DFYCOnzDyh4]
- **Scheduling Pro** takes online bookings any hour, but 2024 guidance said it had no special after-hours handling, so use blocked dates. The after-hours dispatch-fee tab (Adaptive Capacity only) was marked "Coming Soon" in the December 2026 article. [V:xVJV_JaWD2E][D]
- **Standby promise:** tell emergency callers "today, time unknown, we will text you." This cut repeat calls. [V:ED7pKJ4O4tc]
- **Waitlist:** the voice agent can tag customers wanting an earlier slot, and confirm and reschedule are separately switchable. [V:EI9Ku_z9GcI]

### How to reschedule, cancel or reopen

**Reschedule**
1. Search the job, scroll to **Scheduled Appointments**, click **Edit** (bulk) or the **pencil** (one), change date/time, **Save Changes**. [D]
2. Or right-click or drag the appointment on the Dispatch Board; drag an end to change duration. [D]
- Dragging keeps technician status; rescheduling from the Job screen resets it to Scheduled. [D]
- Not possible after the invoice is posted or exported. A canceled job needs **Job Actions > Remove Cancelation**; a held appointment needs the hold removed. [D]
- Rescheduling beats cancel and rebook: you keep history and reporting. [D]

**Cancel**
1. On the job pick **Cancel** from the dropdown, choose a reason, add comments, **Apply**. [D]
2. Admins manage reasons at **Settings > Operations > Cancel and Hold Reasons**. [D]
- Jobs with payments on the invoice cannot be canceled; complete them instead. Jobs cannot be deleted, only canceled. A canceled-job alert is available. [D]
- Canceled jobs appear in the Dispatch Board **Canceled** section. [D]

**Reopen a completed appointment** (2021 tip): use the three-dot menu, **Reopen appointment**, then dispatch the technician again, because technicians stay marked completed. [V:xLYSZTC7b6c]

### How to choose between appointments, hold, pause and separate jobs

- **Appointments:** one job, several visits (multi-day install). One invoice for the job; same job number. [V:qDysQmy0J5U][V:Myuc6Bz3Xu8]
- **Pause:** short, same-day trips only. [V:Myuc6Bz3Xu8]
- **Hold:** longer waits (permit, authorization, parts, an unreachable customer). Remove a hold with **More** on the appointment or **Job Actions > Remove Hold**; hold reasons are under **Settings > Operations > Cancel and Hold Reasons**. Holds are listed in the Dispatch Board tray, do not expire and technicians stop seeing them, so the office must watch the Hold tab. [D][V:Myuc6Bz3Xu8]
- **Separate jobs in a project:** special-order parts (sell the estimate, choose "do work later," close the first job, book an install job when the part arrives), multi-trade or commercial sites. [V:Myuc6Bz3Xu8]
- Prefer a hold over a second appointment for an installation waiting on materials. [D]
- Track held jobs with Task Management. [V:Myuc6Bz3Xu8]
- 2022 limits (paused list five per technician on mobile, 30-day limits on Paused and Unassigned) are not in the current articles. [V:Myuc6Bz3Xu8]

### How to book recurring service events

1. **Follow Up > Recurring Service Events.** Filter by date, type, booking availability, business unit, zone, tags and more. [D]
2. Open an event. It must be **Bookable**; if **Not Bookable**, fix the missing business unit, job type, campaign, arrival window or start time on the recurring service. [D]
3. Click **Book Job** (or **Actions > Book Event**), add details, optionally use **Get Adaptive Availability**. [D]
4. **In bulk:** select events, **Book Events**; set optional **Start Date**, **Technician**, and the **Book with Confirmation** toggle. [D]
5. If you cannot reach the customer, **Log a follow-up**; you can also **Dismiss Events**. [D]
- Events fill up to 12 months (364 days) ahead. A suspended membership prompts a warning. [D]
- Send campaigns in waves: one customer's tune-up text filled the call center. [V:SwiEIcyRNq0]

### How to book recall, warranty and technician-generated lead jobs

1. **Settings > Operations > Job Booking**, leave **Enable linking Recalls, Warranties, and Leads from the Calls page** on, and enter your policies (for example a 30-day recall period for service). [D]
2. From a completed job: **Job Actions > Recall** (or Warranty, Lead), enter details, **Book**. [D]
- Recalls are automatically No Charge, marked with an **R**, and only possible on completed jobs. Required custom fields and job summaries do not carry over. [D]
- Technician-generated lead: a tech sells a follow-up visit or estimate; book it from the original job or from an incoming call. [D]

### How to book a job from a sold estimate

1. **Follow Up**, open the opportunity, click **Sold/Convert**, choose who is responsible, confirm. [D]
2. **Follow Up > Sold Estimates**, open the opportunity, check the estimate(s), click **Book Job**. It opens the Call Booking screen. [D]
3. Book as usual. [D]
- You can book more than one install job from one estimate; the job number shows on the opportunity. Items removed from the invoice return to the estimate as unused. [D]
- Sell-from-office has no customer signature. [D]
- To book a sales visit: book one appointment and assign a sales technician. [D]

### How to find out why dispatchers reschedule

1. **Settings > Dispatch Board > Rescheduled Reason.** [D]
2. Add a descriptor, quick responses, **Default Survey Frequency**, **Action Trigger**, **Survey Timeout** and per-employee frequency. **Update.** [D]
3. Run it in **Reports > Create Report > Jobs**, adding **Rescheduled Reason (drilldown)**. [D]

## Best practices and benchmarks

- **Start simple.** Shifts, durations and arrival windows are enough for capacity; add skills, zones and rules gradually. [V:dKjmJ1QWH5o][D]
- **Capacity buffer:** one HVAC shop (2025) books service technicians to 70% and keeps 30% for emergencies and parts-arrival returns; maintenance 100%. A 2026 presenter capped busy-season preventive maintenance at 80%. [V:-LIADgvdeUc][V:dKjmJ1QWH5o]
- **Cluster by ZIP and day:** restricting maintenance to certain ZIPs on certain days cuts drive between stops from about 30 minutes to about 5 (vendor staff, 2026). [V:G9F0ebmCZj0][V:a2vtHPWAjtM]
- **Hot-day playbook:** around 80 degrees, shift maintenance about five days ahead, offering $15 to $25 off. [V:G9F0ebmCZj0][V:a2vtHPWAjtM]
- **Cancellations:** under 15 to 20% at peak; one team ran about 5% (2025). Far-out bookings can cancel at double the same-day rate (vendor claim, check your own data). [V:-LIADgvdeUc][V:IYANhxzbjVU]
- **Booking rate:** one desk targets over 80%; a 100% rate is suspicious; about 30% of inbound calls are bookable (20 to 40% range). Listening to calls daily is the top booking-rate lever (2024). [V:3xLTA7OOsHk]
- **Second chance leads:** after-call classification about 5 minutes; leads go cold after about 7 days; give access to two or three strong phone people. [V:0ywLBqjZ8rw]
- **Online booking:** 20 to 25% of one shop's booked jobs came online (2025). Start with one job type per trade; keep flows under five steps; show availability early. [V:WM-l7BX69BU][V:zWQxxNiKjq8]
- **Promote it:** one plumbing company's launch got little use until it emailed customers and mailed about 2,000 postcards (about $700, self-reported about $140,000 sales in six months). Direct links can prefill job type. [V:qvrn1RGm5tA]
- **Align marketing with capacity:** one partner suggested treating 90% or more booked three days out as high and 20 to 30% as a problem. [V:IYANhxzbjVU]
- **Skills:** go granular on job types, broad on skills (add a level below). [V:WM-l7BX69BU]
- **Dispatcher KPIs:** on-time dispatch, cancellation/reschedule rate, capacity fulfillment. [V:-LIADgvdeUc]

## Troubleshooting and gotchas

- **Zero capacity everywhere or 0/0 in Capacity Reporting:** Technician Shifts is on with no shifts. Create shifts or ask Support to turn shifts off. [D]
- **A slot you expect is missing:** check jobs and non-job events; the technician's skills, zone and business unit; and the availability threshold. [D]
- **Red (overbooked) cells:** stacked events double-count; events outside shift hours show as consumed with zero produced. Create wider shifts, avoid timesheets on non-job blocks. [D]
- **Breaks from the Field Mobile app** during a dispatched, arrived or in-progress job do not use capacity by default. [D]
- **Technician not shown:** they lack the required skills or zone; a technician with no shifts looks overbooked. [D]
- **Tag rule not firing:** tag must be on the job first; new tags may not appear in the builder until refreshed. [D][V:dKjmJ1QWH5o]
- **Non-job "remove from capacity" checkbox** only worked for ACP; use timesheets or the new non-job events. [V:dKjmJ1QWH5o]
- **Scheduler missing on your site:** check the allowed website list, that a button exists, and the embed script. [D]
- **Scheduler availability wrong:** check buffers, blocked dates, shifts (ACP) and that custom-capacity technicians and trades are included. [D]
- **Zones:** imported locations are not auto-assigned; click **Set Zones**. [D]
- **Arrival windows:** disabling hides windows already given to customers. [D]
- **Hold** hides the job from technicians; watch the tray. [V:Myuc6Bz3Xu8]
- **Sandbox:** a 2024 shop reported the training sandbox resets each Friday night. [V:44k2vkIHoos]
- Articles also exist on job types missing from the booking dropdown, a grayed-out business unit or confirmation checkbox, and a missing call number tag (see Official docs).

## Changed over time

- **2017:** capacity planning gave CSRs time-block availability. [V:0aGcRYt1U_s] Later came **Open Capacity Planning** (business hours; incompatible with arrival windows), then **ACP** (shifts, business unit groups, Manual Adjustment or Skills mode, under **Settings > Capacity Planning**). [D]
- **2021:** appointments made a job a container for visits. [V:qDysQmy0J5U]
- **2022:** Schedule Engine joined ServiceTitan; it is now legacy, replaced by Scheduling Pro. [V:1qiipnagJww][D]
- **2024:** Schedule Assistant (skills, shifts and driving efficiency, not a paid add-on) was the CSR tool for the right technician; a Scheduling Pro workshop listed three capacity modes (ACP, business hours, custom). [V:44k2vkIHoos][V:xVJV_JaWD2E]
- **2025 to 2026:** Scheduling Pro now lists four modes (adding Adaptive Capacity) plus a Call Center mode. Auto-adjust appointment duration (**Global settings > Dispatch board > Appointment duration**, default off); rule builder gained shift type, technician type and exact time ranges; the Schedule Assistant interface and drive times were built into Get Adaptive Availability and an Atlas rule builder arrived (January 2026); a drive-time limit followed (spring 2026). [D][V:jZOA4419AMY][V:xsi1AAMZJVI][V:z3zdmIzWmoA]
- **Titan Advisor points** were revised January 2026, so thresholds in older videos may differ. [V:QpcEa-9wPI4][V:7KQvKVUc-xA]
- **Phones Pro** gave way to **Contact Center Pro**. [V:yGYu_RQqROI]

## Variants by business type

- **Residential service and replacement:** the main target of Adaptive Capacity and Scheduling Pro. [D]
- **Commercial service:** Adaptive Capacity works; large relationship accounts usually want humans, so keep AI agents and the scheduler to residential job types. [D][V:G9F0ebmCZj0]
- **Construction and large commercial:** not designed for ACP or Adaptive Capacity; use projects and multiple jobs. [V:pGzAy4sUjF0][V:dKjmJ1QWH5o]
- **Roofing:** has its own inbound-call booking article (not read). [D]
- Commercial accounts may use Customer PO # and Not-to-Exceed limits on booking. [D]

## Related guides

dispatch, contact-center-csr, call-tracking-attribution, customer-communication, memberships-agreements, estimates-proposals, pro-products, ai-atlas-agents, marketing-pro, titan-advisor, setup-admin, crm-leads-sales, commercial-construction, roofing-exteriors, field-mobile-app, reporting-kpis, release-timeline

## Official docs

- Call Booking Home - https://help.servicetitan.com/docs/call-booking.md
- Book a job - https://help.servicetitan.com/docs/book-a-job.md
- Enter job details - https://help.servicetitan.com/docs/enter-job-details.md
- Set up the Call Booking Process: recommended workflow - https://help.servicetitan.com/docs/set-up-the-call-booking-process-recommended-workflow.md
- Set up call booking preferences - https://help.servicetitan.com/docs/set-up-call-booking-preferences.md
- Set up call reasons - https://help.servicetitan.com/docs/set-up-call-reasons.md
- Set up and use job types - https://help.servicetitan.com/docs/set-up-and-use-job-types.md
- Manage bookings - https://help.servicetitan.com/docs/manage-bookings.md
- Adaptive Capacity overview - https://help.servicetitan.com/docs/adaptive-capacity-overview-learn-how-it-works.md
- Prepare for Adaptive Capacity - https://help.servicetitan.com/docs/prepare-for-adaptive-capacity-configure-core-settings.md
- Optimize Adaptive Capacity: Basic and Advanced Settings - https://help.servicetitan.com/docs/optimize-adaptive-capacity-configure-settings.md
- Optimize Adaptive Capacity: Strategic Rules - https://help.servicetitan.com/docs/optimize-adaptive-capacity-configure-strategic-rules.md
- Use Get Adaptive Availability - https://help.servicetitan.com/docs/use-adaptive-availability-in-call-booking.md
- Advanced Mode in Adaptive Capacity Reporting - https://help.servicetitan.com/docs/use-advanced-mode-in-adaptive-capacity-reporting.md
- Adaptive Capacity FAQ - https://help.servicetitan.com/docs/adaptive-capacity-faq.md
- Use Atlas in Adaptive Capacity Strategic Rules (title only) - https://help.servicetitan.com/docs/use-atlas-in-adaptive-capacity-strategic-rules.md
- Job type groups for Adaptive Capacity (title only) - https://help.servicetitan.com/docs/add-and-manage-job-type-groups-for-adaptive-capacity.md
- ACP overview - https://help.servicetitan.com/docs/adjustable-capacity-planning-acp-overview.md
- Use Technician Shifts - https://help.servicetitan.com/docs/use-technician-shifts.md
- Set up arrival windows - https://help.servicetitan.com/docs/set-up-arrival-windows.md
- Set up and use zones - https://help.servicetitan.com/docs/set-up-and-use-zones.md
- Scheduling Pro Home - https://help.servicetitan.com/docs/scheduling-pro.md
- Scheduling Pro Onboarding Part 1 - https://help.servicetitan.com/docs/scheduling-pro-onboarding-part-1-set-up-quick-settings.md
- Scheduling Pro Onboarding Part 2 - https://help.servicetitan.com/docs/scheduling-pro-onboarding-part-2-set-up-advanced-settings.md
- Custom Capacity (title only) - https://help.servicetitan.com/docs/custom-capacity.md
- Live Services Home - https://help.servicetitan.com/docs/live-services.md
- Set Up Voice Agent After-Hours Booking - https://help.servicetitan.com/docs/voice-agent-after-hours-technician-booking.md
- Enable booking confirmations - https://help.servicetitan.com/docs/enable-booking-confirmations.md
- Reschedule a job - https://help.servicetitan.com/docs/reschedule-a-job.md
- Cancel a job - https://help.servicetitan.com/docs/cancel-a-job-1.md
- Place a job on hold - https://help.servicetitan.com/docs/place-a-job-on-hold.md
- Ask dispatchers why appointments were rescheduled - https://help.servicetitan.com/docs/ask-dispatchers-why-appointments-were-rescheduled.md
- Reschedule multiple appointments with Mass Reschedule (title only) - https://help.servicetitan.com/docs/reschedule-multiple-appointments-at-once.md
- Use Move Down in Reschedule Assist (title only) - https://help.servicetitan.com/docs/use-move-down-in-reschedule-assist-to-move-today-s-jobs-to-tomorrow.md
- Manage recurring service events - https://help.servicetitan.com/docs/manage-recurring-service-events.md
- Convert open estimates and book sold estimates - https://help.servicetitan.com/docs/convert-open-estimates-and-book-sold-estimates.md
- Set recall, warranty, and lead job booking guides - https://help.servicetitan.com/docs/set-recall-warranty-and-lead-job-booking-guides.md
- Book a recall job from an existing job - https://help.servicetitan.com/docs/book-a-recall-job-from-an-existing-job.md
- How can I manage a waitlist for jobs? - https://help.servicetitan.com/docs/how-can-i-effectively-manage-a-waitlist-for-jobs-in-servicetitan.md
- Business unit box grayed out on booking (title only) - https://help.servicetitan.com/docs/what-is-causing-the-business-unit-box-to-be-grayed-out-and-not-allowing-you.md
- Job types missing from booking dropdown (title only) - https://help.servicetitan.com/docs/job-types-missing-from-dropdown-list-on-call-booking-screen.md

## Sources

- KKxe0Xv6TBc | 2025-04-09 | Book more efficiently with adaptive capacity
- oUGmSNAxiOE | 2025-05-31 | Adaptive Capacity, Spring Release 2025
- dKjmJ1QWH5o | 2026-01-15 | Real-time scheduling with adaptive capacity (podcast)
- cx46Q2ytXLk | 2026-06-18 | Adaptive capacity and virtual agents (podcast)
- araZMYyoND8 | 2026-11-19 | Adoption of ADCAP, virtual agent, Dispatch Pro (podcast)
- pGzAy4sUjF0 | 2026-11-04 | Optimize daily capacity (ACP, TAD Tune-Up)
- wpz8DbMb3HU | 2026-10-29 | Set and view technician shifts (TAD Tune-Up)
- zUmZkiOMKrQ | 2026-09-22 | Booking confirmations (TAD Tune-Up)
- vhceKByr7D8 | 2026-09-28 | Better customer data with every booking
- 0pkJZbG7fQc | 2025-10-20 | Automated reminders (TAD Tune-Up)
- 7KQvKVUc-xA | 2025-03-07 | Boost call booking and CSR performance
- 0ywLBqjZ8rw | 2025-04-17 | Second Chance Leads
- 3xLTA7OOsHk | 2024-08-22 | Revamp your scheduling: CSR insights (podcast)
- BuIokUn0HbU | 2017-03-17 | Webinar: increase call booking rates
- xVJV_JaWD2E | 2024-11-07 | Schedule for success, Scheduling Pro workshop
- WM-l7BX69BU | 2025-10-09 | Scheduling Pro and Dispatch Pro (podcast)
- zWQxxNiKjq8 | 2025-04-04 | Scheduling Pro contractor testimonial
- qvrn1RGm5tA | 2025-10-30 | Marketing Pro and Scheduling Pro combo (podcast)
- tW77RnwqkvE | 2026-08-13 | After-hours calls and Scheduling Pro
- G9F0ebmCZj0 | 2026-04-02 | Spring scheduling for summer (podcast)
- a2vtHPWAjtM | 2026-03-19 | Spring marketing and maintenance season (podcast)
- IYANhxzbjVU | 2025-07-24 | Capacity marketing engine partner (podcast)
- q9lFQyLk5sg | 2026-01-29 | AI Virtual Agent (podcast)
- DFYCOnzDyh4 | 2026-10-15 | Virtual agents: simplify before you scale (podcast)
- EI9Ku_z9GcI | 2026-08-07 | Virtual agent reschedules and waitlists
- ED7pKJ4O4tc | 2024-09-03 | Emergency on-call dispatcher (podcast)
- yGYu_RQqROI | 2026-04-30 | Contact Center Pro booking rates (podcast)
- -LIADgvdeUc | 2025-09-27 | Dispatcher KPIs lunch and learn
- 44k2vkIHoos | 2024-12-05 | Schedule Assistant (podcast)
- QpcEa-9wPI4 | 2024-12-24 | Skills (TAD Tune-Up)
- qDysQmy0J5U | 2021-01-26 | Appointments are coming
- Myuc6Bz3Xu8 | 2022-01-05 | Hold, pause, appointments, jobs, projects
- xLYSZTC7b6c | 2021-10-20 | Reopen a closed appointment
- 1qiipnagJww | 2022-06-28 | Schedule Engine joins ServiceTitan
- 0aGcRYt1U_s | 2017-12-18 | Capacity planning feature note
- SwiEIcyRNq0 | 2025-04-13 | Tune-up text and email campaigns
- z3zdmIzWmoA | 2026-03-26 | Release 77 notes
- xsi1AAMZJVI | 2026-01-08 | Release 76 notes
- hjZmypNHzJ0 | 2026-02-12 | Winter 2026 highlights (podcast)
- jZOA4419AMY | 2025-07-14 | Release 74 notes

## Unverified or conflicting items

- **Scheduling Pro after-hours tab and "Is after hours" fee condition** (Adaptive Capacity only) are labeled "Coming Soon" in the December 2026 article; confirm availability with your CSM.
- **Titan Advisor point values and thresholds** (over 66% confirmations, over 99% emails, over 75% shift coverage, call-reason counts) come from videos before and after the January 2026 revision.
- **Max drive-time limit** (up to 240 minutes) is from a release video only; the setting label was not checked.
- **Manual adjustment buttons** (plus and minus on daily view) come from videos, not an article section I read.
- **Third-party agents still read ACP** (a January 2026 claim) is unconfirmed.
- **Pause and unassigned limits** (five paused per technician, 30 days) are 2022 and not in current articles.
- **Reopen appointment** is a 2021 short and the menu may have changed.
- **Campaign on booking:** article allows changing it; one video advises never changing. Policy is yours.
- **Scheduling Pro capacity modes:** Part 2 says three but lists four; the Home page says four.
- **Shift colors:** one video said green for regular; the article says white. Trust the article.
- **Special-order parts:** a 2022 video says use "do work later" and book a new install job (hold not recommended); a current help article suggests putting the install job on hold right away for waiting-on-materials jobs. Both work; pick one workflow and train the office.
- **Job type groups** are described as CSM-enabled in a video; the article says "if configured."
- **Dispatch Pro, Live Voice setup, Reserve with Google, Google Local Services, Mass Reschedule** and other deep items were not read; their details are not covered here.
