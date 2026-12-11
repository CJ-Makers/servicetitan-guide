# ServiceTitan Virtual Agents: Simplify Before You Scale | Podcast Ep. 110 | Mastering ServiceTitan

- **Link:** https://www.youtube.com/watch?v=DFYCOnzDyh4
- **Uploaded:** 2026-10-15 · **Length:** 37:13 · **Views:** 367
- **Category:** Podcast, Mastering ServiceTitan (product) · **Rank:** #2 · **Tier:** P1
- **Speakers (as stated):** Josh (host); (name omitted), Senior Solutions Engineer / virtual agent account manager at ServiceTitan
- **How I watched it:** whole transcript, auto-captions (English, original track). Audio interview with no screen content.

## Summary

A practical guide to rolling out ServiceTitan Virtual Agents, which now means voice, SMS and web-chat agents. (name omitted) gives the four goals people set, a "Three Cs of Change" frame (channel, collaboration, customer base), a "Three Cs of prerequisites" (call forwarding, capacity, configuration), then walks through settings, knowledge base, escalation triggers, spam handling and the advice to start with one use case.

## What to take from it

- **Start with one use case, then scale.** Matt's advice for perfectionists: "simplify before you scale." 80% good is a fine start; the dashboard tells you what to fix (31:26 to 34:00).
- **Best first use case: overflow during the day**, if your phone system can forward on rules. Missed daytime calls are lost money, and it frees CSRs. Choose after-hours-only if your call center already answers about 99.9% of calls (33:31 to 34:22).
- **Four goals people have:** after-hours coverage, daytime overflow, emergency escalation to an on-call tech, and a receptionist-style front line that routes bookings, questions and transfers (2:35 to 4:41).
- **Three Cs of change:** *Channel* (voice, SMS, web chat; use what your customers already use), *Collaboration* (the agent takes routine maintenance bookings so CSRs handle permit, invoice and escalation work; the goal is not to replace people), *Customer base* (are your customers willing to talk to AI) (5:08 to 7:14).
- **Ask the team what is hardest** during the day. That finds your "leaky bucket" and builds buy-in (11:26 to 13:07).
- **Do not announce overflow in a negative way.** "Everybody's busy, sorry we couldn't take your call" frames it badly; "Hi, this is Matt, how can I help?" works. Check local and state laws on AI disclosure (13:58).
- **Remove "if you want a human, say human."** It prompts people to say human. Watch the dashboard for a high live-agent-request rate and revisit the intro (16:06).
- **IVR options:** let callers choose "press two to book with our new AI agent," or press one to book, two for accounting, three to leave a voicemail. An IVR also keeps spam bots out (14:24, 30:36).
- **Agents tell the truth** if asked "are you AI?" and then steer back to helping (14:49).
- **Voices:** about 14 to 15; the top ones are more to the point, the bottom ones more human. Play the samples and pick the one that fits your office (16:31).
- **Prerequisites:** call forwarding (works with almost any phone system if you can forward by rule; cell carriers can forward after hours); capacity in Adaptive Capacity (technician shifts and skills must be right, or the agent finds no slot); configuration (persona, opening message, questions, job types) (17:49 to 19:31).
- **Test capacity before go-live.** Try booking a job normally and use "get adaptive availability"; one customer had four plumbers but only one assigned to that job type, so everyone looked booked out. Do a test call with a test account and remove the test job from dispatch (21:13 to 22:30).
- **Configuration is mostly on/off settings:** Spanish, natural language fillers. Matt turns the "uh, um, like" setting off because agents overdo it (22:30).
- **Questions to ask the caller follow your job types.** Example: No AC or no heat split by equipment age 0 to 5, 6 to 10, 11+ so the right capacity or comfort advisor is used. Clean up stale job types first (23:20 to 24:38).
- **Knowledge base = FAQs.** Hours, weekend service, trades you cover and exceptions, answered the way you would train a CSR. For risky topics (membership upgrades) use an escalation trigger instead of putting data in the knowledge base (26:19 to 28:04).
- **Escalation = trigger plus path.** Triggers include live agent request, take a message, and custom keywords (commercial, tenant, property manager). Paths include forward to a cell, to accounting, or take a message. Matt tested a keyword ("bamboozle") and it transferred at once (28:29 to 30:36).
- **Don't forward everything to the owner's phone.** You control the path (29:20).
- **Workflows beyond booking:** parts arrival (tag the job and the agent contacts the customer to book), speed to lead for form leads (text, call and voicemail), moving up an appointment when a slot opens, and unsold-estimate follow-up (and booking once an estimate sells) (8:29 to 11:26).
- **Unsold-estimate flow** is called the most critical and most-requested one; everyone should have it on. "The fortune is in the follow-up" (10:11, 12:42).
- **Techs/CSRs can take over a text conversation** when they know the customer (11:26).
- **Pricing and onboarding:** mostly pay-as-you-go; you can set up yourself or book a demo; people usually get stuck on job types, questions and the knowledge base, and a live onboarding helps (34:47 to 35:37).
- **Data limit today:** the agent cannot directly read a customer's equipment age or membership. Matt says better membership controls and equipment awareness are on the roadmap, while keeping responses fast (25:03 to 25:53).

