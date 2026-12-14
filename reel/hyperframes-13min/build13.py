#!/usr/bin/env python3
"""Builds index.html for the viaSocket "Integration live in 13 minutes" reel.
Voice lines: assets/voice/L01..L12.wav; word timings: wt/L01..L12.json (whisper)."""
import json, os, subprocess

D = os.path.dirname(os.path.abspath(__file__))

def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(D, f)]).decode())

def words(i):
    d = json.load(open(os.path.join(D, f'wt/L{i:02d}.json')))
    w = d if isinstance(d, list) else d.get('words', d)
    return [(x['start'], x['end']) for x in w]

# ---------------- line schedule (voice is the clock) ----------------
GAP_BEFORE = {2: 0.25, 3: 0.35, 4: 0.6, 5: 0.35, 6: 0.6, 7: 0.6, 8: 0.9, 9: 0.75, 10: 0.9, 11: 0.3, 12: 0.5}
start, ends, W = {}, {}, {}
t = 0.05
for i in range(1, 13):
    t += GAP_BEFORE.get(i, 0)
    start[i] = round(t, 2)
    W[i] = words(i)
    ends[i] = round(t + dur(f'assets/voice/L{i:02d}.wav'), 2)
    t = ends[i]
TOTAL = round(ends[12] + 2.8, 2)

def T(i, k, end=False):
    """absolute time of word k (0-based) of line i"""
    return round(start[i] + W[i][k][1 if end else 0], 2)

# scenes: S1..S12, one per line; cut 0.1 s before each line's voice
scene_start = {1: 0.0}
for i in range(2, 13):
    scene_start[i] = round(start[i] - 0.1, 2)
scene_end = {i: scene_start[i + 1] for i in range(1, 12)}
scene_end[12] = TOTAL

def scene(i, inner):
    return (f'      <div id="s{i}" class="scene clip" data-start="{scene_start[i]}" data-duration="{round(scene_end[i]-scene_start[i],2)}" '
            f'data-track-index="0" data-track-kind="graphics">\n{inner}\n      </div>\n')

def head(n, title):
    return (f'        <div class="kick" style="top: 330px">STEP {n} / 6</div>\n'
            f'        <div class="h" style="top: 380px">{title}</div>\n')

CUR = '<svg class="cur" id="{id}" style="left: {x}px; top: {y}px" viewBox="0 0 24 24" width="56" height="56"><path d="M4 2l7 19 2.6-7.4L21 11z" fill="#fff" stroke="#000" stroke-width="1.2"/></svg>'

H, J, FX = [], [], []   # html, js, sfx (name, time, vol, rate)
fx = lambda name, t, vol=0.4, rate=1.0: FX.append((name, round(t, 2), vol, rate))

# ---------------- S1 HOOK ----------------
H.append(scene(1, '''        <div id="s1-cam" class="cam">
          <div class="t" style="top: 400px; font-size: 92px">Integration<br />live in</div>
          <div class="t acc" style="top: 600px; font-size: 128px; white-space: nowrap">13 minutes.</div>
          <div class="t" style="top: 790px; font-size: 60px; white-space: nowrap" data-layout-allow-overflow>
            <span class="w"><span id="s1-w1">No</span></span> <span class="w"><span id="s1-w2">OAuth</span></span>
            <span class="w"><span id="s1-w3">code</span></span> <span class="w"><span id="s1-w4">written.</span></span>
          </div>
        </div>'''))
J.append('punch("#s1-cam", 0);')
for k, wi in enumerate([5, 6, 7, 8]):
    J.append(f'tl.fromTo("#s1-w{k+1}", {{ yPercent: 110 }}, {{ yPercent: 0, duration: 0.22, ease: "power4.out" }}, {T(1, wi)});')
fx('pop', T(1, 5) + 0.03, 0.35)

# ---------------- S2 ----------------
H.append(scene(2, '''        <div id="s2-a" class="t" style="top: 480px; font-size: 112px">Here's<br />exactly how.</div>
        <div id="s2-b" class="t acc" style="top: 740px; font-size: 64px">6 steps ↓</div>'''))
J += [f'pop("#s2-a", {scene_start[2]}, 40);', f'pop("#s2-b", {T(2,2)});']
fx('pop', T(2, 2) + 0.03, 0.35, 1.08)

