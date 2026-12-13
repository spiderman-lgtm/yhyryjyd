# Review Report — VeritaHire (veritahire.com)
- Date: 2026-12-13 · Plug: https://flow.viasocket.com/developer/4160/plugin/rowjvo8ls1wx · Result: **Rejected** · Round: 1
- Docs: https://veritahire.com/developers/docs/ · Spec: https://veritahire.com/openapi.json (OpenAPI 3.1, v1.0.0, the only version)
- Dry run: 14 of 15 actions pass. The one failure (Get Hiring Benchmark, 422) came from test data: the test job's role is not covered.

## Bug list (24 bugs: P0 1 · P1 6 · P2 11 · P3 6)

| # | Sev | Where | Bug | Fix |
|---|---|---|---|---|
| 1 | P0 | Connection V1 (API key) → label | The connection label shows the API key (`API Key: vh_******359`). A secret, even masked, must never be the label. | Label from `/api/v1/balance.php` → `plan`, or a static "VeritaHire Feed". |
| 2 | P1 | Connection V1 → testCode | Sets the `X-API-Key` header itself, although `authenticationpaths` already injects it. | Remove the header. |
| 3 | P1 | Connection V1 → testCode | No `try/catch`. | Wrap in `try { … } catch (error) { throw error; }`. |
| 4 | P1 | Plug | No triggers. The feed has a `since`/`after` cursor and a free `closed.php`, so polling triggers are possible. | Build the triggers listed below. |
| 5 | P1 | Plug → publish | Published Public with "published without dry run: skipped by the developer". | Publish only after a dry run. This review's dry run passes. |
| 6 | P1 | Get Hiring Benchmark → output | The first call often returns `status: "building"` with `retry_after_seconds: 60`. The action doesn't say so, so the automation passes on incomplete data. [Own] | Explain this in the description and help: add a 60-second Delay, then run again. |
| 7 | P1 | Get Hiring Benchmark → form | The help doesn't list the covered roles, so other roles fail with 422. | Add the covered-role list to the help. |
| 8 | P2 | Search Live Jobs → code | `throw 'Enter What or Where.'` is an invented rule. The API works with neither (live 200). | Remove the throw. |
| 9 | P2 | Get Hiring Benchmark → Job ID | The help doesn't say where the ID comes from (Bug-1). | "You can get it from Search Live Jobs or Search Verified Jobs." |
| 10 | P2 | Get Hiring Benchmark → form | Three lookup methods are shown together. | Add a "Find By" dropdown with visibility conditions. |
| 11 | P2 | List Hiring Velocity → form | The fields of two modes are shown together. | Add a "Mode" dropdown with visibility conditions. |
| 12 | P2 | List Verified Jobs → Remote | Has an option "Remote flag 0"; the docs define only `1`. | Make it a boolean "Remote Only". |
| 13 | P2 | List Verified Jobs → Category help | `public_affairs` and `data_or_analytics` are missing. | Add both, plus "and more". |
| 14 | P2 | Since / From / To / Date fields | Typed as `string`, not date. | Use the date type and format the value in code. |
| 15 | P2 | Get Hiring Signals → sample | Sample keys differ from the real output. | Save the dry-run output as the sample. |
| 16 | P2 | Hiring Market / Openings Index / Hiring Signals → sample | Guessed samples (zeros, "sample shape" text). | Save the real dry-run output. |
| 17 | P2 | Search Verified Jobs → cost | Each run can spend 100 credits, and there is no Limit field. [Own] | Add a Limit field (default 25) and put the credit cost in the help. |
| 18 | P2 | Get Verified Job / Get Employer | An unknown ID doesn't return `{found:false}`. [Own, not confirmed live] | Return `{found:false}` on an empty result. |
| 19 | P3 | Get Hiring Benchmark → sample | `viasocket_help` and a made-up `status: "ready"`. | Save the real output without `viasocket_help`. |
| 20 | P3 | List Closed Jobs → Response Fields | The response has only 3 keys, so the field isn't needed. | Remove the field. |
| 21 | P3 | 5 List/Search actions → Response Fields | The field sits mid-form. | Move it to the bottom. |
| 22 | P3 | Connection V1 → API key help | The key page link isn't clickable. | Use a real link. |
| 23 | P3 | Connection V2 (NoAuth) → label | The label shows the raw expression `context.authData`. | Use a static label: "Free (no key)". |
| 24 | P3 | Check Job Status → form | The live API also accepts `employer` + `title` (+ `city`, `state`), which the plug lacks. [Own] | Add optional Employer and Title fields. |

