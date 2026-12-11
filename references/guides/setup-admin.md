---
topic: setup-admin
title: Setup, administration, roles and permissions
last_verified: 2026-12-10
newest_video_source: 2026-11-24
help_articles_checked: 31
---
# Setup, administration, roles and permissions

## Quick answers

1. **Where do I change what a role or a person can do?** Roles: **Settings > People > Role Permissions**. One person: **Settings > People > Employees** (or **Technicians**) > **Edit** > **Permissions**. Use the **Search** field, and hover over a permission name for a short description. See "How to find, read and change a permission". [D]
2. **I gave one person an extra permission and it disappeared.** Manual permissions on a person are temporary unless the person is an admin, and system updates reset them to the role. Make it permanent by changing the role. See "How to change permissions for a whole role". [D]
3. **What roles come built in?** Admin, Dispatch, Accounting, Field Manager, Sales Manager, CSR, General Office, and Technician. Defaults are in "Typical roles". [D]
4. **Where can I practice without breaking live data?** **Practice** is the stable training copy. **Next** previews the upcoming release. Open either from your profile icon (**Train in Practice**, **Test in Next**). See "How to use Next and Practice". [D]
5. **Do my edits in Next or Practice stick?** No. Next is synced from live on Fridays and edits expire in a week. Practice resets with each release. Export anything you want to keep. [D]
6. **What are the onboarding stages?** Pre-Implementation, Implementation, Go Live. You track them in LaunchPad. See "How to run onboarding". [D]
7. **How do I get old data in?** Send your implementation manager four spreadsheets (Customers, Equipment, Jobs, Estimates) or connect your accounting or CRM source. See "How to prepare data for import". [D]
8. **How do business units, job types and tags fit together?** Job types link to business units and tags. Business units drive reporting and technician scorecards. Set them up under **Settings > Operations**. See the three setup procedures. [D]
9. **Can I delete a business unit, tag or employee?** No. Tags and employees can only be deactivated. Business units should be changed only after talking to your CSM. [D]
10. **Who can I call for help?** Technical Support fixes problems (**Help > Get Help**). Your CSM advises on best practice. Your Pro Product Specialist covers Pro products. See "How to get help". [D]
11. **How do I train office and field staff?** Academy courses are assigned by company position, and certification is free. Pilot with one to three people, pick champions, keep sessions short. See "How to roll out to staff". [D][V:HfREq47726I][V:DVyS8QY0AVk]
12. **Which permissions force multi-factor sign-in?** A list of "sensitive" permissions (user management, billing, import/export, phone settings and more). See "How to find, read and change a permission". [D]
13. **How do I remove a former employee?** Deactivate, never delete, after reassigning open jobs. See "How to deactivate an employee or technician". [D]
14. **How long does implementation take?** Not stated in current official articles. An enterprise team said 12 to 16 weeks in 2025. See "How to run onboarding". [V:KgWTLeX2_i4]

**Contents:** What this covers; Before you start; Procedures (onboarding and go-live; people and permissions; business units, job types, tags, custom fields; Next and Practice; training and help); Best practices; Troubleshooting; Changed over time; Variants; Related guides; Official docs; Sources; Unverified items.

## What this covers and who it is for

This guide is for owners, office managers and the person you named as your ServiceTitan admin. It covers first setup, onboarding and go-live, employees and technicians, roles and permissions, the foundation settings (business units, job types, tags, custom fields), the Next and Practice sandboxes, importing data, training and adoption, and where to get help.

Most of it applies to every business type and trade, and to all plans (Core, Pro products, Max). [D] ServiceTitan Max has its own admin setup, pre-go-live and 30-day checklists, which sit on top of this foundation. [D] Pro products (Dispatch Pro, Contact Center Pro, Field Pro and others) are normally turned on by your Customer Success Manager (CSM) or Pro Product Specialist (PPS), not by you. [D]

Some things need Support or your CSM: permissions marked "See note" in the permission tables need account configuration, payroll on profiles needs account configuration, and deactivating employees and technicians needs account configuration. [D] Companies on Enterprise Hub manage some roles and job-type edits centrally. [D]

## Before you start

- **Be an admin, or have the right permissions.** Admins have all permissions by default. For delegated work, the permissions are: **Access settings**, **View or update user employee permissions**, **Assign user roles**, **Edit employee/technician**, **Activate/deactivate employee**, **Edit another user's username or password**, **Edit business units** (and **View business units** for read-only), **Edit job type**, **Edit tag type**, **Edit custom field type**, **Import/export data**, **Academy company admin**, and **Access Feature Configurations**. [D] Two profile articles call the first and fourth ones **Edit Employee** and **Activate Or Deactivate Employees**; look for the closest match. [D]
- **Check who to ask.** Know your onboarder, CSM and PPS names before you need them. [D]
- **Have ready:** company legal details, employee and technician names, emails and mobile numbers (each profile needs a unique email or mobile), technician home addresses, your trades, business units and job types, a price book (a PDF is acceptable at first if tasks, services, materials and equipment are clearly separated), and your current phone provider details. [D]
- **Pick a workstream owner for each area** (calls and dispatch, accounting, inventory, memberships, payroll) who can make decisions. [D][V:KgWTLeX2_i4]
- **Set up MFA early.** Multi-factor authentication adds protection and is required for many permissions. [D]

