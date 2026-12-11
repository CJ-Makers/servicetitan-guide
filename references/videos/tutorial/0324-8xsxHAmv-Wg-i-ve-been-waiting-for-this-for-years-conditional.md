# I've Been Waiting For This For YEARS | Conditional Logic Forms

- **Link:** https://www.youtube.com/watch?v=8xsxHAmv-Wg
- **Uploaded:** 2022-07-26 · **Length:** 20:41 · **Views:** 8,281
- **Category:** Tutorial (Forms: building if/then "conditional logic" rules) · **Rank:** #324 · **Tier:** P2
- **Speakers (as stated):** (name omitted), "the Blue Collar Nerd". Chapters from the uploader.
- **How I watched it:** full transcript only. Triage said MIXED (a screen-demo video), and I could not download frames, so exact button positions and screen layouts were not seen; the speaker narrates each click, and the steps below follow his narration.
- **Age warning:** July 2022 (when conditional logic launched in Forms). The interface may have changed since.
- **Caption quality:** machine-generated and clean.

## Summary

A walkthrough of the **conditional logic** feature for ServiceTitan **Forms,** which lets a form **show or hide questions based on earlier answers** (if furnace equals yes, show the furnace questions). He shows a finished HVAC scope-of-work form, builds a **vehicle inspection form** rule by rule, and teaches two **troubleshooting traps:** the "is not equal to" trap and **rule order (hierarchy).** Pre-built conditional forms are available in **Titan Exchange.**

## What to take from it

- **What it does (0:50 to 3:28).** The demo HVAC scope-of-work form is long, but with logic a technician sees only relevant questions. For example: answering more than one system shows a reminder to fill out one form per system; choosing "condenser only" hides the indoor-unit question; choosing "attic" asks for attic opening dimensions; an 80% furnace asks about flue size and code, while a 90%+ condensing furnace asks about a PVC flue; "adding duct work" asks how many supplies and returns. Benefits: **cleaner forms, less clutter for the technician and the customer.**
- **How to build one (3:28 to 10:30), using a non-job vehicle inspection form.**
  1. **First build the form with every question for every situation,** including follow-ups (for example "was the oil issue resolved on site" under an oil pass or fail question).
  2. Click **"Add conditional logic"** at the top of the form.
  3. **Choose which questions show by default.** Everything starts checked; **uncheck** anything that should be hidden until a rule shows it (entire sections or individual questions). His result: **16 questions** visible by default. Use **preview** to check.
  4. **Add rules** ("if any or all conditions are met, then do these actions"):
     - Example: *if "fluid levels checked" equals yes, show the fluids section* (but leave the follow-up "was it resolved" questions hidden).
     - Example: *if oil level equals fail, show "was the oil issue resolved on site."* Make one rule per question.
     - A rule can **show or hide several things at once** (a failed washer fluid shows both "restored on site" and "suspected leak").
     - Use **"all" vs "any"** to decide whether every condition or just one triggers the actions.
- **Trap 1: "is not equal to" (10:30 to 12:47).** On a checkbox question about vehicle lights, a rule "if answer is not equal to *all lights pass*, show 'was the light repaired'" **also fires when the question is blank** (blank is technically "not equal"). **Fix:** add a second condition that the **question is filled.** Then test: hidden when blank or "all lights pass," shown when something failed. A separate rule shows a **text field** if "other" is chosen.
- **Required fields (12:47 to 13:33).** A question is required **only if it is both marked required and currently shown,** so hidden required questions never block submission.
- **Header text can be shown or hidden too (13:33 to 16:13).** He made an **"action required"** header plus a **notes-to-dispatcher** field appear if **any** of the "was it resolved" answers is **no,** using one rule with many conditions set to **"any."** Test every path that should trigger it ("a little tedious, but once it's done it's done"). Then **save and publish,** or **save as a draft.**
- **Trap 2: rule hierarchy (16:23 to 19:10).** A joke two-question demo form shows that **when rules conflict, the rule lower in the list wins.** You can **drag rules to reorder them.** If a form misbehaves with multiple rules touching the same item, check the order first.
- **Get pre-built forms (19:16 to 20:41).** The forms from the video (except the joke one) are in **Titan Exchange:** search settings for "Titan Exchange," search the library for **"conditional logic"** in the title, or browse the **ServiceTitan best practices network** (plus a separate network for **commercial best practices**).

## Timestamped walkthrough

- **0:01 Intro (his 2019 wishlist clip)** · **0:50 What conditional logic does (HVAC form demo)** · **3:28 Build a vehicle inspection form** · **4:15 Choose default-visible questions** · **5:57 First rule** · **8:05 More rules (show/hide several)** · **8:55 Checkbox question** · **10:30 Trap 1: "is not equal to"** · **12:46 "Other" option** · **13:09 Required fields** · **13:33 Action-required rule (any vs all)** · **16:13 Save, publish or draft** · **16:23 Trap 2: rule hierarchy** · **19:16 Get pre-built forms from Titan Exchange**

## Numbers (speaker's)

- **16** questions visible by default in the demo; **7** fluid-section questions in the first rule; rules are evaluated **top to bottom, with the lower rule winning.**

## Tools and features mentioned

ServiceTitan **Forms** (job and non-job forms), **conditional logic** editor (add rule, conditions, actions, preview, save and publish, save as draft), required fields, text and checkbox questions, **Titan Exchange** (ServiceTitan best practices network and commercial best practices network).

## Action checklist

1. **Build the full form first,** including every follow-up question.
2. **Uncheck the follow-ups** so only the essentials show by default.
3. **Add one rule per trigger question** (show the follow-up when the answer is "fail").
4. **For "is not equal to" rules, add a "question is filled" condition** so blank answers don't trigger it.
5. **Use "any" for catch-all alerts** (for example an "action required" header) and "all" when every condition must be true.
6. **Preview and test every path** before publishing.
7. **If behavior is wrong, check rule order** (lower wins).
8. **Pull ready-made forms from Titan Exchange** by searching "conditional logic."

## Caveats

- A 2022 feature demo; the editor's labels and layout may have changed. Screen details were not seen, only narrated. The vendor's own educator is presenting.

## Topic tags

tutorial, forms, conditional-logic, if-then-rules, rule-hierarchy, required-fields, vehicle-inspection, hvac-scope-of-work, titan-exchange, technician-experience, 2022

## Value rating

**4 / 5.** Concrete, well-sequenced instruction with two real gotchas (blank-answer trap and rule order) and a ready library of forms; dated to 2022 and not visually verified.
