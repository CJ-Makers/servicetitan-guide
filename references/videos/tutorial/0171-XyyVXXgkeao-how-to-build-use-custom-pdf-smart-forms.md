# How To Build & Use Custom PDF Smart Forms

- **Link:** https://www.youtube.com/watch?v=XyyVXXgkeao
- **Uploaded:** 2023-06-15 · **Length:** 12:20 · **Views:** 7,379
- **Category:** Tutorial (forms, PDF smart fields, custom proposals) · **Rank:** #171 · **Tier:** P2
- **Speakers (as stated):** **(name omitted)** ("the Blue Collar Nerd").
- **How I watched it:** transcript only (VISUAL-LED screen demo; frames not obtainable, so the code table below comes from his narration, not the knowledge-base article itself).
- **Age warning:** June 2023. Codes and limits are as he stated; verify against the current KB article ("Smart fields in PDF forms").

## Summary

How to turn **any PDF** (a city permit form or your own fancy sales proposal) into a **ServiceTitan PDF smart form** that **auto-fills from the job** by typing **short codes** into the PDF's fields. He compares **native forms vs. PDF forms**, builds a proposal in the free web editor **PDF Escape**, uploads it, and fills it from mobile and office.

## What to take from it

- **Native vs. PDF forms (0:02 to 2:36).**
  - **Native forms** (usually recommended): built for mobile, **conditional logic**, **photo uploads**, and **bulk export** of results to a spreadsheet; the downside is limited look and feel.
  - **PDF smart forms:** look **exactly as you design them**. Use when a **third party requires a specific form** (permit applications) or when you want a **custom aesthetic** (sales proposals).
  - **PDF limitations:** clunkier on mobile, **no photo uploads**, **no bulk export**, **no conditional logic**, static and more prone to user error.
- **Build it (2:44 to 7:17).**
  1. Get a **digital PDF** (scan paper forms).
  2. Open the KB article (**Help → search "PDF smart" → "Smart fields in PDF forms"**) with the **code table**.
  3. Open the PDF in an editor (any works; he uses **pdfescape.com**) and **add text form fields** wherever you want data.
  4. **Type the code into each field**: examples he named include **CN** (customer name), **LN** (location name), **LA** (location address), **TN** (tech name), **TP** (tech phone), **TE** (tech email) and **JD** (job date). Use Ctrl/Cmd-F in the KB table.
  5. **Estimate line items** use codes like **E1 i1n / E1 i1d / E1 i1p** (estimate 1, item 1 name, description, price) and **E1 t** for the **estimate total**.
  6. **Download under a new name.**
- **Hard limits (6:27 to 7:17).** The form is **finite**: the template supports **line items 1 through 18** only; an estimate with 19 items overflows. The codes point at **E1 (the first estimate)**, so the **sold option must be in the first position** on the job.
- **Upload (7:32 to 8:12).** **Settings → Forms → Add Form**, set **display on both office and technician side**, assign to **job and location**, **upload the PDF**, name it, save.
- **Mobile use (8:12 to 10:43).** Build and present an estimate (using a **proposal template**), sign and accept the chosen option, then **drag the sold estimate to the first position** (hamburger icon) so E1 matches. Open **Forms → PDF form → Edit** to see fields populated (the preview shows codes until you edit). Use **ink/pencil** for signatures, then **email** it; it's **attached to the job permanently**. **Mistake he admits:** he coded the total as **E1 p** instead of **E1 t**, so the price field still showed a code.
- **Office use (10:43 to 11:49).** On the job's **Files** tab, click **Create** on the form, fill in manual fields, **download** the new version, **upload it back** (it gets the "completed" tag), then print or email.
- **Extras.** He offers a **template link** and a **KB link** in the description, and points to videos on proposal templates and native-form conditional logic.

## Timestamped walkthrough

- **0:00 PDF vs. native forms** · **2:44 Building a PDF smart form** · **7:32 Uploading to ServiceTitan** · **8:12 Filling from mobile** · **10:43 Filling from the office** · **11:49 What to watch next**

## Numbers (speaker's)

- 18 line items maximum; E1 refers to the estimate in first position; no financial figures.

## Tools and features mentioned

ServiceTitan **forms** (native and PDF smart), the **Smart fields in PDF forms** KB article, a PDF editor (PDF Escape), proposal templates, estimates, job Files tab, mobile Forms.

## Action checklist

1. Use **native forms by default**; reserve PDF smart forms for **third-party forms and branded proposals**.
2. Pull the **code table** from the KB article and double-check each code (**E1 t** for total).
3. Remember the **18-item limit** and that **E1 means the first estimate**.
4. Train technicians to **move the sold option to the top** before opening the PDF.
5. Test on both **mobile and office** before rolling out.

## Caveats

- Codes quoted from narration; confirm against the KB article. The captions misspell his name and "Fusion"-type words; I used the clearest forms.
- A feature explained at the 2023 level; the interface may have changed.

## Topic tags

tutorial, forms, pdf-smart-forms, smart-fields, native-forms, proposals, permits, estimates, mobile, office, 2023

## Value rating

**4 / 5.** A clear, practical how-to with honest limitations; a niche feature, but valuable for permits and branded proposals.