## Step-by-step procedures

### How to run onboarding (three stages)

1. Check the email from your account representative, click the link and create your password. [D]
2. Open **LaunchPad**. During onboarding you land there automatically, or click the rocket icon in the navigation bar. Your task list, progress bar, go-live date and onboarding team card are on the home view. [D]
3. Complete the onboarding discovery questionnaires for your workstreams: Onboarding Basics (trades, residential or commercial, same-day versus project work), Accounting, Call Center and Dispatch, Inventory, Memberships and Service Agreements, Payroll, and Misc/Admin. Enter what you know; you can fix the rest later. [D]
4. Pre-Implementation (before the kick-off call): prepare your price book, data, accounting setup, phone provider details, and merchant account survey. Enterprise customers may skip the discovery tasks. [D]
5. Implementation starts at the kick-off call. You work with your Implementation Consultant and Data Quality Analysts on the first data import, integrations and account configuration. [D]
6. Training, testing and sign-off follow (see the go-live procedure below). [D]
7. Go Live: you have an Export Call to confirm exports to your accounting software work, then you begin booking jobs, building estimates and collecting payments. Your CSM takes over after go-live, and you continue TitanAdvisor tasks. [D]

What to expect: LaunchPad replaces the older Prepare to Launch experience; your onboarding specialist manages the task list, and some tasks complete on their own when you do the matching action. Upload files (pricebook, data, membership files) directly to a task. LaunchPad was a private preview enabled by the onboarding team, so you may not see it. [D]

Timing: official articles give no current duration. An enterprise implementation consultant described 12 to 16 weeks in 2025 (about 4 weeks data discovery, 4 weeks build and configuration, 2 weeks user testing and training, about 4 weeks of post-go-live support). [V:KgWTLeX2_i4] A 2020 trainer said 3 to 12 weeks depending on size. [V:S5UXEgeHuss][V:k_HyK7IJBhM] One owner said the switch took a couple of days; treat it as an outlier. [V:126zQXkhTJU]

### How to set up the foundation in the right order

Work in this order, because later steps depend on earlier ones. The order comes from the ServiceTitan Max admin checklist; the settings themselves are the ones described in the other procedures in this guide. [D]

1. **Company configuration:** verify company profile, business hours, business units, zones (by ZIP code), job types and job mapping, tags, arrival windows, campaigns and tracking numbers, and confirm the price book is loaded. [D]
2. **Users:** add or import office staff, technicians (with home addresses, which Dispatch uses for drive time), managers and admins, and marketing users. Then define technician skills and shifts. [D]
3. **Roles:** review default roles, create custom ones if needed, enable workflow-specific permissions deliberately, assign every user to a role, then sign in as a sample user from each role to test. [D]
4. **Workflows** (booking, dispatch, pricing, marketing, field), then **go-live validation**. [D]

Tip: one arrival window for the whole day gives Dispatch the most flexibility; do not exceed one 4-hour morning and one 4-hour afternoon window. [D]

### How to prepare data for import

1. Ask your Implementation Manager for the templates: Customers.xlsx, Equipment.xlsx, Jobs.xlsx and Estimates.xlsx. A separate template exists for accounts receivable. [D]
2. Fill in the required columns (shaded pink; optional are white). Leave optional columns blank if you have no data. [D]
3. Save each file as XLSX with the same file name (for example customers.xlsx). [D]
4. Send the finished files to your Implementation Manager, or upload them to the matching LaunchPad task. [D]
5. Import from one source only, the one with the most accurate customers, invoices and jobs; your onboarder helps you choose. [D]
6. If you import from QuickBooks Online, you authorize ServiceTitan and it pulls three reports (client list, invoice list, sales by client). For QuickBooks Desktop, install the web connector first. [D]
7. Ask your old vendor for an export as early as possible. Export guides exist for Housecall Pro, FieldEdge, mHelpDesk, Successware, Wintac and ServiceFusion. [D]
8. Clean first: remove duplicates and unwanted records, and prune your price book. A 2020 example pruned a 500-item price book you only used 100 of. [D][V:S5UXEgeHuss]
9. Review the first import carefully. Common problems: data landed in notes instead of tags, or names stored last-first. The first load is a draft; expect a final import near go-live. [V:S5UXEgeHuss][V:k_HyK7IJBhM]

Limits: location notes have an 8,000-character limit; customer notes have none. The most common cause of a delayed go-live is a problem in the data import, so connect your data early. [D] Some old vendors charge for a full export, and the cheaper export can make onboarding harder (2020). [V:k_HyK7IJBhM]

### How to add an office employee

