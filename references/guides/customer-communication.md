---
topic: customer-communication
title: "Customer communication: portal, notifications, texting and reminders"
last_verified: 2026-12-10
newest_video_source: 2026-11-12
help_articles_checked: 35
---
# Customer communication: portal, notifications, texting and reminders

## Quick answers

1. **What automatic messages can ServiceTitan send a customer?** Five: booking confirmation, appointment reminder, dispatch ("technician on the way"), arrival, and job completion survey, each by text or email. Setup is under **Settings > Communications > Customer Notifications**. See "How to turn on booking confirmations" and the four procedures after it. [D]
2. **Do I have to register before I can text?** Yes. Registration is mandatory for texting through ServiceTitan; without approval, chat and notification texts are unavailable or blocked. See "How to register your business for texting". [D]
3. **How do I put the technician's photo and bio in the "on my way" text?** Fill in the technician profile, drag the Technician Biography token into the dispatch template, and make sure the outbound MMS number is a local number. See "How to turn on dispatch notifications". [D][V:XSV5X2NjH-I]
4. **How do customers confirm by text?** Turn on **Automated Job Confirmations (via text)** and add the **Reply to confirm** token to the reminder. A reply of C, Y, Confirm, Confirmed or Yes confirms the appointment. See "How to turn on appointment reminders". [D]
5. **When do reminders go out, and can I send more than one?** 24 hours before the appointment or at a set time the day before. Only one reminder per appointment; there is no built-in month, week and day series. [D]
6. **Can I turn messages off for one customer, one job or one department?** Yes: per contact (bell icon), per job (**Job Notifications** toggle), or per business unit or job type (exclusions). See "How to control who gets messages". [D]
7. **A customer texted STOP. What now?** That number stops receiving texts from you until they reply with a restart keyword. See "How to handle consent, opt-outs and STOP". [D]
8. **What is the customer portal and who turns it on?** A web portal where customers pay invoices, accept estimates, see appointments and history. You enable it at **Settings > Communications > Customer Portal**, but your account must be configured first (ask your success or implementation manager). See "How to set up the New Customer Portal". [D]
9. **How do customers pay online?** Through payment links in invoice emails, SMS payment links, or the portal. Cards need ServiceTitan Payments. See "How to send estimate, invoice and payment links". [D]
10. **Can I text an estimate?** Not from the estimate screen. Email it with the online estimate link. Unsold estimates can be followed up by SMS only through Marketing Pro campaigns. [D]
11. **How do I set up two-way texting with customers?** Set up and enable Chat, give at least one CSR the chat permissions, and publish a local MMS number if you want photos. See "How to set up Chat". [D]
12. **What happens to texts that arrive after hours?** Set the Chat Autoresponder: one reply per customer per 24 hours, only one active message at a time. See "How to set up Chat". [D]
13. **How do I stop one customer from getting a review request?** Exclude a tag in an Advanced Setup survey, use a manual-request survey, or turn off their Job Notifications. See "How to turn on job completion surveys and control review requests". [D]
14. **Can I text promotions?** Only to numbers that gave written consent through the double opt-in, after Marketing Registration is approved. Details live in the marketing-pro guide. See "How to handle consent, opt-outs and STOP". [D]
15. **What does texting cost?** Carrier registration and surcharge fees are passed through at no markup. ServiceTitan's modeling for average usage is $20 to $50 a month (a 2021-era estimate that is still in the current FAQ). [D]

## Contents

1. What this covers and who it is for
2. Before you start
3. Procedures: registration and numbers; booking confirmations; reminders and reply-to-confirm; dispatch and photo/bio; arrival; templates and arrival windows; controlling who gets messages; consent and STOP; Chat; daily Chat use; surveys and review requests; New Customer Portal setup; inviting and scoping portal users; estimate, invoice and payment links; texting technicians from the dispatch board
4. Best practices and benchmarks
5. Troubleshooting, changed over time, variants, related guides, docs, sources, unverified items

## What this covers and who it is for

This guide covers everything the customer sees or receives from your company outside of a phone call: the automatic job messages, two-way texting and Chat, the customer portal, online estimate and payment links, survey and review requests, and the consent rules that sit behind all of it. Marketing campaigns (email, SMS promotions, direct mail) belong to the marketing-pro guide; phone handling and AI agents belong to contact-center-csr and ai-atlas-agents.

- **Plan.** Customer Notifications are included with your ServiceTitan subscription; texting additionally requires registration and carrier surcharge fees. [D]
- **Needs Support or your Customer Success Manager (CSM) first ("account configuration").** Customer Portal, Chat, SMS invoice payment links, Online Estimates and the customer notification-preferences feature are each listed as requiring account configuration. The Inbound SMS agent also needs Support or your CSM. [D]
- **Roles.** Administrators set up notifications, Chat and the portal. CSRs and dispatchers use Chat and booking checkboxes day to day. [D]
- **Industries.** Residential and commercial service, construction and roofing all use these features; differences are in "Variants by business type".

## Before you start

- **Business unit phone numbers.** The business unit phone number appears in reminder and dispatch messages, so enter it before enabling them: **Settings > Business Units > Edit > Phone > Save**. [D]
- **Texting registration** (see the first procedure). Without it, texting features are locked or blocked. [D]
- **Permissions.**
  - Notification preferences on customer records: *View customer*, *Edit customer*, *View location*, *Edit location*. [D]
  - Chat: *View customer texts* and *Allow full access to customer texts* (full access does nothing without the view permission). In accounts that have the September 2026 Messages release, these appear as *Access customer texts* and *Allow full access to customer texts*, under **Settings > Employees > Customer Communications > Chat and Messaging**. [D]
  - Customer Portal setup: *Customer Portal* plus *Access customer portal setup*. [D]
  - SMS invoice links: *Enable Invoice SMS Text Link*. [D]
- **Data hygiene.** Save cell numbers as **Mobile**, not landline (SMS payment links go only to numbers saved as Mobile, and Chat to a landline shows as undelivered). Fill in each technician's photo and bio. For live tracking, technicians need a native GPS device. [D]
- **Website.** Registration reviewers look for a web presence with a call-to-action for opting in, a privacy policy and terms (a social media page works if you have no website). [D]

## Step-by-step procedures

### How to register your business for texting and set the default SMS and MMS numbers

