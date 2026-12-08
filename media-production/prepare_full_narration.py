from pathlib import Path
import asyncio,json,subprocess,wave,hashlib,os,shutil
import edge_tts

ROOT=Path(__file__).resolve().parent; OUT=ROOT/'animated-full';OUT.mkdir(exist_ok=True)
DATA=json.loads((ROOT/'reviewed-campaign.json').read_text(encoding='utf-8'))
LOCAL_FF=ROOT.parent/'demo-tools/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe'
FF=Path(os.environ.get('AI_DEMO_FFMPEG',str(LOCAL_FF) if LOCAL_FF.exists() else shutil.which('ffmpeg') or 'ffmpeg'))
VOICE={'AI assistant':'en-US-JennyNeural','Customer':'en-IN-NeerjaExpressiveNeural','Owner':'en-IN-NeerjaExpressiveNeural','Narrator':'en-US-AriaNeural','Adviser':'en-US-AriaNeural','Lawyer':'en-US-AriaNeural'}

async def main():
    sem=asyncio.Semaphore(3)
    async def generate(film,i,scene):
        folder=OUT/film['id'];folder.mkdir(exist_ok=True)
        name=folder/f'voice-{i:02}';mp3=name.with_suffix('.mp3');wav=name.with_suffix('.wav');meta=name.with_suffix('.json')
        role=scene['speaker'];rate='+3%' if role=='Narrator' else '+0%'
        key={'voice':VOICE[role],'rate':rate,'text':scene['speech']}
        cached=meta.exists() and json.loads(meta.read_text())==key and wav.exists()
        if not cached:
            async with sem:
                await edge_tts.Communicate(scene['speech'],VOICE[role],rate=rate).save(str(mp3))
            filt='silenceremove=start_periods=1:start_duration=0.02:start_threshold=-50dB:start_silence=0.07,areverse,silenceremove=start_periods=1:start_duration=0.02:start_threshold=-50dB:start_silence=0.12,areverse'
            subprocess.run([str(FF),'-hide_banner','-loglevel','error','-y','-i',str(mp3),'-af',filt,'-ar','24000','-ac','1','-c:a','pcm_s16le',str(wav)],check=True)
            meta.write_text(json.dumps(key,ensure_ascii=False),encoding='utf-8')
        with wave.open(str(wav)) as handle:raw=handle.readframes(handle.getnframes())
        print(f"{film['id']} {i+1:02}: {len(raw)/48000:.1f}s",flush=True)
        return raw
    jobs=[(film,i,scene) for film in DATA['films'] for i,scene in enumerate(film['scenes'])]
    results=await asyncio.gather(*(generate(*job) for job in jobs))
    lookup={(film['id'],i):raw for (film,i,_),raw in zip(jobs,results)}
    for film in DATA['films']:
        folder=OUT/film['id'];pcm=bytearray();cursor=0
        speech=sum(len(lookup[film['id'],i])/48000 for i in range(len(film['scenes'])))
        # Natural pacing takes precedence over speeding speech to hit an arbitrary runtime.
        target=max(300,speech+len(film['scenes'])*.7)
        gap=(target-speech)/len(film['scenes'])
        for i,scene in enumerate(film['scenes']):
            raw=lookup[film['id'],i];dur=len(raw)/48000
            lead=.18;tail=gap-lead
            scene.update(start=round(cursor,3),duration=round(dur+gap,3),spoken_start=round(lead,3),spoken_seconds=round(dur,3),end=round(cursor+dur+gap,3),voice=VOICE[scene['speaker']])
            pcm.extend(bytes(round(lead*24000)*2));pcm.extend(raw);pcm.extend(bytes(round(tail*24000)*2));cursor+=dur+gap
        with wave.open(str(folder/'soundtrack.wav'),'wb') as handle:
            handle.setnchannels(1);handle.setsampwidth(2);handle.setframerate(24000);handle.writeframes(pcm)
        film['duration']=round(len(pcm)/48000,3)
        print(f"READY {film['id']} {film['duration']:.1f}s, spoken {speech:.1f}s",flush=True)
    DATA['voice_cast']=VOICE
    DATA['release_status']='Revised animated workflow production; awaiting final QA and origin reconciliation.'
    (OUT/'timeline.json').write_text(json.dumps(DATA,ensure_ascii=False,indent=2),encoding='utf-8')

asyncio.run(main())