1. Click **Settings** in the top toolbar, then go to **People > Employees**, then click **Add**. [D]
2. Enter **Employee Name** and **Company Position** (required; up to 5 positions). Choose **Role** (sets default permissions), **Business Unit**, **Manager** and a photo. [D]
3. Enter a unique **Email** (required) and optionally mobile and **Office Phone**. Office Phone must be the real desk number, not a tracking number. [D]
4. Enter a unique **Username** (required). Suggested format: first initial, last name, employee ID. [D]
5. Click **Save Changes**. Payroll and Permissions tabs are optional and can wait. [D]
6. Watch the **Status** column: Pending (invite sent), Accepted (account made, not signed in), Admin Assigned, Never logged in, No user account, or the last sign-in date. [D]

Bulk actions: select employees and use **Actions** to activate, deactivate, send password reset or send account invite. [D]

### How to add a technician

1. Go to **Settings > People > Technicians** and click **Add**. [D]
2. Enter **Technician Name**, **Company Position** (up to 3), **License Type** (Managed or Non-managed; managed technicians can increase your bill), **Role**, **Skills** and **Business Unit** (one only). [D]
3. Enter a unique mobile number or email (one is required). [D]
4. Under **ServiceTitan Mobile Access**, keep **Enable Mobile Access** on, set appointment visibility, and choose how the account gets created (create later, send invitation, or create username and password). [D]
5. Enter **Team**, **Main Zone** and **All Zones**. [D]
6. Enter **Daily Revenue Goal**, **Burden Rate** and **Project Label**, then truck and warehouse. **Truck** is required. [D]
7. Enter the home address and click the map pin to validate it. It feeds route optimization, maps and delivery of purchase orders. [D]
8. Click **Save Changes**. [D]

Bulk add: before go-live, the setup guide lets you upload a file of employees or technicians (download the template from each screen; the two differ). After you go live you cannot bulk add. [D]

### How to find, read and change a permission

1. Go to **Settings > People > Role Permissions** (role) or **Settings > People > Employees** or **Technicians** > **Edit** > **Permissions** (person). [D]
2. Employee permissions are grouped: General (or Access to Admin), Accounting, Customer Communications, Job Booking & Dispatching, Lead Generation, Payroll & Admin, Pricebook, Purchasing & Inventory, Selling & Performing Work. Technician permissions are similar without some admin groups. [D]
3. Type in the **Search** field, or hover over a permission name for a short description. [D]
4. A lock icon at the end of a permission name means it is sensitive and forces multi-factor authentication. [D]
5. For a full list with plain descriptions and default roles, use the "Explanation of office employee permissions" article. Each row shows the name, what it allows and which default roles have it. "See note" means Support must configure your account before it works. Some permissions need another one first (for example, view or email customer statements needs AR management). [D]
6. Turn permissions on or off, then **Save Changes**. To undo, use **Permission Actions** (or **Role Actions**) > **Reset to ServiceTitan defaults**. [D]
7. To see the 25 sensitive permissions that force MFA, open **Security > MFA** and look at the **Privileged** column. Examples: edit employee or technician, edit another user's username or password, view or update user permissions, assign roles, activate or deactivate employees, view billing, edit general ledger accounts, AR management, email invoice, import/export data, phone settings, send message, generate API key. [D]
8. If someone is granted a sensitive permission, MFA turns on and an admin cannot turn it off while they hold it. They need a verified mobile number or an authenticator app. [D]

Field Mobile App technicians have their own permission list: **(New) Field Mobile App Experience** is required for the others (create, delete and sell estimates, add items, view total price and more). **Classic Mobile Experience** gives the legacy app, and ServiceTitan does not recommend both on for working jobs. [D]

### How to change permissions for a whole role

1. Go to **Settings > People > Role Permissions** and click **Edit** next to the role. [D]
2. Check or uncheck permissions. [D]
3. To apply the change to people already in the role, click **Role Actions > Save and update existing user permissions** and confirm with **Save and Update**. This erases custom permissions you set on individuals in that role. [D]
4. To apply to new people only, do not use that option. Click **Save Changes**. [D]

### How to create a role

1. Under Employee Roles click **Add** (for technicians, **Add Technician Role**), enter a name and click **Save**. [D]
2. Set the permissions by section, using Search and hover text, then **Save Changes**. [D]
3. You can also build a role from a person's permissions: open **Permission Actions** on the person and choose the option to create a new role. [D]
4. Example custom roles: CSR Lead, Senior Dispatcher, Marketing Manager. [D]

### How to grant a permission to one person

1. **Settings > People > Employees** (or **Technicians**) > **Edit** > **Permissions**. [D]
2. Tick the permission, then **Save Changes**. Remember it may reset on updates; for a lasting change, create or edit a role. [D]
3. Common examples: **Can access ServiceTitan Marketing Pro module** for marketing users (and agencies, who need their own employee account); **View Customer Payments Hub** (Payments section) to see payment history; **Edit another user's username or password** to let someone send password resets. [D]

