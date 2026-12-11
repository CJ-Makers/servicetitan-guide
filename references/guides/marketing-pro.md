---
topic: marketing-pro
title: "Marketing Pro: email, direct mail, audiences and reputation"
last_verified: 2026-12-10
newest_video_source: 2026-11-25
help_articles_checked: 35
---
# Marketing Pro: email, direct mail, audiences and reputation

## Quick answers

1. **Which Marketing Pro do I have?** Click **Marketing** in the top bar. If the side menu under **Analytics** shows **One-Time Campaigns** and **Automated Campaigns**, you are on Marketing Pro v2 (the current one). If not, you are on the older version, and several newer features (Atlas, segments, deliverability check) are not available to you. [D] See "Before you start."
2. **How do I get ready-made campaign ideas?** In v2, open **Marketing > Campaigns > Campaign Manager**. Atlas recommendation cards sit at the top, ranked by revenue signals and audience size. Click **Review Campaign** on a card. [D] See "Launch a campaign from an Atlas recommendation."
3. **Can I describe my audience in plain English?** Yes, in recent releases: **Marketing > Audiences > Retention Segments > Create with Atlas**. It is off by default and an admin asks Support or the CSM to turn it on. [V:rUTlUMUFJa8] See "Build a segment with Atlas."
4. **Why did renewal reminders reach people who already renewed?** An ordinary filter includes anyone with any one matching record. Turn on **Summarize** on the filter so each customer is judged on their newest membership. [D] See "Use Summarize across filters."
5. **What is the first campaign to run?** Unsold estimates, including repairs and membership estimates, not only big installs. Both the product team and customers say so. [V:6h6hQyaEBNw][V:qvrn1RGm5tA] See "Worked example: unsold-estimate follow-up."
6. **What is the Email Deliverability Check?** A **Run Check** button in the email campaign builder that checks your sending domain (SPF, DKIM, DMARC), audience health, subject line, preheader, body and send time. **Schedule Campaign** stays locked until you have run it once. Off by default. [D] See "Run the Email Deliverability Check."
7. **Why did my scheduled campaign not go out?** Usual causes: it went back to Draft, was paused or archived, the audience was empty at send time, or (SMS) customers had not opted in. [D] See "Troubleshooting."
8. **Can I text customers promotions?** Only to numbers that gave written consent through the double opt-in, and only after your Marketing Registration is approved (up to about two weeks). Transactional texts (unsold estimates, recurring service, missed calls) do not need written consent. [D] See "Set up SMS marketing."
9. **What are the "attribution windows"?** Three separate things: the **Marketing Attribution Window** (follow-up jobs inherit the first job's campaign; 30 days recommended), a 7-day look-back for manual calls, and Meta's own 7-day click window. [D] See "Set up attribution and read ROI."
10. **How is ROI calculated?** ((Revenue minus Cost) divided by Cost) times 100. Only campaigns that have a cost, such as direct mail, show cost and ROI; email does not. [D]
11. **How long does direct mail take?** Printed and handed to USPS usually within 48 hours (business days), then 5 to 7 business days in the mail. Plan on about 10% returned. [D]
12. **What size are the postcards?** 4x6 or 6x9. The 4x6 front image must be exactly 1875x1275 pixels; 6x9 front 2775x1875 and back 1388x1875. [D]
13. **How do I get more reviews?** Use **Marketing > Review Generation > Create Survey > Recommended Setup** (SMS, Google first), then match and answer reviews. [D] See the reputation procedures.
14. **Where is the technician review leaderboard?** The **Reviews** screen can be filtered by **Technician**, and the **Reviews by Technician** custom report template ranks technicians by reviews and average rating (verified reviews only). [D]
15. **What changed for Meta ads?** When you link a Meta ad account you now choose the pixel or dataset, review how job events map to Meta events, and pick a data-sharing level per ad account. [D][V:rUTlUMUFJa8]
16. **Where is the unsubscribe link?** Use the **Unsubscribe URL** merge tag. If you do not add one, a generic link is added at the bottom automatically. [D]

**Contents:** What this covers · Before you start · Procedures (1 setup check, 2 Atlas recommendations, 3 retention segment, 4 Atlas segment, 5 Summarize, 6 acquisition segment, 7 one-time and automated campaigns, 8 unsold-estimate drip, 9 direct mail, 10 templates and merge tags, 11 deliverability check, 12 SMS, 13 manage campaigns, 14 tracking numbers and attribution, 15 analytics and ROI, 16 Meta ads, 17 review requests, 18 reviews and replies, 19 technician reporting, 20 social posts) · Best practices and benchmarks · Troubleshooting · Changed over time · Variants · Related guides · Official docs · Sources · Unverified items

## What this covers and who it is for

Marketing Pro is ServiceTitan's marketing product for email, SMS, direct mail, digital ads and reputation, driven by your own job, estimate and membership records. [D] Atlas, the AI assistant, recommends and helps build campaigns. [D] This guide is for owners, marketing managers and office staff in residential and commercial service and replacement businesses, plus construction and roofing where noted. [D]

- Packaging is not fully clear in the sources (see Unverified items). Marketing Pro Ads (Google and Meta attribution, Ads Optimizer) and Marketing Pro Reputation are described as add-ons to the Marketing Pro package. Newer release notes list features as "Available with Pro Demand AI Max." Atlas is also described as part of Max. [D][V:yepCMOYoPok]
- Many items need Support, your Customer Success Manager (CSM) or your Pro Account Manager (PAM) to enable: direct mail, Atlas segments, Email Deliverability Check, review and reputation features, Meta Ads. [D][V:rUTlUMUFJa8]
- Role permission needed: **Can access ServiceTitan Marketing Pro module**. Agencies get their own office-employee account with that permission. [D]
- Every Marketing Pro customer is said to have a dedicated success manager, and each Pro product has a product specialist. [V:e_FXqUTlgfw][V:6h6hQyaEBNw]

## Before you start

1. **Confirm your version** (Quick answer 1). Segments, Atlas and the deliverability check are v2 only. [D]
2. **Permission.** Turn on **Can access ServiceTitan Marketing Pro module** for each person. [D]
3. **Setup checklist from the v2 home page:** verify company profile and business hours; review business units; clean up job types and tags; add custom fields you want as merge tags or filters; train CSRs to set customers' notification preferences; validate recurring service types; set up tracking numbers; complete the **Register for Texting** form; enable chat for SMS campaigns. [D]
4. **Brand and email settings.** Brand (**Marketing > Marketing Pro > Brands**) and **Settings > Marketing Pro > Email Settings > Email configuration** (sender name, sender domain, sender email, reply-to, footer legal copy, license number, copyright). Marketing emails come from your sender domain plus servicetitanmail.io. Reputation also needs the email settings first. [D]
5. **Select all your trades** in the brand settings, or trade-specific templates (for example roofing) will not show. [D]
6. **Data hygiene.** Segments are only as good as your records: log follow-ups, keep estimates grouped under one opportunity, use unique task codes and tags, record equipment ages. [V:E3A5ZiC1G-w][V:a2vtHPWAjtM]
7. **Customer flags.** For direct mail a customer needs a valid address and neither **Do not mail** nor **Do not service** checked. [D]

## Step-by-step procedures

### 1. Check your Marketing Pro version and first-time setup
1. Click **Marketing** in the top bar. [D]
2. Look under **Analytics** for **One-Time Campaigns** and **Automated Campaigns**. Present means v2. [D]
3. On a first visit you may see **Welcome to Marketing Pro**. Click **Confirm Information** and check company name, website, email, address, tagline, year established and logo (at least 180x180 pixels works best). This wording comes from the older-version Autopilot article; the v2 home page lists the same three quick-start steps (brand, email and SMS settings, first segment and Autopilot campaign). [D]
4. Confirm your trades, then enter the sender name, sender domain, sender email and reply-to address. [D]
5. Click **Save and Continue**, then **Launch** to open the Autopilot Library. [D]

### 2. Launch a campaign from an Atlas recommendation (Marketing Pro v2)
1. Go to **Marketing > Campaigns > Campaign Manager**. [D]
2. In the panel at the top, find a recommendation card (template preview, alert text with audience size). Click **Review Campaign**. [D]
3. Check the audience, template and message. To change them, open the Atlas chat and say what you want, for example "only send this to residential customers," "exclude anyone who booked a job last week," "make the text more urgent." [D]
4. Click **View Campaign** to preview or edit by hand. [D]
5. Tell Atlas to launch ("launch this campaign" or "schedule this for next Monday"). A confirmation pop-up says the campaign is scheduled. [D]

Other ways in: **Marketing > Autopilot Campaigns** (the Autopilot Library) has a text box and quick prompts such as "Start my first campaign," "I need more jobs this week" and "Set up my whole marketing plan." [D]

What Atlas can recommend (it only shows revenue-linked ones when it finds that data): unsold estimate follow-up, expiring membership renewal, expired membership win-back, past-due invoice collection, recurring service reminder (email and SMS), re-engage inactive customers, welcome new customers, post-job thank you, cross-sell related services, holiday or seasonal, and missed-call SMS follow-up. [D] The product team's own list of the five biggest revenue campaigns, in order: unsold estimates, membership renewals, lapsed customers (12 months or more without a booking), invoice follow-ups, and seasonal tune-ups targeted by service history and equipment age. [V:Fg8SCDwoF6Q]

Good to know:
- Atlas sends at most one high-priority recommendation notification a day. Tell it "Stop sending me notifications" to mute (your account only). [D]
- Atlas cannot change images or subject lines. Use **Advanced Editor** for those. [D]
- Atlas can be wrong. The docs say to verify its output. A product-team speaker suggests asking it follow-up questions and checking the follow-up tab before trusting a big number. [D][V:6h6hQyaEBNw]
- Ask Atlas "How are my campaigns performing?" for open-rate and improvement tips. [D]
- If you use Phones Pro, assign a tracking number in the Advanced Editor before launching an Autopilot campaign. [D]
- Autopilot can recolor email campaigns (primary, secondary, background) before launch, and **Revert to Original** undoes it. [D]
- The time claim ("live in under five minutes," "about 15 minutes" for a customer who built one with her audience) is the vendor's or a customer's, not a guarantee. [V:DX4HQoyi-OY][V:yepCMOYoPok]

### 3. Build a retention segment (audience of existing customers), by hand
1. Go to **Marketing > Audiences > Retention Segments**, click **Create Segment**. [D]
2. Enter a unique **Segment Name** (at least two characters) and click **Create**. [D]
3. In the **Segment Inclusion Group**, click **Add Filter**, then **Select Attributes**. Choose **Attributes about someone** (account, tags, status) or **Attributes about something** (estimates, services, properties, service agreements, agreement visits). [D]
4. Add filters. Use **+ And**, **+ Or**, or **+ And** below the group for a second group. [D]
5. For date filters that allow blanks (for example **Membership End Date**), a checkbox such as **Include memberships with no end date** appears. For new segments it starts cleared. [D]
6. In **Segment Exclusion Group**, click **Add Filter** for people to leave out (for example open estimates or active memberships). [D]
7. Click **Save**. Reach is calculated. [D]

What you should see: **Total Reach**, **Direct Mail Reach** and **Email Reach** per segment, with status **Draft**, **Active** or **Archived**. Reach is recalculated daily for active segments. [D]

Other segment actions under **More**: **Recalculate**, **Clone** (copies the filters), **Archive** (not allowed while an active campaign uses it). Editing an active segment changes every campaign using it. [D]

Common recipes from the docs: upsell (bought a service last year, exclude those who bought it this year), cross-sell (bought electrical, exclude plumbing customers), open estimates, memberships or agreements expiring in two or three months, new customers, win-back, a specific city. [D] Service agreement filters appear automatically only if your account uses Service Agreements. [D]

### 4. Build a segment with Atlas
1. Go to **Marketing > Audiences > Retention segments**. [V:rUTlUMUFJa8]
2. Click **Create with Atlas** and describe the audience in plain English. [V:rUTlUMUFJa8]
3. Atlas builds the filters beside the chat, lists its assumptions and shows estimated reach. [V:rUTlUMUFJa8]
4. Check the filters yourself against the manual steps above before saving. [V:rUTlUMUFJa8]

Not on by default: an admin asks Support or the CSM. I found no help-center article for this button yet, so exact labels need a screen check. [V:rUTlUMUFJa8]

### 5. Use Summarize across filters (fixes "everyone with any matching record")
Problem: a filter such as "Membership End Date is within the next 30 days" matches anyone with any old record that fits, so people who already renewed still get the reminder. [D]
1. Go to **Marketing > Audiences > Retention Segments** and open or create a segment. [D]
2. Add an **Attributes about something** filter, turn on **Summarize**, and pick **Membership** (or estimates, invoices, jobs, emails). [D]
3. Optional: in **Rows to consider**, limit which records count, such as **Status is Active**. [D]
4. In **Compute**, choose **End Date** and **Latest**, and set **per** to **Membership Name**. [D]
5. In **Include customer if**, choose **is within the next 30 days** and click **Save**. [D]

Other uses the docs give: homeowners who booked 3 or more jobs in one business unit (**How many per Business Unit**); homeowners whose latest estimate is more than 90 days old; customers whose last email sent over 6 months ago was never opened. Train your team on **is not** (the record's own status) versus **was not** (the email's whole history). [D] Marked "Available with Pro Demand AI Max." [D]

### 6. Build an acquisition segment (prospects for direct mail)
1. Go to **Marketing > Audiences > Acquisition Segments**, click **Create Segment > Acquire New Customers**. [D]
2. Name it and click **Create**. A map of your area opens, built from public home-assessment records. [D]
3. Search the ZIP codes or city. You can use up to five ZIP codes at a time. [D]
4. Add inclusion and exclusion filters. Available: pricing (assessed value, last sale amount, current market value), property use, age of structure, HVAC cooling and heating system, interior area, water source, sewer type, property last sold, flooring, fireplace, pool, garage, bedrooms, bathrooms. Some counties do not report every field. [D]
5. Leave **Excludes your existing customers from this audience** checked (it is on by default). [D]
6. Click **Continue**. Acquisition segments work only with direct mail. [D]

Examples from a product workshop (2024): water heater offers to single-family homes older than 10 years and valued over $200K; leak detection for homes over 25 years old; sewer line inspections for homes over 30 years; stacked demo filters of single family, over 20 years old, over $1.2 million assessed. [V:EQP9swZmQT8] Not available in the product then: insurance-renewal lists and roof or permit data. [V:EQP9swZmQT8]

### 7. Create a one-time or automated email, SMS or mail campaign
1. Go to **Marketing > Campaigns > Campaign Manager > Create Campaign**. Choose **Pro Campaign** (email, direct mail, SMS), **Tracking Campaign** (to track marketing done outside ServiceTitan) or **Autopilot Campaign**. [D]
2. Name it (60 characters maximum). Add the goal, tracking number and audience. Go to **Content** and click **Add Content**. [D]
3. **One-time:** pick a **Launch Date** (now, later today or later). Click **Save**. [D]
4. **Automated (drip):** click **Condition**. **Added to Audience** is fixed. Pick the **Retention Audience**, then the roles that receive it (**Account Primary Contact**, **Location Primary Contact**, others). [D]
5. In **Send Sequence Until**, choose **No Trigger** (runs until the customer leaves the audience or unsubscribes) or **Specific Date**. [D]
6. Use the plus icon in Content to add more steps, such as a **Delay** and another message, in order. Sequences can have stop conditions, for example stop if a job is booked. Click **Save**. [D][V:Sl5zMkT_NH0]
7. Run the deliverability check if it is on (procedure 11), then **Schedule Campaign > Schedule for Later** or **Launch Now**. [D]

Facts that surprise people: automated campaigns send to the first group, then to each new person who qualifies, and do not resend the same content to the same person. [D] A 2022 workshop said a customer who re-qualifies (for example a new open estimate matching a rolling date range) restarts the drip, and the audience refreshes nightly. [V:G0LV9ySiFqo] A "send until the customer leaves the audience" setting on a "created less than one day ago" audience sends only once. [V:G0LV9ySiFqo]

### 8. Worked example: unsold-estimate follow-up
Segment: estimates with status open, created in the last 7 days (or a rolling range), exclude won opportunities (good, better, best options sit under one opportunity, so a sold option removes the customer), limit to residential if needed. [V:E3A5ZiC1G-w][V:Sl5zMkT_NH0]

Cadences sources actually used (pick one, measure, adjust):
- A plumbing company with 30-day estimates: email with a link to the estimate in the customer portal the next day, a second touch 48 hours later, a third on day 9, and an SMS on day 30. [V:qvrn1RGm5tA]
- A multi-trade company: three touches within 24 hours, within 4 days and by end of week, conversational tone, plus texts and calls. Staff can see how many times a customer opened the quote. [V:JI31gvSCiSg]
- Product-team advice (2024): most conversions come in the first week, so send soon with one or two days between emails rather than 14/30/45-day spacing. [V:E3A5ZiC1G-w]
- A 2022 example: five emails spaced 2, 2, 2, 4 and 7 days. [V:G0LV9ySiFqo]

What to put in the email: a link to view the estimate and book, financing made obvious, social proof (stars, review text), a named person or department to call, and for price objections a small incentive such as a $25 gift card or a free membership whose value beats the price gap. [V:E3A5ZiC1G-w] Texts about open estimates and recurring service are "transactional" (see procedure 12). [D]

### 9. Create a direct mail campaign
Direct mail needs account configuration (ask Support or your CSM) and the version-specific menus differ slightly. [D]
1. Go to **Marketing > Campaigns > Campaign Manager > Create Campaign > Pro Campaign** (v2). The older flow is **Create Campaign > Create a blank campaign**, then pick **Direct Mail**. [D]
2. **Overview:** choose **Delivery logic** (**Automated** or **One-Time**), **Print Date**, and **Send mails until** (**Call Created**, **Job booked**, **No trigger**). **Stop sending mail when a customer leaves the audience** is on by default. [D]
3. For acquisition campaigns choose **Owner Address** (default) or **Property Address**. [D]
4. Enter a **Return Address** if different from your company address. [D]
5. Add a **Tracking Phone Number**: **Add Tracking Number** (local or toll-free, optional area code or ZIP) or **Enter Number Manually**. Manual numbers do not track revenue. Never reuse one number across campaigns. [D]
6. Pick the audience (hover to see its size) or **Create new**. [D]
7. **Build Mail sequence:** **Add Content**, choose 4x6 or 6x9. 4x6: upload a front image (exactly 1875x1275 px; PNG, JPG or JPEG), then type heading and body (plain text only; no emojis, special characters or custom formatting) and confirm the logo (at least 180x180 px). 6x9: upload front (2775x1875) and back (1388x1875). [D]
8. Add more postcards with the plus icon > **Delay** (up to 1,000 days) > **Direct Mail**. A sequence can hold up to four postcards. [D]
9. **Review and Submit.** The review step shows estimated delivery and cost, and the cost is audience size times an all-in price per postcard. [D][V:7b4DKxHT-R8][V:EQP9swZmQT8]

Costs and mechanics: you pay per postcard shipped, not for failed addresses, and you are charged for returned pieces that shipped. Mail is first class. Typical returns are about 10% (acquisition) and lower for existing customers. You can cancel a scheduled campaign but not a live one. [D]

Test it on yourself: create a customer record with your address and a unique tag, build an audience on that tag alone, and run a campaign to it. [D][V:7b4DKxHT-R8]

Design rules from the product team (2024): one clear call to action with a benefit and a deadline, a bold benefit headline, a relevant high-resolution image, readable contact details, consistent branding, and a human touch such as humor. A 6x9 card usually beats 4x6 for acquisition because it stands out. Post-card templates are in a template gallery that opens in Canva, where a brand kit restyles them. [V:EQP9swZmQT8]

### 10. Edit email templates, brand colors, merge tags and the unsubscribe link
1. Go to **Marketing > Email Templates**, find a template and click **Edit**, or open the email inside a campaign. [D]
2. Click a text block, then use the formatting bar: **Link**, **Special Links** or **Merge Tags**. [D]
3. Insert customer tags (`{{customer_name}}`, `{{customer_first_name}}`, `{{customer_last_name}}`, `{{customer_address}}`, `{{customer_city}}`, `{{customer_state}}`, `{{customer_zip}}`). [D]
4. Insert company tags from brand settings (company name, tagline, address, year established, license number, legal copy, website, phone, email, social URLs) and `{{campaign_phone_number}}`, which is the campaign's tracking number. [D]
5. Insert links: URL, email, file (image up to 1 MB), phone (Tel) and text (Sms). Tel and Sms links do not work in the Gmail and Yahoo mobile apps. [D]
6. For custom HTML use an HTML content block. Some mail apps render it differently. [D]
7. **Actions > Send Test** to yourself. Test emails show placeholder data and a fake phone number instead of the real tracking number. [D]
8. Save. If a merge tag has a problem you cannot send. If a customer's data is missing the tag disappears and the message still sends, for example "Hi , thank you." [D]

Unsubscribe link (custom wording): open the template, click **Content**, drag a **Text** block to the bottom, delete the filler, type your wording, highlight the words, then **Special links > Frequently Used > Unsubscribe Link**, **Save**, and **Send Test**. Use only the merge tag; each recipient's real link is unique and must not be copied. Unsubscribes are tracked in **Settings > Marketing Pro > Suppression List**. [D]

Design tips (2022 workshops, UI may differ): keep the layout narrow (600 to 700 px wide, one workshop used 650), use one column to start, body text 15 to 17 pt, logo about 180x180, make the call to action visible on mobile without scrolling, do not send one big image with embedded text, test in dark mode, and keep colors few and on-brand (hex codes from your logo). [V:uYr1YKtHjxE][V:mrGDnKcyRtw][V:E3A5ZiC1G-w]

### 11. Run the Email Deliverability Check
Available for v2 draft campaigns that contain at least one email step (mixed email, SMS and mail campaigns qualify; SMS-only and mail-only do not). Off by default: ask your CSM or PAM. [D]
1. **Marketing > Campaigns > Campaign Manager**, **More > Edit** on the draft. [D]
2. Complete every section of the builder and close any section being edited. **Run Check** stays disabled otherwise. [D]
3. On the **Email Deliverability Check** card click **Run Check**. [D]
4. Read the banner: **Action required**, **Overall good**, or **Excellent**. [D]
5. Fix every **Blocker** (a sending domain that is not set up, or failing SPF or DKIM). Treat **Warnings** as advice (missing DMARC, many inactive recipients, long subject line, send time). [D]
6. Apply a **Quick Fix** after reading the before-and-after preview. Fixes apply instantly. Available for exclude inactive recipients, exclude recipients without a recent job, subject line, preheader and send time. [D]
7. Click **Re-Run Check**, then **Schedule Campaign**. You can still schedule if Blockers remain, but do not. Click **Learn More** to ask Atlas about a result. [D]

The check runs only when you click it, and it does not cover transactional emails (invoices, estimates, appointment confirmations), which use a different system. [D] The article was marked "Coming ST-83" (Release 83, November 2026), so confirm it is live on your account. [D][V:rUTlUMUFJa8]

### 12. Set up SMS marketing (registration and opt-in)
1. Complete **Register for Texting** first, or messages are blocked. [D]
2. Go to **Settings > Your Account > Marketing Registration**. Business and brand details fill in from your texting registration. Write your **SMS Objective** and two real sample messages including opt-out wording, then agree to terms and **Submit**. [D]
3. Wait up to two weeks. The tag changes from **Registration in Progress** to **Registered**. A working website with a clear privacy policy (no sale or sharing of data) strongly helps approval. Only one brand per tenant in v2. [D]
4. Collect opt-ins (marketing texts need written consent through double opt-in). Three ways: send an opt-in request from the customer record (customer replies **Yes**); put the opt-in link (or **Opt-in Link** merge tag) in an email; or put ServiceTitan's opt-in form on your website. Never mass-text an opt-in request. [D][V:Sl5zMkT_NH0]
5. Build the SMS campaign as in procedure 7. Marketing texts go only to opted-in numbers, with "Reply STOP to opt out" added automatically. A STOP to a marketing text blocks marketing only. [D]
6. For transactional texts (unsold estimates, recurring service, missed calls), set the customer's phone **Notifications**: turn on **Job Notifications** and **Marketing updates**, then **Save**. Verbal consent is acceptable. [D]

Cost and limits quoted in an October 2024 workshop (not in the articles): 7,500 marketing messages per month included, about $0.018 each after, registration fees passed through. Verify with your CSM. [V:Sl5zMkT_NH0] When a customer replies to a missed-call, aging-equipment or recurring-service campaign text, the virtual agent can now continue the conversation toward a booked appointment (Core Pro Max, residential). [D]

### 13. Schedule, stop, resume, edit, clone and archive
- **Stop:** **Campaign Manager**, hover the live campaign, **More > Stop > Confirm** (or **Stop** on the Campaign Details screen). **Resume:** **More > Resume > Confirm**. [D]
- **Edit** a draft: **More > Edit**. A scheduled Autopilot campaign: select it, **Revert to Draft**, change, relaunch. [D]
- **Clone:** **More > Clone**; stop and archive the original so both do not run. **Archive:** **More > Archive**. Campaigns cannot be merged or moved between accounts. [D]
- Direct mail already printed cannot be recalled. [D]

### 14. Set up tracking numbers and attribution
1. Give every campaign its own tracking number (new, unassigned, or created inside the campaign). Never share a number. [D] Set **Settings > Phone numbers** default call type to **lead** for marketing numbers, and name campaigns specifically (for example a month and medium) under **Settings > Campaigns**. [V:GQa32EPI2ds]
2. If older campaigns shared one number, create one generic campaign for it (such as "Branding Phone Number") under **Marketing > Campaigns > Campaign Manager > Tracking Campaigns**. [D]
3. **Marketing Attribution Window** (needs Marketing Pro Ads): **Settings > Marketing Pro > Digital Ads**, turn on **Use Marketing Window**, set the **Lookback Window** (30 days recommended). Follow-up jobs in the window inherit the first job's campaign, even if a CSR picked another. [D]
4. **Manual Marketing Attribution** toggle (same screen) is on by default. Turn it off only after talking to your CSRs; it greys out the **Marketing Campaigns** field on the Calls screen. If the field is blank a CSR can still pick. [D]
5. **Manual calls:** the system looks back seven days for the customer's earliest inbound call or web form and assigns that campaign. [D]
6. **Web traffic:** Dynamic Call Tracking reads UTM parameters. No UTMs from google.com becomes "Google Organic." A URL with source, medium and campaign creates a campaign automatically, for example "Facebook Ads - spring_sale." The Smart Attribution article links a URL-builder spreadsheet. [D]
7. **Train CSRs** to click the green incoming-call bubble on every call so the call links to the customer and job. [V:GQa32EPI2ds]

Note: **Smart Attribution** (getting the Marketing Campaign field right) is not the same as **Attributed Revenue** on email dashboards, which is revenue from customers who opened an email before a job closed. [D] Do not assign all returning customers to an "Existing Customer" campaign: it hides what actually produced the call. Use separate "legacy number" or "main line" campaigns if needed. [V:36qvuqqPefQ]

### 15. Read analytics, attribution and ROI
1. **Marketing > Analytics > Marketing Overview** shows calls, booked jobs, sold jobs and revenue for a date range. Tabs **Revenue**, **Booked Jobs**, **Sold Jobs**, **Calls**; **Top** and **Bottom** toggle. [D]
2. In v2 use **Analytics > One-Time Campaigns** or **Automated Campaigns**, then tabs **Email Metrics**, **Direct Mail Metrics**, **SMS Metrics**, **Multi-Channel Metrics**. Filters: date, business unit (assigned per campaign at **Settings > Operations > Campaigns**; not job BU), medium, campaign type. [D]
3. Click a campaign for its detail page: performance chart, Performance Totals, Revenue Totals, category metrics (email sent, delivered, opened, clicked, unsubscribed; mail printed, shipped, failed, canceled; SMS sent, clicked, replied, opt-outs) and **Marketing Activity Attribution**. [D]
4. ROI percent = ((Revenue - Cost) / Cost) x 100. Only campaigns with a cost (direct mail) show it. [D]
5. Export a metric detail with **Export CSV** (the v1 article notes it downloads in XLSX format). [D]

Reading the email funnel (2024 workshop): a big drop from sent to delivered means a deliverability problem; delivered to opened means send time or subject line; opened to clicked means content or call-to-action placement. [V:E3A5ZiC1G-w] A 2022 workshop's open-rate goal was above 20%, judged over 7 to 30 days because opens trickle in. [V:mrGDnKcyRtw]

### 16. Connect Meta ads and set conversion controls
Needs Marketing Pro Ads, Dynamic Call Tracking active, and Support to enable Meta Ads. You must be admin of the ad account and of the Business Account that owns it. [D]
1. **Settings > Integrations > Marketing Integrations**, next to **Meta Ads Integration** click **Configure > Sign in with Meta**. [D]
2. Select Business Managers, then ad accounts, wait for linking, then **Review and Accept Terms** (Meta Custom Audience terms in a new tab) and **Confirm**. [D]
3. In **Link Accounts** choose a **Dataset** per account: your existing one (keeps conversion history) or **ServiceTitan Dataset** (creates "ServiceTitan offline conversions"). [D]
4. Review the event mapping. Recommended: inbound call to Contact, calls conversion to Lead, booked job to Schedule, integrated lead forms to Lead, integrated bookings to Schedule, the "JVP" event to InitiateCheckout, completed jobs to Purchase. Or send any event as a ServiceTitan custom event. With several accounts choose **Use one mapping for all accounts** or **Customize mapping per dataset**. Click **Done**. [D]
5. Map each Meta campaign to one ServiceTitan campaign (**Map Meta Ads Campaigns**, **Auto-Map** on by default), then **Confirm Mapping > View Ads Performance**. [D]
6. Data sharing per account: **Privacy-First Mode** (only the click ID, no personal identifiers; new accounts start here) or **Advanced Matching** (adds email and phone; recommended). Release notes call the minimal option "Click ID only." Edit later under the account's **Edit Data Sharing**. Customers who opted out of ad data sharing stay restricted. [D][V:rUTlUMUFJa8]

Know before you judge results: ServiceTitan pulls active campaigns from the last 60 days; it overwrites your ad UTM parameters with its own; it does not track Facebook lead forms or Instant Forms; Meta credits a booking only within 7 days of the ad click; Meta needs about 15 to 25 conversions a week to optimize on booked jobs (50 or more is better). [D]

### 17. Set up automatic review requests
1. **Marketing > Review Generation > Create Survey > Recommended Setup > Next** (SMS). [D]
2. **Overview:** survey name and business units. A business unit can be in only one survey. [D]
3. **Prompt:** edit the message (merge tags allowed) and pick a prompt. [D]
4. **Review Sites:** drag in priority order, Google first, up to four sites per location. [D]
5. **Start Survey** (or **Save and Finish Later**; **Switch to Default Setup** for more triggers). To stop sending, **Pause** on **Review Generation**. [D]

SMS surveys go to the customer's primary phone, 8 AM to 9 PM only; later triggers wait until morning. [D] Locations and listings: **Marketing > Reputation > Locations**. [D]

What ServiceTitan's own 2022 analysis found (older, since folded into "Recommended Setup"): SMS got roughly 3x the click rate of email; direct links to Google and Facebook got 1.6x versus a landing page or private feedback first; a resend after about two days lifted results about 4.3x; no logo in the text about 1.4x; 100 to 200 characters; use the technician's name; heavy filtering reached only about 46.5% of jobs. [V:YYLWdnn9oCw] A 2024 product manager said to send customers straight to your Google link and avoid review gating, and that Google wants a steady cadence of reviews, not bursts. [V:Y71BzxvdtXA]

### 18. Match, answer and automate replies to reviews
1. **Marketing > Reviews** lists reviews. Filter by date, source, location, match, technician, has response, survey or rating. The number next to **Quick Verify** is reviews to verify. [D]
2. **Match:** turn on **Auto Verify** (click **Auto Verify is off**, then **Settings > Marketing Pro > Reputation Management > Auto Verify Reviews > Enable Auto-verify**). It covers reviews from the past 90 days, marks them "A," and respects business units. Otherwise use **Quick verify**, or **More > Verify**; use **Can't Verify** to clear one. A review can have more than one technician. [D]
3. **Reply:** click **Add Response**. Type your own or click **ti Generate** (Titan Intelligence), pick a suggestion, **Accept**, **Send Reply**. Read AI replies first. [D]
4. **Bulk Response** needs a merge tag so replies are personal; move reviews between **Positive** and **Negative** tabs. [D]
5. **Tune AI replies:** **Settings > Marketing Pro > Reputation Management > Review Response Generation**, **Enable Response Generation**, **Standard** or **Custom** prompt, communication style (Conversational, Professional, Witty, Unapologetic), **We/Are** or **I/Am**, call to action (Generic, Phone, Email), per star rating. [D]
6. **Auto-responders for Google:** **Google Auto Responders** tab. Either **Enable AI-automated responses for all star ratings**, or **Activate** a star level and choose **AI Automated** (tone Professional, Casual or Enthusiastic; length 1 to 2, 4 to 6 or 7+ sentences; optional instruction) or **Templated** (3 to 10 responses picked at random). Rules: respond to star-only reviews, business hours only, wait time. [D]

Limits: you cannot delete a public Google review here (dispute on Google); Yelp keeps only the 3 most recent reviews and you cannot reply to Yelp or verify Yelp reviews. [D] A 2024 product manager's guidance: aim to answer 100% of reviews except fraudulent ones; ratings around 4.7 to 4.8 tend to get the most listing clicks (his unsourced view); a witty custom prompt once produced a reply that disparaged technicians. [V:Y71BzxvdtXA]

### 19. Technician review leaderboard and rewards
1. Make sure reviews are verified (procedure 18); the technician report counts verified reviews only. [D]
2. Quick look: **Marketing > Reviews**, filter **Technician**. [D]
3. Ranked report: create a custom report from the **Reviews by Technician** template. Default columns: Technician Name, Total Jobs, Total Reviews, Review Rate, Average Rating; add more from **Technician Review Details**. It includes external and internal reviews. Custom reports depend on your package, so ask your CSM. [D]
4. Technician customer-satisfaction stars show N/A until a technician has five or more completed surveys. [D]
5. Use it for monthly awards or per-review bonuses. A multi-branch customer in 2022 said matching reviews to technicians by hand took about eight hours a month. [V:e077oAYTvXE] A 2024 product manager noted most customers pay a bonus per five-star review. [V:Y71BzxvdtXA] In 2022 a review credited the technician with the most time on the job; now more than one technician can be added. [V:YYLWdnn9oCw][D]
6. Reputation Overview (**Marketing > Reputation > Reputation Overview**) shows rates for review requests, responses and verification plus Reputation Business Impact (local search views, Google profile clicks, jobs, revenue, conversion rate). Google search metrics lag by 7 to 14 days. [D][V:Y71BzxvdtXA]

### 20. Post job photos to social (Social Publishing)
Part of Marketing Pro Reputation; needs Listings Management on a location (**Marketing > Reputation > Locations > Edit location > Activate Listings Management**) and a connected Facebook, Instagram (a Business or Creator account linked through your Facebook page) or Google Business Profile. [D]
1. **Marketing > Reputation > Social Publishing**, tab **Marketing Ready** (post candidates from completed jobs: 3 photos, AI caption, your logo). Filter by Technician, Business Unit or Job ID. [D]
2. Edit the caption (**Quick Actions** or **Custom Prompt**), choose location and platforms in **Posting On**, publish. Posted items move to the **Posted** tab. [D]

## Best practices and benchmarks

- **Send steadily, send to the right people.** Gmail, Yahoo and Outlook trust consistent volume and engaged recipients; sudden blasts hurt. Ramp a big promotion over a few days. Automated, event-based emails keep your reputation warm. [D][V:E3A5ZiC1G-w]
- **Never "blast the whole list."** Typical examples: 10,000 customers getting the same promotion, or a tune-up offer to someone who just had a new unit installed (send a membership offer instead). [V:8suaXQiuoqE]
- **Start with automation, one gap at a time.** List the "have a quote but have not purchased" gaps: repair but no replacement, new unit but no membership, plumbing but not HVAC. Build one automated campaign per gap. [V:E3A5ZiC1G-w]
- **Layer channels from cheapest to costliest** and stop the costly step if the customer books: email, then a text three days later, then a postcard four days after that. Keep Meta ads running as background awareness (a "rule of seven" impressions). [V:a2vtHPWAjtM]
- **Tune-up trigger:** an automated email 5 to 6 months after the last tune-up with a one-click booking link, then watch clicks. [V:BmEod3eKfEE]
- **Send member waves.** One HVAC company with 1,300 members texted and emailed them for tune-ups, saw about 15% of the season's tune-ups booked within 24 hours (30 online bookings), and flooded the phones, so it advises 3 or 4 waves. Self-reported. [V:SwiEIcyRNq0]
- **Promote online booking** or it will not be used. One plumbing company expected about 50 bookings and got almost none until it emailed members and mailed about 2,000 postcards for about $700, which it estimated produced about $140,000 in six months (self-reported; mixes calls and online bookings). [V:qvrn1RGm5tA]
- **Direct mail results the product team showed (2024, hand-picked):** 20 postcards cost $13 and returned $3,582 from 3 jobs before a heat wave; 254 postcards cost $1,627 and returned about $180,000; a two-ZIP manufacturer-savings mailing (single-family homes over about $400K) returned 10 jobs and about $70,000. [V:EQP9swZmQT8]
- **Mail cadence advice (a mail printer, 2023):** existing customers at least 4 times a year, prospects every 5 to 6 weeks; a membership push of "12 months for the price of 10" produced, on the last drop of about 20,600 pieces, 130+ calls, 36 new members and over $20,000 in sales (vendor's own numbers). Another speaker called direct mail unprofitable at a 20% marketing cost ($4K spent, $20K returned). [V:OZKwkGQOKCQ][V:lcp7PhL4Yro]
- **Seasonal spring plan (2026):** plan in February, pre-build campaigns, switch on in mild 40 to 60 degree weather; target systems 10 or more years old with neighborhood postcards and a low entry offer ($79 clean and check was the example); hot-day playbook above 80 degrees. [V:a2vtHPWAjtM]
- **Ads:** typical AC clicks were $30 to $40 in 2022 workshops; ad cost to revenue around 20% was called healthy and 100% means losing money; a couple thousand dollars a month is about the minimum to judge an HVAC PPC test. [V:87NErYPh4DA][V:fkteNMEKzc8][V:Lg2jSg3nOTg]
- **Vendor claims (treat as marketing):** Marketing Pro customers grow revenue about 2x faster, book about 3x more jobs and Ads users see about 50% higher return on ad spend, a comparison of customer groups and not a controlled test. A 2024 workshop claimed Ads Optimizer users showed about 2.9x return on ad spend and +27% average order value. A 2020 customer said about 30% of customers opened and responded to emails. [V:e_FXqUTlgfw][V:anCchO1PS5M][V:87NErYPh4DA][V:le1CVsQ3NY4]
- **Illustrative numbers in Atlas demos** ($47K in unsold estimates from 127 customers, 89 memberships worth $24K expiring, 342 members overdue, 34 customers worth about $8,500) are scripted examples, not results. [V:GCXK6y8zWzs][V:DX4HQoyi-OY][V:8suaXQiuoqE][V:Fg8SCDwoF6Q]
- **Review the account weekly:** a customer built a campaign with Atlas in about 15 minutes by checking Atlas about once a week. [V:yepCMOYoPok]

## Troubleshooting and gotchas

- **Scheduled campaign did not send:** check that it did not return to Draft, was not paused or archived, the audience was not zero, and for SMS that customers opted in. [D]
- **Fewer recipients than expected, only one email per profile, later emails not arriving, audience not working, missing tag filters:** each has its own help article (titles in Official docs). [D]
- **Campaign names over 60 characters** cannot be cloned until shortened. [D]
- **Direct mail missing from the menu:** account configuration is required. [D]
- **Atlas shows no revenue recommendation:** those cards only appear when the matching data exists. [D]
- **Meta shows fewer bookings than ServiceTitan sent:** normal; see the 7-day window and matching notes. [D]
- **Broken images or buttons, click-to-call buttons failing in email:** known help topics (see titles). [D]
- **Merge tag test shows fake data:** expected in test sends. [D]
- **Postcards came back:** USPS says about 10% is typical; common causes are forwarding without a forwarding address and a missing unit number. [D]
- **A customer was texted but never opted in:** marketing campaigns skip non-opted-in numbers; transactional campaigns follow notification toggles. [D]
- **Atlas text can be inaccurate.** Review before sending. [D]
- **Manual campaign overrides:** turning off **Manual Marketing Attribution** confuses CSRs who suddenly cannot pick a campaign; tell them first. [D]
- **Direct mail data:** home-assessment data updates only at sales and refinances and differs by county. [D][V:7b4DKxHT-R8]

## Changed over time

- **2022: "audiences" and the audience builder** in email and direct mail; **now v2: "segments"** under **Audiences > Retention Segments and Acquisition Segments**, with Summarize and Atlas. Wording in old videos ("audience") maps to "segment." [V:G0LV9ySiFqo][D]
- **2022: direct mail acquisition** was a beta in April and general availability in May. **Now:** postcards through first-class mail with 4x6 and 6x9 sizes. [V:7b4DKxHT-R8][D]
- **2022: a Quick Start of three templates** (what to expect, thank-you, open estimate). **Now:** an Autopilot Library of email and SMS campaigns, with Atlas recommendations (2026). [V:G0LV9ySiFqo][D]
- **2021: A2P 10DLC** texting registration (about $4 to register, $10 a month, fractions of a cent per message; a 0% ServiceTitan margin). **Now:** Register for Texting plus a separate **Marketing Registration** for promotions. Fees are dated. [V:sH05ZEoKTvQ][D]
- **2022 Google Ads attribution:** last-touch only, ad-group level, Universal Analytics, 25-number call-tracking pools. A multi-touch attribution article now exists. Google Analytics must be GA4 (per a 2024 workshop). [V:GG3XvWJOIJQ][V:87NErYPh4DA][D]
- **2022 reputation:** one channel per survey, review filtering offered, manual matching. **2024:** Reputation Overview dashboard with Yext listings, AI replies, auto-responders in design. **Now:** Recommended Setup, AI auto-responders, auto-verify. [V:YYLWdnn9oCw][V:Y71BzxvdtXA][D]
- **2022 opt-in warning:** one workshop said a global "opt-in" setting would clean the list and block new-member series. Not confirmed in current articles. [V:G0LV9ySiFqo]
- **2022 limits that may be fixed:** location-level estimates missing from open-estimate audiences; perpetual memberships hard to exclude; SMS recurring services could not exclude commercial customers. [V:G0LV9ySiFqo]

## Variants by business type

- **Residential service and replacement:** most examples: unsold estimates, tune-up and membership campaigns, equipment age targeting, Atlas missed-call SMS replies. [D]
- **Commercial:** maintenance memberships and service agreements; agreement and agreement-visit filters appear only when your account uses Service Agreements (for example agreements expiring in 90 days). [D]
- **Construction:** the Summarize examples use open-estimate counts, latest estimate older than 90 days, and how many campaigns brought a customer's estimates. [D]
- **Roofing and exteriors:** tick all trades in brand settings to see roofing templates; Summarize examples include roof maintenance renewals and re-engaging before storm season. The Roofing help center has its own direct mail articles. [D]
- **Marketing Pro Enterprise** (multi-brand or franchise): separate help articles for Enterprise Hub, SMS and brand colors. I did not read them. [D]

## Related guides
customer-communication, call-tracking-attribution, memberships-agreements, estimates-proposals, ai-atlas-agents, contact-center-csr, booking-scheduling, reporting-kpis, crm-leads-sales, pro-products, titan-advisor, release-timeline, roofing-exteriors, commercial-construction, integrations-api

## Official docs
- Use Marketing Pro with Atlas - https://help.servicetitan.com/docs/use-atlas-for-marketing-pro-campaigns
- Marketing Pro v2 Home - https://help.servicetitan.com/docs/marketing-pro-v2
- Marketing Pro v2 - FAQ - https://help.servicetitan.com/docs/marketing-pro-v2-faq
- Create Marketing Pro Segments - https://help.servicetitan.com/docs/create-marketing-pro-segments
- Manage Marketing Pro Segments - https://help.servicetitan.com/docs/manage-marketing-pro-segments-1
- View examples of commonly used segments - https://help.servicetitan.com/docs/view-examples-of-commonly-used-segments-2
- Reach the right customers in segments with Summarize across Filters (Release Hub) - https://help.servicetitan.com/release-hub/docs/reach-the-right-homeowners-in-segments-with-summarize-across-filters
- Create one-time and automated campaigns - https://help.servicetitan.com/docs/create-one-time-and-automated-campaigns-1
- Get started with Marketing Pro Autopilot - https://help.servicetitan.com/docs/get-started-with-marketing-pro-autopilot
- Launch revenue-driving campaigns faster with Atlas (Release Hub) - https://help.servicetitan.com/release-hub/docs/launch-revenue-driving-campaigns-faster-with-atlas-in-marketing-pro
- Schedule, stop, and resume Marketing Pro campaigns - https://help.servicetitan.com/docs/schedule-stop-and-resume-marketing-pro-campaigns
- Create Direct Mail campaigns - https://help.servicetitan.com/docs/create-direct-mail-campaigns
- Create direct mail campaign content - https://help.servicetitan.com/docs/create-direct-mail-campaign-content
- Add special links and merge tags to your marketing content - https://help.servicetitan.com/docs/add-special-links-and-merge-tags-to-your-marketing-content-2
- Add a custom unsubscribe URL to Marketing Pro emails - https://help.servicetitan.com/docs/add-custom-unsubscribe-url-to-emails
- Manage Marketing Pro Email settings - https://help.servicetitan.com/docs/manage-marketing-pro-email-settings
- Run an Email Deliverability Check on Marketing Pro campaigns - https://help.servicetitan.com/docs/run-an-email-deliverability-check-on-marketing-pro-campaigns
- Master email marketing: Automation, deliverability, and engagement - https://help.servicetitan.com/docs/master-email-marketing
- Learn SMS opt-in and opt-out workflows for Marketing Pro - https://help.servicetitan.com/docs/learn-sms-opt-in-and-opt-out-workflows-for-marketing-pro
- Submit Marketing Registration - https://help.servicetitan.com/docs/submit-marketing-registration
- Book jobs automatically when customers reply to Marketing Pro texts (Release Hub) - https://help.servicetitan.com/release-hub/docs/book-jobs-automatically-when-customers-reply-to-marketing-pro-texts
- Use marketing analytics (v2) - https://help.servicetitan.com/docs/use-marketing-analytics
- Use marketing analytics (older version) - https://help.servicetitan.com/docs/use-marketing-analytics-1
- Marketing Pro Ads Smart Attribution - https://help.servicetitan.com/docs/marketing-pro-ads-smart-attribution
- Manage Marketing Pro Digital Ads settings - https://help.servicetitan.com/docs/manage-marketing-pro-digital-ads-settings
- Use multi-touch attribution in Marketing Pro Ads (not read) - https://help.servicetitan.com/docs/use-multi-touch-attribution-in-marketing-pro-ads-1
- Configure the Marketing Pro Meta Ads (Facebook) integration - https://help.servicetitan.com/docs/configure-the-marketing-pro-meta-ads-facebook-integration
- Optimize Meta Ads with pixel, event mapping, and data sharing controls (Release Hub) - https://help.servicetitan.com/release-hub/docs/optimize-meta-ads-marketing-pro-ads-pixel-event-mapping
- Get started with Marketing Pro Reputation Management - https://help.servicetitan.com/docs/get-started-with-marketing-pro-reputation-management-1
- Use Marketing Pro Reputation analytics - https://help.servicetitan.com/docs/use-marketing-pro-reputation-analytics-1
- Use Recommended Setup to create an SMS survey - https://help.servicetitan.com/docs/use-recommended-setup-to-create-an-sms-survey-1
- Manage reviews - https://help.servicetitan.com/docs/manage-reviews-1
- Match reviews - https://help.servicetitan.com/docs/match-reviews-1
- Manage review responses - https://help.servicetitan.com/docs/manage-review-responses-1
- Reviews by Technician report template - https://help.servicetitan.com/docs/reviews-by-technician-report-template
- Create social media posts with Marketing Pro Social Publishing - https://help.servicetitan.com/docs/create-social-media-posts-marketing-pro-draft-md
- Troubleshooting titles worth searching: "How can I fix a Marketing Pro email campaign that sent emails to less recipients than expected?", "What should I do if my Marketing Pro audience isn't working as expected?", "Customer doesn't receive other emails in the sequence of the Marketing Pro email campaign", "Why can't I create SMS marketing campaigns in Marketing Pro?", "Reputation review survey request wasn't sent" (all on help.servicetitan.com)

## Sources
- G0LV9ySiFqo | 2022-11-04 | Marketing Pro Workshop: Email and SMS questions
- 7b4DKxHT-R8 | 2022-11-17 | Marketing Pro Workshop: Direct mail questions
- E3A5ZiC1G-w | 2024-11-07 | Optimize Your Email Campaigns Like a Pro
- EQP9swZmQT8 | 2024-11-08 | Direct Mail Targeting Like a Pro
- Y71BzxvdtXA | 2024-11-08 | Manage Your Reputation Like a Pro
- 87NErYPh4DA | 2024-11-07 | Unlock Google Ads Like a Pro
- GCXK6y8zWzs | 2026-05-18 | Launch a Marketing Campaign in Under 5 Minutes (Atlas)
- DX4HQoyi-OY | 2026-05-18 | The Hidden Revenue Sitting in Your Account (Atlas)
- Fg8SCDwoF6Q | 2026-05-18 | The 5 Campaigns Atlas Runs for You
- 8suaXQiuoqE | 2026-05-18 | Why Generic Email Blasts Are Costing You Jobs
- gz-xiP35Dpo | 2026-05-18 | One Platform, Five Channels
- anCchO1PS5M | 2026-05-18 | Why Marketing Pro with Atlas Works for the Trades
- e_FXqUTlgfw | 2026-05-19 | 3x More Booked Jobs with Marketing Pro (reel)
- 6h6hQyaEBNw | 2026-06-25 | Unlock Revenue Opportunities With Atlas and Marketing Pro (podcast)
- yepCMOYoPok | 2026-09-20 | What 15 Minutes With Atlas Gets You (reel)
- JI31gvSCiSg | 2026-09-10 | O'Shea Trades customer journey (podcast)
- a2vtHPWAjtM | 2026-03-19 | Spring Marketing Tactics (podcast)
- rUTlUMUFJa8 | 2026-11-25 | Release #83 Release Notes Overview
- qvrn1RGm5tA | 2025-10-30 | Marketing Pro and Scheduling Pro Automation Power Combo (podcast)
- SwiEIcyRNq0 | 2025-04-13 | Increase Tune-up Appointments Using Text and Email
- BmEod3eKfEE | 2025-09-07 | Tools Powering a plumbing company (reel)
- Sl5zMkT_NH0 | 2025-02-05 | SMS Marketing Like A Pro
- GQa32EPI2ds | 2025-02-20 | Track Calls and Campaigns for Marketing Success
- OZKwkGQOKCQ | 2023-07-27 | Direct Mail Marketing: Building Brand Equity (podcast)
- fkteNMEKzc8 | 2023-02-22 | Measure Your Marketing: DNI, Google Analytics, AdWords
- GG3XvWJOIJQ | 2022-11-21 | Marketing Pro Ads: Demystifying Attribution in PPC
- zNKobKPlzzw | 2022-11-13 | Diving into Google Ads Attribution
- YYLWdnn9oCw | 2022-11-06 | Build a Better Brand With Marketing Pro Reputation
- e077oAYTvXE | 2022-10-28 | Marketing Pro Reputation Management and a multi-branch company
- mrGDnKcyRtw | 2022-10-26 | Brand Your Brand Using Marketing Pro Email Templates
- uYr1YKtHjxE | 2022-11-10 | Level Up Your Template Design Skills
- 36qvuqqPefQ | 2022-05-23 | Should You Have an "Existing Customer" Campaign?
- lcp7PhL4Yro | 2022-03-30 | Expert Tips from a Marketing Pro (podcast)
- sH05ZEoKTvQ | 2021-09-01 | SMS Is Changing: What A2P 10DLC Means
- Lg2jSg3nOTg | 2022-11-02 | Learning the Basics of Google Ads 101
- le1CVsQ3NY4 | 2020-06-18 | Plumbers on ServiceTitan Marketing Pro

## Unverified or conflicting items
1. **Segments with Atlas** (**Create with Atlas**) comes only from the Release 83 video. No help article was found for the exact button or the enablement step, so check on screen. [V:rUTlUMUFJa8]
2. **Email Deliverability Check** carries a "Coming ST-83" banner in the article. The video describes it as part of that release. It is off by default and needs account configuration, so confirm it is live for you. [D][V:rUTlUMUFJa8]
3. **Packaging and plans.** One FAQ says Marketing Pro includes email, direct mail and reputation as one package; the v2 home page says to "add" Ads and Reputation. Release notes tag features "Pro Demand AI Max," and a customer reel says Atlas is in "Marketing Pro or Max." Ask your CSM what your contract includes and whether Atlas must be switched on. [D][V:yepCMOYoPok][V:6h6hQyaEBNw]
4. **SMS pricing** (7,500 included, about $0.018 after) and the registration approval time in the video ("up to about 14 business days") versus the article ("up to two weeks"). Pricing is from one 2024 workshop only; A2P fees from 2021 are dated. [V:Sl5zMkT_NH0][V:sH05ZEoKTvQ][D]
5. **Email attribution window.** The analytics article says an opened email followed by a call "within a specified number of days" is attributed, but gives no number or setting. The configurable **Marketing Attribution Window** is documented under Digital Ads (Marketing Pro Ads) and is about follow-up jobs. [D]
6. **Meta data-sharing names:** "Click ID only" (release notes) versus "Privacy-First Mode" (help article); and the release note lists only US and Canada. [D]
7. **Reviews by Technician "Review Rate"** is described as Total Jobs divided by Total Reviews, which looks inverted. Check against a sample report. [D]
8. **Direct mail menu paths and limits:** one article (older version) shows **Create a blank campaign** and a four-postcard sequence limit; the v2 article shows **Create Campaign > Pro Campaign**. Per-postcard price is not in the sources I read (a 2023 workshop mentioned about 65 cents each). [D][V:fkteNMEKzc8]
9. **Multi-touch attribution** exists as an article I did not read; 2022 videos say attribution was last-touch only. Marketing Pro Enterprise, the Autopilot Library (v2) article, tracking number articles, the campaign manager overview and several troubleshooting articles were not read in full.
10. **Vendor and customer numbers** (2x revenue, 3x jobs, 50% return on ad spend, 2.9x, 15% tune-ups booked in 24 hours, $140,000 from a postcard, $180,000 from 254 postcards) are self-reported or hand-picked and have no baseline.
11. **Screens** were not available for most 2026 videos; menu names in the Atlas and Release 83 sections come from narration plus the articles.
