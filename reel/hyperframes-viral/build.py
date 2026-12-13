import json, re, sys
import os
SP=os.path.dirname(os.path.abspath(__file__))  # run from reel/hyperframes-viral
base=open(f'{SP}/base-english.html').read()
variant=sys.argv[1]  # A, B or C

def words(v):
    d=json.load(open(f'{SP}/word-timings/{v}.json')); w=d if isinstance(d,list) else d.get('words',d)
    return [(x['start'],x['end']) for x in w]

def rep(s,a,b):
    assert a in s, a[:80]; return s.replace(a,b)

s=base
# ---------- layout: free a caption band at y 1150-1240 ----------
s=rep(s,'.toast { position: absolute; left: 120px; width: 660px; height: 128px;','.toast { position: absolute; left: 120px; width: 660px; height: 116px;')
s=rep(s,'id="s2-n1" class="toast" style="top: 380px"','id="s2-n1" class="toast" style="top: 370px"')
s=rep(s,'id="s2-n2" class="toast" style="top: 524px"','id="s2-n2" class="toast" style="top: 500px"')
s=rep(s,'id="s2-n3" class="toast" style="top: 668px"','id="s2-n3" class="toast" style="top: 630px"')
s=rep(s,'.stat { position: absolute; left: 120px; top: 830px; width: 660px; padding: 40px 44px;','.stat { position: absolute; left: 120px; top: 780px; width: 660px; padding: 32px 40px;')
s=rep(s,'.stat .n { font-weight: 900; font-size: 160px;','.stat .n { font-weight: 900; font-size: 140px;')
s=rep(s,'<div id="s2-src" class="src" style="top: 1200px; width: 660px">','<div id="s2-src" class="src" style="top: 1100px; width: 660px">')
s=rep(s,'top: 420px; width: 660px; height: 780px;','top: 420px; width: 660px; height: 720px;')
s=rep(s,'line-height: 1.45; height: 220px; }','line-height: 1.45; height: 190px; }')
s=rep(s,'.log { position: absolute; left: 32px; top: 340px;','.log { position: absolute; left: 32px; top: 305px;')
s=rep(s,'.chips { position: absolute; left: 28px; right: 28px; top: 590px;','.chips { position: absolute; left: 28px; right: 28px; top: 545px;')
for a,b in [('540','500'),('740','680'),('940','860')]:
    s=re.sub(r'(id="s5-r\d" class="row" style="top: )'+a+'px', r'\g<1>'+b+'px', s)
s=rep(s,'<div id="s5-src" class="src" style="top: 1130px">','<div id="s5-src" class="src" style="top: 1030px">')

# ---------- CTA + closing statement (copywriting skill) ----------
s=rep(s,'.btn { position: absolute; left: 120px; top: 860px; padding: 34px 64px; border-radius: 999px; background: var(--accent); color: #160902; font-weight: 900; font-size: 64px;',
        '.btn { position: absolute; left: 120px; top: 830px; padding: 30px 52px; border-radius: 999px; background: var(--accent); color: #160902; font-weight: 900; font-size: 50px;')
s=rep(s,'<div id="s7-tag" class="t" style="top: 580px; font-size: 60px; font-weight: 700; line-height: 1.1; letter-spacing: -0.02em">You build the agent.<br /><span class="acc">We handle the connections.</span></div>',
        '<div id="s7-tag" class="t" style="top: 580px; font-size: 60px; font-weight: 700; line-height: 1.1; letter-spacing: -0.02em">Your next agent<br />shouldn\'t wait on<br /><span class="acc">integrations.</span></div>')
s=rep(s,'<div id="s7-btn" class="btn">Start free →</div>','<div id="s7-btn" class="btn">Get 100K free calls →</div>')
s=rep(s,'<div id="s7-url" class="lbl" style="top: 1040px; font-size: 52px; color: var(--ink)">viasocket.com</div>','<div id="s7-url" class="lbl" style="top: 985px; font-size: 52px; color: var(--ink)">viasocket.com</div>')
s=rep(s,'<div id="s7-sub" class="src" style="top: 1120px">100K free tool calls every month</div>','<div id="s7-sub" class="src" style="top: 1055px">Every month · 2,300+ apps · 1 setup prompt</div>')
s=re.sub(r'<audio id="vo7"[^>]*></audio>','<audio id="vo7" src="assets/voice/v7.wav" data-start="23.4" data-duration="3.44" data-track-index="2" data-volume="1"></audio>',s)