### How to review who has what

1. Create a custom report from the **User Role & Permissions Audit Log** template to see role changes and permission changes with who did them and when. Pick a date range and click **Run Report**. [D]
2. On Enterprise Hub, build an **EH roles** or **EH users** rollup report (**rollup reporting > create report**) to see who holds each role across locations; you need view permission for those templates. [V:VPVveD7mMEw]
3. Review after every staffing change. [V:VPVveD7mMEw]

### How to deactivate an employee or technician

1. You cannot delete accounts. For a technician, first turn off **Enable Mobile Access** (Edit > ServiceTitan Mobile Access). [D]
2. Find open jobs for that technician (In Progress, Scheduled, On Hold) with a Jobs report or Search, and complete or reassign them. Set the departing technician's split to 0% on jobs you reassign. [D]
3. Export all their invoices. If already deactivated, reactivate and make them managed first. [D]
4. Go to **People > Technicians** (or **Employees**), select the person, click **Actions > Deactivate**, and confirm. [D]
5. To bring someone back, filter **Active** to **Inactive**, **Edit**, then **Profile Actions > Activate**. Technicians need a truck and license type. [D]
6. If the person is a project manager, reassign their clients first. [D]

### How to set up business units

1. Go to **Settings > Operations > Business Units** and click **Add**. [D]
2. Fill the **Details** tab. Key fields: **Name** (internal), **Official Name** (customer-facing), **Trade** and **Division** (these drive the Technician Scorecard and report filters), **Tags** (auto-added to jobs), **Default Tax Rate**, invoice header and message, **Overtime** rule. Complete the Address, Payroll and QuickBooks tabs. [D]
3. Save. [D]
4. Before using a new business unit, link it to: job types, technicians (each technician has one), payment processors (**Settings > Integrations > Payment Processing**, or technicians cannot take payments), arrival windows, pricebook categories, campaigns, customer notification tokens, payroll rules, document templates and saved report filters. [D]
5. Technicians must download their pricebooks for changes to reach mobile. [D]

Max naming convention: one business unit per trade and division, named Trade-Division (for example HVAC-Service), with location and segment added in front if you need them (Location-Segment-Trade-Division). No spaces, and no vertical bar (QuickBooks rejects it). Do not make a business unit for memberships. Keep maintenance inside Service unless you have a dedicated maintenance department. [D]

Before changing a live account: talk to your CSM, build a simplified version in Next first, and make the live change after hours in one sitting. Export reporting data before deactivating a unit. [D]

### How to set up job types

1. Go to **Settings > Operations > Job Types** and click **Add**. [D]
2. Fill in **Name**, **Business Unit**, **Priority**, **Duration**, **Sold Threshold**, **Class**, **Tags**, **Summary**, and the **No Charge**, **Tune up** options. Add custom fields if needed. [D]
3. Click **Save**. To retire one, **Edit** then **Deactivate**. [D]

Rules: set most job types to Normal priority, because too many High or Urgent drowns real emergencies. Set the sold threshold at least $1 above your diagnostic or dispatch fee; at $0 every completed job counts as converted and your close rates are wrong. If you set a business unit on a job type, only those job types show when that unit is picked. Add default services if everyone pays a standard diagnostic fee. Appointments on one job share its job type and business unit. [D]

Example priorities from the article: Emergency Call and Power Outage Urgent; No Heat, No AC and No Hot Water High; Warranty, Duct Cleaning and Filter Change Low. [D]

### How to set up tags

1. Go to **Settings > Operations > Tag Types** and click **Add** (needs **Edit tag type**). [D]
2. Choose a **Color**, **Name** (under 30 characters), **Code** (2 to 4 characters), and **Importance** (Medium or High). [D]
3. Tick **Conversion opportunity** if the tag marks a sales chance, and **Show on dispatch board** to show it on the board. Only High importance tags appear on the board. [D]
4. Click **Save**. Tags cannot be deleted; select and click **Deactivate**, and re-activate by filtering Inactive. [D]
5. To apply tags automatically, add them to a job type or a business unit. [D]

Replacement-opportunity tags: create the tag with Conversion opportunity ticked, then in **Price book > Equipment > Equipment Types** set a replacement age and the tag, and assign the type to each piece of equipment. Booking a job at a location with older equipment adds the tag. [V:I_WPQgbvV0I]

### How to set up custom fields

1. Go to **Settings > Operations > Custom Fields** and click **Add**. [D]
2. Enter **Name**, pick where it appears (customer, location, job, project, purchase order, equipment, employee, technician; more than one is allowed), and choose **Type**: Text, Dropdown (up to 1,000 options) or Numeric. [D]
3. For job fields, tick **Display on Call Booking Screen**, optionally **make this a required field**, and pick job types (blank means all). [D]
4. **Save**. Deactivate or reactivate under **Manage custom fields**. [D]
5. To report on one: open a report, **Edit Columns**, scroll to the bottom and tick it. [D]