# ---------------- step rail (S3..S8) ----------------
rail_s, rail_e = scene_start[3], scene_end[8]
segs = ''.join(f'<div class="seg"><div id="rail{n}" class="segf"></div></div>' for n in range(1, 7))
RAIL = f'      <div id="rail" class="clip" data-start="{rail_s}" data-duration="{round(rail_e-rail_s,2)}" data-track-index="1" data-track-kind="graphics">{segs}</div>\n'
for n, li in enumerate([3, 4, 5, 6, 7, 8], 1):
    J.append(f'tl.fromTo("#rail{n}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {round(scene_end[li]-scene_start[li]-0.2,2)}, ease: "none" }}, {scene_start[li]});')

# ---------------- S3 step 1: copy the setup prompt ----------------
H.append(scene(3, head(1, 'Copy the setup prompt') + '''        <div id="s3-card" class="card" style="top: 560px; height: 430px">
          <div class="bar"><span class="dot" style="background:#ff5f57"></span><span class="dot" style="background:#febc2e"></span><span class="dot" style="background:#28c840"></span><span class="url">viasocket.com</span></div>
          <div style="position: absolute; left: 36px; right: 36px; top: 110px; font: 900 54px var(--font-display); line-height: 1.05; letter-spacing: -0.03em">Integration layer<br />for your <span class="acc">AI agent.</span></div>
          <div id="s3-btn" class="pbtn" style="left: 36px; top: 290px">Copy setup prompt</div>
        </div>
        ''' + CUR.format(id='s3-cur', x=430, y=880) + '''
        <div id="s3-toast" class="toast" style="top: 1030px"><b class="ok">✓</b> Setup prompt copied</div>'''))
J += [f'pop("#s3-card", {T(3,3)}, 60);', f'cursorTo("#s3-cur", {T(3,5)}, 180, 160);', f'press("#s3-btn", {T(3,7)});',
      f'pop("#s3-toast", {T(3,7)+0.25}, 30);']
fx('click', T(3, 7) + 0.03, 0.7); fx('notif', T(3, 7) + 0.28, 0.35)

# ---------------- S4 step 2: paste + ask ----------------
MSG = "Let my users connect HubSpot and sync their contacts."
H.append(scene(4, head(2, 'Paste it into your coding agent') + f'''        <div id="s4-card" class="card" style="top: 560px; height: 560px">
          <div class="bar"><span class="dot" style="background:#ff5f57"></span><span class="dot" style="background:#febc2e"></span><span class="dot" style="background:#28c840"></span><span class="url">coding agent</span></div>
          <div id="s4-paste" class="blk" style="top: 100px">Pasted · <b class="acc">viaSocket setup prompt</b></div>
          <div class="bubble" style="top: 230px"><span id="s4-typed">{MSG}</span></div>
        </div>'''))
ty_s, ty_e = T(4, 11), T(4, 19, end=True)
J += [f'pop("#s4-card", {scene_start[4]+0.05}, 60);', f'pop("#s4-paste", {T(4,3)}, 30);',
      f'typeText("s4-typed", {json.dumps(MSG)}, {ty_s}, {round(ty_e-ty_s,2)});']
fx('pop', T(4, 3) + 0.03, 0.35); fx('typing', ty_s, 0.28, 1.0)

# ---------------- S5 step 3: skill + plan + approve ----------------
H.append(scene(5, head(3, 'It installs the skill and shows a plan') + '''        <div id="s5-log" class="mono" style="top: 560px">› Installing viaSocket skill… <b id="s5-ok" class="ok">✓</b></div>
        <div id="s5-plan" class="card" style="top: 630px; height: 500px; padding: 30px 36px">
          <div style="font: 900 40px var(--font-display)">Plan</div>
          <div id="s5-p1" class="li">1 · Connect button for your users</div>
          <div id="s5-p2" class="li">2 · HubSpot action: sync contacts</div>
          <div id="s5-p3" class="li">3 · Field mapping</div>
          <div id="s5-p4" class="li">4 · Real test call</div>
          <div id="s5-btn" class="pbtn" style="left: 36px; top: 380px">Approve</div>
        </div>
        ''' + CUR.format(id='s5-cur', x=250, y=1060)))
J += [f'slide("#s5-log", {T(5,4)});', f'pop("#s5-ok", {T(5,8)}, 0);', f'pop("#s5-plan", {T(5,9)}, 60);']
for k in range(4):
    J.append(f'slide("#s5-p{k+1}", {round(T(5,9)+0.15+k*0.1,2)});')
