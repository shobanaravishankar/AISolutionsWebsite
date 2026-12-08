"""Apply consistent, word-weighted burned captions to the first animated render pass."""
from pathlib import Path
import json,subprocess,sys,os,shutil
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'animated-full'
LOCAL_FF=ROOT.parent/'demo-tools/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe'
FF=Path(os.environ.get('AI_DEMO_FFMPEG',str(LOCAL_FF) if LOCAL_FF.exists() else shutil.which('ffmpeg') or 'ffmpeg'))
data=json.loads((OUT/'timeline.json').read_text(encoding='utf-8'))
slug=sys.argv[1]
film=next(f for f in data['films'] if f['id'].endswith('_'+slug))
def stamp(seconds):
    cs=round(seconds*100);return f'{cs//360000}:{cs//6000%60:02}:{cs//100%60:02}.{cs%100:02}'
def escape(value):return value.replace('\\','\\\\').replace('{','\\{').replace('}','\\}')
header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1280
PlayResY: 720
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Segoe UI,28,&H00FFF4F7,&H00FFF4F7,&H001D0E0B,&H001D0E0B,0,0,0,0,100,100,0,0,1,0,0,7,58,58,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
events=[]
for scene in film['scenes']:
    role=scene['speaker']+' / '+('Jenny' if scene['speaker']=='AI assistant' else 'Neerja' if scene['speaker'] in ('Customer','Owner') else 'Aria')
    words=scene['speech'].split();cursor=scene['start']+scene['spoken_start']
    for index in range(0,len(words),22):
        chunk=words[index:index+22];end=cursor+scene['spoken_seconds']*len(chunk)/len(words)
        label='{\\fs16\\b1\\c&HFFB5CD&}'+escape(role.upper())+'{\\fs28\\b0\\c&HFFF4F7&}\\N'
        content='{\\pos(58,597)}'+label+escape(' '.join(chunk))
        events.append(f'Dialogue: 0,{stamp(cursor)},{stamp(end)},Default,,0,0,0,,{content}')
        cursor=end
    # Keep the disclosure visible in the intentional scene-reading pause.
    end=scene['start']+scene['duration']
    if end-cursor>.1:
        content='{\\pos(58,626)\\fs19\\c&HCDC0BA&}Fictional business · Synthetic voices · Proposed workflow requiring integrations'
        events.append(f'Dialogue: 0,{stamp(cursor)},{stamp(end)},Default,,0,0,0,,{content}')
ass=OUT/f'{slug}-captions.ass';ass.write_text(header+'\n'.join(events)+'\n',encoding='utf-8-sig')
final=OUT/f'{slug}-animated-v2.mp4';raw=OUT/f'{slug}-animated-render-v2.mp4'
if not raw.exists():
    assert final.resolve().parent==OUT.resolve() and raw.resolve().parent==OUT.resolve()
    final.rename(raw)
caption_filter=f'drawbox=x=37:y=587:w=1206:h=99:color=0x0B0E1D:t=fill,ass={ass.name}'
args=[str(FF),'-hide_banner','-loglevel','warning','-filter_complex_threads','2','-y','-i',str(raw)]
if slug=='finance':
    # The scan cannot show a confirmed page 2 before the missing-label check.
    scene=film['scenes'][7];start=scene['start'];end=scene['end'];duration=scene['duration']
    sprite=OUT/'finance-unknown-page.png'
    if not sprite.exists():
        from PIL import Image,ImageDraw
        from render_full_demos import page
        im=Image.new('RGBA',(201,238));page(ImageDraw.Draw(im),0,0,'?',0,missing=True,w=201,h=238);im.save(sprite)
    yy=f'202+floor(65*pow(1-clip(((t-{start})/{duration}-0.08)/0.28,0,1),3))'
    args+=['-i',str(sprite),'-filter_complex',f"[0:v][1:v]overlay=x=733:y='{yy}':enable='between(t,{start},{end})'[corrected];[corrected]{caption_filter}[v]",'-map','[v]','-map','0:a']
else:args+=['-vf',caption_filter]
args+=['-t',str(film['duration']),'-c:v','libx264','-threads','2','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',str(final)]
with (OUT/f'{slug}-caption-render.log').open('w') as log:
    result=subprocess.run(args,cwd=OUT,stderr=log)
assert result.returncode==0,(OUT/f'{slug}-caption-render.log').read_text()
print(f'Caption timing polished: {slug}',flush=True)
