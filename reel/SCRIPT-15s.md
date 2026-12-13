# viaSocket – 15 sec Marketing Reel (script + production)

**Video:** `viasocket-reel-15s.mp4`: 1080×1920, 30fps, 15.0s, voiceover + sound effects, −14 LUFS (Instagram ke liye sahi level)
**Source:** `hyperframes-15s/`, ek HyperFrames project (HTML → MP4)
**Angle:** "Integration layer for your AI agent". Audience: developers aur founders jo AI agents bana rahe hain.

## Script

| Time | Screen pe | Voiceover (Hindi, Kokoro `hf_alpha`) | SFX (earshot) |
|---|---|---|---|
| 0.0–3.0 | **Smart AI agent.** → **Can't send one email.** | "एजेंट स्मार्ट है… पर एक ईमेल नहीं भेज सकता।" | glitch |
| 3.0–5.6 | **Every app = new integration** + error cards: 401 · OAuth expired · 429 · 40 pages of docs | "हर ऐप का ओ-ऑथ… एरर्स… हफ़्ता गया।" | buzz, glitch, thud |
| 5.6–7.0 | **Or… 1 prompt.** | "या फिर… एक प्रॉम्प्ट।" | whoosh, pop |
| 7.0–10.8 | "Paste 1 prompt in Cursor · Claude Code · Codex" → prompt type hota hai → skill installed ✓ · keys saved to .env ✓ · test call 200 OK ✓ → Gmail / Slack / HubSpot / Shopify **LIVE** | "सेटअप प्रॉम्प्ट पेस्ट करो… और एजेंट लाइव।" | whoosh, typing, 4 ticks, pops |
| 10.8–12.6 | **2,300+ apps · 50+ AI models** | "तेईस सौ प्लस ऐप्स।" | whoosh, pop |
| 12.6–15.0 | **viaSocket**: Integration layer for your AI agent · **Start free →** · viasocket.com | "वाया-सॉकेट। फ़्री में शुरू करो।" | logo hit |

Saare facts viasocket.com se liye hain. Screen ka text English mein hai, taaki bina awaaz dekhne wale bhi poori baat samajh lein.

## Caption
```
Your AI agent is smart. But can it send one email? 🤔

viaSocket = integration layer for your AI agent.
1 prompt in Cursor / Claude Code / Codex → 2,300+ apps connected.

Start free 👉 viasocket.com (link in bio)

#AIagents #developers #cursor #claudecode #automation #SaaS #startupindia #viaSocket
```

## Music
Video mein music nahi hai: HeyGen sign-in na hone ki wajah se HyperFrames ka music catalog nahi mila, aur Openverse pe ad ke kaam ka license nahi mila. Instagram pe upload karte waqt **Meta Sound Collection** se koi upbeat electronic track lagayein, aur uska volume ~10–15% rakhein taaki voiceover saaf sunai de.

## Edit / re-render
```bash
cd reel/hyperframes-15s
npx hyperframes preview          # browser mein preview + edit
npx hyperframes check --safe-zone reels
npx hyperframes render
```
- Brand color: `index.html` mein `--accent` (abhi #ff6b35 placeholder hai).
- Voice badalne ke liye: `npx hyperframes tts "<Hindi text>" --voice hf_alpha --lang hi --speed 1.2 -o assets/voice/l1.wav` (iske liye `pip install kokoro-onnx soundfile` chahiye)
- Sound effects: `earshot make "fast whoosh transition" -o assets/sfx/whoosh.wav`
