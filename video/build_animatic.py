#!/usr/bin/env python3
"""Rough animatic of the Golden Lap film, built from the storyboard (storyboard/panels.json) as a HyperFrames project in animatic/.
A guide voice (the Mac's Daniel) reads each panel's draft line, so the timing is roughly real; footage that exists is cut in,
shots still to film show a TO SHOOT slate. Run from video/:  python3 build_animatic.py  then  cd animatic && npm run render"""
import json, os, re, subprocess, html
ROOT = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(ROOT, 'animatic', 'assets')
P = json.load(open(os.path.join(ROOT, 'storyboard', 'panels.json')))
SRC = {'film': 'film/assets/clips', 'tricks': 'raw/tricks', 'camera': 'raw/camera', 'stills': 'film/assets/stills', 'raw': 'raw', 'top': '..', 'papers': 'raw/papers', 'early': 'raw/early', 'v101': 'raw/v101'}
def asset(where, name):      # hard-link a source file into the project once
    dst = os.path.join(A, name)
    if not os.path.exists(dst): os.link(os.path.join(ROOT, SRC[where], name), dst)
    return 'assets/' + name
def has_audio(path): return bool(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', path]).strip())      # screen recordings have no sound track
GRADES = {'bw': 'hue=s=0,eq=contrast=1.08', 'half': 'hue=s=0.4', 'mid': 'hue=s=0.72'}
def graded(where, f, g):      # black and white at the start of the build; the colour comes in as the game comes together
    if not g: return asset(where, f)
    stem, ext = os.path.splitext(f); name = f'{stem}-{g}{ext}'; dst = os.path.join(A, name)
    if not os.path.exists(dst):
        src = os.path.join(ROOT, SRC[where], f)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', GRADES[g]] + (['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-g', '30', '-pix_fmt', 'yuv420p', '-c:a', 'copy'] if ext == '.mp4' else []) + [dst], check=True)
    return 'assets/' + name
def length(path): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).strip())
# footage per panel: (where, file, media start, weight). Images take no media start.
T = 'golden-lap-trailer-soon.mp4'
SHOTS = {
 'How a web page draws 3D': [('raw', 'demos-threejs.mp4', 0, 'abs', 33, {'grade': None}), ('tricks', 'car-apart-wire.mp4', 1, 1, {'grade': None})],
 'The first version: a toy': [('tricks', 'layers.mp4', 0.8, 0.8, {'grade': 'bw'}), ('early', 'v0.1-flat.mp4', 1, 1, {'grade': 'bw'}), ('early', 'v0.1.mp4', 1, 1.2, {'grade': 'half'})],
 'Action break: version two': [('early', 'v0.2.mp4', 2, 1)],
 'Looking: not quite': [('early', 'v0.1.mp4', 6, 1), ('early', 'v0.2.mp4', 6, 1), ('early', 'v0.3-crt.mp4', 4, 1)],
 'Sixty dots make a circuit': [('raw', 'demos-track.mp4', 0, 'abs', 28, {'grade': None}), ('tricks', 'climb-wire.mp4', 2, 1)],
 'Trick four: things that never move': [('camera', 'morph-still.mp4', 0, 'abs', 11), ('film', 'tunfast.mp4', 0.15, 0.6)],
 'So I asked for a paper, with mockups': [('papers', 'paper-next-steps-scroll.mp4', 0.5, 1.6), ('papers', 'paper-start-screen-top.png', 0, 0.6), ('stills', 'start-forecast.png', 0, 0.5)],
 'Playing it': [('film', 'lapgolden.mp4', 40, 1), ('stills', 'finish-board.png', 0, 0.4), ('film', 'laprain.mp4', 20, 1)],
 'Part one: art direction': [('tricks', 'layers.mp4', 9, 1)], 'Part two: game mechanics': [('film', 'laphud.mp4', 4, 1)], 'Part three: community': [('film', 'weather.mp4', 5, 1)],
 'You, to camera: the challenge': [],
 'Trick one: a low eye': [('camera', 'morph-height.mp4', 0, 'abs', 11), ('film', 'lapgolden.mp4', 10, 1)], 'Trick two: a very wide lens': [('camera', 'morph-lens.mp4', 0, 'abs', 11), ('film', 'lap.mp4', 20, 1)],
 'Trick three: blur that grows with speed': [('camera', 'morph-blur.mp4', 0, 'abs', 11), ('film', 'swoop.mp4', 4, 1)],
 'Hook: Lights out': [('top', T, 0, 1)], '"That isn\'t footage"': [('film', 'fx.mp4', 3.5, 1)], 'Title card': [('film', 'lapgolden.mp4', 30, 1)], '8am: the footage': [('film', 'laphud.mp4', 30, 1)],
 'Why is it so watchable?': [('raw', 'demos-golden.mp4', 0, 'abs', 25, {'grade': None})],
 'The box of tricks': [('tricks', 'tree-ball.mp4', 0.5, 1), ('tricks', 'forest-grows.mp4', 2, 1), ('tricks', 'car-apart-wire.mp4', 1, 1), ('tricks', 'textures-sheet.png', 0, 0.7)],
 'Online, with a leaderboard': [('film', 'laphud.mp4', 55, 1), ('raw', 'demos-spacefast.mp4', 0, 'abs', 26, {'grade': None})], 'The sound is the speed': [('raw', 'demos-engine.mp4', 0, 'abs', 31, {'grade': None})], 'Rain, by taste': [('film', 'swooprain.mp4', 4, 1), ('tricks', 'puddle-compare.png', 0, 0.8), ('film', 'raintunnel.mp4', 6, 1)],
 'A different sky every day': [('stills', 'start-forecast.png', 0, 0.6), ('film', 'weather.mp4', 0.5, 1), ('v101', 'dusk.mp4', 0, 1.1), ('v101', 'raindusk.mp4', 0, 0.6)],
 'But nobody can drive it': [('film', 'laphud.mp4', 6, 1)],
 'So I raced with my bare hands': [('raw', 'demos-hands.mp4', 0, 'abs', 28, {'grade': None}), ('stills', 'helmet-live.png', 0, 1)], 'And it drives': [('film', 'lapgolden.mp4', 60, 1)],
 'But then it breaks': [('film', 'newcorners.mp4', 4, 1)], 'So Claude built a black box': [('stills', 'diagnostics.png', 0, 1)], 'But then my brother tried it': [('stills', 'helmet-live.png', 0, 1), ('v101', 'levels.mp4', 0, 0.9, {'grade': None})],
 'So your phone is the wheel': [('stills', 'start.png', 0, 1), ('v101', 'phone.mp4', 0, 1, {'grade': None})], 'And the last hours: final notes': [('top', 'golden-lap-trailer-smudge.mp4', 2, 0.8), ('v101', 'gantry.mp4', 0, 1), ('v101', 'replay.mp4', 0, 1.2), ('film', 'swoop.mp4', 4.6, 0.8)],
 'The clock runs out': [('film', 'lapgolden.mp4', 74, 1)], 'Payoff: back to the tape': [('stills', 'finish-board.png', 0, 0.8), ('top', T, 17.7, 1.2)],
}
FIXED = {'Hook: Lights out': 17.7, 'Title card': 6.5}                     # the trailer runs its own length; the title card is short
TOSHOOT = {'Playing it': 'You side-on at the projector with the phone wheel, then your daughters, same angle; cut against their gameplay', 'You, to camera: the challenge': 'Just you, to camera: the challenge. Point at the screen on \'it\'s incredible\'', '8am: the footage': 'You on camera, the original YouTube Short beside you, pointing at it', 'But then it breaks': 'The steering dying mid-lap: COASTING, the car runs on into the barrier',
           'But then my brother tried it': 'Your brother at the laptop, hands up, crashing. Or you telling it to camera', 'So your phone is the wheel': 'Scanning the code; the phone becomes the wheel; driving on the projector'}
