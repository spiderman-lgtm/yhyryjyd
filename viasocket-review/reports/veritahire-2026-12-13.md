# Review Report — VeritaHire (veritahire.com)
- Date: 2026-12-13 · Plug: https://flow.viasocket.com/developer/4160/plugin/rowjvo8ls1wx · Result: **Rejected** · Round: 1
- Docs: https://veritahire.com/developers/docs/ · Spec: https://veritahire.com/openapi.json (OpenAPI 3.1, v1.0.0 — only version)

## Bug list (24 bugs: P0 1 · P1 6 · P2 11 · P3 6)

| # | Sev | Kahan | Bug | Fix |
|---|---|---|---|---|
| 1 | P0 | Connection V1 (API key) → label | Connection label = API key (`API Key: vh_******359`). Secret (masked bhi) label mein nahi (C10, T-F4) | `connectionlabelkey/value` → `/api/v1/balance.php` ka `plan` (jaise "free trial credits") ya static "VeritaHire Feed"; key kabhi nahi |
| 2 | P1 | Connection V1 → testCode | `X-API-Key` header khud set karta hai jabki `authenticationpaths` already inject karta hai (C8, T-D7) | Header hatao: `axios.get('https://veritahire.com/api/v1/balance.php')` |
| 3 | P1 | Connection V1 → testCode | `try/catch` nahi (C8) | `try { … return response?.data; } catch (error) { throw error; }` |
| 4 | P1 | Plug | Trigger 0. Feed mein `since`/`after` cursor aur free `closed.php` hai — polling triggers ban sakte hain (A8, T-G1) | Triggers banao (neeche list) |
| 5 | P1 | Plug → publish | Plug Public publish hua "published without dry run: skipped by the developer" (M4, T-H5) | Aage se dry run ke baad publish; is review ka dry run pass hai (neeche) |
| 6 | P1 | Get Hiring Benchmark → output | Pehli call aksar `status: "building"` + `retry_after_seconds: 60` deti hai (report bann rahi). Action ye nahi batata, automation adhoora data aage bhejta hai [Own] | Description/help mein likho: status `building` aaye to Delay 60s ke baad dobara chalao; ya `status` ke saath clear `message` |
| 7 | P1 | Get Hiring Benchmark → form | Kaunse roles covered hain ye help mein nahi → non-covered role (jaise veterinarian) par 422 (dry run mein yahi fail hua) (T-C4) | Help: "Covers healthcare, finance, IT, engineering, science, HR, legal, marketing, sales, customer service, admin, operations, skilled trades, retail/food, education roles." |
| 8 | P2 | Search Live Jobs → code | `throw 'Enter What or Where.'` — API dono ke bina bhi chalti hai (live 200, latest jobs deti hai). Banaya hua rule (T-A3) | Throw hatao; help: "Leave both empty for the newest jobs nationwide." |
| 9 | P2 | Get Hiring Benchmark → Job ID | Help mein ID ka source nahi (Bug-1) | "…You can get it from Search Live Jobs or Search Verified Jobs." |
| 10 | P2 | Get Hiring Benchmark → form | `job_url` / `job_id` / `employer+title` teen tareeke ek saath dikhte hain (T-A4) | "Find By" dropdown (Job URL / Job ID / Employer & Title) + visibility conditions |
| 11 | P2 | List Hiring Velocity → form | Do modes (employer series: from/to · ek din: date/limit/after) ek saath; help "works only with…" se samjhana pad raha hai (T-A4, T-A5) | "Mode" dropdown (Employer Series / One Day) + visibility |
| 12 | P2 | List Verified Jobs → Remote | Option "Remote flag 0" — docs sirf `1` define karte hain; 0 ka matlab clear nahi (T-A6) | Boolean "Remote Only" (true → 1, false → bhejo mat) |
| 13 | P2 | List Verified Jobs → Category help | Docs list mein `public_affairs`, `data_or_analytics` bhi hain, help mein missing (T-A6) | Help mein dono jodo (docs "…" bhi kehta hai → "and more") |
| 14 | P2 | List Verified Jobs → Since · List Closed Jobs → Since · List Hiring Velocity → From/To/Date | Date fields `string` type; date picker/format conversion nahi (T-D9) | Date type field + code mein `YYYY-MM-DD` (Closed: `YYYY-MM-DDTHH:MM:SS` UTC) |
| 15 | P2 | Get Hiring Signals → sample | Sample keys real output se alag: sample `reposts`, real `reposts_last_30_days`; `full_list`, `source` missing (H sample, T-G4) | Dry run output se sample save karo |
| 16 | P2 | Get Hiring Market · Get Job Openings Index · Hiring Signals → sample | Sample andaze ke (zeros, "sample shape" text); real keys (`what_this_is`, `largest_10_employers_share_pct`, `page`, `full_report`, `source` …) missing (H sample) | Real dry-run output se sample |
| 17 | P2 | Search Verified Jobs → cost | Har run 100 rows = **100 credits** tak; Limit field nahi [Own] | Docs `limit` (1-500) search par bhi chalta hai ya nahi live confirm karo; chale to Limit field (default 25) + help mein credit cost |
| 18 | P2 | Get Verified Job · Get Employer → not found | Galat id par `{data: [], count: 0}` as-is jaata hai, `{found:false}` nahi (F1 Get rule) [Own, Unverified live] | `if (!response?.data?.data?.length) return { found: false };` |
| 19 | P3 | Get Hiring Benchmark → sample | Action sample mein `viasocket_help` ("Sample shape only.") + `status: "ready"` banaya hua (H sample) | Real output, `viasocket_help` hatao |
| 20 | P3 | List Closed Jobs → Response Fields | Response mein sirf 3 keys (`job_id, event, at`) — Response Fields ki zarurat nahi (T-B10) | Field hatao |
| 21 | P3 | Search Live Jobs, List Verified Jobs, Search Verified Jobs, List Employers, List Hiring Velocity → Response Fields | Response Fields form ke beech mein (limit/after/page se pehle), neeche nahi (T-B10) | Sabse neeche le jao |
| 22 | P3 | Connection V1 → API key help | Key page ka link clickable nahi (plain text "veritahire.com/developers") (C12, T-C6) | `<a href="https://veritahire.com/developers/">veritahire.com/developers</a>` |
| 23 | P3 | Connection V2 (NoAuth) → label | `connectionlabelvalue = context.authData` raw expression (T-F4) | Static label "Free (no key)" |
| 24 | P3 | Check Job Status → form | Live API `employer + title (+ city, state)` bhi leti hai (error message mein), docs/plug mein nahi [Own, DOCS] | Optional "Employer" + "Title" fields (ya docs owner ko batao) |

