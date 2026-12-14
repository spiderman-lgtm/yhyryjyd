# viaSocket Reel: "Integration live in 13 minutes"

- **Format:** 1080×1920, 55.3 s
- **Voice:** AI voice (Kokoro, af_heart, speed 1.1)
- **Audio:** −14.9 LUFS, −1.9 dB true peak
- **File:** `viasocket-reel-13min.mp4`
- **Project:** `hyperframes-13min/`. Run `python3 build13.py`, then render with HyperFrames.

The voiceover is the user's script, word for word.

| Time | Voice | On screen |
|---|---|---|
| 0.0–3.4 | Integration live in 13 minutes. No OAuth code written. | Kinetic type hook. "13 minutes." is in the accent color, and "No OAuth code written." reveals word by word. |
| 3.5–4.7 | Here's exactly how. | "Here's exactly how." appears with "6 steps ↓". |
| 4.9–8.3 | Step one. I go to viaSocket and copy the setup prompt. | STEP 1/6 and a viasocket.com browser card. The cursor clicks **Copy setup prompt** and a "✓ Setup prompt copied" toast appears. |
| 8.8–15.2 | Step two. I paste it into my coding agent and say: let my users connect HubSpot and sync their contacts. | A coding agent window shows a pasted block, then the message is typed out live. |
| 15.5–20.4 | Step three. The agent installs the viaSocket skill and shows me a plan. I approve. | An install log with ✓, then a 4-item plan card. The cursor clicks **Approve** and the button turns green. |
| 20.9–27.3 | Step four. It sends me a sign-in link. I pick my workspace, click Allow, and my keys are saved to my project. | A "Connect viaSocket" card with the workspace picker and an **Allow** click, then a `.env` card showing `VIASOCKET_KEY=vs_••••` and "✓ saved". |
| 27.8–32.9 | Step five. The agent builds it. The Connect button, the HubSpot action, the data mapping. | Three tiles slide in: Connect button, `sync_contacts()`, and the field mapping. |
| 33.7–41.7 | Step six. A real test call. I click Connect as my user, HubSpot's own consent screen opens, approve… and contacts are syncing. | An app card with a **Connect HubSpot** click, then a consent pop-up with **Approve**, then a contacts list with a SYNCING badge. |
| 42.4–44.1 | Every run is logged, right there. | A run log showing three runs, each 200 OK. |
| 44.9–49.1 | No OAuth flow. No tokens in my database. No webhook endpoint. | Each item is struck through as it is said, with a thud. |
| 49.3–50.9 | viaSocket handles all of it. | A flash, then the viaSocket wordmark and "handles all of it." |
| 51.3–55.3 | Done in 13 minutes. | End card: "Copy the setup prompt →", viasocket.com, and "Free plan · 100K tool calls a month". |

- **Rail:** a 6-segment step rail at the top fills during Steps 1–6.
- **Captions:** karaoke captions (3 words max) run during Steps 1–6 and the run log.
- **Sound effects:** clicks, pops, ticks, whooshes and a hit, made with earshot (MIT licensed).

## Post caption

> Integration live in 13 minutes. No OAuth code written.
> Copy the setup prompt at viasocket.com, paste it into your coding agent, and ship the integration.
> Free plan: 100K tool calls a month.

## Before posting

- The "13 minutes" claim should match a real run. Replacing the mock UI cards with a real screen recording would add more trust.
- There is no music bed. Add a track from the Meta Sound Collection in the Instagram editor at about −20 dB under the voice.
- The free-plan figure differs across viaSocket's own pages. /pricing says 100K tool calls a month, and /migration/zapier says 10,000 tasks. Confirm it before posting.
- The orange accent is a placeholder. Change `--accent` and the `accent` variable to the brand color.
- The HubSpot consent card is a generic mock and does not use HubSpot's real UI.