1. Go to **Settings > Phones** (or **Phones Pro** or **Contact Center Pro**) **> TCR Brand Management**. In accounts not yet moved to this screen, the older path is **Settings > Your Account > Register for Texting**. [D]
2. Enter legal business name and DBA, contact email and phone, company website, tax ID and privacy policy link (plus stock symbol and exchange if you are publicly traded). [D]
3. Submit. ServiceTitan sends it to The Campaign Registry (TCR). Carrier vetting takes 7 to 10 business days; the banner turns green when approved. [D]
4. Go to **Settings > Phones > Phone Numbers**. Set the **Outbound SMS** number (sends booking confirmations, reminders and surveys) and the **Outbound MMS** number (sends dispatch notifications with the technician photo). [D]
5. To buy a number, use **Add new number**: pick local (search by area code) or toll-free, set a forwarding number, set **allow incoming SMS** to yes, optionally set a campaign and lead-call flag, then copy the number into the default outbound field at the top. [V:0pkJZbG7fQc]
6. On the number's own settings, choose **Forward calls to** (or **Use default call forwarding number**) so customers who call the texting number reach someone, and tick **Allow incoming sms / mms** so replies come back. [D]
7. Check the **TCR Campaign ID** column on the Phone Numbers screen. Only 10DLC numbers with an ID are active for messaging, and carriers cap each campaign at 49 numbers. [D]

**What you should see.** A green check on each Customer Notifications screen means the default number is set; a red warning icon means it is not, with an **Edit phone number** link. [D]

**Rules and tips.**
- Use the same local number for SMS and MMS so everything comes from one number. The MMS number must be local. A toll-free number must show *Verified* before it can send; you cannot verify it yourself, ServiceTitan submits it once your brand registration is in. [D]
- Use a number that is not tied to a marketing campaign, because customers will call it back. [D]
- A toll-free number set as the MMS number will not receive photos in Chat. [D]
- SMS is billed by 160-character segment (70 if the text contains an emoji); MMS costs more but is one segment. [D]
- Marketing Registration (needed for promotional texts) is a separate form. See the marketing-pro guide. [D]

### How to turn on booking confirmations

1. Go to **Settings > Communications > Customer Notifications > Booking Confirmations**. Text opens first; click **Email** for the email version. [D]
2. Preview the default message; click **Customize** if you want to change it (see the templates procedure). [D]
3. Check **Arrival Window** (default: your business hours table), **Exclusion Settings** (business units and job types to skip), and **Booking Confirmation Checkbox Mode** (whether "send booking confirmation" is ticked by default on the call booking screen). [D]
4. Turn on the toggle (it turns green) and click **Save**. [D]

**Behavior.** The confirmation goes out once, when the appointment is first scheduled; rescheduling does not trigger another. To resend: open the job, **Scheduled Appointments > More > Send booking confirmation**. Each send is logged in the job audit trail. [D]

**Tip.** If you move jobs around a lot, a presenter suggested leaving the arrival time and job date out of the booking text and simply telling customers they are booked. [V:XSV5X2NjH-I]

**Scoring note (Titan Advisor).** In September 2026 the "automatically confirm booked appointments" item counted text confirmations sent on more than 66% of jobs booked in the last 30 days. Thresholds change; see the titan-advisor guide. [V:zUmZkiOMKrQ]

### How to turn on appointment reminders and "reply to confirm"

1. Go to **Settings > Communications > Customer Notifications > Reminder Notifications**. [D]
2. On the **Text** tab and the **Email** tab, turn on the toggle for each channel. Click **Customize** to edit wording. [D]
3. Open the **Settings** tab. Choose **24 hours before** the appointment or **a specific time the day before**. Add business unit and job type exclusions. [D]
4. If arrival windows are not enabled, use the **Arrival Window** section to choose how times are shown (default: business hours). [D]
5. Click **Save**. [D]
6. To let customers confirm by text, stay in **Reminder Notifications** and open **Automated Job Confirmations (via text)**. Turn on **Enable automated job confirmations** and **Save**. [D]
7. Go back to the **Text** tab, click **Customize**, drag **Reply to confirm** (under *Job Confirmations*) into the message, click **Preview Edits**, then **Save**. [D]

**What happens next.**
- A reply of C, Y, Confirm, Confirmed or Yes (not case-sensitive) marks the appointment confirmed, sends the customer an automatic acknowledgement, and updates the Dispatch Board, the audit trail and the appointment card. [D] Presenters describe the dispatch board bubble turning a darker blue. [V:0pkJZbG7fQc][V:XSV5X2NjH-I]
- Any other reply gets no automatic response and the appointment stays unconfirmed. You see it in Dispatch Board alerts, or in Chat if you use Chat. Confirm manually if it was meant as a yes; follow up if it was a cancel or reschedule. [D]
- If someone has already confirmed manually, the reminder omits the Reply to Confirm text, so put a period after the placeholder to keep the rest of the sentence intact. [D]

**Limits.** One reminder per appointment (a job with several appointments gets one for each). If the appointment is booked on the same day after the reminder window has passed, no reminder is sent. [D]

**Mistake to avoid.** Automated confirmations must be on and the Reply to confirm token must be in the message, or the reply does nothing. If some appointments stay light after reminders go out, have someone call and mark them confirmed. [V:XSV5X2NjH-I]

### How to turn on dispatch ("technician on the way") notifications with photo, bio and live tracking

1. Go to **Settings > Communications > Customer Notifications > Dispatch Notifications**. [D]
2. On the **Text** tab, confirm the green check for the default number, then turn on **Enable dispatch text notifications** and **Save**. On the **Email** tab, turn on **Enable dispatch email notifications** and **Save**. [D]
3. To add the bio, click **Customize**, drag the **Technician Biography** token where you want it, click **Preview Edits**, then **Save**. [D]
4. For the photo, make sure each technician profile has a picture, and that **Settings > Phones > Phone Numbers** shows a **local** number as **Outbound MMS**. [D]
5. For live tracking, set up native GPS for technician devices (the page has a **View GPS settings** link), then open the **Arrival Tracking** tab, turn on **Enable arrival tracking for text and email**, and **Save**. [D]
6. Add the **Tech Tracking URL** token through **Customize**. Without that token the dispatch message carries no tracking link. [D]
7. To avoid several texts when a crew is sent, open the **Settings** tab and tick **Limit dispatch notifications when multiple techs are dispatched** (applies to text and email). [D]

**What the customer sees.** The message goes out when the technician is dispatched in the mobile app. If the service address is verified, the tracking page shows distance, estimated arrival time and a map; if not, only the technician name and destination address. The customer sees a technician rating only if the technician has 4 stars or more. [D]

**Limiting behavior.** With the limit on, the customer gets one dispatch notification when the first technician goes out; others dispatched while someone is already on site do not trigger another. If everyone stops work and another technician is dispatched later that day, a new notification goes out. [D]