Gotcha: once a custom field is on the Call Booking workflow, CSRs must set job type, business unit, campaign and priority by hand. [D] Do not make the booking screen "two feet long". [V:3xLTA7OOsHk]

### How to use Next and Practice

| | Go (live) | Next | Practice |
|---|---|---|---|
| Purpose | Real work | Preview the upcoming release | Stable, long-term training |
| Stability | Normal | Less stable | More stable |
| Refresh | n/a | Synced from live weekly on Fridays; edits expire in a week | Updated with each release; edits expire each release |

[D]

1. Open the **profile icon** in the top-right of the toolbar and pick **Test in Next** or **Train in Practice**. Or go to next.servicetitan.com or practice.servicetitan.com and sign in with your live username and password. A banner confirms you are in a sandbox. [D]
2. Technicians do not see those menu items on desktop; they go to the web addresses. [D]
3. Employee and technician profiles sync from live to each sandbox: username, password, name, email, mobile, active and verified status, role and permissions (up to 5 minutes). Password changes made in a sandbox do not go back to live. [D]
4. In legacy ServiceTitan Mobile, tap **Switch to a different environment** and pick Next (**Test in Next**) or Practice (**Train in Practice**). The office must first book a test job for that technician in that environment. [D]
5. In the Field Mobile App, tap **Menu > Switch Environment**, choose **Go** or **Next**, then **Apply and Sign Out** (iOS) or **Apply and Relaunch** (Android). [D]
6. Return to live when done. A banner shows testing mode. [D]

Cautions: emails and SMS are not delivered in either sandbox (except sign-in emails). Support cannot be contacted from sandboxes. If you use Intacct, exports from a sandbox land in your real Intacct. Tell your CSM if you want their changes mirrored in Next and Practice. [D] Do not build a price book in Next, because it is overwritten. [V:KyP6SE_Z21Y][D]

### How to run go-live

1. Finish onboarding readiness: roles for each Max role (Admin/Office Manager, CSR, Dispatcher, Technician, Marketing Manager), business units, job types mapped to units, technician profiles and shifts, arrival windows, customers with valid emails, and the telephone path confirmed in writing. [D]
2. Test end to end with test records: online booking, inbound call, dispatch, a field estimate, invoice to payment and accounting export, and a review request. [D]
3. Complete role-based training and hand out quick-start guides. [D]
4. Write a go-live day plan: support coverage, a rollback plan per Pro product, a triage list, a customer announcement and an end-of-day team huddle. [D]
5. Owner signs off, then confirm with your CSM. [D]

Enterprise pattern (2025): final data import Monday, keep using the old system and double-enter bookings, closed jobs and paid invoices Monday to Wednesday, go live Thursday, with morning and afternoon check-ins and about four weeks of extra support afterwards. [V:KgWTLeX2_i4]

After go-live, run the 30-day checklist: daily triage in week 1, then weekly checks of abandoned calls, online bookings, capacity and dispatch override patterns. Run Dispatch Pro in assist mode at first. [D] One shop ran assist mode for about a week before auto. [V:AEss1EzOpbU]

### How to roll out to staff

1. Make Academy your base. Active users get a Prepare to Launch curriculum by company position; new users appear in Academy within about 15 minutes. Admins have Academy admin access; grant others the **Academy company admin** permission. [D]
2. Assign courses: in Academy open **Courses**, click the course, **Manage enrollments > Enroll users**, choose Learner and **Confirm**. Learning plans and bulk enrollment work similarly. [D]
3. Track progress in **Insights > Course Enrollments & Completions**, or TitanAdvisor **Training > View Team Training**. [D]
4. Use the free role-based certification (administrator, CSR, dispatcher, accountant, inventory, technician). It runs in three levels (Explorer, Navigator, Commander). [V:HfREq47726I][V:synBmlMhYaA]
5. Roll out in waves: brief managers, pilot with chosen people, then everyone. [V:DVyS8QY0AVk]
6. Practice beside the lesson in Practice or Next. [V:HfREq47726I]
7. Tell the team early what is in it for them; explain automation means efficiency, not layoffs. [V:S5UXEgeHuss][V:k_HyK7IJBhM]

### How to get help

1. Click **Help** in the top toolbar > **Get Help**, and ask Atlas first. [D]
2. If needed, click **Create Support Case**, choose a category (My Account, Accounting/Financing/Inventory, Job Booking & Dispatching, Mobile Apps & Site Performance, Other Office Operations), pick a topic, describe the issue. Live chat and email are 24/7; phone has set hours. [D]
3. Include screenshots or a recording and clear steps to reproduce. You may need to give Support temporary access. [D]
4. For performance issues, hard refresh first (Ctrl+Shift+R on Windows, Command+Shift+R on Mac). [D]
5. View cases under **Help > My Cases**. [D]
6. For best practice, new features and success plans, contact your CSM from TitanAdvisor (**Contact your CSM**). Multi-location companies may not see it. [D]
7. Ideas for new features go in the Ideas platform. [D]

