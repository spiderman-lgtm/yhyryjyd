---
name: app-review
description: Review a viaSocket plug (app) end to end — app details, API version, connection, competitor coverage (Zapier/Make/n8n), every action and trigger — using the team checklist in viasocket-review/. Use when the user gives one or more app names and asks to review, check, or audit them ("osuite.ai review karo", "ye 10 apps check karo").
---

# viaSocket App Review

Input: one app name, or a list of apps (multi-app mode).

## Before starting
1. Read `viasocket-review/APP-REVIEW-CHECKLIST.md` fully — this is the master checklist.
2. Read `viasocket-review/BUGS.md` — every known bug must be checked too.
3. Call the viaSocket `quickstart-viasocket-developer-hub` tool and read `knowledge-base/plug-review.md` and `knowledge-base/dh-workflow.md` (and the detail files a check needs).

## Process
Follow the checklist steps in order: Step 0 → Step 8.
- Read only by default. Never save, fix or publish without the user saying so.
- Dry run only read actions (GET, dropdowns, trigger samples). Write actions: code review only, unless the user allows one run.
- Find the app's official API docs yourself; never guess a version or endpoint.
- Competitor data: from public pages of Zapier, Make, n8n, Pipedream. If a page cannot be fetched, say so.
- Many actions (30+): review in batches of 3–5 and show the first batch before continuing.
- For a dry-run failure, say whether the code is wrong or the test account just has no data.

## Output
- Write the report in Hinglish, using `viasocket-review/REPORT-TEMPLATE.md`.
- Save it to `viasocket-review/reports/<app-slug>-<YYYY-MM-DD>.md`.
- Multi-app: one section per app plus the summary table (version mismatches up front).
- End by asking whether to apply fixes.

## After the review
New kind of mistake found? Add it to the checklist (tag `[Learned]`) and to `BUGS.md` → "Learned from reviews", so the next review catches it.