VOICE, RATE = 'Daniel', 182
def clean(vo): return re.sub(r'\s+', ' ', re.sub(r'\([^)]*\)', ' ', vo)).strip()
def hms(s): s = max(0, int(round(s))); return f'{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}'
def mins(c): d, hm = c.split(); h, m = map(int, hm.split(':')); return (1440 if d == 'SUN' else 0) + h * 60 + m      # minutes since Saturday midnight; the deadline, Sunday 08:00, is 1920
MILES = ['LOOK', 'TRACK', 'SOUND', 'DRIVABLE', 'PHONE', 'ONLINE', 'WEATHER', 'DAILY', 'FINISHED']
e = html.escape
vids, overlays, audios, tl = [], [], [], []
t, vi = 0.0, 0
for n, p in enumerate(P, 1):
    line = clean(p['vo']) if p['vo'] not in ('(none)', 'Nothing. Engine only.') else ''
    vlen = 0.0
    if line:
        wav = os.path.join(A, 'vo', f'p{n:02d}.wav')
        if not os.path.exists(wav) or os.path.getmtime(wav) < os.path.getmtime(os.path.join(ROOT, 'storyboard', 'panels.json')):
            aiff = wav[:-4] + '.aiff'; subprocess.run(['say', '-v', VOICE, '-r', str(RATE), '-o', aiff, line], check=True)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', aiff, '-ar', '48000', '-ac', '2', wav], check=True); os.remove(aiff)
        vlen = length(wav)
    dur = FIXED.get(p['title']) or round(max(p['d'] * 0.6, vlen + 1.4) if line else p['d'], 2)
    _fx = sum(s[4] for s in SHOTS[p['title']] if s[3] == 'abs')
    if _fx: dur = round(max(dur, _fx + 3), 2)      # a fixed-length demo always plays to its end, with a little after it
    # pictures: share the panel between its shots by weight; a clip shorter than its slot is played again from its start
    shots = SHOTS[p['title']]; fixed = sum(s[4] for s in shots if s[3] == 'abs'); W = sum(s[3] for s in shots if s[3] != 'abs') or 1; at = t
    for sh in shots:
        where, f, m0, w = sh[:4]; opt = sh[-1] if isinstance(sh[-1], dict) else {}
        slot = sh[4] if w == 'abs' else (dur - fixed) * w / W; src = graded(where, f, opt.get('grade', p.get('grade')) if 'grade' in opt else p.get('grade'))
        if w == 'abs' and p.get('gauge'): gauge_at = at
        if f.endswith('.png'):
            vids.append(f'      <img id="i{vi}" class="clip still" src="{src}" data-start="{at:.2f}" data-duration="{slot:.2f}" data-track-index="0" alt="">'); vi += 1
        else:
            L = length(os.path.join(ROOT, SRC[where], f)); left, ms = slot, min(m0, max(0, L - 1)); a2 = at
            vol = 1 if not line else 0.22
            while left > 0.1:
                seg = min(left, L - ms - 0.05)
                snd = 'data-has-audio="true" data-volume="' + str(vol) + '"' if has_audio(os.path.join(ROOT, SRC[where], f)) else 'muted'
                vids.append(f'      <video id="v{vi}" class="clip" src="{src}" {snd} playsinline data-start="{a2:.2f}" data-duration="{seg:.2f}" data-media-start="{ms:.2f}" data-track-index="0"></video>'); vi += 1
                a2 += seg; left -= seg; ms = 0
        at += slot
    if p['title'] == 'Title card':
        overlays.append(f'''      <div id="card" class="clip card" data-start="{t:.2f}" data-duration="{dur:.2f}" data-track-index="1"><div class="tl">This Little Thing.</div><div class="th">How I built a pro F1 game</div><div class="tw">with my friend <b>Claude</b> <span class="claude">✳</span> + <b>Spacefast</b> <span class="sf"></span></div><div class="tn">ONE DAY. NO CODE.</div></div>''')
    if p.get('act'):
        overlays.append(f'      <div id="act{n}" class="clip card act" data-start="{t:.2f}" data-duration="{dur:.2f}" data-track-index="1"><div class="tn">{e(p["act"])}</div><div class="th">{e(p["actname"])}</div><div class="tn">{e(p["actsub"])}</div></div>')
    if line:
        audios.append(f'      <audio id="vo{n}" class="clip" src="assets/vo/p{n:02d}.wav" data-start="{t + 0.4:.2f}" data-duration="{vlen:.2f}" data-track-index="5" data-volume="1"></audio>')
        raw = [s.strip() for s in re.split(r'(?<=[.?!])\s+', line) if s.strip()]; sents = []
        for s in raw:      # short sentences ride together, so no caption flashes by
            if sents and (len(sents[-1]) < 38 or len(s) < 14) and len(sents[-1]) + len(s) < 95: sents[-1] += ' ' + s
            else: sents.append(s)
        tot = sum(len(s) for s in sents); c0 = t + 0.4
        for k, s in enumerate(sents):
            sd = vlen * len(s) / tot
            overlays.append(f'      <div id="c{n}_{k}" class="clip cap" data-start="{c0:.2f}" data-duration="{sd:.2f}" data-track-index="4"><span>{e(s)}</span></div>'); c0 += sd
    if p['title'] not in ('Hook: Lights out', 'Title card') and not p.get('act') and not any('demos-' in s[1] for s in SHOTS[p['title']]):      # the explainers carry their own titles
        tag = {'box': f'INSIDE THE BLACK BOX · {p.get("box", "")}', 'action': 'ACTION', 'loop': 'LOOP', 'hook': 'HOOK', 'story': 'STORY'}[p['k']]
        overlays.append(f'      <div id="lb{n}" class="clip label k-{p["k"]}" data-start="{t:.2f}" data-duration="{dur:.2f}" data-track-index="2"><b>{n:02d}</b> {e(p["title"])}<i>{tag}</i></div>')
    if p.get('clock'):
        nxt = next((q['clock'] for q in P[n:] if q.get('clock')), p['clock'])
        overlays.append(f'      <div id="ck{n}" class="clip clock" data-start="{t:.2f}" data-duration="{dur:.2f}" data-track-index="3"><span id="ckt{n}">{p["clock"]}</span><small id="ckl{n}"></small></div>')
        a0, a1 = mins(p['clock']), mins(nxt)
        tl.append(f'{{ const o = {{ v: {a0} }}, el = document.getElementById("ckt{n}"), lf = document.getElementById("ckl{n}"); const f = () => {{ const m = Math.round(o.v), d = "SAT", h = Math.floor(m % 1440 / 60), mi = m % 60, L = Math.max(0, 1080 - m); el.textContent = d + " " + String(h).padStart(2, "0") + ":" + String(mi).padStart(2, "0"); lf.textContent = L ? Math.floor(L / 60) + "H " + String(L % 60).padStart(2, "0") + "M LEFT" : "TIME\u2019S UP"; }}; f(); tl.to(o, {{ v: {a1}, duration: {dur:.2f}, ease: "none", onUpdate: f }}, {t:.2f}); }}')
    elif p.get('tag'):
        overlays.append(f'      <div id="tg{n}" class="clip clock tag" data-start="{t:.2f}" data-duration="{dur:.2f}" data-track-index="3"><span>{e(p["tag"])}</span></div>')
    if p.get('mile'):
        done = MILES.index(p['mile'])
        chips = ''.join(f'<i class="{"on" if k < done else "now" if k == done else ""}">{m}</i>' for k, m in enumerate(MILES))
        overlays.append(f'      <div id="ms{n}" class="clip miles" data-start="{t + 0.8:.2f}" data-duration="4.2" data-track-index="10"><div id="msi{n}"><b>THE GAME SO FAR</b>{chips}</div></div>')
        tl.append(f'tl.fromTo("#msi{n}", {{ y: 30, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }}, {t + 0.8:.2f}); tl.to("#msi{n}", {{ opacity: 0, duration: 0.3 }}, {t + 4.6:.2f});')
    if p.get('beat'):
        overlays.append(f'      <div id="bt{n}" class="clip beat" data-start="{t:.2f}" data-duration="1.6" data-track-index="6"><span id="btw{n}">{p["beat"].upper()}…</span></div>')
        tl.append(f'tl.fromTo("#btw{n}", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2)" }}, {t:.2f}); tl.to("#btw{n}", {{ opacity: 0, duration: 0.3 }}, {t + 1.25:.2f});')
    ns = ([p['note']] if p.get('note') else []) + [x for x in p.get('notes', []) if x != p.get('note')]
    if ns:
        each = min(6.5, max(2.6, (dur - 0.6) / len(ns))); nt = t + 0.3
        who = p.get('noteby', "JAMES'S NOTE" if len(ns) == 1 else "JAMES'S NOTES").upper()
        for k, x in enumerate(ns):
            overlays.append(f'      <div id="nt{n}_{k}" class="clip note" data-start="{nt:.2f}" data-duration="{each:.2f}" data-track-index="8"><div id="ntc{n}_{k}" class="nc"><b>{e(who)}{f" · {k + 1}/{len(ns)}" if len(ns) > 1 else ""}</b><q>{e(x)}</q></div></div>')
            tl.append(f'tl.fromTo("#ntc{n}_{k}", {{ y: 30, opacity: 0, rotation: -4 }}, {{ y: 0, opacity: 1, rotation: -1.5, duration: 0.35, ease: "back.out(1.6)" }}, {nt:.2f});')
            nt += each
    if p.get('gauge'):
        gl, ga, gb, gu, gd = p['gauge']
        overlays.append(f'      <div id="gg{n}" class="clip gauge" data-start="{gauge_at:.2f}" data-duration="11" data-track-index="11"><b>{e(gl)}</b><span id="ggv{n}">{ga:.{gd}f}{e(gu)}</span><i class="gbar"><i id="ggb{n}"></i></i><small>SAME CAR · SAME SPEED</small></div>')
        tl.append(f'{{ const o = {{ k: 0 }}, v = document.getElementById("ggv{n}"), bar = document.getElementById("ggb{n}"); const f = () => {{ v.textContent = ({ga} + ({gb} - {ga}) * o.k).toFixed({gd}) + "{gu}"; bar.style.width = (100 * o.k) + "%"; }}; f(); '
                  f'tl.to(o, {{ k: 1, duration: 3, ease: "power1.inOut", onUpdate: f }}, {gauge_at + 3:.2f}); tl.to(o, {{ k: 0, duration: 0.8, ease: "power1.inOut", onUpdate: f }}, {gauge_at + 8.5:.2f}); }}')
    if p.get('fact'):
        overlays.append(f'      <div id="fa{n}" class="clip fact" data-start="{t + 0.6:.2f}" data-duration="{dur - 0.8:.2f}" data-track-index="9"><span id="fat{n}">{e(p["fact"])}</span></div>')
        tl.append(f'tl.fromTo("#fat{n}", {{ y: -20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }}, {t + 0.6:.2f});')
    if p['title'] in TOSHOOT:
        overlays.append(f'      <div id="ts{n}" class="clip shoot" data-start="{t:.2f}" data-duration="{dur:.2f}" data-track-index="7"><b>TO SHOOT</b>{e(TOSHOOT[p["title"]])}</div>')
    t += dur
