#!/usr/bin/env python3
"""ใบเสร็จ EP2 เงินเดือน 15,000: ประกอบคลิป (สูตร F editing-school: ตัวเลขบนใบเสร็จขยับแทนการตัด)
ใช้: python3 build.py <receipt-frames-dir> <out.mp4>"""
import json, subprocess, sys, pathlib
H = pathlib.Path(__file__).resolve().parent; P = H.parent; A = P/'assets'; F = A/'footage'
SFX = P.parents[1]/'.claude/skills/sound-effects/sfx'; PACK = pathlib.Path('/tmp/claude-0/-home-user-AI-Studio/54e923e6-8806-503a-9e44-12536c7e1c93/scratchpad/sfxsrc/cut2')
RC, OUT = sys.argv[1], sys.argv[2]
C = json.load(open(H/'cues.json')); END = C['end']; T = C['twist']
# พื้นหลัง: ภาพจริงจาก Pixabay ตัดชนตรงต้นวลี; ช่วงหักมุมเป็นขาวดำมืด
SHOTS = [('p1567283.jpg', 0.0, 2.88, 'fast'), ('p7425079.jpg', 2.88, 6.52, ''), ('p2690183.jpg', 6.52, 11.04, ''), ('p567735.jpg', 11.04, 16.92, ''),
         ('p7763724.jpg', 16.92, 22.58, ''), ('p1572349.jpg', 22.58, 27.44, ''), ('p1308093.jpg', 27.44, 30.70, ''), ('p3130240.jpg', 30.70, 32.84, ''),
         ('p2690183.jpg', 32.84, T, ''), ('p1567283.jpg', T, C['fin'], 'dark'), ('p7425079.jpg', C['fin'], END, 'dark')]
def run(c): subprocess.run(c, check=True)
inputs, fc = [], []
for i, (f, s, e, mode) in enumerate(SHOTS):
    d = e - s; n = round(d*30)
    inputs += ['-framerate', '30', '-loop', '1', '-t', f'{d:.3f}', '-i', str(F/f)]
    z = f"1.25-0.2*pow(on/{n},0.4)" if mode == 'fast' else f"1.0+0.06*on/{n}"
    g = {'dark': 'eq=brightness=-0.16:saturation=0.1:contrast=1.1', 'fast': 'eq=brightness=-0.2:saturation=1.0'}.get(mode, 'eq=brightness=-0.10:saturation=1.05')
    fc.append(f"[{i}:v]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,{g},gblur=sigma=1.5,setsar=1,trim=0:{d:.3f}[b{i}]")
fc.append(''.join(f'[b{i}]' for i in range(len(SHOTS))) + f'concat=n={len(SHOTS)}:v=1:a=0[bg]')
k = len(SHOTS)
inputs += ['-framerate', '30', '-i', f'{RC}/%05d.png']
fc.append(f"[{k}:v]format=rgba[rc]"); fc.append("[bg][rc]overlay=0:0:shortest=1[v1]")
fc.append(f"color=c=white:s=1080x1920:r=30:d=0.3,format=rgba,fade=t=out:st=0.033:d=0.2:alpha=1,setpts=PTS+{T-0.03:.3f}/TB[fl]")
fc.append("[v1][fl]overlay=eof_action=pass,format=yuv420p[vout]")
# เสียงพากย์ + ช่องเงียบก่อน "โพลหนึ่ง"
GA, G = C['gap_at'], C['gap']
inputs += ['-i', str(A/'audio/vo-th.mp3')]; vo = k+1
fc.append(f"[{vo}:a]aresample=48000,asplit[va][vb];[va]atrim=0:{GA},asetpts=PTS-STARTPTS[v_a];"
          f"[vb]atrim={GA},asetpts=PTS-STARTPTS,adelay={int(G*1000)}|{int(G*1000)}[v_b];[v_a][v_b]concat=n=2:v=0:a=1,apad=whole_dur={END}[voice]")
inputs += ['-i', str(A/'audio/dark.mp3'), '-stream_loop', '-1', '-i', str(A/'audio/bgm-el.mp3')]; di, mi = k+2, k+3
fc.append(f"[{di}:a]aresample=48000,volume=-15dB,atrim=0:{C['fin']-T+0.6:.2f},adelay={int(T*1000)}|{int(T*1000)},afade=t=in:st={T:.2f}:d=0.3,afade=t=out:st={C['fin']-0.2:.2f}:d=0.8[dark]")
X = lambda *p: SFX.joinpath(*p)
sfx = [(0.0, X('ding/fs-571513-soft-notifications-bell-ding-d.ogg'), 0.7), (C['q2'], PACK/'pop.wav', 0.35),
       (C['paper_in']-0.05, X('whoosh/fs-683101-quick-woosh.ogg'), 0.5), (C['paper_in']+0.45, X('glitch/fs-402451-fast-forward.ogg'), 0.22),
       (C['neg'], X('impact/kenney-impact-impactsoft-heavy-000.ogg'), 0.6), (C['r0']-0.02, PACK/'cash.wav', 0.4)]
for r in ['r1', 'r2', 'r3', 'r4', 'r5', 'r6', 'r7', 'r8', 'r9']:
    sfx.append((C[r], X('click/kenney-interface-tick-001.ogg'), 0.45))
sfx += [(C['a5']+0.1, X('glitch/kenney-interface-glitch-002.ogg'), 0.35), (T, X('impact/fs-222517-dramatic-hit.ogg'), 0.55),
        (C['st1'], X('impact/kenney-impact-impactpunch-heavy-000.ogg'), 0.5), (C['q15'], PACK/'pop.wav', 0.35), (C['qq'], PACK/'ding.wav', 0.3)]
labs = []
for j, (t, f, v) in enumerate(sfx):
    inputs += ['-i', str(f)]; ii = k+4+j
    fc.append(f"[{ii}:a]aresample=48000,volume={v},adelay={int(t*1000)}|{int(t*1000)}[s{j}]"); labs.append(f'[s{j}]')
fc.append(f"[{mi}:a]aresample=48000,atrim=0:{END},volume=-21dB,volume='if(between(t,{T-0.06:.2f},{C['fin']:.2f}),0,if(gt(t,{C['fin']:.2f}),0.7*min(1,(t-{C['fin']:.2f})/0.6),1))':eval=frame,afade=t=out:st={END-1.0:.2f}:d=1.0[bgm]")
fc.append(f"[voice][dark][bgm]{''.join(labs)}amix=inputs={3+len(labs)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,volume=1.6dB,alimiter=limit=0.79:level=disabled[aout]")
run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[aout]', '-t', f'{END}',
     '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', OUT])
print('ok', OUT)
