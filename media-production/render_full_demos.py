"""Animated, explicitly illustrative workflow films. No external business actions."""
from pathlib import Path
from PIL import Image,ImageDraw
import json,math,subprocess,sys
import render_animated_excerpt as gfx

ROOT=Path(__file__).resolve().parent;OUT=ROOT/'animated-full'
W,H,FPS=1280,720,24
MAP={
 'restaurant':['call','call','menu','menu','menu','ticket','ticket','gates','receipt','ticket','change','ready','message','gates','call','message','handoff','escalate','menu','trial'],
 'spa':['call','call','menu','menu','menu','menu','calendar','calendar','booking','gates','message','gates','message','gates','message','gates','call','message','handoff','report','trial'],
 'legal':['documents','call','verify','verify','checklist','documents','upload','ocr','ocr','escalate','escalate','documents','draft','draft','review','call','checklist','report','trial'],
 'finance':['checklist','call','verify','checklist','checklist','documents','sign','ocr','missing','upload','pages','escalate','escalate','gates','message','review','handoff','report'],
 'marketing':['campaign','brief','brief','assets','campaign','campaign','campaign','campaign','publish','publish','inquiry','inquiry','inquiry','assets','report','report','report','trial']}
BUSINESS={'restaurant':'HARBOR KITCHEN','spa':'WILLOW SPA','legal':'OAKBRIDGE','finance':'NORTHLINE','marketing':'CAMPAIGN STUDIO'}
CLIENT={'restaurant':'Alex','spa':'Jamie','legal':'Taylor','finance':'Client','marketing':'Business owner'}
NAMES={'restaurant':'Restaurant','spa':'Salon & spa','legal':'Legal services','finance':'Financial services','marketing':'Marketing'}
COLORS={'restaurant':'#FFD594','spa':'#BFE1DA','legal':'#D3C4F1','finance':'#B7D9F5','marketing':'#F2BED8'}
SPA_PHOTO=Image.open(ROOT/'preview/assets/business-demos/spa.webp').convert('RGB').resize((317,150))
text,para,box,pill,check,arrow,ease=gfx.text,gfx.para,gfx.box,gfx.pill,gfx.check,gfx.arrow,gfx.ease
WHITE,MUTED,GREEN,PURPLE,AMBER=gfx.WHITE,gfx.MUTED,gfx.GREEN,gfx.PURPLE,gfx.AMBER

def tile(d,x,y,w,h,title,detail='',accent=PURPLE):
    box(d,(x,y,x+w,y+h),'#1B2030','#615570',18)
    end=para(d,(x+20,y+17),title,23,w-40,accent,True)
    if detail:para(d,(x+20,end+12),detail,18,w-40,MUTED)

def page(d,x,y,label,t,missing=False,w=165,h=217):
    box(d,(x,y,x+w,y+h),'#232235' if missing else '#F2EDE4','#806F91',14)
    text(d,(x+20,y+15),'PAGE '+label,17,AMBER if missing else '#504759',True)
    if missing:
        text(d,(x+w/2-12,y+75),'?',42,AMBER,True)
        para(d,(x+20,y+146),'Check original labels',16,w-40,MUTED)
    else:
        for k in range(5):
            length=min(w-40,(w-40)*ease((t-.15*k)/.45))
            d.rounded_rectangle((x+20,y+60+k*24,x+20+max(1,length),y+65+k*24),2,fill='#ACA4AF')
        scan=y+45+(t*.22%1)*(h-67)
        d.line((x+10,int(scan),x+w-10,int(scan)),fill='#719C92',width=3)

def phone(d,slug,scene,t,x=80,y=202,w=300,h=339):
    box(d,(x,y,x+w,y+h),'#101522','#867594',28)
    text(d,(x+24,y+22),BUSINESS[slug],16,PURPLE,True)
    d.ellipse((x+w/2-34,y+78,x+w/2+34,y+146),fill='#4E3D65',outline=PURPLE,width=2)
    text(d,(x+w/2-10,y+88),CLIENT[slug][0],29,WHITE,True)
    name=scene.get('client_display',CLIENT[slug]);width=d.textlength(name,font=gfx.font(24,True))
    text(d,(x+w/2-width/2,y+163),name,24,WHITE,True)
    text(d,(x+52,y+204),'ILLUSTRATIVE DIALOGUE',15,MUTED)
    active=scene['spoken_start']<=t<scene['spoken_start']+scene['spoken_seconds']
    gfx.wavebars(d,x+60,y+264,t if active else 0,color=GREEN if scene['speaker'] in ('Customer','Owner') else PURPLE)
    text(d,(x+72,y+306),'Conversation in progress',13,MUTED)