# ---------- hook variants (viral-hooks skill: 3 hooks scored >= 7) ----------
HOOKS={
'A':dict(vo='hA',dur=3.20,html='''
          <div class="t" style="top: 380px; font-size: 104px">Your AI agent<br />can build<br />an app.</div>
          <div class="t acc" style="top: 740px; font-size: 88px; width: 780px">
            <span class="w"><span id="s1-w1">It</span></span> <span class="w"><span id="s1-w2">can't</span></span><br />
            <span class="w"><span id="s1-w3">send</span></span> <span class="w"><span id="s1-w4">one</span></span> <span class="w"><span id="s1-w5">email.</span></span>
          </div>''',
  js='''      punch("#s1-cam", 0);
      [["s1-w1", 1.99], ["s1-w2", 2.15], ["s1-w3", 2.45], ["s1-w4", 2.73], ["s1-w5", 2.93]].forEach(([id, t]) => tl.fromTo("#" + id, { yPercent: 110 }, { yPercent: 0, duration: 0.22, ease: "power4.out" }, t));
      tl.fromTo("#s1-w5", { x: 0 }, { x: 10, duration: 0.04, repeat: 5, yoyo: true, ease: "none" }, 3.02);
''',
  fx='<audio id="fx-hook1" src="assets/sfx/glitch.wav" data-start="3.0" data-duration="0.3" data-track-index="3" data-volume="0.3"></audio>'),
'B':dict(vo='hB',dur=2.38,html='''
          <div class="t" style="top: 380px; font-size: 100px">Still<br />hand-writing</div>
          <div id="s1-oauth" class="t acc" style="top: 590px; font-size: 230px; letter-spacing: -0.06em; width: auto">OAuth<div id="s1-strike" style="position: absolute; left: -10px; right: -10px; top: 52%; height: 22px; background: var(--ink); transform-origin: 0 50%"></div></div>
          <div class="t" style="top: 880px; font-size: 84px">
            <span class="w"><span id="s1-w1">for</span></span> <span class="w"><span id="s1-w2">your</span></span><br />
            <span class="w"><span id="s1-w3">AI</span></span> <span class="w"><span id="s1-w4">agent?</span></span>
          </div>''',
  js='''      punch("#s1-cam", 0);
      [["s1-w1", 1.6], ["s1-w2", 1.72], ["s1-w3", 1.98], ["s1-w4", 2.08]].forEach(([id, t]) => tl.fromTo("#" + id, { yPercent: 110 }, { yPercent: 0, duration: 0.22, ease: "power4.out" }, t));
      tl.fromTo("#s1-strike", { scaleX: 0 }, { scaleX: 1, duration: 0.22, ease: "power3.out" }, 2.6);
      tl.fromTo("#s1-oauth", { x: 0 }, { x: 10, duration: 0.04, repeat: 5, yoyo: true, ease: "none" }, 2.82);
''',
  fx='<audio id="fx-hook1" src="assets/sfx/glitch.wav" data-start="2.63" data-duration="0.3" data-track-index="3" data-volume="0.3"></audio>'),
'C':dict(vo='hC',dur=3.23,html='''
          <div class="t" style="top: 380px; font-size: 112px">One prompt.</div>
          <div id="s1-l2" class="t acc" style="top: 530px; font-size: 112px">2,300 apps.</div>
          <div id="s1-l3" class="t" style="top: 690px; font-size: 104px">Zero OAuth<br />code.</div>''',
  js='''      punch("#s1-cam", 0);
      tl.fromTo("#s1-l2", { opacity: 0, y: 50, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "back.out(1.8)" }, 0.83);
      tl.fromTo("#s1-l3", { opacity: 0, y: 50, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "back.out(1.8)" }, 2.06);
''',
  fx='<audio id="fx-hook1" src="assets/sfx/pop.wav" data-start="0.86" data-duration="0.27" data-track-index="3" data-volume="0.4"></audio>\n      <audio id="fx-hook2" src="assets/sfx/pop.wav" data-start="2.09" data-duration="0.25" data-track-index="3" data-volume="0.4" data-playback-rate="1.08"></audio>'),
}
H=HOOKS[variant]
s=re.sub(r'(<div id="s1-cam" class="cam">).*?(\n        </div>\n      </div>\n\n      <!-- S2)', lambda m: m.group(1)+H['html']+m.group(2), s, flags=re.S)
s=re.sub(r'      // S1 hook:.*?(      // S2 notification)', lambda m: '      // S1 hook (variant '+variant+')\n'+H['js']+'\n'+m.group(1), s, flags=re.S)
s=re.sub(r'<audio id="vo1"[^>]*></audio>', f'<audio id="vo1" src="assets/voice/{H["vo"]}.wav" data-start="0.05" data-duration="{H["dur"]:.2f}" data-track-index="2" data-volume="1"></audio>', s)
s=re.sub(r'<audio id="fx-glitch"[^>]*></audio>', H['fx'], s)