## Timestamped walkthrough

- **0:00 Intro.** (name omitted) joins to cover best practices. Virtual agent now means voice, SMS and web chat ("a new-age AI Clippy").
- **2:09 Goals.** Four scenarios (after hours, overflow, emergencies, receptionist).
- **5:08 Three Cs of change.** Channel, collaboration, customer base.
- **8:29 Workflow examples.** Parts arrival, speed to lead, move-up appointments, unsold estimates.
- **11:26 Where to start.** Find the leaky bucket; turn on unsold estimates; set the call tree.
- **13:33 Customer receptiveness.** How to introduce the agent, IVR framing, "are you AI?"
- **15:40 Testing intros and voices.** Dashboard of outcomes, voice choices.
- **17:22 Prerequisites.** Call forwarding, capacity, configuration.
- **22:30 Configuration deep dive.** On/off settings, job types and questions, knowledge base, escalation triggers, spam.
- **31:26 Advice for perfectionists.** Simplify before you scale; pick overflow or after-hours.
- **34:47 Next steps.** Self-serve or demo, Pantheon booth, contact options.

## Numbers and benchmarks (speaker's claims or examples)

- Example: 100 calls with a staff of 10 means about 90 calls waiting or missed (3:25).
- About 14 or 15 voices available (16:57).
- Example shop with 99.9% call acceptance: use after-hours only (33:57).
- Equipment-age buckets suggested for job types: 0 to 5, 6 to 10, 11+ years (23:20).

## Strategies and frameworks

- **Three Cs of change:** channel, collaboration, customer base.
- **Three Cs of readiness:** call forwarding, capacity, configuration.
- **Questions we ask them / questions they ask us:** tie the intake questions to job types; tie the FAQ to what a CSR would answer.
- **Trigger plus path** for escalation; use custom keyword triggers to keep work the agent should not book (commercial) away from it.
- **Simplify before you scale:** one use case, collect data, fix capacity gaps, then add use cases.

## Tools and things mentioned

ServiceTitan Virtual Agents (voice, SMS, web chat), Adaptive Capacity, Phones Pro, Contact Center Pro, RingCentral, IVR, chat-to-text, dashboard, Thumbtack and Angi leads, Pantheon booth. Links in the description: the Virtual Agent feature page.

## Action checklist

1. Pick one use case (overflow or after hours) and write down the goal.
2. Confirm you can forward calls by rule from your phone system.
3. Check technician shifts and skills in Adaptive Capacity, then test with "get adaptive availability."
4. Clean up job types and write the intake questions per job type.
5. Write a short FAQ for hours, coverage and exceptions.
6. Set escalation triggers (live agent, message, custom keywords) and decide where each one goes.
7. Pick a voice; remove "if you want a human, say human"; turn off filler words.
8. Make a test call, then review the dashboard after a week or two and tune.
9. Turn on unsold-estimate follow-up.

## Caveats

- Speaker is a ServiceTitan employee; features and roadmap items (membership and equipment awareness) are as of the episode date and may change.
- Auto-captions garbled names (host "the host," "mwbbserversignitign.com"); I used the description for (name omitted)'s title.
- No results data or pricing figures were shared.

## Topic tags

ai-virtual-agents, call-handling, overflow, after-hours, adaptive-capacity, escalation-triggers, knowledge-base, change-management, unsold-estimates, speed-to-lead

## Value rating

**4 / 5.** A clear implementation playbook with concrete settings; no metrics.