## Best practices and benchmarks

- **Simplify and commit.** One landscape operator said commit time (about 40 hours a week for 2 to 3 months, shared), use averaged labor, expect year one to be rough and year three dialed in (2026). [V:-YqeoAA8CrM] A landscape firm hit live in about 90 days with owner commitment, a weekly standing meeting and a countdown clock (2026). [V:DMAJZMfPufI]
- **Adapt to ServiceTitan.** One customer's first CSM asked for the "top 10 processes we need just to survive" and said following the ServiceTitan way avoids taking three times longer (2025). [V:FJU8cEZFym0]
- **Work backwards from reports.** Define the reports you want in five years before designing price book and data entry. [V:FJU8cEZFym0] A roofing contractor wishes they had mapped each role and built the price book properly from day one (2025). [V:v6yGWKDdKiw]
- **Populate every field and standardize.** Fill technician addresses, zones, job types and business-unit divisions; book the same kind of job the same way or reports skew (2024). [V:gYD4ur0gKnk]
- **Basics before Pro products.** [V:gYD4ur0gKnk] Get job types, adaptive capacity and skills in good shape before turning on Dispatch Pro (2026). [V:AEss1EzOpbU]
- **Do not gatekeep.** Involve field, office, accounting and memberships people; name key people per area. [V:gYD4ur0gKnk]
- **Name a champion.** Someone who reads release notes and takes courses; avoid a busy field manager (2026). [V:GsVzlK9NzY0] Start with one or two receptive people. [V:GsVzlK9NzY0]
- **Pilot technicians.** Three-phase rollout: managers, pilot, all. 86% adoption reported on a 1,000-plus technician rollout. [V:DVyS8QY0AVk] Pick tech-comfortable pilots to find bugs; or flip it and make your least tech-comfortable technician the champion. [V:DVyS8QY0AVk][V:synBmlMhYaA]
- **Keep training short and your own.** One-hour sessions, short clips in your own job types, include dispatchers and warehouse staff. [V:DVyS8QY0AVk] CSR phone training of about one hour in shifts. [V:yGYu_RQqROI]
- **Release routine.** Read notes, try features in Next, send a short summary, hold a 30-minute briefing, assign training about every six months. Expect about 80% to match your old way and 20% to be new (2024). [V:NUb22nyz3W4]
- **Use your CSM monthly.** Email your agenda ahead, copy your CSM on escalated tickets, use Support for bugs and your CSM for process. [V:FJU8cEZFym0]
- **Tags and tasks.** Link tags to job types, give each tag a daily report owner; chat if you need an answer within about 30 minutes, otherwise a task (2025). [V:RuX7BReQH-s] Keep one or two tags on the board. [V:X_bKY3J70dQ]
- **Vendor claims on certification (2024):** support cases down 35% at 30 days, TitanAdvisor score up 11% at 120 days. These are the vendor's numbers. [V:HfREq47726I]

## Troubleshooting and gotchas

- **Cannot sign in to Next or Practice:** reset your password in live, then use it. [D]
- **Technician cannot enter Test in Next:** the account may be unverified; send a password reset so they verify by email or text link (it opens in a browser). Also book a job for them in Next. [D]
- **Changes keep disappearing:** individual permissions reset on updates; edit the role. A role save with "update existing" wiped individual changes. [D]
- **Button or tab missing or grey:** a permission is off (for example deactivate customer, payroll tab, business unit edit). [D]
- **"Username already exists":** usernames are unique across ServiceTitan. A profile's email or mobile must also be unique in your company. [D]
- **Technician payments fail on a new business unit:** connect it to payment processors. [D]
- **Job type edits locked:** Enterprise Hub can lock name, threshold, add and deactivate. [D]
- **Cannot deactivate a technician:** open jobs are assigned to them. [D]
- **Academy not loading:** log in at the live site directly, not through Enterprise Hub; allow up to 15 minutes for new users; sessions end after about an hour idle. [D]
- **Marketing Pro invisible:** add the Marketing Pro permission. SMS is blocked until texting registration is done. [D]
- **New app permissions after updates:** a rollout found technicians could not add notes until the role got the note permission; techs should log in with username, not email. [V:DVyS8QY0AVk]
- **Phone go-live problem number one:** headset and microphone permissions. Use wired headsets and test every computer. [V:yGYu_RQqROI]
- **Do first inventory counts when nothing is moving.** [V:BWjk7gp4N_I]

## Changed over time