# ---------- karaoke captions (viral-video-creator skill) ----------
LINES=[('v2',3.35,'One in four | developers spends | 20+ _ hours | a week | on APIs.'),
       ('v4',8.8,'Paste one | setup prompt | into Cursor | or Claude Code. | Click Allow. | Your agent | is live.'),
       ('v5',14.0,'Free plan: | 100,000 tool calls | a month. | Composio: 10,000. | Zapier: 100 tasks.'),
       ('v6',20.6,'2,300 apps. | 50+ _ AI models.'),
       ('v7',23.4,'Your next agent | shouldn\'t wait | on integrations. | Connect it | free today.')]
caps=[]; cjs=[]; n=0
groups=[]
for v,off,text in LINES:
    W=words(v); toks=text.replace('|',' | ').split()
    flat=[t for t in toks if t!='|']
    assert len(flat)==len(W),(v,len(flat),len(W),flat)
    i=0; cur=[]
    for t in toks:
        if t=='|':
            groups.append(cur); cur=[]; continue
        st,en=W[i]; i+=1
        if t=='_': cur[-1][2]=off+en; continue
        cur.append([t,off+st,off+en])
    groups.append(cur)
for gi,g in enumerate(groups):
    st=g[0][1]-0.05
    nxt=groups[gi+1][0][1]-0.05 if gi+1<len(groups) else 99
    en=min(g[-1][2]+0.35, nxt)
    spans=[]
    for t,ws,we in g:
        n+=1; spans.append(f'<span id="cw{n}" class="k">{t}</span>')
        cjs.append(f'      tl.fromTo("#cw{n}", {{ color: "#8d8d93" }}, {{ color: "#ff6b35", duration: 0.05, ease: "none" }}, {ws:.2f});\n      tl.to("#cw{n}", {{ color: "#ffffff", duration: 0.08, ease: "none" }}, {min(max(we,ws+0.12), en-0.12):.2f});')
    caps.append(f'        <div id="cap{gi+1}" class="cap clip" data-start="{st:.2f}" data-duration="{en-st:.2f}">'+' '.join(spans)+'</div>')
caps_html='      <div id="caps" class="clip" data-start="0" data-duration="28" data-track-index="1" data-track-kind="captions">\n'+'\n'.join(caps)+'\n      </div>\n'
s=rep(s,'      <div id="flash"></div>', caps_html+'      <div id="flash"></div>')
s=rep(s,'      #flash {','      #caps { position: absolute; inset: 0; z-index: 30; }\n      .cap { position: absolute; left: 120px; top: 1160px; max-width: 660px; padding: 10px 22px; border-radius: 16px; background: rgba(0,0,0,0.74); font: 900 44px var(--font-display); line-height: 1.15; letter-spacing: -0.01em; }\n      .cap .k { color: #8d8d93; }\n      #flash {')
s=rep(s,'      window.__timelines["main"] = tl;','      // karaoke captions\n'+'\n'.join(cjs)+'\n\n      window.__timelines["main"] = tl;')
open(f'{SP}/index.html','w').write(s)
print('built',variant,'caption groups',len(groups),'words',n)
