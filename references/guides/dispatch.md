---
topic: dispatch
title: Dispatch board and Dispatch Pro
last_verified: 2026-12-10
newest_video_source: 2026-11-20
help_articles_checked: 33
---
# Dispatch board and Dispatch Pro

## Quick answers

1. **Which dispatch board should I use?** ServiceTitan has a Classic board and a redesigned Daily and Weekly board (Day/Week tabs, horizontal or vertical layout, a jobs tray, a holding area). As of the help center's November 2026 text, the redesigned board is "Early Access" for specific accounts; an admin switches it on at **Settings > Dispatch Board > New & Upcoming Features**. See "How to turn on the new board". [D][V:mlo78oanWY4]
2. **Can I choose what shows on a job bubble?** Yes, per user, in **Dispatcher Preferences** (tags, job number, customer, arrival window, address, job type, zip, project, location, business unit). See "How to personalize the board". [D]
3. **Can I change the status colors?** On the new board you can pick Classic, Modern (pastel) or Custom colors per status; the help center flags Custom as part of the upcoming ST-83 release. The Classic board's colors are not customizable. [D]
4. **How do I filter the board and save a view?** **Filter** icon: business units, teams, skills, technicians, shift types; save combinations as named **Saved Views**. See "How to filter". [D]
5. **How do I show who is working, on call or off?** Create technician shifts at **Schedule > Technician Shifts**; they draw as white, orange and gray bars on the board. Support must configure the feature. See "How to set up technician shifts". [D]
6. **What are the clock-in and clock-out markers?** Small markers on a technician's row on the horizontal Daily board, shown when **Show technician activity history** is on and Clock In/Out is enabled (not for Flexible Timekeeping accounts). See "How to see clock-in and clock-out markers". [D]
7. **How do I move or reassign a job?** Drag and drop, **Click-to-drop**, or right-click/Actions; Working, Dispatched and Done appointments cannot be reassigned. See "How to assign, move and re-route jobs". [D]
8. **Weather rained out the day. How do I reschedule many jobs?** **Mass Reschedule** (needs Support configuration and the Mass Reschedule permission). See "How to mass reschedule". [D]
9. **How do I make sure the right technician gets the right job?** Skills: **Settings > Operations > Skills**, then add skills to job types and technicians. See "How to set up skills". [D]
10. **Can ServiceTitan re-order a technician's day for less driving?** Yes, **Optimize Technician Route** (up to 70 jobs a day, never moves Confirmed jobs). See "How to optimize a technician's route". [D]
11. **What is Dispatch Pro?** A paid add-on (customers on the Max package set it up during onboarding, per two customer accounts) that assigns jobs for predicted revenue and drive time, in Assist mode (you approve) or Auto mode (it acts). See "How to turn on Dispatch Pro". [D][V:AEss1EzOpbU][V:araZMYyoND8]
12. **A technician called in sick and Dispatch Pro is on. What now?** Pause Dispatch Pro for that technician, unassign their remaining appointments, resume later. See "How to handle a sick or unavailable technician with Dispatch Pro". [D]
13. **Where are my technicians right now?** Dispatch board map (Map 2.0), fed by native phone GPS or a GPS provider integration. See "How to track technicians". [D]
14. **How do I handle an emergency job?** Use urgent job types and tags, Dispatch Pro priority, board alerts and (with Pro) the console. See "How to handle an emergency". [D][V]
15. **How do I book a callback?** Book it as a **Recall** (or **Warranty**) job linked to the original job; it is No Charge and Non-Convertible. See "How to book and dispatch a callback". [D]
16. **Which dispatcher KPIs matter?** On-time dispatch rate, cancellation and reschedule rate, capacity fill, response time and technician utilization. See "Best practices and benchmarks". [V:-LIADgvdeUc]

**Contents:** What this covers | Before you start | Procedures (board setup and reading 1 to 7; moving and rescheduling jobs 8 to 10; skills and routes 11 and 12; Dispatch Pro 13 to 18; messaging, alerts, tracking and non-job events 19 to 22; callbacks, emergencies and outage backup 23 to 25; daily workflow 26) | Best practices | Troubleshooting | Changed over time | Variants | Related guides | Official docs | Sources | Unverified items

## What this covers and who it is for

- The Daily, Weekly and Classic dispatch boards; personalizing them; assigning, moving and re-routing jobs; technician skills and shifts; Optimize Technician Route; Dispatch Pro (Assist and Auto modes, Console); technician tracking; the dispatcher's daily workflow; emergencies and callbacks; commercial notes.
- The dispatch boards are core ServiceTitan, "available to all customers" with no extra subscription. Dispatch Pro is a separate subscription; it is "primarily for Residential Service and Replacement" companies that dispatch for dollars (HVAC, plumbing, electrical) and works only with managed technicians. [D]
- Several features need **Technical Support** or your **Customer Success Manager (CSM)** to turn on: skills, technician shifts, Mass Reschedule, Clock In/Out, Flexible Timekeeping, Move Up Assist and Additional Days Mode (CSM or Pro Account Manager). [D]
- Roles: administrators set up and change feature configurations and permissions; dispatchers and CSRs use the board; administrators and managers tune Dispatch Pro settings. [D]
- Booking (capacity, adaptive availability) is in the `booking-scheduling` guide; the mobile side is in `field-mobile-app`.

## Before you start

