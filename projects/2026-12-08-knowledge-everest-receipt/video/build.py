#!/usr/bin/env python3
"""ใบเสร็จ EP1 เอเวอเรสต์: ประกอบคลิป (สูตร F editing-school: ตัวเลขบนใบเสร็จขยับแทนการตัด)
ใช้: python3 build.py <receipt-frames-dir> <out.mp4>"""
import json, subprocess, sys, pathlib
H = pathlib.Path(__file__).resolve().parent; P = H.parent; A = P/'assets'; F = A/'footage'
SFX = P.parents[1]/'.claude/skills/sound-effects/sfx'; PACK = pathlib.Path('/tmp/claude-0/-home-user-AI-Studio/54e923e6-8806-503a-9e44-12536c7e1c93/scratchpad/sfxsrc/cut2')
RC, OUT = sys.argv[1], sys.argv[2]
C = json.load(open(H/'cues.json')); END = C['end']; GAP_AT, GAP = 27.26, 0.45
# พื้นหลัง: ภาพจริง (Pixabay ติดแท็ก Everest/Khumbu) ตัดชนตรงต้นวลี; ช่วงหักมุมเป็นขาวดำมืด
SHOTS = [('pixabay-1408.mp4', 0.0, 1.38, 'vid'), ('px-10548389.jpg', 1.38, 6.35, 'fast'), ('px-413.jpg', 6.35, 12.6, ''), ('px-3872286.jpg', 12.6, 17.6, ''),
         ('px-5328691.jpg', 17.6, 21.2, ''), ('px-4477525.jpg', 21.2, 24.05, ''), ('px-1768095.jpg', 24.05, 27.7, ''),
         ('px-89590.jpg', 27.7, 38.55, 'dark'), ('px-7692599.jpg', 38.55, END, '')]
def run(c): subprocess.run(c, check=True)
inputs, fc = [], []
for i, (f, s, e, mode) in enumerate(SHOTS):
    d = e - s; n = round(d*30)
    if mode == 'vid':
        inputs += ['-ss', '0.0', '-t', f'{d:.3f}', '-i', str(F/f)]
        z = "if(lt(on,6),1.45-0.3*pow(on/6,0.5),1.15+0.04*on/30)"
    else:
        inputs += ['-framerate', '30', '-loop', '1', '-t', f'{d:.3f}', '-i', str(F/f)]
        z = f"1.0+0.16*on/{n}" if mode == 'fast' else f"1.0+0.06*on/{n}"
    g = 'eq=brightness=-0.16:saturation=0.15:contrast=1.1' if mode == 'dark' else 'eq=brightness=-0.10:saturation=1.05'
    if mode == 'fast': g = 'eq=brightness=-0.22:saturation=0.9'
    if mode == 'vid': fc.append(f"[{i}:v]fps=30,scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,eq=brightness=-0.05,gblur=sigma=8:enable='lt(t,0.15)',setsar=1,trim=0:{d:.3f},setpts=PTS-STARTPTS[b{i}]"); continue
    fc.append(f"[{i}:v]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='{z}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,{g},gblur=sigma=1.5,setsar=1,trim=0:{d:.3f}[b{i}]")
fc.append(''.join(f'[b{i}]' for i in range(len(SHOTS))) + f'concat=n={len(SHOTS)}:v=1:a=0[bg]')
k = len(SHOTS)
inputs += ['-framerate', '30', '-i', f'{RC}/%05d.png']
fc.append(f"[{k}:v]format=rgba[rc]")
fc.append("[bg][rc]overlay=0:0:shortest=1[v1]")
# แฟลชตอนหักมุม
T = C['twist']
fc.append(f"color=c=white:s=1080x1920:r=30:d=0.3,format=rgba,fade=t=out:st=0.033:d=0.2:alpha=1,setpts=PTS+{T-0.03:.3f}/TB[fl]")
fc.append("[v1][fl]overlay=eof_action=pass,format=yuv420p[vout]")
# เสียงพากย์ + ช่องเงียบ 0.45 วิ ก่อน "แต่บรรทัดสุดท้าย"
inputs += ['-i', str(A/'audio/vo-th.mp3')]; vo = k+1
fc.append(f"[{vo}:a]aresample=48000,asplit[va][vb];[va]atrim=0:{GAP_AT},asetpts=PTS-STARTPTS[v_a];"
          f"[vb]atrim={GAP_AT},asetpts=PTS-STARTPTS,adelay={int(GAP*1000)}|{int(GAP*1000)}[v_b];[v_a][v_b]concat=n=2:v=0:a=1,apad=whole_dur={END}[voice]")