END = round(t, 2)
open(os.path.join(ROOT, 'animatic', 'index.html'), 'w').write(f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: #0b0705; color: #f3e6c8; font-family: Inter, sans-serif; }}
      video, .still {{ position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; object-fit: contain; background: #0b0705; z-index: 1; }}
      video {{ object-fit: cover; }}
      .label {{ position: absolute; left: 60px; top: 48px; z-index: 5; font: 700 26px 'JetBrains Mono', monospace; color: #f3e6c8; background: rgba(11,7,5,.72); padding: 10px 16px; border-radius: 6px; }}
      .label b {{ color: #b5a58a; margin-right: 8px; }} .label i {{ font-style: normal; font-size: 22px; letter-spacing: .14em; margin-left: 18px; padding: 4px 10px; border-radius: 99px; background: #3a2a1f; vertical-align: 3px; }}
      .label i {{ color: #f3e6c8; }} .k-box i {{ background: #f0b53a; color: #1c110b; }} .k-action i {{ background: #2f9b96; color: #08201f; }} .k-loop i {{ background: #e0412a; color: #1c110b; }} .k-hook i {{ background: #e2562b; color: #1c110b; }}
      .clock {{ position: absolute; right: 60px; top: 48px; z-index: 5; font: 700 44px 'JetBrains Mono', monospace; color: #e0412a; background: rgba(11,7,5,.8); padding: 8px 18px 10px; border-radius: 6px; letter-spacing: .04em; text-align: right; }}
      .clock small {{ display: block; font: 700 22px 'JetBrains Mono', monospace; color: #f3e6c8; letter-spacing: .12em; margin-top: 2px; }}
      .clock.tag span {{ font-size: 26px; color: #f0b53a; letter-spacing: .1em; }}
      .miles {{ position: absolute; left: 0; right: 0; top: 700px; z-index: 9; text-align: center; }}
      .miles div {{ display: inline-flex; gap: 10px; align-items: center; background: rgba(11,7,5,.86); padding: 12px 18px; border-radius: 8px; }}
      .miles b {{ font: 700 22px 'JetBrains Mono', monospace; letter-spacing: .14em; color: #b5a58a; margin-right: 8px; }}
      .miles i {{ font: 700 24px 'JetBrains Mono', monospace; font-style: normal; padding: 6px 12px; border-radius: 5px; color: #b5a58a; border: 2px solid #3a2a1f; }}
      .miles i.on {{ color: #08201f; background: #2f9b96; border-color: #2f9b96; }} .miles i.now {{ color: #1c110b; background: #f0b53a; border-color: #f0b53a; }}
      .cap {{ position: absolute; left: 180px; width: 1560px; bottom: 50px; z-index: 6; text-align: center; }}
      .cap span {{ display: inline-block; font: 600 38px/1.3 Inter, sans-serif; color: #fff; background: rgba(0,0,0,.66); padding: 10px 22px; border-radius: 8px; }}
      .beat {{ position: absolute; inset: 0; z-index: 8; display: flex; align-items: center; justify-content: center; pointer-events: none; }}
      .beat span {{ display: inline-block; font-family: 'Archivo Black', sans-serif; font-size: 230px; color: #e0412a; transform: skewX(-10deg); text-shadow: 8px 8px 0 #1c110b; }}
      .shoot {{ position: absolute; right: 70px; top: 150px; z-index: 7; width: 900px; text-align: center; font: 600 30px Inter, sans-serif; color: #fff; background: rgba(160,30,20,.86); padding: 16px 26px; border-radius: 8px; }}
      .shoot b {{ display: block; font: 700 22px 'JetBrains Mono', monospace; letter-spacing: .3em; margin-bottom: 6px; color: #ffd9a8; }}
      .note {{ position: absolute; left: 70px; top: 150px; width: 760px; z-index: 9; }}
      .note .nc {{ background: #f3e2a4; color: #2a1810; padding: 18px 26px 22px; border-radius: 6px; box-shadow: 8px 8px 0 rgba(0,0,0,.45); }}
      .note b {{ display: block; font: 700 22px 'JetBrains Mono', monospace; letter-spacing: .16em; color: #8a3a1c; margin-bottom: 8px; }}
      .note q {{ display: block; font: italic 400 40px/1.25 'Playfair Display', serif; }}
      .fact {{ position: absolute; left: 160px; width: 1600px; top: 760px; z-index: 6; text-align: center; }}
      .fact span {{ display: inline-block; font: 400 46px 'Archivo Black', sans-serif; color: #1c110b; background: #f0b53a; padding: 10px 26px; border-radius: 6px; transform: skewX(-6deg); }}
      .gauge {{ position: absolute; right: 60px; top: 170px; z-index: 9; width: 520px; background: rgba(11,7,5,.86); padding: 18px 24px 20px; border-radius: 8px; border: 2px solid #f0b53a; }}
      .gauge b {{ display: block; font: 700 22px 'JetBrains Mono', monospace; letter-spacing: .16em; color: #f0b53a; }}
      .gauge span {{ display: block; font: 400 84px 'Archivo Black', sans-serif; color: #f3e6c8; line-height: 1.05; }}
      .gauge .gbar {{ display: block; height: 10px; background: #3a2a1f; border-radius: 99px; overflow: hidden; margin: 8px 0 12px; }} .gauge .gbar i {{ display: block; height: 100%; width: 0; background: #e0412a; }}
      .gauge small {{ display: block; font: 700 22px 'JetBrains Mono', monospace; letter-spacing: .14em; color: #2f9b96; }}
      .card {{ position: absolute; inset: 0; z-index: 4; background: rgba(28,17,11,.66); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px; text-align: center; }}
      .card .tl {{ font: 400 54px 'Playfair Display', serif; font-style: italic; color: #f0b53a; }}
      .card .th {{ font: 400 104px 'Archivo Black', sans-serif; color: #f3e6c8; text-shadow: 6px 6px 0 #e2562b, 12px 12px 0 #5e2414; }}
      .card .tw {{ font: 500 48px Inter, sans-serif; }} .card .claude {{ color: #d97757; }} .card .sf {{ display: inline-block; width: 40px; height: 40px; background: #3ddc84; border-radius: 8px; vertical-align: -4px; }}
      .act .th {{ font-size: 150px; }} .act .tn {{ color: #f0b53a; font-size: 34px; }}
      .card .tn {{ font: 700 30px 'JetBrains Mono', monospace; letter-spacing: .3em; color: #b5a58a; margin-top: 10px; }}
    </style>
  </head>
  <body>
    <!-- Golden Lap film, rough animatic. Generated by ../build_animatic.py from ../storyboard/panels.json. Guide voice only; replace with James's takes. -->
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1920" data-height="1080">
{chr(10).join(vids)}
{chr(10).join(overlays)}
{chr(10).join(audios)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      (() => {{
      const tl = gsap.timeline({{ paused: true }});
      {(chr(10) + '      ').join(tl)}
      tl.to({{}}, {{ duration: 0.01 }}, {END - 0.02});
      window.__timelines["main"] = tl;
      }})();
    </script>
  </body>
</html>
''')
print('animatic', END, 's =', f'{int(END // 60)}:{int(END % 60):02d}', '|', vi, 'shots')
