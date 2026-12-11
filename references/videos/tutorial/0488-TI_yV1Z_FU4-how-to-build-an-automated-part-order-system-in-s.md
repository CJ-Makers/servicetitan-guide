# How To Build An Automated Part Order System In ServiceTitan Using Zapier

- **Link:** https://www.youtube.com/watch?v=TI_yV1Z_FU4
- **Uploaded:** 2020-08-11 · **Length:** 14:46 · **Views:** 9,858
- **Category:** Tutorial (Zapier automation) · **Rank:** #488 · **Tier:** P3
- **Speakers (as stated):** **(name omitted),** "the Blue Collar Nerd" cob").
- **How I watched it:** full transcript only (triage said VISUAL-LED with cue times from 0:50 to 13:21; frames could not be downloaded, so the click path follows his narration and no screens were checked). Uploader chapters (1:44 trigger, 7:45 customer ID, 12:26 refresh fields) are loosely aligned. The description links a pre-made Zap template (you must connect your own account) and two Zapier intro videos.
- **Age warning:** **Recorded early August 2020.** He says the **ServiceTitan Zapier app offered only the "Get Jobs" trigger and four actions** and that the **API would be reworked "sometime in 2021,"** so field names and options have very likely changed.
- **Caption quality:** machine-generated, clean (a few garbles: "zappier," "smarts man alive").

## Summary

A step-by-step build of a **three-step Zap:** when a technician fills in a **part-order form** (which applies a **"part needed" tag**) and the job changes status, **Zapier filters on the tag** and **creates a task in ServiceTitan Task Management** for the office to order the part. He also shows what happens when an **example job is incomplete** (a blank-field error) and how to **refresh and retest** it.

## What to take from it

- **Goal (0:01 to 0:52).** A tech in the field who needs a **special-order part** fills out a form, and an **office task is generated automatically.** Prerequisites: a Zapier account and a linked ServiceTitan account (separate videos). Name the Zap ("Part order task").
- **Step 1, trigger (0:52 to 2:58).** App **ServiceTitan,** trigger event **Get Jobs** (the only option then); choose the connected account; optional filters (**status, job type, campaign, business unit, technician, customer, location**). He leaves them blank because none filter by form. **Test trigger** pulls example jobs.
- **Step 2, filter (2:58 to 5:34).** Use **Filter by Zapier.** ServiceTitan **doesn't send form data** but **does send tag names,** so he sets up the form in ServiceTitan to **auto-apply a "part needed" tag,** and the filter is **"tag name text contains 'part'."** Warning: **any tag containing "part" will pass,** so be careful if you have several. You can add AND or OR conditions.
- **Step 3, action (5:34 to 10:42).** App **ServiceTitan,** action **"Create a task in task management"** (the other actions then: **create job note,** **create booking,** **create job attachment**). Fields:
  - **Task creator and assigned-to** (himself for the demo), **task name** ("Part needed for" plus the **customer name** pulled from step 1), and a **description** pointing the office to the part-order form on the job.
  - **Customer ID, job ID** (the field is just called **"ID"** because the trigger is Get Jobs) and **business unit ID,** all **numeric.**
  - **Task type, task source and task resolution** are chosen from the ones **already set up in ServiceTitan** (source: Zapier).
  - **Priority** high; **reported date** from the job's **completed-on** date; **due date** as **the Zap's run time plus 5 days** (use the "now" tag plus a **+5D** suffix).
  - He notes the payload has **many unnecessary and duplicate fields** and the API needs a new version.
- **Testing (10:42 to 13:16).** The first test **failed** because **reported date was blank** (the example job wasn't completed). Fix: **complete the job in ServiceTitan,** go back to step 1, **Load more** to fetch the changed job, then **refresh fields** in step 3 and retest; **the task appeared** in ServiceTitan's task management. Lesson: pick an example job that already has the data you're mapping. He calls this **"advanced."**
- **Turn it on (13:16 to 14:07).** Toggle the Zap on. Flow: **a job changes status in ServiceTitan, the filter keeps only jobs with the tag, and a task is created.**

## Timestamped walkthrough

- **0:01 Goal** · **0:52 Trigger** · **2:58 Filter by tag** · **5:34 Create-task action and field mapping** · **10:42 Test and error** · **12:25 Refresh fields** · **13:16 Verify and turn on**

## Numbers (speaker's)

- **3** steps; **4** ServiceTitan actions at the time; **+5 days** due date; new API expected "sometime in 2021."

## Tools and features mentioned

**Zapier** (trigger, Filter by Zapier, action, test and refresh fields), **ServiceTitan Get Jobs trigger,** **Create task in task management action,** **forms that auto-apply tags,** **Task Management** (type, source, resolution), **Zap template link.**

## Action checklist

1. **Build a form that applies a "part needed" tag.**
2. **Create a Zap:** trigger on jobs, **filter on the tag,** create a task.
3. **Set up task type, source and resolution** in ServiceTitan first.
4. **Test with a completed job** so date fields aren't blank.
5. **Keep tag names unique** so the filter doesn't over-match.
6. **Re-check the current Zapier app** for new triggers and field names.

## Caveats

- **Very dated** (August 2020, pre-API changes); screens weren't checked; the Zap fires on every status change of a tagged job, and he doesn't discuss preventing duplicate tasks (my observation, not his).

## Topic tags

servicetitan, tutorial, zapier, automation, task-management, forms, tags, parts-ordering, integration, 2020

## Value rating

**2 / 5.** The tag-as-trigger and task-creation pattern is still a handy idea, but the trigger, fields and API described are dated, and it's a long visual-led build.
