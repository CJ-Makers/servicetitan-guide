# Webinar Recording: How to Protect your Mobile Devices W/ Blue Collar Nerd

- **Link:** https://www.youtube.com/watch?v=mh-gH6mgb8o
- **Uploaded:** 2020-12-09 · **Length:** 53:36 · **Views:** 1,511
- **Category:** Tutorial (webinar on mobile device management for company iPads and iPhones; not ServiceTitan product training) · **Rank:** #53 · **Tier:** P1
- **Speakers (as stated):** (name omitted), "Blue Collar Nerd" (YouTuber; runs operations at Comfort Control Inc, an Atlanta HVAC company; ServiceTitan consultant through Blue Collar Profits); moderator (name omitted) auel"), content marketing manager at ServiceTitan
- **How I watched it:** whole transcript (auto-captions, English) plus 18 frames on two contact sheets. The slides are a speaker intro, a "fair warning" joke, a "why it's worth it" list of MDM capabilities, "the most correct way", method 1 pros and cons, "the not very correct way", and "how to burn it down" (shared iCloud). The second sheet is only the Q&A slide with different webcams.
- **Age warning:** December 2020. Apple's business tools, names and prices have changed since (for example the volume purchasing program and Apple Business Manager are now under different branding); verify current steps with Apple and your MDM vendor. The reference sheet linked in the description was not reviewed.

## Summary

Why and how to put **mobile device management (MDM)** on company-owned Apple devices so technicians cannot misuse, lose or leak them. the presenter ranks three setup methods from "most correct" (Apple Business Manager plus a company Apple e-commerce store, so devices arrive pre-configured and cannot be un-enrolled) through "reasonably correct" (Apple Configurator, supervised mode, a Mac and a factory reset) to "not very correct" (plain MDM enrollment, losing most controls), and warns strongly against a **shared company iCloud account**. About half the video is audience Q&A, including crowd-sourced Android and pricing tips.

## What to take from it

