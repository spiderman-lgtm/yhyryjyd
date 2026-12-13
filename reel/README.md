# viaSocket Reel v2 – "Integration Layer for your AI agent"

**File:** `viasocket-reel-v2.mp4` · 1080×1920 (9:16) · 20 sec · 30fps · H.264. Isme silent audio track hai: trending audio Instagram app mein hi lagayein, kyunki usse reach zyada milti hai.
**Source:** `reel.html`. Isme saara animation `render(t)` function se chalta hai. Text ya color badalna ho toh HTML edit karein aur dobara render karein (commands neeche hain).

## Scenes
| Time | Scene | Screen pe text |
|---|---|---|
| 0–2.3s | Hook | "Your AI agent is smart. **But can it send one email?**" |
| 2.3–5.4s | Problem | Error cards (401, OAuth expired, 429, webhook timeout…) + "37 apps. 37 auth flows. 37 sets of API docs." |
| 5.4–8.4s | Reveal | "What if it took one prompt?" → **viaSocket** → "Integration Layer for your AI agent." |
| 8.4–14.6s | Demo | Editor mein prompt type hota hai → skill install → .env keys → test call 200 OK → Gmail/Slack/HubSpot/Shopify **LIVE** |
| 14.6–17.4s | Proof | **2,300+** apps · **50+** AI models · Connections handled for you |
| 17.4–20s | CTA | "You build the agent. viaSocket handles the connections." → **Start free →** viasocket.com |

Saare numbers aur lines viasocket.com se liye gaye hain (2,300+ apps, 50+ AI models, Cursor/Claude Code/Codex setup flow). Purani reel mein "5000+" galat tha.

## Caption (copy-paste)
```
Your AI agent is smart. But can it actually DO anything in your apps? 🤔

viaSocket = the integration layer for your AI agent.
Paste one setup prompt into Cursor, Claude Code or Codex →
Gmail, Slack, HubSpot, Shopify + 2,300 more apps, connected.

No OAuth headaches. No 40 pages of API docs.
Start free 👉 viasocket.com (link in bio)

#AIagents #buildinpublic #devtools #automation #cursor #claudecode #nocode #SaaS #startup #viaSocket
```

## Aage ki reels (series ideas)
1. **"POV: your agent just got hands"**. Ek hi prompt se agent Slack pe message bhejta hai. Isme 10 sec ki raw screen recording rakhein, real demo. Founders/devs pe yahi sabse achha chalta hai.
2. **"1 prompt vs 1 week"**. Split screen: left side mein manual OAuth + docs (fast-forward), right side mein viaSocket prompt → done.
3. **"Which app should my agent connect to next?"**. Comment bait: "Comment an app, we'll connect it live". Iske baad reply-reels banayein.
4. **"Agent ne aaj kya kiya"**. Hinglish voiceover wala daily-use case: lead aaya → HubSpot → Slack alert.
5. **Myth vs fact**: "AI agents need custom integrations" ❌ → "One integration layer" ✅

## Re-render
```bash
node render.js reel/reel.html frames 30
ffmpeg -framerate 30 -i frames/f%04d.jpg -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -movflags +faststart reel/viasocket-reel-v2.mp4
```
Brand accent color `reel.html` ki pehli line mein `--accent` mein hai (abhi #ff6b35 placeholder hai).