### Missing actions/triggers (banane hain)
| Naam | Type | Priority | Reason | API endpoint | Competitor mein? |
|---|---|---|---|---|---|
| New Verified Job | Trigger (scheduled) | High | Feed ka main use case — naye jobs Sheet/CRM/Slack mein. `since` + `after` cursor | GET /api/v1/jobs.php | Nahi (app kisi competitor par nahi) |
| Job Closed or Reopened | Trigger (scheduled) | High | Free (credits nahi lagte), har ghante check; job board sync ke liye zaroori | GET /api/v1/closed.php | Nahi |
| Job Status Changed (watched job) | Trigger (scheduled) | Medium | Ek job URL/ID ko watch karo, closed hote hi alert; free endpoint | GET /api/job-status.php | Nahi |
| List Hiring Signals (Feed) | Action | Medium | Row-level stuck/repost list (free view ka full version); docs ka hiring-signals description isko naam deta hai, live 401 no_key = endpoint hai | GET /api/v1/signals.php (spec mein nahi → params docs se confirm) | Nahi |
| Request Full Hiring Report | Action (POST) | Low | Hiring manager ko full report email; `aiContext` ne "third party email" bol kar skip kiya — user apna email deta hai, valid use case | POST /api/benchmark-claim.php | Nahi |
| Create Job Alert | Action (POST) | Low | Daily job email ke liye search save | POST /api/jobs-save.php | Nahi |

