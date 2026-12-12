# viaSocket App Review Checklist (Master)

Ye file har app review ka base hai. Isme 3 cheezein mili hui hain:
1. Manual review process (team ka apna) — **[Manual]**
2. viaSocket ki `knowledge-base/plug-review.md` ke 22 checks — **[#1–#22]**
3. Pichle reviews se seekhi galtiyan (jaise OSuite) — **[Learned]**

Detailed rules in viaSocket guides mein hain (quickstart-viasocket-developer-hub se fetch karo):
`knowledge-base/plug-review.md`, `knowledge-base/dh-workflow.md`, `skills/SKILL-ACTION.md`,
`code-runtime.md`, `input-fields.md`, `actions.md`, `triggers.md`, `connections.md`.
Note: `dh-review-agent.md` abhi 404 hai.

## Severity
| Tag | Matlab |
|---|---|
| P0 | Run toot jata hai |
| P1 | Automation toot jata hai |
| P2 | Form kharab dikhta hai |
| P3 | Sirf text/copy ka issue |

## Result rule
Har check ka score 0–100. **Saare applicable checks ≥ 90 → Approved**, warna **Rejected**.
Jo check lagu nahi hota use "N/A" likho (score mein count nahi).

---

## Step 0 — Setup
- [ ] `list_plugins` se app ka plug dhoondo (sirf apne org ke plugs edit ho sakte hain; viaSocket ke apne plugs sirf padh sakte hain)
- [ ] Saare actions + triggers ki list, har ek ka **newest version** aur **published version** dono
- [ ] Test connection hai ya nahi check karo (dry run ke liye zaroori)
- [ ] Default: **sirf padhna**. Save / fix / publish sirf user ke kehne par

## Step 1 — App details [Manual]
| # | Check | Severity | Kya dekhna hai |
|---|---|---|---|
| A1 | App name | P3 | Brand ki asli spelling/capitalization |
| A2 | Domain | P0 | Official domain, purana/galat nahi |
| A3 | Slug | P2 | Lowercase, no spaces, app name se match |
| A4 | Audience | P1 | Private/Public sahi ho. Publish kiya to status "Published" dikhe |
| A5 | Logo | P2 | Sahi logo, link brand ke official source se, toota na ho, quality theek |
| A6 | Description / Category | P3 | Sahi aur clear |
| A7 | Plug vs actions publish state [Learned] | P0 | Plug Public/Published hai par actions sab draft → public listing khali dikhegi. Ye error hai |
| A8 | Triggers hain ya nahi [Learned] | P1 | Agar API mein webhook/list endpoint hai aur trigger 0 hai → flag karo |

## Step 2 — API docs aur version [Manual] + #5
| # | Check | Severity | Kya dekhna hai |
|---|---|---|---|
| V1 | Official docs link | P0 | Public API docs mile aur link do |
| V2 | Latest version | P0 | Docs ka latest version (v1/v2…), base URL, changelog/deprecation |
| V3 | Version mismatch | P0 | Har action/trigger/connection ka used version vs latest. Error format: "App `vX` use kar raha hai, latest `vY` hai, update nahi hua" |
| V4 | Base URL / host [Learned] | P1 | Code ka host docs se match. Agar docs mein base URL variable hai (self-host possible) → connection mein base URL field hona chahiye |
| V5 | Endpoint coverage | P1 | Docs ke endpoints count vs plug ke actions count |

Multi-app mode mein summary table: `App | Used version | Latest | Status`.

## Step 3 — Connection [Manual] + #4, #21
| # | Check | Severity | Kya dekhna hai |
|---|---|---|---|
| C1 | Auth type (#21) | P0 | Docs se match (API Key / OAuth / Basic) |
| C2 | Credentials (#4) | P0 | Code mein koi credential nahi; har host connection domains mein; OAuth scopes poore |
| C3 | API key guide [Manual] | P2 | Key kahan milegi uske steps sahi, link chalta ho |
| C4 | Help link rule [Learned] | P3 | Help mein app ka **wo page** link ho jahan key milti hai — API docs ka link nahi |
| C5 | testCode (#21) | P0 | Halka endpoint (`/me` jaisa), pass ho, latest version use kare |
| C6 | testCode try/catch [Learned] | P1 | testCode mein try/catch hona chahiye |
| C7 | testCode permission [Learned] | P1 | Test endpoint ko admin/special key chahiye to non-admin user connect nahi kar payega → ya halka endpoint lo, ya help mein likho "admin key chahiye" |
| C8 | Label | P2 | Account naam/email dikhe, khaali/"undefined" nahi |
| C9 | Set parameters | P1 | Auth fields, subdomain/region, base URL sahi |
| C10 | Leftover placeholders [Learned] | P3 | `visibilityCondition` ka default placeholder comment ya template code bacha na ho |

## Step 4 — Competitor coverage [Manual] + #12
- [ ] Zapier, Make.com, n8n, Pipedream par us app ke actions/triggers ki list
- [ ] Comparison table:

| Action/Trigger | viaSocket | Zapier | Make | n8n | API endpoint hai? |
|---|---|---|---|---|---|

- [ ] Sirf 3 use cases tak mat ruko — jo kam hain unke **naam** + priority (High/Medium/Low) suggest karo
- [ ] #12 Action design (P1): ek kaam = ek action; Get / List / Search alag; category/subcategory sahi
- [ ] Agar competitor page block ho to report mein likho, andaza mat lagao

## Step 5 — Har action ka review
| # | Check | Severity | Kya dekhna hai |
|---|---|---|---|
| #1 | Error handling | P0 | Ek hi try, catch mein `errorComponent(error)`. Nested try ya `{success:false}` nahi |
| #2 | Sandbox | P0 | `require`, `import`, `process`, `URL`, `btoa`, `axios.create` nahi |
| #3 | Safe reads | P0 | Har property par `?.`; required inputs pehle check; JSON check karke parse |
| #5 | API docs match | P0 | Method, URL, query, body docs jaise; URL ids `encodeURIComponent` |
| #6 | Har parameter ek baar | P0 | Docs ka har param ek field; missing/duplicate nahi |
| #7 | Fields docs jaise | P0 | Required/optional docs jaise; enums dropdown; sahi types (date = date type + sahi format) |
| #7a | Invented values [Learned] | P1 | Dropdown options mein wahi values jo API jaanti hai. Banaya hua value (jaise "snapshot" jab API sirf `bundle` jaanti hai) flag karo |
| #7b | Single-value enum [Learned] | P3 | Jis param ki docs mein sirf ek value hai uska field mat banao — code khud bheje |
| #8 | Valid form | P0 | inputjson complete, keys unique, visibilityCondition sahi |
| #9 | Stable keys | P0 | Published version ki keys rename/remove nahi |
| #10 | Safe payload + plain code | P1 | Sirf bhare fields bhejo; update mein khaali field purani value na mitaye |
| #10a | No wrapper functions [Learned] | P1 | `const fn = async () => {...}; return await fn();` jaisa wrapper/helper nahi — seedha try/catch |
| #10b | Faltu code [Manual] | P2 | Bina zaroorat lamba code, unused variables, debug logs nahi |
| #11 | Dropdowns | P1 | Ids ke liye dynamic dropdown, sample ho, paging sirf jab API support kare |
| #13 | Components | P1 | errorComponent linked; component dusre component ko call na kare |
| #16 | Output/sample | P1 | `response?.data` return; List/Search `{data, message}`; sample ka shape real |
| #16a | Sample = default run [Learned] | P1 | Saved sample **default inputs wale run** ke output jaisa ho, kisi doosre mode ka nahi (warna mapping khali aayegi) |
| #16b | No trigger-only keys [Learned] | P2 | Action sample mein `viasocket_help` jaisi trigger-only keys nahi |
| #16c | Guessed samples [Learned] | P3 | Docs mein response example nahi to sample "andaze ka" hai — note karo, baad mein real run se update |
| #17 | Safe to repeat | P1 | Dobara chalane par duplicate/delete nahi; delete par warning |
| #18 | Dry run | P0 | GET, dropdowns, trigger samples live chalao. Write actions (create/update/delete/send) sirf code padh kar — live sirf user permission se |
| #18a | Dry run fail reason [Learned] | — | Fail ho to batao: code ki galti hai ya test account mein data nahi hai (jaise khali dropdown) |
| #19 | Field layout | P2 | Order: parent → required → optional; bade form mein "Additional Fields" |
| #20 | Field text | P3 | Labels Title Case; help chhoti aur kaam ki (bahut lambi nahi); placeholder |
| #22 | Name/description | P3 | Action = Verb + Object ("Create Contact") |
| P1x | Publish state [Manual] | P1 | Action private/public; draft vs published version ka farak |

## Step 6 — Har trigger ka review
| # | Check | Severity | Kya dekhna hai |
|---|---|---|---|
| #14 | Trigger blocks | P0 | Priority: instant (webhook) → manual → scheduled. Ek trigger = ek event |
| #15 | Polling | P1 | Window `scheduledTime` se; array return; sabse naya pehle |
| #16 | Sample | P1 | Real shape |
| #17 | No duplicates | P1 | Same record dobara na aaye |
| #22 | Name | P3 | New/Updated/Deleted + Object |
| V3 | Version | P0 | Latest API version |

## Step 7 — Team ke known bugs
`BUGS.md` dekho. Har bug ko upar ke kisi check se jodo; jo fit na ho uska naya check yahan add karo (tag [Bug-N]).

## Step 8 — Report
Format `REPORT-TEMPLATE.md` mein hai. Report `reports/<app-slug>-<YYYY-MM-DD>.md` mein save karo.
Fix → dobara dry run + review, max 3 rounds (`dh-workflow.md`). Publish sirf user ke kehne par.