def side(d,slug,scene,t):
    if scene['speaker'] in ('Customer','AI assistant','Owner'):
        phone(d,slug,scene,t)
    else:
        box(d,(55,205,405,535),'#141827','#65556E',24)
        text(d,(80,228),NAMES[slug].upper(),16,COLORS[slug],True)
        para(d,(80,273),scene['title'],31,295,WHITE,True)
        text(d,(80,460),'FICTIONAL SCENARIO',15,MUTED,True)
        gfx.wavebars(d,80,514,t,width=295,color=COLORS[slug])

def outcome(d,scene,p):
    # Scenario facts become visible in sequence, rather than one fixed paragraph.
    for i,state in enumerate(scene['state'][:3]):
        a=ease((p-.08-i*.08)/.12)
        if a<=0:continue
        x=460+i*257+int((1-a)*22)
        box(d,(x,505,x+242,574),'#151A29','#6A5A77',13)
        para(d,(x+13,517),state,17,216,GREEN if i==2 else MUTED)

def workflow(d,im,slug,i,scene,t,p,kind):
    x,y=465,202
    if kind in ('call','inquiry'):
        box(d,(x,y,1223,466),'#1A1B2D','#7F6798',23)
        role=scene['speaker']
        text(d,(x+28,y+24),'CUSTOMER CONVERSATION' if kind=='call' else 'CAMPAIGN INQUIRY',18,PURPLE,True)
        short=scene['speech']
        if len(short)>190:short=' '.join(short.split()[:29])+' …'
        reveal=min(len(short),int(max(0,t-.4)*29))
        para(d,(x+28,y+72),short[:reveal],27,700,WHITE)
        text(d,(x+28,y+225),'Full dialogue in the captions below',16,MUTED)
    elif kind=='menu':
        if slug=='restaurant':rows=[('Tomato basil pasta','$14 before tax','Approved recipe information'),('Vegetable rice bowl','Menu option','Ask about preferences')]
        else:rows=[('Swedish massage','Lighter pressure','Relaxation-focused service'),('Deep tissue massage','Firmer pressure','Confirm customer preference')]
        for k,(a,b,c) in enumerate(rows):
            dx=int((1-ease((p-.12*k)/.22))*90)
            tile(d,x+dx+k*380,y+15,355,235,a,b+'\n'+c,accent=COLORS[slug])
        pill(d,x+18,y+261,'BUSINESS-APPROVED INFORMATION',GREEN,690)
    elif kind in ('ticket','change'):
        modified=kind=='change' and p>.45
        gfx.order(d,500,178,t,modified=modified,reveal=(kind=='ticket' and i<7))
        if kind=='change' and modified:d.rounded_rectangle((516,317,1087,403),14,outline=GREEN,width=3)
    elif kind=='receipt':
        a=ease((p-.15)/.42);xx=int(485+265*a)
        tile(d,xx,238,320,180,'ORDER #1042','2 pastas · pickup 6:30 PM',COLORS[slug])
        arrow(d,825,447,1180,447,t)
        pill(d,499,428,'KITCHEN RECEIPT RECEIVED' if p>.64 else 'SUBMITTED · WAITING FOR RECEIPT',GREEN if p>.64 else AMBER,684)
    elif kind=='ready':
        for k,title in enumerate(['RECEIVED','PREPARING','READY']):
            xx=x+k*258;box(d,(xx,y,xx+243,467),'#1A2030','#66566F',16);text(d,(xx+16,y+17),title,17,GREEN if k==2 else MUTED,True)
        xx=int(x+271+258*ease((p-.15)/.37))
        tile(d,xx,274,217,159,'#1042 · Alex','2 pastas\nBoth no onions',GREEN)
    elif kind in ('gates','escalate','checklist','brief'):
        text(d,(x+15,y+3),'CHECK BEFORE ACTING' if kind=='gates' else 'REVIEW WORKSPACE',19,COLORS[slug],True)
        for k,state in enumerate(scene['state'][:3]):
            a=ease((p-.08-k*.16)/.14)
            if a<=0:continue
            xx=x+int((1-a)*60);yy=y+48+k*70
            box(d,(xx,yy,xx+745,yy+59),'#202C35' if kind!='escalate' else '#382C2E','#59776F' if kind!='escalate' else '#98756B',14)
            if kind=='escalate':text(d,(xx+18,yy+13),'!',25,AMBER,True)
            else:check(d,xx+20,yy+20)
            para(d,(xx+57,yy+12),state,21,661,WHITE)
    elif kind in ('calendar','booking'):
        box(d,(x,y,1220,468),'#F1EDE5','#D7CCC2',20)
        text(d,(x+25,y+17),'DEMO CALENDAR · TOMORROW',20,'#4B4155',True)
        slots=[('2:00 PM','60-minute massage'),('3:30 PM','60-minute massage')]
        for k,(time,service) in enumerate(slots):
            xx=x+23+k*365;selected=k==0 and p>.35
            box(d,(xx,y+70,xx+343,y+201),'#D7E8DF' if selected else '#FFFFFF','#6B9A86' if selected else '#D6CED7',16)
            text(d,(xx+22,y+84),time,31,'#33493F',True);text(d,(xx+22,y+130),service,19,'#665B6D')
            if selected:check(d,xx+292,y+166,'#3C7A63')
        text(d,(x+25,y+223),'BOOKING SAVED · SCENARIO RECEIPT' if kind=='booking' and p>.55 else 'CHECK AVAILABILITY AGAIN BEFORE SAVING',17,'#645064',True)
    elif kind in ('message','handoff'):
        text(d,(x+17,y+5),'STAFF HANDOFF' if kind=='handoff' else 'SIMULATED MESSAGE',20,COLORS[slug],True)
        if kind=='handoff':
            for k,state in enumerate(scene['state'][:3]):
                a=ease((p-.1-k*.12)/.16)
                if a<=0:continue
                xx=x+20+int((1-a)*70);yy=y+53+k*69
                box(d,(xx,yy,xx+669,yy+57),'#263D38','#719C8A',15)
                para(d,(xx+18,yy+12),state,22,630)
        else:
            short=scene['speech']
            if len(short)>240:short=' '.join(short.split()[:38])+' …'
            a=ease(p/.2);xx=x+20+int((1-a)*50)
            box(d,(xx,y+52,xx+705,y+251),'#403153','#9479AF',18)
            count=min(len(short),int(max(0,t-.3)*35))
            para(d,(xx+24,y+76),short[:count],25,657)
        if kind=='handoff':arrow(d,421,345,461,345,t)
    elif kind=='verify':
        box(d,(x,y,1220,467),'#1B2131','#6D5E7D',22)
        cx=x+130
        d.arc((cx-45,y+47,cx+45,y+142),180,360,fill=PURPLE,width=7)
        box(d,(cx-63,y+99,cx+63,y+202),'#4F3D6F','#BC9DE3',16)
        d.ellipse((cx-6,y+134,cx+6,y+147),fill=WHITE);d.line((cx,y+146,cx,y+164),fill=WHITE,width=4)
        para(d,(x+247,y+47),'Verify identity. Limit access to the right record.',29,462,WHITE,True)
        for k in range(6):
            xx=x+250+k*51;box(d,(xx,y+166,xx+38,y+205),'#2B2D42','#756786',7)
            if p>.1+k*.09:d.ellipse((xx+15,y+181,xx+23,y+189),fill=GREEN)
        text(d,(x+247,y+225),'Illustrated authorization step',17,MUTED)
    elif kind in ('documents','upload','ocr','missing','pages'):
        labels=['1','2','3']
        if kind=='missing':labels=['1','2?','3']
        if slug=='finance' and i==7:labels=['1','?','3']
        for k,label in enumerate(labels):
            yy=y+int((1-ease((p-k*.08)/.28))*65)
            unknown_page=k==1 and (kind=='missing' or (slug=='finance' and i==7))
            page(d,x+35+k*233,yy,label,t+k,missing=unknown_page,w=201,h=238)
        if kind=='upload':
            d.rounded_rectangle((x+30,452,x+715,460),4,fill='#443E54')
            d.rounded_rectangle((x+30,452,x+30+max(1,int(685*ease(p/.8))),460),4,fill=GREEN)
        elif kind=='ocr':text(d,(x+35,447),'SOURCE PAGE → EXTRACTED TEXT → REVIEW',17,GREEN,True)
        elif kind=='pages':text(d,(x+35,447),'EXPECTED LABELS PRESENT · ADVISER REVIEW REMAINS',16,GREEN,True)
    elif kind in ('draft','sign'):
        box(d,(x+20,y,1205,469),'#F2EEE6','#D8CBD0',18)
        text(d,(x+47,y+20),'DRAFT · NOT SENT' if kind=='draft' else 'SERVICE AGREEMENT · CLIENT SIGNS',19,'#825B71',True)
        lines=['Dear Taylor,','We have received your document.','Your question is included for review.','The team will confirm the next steps.'] if kind=='draft' else ['Please review the agreement.','The client controls the signing step.','A completed provider record is required.']
        chars=int(max(0,t-.5)*22);full='\n'.join(lines)
        for k,line in enumerate(lines):
            text(d,(x+47,y+73+k*34),line[:max(0,chars)],23,'#403749');chars-=len(line)+1
        if kind=='sign':
            d.line((x+48,y+225,x+577,y+225),fill='#9D8C9C',width=2)
            text(d,(x+48,y+231),'Signature pending · illustrative portal',16,'#7C6B7D')
    elif kind in ('review','publish'):
        steps=['Draft','Human review','Confirmed action'] if kind=='review' else ['Approved content','Connected channels','Provider status']
        if slug=='finance':steps=['Signed agreement','Document package','Ready for adviser']
        for k,step in enumerate(steps):
            xx=x+24+k*250;reached=p>.15+k*.21
            box(d,(xx,y+65,xx+221,y+229),'#263D38' if reached else '#242638',GREEN if reached else '#665572',18)
            text(d,(xx+24,y+86),str(k+1).zfill(2),25,GREEN if reached else MUTED,True)
            para(d,(xx+24,y+132),step,23,173,WHITE,True)
            if k<2:arrow(d,xx+222,y+147,xx+246,y+147,t)
        text(d,(x+34,y+243),'Simulated approvals and receipts · failures stay visible',18,MUTED)
    elif kind=='campaign':
        box(d,(x+10,y,812,471),'#F1EDE7','#D9CDD6',20)
        im.paste(SPA_PHOTO,(x+22,y+12));d=ImageDraw.Draw(im)
        text(d,(x+25,y+176),'Make time for a refresh.' if i>=7 else 'A little time for yourself?',22,'#433747',True)
        text(d,(x+25,y+214),'Express Facial · 30 minutes',18,'#766376')
        tile(d,842,y+15,365,231,'Email draft','Approved service facts.\nApproved photo and booking link.\nOwner review required.',COLORS[slug])
        length=int(305*ease(p/.8));d.rounded_rectangle((867,y+216,867+max(length,1),y+221),2,fill=GREEN)
    elif kind=='assets':
        labels=['Approved photo','Service facts','Booking route'] if i<10 else ['Restaurant special','Legal checklist','Finance event']
        descriptions=['Fictional spa campaign','Express Facial · 30 minutes','Connected availability'] if i<10 else ['Approved offer','Staff-reviewed material','Approved education']
        for k,(label,description) in enumerate(zip(labels,descriptions)):
            xx=x+20+k*250;yy=y+25+int((1-ease((p-k*.08)/.25))*55)
            tile(d,xx,yy,225,219,label,description,COLORS[slug])
    elif kind=='report':
        labels=['Work completed','Human review','Measured outcome'] if slug!='marketing' else ['Visits','Inquiries','Confirmed outcomes']
        for k,label in enumerate(labels):
            xx=x+19+k*250
            tile(d,xx,y+34,225,197,label,'—\nConnect verified data',GREEN if k==2 else PURPLE)
            if k<2:arrow(d,xx+226,y+145,xx+247,y+145,t)
        text(d,(x+24,y+244),'No measured result or guaranteed return claimed',18,MUTED)
    elif kind=='trial':
        for k,label in enumerate(['Agree scope','Connect & test','Measure results']):
            yy=y+40+int((1-ease((p-k*.12)/.27))*70)
            tile(d,x+20+k*250,yy,225,186,label,'One defined workflow' if k==0 else 'Human review retained' if k==1 else 'Use observed outcomes',COLORS[slug])
        text(d,(x+24,y+248),'Integration readiness comes before a customer trial.',18,MUTED)