### Unverified (check nahi ho paya)
- Make.com 403 (bot protection) → manually check. Zapier/n8n/Pipedream 404 = app wahan nahi.
- Search Verified Jobs par list filters (`state`, `category`, `employer_id`…) search mode mein lagte hain ya nahi — docs clear nahi.
- Get Verified Job / Get Employer galat id par exact response (bug 18) — credits bachane ke liye live nahi chalaya.

## 1. Plug state
Audience Public · status published · verified · Actions 15 (sab published, V1) · Triggers 0 · Docs endpoints 15 (13 GET + 2 POST) + 1 undocumented (`signals.php`) · Connections: V1 API key (8 feed actions), V2 NoAuth (7 free actions).

## 2. Version check
| Part | Used | Latest | Status |
|---|---|---|---|
| API | v1 / OpenAPI 1.0.0 | 1.0.0 | OK |
| Base URL | https://veritahire.com | same | OK |

## 3. Competitor coverage
| | viaSocket | Zapier | Make | n8n | Pipedream |
|---|---|---|---|---|---|
| VeritaHire | 15 actions | 404 | 403 (check manually) | 404 | 404 |

## 4. Dry run (connection: test API key + NoAuth)
| Action | Result | Note |
|---|---|---|
| Search Live Jobs | Pass | |
| Get Job | Pass | |
| Check Job Status | Pass | |
| Get Hiring Benchmark | Fail → DATA | 422: test job (veterinarian) covered role nahi; covered job par live `building` (bug 6, 7) |
| Get Hiring Market | Pass | sample keys alag |
| Get Hiring Signals | Pass | sample keys alag |
| Get Job Openings Index | Pass | |
| Get Key Balance | Pass | |
| List Verified Jobs | Pass | |
| Search Verified Jobs | Pass | |
| Get Verified Job | Pass (akele) | batch mein `CAP_STOP` |
| List Closed Jobs | Pass (akele) | batch mein `CAP_STOP` |
| List Hiring Velocity | Pass | |
| List Employers | Pass | batch mein `CAP_STOP` |
| Get Employer | Pass | |

`CAP_STOP` (400, 20–200 ms, viaSocket `filterCredentials` se) = plug ka bug nahi: ek dry run mein 2-3 se zyada key wale calls par platform rok deta hai. Har action akele chalane par pass.

## 5. Jo sahi hai
- Code clean: ek try/catch, `_.omitBy`, wrapper nahi, auth header actions mein nahi, List actions `{data, message}`.
- Get Job 404 → `{found:false}`.
- Fields docs se match (naam, enums: radius, sort, employment_type, size, org_kind, posting_kind), limits/defaults help mein.
- Employer ID dynamic dropdown **nahi** banaya — sahi, kyunki List Employers har row ka credit leta hai [Own].
- Category GET/Search/List sahi, naam Verb + Object, logo official (200), description/tags bhare.

## 6. Score
| Check | Score | Check | Score |
|---|---|---|---|
| 1 Error handling | 95 | 12 Action design | 85 |
| 4 Auth | 80 | 14/15 Triggers | 0 (none) |
| 5 Matches docs | 90 | 16 Output & sample | 60 |
| 6/7 Fields | 88 | 18 Dry run | 100 (pass) |
| 11 Dropdowns | 88 | 19 Layout | 80 |
| 20 Field text | 85 | 21 Connection | 40 (P0 label) |
| M3 Competitor | N/A | M4 Publish | 70 |

**Rejected** — Connection (P0 label), Output/sample, Triggers.

## 7. Next step
Fix karun (draft par)? Publish sirf aapke kehne par.