J += [f'cursorTo("#s5-cur", {round(T(5,15)-0.5,2)}, 200, 120);', f'press("#s5-btn", {T(5,15)});',
      f'tl.fromTo("#s5-btn", {{ backgroundColor: "#ff6b35" }}, {{ backgroundColor: "#34d399", duration: 0.15, ease: "none" }}, {T(5,15)+0.12});']
fx('tick', T(5, 8) + 0.03, 0.5); fx('pop', T(5, 10) + 0.03, 0.3); fx('click', T(5, 15) + 0.03, 0.7)

# ---------------- S6 step 4: sign in, Allow, keys saved ----------------
H.append(scene(6, head(4, 'Sign in, click Allow') + '''        <div id="s6-card" class="card" style="top: 560px; height: 340px; padding: 30px 36px">
          <div style="font: 900 40px var(--font-display)">Connect <span class="acc">viaSocket</span></div>
          <div style="font: 700 28px var(--font-display); color: var(--mute); margin-top: 18px">Workspace</div>
          <div id="s6-ws" class="sel">Acme Inc ▾</div>
          <div id="s6-btn" class="pbtn" style="left: 36px; top: 236px">Allow</div>
        </div>
        ''' + CUR.format(id='s6-cur', x=230, y=850) + '''
        <div id="s6-env" class="card mono" style="top: 930px; height: 190px; padding: 26px 32px; font-size: 28px; line-height: 1.6; color: #cfcfd4">
          <div style="color: var(--mute)"># .env</div>
          <div>VIASOCKET_KEY=vs_••••••••••</div>
          <div id="s6-saved"><b class="ok">✓</b> saved to your project</div>
        </div>'''))
J += [f'pop("#s6-card", {T(6,6)}, 60);', f'tl.fromTo("#s6-ws", {{ borderColor: "#3a3a40" }}, {{ borderColor: "#ff6b35", duration: 0.15, ease: "none" }}, {T(6,12)});',
      f'cursorTo("#s6-cur", {round(T(6,14)-0.45,2)}, 200, 140);', f'press("#s6-btn", {T(6,14)});',
      f'pop("#s6-env", {T(6,17)}, 40);', f'slide("#s6-saved", {T(6,19)});']
fx('pop', T(6, 6) + 0.03, 0.3); fx('tick', T(6, 12) + 0.03, 0.45); fx('click', T(6, 14) + 0.03, 0.7); fx('tick', T(6, 19) + 0.03, 0.5, 1.08)

# ---------------- S7 step 5: agent builds it ----------------
H.append(scene(7, head(5, 'The agent builds it') + '''        <div id="s7-t1" class="tile" style="top: 560px"><div class="tl">Connect button</div><div class="obtn">Connect HubSpot</div></div>
        <div id="s7-t2" class="tile" style="top: 760px"><div class="tl">HubSpot action</div><div class="mono" style="position: static; font-size: 32px; color: var(--ink)">sync_contacts()</div></div>
        <div id="s7-t3" class="tile" style="top: 960px"><div class="tl">Data mapping</div><div class="mono" style="position: static; font-size: 30px; color: var(--ink)">email → email · name → full_name</div></div>'''))
for k, wi in enumerate([7, 10, 13]):
    J.append(f'tl.fromTo("#s7-t{k+1}", {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.32, ease: "power3.out" }}, {T(7,wi)});')
    fx('pop', T(7, wi) + 0.03, 0.35, [1.0, 1.08, 0.94][k])

# ---------------- S8 step 6: real test call ----------------
H.append(scene(8, head(6, 'A real test call') + '''        <div id="s8-app" class="card" style="top: 560px; height: 220px; padding: 30px 36px" data-layout-allow-occlusion>
          <div style="font: 700 28px var(--font-display); color: var(--mute)">Your app · signed in as a user</div>
          <div id="s8-btn" data-layout-allow-occlusion class="pbtn" style="left: 36px; top: 96px">Connect HubSpot</div>
        </div>
        ''' + CUR.format(id='s8-cur', x=330, y=730) + '''
        <div id="s8-consent" class="card" style="top: 640px; left: 170px; width: 560px; height: 300px; padding: 30px 34px; z-index: 6; box-shadow: 0 30px 90px rgba(0,0,0,0.7)" data-layout-allow-overlap>
          <div style="font: 900 34px var(--font-display)">HubSpot</div>
          <div style="font: 700 30px var(--font-display); margin-top: 14px; line-height: 1.25">Allow access to your contacts?</div>
          <div id="s8-allow" class="pbtn" style="left: 34px; top: 200px; padding: 14px 40px; font-size: 32px">Approve</div>
        </div>
        ''' + CUR.format(id='s8-cur2', x=300, y=890) + '''
        <div id="s8-list" class="card" style="top: 820px; height: 310px; padding: 24px 32px">
          <div style="font: 900 32px var(--font-display)">Contacts <span id="s8-sync" class="live">SYNCING</span></div>
          <div id="s8-r1" class="row">Priya Sharma <span>priya@example.com <b class="ok">✓</b></span></div>
          <div id="s8-r2" class="row">Daniel Ortiz <span>daniel@example.com <b class="ok">✓</b></span></div>
          <div id="s8-r3" class="row">Mei Lin <span>mei@example.com <b class="ok">✓</b></span></div>
        </div>'''))