## Full change list (exact changes)

### Connection V1 — API key (`rowo1hws961h`)
1. **Label** (bug 1):
   - `connectionlabelkey`: `Plan`
   - `connectionlabelvalue`: `plan`, read from the test response.
   - Or use a static label: "VeritaHire Feed".
   - Remove `context.authData.api_key` from the label.
2. **testCode** (bugs 2, 3):
   ```js
   try {
     const response = await axios.get('https://veritahire.com/api/v1/balance.php');
     return response?.data;
   } catch (error) {
     throw error;
   }
   ```
3. **API Key help** (bug 22):
   `Create a free trial key (2,000 credits) at <a href="https://veritahire.com/developers/">veritahire.com/developers</a> and paste the vh_ key here. Only the Verified Jobs Feed actions need it.`

### Connection V2 — NoAuth (`row56ymd81ds`)
4. **Label** (bug 23): a static label "Free (no key)" in place of `context.authData`.

### Search Live Jobs (`rowz418nkm3f`)
5. **Code** (bug 8): delete the line `if (!what && !where) throw new Error('Enter What or Where.');`.
6. **Help text** (bug 8):
   - What: "Leave What and Where empty for the newest jobs nationwide."
   - Remove "Enter What or Where." from the What and Where help.
7. **Layout** (bug 21): move `response_fields` to the last position, after `page`.

### Get Hiring Benchmark (`rowk46wvwocz`)
8. **Find By dropdown** (bug 10):
   - Add `find_by` with options `job_url` / `job_id` / `employer_title`.
   - Show Job URL only for `job_url`, Job ID only for `job_id`, and Employer + Title (+ City, State) only for `employer_title`.
   - Mark the visible fields required.
9. **Job ID help** (bug 9): "Enter the VeritaHire job ID (122774941). You can get it from Search Live Jobs or Search Verified Jobs."
10. **Description** (bugs 6, 7): "Returns a posted-pay benchmark and how many employers are hiring this role. Covers US healthcare, finance, IT, engineering, science, HR, legal, marketing, sales, customer service, admin, operations and logistics, skilled trades, retail and food, and education roles; other roles return an error. The first call can return status `building` with `retry_after_seconds`: add a Delay step for that many seconds and run it again."
11. **Sample** (bug 19): run the action on a covered job (e.g. job 126652792), save that output, and remove `viasocket_help`.

### Get Hiring Market (`row1gyfmoo4r`)
12. **Sample** (bug 16): save the dry-run output. Its keys include `what_this_is`, `occupation`, `place`, `data_through`, `live_postings`, `employers_hiring`, `largest_10_employers_share_pct`, `posted_pay`, `employment_type_pct`, `page`, `full_report` and `source`.

### Get Hiring Signals (`rowz1sp4r1x0`)
13. **Sample** (bug 15): save the dry-run output. It uses `reposts_last_30_days` (not `reposts`) and includes `full_list` and `source`.

### Get Job Openings Index (`rowfz1dd5ris`)
14. **Sample** (bug 16): save the dry-run output in place of the "Index sample shape." placeholder.

### List Verified Jobs (`rowocrtx5qru`)
15. **Remote** (bug 12):
    - Change the field to type `boolean`, label "Remote Only", options Yes/No.
    - Code: `remote: remote ? 1 : undefined`.
16. **Category help** (bug 13): add `public_affairs`, `data_or_analytics` and "and more".
17. **Since** (bug 14): type `date`, sent as `YYYY-MM-DD`.
18. **Layout** (bug 21): move `response_fields` to the last position.

### Search Verified Jobs (`rowvfbfy7k4c`)
19. **Limit** (bug 17):
    - First confirm live that `limit` works in search mode.
    - If it does, add a `limit` number field (help: "Rows per page, 1-500. Each job returned costs 1 credit.") and pass it in params.
20. **Layout** (bug 21): move `response_fields` to the last position.

### Get Verified Job (`rowojry4vq3h`) and Get Employer (`rowcjorrperi`)
21. **Not found** (bug 18): after the call, add:
    `if (!response?.data?.data?.length) return { found: false };`

