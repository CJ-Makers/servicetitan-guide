# ServiceTitan Guide (a Claude skill)

Ask Claude anything about ServiceTitan ("how do I lock the price on a sold estimate?", "set up Dispatch Pro", "why don't my QuickBooks exports match?", "what changed in the last release?") and get the exact steps, what to turn on first, who has to enable it, and where the official article is.

## What is inside

- **25 step-by-step product guides** (estimates, price book, memberships, booking, dispatch, the Field mobile app, invoicing and payments, accounting, job costing, payroll, inventory, reports, Titan Advisor, Marketing Pro, call tracking, Contact Center Pro, AI and virtual agents, CRM, customer communication, Pro products, commercial and construction, roofing, integrations, setup and permissions, and a product map and glossary).
- **8 business playbooks** (hiring, training, leadership, sales and pricing, marketing, customer experience, finance and exit, operations and AI adoption).
- **A release timeline** from 2015 to the newest release.
- **About 1,300 video write-ups**, one per ServiceTitan YouTube video, so no detail is lost.
- **A map of about 19,000 official help-center articles** for looking up anything the guides do not cover.

Every procedure says whether it was confirmed in an official help article or comes from a video, and each guide lists what could not be verified.

## It checks for ServiceTitan updates first

Each time it is used, the skill runs a small script that reads ServiceTitan's public Release Notes page, its bug-fix log, its help-center index and its YouTube feed, and compares them with what the skill knows. If there is a new release or new material, it tells you and follows `UPDATING.md` to update itself before answering (when it is allowed to edit its own files), or at least reads the new release notes and uses them. Nothing is sent about you or your account, and it never logs in to ServiceTitan.

## Install

**Claude Code** (terminal, desktop app or IDE):

```bash
git clone https://github.com/CJ-Makers/servicetitan-guide.git ~/.claude/skills/servicetitan-guide
```

Then ask a ServiceTitan question. To use it in one project only, clone it into that project's `.claude/skills/` folder instead.

**Claude apps** (claude.ai and the desktop app's chat):

1. Download `servicetitan-guide.zip` from the [latest release](https://github.com/CJ-Makers/servicetitan-guide/releases/latest).
2. In Claude, open Settings > Capabilities, make sure code execution is on, and upload the zip under Skills.

If code execution cannot reach the internet, the skill does its update check with Claude's web tools instead, or answers from the bundled guides and says how current they are.

Requirements: Python 3 (standard library only). Internet access is needed for the update check and for reading the live help center; everything else works offline.

## Getting new versions

The skill keeps itself current with ServiceTitan on its own (above). When an improved version of the skill itself is published here, the same check tells you. To install it:

- **Claude Code:** `git -C ~/.claude/skills/servicetitan-guide pull`
- **Claude apps:** download the new zip from the latest release and upload it again.

## Good to know

- This skill is not made or endorsed by ServiceTitan. It is built from ServiceTitan's public YouTube videos and public help center. Features, menus and packaging change often and differ by account, plan and industry; when in doubt, the live help article, ServiceTitan Support or your Customer Success Manager is the authority.
- Benchmarks and results quoted from videos are what speakers reported, not guarantees.
- Speaker, customer and employee names were removed from all material, and business cities were reduced to the state. Company names are kept.