# พื้นเสียง: ลมภูเขาจริง (ถึงหักมุม แล้วกลับมาเบาๆ ตอนจบ) + บรรยากาศมืดช่วงหักมุม
inputs += ['-i', str(A/'audio/wind.mp3'), '-i', str(A/'audio/dark.mp3'), '-stream_loop', '-1', '-i', str(A/'audio/bgm-el.mp3')]; wi, di, mi = k+2, k+3, k+4
fc.append(f"[{wi}:a]aresample=48000,atrim=0:{END},volume=3dB,volume='if(between(t,{T-0.4:.2f},{C['stamp']:.2f}),0,1)':eval=frame,afade=t=out:st={END-1.2:.2f}:d=1.2[wind]")
fc.append(f"[{di}:a]aresample=48000,volume=-16dB,atrim=0:{C['stamp']-T+0.5:.2f},adelay={int(T*1000)}|{int(T*1000)},afade=t=in:st={T:.2f}:d=0.3,afade=t=out:st={C['stamp']-0.3:.2f}:d=0.8[dark]")
sfx = [(0.0, PACK/'whoosh.wav', 0.5), (C['i_cnt'], SFX/'typing/fs-511418-data-reveal-sound.ogg', 0.35),
       (C['i_car1'], PACK/'pop.wav', 0.4), (C['i_car2'], PACK/'pop.wav', 0.4), (C['i_car3'], PACK/'pop.wav', 0.4),
       (C['paper_in']-0.05, SFX/'whoosh/fs-683101-quick-woosh.ogg', 0.5), (C['paper_in']+0.45, SFX/'glitch/fs-402451-fast-forward.ogg', 0.2)]
for r in ['r1', 'r2', 'r3', 'r4', 'r5', 'r6', 'r7', 'r9', 'total']:
    sfx.append((C[r], SFX/'click/kenney-interface-tick-001.ogg', 0.45))
sfx += [(T, SFX/'impact/fs-222517-dramatic-hit.ogg', 0.55), (C['r8'], SFX/'click/kenney-interface-tick-001.ogg', 0.45),
        (C['stamp'], SFX/'impact/kenney-impact-impactpunch-heavy-000.ogg', 0.5), (C['total']+0.05, PACK/'cash.wav', 0.4)]
labs = []
for j, (t, f, v) in enumerate(sfx):
    inputs += ['-i', str(f)]; ii = k+5+j
    fc.append(f"[{ii}:a]aresample=48000,volume={v},adelay={int(t*1000)}|{int(t*1000)}[s{j}]"); labs.append(f'[s{j}]')
fc.append(f"[{mi}:a]aresample=48000,atrim=0:{END},volume=-21dB,volume='if(between(t,{T-0.06:.2f},{C['stamp']:.2f}),0,if(gt(t,{C['stamp']:.2f}),0.55*min(1,(t-{C['stamp']:.2f})/0.8),1))':eval=frame,afade=t=out:st={END-1.0:.2f}:d=1.0[bgm]")
fc.append(f"[voice][wind][dark][bgm]{''.join(labs)}amix=inputs={4+len(labs)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9[aout]")
run(['ffmpeg', '-v', 'error', '-y', *inputs, '-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[aout]', '-t', f'{END}',
     '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-r', '30', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', OUT])
print('ok', OUT)