**Gotchas.**
- Live tracking works only with native GPS devices (phones and tablets), not third-party trackers; dispatch texts still send for those technicians but without a Track Now link. [D]
- Some customers will nitpick the map ("why is my technician at a gas station?"), so consider your customer base before turning tracking on. [V:XSV5X2NjH-I]
- If the technician photo is missing from the text, the usual fix is changing the Outbound MMS number to a local one. [D]
- If a job is set to auto-arrive technicians at the site, the tracking screen reflects the auto arrival. [D]

### How to turn on arrival notifications

1. Go to **Settings > Communications > Customer Notifications > Arrival Notifications**. [D]
2. On the **Text** tab, confirm the default SMS number shows a green check, optionally **Customize**, then turn on **Enable arrival text notifications** and **Save**. [D]
3. On the **Email** tab, turn on **Enable arrival email notifications** and **Save**. [D]
4. On the **Settings** tab, choose **Limit arrival notifications when multiple techs arrive** (one message when a crew arrives together) or **Send arrival notification for every tech arrival**, and exclude business units or job types. **Save**. [D]

The message fires when the technician taps **Arrive** in the mobile app. A presenter called it useful when the customer is not home. [D][V:XSV5X2NjH-I] See the unverified item about conflicting wording in the Overview article.

### How to edit message wording, tokens and arrival windows

1. Go to **Settings > Communications > Customer Notifications**, click the row for the notification, then the **Text** or **Email** tab. [D]
2. Make sure **Enable** is on and click **Customize**. [D]
3. Drag items from **Personalized tokens** into the **Body** (for example **Service Location Address** for customers with several properties). Hover a token and click **Delete** to remove it. [D]
4. Email only: **Edit Html** lets you change the template directly. [D]
5. Click **Preview Edits**, then **Save**. **Reset To Default** returns the original. [D]
6. To change arrival wording, go to the **Settings** tab of **Booking Confirmations** or **Reminder Notifications** and choose **Business Hours** (default time slots), **Job start time + Job Type Duration**, or no arrival window (then delete the window tokens from the message). [D]

**Rules.**
- The arrival window option applies to both booking confirmations and reminders; you cannot set them differently. [D]
- If arrival windows are already configured at **Settings > Operations > Job Booking** and **Arrival Windows**, the notification-level options are hidden and overridden. [D]
- To show only a start time, choose Job start time + Job Type Duration and keep only the **Arrival Window Start Time** token. [D]
- Emails send from your company address only if your email domain is approved; otherwise they go from a standard no-reply address. [D]
- A booking-confirmation text can include a clickable link; the help center has a dedicated article (title only; not read). [D, title only]

**Wording tips.** If you plan to use Chat, say in each text that it comes from the office (not the technician), invite replies, and set expectations on response time and after-hours handling; consider adding the Chat CSR's signature. [D] Ask customers in the reminder to "text back to confirm", which shows up on the Dispatch Board. [D]

### How to control who gets messages (exclusions, per job, per customer)

**By business unit or job type**
1. **Settings > Communications > Customer Notifications**, open the notification type, then the **Settings** tab. [D]
2. In **Exclude Business Unit** and **Exclude Job Type**, pick what to skip, then **Save**. To undo, remove the entries and save. [D]
3. Effect: restrictions apply across ServiceTitan. If you exclude booking confirmations for a business unit, CSRs cannot even tick the booking confirmation box for jobs in it. A job type exclusion applies in every business unit. [D]
4. Typical exclusions from presenters: recalls, warranty, follow-up and placeholder job types, so a "not fun" visit does not drag down survey ratings. [V:XSV5X2NjH-I]

**For one job (or project)**
1. Click **Search**, choose **Job**, open the job. [D]
2. Switch the **Job Notifications** toggle off (or on). It is on by default. [D]

**For one customer**
1. On the customer or location record, a bell icon beside each phone and email shows status: green is on, red is off. Click the bell, choose which numbers and addresses should receive notifications, **Save**. [D]
2. When creating a customer, untick **Job Notifications** for any contact method they do not want. [D]
3. Confirm delivery preferences at every booking. Texts go to every number enabled for job notifications, even one saved as a landline. [D]
4. A presenter notes the booking-screen customer pop-up also shows which contacts have notifications enabled (bell icons) with one-click chat for cell numbers (2023). [V:pR6pTLAoz1E]

**Do Not Mail customers.** Their job notifications are grayed out and disabled for every phone and email, and for all their locations. [D] Even with notifications off, you can still send manual messages. [D]

### How to handle consent, opt-outs and STOP