J += [f'pop("#s8-app", {T(8,2)}, 60);', f'cursorTo("#s8-cur", {round(T(8,8)-0.45,2)}, 200, 140);', f'press("#s8-btn", {T(8,8)});',
      f'tl.to("#s8-cur", {{ opacity: 0, duration: 0.15, ease: "none" }}, {T(8,8)+0.3});',
      f'pop("#s8-consent", {T(8,14)}, 40);', f'cursorTo("#s8-cur2", {round(T(8,17)-0.45,2)}, 180, 120);', f'press("#s8-allow", {T(8,17)});',
      f'tl.to(["#s8-consent", "#s8-cur2"], {{ opacity: 0, duration: 0.18, ease: "power2.in" }}, {T(8,17)+0.25});',
      f'pop("#s8-list", {T(8,19)}, 40);']
for k in range(3):
    J.append(f'slide("#s8-r{k+1}", {round(T(8,19)+0.2+k*0.12,2)});')
    fx('pop', T(8, 19) + 0.23 + k * 0.12, 0.3, [1.0, 1.08, 0.94][k])
fx('click', T(8, 8) + 0.03, 0.7); fx('pop', T(8, 14) + 0.03, 0.3); fx('click', T(8, 17) + 0.03, 0.7)

# ---------------- S9 run log ----------------
H.append(scene(9, '''        <div id="s9-h" class="t" style="top: 330px; font-size: 76px">Every run<br /><span class="acc">is logged.</span></div>
        <div id="s9-log" class="card mono" style="top: 560px; height: 380px; padding: 28px 32px; font-size: 28px; line-height: 2.1; color: #cfcfd4">
          <div style="color: var(--mute)">RUN LOG · sync contacts</div>
          <div id="s9-r1">#1 · 3 contacts · <b class="ok">200 OK</b></div>
          <div id="s9-r2">#2 · 1 contact · <b class="ok">200 OK</b></div>
          <div id="s9-r3">#3 · 2 contacts · <b class="ok">200 OK</b></div>
        </div>'''))
J += [f'pop("#s9-h", {scene_start[9]}, 30);', f'pop("#s9-log", {scene_start[9]+0.1}, 40);']
for k in range(3):
    J.append(f'slide("#s9-r{k+1}", {round(scene_start[9]+0.25+k*0.1,2)});')
fx('tick', scene_start[9] + 0.28, 0.45); fx('tick', scene_start[9] + 0.48, 0.45, 1.08)

# ---------------- S10 the "no" list ----------------
H.append(scene(10, '''        <div id="s10-i1" class="no" style="top: 420px">OAuth flow<div id="s10-x1" class="x"></div></div>
        <div id="s10-i2" class="no" style="top: 600px">Tokens in<br />my database<div id="s10-x2" class="x" style="top: 72%"></div></div>
        <div id="s10-i3" class="no" style="top: 870px">Webhook endpoint<div id="s10-x3" class="x"></div></div>'''))
for k, (a, b) in enumerate([(0, 2), (3, 7), (8, 10)]):
    J.append(f'pop("#s10-i{k+1}", {T(10,a)}, 40);')
    J.append(f'strike("#s10-x{k+1}", {T(10,b,end=True)-0.1});')
    J.append(f'tl.to("#s10-i{k+1}", {{ color: "#6f6f76", duration: 0.2, ease: "none" }}, {T(10,b,end=True)});')
    fx('thud', T(10, b, end=True) - 0.07, 0.35, [1.0, 1.06, 0.94][k])

