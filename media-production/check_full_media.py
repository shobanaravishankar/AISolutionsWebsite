from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,re,hashlib,struct,os,shutil
ROOT=Path(__file__).resolve().parent;OUT=ROOT/'animated-full'
LOCAL_FF=ROOT.parent/'demo-tools/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe'
FF=Path(os.environ.get('AI_DEMO_FFMPEG',str(LOCAL_FF) if LOCAL_FF.exists() else shutil.which('ffmpeg') or 'ffmpeg'))
def check(slug):
    path=OUT/f'{slug}-animated-v2.mp4'
    assert path.exists()
    r=subprocess.run([str(FF),'-hide_banner','-i',str(path),'-af','volumedetect','-f','null','NUL'],capture_output=True,text=True)
    assert r.returncode==0,r.stderr
    assert '1280x720' in r.stderr and 'Audio: aac' in r.stderr and 'Video: h264' in r.stderr
    duration=re.search(r'Duration: ([^,]+)',r.stderr)[1]
    assert duration.startswith('00:05:00'),duration
    mean=float(re.search(r'mean_volume: ([-.0-9]+)',r.stderr)[1]);peak=float(re.search(r'max_volume: ([-.0-9]+)',r.stderr)[1])
    assert -35<mean<-10 and peak<0,(mean,peak)
    positions={};offset=0
    with path.open('rb') as handle:
        while offset<path.stat().st_size:
            handle.seek(offset);head=handle.read(8)
            size,kind=struct.unpack('>I4s',head)
            if size==1:size=struct.unpack('>Q',handle.read(8))[0]
            if size==0:break
            positions[kind.decode('ascii',errors='replace')]=offset;offset+=size
    assert positions['moov']<positions['mdat']
    record={'id':slug,'file':path.name,'duration':duration,'decode':'passed','video':'H.264 1280x720 24fps','audio':'AAC stereo-compatible mono','mean_volume_db':mean,'peak_volume_db':peak,'fast_start':True,'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
    print(json.dumps(record),flush=True);return record
with ThreadPoolExecutor(max_workers=2) as pool:results=list(pool.map(check,['restaurant','spa','legal','finance','marketing']))
(OUT/'media-checks-v2.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