**Permissions (ask your account administrator; names as shown in the help center):**
- **View dispatch board** for the board and filters. [D]
- **Modify Dispatch Board Behavior** for board alerts and for company-wide Dispatcher Preferences defaults. [D]
- **Send message** for texting technicians from the board. [D]
- **Mass Reschedule** for mass rescheduling. [D]
- **View technician shifts**, **Edit technician shifts**, **Allow bulk deletion of technician shifts**. [D]
- **Edit skills** and **Edit skills on individual jobs** (listed together in Dispatch Pro's required permissions; one video says the two were split in Fall 2025). [D][V:rhzbmua6rO4]
- Dispatch Pro setup and management: **Access settings**, **Edit Dispatch Pro settings**, **View Dispatch Board**, **Pause/resume Dispatch Pro for individual job**, **Pause/resume Dispatch Pro for individual technicians**, **Edit arrival window**. [D]

**Data to have ready (this is what makes dispatch tools work):**
- Validated technician home addresses and validated service-location addresses (unvalidated jobs do not show on the map and cannot be optimized). [D]
- Business units, zones, teams, job types with durations, skills, arrival windows, technician shifts. [D]
- A written "dispatching philosophy": whether you favor revenue (right technician, farther away) or routing (closest technician). Owners tend to be revenue-minded and dispatchers routing-minded, so settle it first. [V:6ldHzRjFM9c][V:JvKSpRmA-Lo]

**Release status note.** The help center text updated 2026-11-20 marks these items "Coming soon, part of the ST-83 release": tabbed Dispatcher Preferences (Job Bubble, Board, Behavior), choosing and reordering job bubble fields, custom job bubble colors, company defaults for preferences, time scale, Current Time Position, one-click Dispatch and Cancel Dispatch, clock-in and clock-out markers, customer emails in the flyout and continuous sideways scrolling in the vertical layout. If you do not see them yet, that is why. [D]

## Step-by-step procedures

### 1. How to turn on the new board and choose which board opens first
1. Have an administrator go to **Settings > Dispatch Board > New & Upcoming Features**. [D]
2. Turn on the **Redesigned Dispatch Board** toggle. (Early Access, available for specific accounts.) [D]
3. Open **Dispatch** in the navigation. With the left navigation, boards are grouped as Daily, Weekly and Classic; tools as Crew Scheduling and Map; and, if you have Dispatch Pro, Console and Supervisor Console. [D]
4. Use **Day** or **Week** tabs at the top, and the **Vertical** or **Horizontal** icons for layout. Technician, zone, business unit and other filters carry over when you switch between Classic, Daily and Weekly. [D]
5. To choose the board that opens when you click **Dispatch**, set **Preferred board view** in Dispatcher Preferences (Daily is labeled recommended; Weekly and Classic are the other options). [D]
6. To turn on the **Activity Center** (messages and notifications in one side panel), turn on **Dispatch Board Activity Center** on the same New & Upcoming Features page. [D]

What to expect: flipping a toggle changes the board for everyone in the company, and the Classic board stays available from the navigation. [V:mlo78oanWY4] The presenter advised trying new features first in a practice account, giving each dispatcher 30 to 60 minutes of covered time to explore, and telling the whole team what you are turning on before you do it. [V:mlo78oanWY4] The page also has a feedback form that goes to the product team. [V:mlo78oanWY4]

### 2. How to personalize the board (job bubble fields, colors, layout, behavior)
Open **Dispatcher Preferences** (icon in the side panel toolbar). Your changes apply to you only and save automatically; a user with **Modify Dispatch Board Behavior** can switch from **Your preference** to **Your company preference** to set company defaults (ST-83); **Use company default** and **Reset tab** undo changes. [D]

**Job Bubble settings**
1. **Job bubble fields:** tick or untick Tags, Job number, Customer name, Arrival window, Street address, City, Job type, Zip code, Project name, Location name, Business unit; drag to reorder. At least one field must stay on. The Weekly board does not use this list. [D]
2. **Job Bubble Display:** **Single line** or **Two lines** (default). Daily boards only; Single line has no effect in vertical layout. [D]
3. **Job bubble colors:** **Classic (High Contrast)** (default), **Modern (Pastel)**, or **Custom**. Custom lets you pick a color or enter a hex code for each of: Scheduled (unconfirmed), Scheduled (confirmed), Dispatched, Working, On hold, Paused, Done, Unused, Non-job event, Project event. Dark colors turn the text white. [D]

**Board settings**
4. **Time scale:** 50%, 100% (default), 200%, 300% or 600%; larger gives each bubble more room so more fields show. [D]
5. **Team display mode:** Compact or Expanded (default). [D]
6. **Default Timeline Start Time** (applies to days other than today); **Fixed timeline position** (use that start time every day); **Current Time Position** (start or center of board); **Show weekend**. [D]
7. Side panel: **Keep side panel open**, **Show side panel buttons in header**, **Show status filter in header**, **Side Panel Width** (Large default or Medium). [D]
8. **Technician Status Details:** technician status, clocked-in hours, or both (clocked-in hours appear only if Clock In and Clock Out is enabled; ask your CSM). With Flexible Timekeeping the setting is **Display status**: Technician status or Timesheet activity code. [D]

**Behavior settings**
9. **Show on hold jobs** (on by default); **Show technician activity history**; **Show job detail pop-over on hover**; **Show job detail fly-out** (opens the Job Details flyout instead of the job record); **Tags in job details pop-over** (All tags, No equipment tags, No tags); **Tags shown before truncation** in the jobs tray (up to 10). [D]
10. **When a job moves outside its arrival window** (appears only if custom arrival windows are on): **Do nothing**, **Adjust the arrival window automatically**, or **Ask me every time** (default). [D]

Defaults if you change nothing: Ask me every time, Expanded team display, Classic colors, on-hold jobs shown. [D]

On the Classic board, colors are not customizable; settings live under the **Settings** cog at the top of the board (board appearance), and one 2022 video showed turning the job-details flyout on or off there. [D][V:HZ17-MP9Kps] In the Classic board's jobs tray, one 2026 video showed trimming and reordering columns in **dispatch dashboard settings > Appearance**: remove columns with X, and to reorder, delete them all and re-add in your order (example: arrival window, job type, technician, client, postal code), then Save. [V:U_GjtMtplqc]

Tip from a presenter: each dispatcher should decide the 4 to 6 job-tray columns they actually use and put arrival window and job type first so urgent jobs surface; measure "clicks per scheduled job." [V:U_GjtMtplqc]

### 3. How to read the board (status colors and icons)
Default (Classic) colors on both boards: light blue = scheduled; dark blue = confirmed; green = working, arrived or in progress; purple = dispatched; yellow = paused by the technician; light gray = done, closed out or Hold All Appointments; dark gray = non-job events; red outline = job appointment with an alert. Caret markers show shift start and end. [D]
- A multiple-technician icon appears on shared appointments; hover shows how many. [D]
- Status counts at the top (for example Idle, Dispatched, Working, Meal) double as filters; show or hide them with **Show status filter in header**. [D]
- Jobs with Dispatch Pro on show a Dispatch Pro icon on the bubble. [D]
- Hover a technician to see team, zones, phone, memos and skills. Click the name or picture for: view route, optimize route, memo, start or end personal time, edit timesheet, call, text, resume Dispatch Pro (and clock in/out on Classic). [D]
- Hide a technician from the board without deactivating them: **Settings > Dispatch Board > Teams Management**, set **Board Visibility** to **Hidden** (needs permission to edit teams). Technicians with a job that day still show. [D]

### 4. How to filter the board and save views
1. Click **Filter** at the top of the board. [D]
2. Choose **Business Units**, **Teams**, **Skills**, **Technicians** or **Shift Types** (new board), then **Apply**. [D]
3. Optional toggles at the bottom of the panel (off by default): **Show only technicians who have a shift scheduled**; **Ignore time-off shifts** (only with the first); **Show only technicians without non-job events with PTO timesheet code** (not for Flexible Timekeeping). Technicians who have a job stay visible. [D]
4. To save the combination, click **Save to new view**, name it, **Save**. Reuse it from the **Saved Views** dropdown; manage with **Edit Saved Views**. [D]
5. To clear, click X, **None** or **Clear All**, then **Apply**. [D]

Good to know: the business unit filter uses the technician's business unit, and the Skills filter uses technician skills (technicians with no skills disappear). If your own employee profile has a business unit, it is pre-selected and cannot be cleared. Technicians with no BU or team always show. Filters survive navigating away but reset after sign-out. A browser bookmark of the filtered Classic URL also works. [D]

Example views from the help center: "HVAC Only", "Emergency Calls", "Scheduled Maintenance", a view per region or per office location, "Priority Techs" (senior-level skills), "Install Crews". [D]

### 5. How to use the weekly board and jobs tray
1. Open **Dispatch** and switch to **Week** (or Weekly Dispatch Board). Needs **View dispatch board**. [D][V:AlDkANYj8Lg]
2. Click the date to set the start day; arrows move a 7-day period; **Today** jumps to now; **Refresh** shows other dispatchers' changes. [V:AlDkANYj8Lg]
3. Collapse or expand technicians and teams; each shows appointments and total hours per day, with shifts, non-job events and appointments. [V:AlDkANYj8Lg]
4. Use the weekly board for multi-day or extended-duration jobs and the daily board for same-day moves. [V:AlDkANYj8Lg]
5. **Jobs tray** (bottom of the board, can be opened in a separate window): tabs are Unassigned (default), Alert, Assigned, Scheduled, Unconfirmed, Confirmed, Dispatched, Working, Paused, Done, Hold, Canceled and Future. Drag an unassigned appointment onto a technician to assign it. [D]
6. Release 78 (Summer 2026) added customizable jobs-tray tabs: a customize icon, name a tab, set filters, save; up to 20 custom tabs beside the 13 default tabs, personal to each dispatcher, with live job counts. [V:Krz6VS0Y8-o]
7. **Holding Area** tab (new board): a visual layout of unassigned jobs you drag onto a technician's timeline; it replaces "dummy technician" workarounds. Filter by Calendar, Business Unit, Job Type or Zone. [D][V:NPUJ59yrunE]

### 6. How to set up technician shifts
Needs account configuration from Support and the **View/Edit technician shifts** permissions. [D]
1. Go to **Schedule > Technician Shifts** and click **Create Shift** (use **Create Shift > Time Off** for time off). [D]
2. Leave the type blank for a **Regular** shift, or choose **On Call** or **Overnight**. Enter a title, start date, start and end time. [D]
3. Set repeats and an end date if needed. Repeated shifts are separate copies; editing or deleting one does not change the others, and you cannot convert an existing shift into a repeat. [D]
4. Pick technician(s); you can filter by business unit to add many at once. Add a note. Click **Add to schedule**. [D][V:wpz8DbMb3HU]
5. For time off, choose a timesheet code (PTO) so a non-job timesheet is created; choosing **None** creates no timesheet. Time off cannot be overnight. [D]
6. To copy a shift (useful instead of repeats if you may delete later), hover and click the **Copy** icon; to delete a week use **Expand > Delete Visible**; for a range use **Expand > Mass Delete**. [D]

What you should see: bars on the board: **white** = regular or overnight, **orange** = on call, **gray** = time off (only time off shows its name). Overlaps resolve as time off, then regular, then on call. Regular shifts do not affect Clock In/Out, timesheets or payroll; time off does. [D] Off-duty hours need no shift. [D] If you use both Open Capacity Planning and Technician Shifts, technicians need regular shifts in both. [D]

Tips: use shifts for time off instead of non-job events (keep non-job events for truck maintenance, meetings). [D] Dispatch Pro and adaptive capacity both depend on shifts; put a shift on everyone on the board and use technician exclusions for people who should not count. [D][V:dKjmJ1QWH5o] You can still schedule over a PTO day; the gray bar is a reminder, not a block. [V:wpz8DbMb3HU]

### 7. How to see clock-in and clock-out markers (and clock someone in or out)
1. Confirm **Technician Clock In/Out** is enabled for your account (Support; not available for Flexible Timekeeping accounts, which use live status instead). [D]
2. In **Dispatcher Preferences**, turn on **Show technician activity history** (off by default; on Behavior tab, or under **View Options** if your panel has no tabs). [D]
3. On the **horizontal Daily** board, a marker on the technician's row shows clock-in; after clock-out a second marker appears. Hover for the time, for example "Clock in: 4:30 PM". Markers show for today and past dates only, not on the Weekly board or vertical layout (marked ST-83). [D]
4. To clock someone in or out by hand: click the technician's profile picture, choose **Clock In/Out**, enter the time, **Save**. The clock-in must be before their first job or non-job event of the day and the clock-out after their last; you cannot clock out a technician who is working a job. [D]
5. Automatic clock-in uses dispatch to the first appointment (if first drive time is paid), arrival at the first appointment, or the first paid non-job event; clock-out uses whichever of last appointment completion or paid non-job event is last. [D]

### 8. How to assign, move and re-route jobs
1. **Assign from the jobs tray:** drag an appointment from **Unassigned** onto a technician's timeline. [D]
2. **Move or reassign on the board:** drag and drop, or click **Click-to-drop** and place the job; or click the job bubble's **Actions**/right-click for assign, unassign, reassign, confirm, dispatch, cancel or reschedule, open job, invoice, location or customer record, **Schedule Assistant**, enable or disable Dispatch Pro, or map the address. [D]
3. When a move leaves the arrival window, the **Edit Arrival Window** pop-up offers: move without changing the window; move and match the window to the new time; or choose an existing window. Tick **Remember my preference** to stop the prompt (reset in Dispatcher Preferences, Scheduling). [D]
4. In the reassign list, technicians are grouped by skills, with fully skilled technicians at the top; you are warned if the technician lacks required skills. [D]
5. Remember: **Working, Dispatched and Done appointments cannot be reassigned.** [D]
6. To dispatch: with one technician assigned, **Dispatch** works in one click; with two or more you choose whom (ST-83 for the one-click version). [D]
7. Appointments with more than one technician show the multiple-technician icon; hover to see who. [D]
8. To keep a job from being re-ordered by route tools, mark it **Confirmed**. [D]

Re-routing a whole day: use Optimize Technician Route (procedure 12), the Map (procedure 21), or, with Dispatch Pro on, let it re-sequence (procedures 13 to 18). To catch up when a technician runs late with Dispatch Pro on, one customer's dispatcher drags the job longer past the blue line and lets Dispatch Pro move the next job within about a minute. [V:AEss1EzOpbU]

### 9. How to dispatch several technicians at once and limit duplicate texts
1. With the appointment in **Scheduled** status and several technicians assigned, use the appointment's **Dispatch** drop-down and choose all technicians; or right-click the job on the board, **Dispatch**, review the list of technicians, click **Dispatch**. [V:j5x8aOkZYrc][D]
2. To stop the customer receiving one text per technician, go to **Settings**, search "customer notifications", open **Dispatch notifications > Settings**, and turn on the option that limits dispatch notifications when multiple technicians are dispatched. [V:j5x8aOkZYrc]
3. TitanAdvisor's "Mass dispatch technicians for appointments" card measured the share of multi-technician jobs dispatched together in the last 30 days: more than 25% earns a point, more than 50% earns all 3 (fall 2026). [V:j5x8aOkZYrc]

### 10. How to mass reschedule (weather, shortages, emergencies)
Needs Support configuration and the **Mass Reschedule** permission; primarily for residential service and replacement. [D]
1. On the board, go to the day you want and click **Mass Reschedule** (appears only if turned on for your account). [D]
2. Use **Filter List** (business unit, zone, tag) or select **All Technicians & Unassigned Appointments**, a team, a technician, or single appointments; click **Edit Selected**. [D]
3. Choose a new date. Optionally pick **Choose Technician(s)** or **Unassign all technicians**. Click **Apply Changes**. [D]
4. Moved appointments turn purple. Nothing is final until you click **Reschedule Appointment**. Large batches can take minutes. [D]

Warnings: it pulls only scheduled appointments (not non-job events, completed or in-progress jobs); it does not change start or end times; it does **not** check conflicts or double-booking, so review the board afterward; a dispatcher's manual reschedule wins over a mass reschedule. [D]

Seasonal example (one growth-marketing speaker, 2026): about five days before the first hot stretch (roughly 80 F plus humidity), start politely moving maintenance visits with a scripted offer and a small coupon (his example: $25) to free time for higher-value demand calls. [V:G9F0ebmCZj0]

### 11. How to set up skills and match jobs to technicians
Needs Support configuration. [D]
1. **Settings > Operations > Skills > Add skill**, name it, **Save**. (**Edit** to rename; **Deactivate** to retire.) [D]
2. **Settings > Operations > Job Types > Edit**, open the **Skills** field and choose required skills, **Save**. [D]
3. **Settings > People > Technicians > Edit**, choose the technician's **Skills**, **Save**. [D]
4. When booking or assigning, a technician without the full skill set triggers a skills-gap alert. A single booked job can be edited (pencil, **Skills**) without changing the job type. [D]
5. Filter the board by skill: **Filter > Skills > Apply**. [D]

Facts to know: a job takes the skills its job type had at booking, and later job-type changes do not alter already booked jobs; changing the job type swaps in the new type's skills. [D] The rebuilt skills screen (Summer 2026, off by default; enable in New & Upcoming Features) has Skills, Technicians, Job types and Cost codes (construction) tabs, bulk assign, link counts, and applies a changed job-type skill to already booked future jobs. [V:Krz6VS0Y8-o]

Design rules: keep skills broad and job types specific, except rare capabilities. [D] One plumbing and heating contractor used five levels per trade plus a one-page "cheat matrix" for new dispatchers. [V:44k2vkIHoos] A Dispatch Pro customer gave each technician skills up to their highest level plus one level below, and made a skill per business unit because Dispatch Pro reads skills, not business units. [V:WM-l7BX69BU]

Tag-driven skills (for ladders, attics, special equipment): link a skill to a tag (Dispatch Pro setting 4.2) so a tag on the job type, location or equipment adds the skill requirement. Example: tag "Attic" plus skill "Ladder". [D][V:-LIADgvdeUc]

### 12. How to optimize a technician's route
1. Verify the technician's address (home if they dispatch from home, shop otherwise): **Settings > People > Technicians > Edit > Address**, click the unverified link, **Verify**, **Save**. [V:bnQO4SeA72Y]
2. Verify service location addresses at booking; if the address will not validate, set latitude and longitude on the location record. [D][V:bnQO4SeA72Y]
3. Go to **Dispatch**, click the technician's name or picture, choose **Optimize Technician Route**, and watch the progress bar. [D]
4. Bubbles update and the job audit trail logs the optimization. [D]

Rules: up to 70 jobs a day; only Scheduled jobs assigned solely to that technician for one day are moved; **Confirmed** jobs and other statuses are not; it schedules around non-job events, uses average traffic, and respects arrival windows; it starts at shift start (or business hours, or the first job if neither exists). If there are too many jobs or no feasible route, you are asked to unassign some. Shared-crew days can cause conflicts. [D]
Best fit: many jobs per day with flexible windows (for example 10 to 15 jobs with 8-hour windows). Poor fit: 1 to 3 jobs a day or 2 to 3 hour windows. [D]
For routing across many technicians at once (pest, pool, lawn), see "Variants". [D]

### 13. How to turn on Dispatch Pro and run the setup check
1. Confirm you have the subscription and the permissions listed above. [D]
2. Prepare the checklist the help center gives: train CSRs to book with correct job types and tags; validate location and technician addresses; create zones; create skills; define regular shifts; define large arrival windows. [D]
3. **Settings > Dispatch Pro > Settings**, click the **Dispatch Pro** dropdown, **Turn On Dispatch Pro**. [D]
4. If a Welcome window appears, choose the mode (**Assist Mode is on by default**), edit configurations if needed, and decide on **Dispatch Pro will automatically generate skills based on historical jobs**. It is unchecked by default; unchecked means Dispatch Pro assumes everyone can do everything (or that your skills are already set). [D]
5. Click **Turn On Dispatch Pro**, read the disclaimer, **Continue**. [D]
6. The setup check runs automatically (up to about 10 minutes). A **check icon** means live and running every 10 minutes (warnings with a check are suggestions); an **off icon** means warnings must be fixed before it goes live. [D]
7. Typical warnings: missing starting location, technicians with no shift (Dispatch Pro never sees them), job types without skills or duration. Orange is stronger, yellow optional. [V:6ldHzRjFM9c]
8. To turn it off or on later: **Settings > Dispatch Pro > Settings > Dispatch Pro dropdown > Turn Off/On Dispatch Pro**. [D]

How it decides (so you can troubleshoot): hard constraints come first, in order: technician enabled, correct zone or business unit, skills match, a **Regular** shift covering the arrival window, within maximum drive time, then best performer. It never goes over max drive time, never places a job outside its arrival window, never overrides a human decision, and may hold back a top technician for a better opportunity. Revenue = predicted job value minus drive cost, using Titan Intelligence (requires data preferences at **Settings > Titan Intelligence > Data Preferences**). [D] A 2024 explainer's worked example: $500 job value x 60% + $10,000 lead value x 50% = $5,300 predicted for one technician on a no-cool call. [V:i_vYO7mHnPM]

It does not assign multi-technician or multi-day jobs, and treats jobs of non-enabled job types and non-job events without timesheet codes as locked blocks. Unassigned jobs are picked up on the next run. [D] Job types without durations are assumed to take 2 hours; set durations to your slowest technician. [D]

Run rhythm: during business hours Auto Mode reshuffles every 10 minutes, hourly outside business hours, plans three days ahead by default and re-optimizes future days hourly; Additional Days Mode extends this up to two years. [D]

### 14. How to tune Dispatch Pro settings
Open **Settings > Dispatch Pro > Settings**. Tabs: Routing, Locking Jobs, Prioritization, Technician Settings, Technician Ranking, Business Units, Dispatch Pro Modes, plus Move Up Assist, Move Down Assist and Voice Agent where enabled. [D] Change one or two things at a time and measure for two weeks. [V:-LIADgvdeUc]

**Routing** [D]
- 1.1 revenue versus routing slider (Only Routing, Mostly Routing, Balanced, Revenue...). Advice: lean toward revenue but not all the way, so routes stay sane. [V:i_vYO7mHnPM] The default starts on revenue. [V:6ldHzRjFM9c]
- 1.2 maximum drive time between appointments; 1.3 overrides by zone (for example 60 minutes overall, 45 in one zone). A 2024 workshop suggested about 60 minutes to start, lower in dense areas, higher in rural; raise it if you see many max-drive-time alerts. [D][V:6ldHzRjFM9c]
- 1.4 importance of finishing near the technician's ending location; 1.5 group technicians by Zones, Business Units or both (zones are more flexible because a technician can have several zones but only one BU); 1.6 multiple time zones; 1.7 use on-call shifts; 1.8 extend jobs beyond shifts (shift ends 5:00 PM and setting is 30 minutes, a job can run to 5:30). [D]

**Locking Jobs** [D]
- 2.1 how long before the arrival window ends jobs can still be moved; 2.2 when to lock before the start time (for example 30 minutes), or zero to optimize until the last minute, or **Don't lock appointments until a technician is dispatched**. Never lock if you use all-day or very long windows. [D] Once a technician dispatches, the job is locked regardless. [V:i_vYO7mHnPM] Summer 2026 added a toggle to keep Dispatch Pro on when a job is manually reassigned. [V:Krz6VS0Y8-o]

**Prioritization** [D]
- 3.1 turn Dispatch Pro on or off per job type; start with service and maintenance, add sales later; bulk-edit skills and durations; per job type technician ranking overrides.
- 3.2 drag job types into priority levels; rank only the 5 to 10 that matter; top levels get the earliest times in the window. An Urgent job priority beats other Dispatch Pro levels.
- 3.3 tags that raise or lower priority: Example: "No Cool" is level 3, a Member tag adds one level (becomes 2), a "12+" tag set to Highest makes it level 1. Moves are cumulative. [D][V:i_vYO7mHnPM]

**Technician Settings** [D]
- 4.1 per-technician On/Off, helpers (non-managed technicians who ride with a managed one; the main technician gets all credit), starting and ending location (home, business unit or custom address), and overrides for zones, skills, max drive time, routing, end-location importance and job extension. Bulk Edit supports Add, Replace or Clear for zones and skills. Changes reroute technicians going forward.
- 4.2 skills linked to tags (procedure 11).
- The settings overview also lists enabling preferred or recent technician assignments; I did not find the steps in the article I read.

**Technician Ranking** [D]: weigh short-term versus long-term performance (default balanced 50/50; 30-day and 12-month windows), average ticket versus conversion rate, minimum job count before individual tracking (the 2024 explainer said 3 to 10), and how to rank technicians without enough data (below average, average or bottom). Per-job-type overrides exist (Only/Mostly Short Term, Balanced, and so on; Leads Created versus Leads Sold). [D][V:i_vYO7mHnPM]

**Dispatch Pro Modes (7.1 and 7.2)** [D]
- Per day for today and the next few days, pick **Running Mode**: **Assist** (you approve) or **Auto**; and **Solving Mode**: **Full** (reassigns already assigned jobs) or **Light** (assigns only unassigned jobs, leaves your manual assignments).
- Conservative setup: today in Assist, later days Auto; or Light for today and tomorrow to protect a finished schedule and Full for later days.
- Additional Days Mode (extend planning up to two years; Auto only; Full or Light) is changed through your CSM or Pro Account Manager.
- Dispatchers get a real-time alert when the mode changes.

**Voice Agent tab** (only with an active voice agent): choose whether Dispatch Pro auto-dispatches all voice-agent jobs or only after-hours ones. [D]

### 15. How to use Dispatch Assist (Assist Mode)
1. Check the label above the board: **Dispatch Pro Assist** or **Dispatch Pro Auto**. [D]
2. Click a Dispatch Pro-enabled job (look for the icon) on the board or in the jobs tray. [D]
3. In the Job Details flyout choose **Dispatch Pro > Generate suggestions**. [D]
4. Review each suggestion set: **Job count change**, **Drive time change**, **Predicted value**. [D]
5. Click **Accept suggestions** to apply, or close the flyout to decline. [D]
6. Regenerate when new jobs arrive; "Suggestion has expired" and "re-run Assist" messages mean the schedule changed. [D]

Starting advice: run Assist for about a week, then switch to Auto once you stop pressing the button (two customer accounts). [V:HimWZAmwczo][V:AEss1EzOpbU]

### 16. How to set up and use the Dispatch Pro Console
1. **Settings > Dispatch Pro > Console Settings** (needs **Access settings** and **Edit Dispatch Pro settings**). Tabs: **Workstreams** (custom boards per business unit, zone and dispatcher), **Rule Priorities** (Urgent red, High orange, Medium yellow, Low green; renamable), **Rules**. [D]
2. Preconfigured rules exist; edit, deactivate, delete or add your own. Give each rule several conditions and written instructions so the console does not clutter. [D]
3. The console shows tasks for all jobs and technicians, not just Dispatch Pro ones. Today's tasks appear in 1 to 5 minutes; other days can take up to an hour. [D]
4. Keep it open in a second window next to the board; it opens from the board's dropdown or left navigation (**Console**, **Supervisor Console**). [D][V:S29UkWO-ADs]
5. Example rules from customers: every virtual-agent-booked job tagged and sent to review; a Research tag or Parts Received tag for jobs scheduled today; late technicians; satisfaction-call reminders; "parts arrived" notices; you can postpone a task with a reason. [D][V:AEss1EzOpbU][V:S29UkWO-ADs]
6. The Supervisor Console tracks dispatcher efficiency and revenue contribution. [V:G9F0ebmCZj0]

### 17. How to handle a sick or unavailable technician with Dispatch Pro
1. **Dispatch**, click the technician's name, choose **Pause Dispatch Pro**. This freezes their schedule; nothing is added or removed. [D]
2. Right-click each remaining appointment and **unassign** it (and unassign any helper). Dispatch Pro picks the jobs up on the next run. [D]
3. When they return, click the name and **Resume Dispatch Pro**. [D]
For one job: on the job record turn off the **Dispatch Pro** toggle (it does not unassign), or turn on **Technician-specific Job** so Dispatch Pro never unassigns or reassigns it. If your manual assignment double-books at the same time as a Dispatch Pro job, your manual job stays and the Dispatch Pro job is removed (and its toggle is disabled). Toggles appear in the job audit trail. [D]

Preferred technicians and do-not-send: one HVAC customer created a technician-specific tag plus a skill held only by that technician, put the tag on the customer location, and used a do-not-send tag that triggers a console rule. [V:AEss1EzOpbU] Hover a technician to see current value (completed invoice totals), projected value and drive time between jobs. [D]

### 18. How to monitor and troubleshoot Dispatch Pro each day
1. Watch the **Alerts** tab in the jobs tray; every job unassigned by Dispatch Pro has an alert explaining why. [D]
2. For a puzzling assignment, run the **Dispatch Pro troubleshooter** on the job appointment; it explains decisions and can route you to a support specialist. [D]
3. Review the **Dispatch Pro Utilization** and **Technician Performance** reports. Target at least 50% of jobs assigned automatically. [D]
4. Hold a weekly "what did we override and why" review with the technician performance report; adjust skills when the override was right. [V:WM-l7BX69BU]
5. Review settings in slow seasons ahead of busy season. [D]

### 19. How to text and call technicians from the board
Needs **Send message**. [D]
1. Click **Messages** (or the Activity Center) at the top of the board; or click a technician's picture and choose **Send Message**. [D]
2. Open an existing thread or **New message**, type, add media with **File Upload**, **Send**. Tick **Attach this message to the technician's current job** to keep it with the job (for example a gate code); **Detach from Job** removes it from the job only. [D]
3. For an announcement: **Announcement**, write it, pick technicians (or **Select All**; filter by BU), **Send Message**. [D]
4. Everyone with access sees the shared thread, so no one personal phone becomes the gatekeeper. A text attaches to the current job if the technician is Dispatched or Working, otherwise the previous job. [D][V:30LQzl2HWKQ]
5. First time: set a default outbound SMS number in settings and put mobile numbers on technician profiles (**Settings > People > Technicians > Edit**). [V:30LQzl2HWKQ]
6. To call, click the technician's name or picture and choose **Call**. [D]

### 20. How to set board alerts for late jobs
1. **Settings > Dispatch Board > Alerts** (needs **Modify Dispatch Board Behavior**; applies to everyone). [D]
2. Turn on **Highlight late arrivals** and choose minutes after job start or end (with arrival windows choose **After arrival window begins**). [D]
3. Turn on **Highlight jobs taking longer than expected** and choose minutes after the planned end. **Save**. [D]
Late appointments are outlined in red and listed in the jobs tray **Alerts** tab. [D]

### 21. How to track technicians (GPS, map, route view)
1. **Native phone GPS:** each technician allows location for the Field app (iOS: Ask Next Time Or When I Share, While Using the App, or Always; Android: Allow only while using the app, or Ask every time). Then an admin goes to **Settings > Integrations > GPS > Add**, picks **Native** in the **Name** dropdown, opens the **Devices** tab, **Add Device**, selects the technician, **Save**. Location is tracked while the technician is Dispatched or Arrived on a job. [D]
2. **GPS provider:** **Settings > Integrations > GPS > Add**, pick the provider, enter account details, add technician devices on the **Devices** tab, **Save**. Assign no more than one GPS device per technician. [D]
3. **Map:** Classic board, **Show Map** at the bottom (or Full Screen Map); new board, **Tools > Map** in the left navigation (Map 2.0). Technicians and appointments share a color; numbered squares show stop order; unassigned appointments and recurring service events show priority colors; unreachable technicians sit at their verified home address. Keep the map and the board in two tabs. [D]
4. **View route:** click a technician, **View Technician Route**, opens their day in Google Maps. [D]
5. Accuracy: GPS about 3 to 10 meters; cellular fallback about 500 meters. Technicians on a separate non-integrated GPS device cannot be tracked in real time (you can still send dispatch notifications). [D]
6. **Arrive by GPS** can auto-mark arrival when the technician is within roughly 100 to 200 meters (one video's figure), preventing missed punches. [V:LCllhcBOdv4]
7. **Fleet Pro** (a paid vehicle GPS and camera product) adds trip, safety and alert reports, geofences and vehicle locations on the map. The two demos here are 2023 and 2024, so confirm current features and pricing. [V:YYmbsxkj72g][V:5LOPE1ImsBg]

### 22. How to schedule and manage non-job events
1. Click a technician's timeline at the time wanted, choose type and time, save. The event is created as Scheduled. [D]
2. With Flexible Timekeeping: click the event, **Start**, select technicians, **Save** (moves to In Progress); later click the event, **End**, select technicians, optionally set **Next Activity**, **Save** (Completed). PTO and ad-hoc activities draw automatically, events carry an audit trail, and payroll corrections update the board without alerts. [D][V:Krz6VS0Y8-o]
3. Remember Dispatch Pro only routes around non-job events that carry a timesheet code. To route around an address (shop, pickup), create a timesheet code with **Route around these non-job events** and an address. [D]

### 23. How to book and dispatch a callback
1. On the call, open the customer location and click **Recall** or **Warranty**. [D]
2. Select the earlier job that caused the callback, **Save**, enter booking details, **Book Job**. Use your recall or warranty job type if you have one, otherwise the same job type as the original. [D]
3. The job opens set to No Charge and Non-Convertible, linked to the original job. Assign, dispatch and complete as normal. [D]
4. Use **Recall** when a technician must return because something was not fixed; use **Warranty** when sold equipment fails under warranty (also for a part replaced under warranty). If the recall guides are not set up, book a recall from an existing job instead. [D]

Notes: recall and warranty jobs do not affect conversion rates, unless the invoice subtotal reaches the Sold threshold. [D] Report on recalls by technician with the "recall jobs by technician" report article listed below. [D]

Dispatcher habits that reduce callbacks: check customer history before each dispatch (is it a callback, did a specific technician earn trust), match skills, and track callbacks and recalls to learn the true cost of a job. [D][V:d4WHMztlcX0][V:44k2vkIHoos] A technician comfortable presenting options also lowers callbacks. [V:44k2vkIHoos] Two 2026 promotional clips frame a callback as a wasted truck roll, a displaced job and lost trust, and point to a callback-cost calculator and a job-close debrief that verifies the work before closing; the clips themselves give no figures. [V:m-wCE3ZNmrY][V:BoMB1RhKULs]

### 24. How to handle an emergency
Build the setup ahead of time, then follow this order on the day.
1. **Before:** create emergency job types marked **Urgent** priority and tags that mark money or risk (system over 10 years old, member, elderly). [V:ED7pKJ4O4tc] Add tags in **Settings** so they show on the board (tick "show on dispatch board") and are auto-added by job type. [V:L7TWSohGdOM]
2. **On Dispatch Pro:** give the emergency job type the highest priority; use an Urgent job priority to be assigned ahead of all other jobs; use a tag set to Highest Priority Level. [D]
3. **When it arrives:** a high-priority job makes room; lower-value jobs may drop off the board with an alert and you decide to reschedule or use overtime (2025 demo). [V:S29UkWO-ADs] Check the jobs tray **Alerts** and **Unassigned** tabs.
4. **After hours:** an answering service qualifies calls, an on-call dispatcher rings the customer back, and a "standby" appointment (today, no time, text when dispatched) stops repeat calls. [V:ED7pKJ4O4tc] Create on-call shifts; Dispatch Pro uses them only if routing setting 1.7 is Yes. [D]
5. **Capacity:** hold part of each service technician's day for emergencies; one HVAC contractor books service technicians to 70% and keeps 30% for emergencies and parts-arrival returns, with maintenance at 100%. [V:-LIADgvdeUc] Another used a hard cap (for example 80%) in shifts-based capacity. [V:44k2vkIHoos]
6. **Forms can create emergencies:** a technician-form answer such as "not operational, parts needed" can auto-add an "urgent repair needed" tag that puts the job back on the board as a priority. [V:L7TWSohGdOM]
7. **Heat, lightning and safety rules** belong in your dispatch policy (one on-call dispatcher described breaks in hot attics and rescheduling instead of roof work in lightning). [V:ED7pKJ4O4tc]

### 25. How to schedule the Emergency Outage Dispatch Report
This is your backup if ServiceTitan is unreachable.
1. Open **Reports > All Reports**, search **Emergency Outage Dispatch Report** (category Operations; built on the Jobs template; included in every package). [D]
2. Set **Filter by** to **Jobs with Next Appt Start Date**, leave the **Status** column unfiltered (job status moves to In Progress after any appointment starts, which would drop remaining appointments), set date range to **Today**, pick business units, **Run Report**. Save changes so the filter persists. [D]
3. Schedule it to email as PDF or XLSX at least daily and no more than hourly. Check that everyone who would dispatch in an outage can open the report (Share Access and template permission). [D]
4. Pair it with phone fallback numbers (up to 10), a UPS for router and computers, a hotspot, and a quarterly drill (2022 video; re-check phone features). [V:Q9T770vsguA][V:wOWJWL6OCpI]

### 26. The dispatcher's daily workflow (assembled from the sources)
**Start of day**
1. Open the board for today; check status counts and the jobs tray **Alerts** and **Unassigned** tabs. [D]
2. Confirm shifts, time off and on-call coverage; check technician outlines before assigning to avoid overtime. [V:wpz8DbMb3HU]
3. If you use Dispatch Pro, check the mode label and the Console for urgent tasks. [D]
4. Clear stale holds (one contractor's rule: update holds every 72 hours). [V:44k2vkIHoos]
5. Check weather and decide whether to mass reschedule. [D][V:G9F0ebmCZj0]

**During the day**
6. Click **Refresh** often, especially at peak. [D]
7. Handle late alerts: text or call the technician, adjust the next job, text the customer. [D][V:ga-wSdcVRRk]
8. Keep the board "live" (accurate to reality, a continuous line rather than stair steps) so capacity stays correct. [V:44k2vkIHoos]
9. Keep dispatchers informed on priority exceptions, such as what "priority scheduling" means for members. [V:JvKSpRmA-Lo]
10. Verify details on every job: address, point of contact, access codes, pets, diagnostic fee. [V:ga-wSdcVRRk]

**End of day**
11. Spend the time freed from routing on post-job wrap-up calls and open-estimate follow-up. [V:ofX0gTEQRFg]
12. Review overrides, callbacks and cancellations with the owner or manager weekly. [V:WM-l7BX69BU][V:-LIADgvdeUc]

## Best practices and benchmarks

**Dispatcher KPIs (a contractor presenter, 2025; her opinions, not standards):** dispatch-to-revenue correlation (revenue per dispatcher or per job); on-time dispatch rate; cancellation and reschedule rate (aim at most about 15 to 20% in peak emergency season; her team ran about 5%); job capacity fulfillment; plus drive-time efficiency, technician utilization and average response time. Build the reports, put them on a dashboard, observe one to two months, then set goals. Turn on the reschedule-reason prompt. [V:-LIADgvdeUc]
**Other dispatcher metrics:** holds updated every 72 hours, board kept live, callbacks and recalls tracked (an HVAC and plumbing contractor, 2024). [V:44k2vkIHoos] Technician scoreboard (highest average ticket, leads turned over, most recalls) refreshed at least daily (2020). [V:JvKSpRmA-Lo]
**Capacity:** under-book high-demand days and overbook slow ones; front-load pre-sold repairs in the first slots on hot days (2020 advice). [V:JvKSpRmA-Lo]
**Dispatch Pro adoption:** the help center says aim for at least 50% of jobs assigned automatically. [D] A multi-network HVAC training lead moved from about 20 to 30% to about 50% by aligning owners, presidents and dispatchers on the "why" and diagnosing skills instead of overriding (2026). [V:araZMYyoND8] A plumbing, heating and air call center director reported 65 to 75% of jobs assigned by Dispatch Pro, with 20 to 25% of bookings coming online (2025). [V:WM-l7BX69BU] One owner reported an average ticket moving from about $390 to about $1,150, in a promotional clip that also changed other things (2026). [V:_uLwhUuBwnU] Another owner said he set Dispatch Pro up himself, weights revenue against drive time, and saw average ticket rise as he let it run more of the board. [V:REaBeOGVwJw]
**Vendor claims (2024, relative to non-users; not independently verified):** revenue growing 1.5x faster, average ticket 1.75x faster (2x under 20 technicians), dispatcher efficiency 2x. [V:6ldHzRjFM9c] A 2025 promo said one dispatcher can manage over twice as many technicians. [V:ofX0gTEQRFg] A 2024 clip claimed up to 54% revenue gains for some companies and said it needs weeks to learn. [V:RN65bkLSFbE]
**Job types and skills:** go granular on job types and broad on skills (maintenance versus demand; equipment age bands such as 0 to 5, 6 to 9, 10 to 14, 15+; home age for plumbing and electrical), and train CSRs to ask the age. [V:WM-l7BX69BU][V:6ldHzRjFM9c] Avoid a job type per minor task; thin data hurts predictions. [V:6ldHzRjFM9c] Write job type names in customers' words. [V:44k2vkIHoos]
**Change management:** lead with the "why"; run Assist first; do not micromanage the board for a trial period; give dispatchers time back for customer calls, technician coaching and estimate follow-up. [V:7--CEvdhuDc][V:araZMYyoND8][V:_uLwhUuBwnU] Position automation as making dispatchers more efficient, not removing them, and keep a human touchpoint such as a happy call. [V:PFLEeHc7DDk] Explain dispatch logic to technicians so they do not "backseat dispatch." [V:JvKSpRmA-Lo]
**Roles:** write down and post CSR versus dispatcher responsibilities; do not assume someone else owns a task. [V:dbJ_k9_jkR4] Assign dispatchers to departments with matching KPIs as you grow past a few dispatchers; require a customer-history check; schedule ride-alongs. [V:d4WHMztlcX0]
**Communication scripts:** state the diagnostic fee up front; set arrival-window expectations and have the customer repeat them; for absent homeowners get a spending-limit approval on a recorded line (one presenter's example: $500, her own rule); keep reusable delay texts. [V:ga-wSdcVRRk]
**Seasonal use of Dispatch Pro:** lean toward drive time in maintenance season and toward revenue as the first hot days approach; routing-heavy setups suit large service areas. [V:G9F0ebmCZj0][V:AEss1EzOpbU]
**TitanAdvisor items tied to dispatch** (points and thresholds as stated in 2024 to 2026 videos; some were revised in January 2026): shifts (over 75% of technicians with a shift in the next week = 3 points), skills (match above 90% of booked jobs = 4 points at the time), Optimize Technician Route (more than 0.1 clicks per active technician = 1 point; more than 0.2 = 3), texting technicians from the board. You earn no usage points until setup is complete. [V:wpz8DbMb3HU][V:QpcEa-9wPI4][V:bnQO4SeA72Y][V:30LQzl2HWKQ]

## Troubleshooting and gotchas

- **A booked job is not on the board.** Check it is assigned (unassigned jobs show only in the jobs tray **Unassigned** tab), the date, the filters (clear all and refresh). [D]
- **A technician is missing.** Check **Teams Management > Board Visibility**, the shift and PTO filters, skills filter, and for past dates whether they had a job, a scheduled non-job event or clock timesheets. [D]
- **Jobs missing from the map.** Only validated addresses appear; validate from the location record or set latitude and longitude. [D]
- **The "wrong" technician got a Dispatch Pro job.** Run the troubleshooter; look at skills, zones, shifts, max drive time. Jobs with no skills can go to anyone. [D][V:araZMYyoND8]
- **Dispatch Pro leaves jobs unassigned.** Check max-drive-time alerts, narrow skills, missing shifts, job types not enabled, multi-technician or multi-day jobs (never assigned). [D]
- **Dispatch Pro and a manual move collide.** Manual wins; use Technician-specific Job to hold a job. [D]
- **Mass Reschedule created double-bookings.** It does not check conflicts. [D]
- **Customers got several dispatch texts.** Turn on the limit for multiple technicians (procedure 9). [V:j5x8aOkZYrc]
- **Optimize Technician Route says there is no route.** Too many jobs, tight windows, or unverified addresses. [D]
- **Changes in Settings need a Support call.** Skills, shifts, Mass Reschedule, Clock In/Out, zones on the board. [D]
- **Dispatch Pro feels chaotic at first.** Owners reported the schedule dropping to unassigned on day one, then settling after a few days; the value comes over weeks. [V:PgY-uxiDz8A][D]
- **Skills filter hides technicians who have no skills.** [D]
- **Using a TitanAdvisor card:** no usage points until setup items are complete. [V:bnQO4SeA72Y]

## Changed over time

- **2017 to 2020:** GPS integration lived at **Settings > Integrations > GPS** (still current); the "2.0 dispatch map" and an "optimize route" button arrived by 2020 and are now called Map 2.0 and Optimize Technician Route. [V:vDyaap_CoZs][V:JvKSpRmA-Lo][D]
- **2022:** job details flyout introduced, with an opt-out. [V:HZ17-MP9Kps] The Emergency Outage Dispatch Report was in use by 2022; a 2023 fix swapped its status filter for a next-appointment KPI. [V:Q9T770vsguA][V:wOWJWL6OCpI]
- **2024:** Dispatch Pro ran every 10 minutes with five tabs; Technician Ranking added in release 69; on-call shifts and on-demand suggestions were roadmap items; shifts replaced the old capacity board for some shops. [V:i_vYO7mHnPM][V:6ldHzRjFM9c][V:44k2vkIHoos]
- **2025:** Assist mode, Dispatch Console, a dedicated messaging space (Winter), Weekly board; Fall 2025 combined messages and notifications into the Activity Center and previewed the redesigned board; adaptive capacity arriving as the real-time alternative to adjustable capacity. [V:S29UkWO-ADs][V:bTbqJn6ec10][V:AlDkANYj8Lg][V:rhzbmua6rO4][V:L7TWSohGdOM]
- **2026:** Supervisor console (early 2026), Dispatch Pro optimization up to two years, flexible timekeeping on the new board, customizable jobs-tray tabs and a rebuilt skills screen (Summer release). [V:G9F0ebmCZj0][V:Krz6VS0Y8-o] The help center now also documents on-call shifts (setting 1.7), shift extension (1.8), per-day Running and Solving modes, and Move Up and Move Down Assist; introduction dates are not stated. [D]
- **Colors:** Classic board colors were not customizable; the new board adds Modern and (ST-83) Custom. [D]
- **Dummy technicians** for unassigned jobs are replaced by the Holding Area. [D][V:NPUJ59yrunE]
- **Promotions** in older clips (such as a 2025 discount on Dispatch Pro) have expired. [V:LCllhcBOdv4]

## Variants by business type

- **Residential service and replacement:** the target for Dispatch Pro, Optimize Technician Route and Mass Reschedule. [D]
- **Commercial:** the commercial help section carries the same board articles and calls jobs work orders. Dispatch Pro is "primarily for residential service and replacement" and one commercial contractor found it works better where skills are uniform (2025). [D][V:-LIADgvdeUc] A 2020 tip says the optimize-route button suits commercial clients promised a day, not a time. [V:JvKSpRmA-Lo] Big commercial relationship accounts want a human; use agents and online booking for residential job types only. [V:G9F0ebmCZj0] Create commercial-specific job types so automations tell a commercial no-cool from a residential one. [V:AEss1EzOpbU] Custom job-tray columns were pitched for commercial service, replacement and construction. [V:U_GjtMtplqc]
- **Construction:** Crew scheduling (left navigation **Tools > Crew Scheduling**; earlier **Daily to Crews**; lead technician actions permission; permanent or floating crews). [D][V:rhzbmua6rO4] Adaptive capacity is a poor fit for multi-day new construction and large commercial projects. [V:dKjmJ1QWH5o]
- **Pest, pool and lawn:** **Advanced Route Optimization** (**Dispatch > Routing > Advanced Optimization**) places up to 1000 jobs, recurring service events and visits in one run with goals (minimize drive time, maximize revenue, balanced appointments, minimize distance), road restrictions and a preview you must **Apply**. Private Preview, needs Routing enabled and CSM request; it is a separate tool from Optimize Technician Route. [D]
- **Roofing:** one roofing operator's setup had CSRs book only, Dispatch Pro assign the salesperson by job type, and subcontractors set up as technicians; that is their configuration, not a default. [V:1LCvIxpSB-E]

## Related guides
- `booking-scheduling` (adaptive capacity, arrival windows, Scheduling Pro)
- `pro-products` and `ai-atlas-agents` (Dispatch Pro as a Pro product, Max, virtual agents)
- `field-mobile-app` (dispatch, arrive, close out; GPS on the phone)
- `payroll-timekeeping` (clock in and out, flexible timekeeping, time off)
- `titan-advisor` (scoring for dispatch features)
- `reporting-kpis` (Dispatch Pro utilization and performance reports)
- `customer-communication` (dispatch notifications, bios, tracking links)
- `contact-center-csr` (booking habits that feed dispatch)
- `commercial-construction`, `roofing-exteriors`, `setup-admin`

## Official docs
- Use the new Daily and Weekly Dispatch Board - https://help.servicetitan.com/docs/use-the-new-daily-and-weekly-dispatch-board.md
- Configure Dispatcher Preferences on the New Daily and Weekly Dispatch Board - https://help.servicetitan.com/docs/configure-dispatcher-preferences-on-the-new-daily-and-weekly-dispatch-board.md
- Use the Daily Dispatch Board (Classic) - https://help.servicetitan.com/docs/use-the-daily-dispatch-board.md
- Filter the Dispatch Board - https://help.servicetitan.com/docs/filter-the-dispatch-board.md
- Save and reuse filter combinations with quick filters (Release Hub) - https://help.servicetitan.com/release-hub/docs/save-and-reuse-filter-combinations-on-the-daily-dispatch-board-with-quick-filter.md
- Use Technician Shifts - https://help.servicetitan.com/docs/use-technician-shifts.md
- Clock technicians in and out from the Dispatch Board - https://help.servicetitan.com/docs/clock-technicians-in-and-out-from-the-dispatch-board.md
- Manage skills for technicians and job types - https://help.servicetitan.com/docs/manage-skills-for-technicians-and-job-types.md
- Use Optimize Technician Route - https://help.servicetitan.com/docs/use-optimize-technician-route.md
- Assign and optimize jobs in bulk with Advanced Route Optimization - https://help.servicetitan.com/docs/assign-and-optimize-jobs-in-bulk-with-advanced-route-optimization.md
- Reschedule multiple appointments at once with Mass Reschedule - https://help.servicetitan.com/docs/reschedule-multiple-appointments-at-once.md
- Text technicians from the Dispatch Board - https://help.servicetitan.com/docs/text-technicians-from-the-dispatch-board.md
- Configure Dispatch Board Alerts - https://help.servicetitan.com/docs/configure-dispatch-board-alerts.md
- Dispatch efficiently with Map 2.0 - https://help.servicetitan.com/docs/dispatch-efficiently-with-map-20.md
- Add GPS providers - https://help.servicetitan.com/docs/add-gps-providers.md
- Enable native GPS access for the ServiceTitan Field Mobile App - https://help.servicetitan.com/docs/enable-native-gps-access-for-fma.md
- Book a recall or warranty job - https://help.servicetitan.com/docs/book-a-recall-or-warranty-job.md
- Emergency Outage Dispatch Report - https://help.servicetitan.com/docs/emergency-outage-dispatch-report.md
- Dispatching Home (Commercial) - https://help.servicetitan.com/commercial/docs/dispatching-home.md
- Dispatch Pro Home - https://help.servicetitan.com/docs/dispatch-pro.md
- Dispatch Pro overview - https://help.servicetitan.com/docs/dispatch-pro-overview.md
- Dispatch Pro Settings overview - https://help.servicetitan.com/docs/dispatch-pro-settings-overview.md
- Adjust Dispatch Pro Routing Settings - https://help.servicetitan.com/docs/adjust-dispatch-pro-routing-settings.md
- Adjust Dispatch Pro Locking Jobs Settings - https://help.servicetitan.com/docs/adjust-dispatch-pro-locking-jobs-settings.md
- Adjust Dispatch Pro Prioritization Settings - https://help.servicetitan.com/docs/adjust-dispatch-pro-prioritization-settings.md
- Adjust Dispatch Pro Technician Settings - https://help.servicetitan.com/docs/adjust-dispatch-pro-technician-settings.md
- Adjust Dispatch Pro Modes Settings - https://help.servicetitan.com/docs/adjust-dispatch-pro-modes-settings.md
- Use Dispatch Assist in Dispatch Pro - https://help.servicetitan.com/docs/use-dispatch-assist-in-dispatch-pro.md
- Manage jobs with Dispatch Pro Auto Mode - https://help.servicetitan.com/docs/manage-jobs-with-dispatch-pro-auto-mode.md
- Manage technicians with Dispatch Pro Auto Mode - https://help.servicetitan.com/docs/manage-technicians-with-dispatch-pro-auto-mode.md
- Dispatch Pro Console settings overview - https://help.servicetitan.com/docs/dispatch-pro-console-settings-overview.md
- Best practices playbook: Maximize Dispatch Pro - https://help.servicetitan.com/docs/best-practices-playbook-maximize-dispatch-pro.md
- Not read, but you will want them: Adjust Dispatch Pro Technician Ranking Settings - https://help.servicetitan.com/docs/adjust-dispatch-pro-technician-ranking-settings.md ; Run the Dispatch Pro troubleshooter tool - https://help.servicetitan.com/docs/run-the-dispatch-pro-troubleshooter-tool.md ; Customize the Jobs Tray with custom tabs on the new Dispatch Board - https://help.servicetitan.com/docs/customize-the-jobs-tray-with-custom-tabs-on-the-new-dispatch-board.md ; Schedule and manage a non-job event on the Daily and Weekly Dispatch Board - https://help.servicetitan.com/docs/schedule-and-manage-a-non-job-event-using-a-new-experience.md ; Set up and prioritize tags for the Dispatch Board - https://help.servicetitan.com/docs/set-up-and-prioritize-tags-for-the-dispatch-board.md ; Book a recall job from an existing job - https://help.servicetitan.com/docs/book-a-recall-job-from-an-existing-job.md ; How do I see recall jobs by technician in my reports? - https://help.servicetitan.com/docs/how-do-i-see-recall-jobs-by-technician-in-my-reports.md ; Fleet Pro Home - https://help.servicetitan.com/docs/fleet-pro.md ; Enable Dispatch Pro: Detailed Setup - https://help.servicetitan.com/docs/enable-dispatch-pro-detailed-setup.md ; Enable Dispatch Pro: Turnkey Setup - https://help.servicetitan.com/docs/enable-dispatch-pro-turnkey-setup.md ; Dispatching icon and alert glossary - https://help.servicetitan.com/commercial/docs/dispatching-icon-and-alert-glossary.md

## Sources
- mlo78oanWY4 | 2026-04-16 | Navigating the New Dispatch Board (podcast)
- NPUJ59yrunE | 2026-04-16 | Navigating the New ServiceTitan Dispatch Board (clip)
- U_GjtMtplqc | 2026-10-21 | Personalize Your Dispatch Board (job tray columns)
- bnQO4SeA72Y | 2026-06-05 | Optimize technician routes (TAD Tune-Up)
- wpz8DbMb3HU | 2026-10-29 | Set and View Technician Shifts (TAD Tune-Up)
- j5x8aOkZYrc | 2026-10-14 | Bulk Technician Dispatch (TAD Tune-Up)
- QpcEa-9wPI4 | 2024-12-24 | Match Jobs to the Right Techs with Skills
- AEss1EzOpbU | 2026-11-06 | Maximizing and Implementing Dispatch Pro (podcast)
- araZMYyoND8 | 2026-11-19 | Mastering AI Adoption With ADCAP, Virtual Agent, and Dispatch Pro
- 7--CEvdhuDc | 2026-11-20 | How HomeX gets dispatchers to trust AI tools
- HimWZAmwczo | 2026-11-06 | Automated dispatch in a week with ServiceTitan Max
- Krz6VS0Y8-o | 2026-06-24 | Release #78 notes overview, Summer 2026
- rhzbmua6rO4 | 2025-10-10 | Release #75 notes overview, Fall 2025
- G9F0ebmCZj0 | 2026-04-02 | Spring Scheduling: Optimize Dispatching for Summer
- _uLwhUuBwnU | 2026-03-09 | AI Dispatch Tripled Average Ticket (clip)
- REaBeOGVwJw | 2026-03-28 | How an electrical contractor automated dispatch (clip)
- PgY-uxiDz8A | 2026-09-18 | I Let AI Dispatch My Techs Across 5 Counties
- m-wCE3ZNmrY | 2026-06-05 | Electrician software and callbacks (clip)
- BoMB1RhKULs | 2026-07-16 | Stop Losing Jobs to Callbacks (clip)
- dKjmJ1QWH5o | 2026-01-15 | Real-Time Scheduling with Adaptive Capacity Planning
- WM-l7BX69BU | 2025-10-09 | The 20% Advantage: Scheduling Pro and Dispatch Pro
- -LIADgvdeUc | 2025-09-27 | Dispatcher KPIs (Lunch & Learn)
- ga-wSdcVRRk | 2025-10-04 | Dispatcher Tips (Lunch & Learn)
- L7TWSohGdOM | 2025-08-30 | Utilizing ServiceTitan Automations in the Call Center
- LCllhcBOdv4 | 2025-02-22 | Top 5 Tips for the Dispatch Board and Dispatch Pro
- S29UkWO-ADs | 2025-03-20 | Maximize Productivity with Dispatching Automations
- ofX0gTEQRFg | 2025-03-06 | Enhancing Dispatcher Efficiency with Dispatch Assist
- AlDkANYj8Lg | 2025-03-21 | Optimize Large Job Scheduling with Weekly Dispatch Board
- bTbqJn6ec10 | 2025-03-22 | Streamline Communication with Dispatch Messaging
- dbJ_k9_jkR4 | 2025-03-02 | Defining the Roles of a CSR and Dispatcher
- 1LCvIxpSB-E | 2025-03-18 | Mastering Roofing Success with ServiceTitan
- 6ldHzRjFM9c | 2024-11-07 | Streamline Dispatching Like a Pro (workshop, July 2024)
- i_vYO7mHnPM | 2024-04-04 | How Dispatch Pro Automates Dispatching
- 30LQzl2HWKQ | 2024-08-29 | Dispatch Board Messaging
- 44k2vkIHoos | 2024-12-05 | How Schedule Assistant Transforms Dispatching
- ED7pKJ4O4tc | 2024-09-03 | The Critical Role of an Emergency On-Call Dispatcher
- 5LOPE1ImsBg | 2024-11-07 | Master Fleet Management Like a Pro
- RN65bkLSFbE | 2024-11-05 | How Dispatch Pro Increases Revenue
- PFLEeHc7DDk | 2024-11-05 | How to Make Dispatchers More Efficient
- YYmbsxkj72g | 2023-05-04 | Introducing Fleet Pro (2023 demo)
- wOWJWL6OCpI | 2023-02-14 | The Emergency Outage Dispatch Report Has Been Updated
- Q9T770vsguA | 2022-02-10 | Emergency Outage Plan
- HZ17-MP9Kps | 2022-12-19 | How To Use (Or Disable) The Dispatch Board Flyout
- d4WHMztlcX0 | 2021-11-09 | Dispatch is Both an Art and a Science
- JvKSpRmA-Lo | 2020-07-29 | 7 Dispatching Tips For Contractors
- vDyaap_CoZs | 2017-03-17 | ServiceTitan GPS Integration

## Unverified or conflicting items
1. **How often Dispatch Pro runs.** The help center says every 10 minutes in business hours and hourly outside; 2024 videos say every 10 minutes (configurable 5 to 60 only through Support); a November 2026 customer interview says it runs every minute. Trust the help center unless Support says otherwise. [D][V:i_vYO7mHnPM][V:6ldHzRjFM9c][V:AEss1EzOpbU]
2. **On-call shifts and Dispatch Pro.** The best-practices playbook says it ignores On-Call shifts (extend regular shifts instead); the Routing settings (updated Oct 2026) have setting 1.7 to use on-call shifts. Check which your account shows. [D]
3. **Redesigned board and ST-83 items.** The help center calls the board Early Access and marks many options "coming soon"; I could not confirm which are live in any given account (custom colors, company defaults, clock markers, tabs in Dispatcher Preferences).
4. **Preferred or recent technician assignment (Dispatch Pro Technician Settings).** Listed in the settings overview, but I found no steps in the Technician Settings article.
5. **Skills as a Dispatch Pro prerequisite.** A 2024 video says skills are required before Dispatch Pro or Schedule Assistant; the help center says Dispatch Pro still runs and treats missing skills as "anyone can do anything" (recommended, not strictly required).
6. **Regular shift color.** A 2026 video said green; the help center says white (regular or overnight). Used white. [D][V:wpz8DbMb3HU]
7. **Skills changes on booked jobs.** Help center: job-type skill changes do not alter already booked jobs. Summer 2026 video: the rebuilt skills screen applies a changed skill to booked future jobs. Likely a difference between the old and rebuilt screens; not confirmed. [D][V:Krz6VS0Y8-o]
8. **TitanAdvisor point values** in the videos were revised in January 2026 and may differ now. [V:QpcEa-9wPI4][V:30LQzl2HWKQ]
9. **Fleet Pro, Arrive by GPS and Zubie details** come from 2023 to 2025 videos or article titles I did not open; confirm current features, pricing and setup.
10. **Emergency phone fallback behavior** (simultaneous ring, up to 10 numbers, Phones Pro toggle) is from a 2022 video; the current Emergency Phones Fallback article was not read. [V:Q9T770vsguA]
11. **Customer figures** (65 to 75% assigned, 20 to 50% utilization, $390 to $1,150 ticket, 54% revenue claim) are self-reported or promotional and are not benchmarks.
12. **Dispatch Pro pricing and package details** (and whether Max includes Dispatch Pro in your contract) are not stated in the sources; ask your CSM.
13. **Dedicated emergency and callback dispatch articles** do not exist in what I read; the emergency procedure is assembled from priority, tag, alert and customer-practice sources.
