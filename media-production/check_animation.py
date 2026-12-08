from pathlib import Path
from PIL import Image,ImageChops
import json,subprocess,os,shutil
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'animated-full'
LOCAL_FF=ROOT.parent/'demo-tools/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe'
FF=Path(os.environ.get('AI_DEMO_FFMPEG',str(LOCAL_FF) if LOCAL_FF.exists() else shutil.which('ffmpeg') or 'ffmpeg'))
data=json.loads((OUT/'timeline.json').read_text(encoding='utf-8'))
cases={'restaurant':(10,10,(500,320,1100,405),'order modification'),
       'spa':(8,8,(465,420,1220,469),'saved booking receipt'),
       'legal':(13,13,(485,202,1205,469),'draft generation'),
       'finance':(8,10,(733,202,934,440),'missing versus supplied page'),
       'marketing':(8,8,(465,202,1220,469),'approval and publishing stages')}
results=[]
for film in data['films']:
    slug=film['id'].split('_',1)[1];folder=OUT/film['id']
    for i,scene in enumerate(film['scenes']):
        meta=json.loads((folder/f'voice-{i:02}.json').read_text(encoding='utf-8'))
        expected='en-US-JennyNeural' if scene['speaker']=='AI assistant' else 'en-IN-NeerjaExpressiveNeural' if scene['speaker'] in ('Customer','Owner') else 'en-US-AriaNeural'
        assert meta['voice']==expected and meta['text']==scene['speech']
    first,last,region,meaning=cases[slug];images=[]
    for label,index,fraction in [('before',first,.04),('after',last,.72)]:
        scene=film['scenes'][index];timestamp=scene['start']+scene['duration']*fraction
        dest=folder/f'encoded-{label}.png'
        subprocess.run([str(FF),'-hide_banner','-loglevel','error','-y','-ss',str(timestamp),'-i',str(OUT/f'{slug}-animated-v2.mp4'),'-frames:v','1',str(dest)],check=True)
        images.append(Image.open(dest).convert('RGB').crop(region))
    diff=ImageChops.difference(*images).convert('L')
    changed=sum(n for level,n in enumerate(diff.histogram()) if level>15)
    assert changed>500,(slug,changed)
    results.append({'id':slug,'workflow_change':meaning,'changed_pixels_above_15':changed,'voice_cast_metadata':'passed','decoded_frame_comparison':'passed'})
(OUT/'animation-checks.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print(json.dumps(results))