# ---------------- S11 ----------------
H.append(scene(11, '''        <div id="s11-logo" class="t" style="top: 520px; font-size: 156px; letter-spacing: -0.05em">via<span class="acc">Socket</span></div>
        <div id="s11-l" class="t" style="top: 720px; font-size: 76px">handles<br />all of it.</div>'''))
J += [f'flash({scene_start[11]});', f'tl.fromTo("#s11-logo", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.7)" }}, {scene_start[11]+0.02});',
      f'pop("#s11-l", {T(11,0)}, 30);', f'tl.to("#glow", {{ opacity: 1, duration: 0.5, ease: "power2.out" }}, {scene_start[11]});']
fx('hit', scene_start[11] + 0.05, 0.5)

# ---------------- S12 end card ----------------
H.append(scene(12, '''        <div id="s12-a" class="t" style="top: 360px; font-size: 96px">Done in</div>
        <div id="s12-b" class="t acc" style="top: 470px; font-size: 128px; white-space: nowrap">13 minutes.</div>
        <div id="s12-btn" class="btn" style="top: 720px">Copy the setup prompt →</div>
        <div id="s12-url" class="lbl" style="top: 860px; font-size: 52px; color: var(--ink)">viasocket.com</div>
        <div id="s12-sub" class="src" style="top: 935px">Free plan · 100K tool calls a month</div>'''))
J += [f'pop("#s12-a", {scene_start[12]}, 30);', f'tl.fromTo("#s12-b", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.8)" }}, {T(12,2)});',
      f'pop("#s12-btn", {T(12,3,end=True)+0.1}, 50);', f'tl.to("#s12-btn", {{ scale: 1.04, duration: 0.35, repeat: 4, yoyo: true, ease: "sine.inOut" }}, {T(12,3,end=True)+0.5});',
      f'pop("#s12-url", {T(12,3,end=True)+0.25}, 20);', f'pop("#s12-sub", {T(12,3,end=True)+0.4}, 10);']
fx('pop', T(12, 2) + 0.03, 0.4); fx('pop', T(12, 3, end=True) + 0.13, 0.35, 1.08)

# scene-cut whooshes
for k, i in enumerate(range(2, 13)):
    if i == 11:
        continue
    fx('whoosh', scene_start[i], 0.3, [1.0, 1.08, 0.92, 1.04, 0.96][k % 5])

# ---------------- karaoke captions (L03..L09) ----------------
CAP = {3: "Step one. | I go to | viaSocket | and copy | the setup prompt.",
       4: "Step two. | I paste it | into my | coding agent | and say: | let my users | connect HubSpot | and sync | their contacts.",
       5: "Step three. | The agent | installs the | viaSocket _ skill | and shows me | a plan. | I approve.",
       6: "Step four. | It sends me | a sign-in _ link. | I pick | my workspace, | click Allow, | and my keys | are saved | to my project.",
       7: "Step five. | The agent | builds it. | The Connect button, | the HubSpot action, | the data mapping.",
       8: "Step six. | A real | test call. | I click Connect | as my user, | HubSpot's own | consent screen opens, | approve… | and contacts | are syncing.",
       9: "Every run | is logged, | right there."}
groups = []
for i, text in CAP.items():
    toks = text.replace('|', ' | ').split()
    flat = [x for x in toks if x != '|']
    assert len(flat) == len(W[i]), (i, len(flat), len(W[i]))
    cur, n = [], 0
    for x in toks:
        if x == '|':
            groups.append(cur); cur = []; continue
        st, en = start[i] + W[i][n][0], start[i] + W[i][n][1]; n += 1
        if x == '_':
            cur[-1][2] = en; continue
        cur.append([x, st, en])
    groups.append(cur)
caps, cj, wn = [], [], 0
for gi, g in enumerate(groups):
    st = g[0][1] - 0.05
    nxt = groups[gi + 1][0][1] - 0.05 if gi + 1 < len(groups) else 999
    en = min(g[-1][2] + 0.35, nxt)
    sp = []
    for x, ws, we in g:
        wn += 1
        sp.append(f'<span id="cw{wn}" class="k">{x}</span>')
        cj.append(f'tl.fromTo("#cw{wn}", {{ color: "#8d8d93" }}, {{ color: "#ff6b35", duration: 0.05, ease: "none" }}, {ws:.2f});')
        cj.append(f'tl.to("#cw{wn}", {{ color: "#ffffff", duration: 0.08, ease: "none" }}, {max(ws + 0.06, min(max(we, ws + 0.12), en - 0.12)):.2f});')
    caps.append(f'        <div id="cap{gi+1}" class="cap clip" data-start="{st:.2f}" data-duration="{en-st:.2f}">' + ' '.join(sp) + '</div>')