- **2017:** data review account, three to four cleanup rounds, one last data pull. [V:qkaWhZcQBb4]
- **2020:** welcome call, jump start wizard, discovery call, two data imports, focused calls, training, go-live; 3 to 12 weeks; Next account reset weekly. [V:S5UXEgeHuss][V:k_HyK7IJBhM]
- **2021 to 2024:** TitanScore became TitanAdvisor; certified administrator program became role-based STCU (2024). [V:HfREq47726I]
- **2022 (Release 58):** permissions redesigned with categories, search, tooltips, nested dependencies and saveable role presets; role permissions moved to People. [V:bEfY020uuCE]
- **2023:** profile-menu switch to Next or Practice; mobile "training mode" renamed. [V:KyP6SE_Z21Y]
- **2025:** Field Mobile App replaced the legacy technician app, with 45 to 120 days' notice. [V:f7KWEqbGGLk] Enterprise onboarding 12 to 16 weeks. [V:KgWTLeX2_i4]
- **Now:** LaunchPad replaces Prepare to Launch, [D] MFA is enforced for sensitive permissions, [D] technician certification launched July 2026. [V:synBmlMhYaA]
- **Job type naming:** older guidance says one or two words. Max now recommends Trade-Division-Detail, for example HVAC-Service-No Heat Less Than 10. [D]

## Variants by business type

- **Residential service and replacement:** the recommended job type, skill and business unit lists are written for you. [D]
- **Commercial and enterprise:** workstream owners, user acceptance and parallel testing, Enterprise Hub; roles and some job-type edits are managed centrally. [V:KgWTLeX2_i4][D] A door on a house is classed residential regardless of customer; one company redid onboarding for projects. [V:FJU8cEZFym0]
- **Roofing and exteriors:** map each role first, build price book up front, build role dashboards before go-live. [V:v6yGWKDdKiw]
- **Landscape (Aspire):** estimating simplicity and the multi-month commitment above. [V:-YqeoAA8CrM][V:DMAJZMfPufI]

## Related guides

product-map-and-glossary, titan-advisor, field-mobile-app, dispatch, booking-scheduling, contact-center-csr, payroll-timekeeping, accounting-integrations, pricebook-pricing, inventory-purchasing, reporting-kpis, integrations-api, commercial-construction, roofing-exteriors, release-timeline

## Official docs

- Getting Started with ServiceTitan Home - https://help.servicetitan.com/docs/getting-started-with-servicetitan.md
- Track your onboarding progress in LaunchPad - https://help.servicetitan.com/docs/track-your-onboarding-progress-in-launchpad.md
- Onboarding Discovery process - https://help.servicetitan.com/docs/onboarding-discovery-process.md
- Prepare your data for import into ServiceTitan - https://help.servicetitan.com/docs/prepare-your-data-for-import-into-servicetitan.md
- Admin setup checklist in ServiceTitan Max - https://help.servicetitan.com/docs/admin-setup-checklist-in-servicetitan-max.md
- ServiceTitan Max Pre-Go-Live Checklist - https://help.servicetitan.com/docs/servicetitan-max-pre-go-live-checklist-md-1.md
- ServiceTitan Max post Go-Live checklist - https://help.servicetitan.com/docs/servicetitan-max-post-go-live-checklist.md
- Understanding employee and technician permission roles - https://help.servicetitan.com/docs/understanding-employee-and-technician-permission-roles.md
- Set permissions for an employee or technician role - https://help.servicetitan.com/docs/set-permissions-for-an-employee-or-technician-role.md
- Set permissions for an individual employee or technician - https://help.servicetitan.com/docs/set-permissions-for-an-individual-employee-or-technician-1.md
- Explanation of office employee permissions - https://help.servicetitan.com/docs/explanation-of-office-employee-permissions-in-servicetitan.md
- Explanation of Field Mobile App technician permissions - https://help.servicetitan.com/docs/explanation-of-field-mobile-app-technician-permissions.md
- Multi-Factor Authentication: Updated sensitive permissions - https://help.servicetitan.com/docs/enforce-multi-factor-authentication-mfa-employees-sensitive-permissions.md
- User Role and Permissions Audit Log report template - https://help.servicetitan.com/docs/user-role-permissions-audit-log-report-template.md
- Add and manage office employee profiles - https://help.servicetitan.com/docs/add-and-manage-office-employee-profiles.md
- Add and manage technician profiles - https://help.servicetitan.com/docs/add-and-manage-technician-profiles-2.md
- Deactivate and reactivate a technician or employee account - https://help.servicetitan.com/docs/deactivate-and-reactivate-a-technician-or-employee-account-1.md
- Add and edit business units - https://help.servicetitan.com/docs/add-and-edit-business-units-2.md
- Best practices for managing business units - https://help.servicetitan.com/docs/best-practices-for-managing-business-units.md
- ServiceTitan Max Business units: best practices - https://help.servicetitan.com/docs/business-units-best-practices-and-recommended-list.md
- Set up and use job types - https://help.servicetitan.com/docs/set-up-and-use-job-types.md
- Set up job types, business units, and skills for ServiceTitan Max - https://help.servicetitan.com/docs/set-up-job-types-business-units-and-skills.md
- Manage tags - https://help.servicetitan.com/docs/manage-tags.md
- Use custom fields - https://help.servicetitan.com/docs/use-custom-fields.md
- Use ServiceTitan Next - https://help.servicetitan.com/docs/use-servicetitan-next.md
- Using ServiceTitan Practice - https://help.servicetitan.com/docs/using-servicetitan-practice.md
- Switch between Next and Go environments in the Field Mobile App - https://help.servicetitan.com/docs/switch-between-next-and-go-environments-in-fma.md
- ServiceTitan Academy FAQ for Academy Company Admin - https://help.servicetitan.com/docs/servicetitan-academy-faq-for-academy-company-admin.md
- Technical Support and Customer Success - https://help.servicetitan.com/docs/tech-support-customer-success-and-pro-product-specialists.md
- Contact ServiceTitan Technical Support - https://help.servicetitan.com/docs/contact-servicetitan-technical-support.md
- Using our Release Hub - https://help.servicetitan.com/docs/using-our-release-notes.md
- Listed but not read: Bulk add employees or technicians during onboarding - https://help.servicetitan.com/docs/bulk-add-employees-or-technicians-during-onboarding.md; Add and train new users in ServiceTitan Max - https://help.servicetitan.com/docs/add-and-train-new-users-in-servicetitan-max.md; Importing customers in bulk - https://help.servicetitan.com/docs/what-is-the-process-for-importing-customers-in-bulk-rather.md; Give ServiceTitan Support temporary access - https://help.servicetitan.com/docs/give-servicetitan-support-temporary-access.md