1. **Transactional texts** (booking confirmations, reminders, dispatch, surveys, and Marketing Pro follow-ups for unsold estimates, recurring services and missed calls): written consent is not required; consent can be implied or verbal. Record it on the customer record: **Edit** next to *Contact Methods* > **Notifications** for the number > **Job Notifications** and **Marketing updates** on > **Save**. [D]
2. **Marketing texts** (any promotion): written consent through ServiceTitan's double opt-in, and Marketing Registration approved first. Three ways to start it: opt-in request from the customer record (customer replies **Yes**), an opt-in link or **Opt-in Link** merge tag in emails or on your website, or the prebuilt opt-in form on your website. Marketing campaigns send only to opted-in numbers, and "Reply STOP to opt out" is appended automatically. [D] Full setup is in the marketing-pro guide.
3. **If a customer texts STOP** (or END, CANCEL, UNSUBSCRIBE, QUIT, ARRET): that number stops receiving your notifications until they text **START**. Restart words in Marketing Pro threads include **Restart** and **Enroll**. [D]
4. **In Chat**, the subscribe words are unstop, start, restart, subscribe, enroll; the unsubscribe words are stop, end, cancel, unsubscribe, quit (not case-sensitive). [D]
5. A STOP on a marketing text blocks marketing only; the customer still gets transactional job texts. A STOP to Chat or job notifications was described as a global opt-out. [D][V:Sl5zMkT_NH0]
6. Do not mass-text opt-in requests; ask the customer first (a presenter's scripts: ask permission, or tell them to expect a text and reply YES or STOP). [V:Sl5zMkT_NH0]
7. After a customer replies Yes, they may get an automatic confirmation from the carrier or The Campaign Registry. That message cannot be changed or switched off. [D]

**Legal note.** A product manager in a 2024 workshop said texting promotions without written consent can bring FCC fines of $500 to $1,500 per message and lawsuits; treat that as a warning, not legal advice. [V:Sl5zMkT_NH0]

### How to set up Chat (two-way texting), permissions, autoresponder and alerts

1. Ask your success or implementation manager (or Technical Support) to enable the Chat configuration, and have an administrator ready to manage settings. [D]
2. Go to **Settings > Communications > Chat**, read the terms and click **Accept**. [D]
3. Confirm the default SMS and MMS numbers show green checks (set them at **Settings > Phones > Phone Numbers** if not). Any number with **Allow incoming sms** ticked can receive customer texts. [D]
4. Under *Setup Chat permissions for employees*, click **Edit employees**, then **Edit** next to each person and tick **View customer texts** and **Allow full access to customer texts** (or the renamed versions in the Messages release). Add at least one CSR. [D]
5. Turn on the **Chat** switch on the Chat settings page and save. [D]
6. Test by texting from a number that is not saved as an employee or technician number; texts from employees and technicians go to the Dispatch Board alert panel, not Chat. [D]
7. Autoresponder: **Settings > Communications > Chat > Autoresponder**, turn it on, write the message, and set a schedule. For example overnight Monday to Saturday: From 7:00PM To 12:00AM, then **Add Hours** From 12:00AM To 7:00AM. Use **Add another schedule** for different days and **All Day** for a closed day. [D]
8. Chat alerts: **Settings > Integrations > Alerts > Add**, **Type: Chat**, choose **Email** and/or **Sms**, pick recipients, and **Frequency**: **All Messages** or **Autoresponder Hours Messages**. **Save**. [D]
9. Browser pop-ups: in the chat section click the small settings icon, turn on browser notifications, and click **Allow** when the browser asks. It is per user and per browser, so repeat on each computer. [V:Worxq4ZDfgQ] (2022; screens not checked)

**Autoresponder rules.** One automatic reply per customer every 24 hours; the reply comes from the number the customer texted; only one autoresponder message can be active at a time, so swap in a holiday message and revert afterward. Autoresponder messages are labeled in Chat. [D]

**Photos.** Customers can send images and videos only to the designated local MMS number; regular Chat numbers cannot receive them, and you cannot send images or videos to customers from any number. Download what you receive and upload it to the job for the technician. [D]

**Other limits.** Chat messages are limited to 160 characters. Attachments cannot be added in Chat; email them instead. You can text only numbers linked to a customer record. Photos cannot be deleted from threads (contact Technical Support). [D]

### How to answer and use chats day to day

1. Click **Calls**, then **Chat**. The **Open** and **Closed** tabs list threads; unread ones are at the top, bolded with a blue bar, and a red counter badge shows on the Calls tab. [D]
2. To start a conversation, click the blue **chat** icon next to any phone number (customer, location or job pages). It attaches to the next job. [D]
3. Book, reschedule or cancel from the thread: open the chat, pick the job if it is not the first one shown, and use the normal booking screens. A thread shows up to five potentially relevant jobs. [D]
4. To close a thread: three dots > **Close thread** > confirm. Closing moves it to Closed for everyone; replying keeps it from sitting at the top of the queue. Use **Mark as unread** to keep one flagged. [D]
5. Spam: click **More** and mark the message as spam. [D]
6. If the name shows *Unknown*, the number is not on any record; attach it to a customer or create one, otherwise the chat is not recorded. [D]

**Rules of the road.** All employees see the same Chat screen and can see who is typing. Keep it professional (name, tone, spelling, no slang), do not use Chat for mass marketing or for office-to-technician talk, and expect customers to expect a fast reply: the help center says to aim for close to 100% response and, if possible, to dedicate a trained CSR. [D]

**Automated notifications in Chat.** Automated texts appear in a customer's chat log only if a manual conversation thread already exists, though they remain searchable and on the related job. [D]

### How to turn on job completion surveys and control review requests

1. **Settings > Communications > Customer Notifications > Job Completion Surveys**, enable text and/or email, customize, **Save**. Surveys are sent once, when the job is completed. [D]
2. Survey scale is 1 to 5 or 0 to 10 (NPS). The rating feeds the technician's customer satisfaction rating, and it is a simple option if Marketing Pro reputation management is not on. [V:XSV5X2NjH-I]
3. For review requests with Google and Facebook links, use Marketing Pro Reputation (**Marketing > Review Generation**). Setup is in the marketing-pro guide. [D]
4. **To stop requests for specific customers**, use one of three methods. [D]
   - **Exclusion tag.** Create a tag at **Settings > Operations > Tag Types**. In **Marketing > Review Generation** edit or create a survey using **Advanced Setup**; on the **Segment** step select the tag and click **Exclude**. CSRs (or a one-field form) tag the job before it completes.
   - **Manual request.** Set the survey **Trigger** to **Manual Request**; CSRs and technicians click **Request Review** on the job record.
   - **Job Notifications off.** Deselect **Job Notifications** on the contact methods (customer or location record, whichever the survey sends to). This stops all job notifications, so use it briefly if you only want to skip the review request.

### How to set up the New Customer Portal

1. Make sure your account is configured (ask your success or implementation manager) and that you hold *Customer Portal* and *Access customer portal setup*. With *Customer Portal* only, you get read-only access to General Details, Permissions and Feature Control, but can still edit User Management. [D]
2. Go to **Settings > Communications > Customer Portal**, click **Enable** and accept the terms. If the Customer Portal tab is missing, contact your success or implementation manager. [D]
3. **General Details:** choose a host name (your portal address becomes your host name followed by .myservicetitan.com), company name, logo, contact email and contact phone, then **Save**. For online estimate and payment links, name, logo and contact details come from the business unit when filled in. [D]
4. **Permissions:** by default anyone whose email is on a customer or location record can self-register. To restrict this, click **Require invite to sign up for portal** and **Save**. [D]
5. **Feature Control:** decide what appears. Items include direct links (the **Access our customer portal here** button on online payment and estimate links), jobs and appointments (appointment scheduler, time display including **Show date only**, statuses shown), invoices (including **Display $0 invoices**), proposals and estimates, service agreements, memberships, equipment, and business unit filters. Click **Save** after changes. [D]
6. **Related Settings:** use the links to **Go to Online Payments Page**, **Go to Email Settings Page**, **Go to Online Estimates**, and **Go to Estimate Deposit**. [D]
7. **Online Payments** (at **Settings > Invoicing > Online Payments**): choose payment methods (applies to links and portal), whether customers can save cards or bank accounts (portal only), and business unit filters, for example to keep large transactions off credit cards. [D]
8. Add the **{CustomerPortalLink}** placeholder to invoice, estimate and statement email templates (**Settings > Invoicing > Email**) so customers are prompted to sign up. [D]

**What customers can do.** **My Tasks** (balances, upcoming appointments, proposals to sign), **Invoices** (pay in full or partially; one invoice for a partial, several for a full payment in the older portal), **Proposals** (review, **Sign & Accept**, pay deposit now or later), **Jobs**, **Equipment**, **Service Agreements** and **Memberships**, and self-scheduling through Scheduling Pro or Web Scheduler 2.0 if enabled. [D]

**What shows and when.**
- An estimate appears in the portal only after it has been emailed (the **Draft** checkbox clears when emailed; you can untick it manually). If an expiring link lapses, the open estimate drops out of the portal; accepted estimates stay. Once emailed, every user with billing access to that customer can see it. [D]
- Invoices appear on job completion by default and can be filtered by export or review status. Only users with billing access can see and pay them. [D]
- To share job photos or completed forms, open the job, **History > Files**, click **Mark item as customer-facing**, select the items and **Accept**. Items stay internal until marked, and only completed forms qualify. [D]
- Cards and bank accounts saved by the office or by the customer sync both ways. [D]

**Requirements and cost.** Credit cards through the portal need ServiceTitan Payments. [D] Whether the portal carries an extra fee is not stated in the sources. In Spring 2025 it was an early-access waitlist item. [V:9cmCAZm_5wg]

### How to invite customers and control what each can see

1. **Bulk invite.** Create a file of email addresses (no special format), then **Settings > Communications > Customer Portal > User Management > Bulk invite users > Upload File > Upload List > Invite**. Only emails tied to a customer or location record are invited; others are skipped. To re-send to people still in *Invited* status, tick **Include emails in the list that are in Invited status**. [D]
2. **One person.** Open the customer or location record, find the *Customer Portal* table, set the access dropdown, and click **Invite** by the email address. [D]
3. **Access levels:** **Billing Access** (everything), **Non-Billing Access** (no invoices, estimates or service agreements) or **No Access**. As of the July 2026 release you can also set access per location, with **Inherit from customer** as the default, and ServiceTitan asks whether to apply a customer-level change to all its locations. The old **Billing** column is now called **Access Level**. [D]
4. **Registration.** The customer clicks **Register** in the email and creates a password, or uses **Continue with Google** (Microsoft also works for sign-in). Password resets start from **Can't sign in?**. [D]
5. **Manage users.** **User Management** shows status (*Invited*, *Expired*, *Active*), last login (a browser can keep users signed in up to 7 days), filters and bulk **Resend Invite**, **Send Password Reset** and **Remove User**. [D]
6. If an invite email never arrives, check **Contact Methods** on the customer record, correct or replace the address, save and resend. [D]
7. **Promote the portal.** Put the link in notification and invoice templates, on your website, and ask customers about it on the phone. [D]

### How to send estimate, invoice and payment links

**Online estimate link**
1. **Settings > Invoicing > Email**, open the **Estimate** tab. [D]
2. Pick the default expiration for the link (30 days by default for new customers), set resend dates for unaccepted estimates (resends continue until accepted or dismissed), and place **{OnlineEstimateLink}** in the body. **Save**. [D]
3. Send the estimate by email from the office or from ServiceTitan Mobile. The customer opens the link, can **Accept Now**, reviews terms and signs (touchscreen on mobile, typed signature on a computer). You get an email confirmation, and sent, sold and signed events show in the job audit trail. [D]
4. Resend logs: job **History > Email**, or **View Opportunity** and the history on the Opportunity Follow-Up screen. [D]
5. Optional alerts: set up the **Customer Viewed Online Estimate** and **Customer Signed Online Estimate** alerts (email or text) under alerts. [D]
6. The sold-by credit goes to whoever created the estimate, not whoever emailed it. [D]

**Text-message estimates.** You cannot send an estimate by SMS from the estimate; email only. You can send unsold estimates by SMS only through Marketing Pro campaigns. [D]

**Payment links by email.** **Settings > Invoicing > Online Payments**, turn on payment options, and put the payment link token in the invoice and statement email templates. Needs ServiceTitan Payments. See invoicing-payments-financing. [D][V:TZMMwTyLou4]

**Payment links by SMS**
1. **Settings > Invoicing > Online Payments > Enable Payment Options**, turn on SMS invoice links. For office use tick **Enable sending invoice links in desktop via ServiceTitan Office**; for technicians tick **Enable sending email invoice links in Mobile** and then **Also enable sending SMS invoice links via Mobile**. **Save**. [D]
2. Office: open the invoice, click **SMS Invoice**, pick or add a number (**Save to Customer Record** if wanted), **Send**. Mobile: **Invoice > Actions > Text Invoice**, choose a number, **Send**. [D]
3. Limits: the text preview cannot be edited; not available for membership or statement payments; the number must be saved as Mobile; needs a default number and texting registration. [D]

### How to text technicians from the dispatch board

1. Set a default outbound SMS number and add mobile numbers to technician profiles (**Settings > People > Technicians > edit**, per a 2024 walkthrough). [V:30LQzl2HWKQ]
2. On the dispatch board hover a technician, click their picture, and send the message. The thread appears in a panel for anyone with dispatch access, replies included. [V:30LQzl2HWKQ]
3. If the technician is dispatched, tick the box to attach the message to their current job (for example a changed gate code). [V:30LQzl2HWKQ]

Keep customer texts in Chat and technician texts on the board; the help center says not to use Chat for office-to-technician communication. [D] Technicians can also chat with the customer from the job if the office grants a permission, but cannot start a thread; the office must have reached out or a dispatch notification must have started one. [V:5r3-M68CNpo] (2022)

## Best practices and benchmarks

- **Turn on all five notifications.** The presenters call it "one of the easiest features to set up and very low lift". Start with booking confirmation and reminder. [V:XSV5X2NjH-I]
- **Test send times.** A shop owner used 8:00 AM for reminders and suggested testing noon or other times. [V:XSV5X2NjH-I]
- **Reply C to confirm.** Use it, and have someone call the appointments that stay unconfirmed. [V:XSV5X2NjH-I]
- **Fill in every technician's photo and bio.** It builds trust with customers (often alone at home) and supports reviews. [V:XSV5X2NjH-I] The 2016 to 2017 messaging said the same: it eases the worry of welcoming a stranger. [V:tLiBARaHW54]
- **Ask each customer how they want to be notified** at booking, and confirm mobile versus landline. [D][V:tFBUCTjvsp4]
- **Pre-announce texts** in CSR and technician scripts ("you'll get a text; please review") (2022). [V:YYLWdnn9oCw]
- **Designate a Chat CSR and aim for near-100% response.** [D] Titan Advisor's former scoring bar was more than 75% of threads closed or answered by the office over 7 days and average response under 2 minutes (a scoring threshold, not an industry benchmark; points for Chat ended January 2026). [V:dkswX1o2AVs][V:TZMMwTyLou4] An attendee in 2022 ran a digital team targeting chat replies within 30 seconds. [V:7b4DKxHT-R8]
- **Answer missed calls with a text.** A ServiceTitan industry advisor (2026) said the first business to text back wins, that only 48% of contractors respond to a lead within 15 minutes, and that the target is seconds; the unsourced figure is vendor marketing. An SMS virtual agent can do this. [V:fEYl4_b31Ms][V:5i2IOXtq2io] An HVAC shop reported its virtual agent also handles inbound texts and web chat, with about a 78% booking rate on voice calls it completes and about 40% of 121 web chats booked in a week (one shop, self-reported, 2026). [V:Z5DMQFH8PVs] Offering both voice and text matches customer preference. [V:6qvApXUqnqM] See ai-atlas-agents.
- **Let the SMS agent catch replies to automated texts.** As of August 2026 the Inbound SMS agent responds to replies to reminders, review requests and marketing texts unless a CSR is mid-conversation. Ask Support or your CSM to enable Inbound SMS and check **Re-engagement Delay** on the Voice Agent Settings screen. [D]
- **Follow up unsold estimates by text and email automatically, then call when they open it.** One shop reported reps call when the system shows the estimate was viewed (2026). [V:3gxffeWxIvQ] A home-services marketer said 20 to 25% of follow-up sales closed through the accept button on the online estimate link sent after the visit (one company, 2026). [V:OqSXADwDxao]
- **Recurring service text reminders** (2022): one text 30 days out, a second 10 days later, with an online booking link and a lunch-hour send time; they cut outbound calling. [V:m87c2dUQMP8] Use a URL shortener for booking links because SMS length is limited. [V:7b4DKxHT-R8]
- **Review-request settings from ServiceTitan's 2022 analysis:** SMS got about 3x email's click rate; direct review links about 1.6x; no logo about 1.4x; a resend after about two days lifted results about 4.3x; keep it 100 to 200 characters with the technician's name. Data are from 2022 and ServiceTitan's own tenants. [V:YYLWdnn9oCw]
- **Promote the portal** in every invoice and notification email and on calls. [D]

## Troubleshooting and gotchas

- **Booking confirmation shows SMS status "error" in the audit trail.** Resubmit the booking, confirm notifications are still on, and confirm registration (**Settings > Your Account > Register for texting**, or the newer TCR screen), then contact Support. [D]
- **Customers get no cancellation text.** There is no customer notification for canceled jobs. [D]
- **A customer says they got only one reminder.** That is by design; there is no multi-reminder series. [D]
- **Times in texts look wrong.** A dedicated help article exists for incorrect times on booking and reminder notifications (title only; not read). [D, title only]
- **Texts not delivering.** Articles exist for "Can't receive outbound text messages" and "How to Resolve Text Messages Not Being Delivered" (titles only). Common causes in the read articles: registration not approved, toll-free number not *Verified*, campaign at its 49-number limit, or the number saved as a landline. [D]
- **Replies to notifications go to the Dispatch Board instead of Chat.** If Chat is not enabled, customer texts land in the Dispatch Board message list. Chat must be on, and the number must have **Allow incoming sms / mms**. [D]
- **Photos from customers do not arrive.** They must go to the local MMS number. A toll-free MMS number does not receive photos. [D]
- **Customer portal sign-up fails.** The customer's email must be on a customer or location record. [D]
- **Portal shows nothing for a customer.** Check billing access, the status filters in Feature Control, and whether tabs are disabled. [D]
- **Estimate not visible in portal.** It has not been emailed yet or is still marked **Draft**. [D]
- **Customer got two surveys, or review request sent despite notifications off.** Help articles exist for both (titles only). [D, title only]
- **Verified tracking links without a map.** Verify the service location address. [D]

## Changed over time

- **2016 to 2017:** Customer Communications introduced: appointment reminders, technician photo and bio, and an Uber-style tracking link, with the advice to "ask customers how they want to be notified". [V:6WGj9r9iwP0][V:tLiBARaHW54][V:RhsnBxjf5c4][V:NsUo4F3zIC8] The 2017 how-to said to enable the feature in account settings; today the settings live under **Communications > Customer Notifications**.
- **2020:** Chat alerts (including after-hours only) and a permission letting technicians view chats on mobile. [V:jEUfErW5sww]
- **2021:** A2P 10DLC registration. At that time about $4 to register, $10 a month and fractions of a cent per message; the screen was called Brand Registration and then **Register For Texting**. [V:sH05ZEoKTvQ] The current FAQ still cites $20 to $50 a month on average, about $5 per 1,000 texts and a $10 monthly fee to TCR; treat all as subject to change. [D]
- **2022:** Automatic SMS reminders for recurring service events for Essential and higher; chat-to-text website widget; technician texting; browser notifications in Chat. [V:m87c2dUQMP8][V:ZtLvOIDxtFU][V:Worxq4ZDfgQ][V:5r3-M68CNpo] The 2022 Marketing Pro SMS recurring campaign could not exclude commercial customers. [V:G0LV9ySiFqo]
- **2023:** New customer and location page (bell icons in the booking pop-up); the legacy page was retired. [V:pR6pTLAoz1E]
- **2024:** Dispatch board texting walkthrough (August); Marketing Pro SMS with transactional versus marketing consent and double opt-in (workshop). [V:30LQzl2HWKQ][V:Sl5zMkT_NH0]
- **2025:** Titan Advisor tune-ups for chat, reminders and five notifications, including the **arrival** notification described as new. Spring 2025: New Customer Portal in early access. [V:dkswX1o2AVs][V:0pkJZbG7fQc][V:XSV5X2NjH-I][V:9cmCAZm_5wg]
- **January 2026:** Titan Advisor stopped awarding points for Chat, and reminders went from two setup items to one. [V:dkswX1o2AVs][V:0pkJZbG7fQc]
- **2026 (Release Hub):** TCR Brand Management replaces the single "Register for Texting" screen (July); portal location-level access and granular portal settings permissions (July); Inbound SMS agent replies to automated texts (August); Messages combines customer texts and team chat into one list with new permission names (September). [D]
- **Legacy versus new portal.** The older portal had **Request an invitation**, a **Web Appointment Scheduler** module and Memberships/Contracts tab; its users and passwords migrate by default to the New Customer Portal. [D]

## Variants by business type

- **Commercial service:** the older portal shows Contracts instead of Memberships; new location-level billing access fits national accounts and multi-site customers. A help article on muting notifications for commercial jobs exists (title only). [D]
- **Residential service and replacement:** the Inbound SMS agent enhancement is listed for this type; Marketing Pro SMS opt-in material is aimed at residential and commercial service. [D]
- **Roofing and exteriors:** Messages (unified texts and team chat) is generally available; Contact Center Pro and Max accounts can ask their CSM about the preview. SMS is off by default until an administrator requests it. A roofing-specific article covers custom email templates (title only). [D]
- **Construction:** same notification and portal features; the Release Hub examples describe project-site access in the portal and per-project texting campaigns. [D]

## Related guides

- marketing-pro (SMS marketing registration and opt-in, review requests, follow-up campaigns)
- invoicing-payments-financing (payment links, Online Payments, deposits)
- estimates-proposals (online estimates, deposits)
- booking-scheduling (booking confirmations on the call booking screen, Web Scheduler)
- dispatch (dispatch board alerts, tracking)
- field-mobile-app (Arrive, two-way chat, text invoice)
- contact-center-csr and ai-atlas-agents (virtual agents, missed-call text-back)
- memberships-agreements (portal memberships, recurring service reminders)
- titan-advisor (scoring for reminders, chat and confirmations)
- setup-admin (permissions, business units, phone numbers)

## Official docs

Read for this guide:
- Overview: Customer notifications - https://help.servicetitan.com/docs/overview-customer-notifications
- Customer Notifications Home - https://help.servicetitan.com/docs/customer-notifications
- Enable booking confirmations - https://help.servicetitan.com/docs/enable-booking-confirmations
- Enable reminder notifications for customers - https://help.servicetitan.com/docs/enable-reminder-notifications-for-customers
- Set up and use Automated Job Confirmations - https://help.servicetitan.com/docs/set-up-use-auto-job-confirmations
- Enable text and email dispatch notifications - https://help.servicetitan.com/docs/enable-text-and-email-dispatch-notifications
- Enable text and email arrival notifications - https://help.servicetitan.com/docs/enable-text-and-email-arrival-notifications
- Can I include a technician's biography and photo in dispatch notifications? - https://help.servicetitan.com/docs/can-i-include-a-technicians-biography-and-photo
- Customize notification message templates - https://help.servicetitan.com/docs/customize-notification-message-templates
- Set up arrival windows for customer notifications and confirmations - https://help.servicetitan.com/docs/set-up-arrival-windows-for-customer-notifications-and-confirmations
- Restrict customer notifications by business unit or job type - https://help.servicetitan.com/docs/restrict-customer-notifications-by-business-unit-or-job-type
- Turn notifications on or off for any job - https://help.servicetitan.com/docs/turn-notifications-on-or-off-for-any-job
- Set notification preferences for customers - https://help.servicetitan.com/docs/set-notification-preferences-for-customers
- Set up outbound (default) numbers for text notifications (SMS and MMS) - https://help.servicetitan.com/docs/set-up-outbound-default-numbers-for-text-notifications-sms-and-mms
- Business registration for messaging - FAQ - https://help.servicetitan.com/docs/business-registration-for-messaging-faq
- Streamline TCR Brand Management to keep your texting compliant (Release Hub) - https://help.servicetitan.com/release-hub/docs/streamline-tcr-brand-management-to-keep-your-texting-compliant
- Booking Confirmation Notifications Not Going Through - https://help.servicetitan.com/docs/booking-confirmation-notifications-not-going-through
- Manage booking notifications (Scheduling Pro staff emails, not customer messages) - https://help.servicetitan.com/docs/manage-booking-notifications
- Set up and enable Chat - https://help.servicetitan.com/docs/set-up-and-enable-chat
- Use Chat - https://help.servicetitan.com/docs/use-chat
- Set up chat autoresponder - https://help.servicetitan.com/docs/set-up-chat-autoresponder
- Create Chat alerts - https://help.servicetitan.com/docs/create-chat-alerts-1
- Manage texts and team chat in one Messages list, with new access controls (Release Hub) - https://help.servicetitan.com/release-hub/docs/manage-texts-and-team-chat-in-one-messages-list-with-new-access-controls
- SMS agent responds to replies after reminders and automated texts (Release Hub) - https://help.servicetitan.com/release-hub/docs/sms-agent-responds-to-replies-after-reminders-and-automated-texts
- Learn SMS opt-in and opt-out workflows for Marketing Pro - https://help.servicetitan.com/docs/learn-sms-opt-in-and-opt-out-workflows-for-marketing-pro
- Stop customer from receiving Reputation Management review request survey: recommended workflow - https://help.servicetitan.com/docs/how-to-stop-a-customer-from-receiving-review-requests
- Set up and customize the New Customer Portal - https://help.servicetitan.com/docs/set-up-and-customize-the-new-customer-portal
- Invite your customers to the New Customer Portal - https://help.servicetitan.com/docs/invite-your-customers-to-the-new-customer-portal
- The New Customer Portal end user experience - https://help.servicetitan.com/docs/the-new-customer-portal-end-user-experience
- Customer Portal overview (older portal) - https://help.servicetitan.com/docs/customer-portal-overview
- Control portal access by location to protect sensitive billing information (Release Hub) - https://help.servicetitan.com/release-hub/docs/control-portal-access-by-location-to-protect-sensitive-billing-information
- Control Customer Portal settings access with granular permissions (Release Hub, introduction only) - https://help.servicetitan.com/release-hub/docs/control-customer-portal-settings-access-with-granular-permissions
- Use Online Estimates - https://help.servicetitan.com/docs/use-online-estimates
- Can estimates be sent through text message? - https://help.servicetitan.com/docs/can-estimates-be-sent-through-text-message
- Use SMS invoice payment links - https://help.servicetitan.com/docs/use-sms-invoice-payment-links

Titles worth opening next (not read for this guide): Limit the number of dispatch notifications; Mute notifications for commercial jobs; Customers are receiving incorrect times on their job booking and reminder notifications; What is causing the booking confirmation checkbox to remain grayed out on the call booking screen?; How to Resolve Text Messages Not Being Delivered; Can't receive outbound text messages; Texting compliance update: Spam screening for Chat alerts; Chat to Text integration; Manage technician two-way chat in ServiceTitan and ServiceTitan Mobile; Set up business units for customer notifications; Train CSRs and Dispatchers on customer notification workflows; Enable job completion surveys (text and/or email); Create Missed Calls Campaigns using SMS; Submit Marketing Registration; Generate opt-in requests for marketing text messages; Guide to Online Payments; Online payment link missing or not working on an invoice; Set up Online Estimates View Preferences; Use saved payments in Customer Portal; Capture more bookings from inbound texts with Virtual Agent Inbound SMS; Recover more bookings with the Abandoned Lead SMS Recovery Automation.

## Sources

- Worxq4ZDfgQ | 2022-06-29 | Never miss a customer chat with browser notifications
- 0pkJZbG7fQc | 2025-10-20 | Reduce no-shows with automated reminders (TAD Tune-Up)
- XSV5X2NjH-I | 2025-10-27 | Transform customer communications with job notifications (TAD Tune-Up)
- dkswX1o2AVs | 2025-08-28 | Improve customer satisfaction with ServiceTitan Chat (TAD Tune-Up)
- m87c2dUQMP8 | 2022-03-17 | Automatic recurring service reminder texts
- Sl5zMkT_NH0 | 2025-02-05 | SMS marketing like a pro (Marketing Pro workshop)
- zUmZkiOMKrQ | 2026-09-22 | Automate appointment confirmations and reduce no-shows (TAD Tune-Up)
- 7b4DKxHT-R8 | 2022-11-17 | Marketing Pro workshop: direct mail questions (SMS reminder notes)
- NsUo4F3zIC8 | 2017-01-11 | An amazing customer experience with Customer Communications
- G0LV9ySiFqo | 2022-11-04 | Marketing Pro workshop: email and SMS questions
- RhsnBxjf5c4 | 2017-12-21 | 12 Days of Features: Customer Communications
- tFBUCTjvsp4 | 2017-03-16 | Customer Communications: create an amazing customer experience
- TZMMwTyLou4 | 2025-09-25 | 7 quick Titan Advisor wins (reminders, chat, payment links)
- 9cmCAZm_5wg | 2025-05-31 | Reduce overhead with the New Customer Portal (Spring Release 2025)
- Z5DMQFH8PVs | 2026-11-12 | ServiceTitan Max: scaling with AI virtual agents (podcast)
- tLiBARaHW54 | 2017-01-11 | Why ServiceTitan Customer Communications?
- sH05ZEoKTvQ | 2021-09-01 | SMS is changing: what A2P 10DLC means
- fEYl4_b31Ms | 2026-07-31 | How to improve speed to lead for home service calls
- YYLWdnn9oCw | 2022-11-06 | Marketing Pro Reputation workshop
- jEUfErW5sww | 2020-05-21 | ST-43 release notes overview (chat alerts)
- pR6pTLAoz1E | 2023-12-07 | The old customer and location page is leaving
- 30LQzl2HWKQ | 2024-08-29 | Dispatch board messaging (TAD Tune-Up)
- 5r3-M68CNpo | 2022-06-08 | Field features: ST-60 mobile features (two-way chat, alerts)
- 3gxffeWxIvQ | 2026-03-27 | The follow-up mistake costing you jobs
- 5i2IOXtq2io | 2026-09-09 | Why 15 minutes is too slow to win a lead
- WqVvE9t5RsQ | 2026-11-12 | AI virtual agents take 100 calls at once
- OqSXADwDxao | 2026-07-22 | What ServiceTitan does that other estimate tools cannot
- 6qvApXUqnqM | 2026-06-19 | Never miss a call again: how AI books jobs
- 6WGj9r9iwP0 | 2017-03-17 | Webinar: how to become your customers' next favorite company (recorded 2016)
- ZtLvOIDxtFU | 2021-11-12 | 12 game-changing new features, roadmap recap

## Unverified or conflicting items

1. **Arrival notifications: the Overview article conflicts with the setup article.** The Overview FAQ (updated October 2026) says there is no option for a technician-arrival notification, while the arrival setup article, the Customer Notifications Home page and the October 2025 video describe an **Arrival Notifications** type. This guide follows the setup article; check **Settings > Communications > Customer Notifications** for an Arrival Notifications row in your account. The Overview also lists only four sections.
2. **STOP in Chat.** The Use Chat article says a customer who texts an unsubscribe keyword can no longer be messaged; the notification-preferences article says an opt-out keyword texted into Chat does not automatically opt the number out and staff should end the communication. Treat any STOP as binding and stop texting that number.
3. **Chat permission names.** Three variants appear: *View customer texts* / *Allow full access to customer texts* (Set up and enable Chat), *View customer chats* (Use Chat), and a September 2026 Release Hub rename to *Access customer texts* / *Allow full access to customer texts* with new *View Message Center* and email permissions under **Settings > Employees > Customer Communications > Chat and Messaging**. The 2025 video placed them at **Settings > People > Employees > Permissions > Chat and Messaging**. Check the label in your account.
4. **Messages (unified SMS and team chat) availability.** The Release Hub says it is generally available for roofing and exteriors, preview for Contact Center Pro and Max, and SMS is off by default. I could not confirm whether other accounts see Calls > Chat or Messages; this guide describes Calls > Chat for everyone else.
5. **Portal cost, plan and rollout.** Sources say account configuration is required and the portal is self-service after that. Whether it has an additional fee and what it requires beyond ServiceTitan Payments for cards is not stated; the Spring 2025 video called it early access. Details like invoice payment behavior (single versus multi-invoice partial payments) come from the older portal overview and the newer article does not repeat them.
6. **Email domain self-service.** The Overview article marks Settings > Communications > Email Domains as "Coming ST-80". I could not confirm it is live in every account; Support can do the DNS steps otherwise.
7. **"Text and email can't be enabled at the same time."** The dispatch article says this and also says to repeat the steps for both; the reminder and booking articles show separate toggles for each. I read it as separate toggles per channel.
8. **Automated Job Confirmations prerequisite.** The article says you are prompted to set a toll-free default SMS number if it is missing, while the outbound-number article allows local or toll-free for SMS. Unclear which applies.
9. **Dispatch board color for confirmed appointments.** "Darker blue" comes from three video presenters; the article only says the board shows the appointment as confirmed.
10. **Fee figures.** The $20 to $50 monthly estimate, $5 per 1,000 texts, $10 TCR fee and the 2021 numbers are all dated pricing language and may be out of date. Marketing SMS allotments (7,500 included, about $0.018 after) came from one 2024 workshop and are not in the articles; see marketing-pro.
11. **Registration timing.** Brand registration: 7 to 10 business days (FAQ). Marketing Registration: up to about 14 business days in a 2024 workshop versus about two weeks in the marketing-pro guide's article reading. They are separate forms.
12. **Technician photo source.** Videos say the bio and photo come from technician employee settings; the help article for managing technician profiles was not read, so the exact menu path is unverified.
13. **Titan Advisor scoring** values (66%, 75%, 2 minutes, 30%, 80%) are from 2024 to 2026 videos and were revised in January 2026; not verified against the current Titan Advisor screen.
14. **No master "do not contact" flag found.** The sources describe per-contact Job Notifications, per-job toggles, Do Not Mail customers, STOP keywords and review-survey exclusions. I did not find a single "Do Not Contact" setting, and the **Do Not Service** tag (an operational block) was not read for this guide.
15. **Not covered or only by title:** SMS missed-call campaigns, the Abandoned Lead SMS recovery, Inbound SMS setup steps, technician two-way chat setup, Chat to Text widget, spam screening for Chat alerts, "Limit the number of dispatch notifications" and "Mute notifications for commercial jobs" were not read in full, so their steps are not included.