def render(film,i,t,global_t,bg):
    slug=film['id'].split('_',1)[1];scene=film['scenes'][i];p=min(1,t/scene['duration']);kind=MAP[slug][i]
    if slug=='legal' and i in (15,16):scene={**scene,'client_display':'New client'}
    if slug=='marketing' and scene['speaker']=='Customer':scene={**scene,'client_display':'Customer'}
    dx=int(45+26*math.sin(global_t*.027));dy=int(25+11*math.sin(global_t*.031))
    im=bg.crop((dx,dy,dx+W,dy+H)).convert('RGBA');im.alpha_composite(gfx.MASK);d=ImageDraw.Draw(im)
    box(d,(38,29,77,68),'#B79ADB',None,10);text(d,(46,31),'ai',23,'#171225',True)
    text(d,(94,37),'AI FOR PURE PUBLIC USE',17,WHITE,True)
    pill(d,874,33,'ILLUSTRATIVE · SIMULATED EVENTS',PURPLE,366)
    text(d,(42,86),BUSINESS[slug]+' / '+str(i+1).zfill(2)+' OF '+str(len(film['scenes'])),16,COLORS[slug],True)
    text(d,(42,116),scene['title'],34,WHITE,True)
    side(d,slug,scene,t);workflow(d,im,slug,i,scene,t,p,kind)
    d=ImageDraw.Draw(im)
    if kind not in ('trial','report'):outcome(d,scene,p)
    # Captions follow the trimmed voice segment, not a guessed fixed scene interval.
    if scene['spoken_start']<=t<=scene['spoken_start']+scene['spoken_seconds']:
        line=scene['speech'];lines=gfx.wrap(d,line,21,1158)
        # Long utterances are split into time-weighted caption chunks of at most 22 words.
        words=line.split();chunks=[' '.join(words[j:j+22]) for j in range(0,len(words),22)]
        word_position=int((t-scene['spoken_start'])/scene['spoken_seconds']*len(words))
        position=min(len(chunks)-1,word_position//22)
        lines=gfx.wrap(d,chunks[position],21,1158);height=41+28*len(lines);yy=685-height
        box(d,(38,yy,1242,685),'#0B0E1D','#4B425C',14)
        role=scene['speaker']+' / '+('Jenny' if scene['speaker']=='AI assistant' else 'Neerja' if scene['speaker'] in ('Customer','Owner') else 'Aria')
        text(d,(58,yy+9),role.upper(),13,GREEN if scene['speaker'] in ('Customer','Owner') else PURPLE,True)
        for k,line in enumerate(lines):text(d,(58,yy+32+k*28),line,21)
    else:text(d,(44,638),'Fictional business · Synthetic voices · Proposed workflow requiring integrations',18,MUTED)
    d.rounded_rectangle((40,701,1240,705),2,fill='#49414F');d.rounded_rectangle((40,701,40+max(1,1200*min(1,global_t/film['duration'])),705),2,fill=COLORS[slug])
    return im.convert('RGB')

def main():
    data=json.loads((OUT/'timeline.json').read_text(encoding='utf-8'))
    selected=sys.argv[1] if len(sys.argv)>1 and not sys.argv[1].startswith('--') else None
    for film in data['films']:
        slug=film['id'].split('_',1)[1]
        if selected and slug!=selected:continue
        assert len(MAP[slug])==len(film['scenes']),(slug,len(MAP[slug]),len(film['scenes']))
        folder=OUT/film['id'];bg=Image.open(ROOT/f'preview/assets/business-demos/{slug}.webp').convert('RGB').resize((1422,800),Image.Resampling.LANCZOS)
        if '--stills' in sys.argv:
            thumbs=[]
            for i,scene in enumerate(film['scenes']):
                t=scene['duration']*.68;im=render(film,i,t,scene['start']+t,bg);im.save(folder/f'frame-{i:02}.jpg',quality=88);thumbs.append(im.resize((426,240)))
            sheet=Image.new('RGB',(1278,math.ceil(len(thumbs)/3)*240))
            for i,thumb in enumerate(thumbs):sheet.paste(thumb,((i%3)*426,(i//3)*240))
            sheet.save(folder/'storyboard.jpg',quality=92);print(f'{slug} storyboard ready',flush=True);continue
        output=OUT/f'{slug}-animated-v2.mp4'
        args=[str(gfx.FF),'-hide_banner','-loglevel','warning','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','pipe:0','-i',str(folder/'soundtrack.wav'),'-t',str(film['duration']),'-c:v','libx264','-threads','2','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',str(output)]
        with (folder/'render.log').open('w') as log:
            proc=subprocess.Popen(args,stdin=subprocess.PIPE,stderr=log);idx=0
            try:
                for number in range(math.ceil(film['duration']*FPS)):
                    now=number/FPS
                    while idx<len(film['scenes'])-1 and now>=film['scenes'][idx+1]['start']:idx+=1
                    proc.stdin.write(render(film,idx,now-film['scenes'][idx]['start'],now,bg).tobytes())
                    if number%(FPS*30)==0:print(f'{slug}: {now:.0f}/{film["duration"]:.0f}s',flush=True)
            finally:proc.stdin.close()
            if proc.wait():raise RuntimeError((folder/'render.log').read_text())
        print(f'COMPLETE {slug}: {output.stat().st_size} bytes',flush=True)

if __name__=='__main__':main()