## Sources

- KgWTLeX2_i4 | 2025-08-14 | Implementation, Unfiltered (enterprise onboarding)
- NUb22nyz3W4 | 2024-09-13 | Safely test and prep for future updates
- RuX7BReQH-s | 2025-10-02 | Tags and tasks safety net
- KyP6SE_Z21Y | 2023-03-20 | Next vs Practice
- qkaWhZcQBb4 | 2017-09-25 | Data import process
- S5UXEgeHuss | 2020-06-24 | Switching from Successware
- k_HyK7IJBhM | 2020-10-05 | FieldEdge transition guide
- 126zQXkhTJU | 2025-07-30 | Switching was easier than expected
- v6yGWKDdKiw | 2025-07-31 | Onboarding for exterior contractors
- yGYu_RQqROI | 2026-04-30 | Contact Center Pro implementation
- -YqeoAA8CrM | 2026-08-18 | Over-engineered implementations fail
- DMAJZMfPufI | 2026-11-24 | 90-day Aspire implementation
- VPVveD7mMEw | 2025-03-23 | Enterprise Hub user role reports
- f7KWEqbGGLk | 2025-10-09 | New Field Mobile App
- X_bKY3J70dQ | 2025-04-18 | Tags, alerts, zaps and forms
- I_WPQgbvV0I | 2025-07-16 | Replacement opportunity tags
- 3xLTA7OOsHk | 2024-08-22 | Scheduling insights for CSRs
- AEss1EzOpbU | 2026-11-06 | Implementing Dispatch Pro
- BWjk7gp4N_I | 2024-07-25 | Getting started with inventory
- gYD4ur0gKnk | 2024-04-23 | Data mapping and onboarding
- GsVzlK9NzY0 | 2026-05-28 | Exteriors lessons, champions
- HfREq47726I | 2024-09-26 | Certified User program
- synBmlMhYaA | 2026-09-03 | Certified Technician
- FJU8cEZFym0 | 2025-11-13 | CSM relationship
- DVyS8QY0AVk | 2026-06-04 | Field app rollout at scale
- bEfY020uuCE | 2022-02-14 | Release 58

## Unverified or conflicting items

- **Current onboarding length** for Core, Pro or Max customers is not stated in any article I read; only the 2025 enterprise figure and 2020 figures exist.
- **LaunchPad availability.** The article calls it a private preview enabled by the onboarding team.
- **Permission label differences:** Edit Employee / Activate Or Deactivate Employees (profile articles) versus Edit employee/technician / Activate/deactivate employee (permission and MFA articles). The role article lists four editable employee roles but the defaults article describes eight.
- **Which employee roles an Enterprise Hub account edits where:** one Max checklist says technician permissions live in ServiceTitan and employee permissions in Enterprise Hub; the role article says only Enterprise Hub-created employees are locked.
- **MFA count:** the article lists 25 sensitive permissions; a late-2026 release video said seven more (sessions, single sign-on, automations and similar) were added. The article may be behind.
- **Tag board display:** the article says only High importance tags show on the board, plus a separate Show on dispatch board option; videos mention only the option.
- **Champion choice conflict:** tech-comfortable pilots (find bugs) versus the least tech-comfortable technician as champion (proof it is easy).
- **Practice in the Field Mobile App:** the current article lists only Go and Next; legacy mobile lists Practice. The Classic Mobile cutoff status is not confirmed.
- **Job type naming:** one or two words versus Trade-Division-Detail (Max). Not clear which to follow if not on Max.
- **Importing customers in bulk after go-live:** only the title was found; steps unread.
- **Vendor figures** for certification results and the old "no additional fees" support claim (2020) are unverified today.