- **Cost of unprotected devices (1:21 to 2:38):** a ServiceTitan colleague says a tablet "mysteriously disappeared" about once a month at a previous HVAC company; the presenter cites employee theft at about **$50 billion a year** to US businesses and a Verizon study in which **one in three organizations** reported a data compromise from a mobile device.
- **MDM setup is painful but worth it (4:04 to 5:48):** you will need Apple support and an MDM subscription; start early.
- **What MDM lets you do (5:48 to 11:49, slides):**
  - keep **control of company-owned devices** (without it a device is effectively the technician's);
  - **pre-install apps** (ServiceTitan, no iCloud account needed), and allow or block apps (his favorite block: **Netflix**, because it eats the data plan);
  - **disable personal hotspot** (a technician with no home internet used the company device for everything, which showed up as a huge data spike on the Verizon account);
  - **lock a company wallpaper** (a tech's iPad showed an astronaut drinking beer on the moon);
  - **locate or remotely lock** a lost device: location is the last check-in (about every minute) and **Lost mode** shows a message and bricks the device;
  - **enforce a passcode**; **pre-configure calendars** (put the on-call calendar into every default calendar app: "there's no more excuse"); **pre-configure Wi-Fi** (use a random office Wi-Fi password so personal devices stay off);
  - **troubleshoot remotely** and cut downtime.
- **Privacy (12:15 to 13:07):** MDM controls settings and restrictions, not employee texts, browsing history or private data, and that protects you against accusations.
- **Method 1, "most correct" (13:07 to 17:02, slide):** (1) create an **Apple Business Manager** account, (2) create a company **e-commerce store** and buy all devices there so Apple is sure the company owns them, (3) sign up for an MDM, (4) link the MDM to the Apple business account, (5) buy through that store. **Pros:** devices configure themselves out of the box (a Wi-Fi profile lets them reach the MDM), you can hand a sealed box to a technician, and **users cannot opt out**. **Cons:** biggest pain, you will have to call Apple's business department, and it **cannot be applied to devices you already own**.
- **Method 2, "reasonably correct" (17:02 to 19:10):** still use an Apple business account, but put devices into **supervised mode with Apple Configurator** (free, **Mac only**) and enroll them by QR code. **Pros:** less upfront work, works on **existing devices** (after a factory reset), same control. **Cons:** not ready out of the box, **users can uninstall the management profile** (you are alerted but cannot stop it; one tech did it to install Netflix), needs access to a Mac.
- **Method 3, "not very correct" (19:10 to 20:28, slide):** sign up for an MDM and enroll without supervised mode. Easy and no reset, but you lose restrictions, hotspot control, home screen layouts, wallpaper lock and app-removal control; you still pay full price.
- **"How to burn it down" (20:28 to 22:37, slide):** a **shared company iCloud account** spreads texts, photos and emails across every device; do not do it. If you skip MDM, give each technician their own personal iCloud account.
- **Q&A highlights (25:08 to 53:18):**
  - Remote uninstall and reinstall of a stuck app works; you need **app licenses through Apple's volume purchasing program** even for free apps, set up in the same business account.
  - Supervised mode (method 2) is the way to bring **existing** devices in (factory reset); Configurator alone gives no control without an MDM.
  - MDM removes the need for iCloud accounts on company devices; technicians may still sign into a personal iCloud for their own data.
  - **Android:** he is an Apple person, but MDM is available for Android, possibly built into **G Suite** (an attendee pointed to a vendor "M360"); mixed fleets need an MDM that supports both or two MDMs.
  - Vendors: he uses **SimpleMDM** (location services included) and has heard good things about **Jamf**; an attendee said Jamf only tracks location in Lost mode.
  - **Cost:** attendees said about **$2 to $4 per device** per month or year depending on size and plan; it scales per device, so there is no minimum.
  - Back up before a reset with iCloud, **iTunes** or an app such as "Transfer My Data".
  - Different **groups** for managers, field techs and consultants (his iPads have no App Store; iPhones allow personal apps within restrictions).
  - Devices can be bought without a SIM and added to an existing Verizon or AT&T plan.
  - You can enforce one passcode on all devices and (he is fairly sure, in supervised mode) remove a forgotten one remotely; pushing shared company contacts was **not available** in his MDM or Jamf at the time.
  - Ex-employee with an iCloud account you do not control: you can reset the device, but you may need Apple support to get it unlocked; avoid this setup.

## Timestamped walkthrough

- **1:21 Cost of unprotected devices.**
- **4:04 the presenter's warning; why MDM.**
- **5:48 What MDM can do (apps, hotspot, wallpaper, lost mode, calendars, Wi-Fi).**
- **12:15 Privacy limits.**
- **13:07 Method 1: Apple Business Manager and company store.**
- **17:02 Method 2: Apple Configurator, supervised mode.**
- **19:10 Method 3: plain enrollment.**
- **20:28 Shared iCloud ("burn it down").**
- **23:28 Q&A (about 30 minutes).**

## Numbers (speakers')

- Employee theft about $50B a year; one in three organizations reported a mobile data compromise (Verizon study, as quoted).
- MDM roughly $2 to $4 per device (attendee).
- Location pings about once a minute; Lost mode needs MDM, not just location.
- A company with about 200 devices asked about cost-efficient options (no figure given).

## Tools and features mentioned

MDM (SimpleMDM, Jamf), Apple Business Manager and company e-commerce store, Apple Configurator, supervised mode, Lost mode, volume purchasing (VPP) app licenses, iCloud accounts, iTunes backup, G Suite device management, Verizon plan, a reference sheet (Google Doc) and ServiceTitan on iPads.

## Action checklist

1. Decide your method: new devices through an Apple business account and company store; existing devices via Configurator in supervised mode.
2. Choose an MDM that supports every device type you own; budget a few dollars per device.
3. Create device groups (field, manager, iPad, iPhone) with restrictions, wallpaper, hotspot off, passcode, on-call calendar and Wi-Fi profile.
4. Buy app licenses through the volume program; pre-install ServiceTitan.
5. Never use a shared company iCloud account; let technicians keep personal ones for their own data.
6. Test Lost mode and remote app reinstall before you need them.
7. Start before you have 100 devices.

## Caveats

- Recorded in December 2020 and Apple-only; many product names and the Apple business flow have changed. Android advice is second-hand.
- A vendor-hosted webinar with a ServiceTitan consultant; the ServiceTitan pitch at the end is not related to MDM.
- Some answers are admitted uncertainty ("don't quote me", "fairly confident").
- Captions garble names ("koberger", "Jam F", "Mass 360"); I used the most likely spellings.

## Topic tags

mdm, mobile-device-management, apple-business-manager, apple-configurator, supervised-mode, iphone-ipad, security, lost-mode, icloud, hotspot, technician-devices, android, blue-collar-nerd, 2020

## Value rating

**3 / 5.** A practical, entertaining explanation of why and how to manage company iPads, with good Q&A; 2020-era, Apple-only, and not about ServiceTitan features.