CAPS = f'      <div id="caps" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="captions">\n' + '\n'.join(caps) + '\n      </div>\n'

# ---------------- audio ----------------
AUD = []
for i in range(1, 13):
    AUD.append(f'<audio id="vo{i}" src="assets/voice/L{i:02d}.wav" data-start="{start[i]}" data-duration="{round(ends[i]-start[i],2)}" data-track-index="3" data-volume="1"></audio>')
lanes = []  # list of end times per lane
FX.sort(key=lambda x: x[1])
for n, (name, t0, vol, rate) in enumerate(FX):
    d = dur(f'assets/sfx/{name}.wav') / rate
    if name == 'typing':
        d = min(d, round(ty_e - ty_s + 0.1, 2))
    for li, le in enumerate(lanes):
        if le <= t0:
            lanes[li] = t0 + d; lane = li; break
    else:
        lanes.append(t0 + d); lane = len(lanes) - 1
    rate_attr = f' data-playback-rate="{rate}"' if rate != 1.0 else ''
    AUD.append(f'<audio id="fx{n+1}" src="assets/sfx/{name}.wav" data-start="{t0}" data-duration="{d:.2f}" data-track-index="{4+lane}" data-volume="{vol}"{rate_attr}></audio>')

CSS = open(os.path.join(D, 'style.css')).read()
html = f'''<!doctype html>
<html lang="en" data-composition-variables='[{{"id":"accent","type":"color","label":"Brand accent","default":"#ff6b35"}}]'>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
{CSS}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <div id="bg"></div>
      <div id="grid"></div>
      <div id="glow"></div>
{''.join(H)}{RAIL}{CAPS}      <div id="flash"></div>
      <div id="prog"></div>
      {chr(10).join('      ' + a for a in AUD).lstrip()}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      const $ = (id) => document.getElementById(id);
      const pop = (s, t, dy = 50) => tl.fromTo(s, {{ opacity: 0, y: dy, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.32, ease: "back.out(1.6)" }}, t);
      const slide = (s, t) => tl.fromTo(s, {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.22, ease: "power2.out" }}, t);
      const cursorTo = (s, t, fx, fy) => tl.fromTo(s, {{ opacity: 0, x: fx, y: fy }}, {{ opacity: 1, x: 0, y: 0, duration: 0.45, ease: "power3.out" }}, t);
      const press = (s, t) => tl.fromTo(s, {{ scale: 1 }}, {{ scale: 0.92, duration: 0.07, repeat: 1, yoyo: true, ease: "power1.inOut" }}, t);
      const strike = (s, t) => tl.fromTo(s, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.2, ease: "power3.out" }}, t);
      const punch = (s, t) => tl.fromTo(s, {{ scale: 1.06 }}, {{ scale: 1, duration: 0.5, ease: "power3.out" }}, t);
      const flash = (t) => {{ tl.to("#flash", {{ opacity: 0.85, duration: 0.05, ease: "none" }}, t); tl.to("#flash", {{ opacity: 0, duration: 0.25, ease: "power2.out" }}, t + 0.05); }};
      const typeText = (id, txt, t, d) => {{ const o = {{ n: 0 }}; tl.fromTo(o, {{ n: 0 }}, {{ n: txt.length, duration: d, ease: "none", onUpdate: () => {{ $(id).textContent = txt.slice(0, Math.round(o.n)); }} }}, t); }};

      tl.fromTo("#prog", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {TOTAL}, ease: "none" }}, 0);
      tl.fromTo("#grid", {{ x: 0, y: 0 }}, {{ x: -80, y: -240, duration: {TOTAL}, ease: "none" }}, 0);
      tl.set("#glow", {{ opacity: 0.25 }}, 0);
      tl.set("#flash", {{ opacity: 0 }}, 0);

{chr(10).join('      ' + j for j in J)}

      // karaoke captions
{chr(10).join('      ' + j for j in cj)}

      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
open(os.path.join(D, 'index.html'), 'w').write(html)
print('built', TOTAL, 's,', len(groups), 'caption groups,', len(FX), 'sfx,', len(lanes), 'sfx lanes')
print({i: (start[i], ends[i]) for i in start})