### List Closed Jobs (`rowk9oun17kb`)
22. **Response Fields** (bug 20): remove `response_fields` and its code. The response has only 3 keys.
23. **Since** (bug 14): use the date type and send `YYYY-MM-DD` or `YYYY-MM-DDTHH:MM:SS` UTC.

### List Hiring Velocity (`rowpxtnpj44u`)
24. **Mode** (bug 11):
    - Add a `mode` dropdown: Employer Series / One Day.
    - Employer Series shows `employer_id` (required), `from` and `to`.
    - One Day shows `date` (required), `limit` and `after`.
25. **Date fields** (bug 14): `from`, `to` and `date` become date type.
26. **Layout** (bug 21): move `response_fields` to the last position.

### List Employers (`row2ga1sv7cj`)
27. **Layout** (bug 21): move `response_fields` to the last position.

### Check Job Status (`rown5tam1ysv`)
28. **Optional fields** (bug 24): add optional `employer` and `title` fields, with the help "Use with Title / Employer when you don't have a URL or ID." Pass both in params.

### New actions and triggers
| # | Name | Type | Priority | Endpoint | Fields |
|---|---|---|---|---|---|
| 29 | New Verified Job | Trigger (scheduled) | High | GET /api/v1/jobs.php | state, category, remote, employer_id, posting_kind; poll with `since` = window start, page with `after` |
| 30 | Job Closed or Reopened | Trigger (scheduled) | High | GET /api/v1/closed.php (free, no credits) | none; `since` = last `as_of`, page with `after` |
| 31 | Job Status Changed | Trigger (scheduled) | Medium | GET /api/job-status.php (free) | job_url or job_id |
| 32 | Create Job Alert | Action (POST) | Medium | POST /api/jobs-save.php | email (required), what, where, radius_miles, employment_type, remote_only; help: "Sends daily job emails to this address. Use only with the person's consent." |
| 33 | List Hiring Signals (Feed) | Action | Medium | GET /api/v1/signals.php (keyed; not in the spec, confirm params) | state, industry, min_pay |
| 34 | Request Full Hiring Report | Action (POST) | Low | POST /api/benchmark-claim.php | email (required), job_url, job_id, employer, title, city, state; same consent warning |

### Process
35. Publish only after the dry run passes (bug 5). Run keyed actions 1-2 per dry-run call, because `CAP_STOP` is a platform limit.

## Unverified
- Make.com returns 403 (bot protection), so check it manually. Zapier, n8n and Pipedream return 404, so the app isn't listed there.
- It isn't confirmed whether the list filters apply in search mode on Search Verified Jobs.
- Bug 18 (exact response for an unknown ID) was not run live, to save credits.

## Dry run
| Action | Result | Note |
|---|---|---|
| Search Live Jobs, Get Job, Check Job Status, Get Hiring Market, Get Hiring Signals, Get Job Openings Index | Pass | |
| Get Hiring Benchmark | Fail → DATA | 422: veterinarian is not a covered role; a covered job returns `building` |
| Get Key Balance, List Verified Jobs, Search Verified Jobs, List Hiring Velocity, Get Employer | Pass | |
| Get Verified Job, List Closed Jobs, List Employers | Pass (run alone) | `CAP_STOP` in batches (viaSocket platform limit, not a plug bug) |

## What is right
- Clean code: one try/catch, `_.omitBy`, no wrappers, no auth headers in actions, and List actions return `{data, message}`.
- Get Job returns `{found:false}` on a 404.
- Field names and enums match the docs. The help gives limits and defaults.
- Employer ID is not a dynamic dropdown. That is correct, because List Employers bills credits per row.
- Categories and names are right. The logo is official, and the description and tags are filled.

## Score
| Check | Score | Check | Score |
|---|---|---|---|
| 1 Error handling | 95 | 12 Action design | 85 |
| 4 Auth | 80 | 14/15 Triggers | 0 (none) |
| 5 Matches docs | 90 | 16 Output & sample | 60 |
| 6/7 Fields | 88 | 18 Dry run | 100 |
| 11 Dropdowns | 88 | 19 Layout | 80 |
| 20 Field text | 85 | 21 Connection | 40 (P0 label) |
| M4 Publish | 70 | M3 Competitor | N/A |

**Rejected** because of the connection (P0 label), outputs and samples, and the missing triggers.
