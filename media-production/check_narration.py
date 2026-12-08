from pathlib import Path
from collections import Counter
import json,wave
ROOT=Path(__file__).resolve().parent/'animated-full'
data=json.loads((ROOT/'timeline.json').read_text(encoding='utf-8'))
counts=Counter();total=0
for film in data['films']:
    for index,scene in enumerate(film['scenes']):
        base=ROOT/film['id']/f'voice-{index:02}'
        metadata=json.loads(base.with_suffix('.json').read_text(encoding='utf-8'))
        assert metadata['text']==scene['speech']
        assert metadata['voice']==data['voice_cast'][scene['speaker']]
        with wave.open(str(base.with_suffix('.wav'))) as audio:
            assert audio.getnframes()>24000 and audio.getframerate()==24000 and audio.getnchannels()==1
        counts[metadata['voice']]+=1;total+=1
result={'status':'passed','utterances':total,'voice_counts':dict(counts),'checked':'Exact script/voice request metadata and nonempty 24kHz mono wave files'}
(ROOT/'casting-checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result))
