"""Deterministic motion graphics, not a screen recording or an actual business action."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json,math,subprocess,wave,os,shutil

ROOT=Path(__file__).resolve().parent; OUT=ROOT/'animation-review'
DATA=json.loads((OUT/'timeline.json').read_text())
LOCAL_FF=ROOT.parent/'demo-tools/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe'
FF=Path(os.environ.get('AI_DEMO_FFMPEG',str(LOCAL_FF) if LOCAL_FF.exists() else shutil.which('ffmpeg') or 'ffmpeg'))
W,H,FPS=1280,720,24
BG=Image.open(ROOT/'preview/assets/business-demos/restaurant.webp').convert('RGB').resize((1422,800),Image.Resampling.LANCZOS)
MASK=Image.new('RGBA',(W,H));md=ImageDraw.Draw(MASK)
for x in range(W):md.line((x,0,x,H),fill=(9,11,23,int(110+105*x/W)))
FONTS={}
WHITE='#F7F4FF'; MUTED='#BAB7CD'; PURPLE='#CDB5FF'; GREEN='#8FE1BD'; AMBER='#FFD594'; DARK='#141624'
def font(size,bold=False):
    key=(size,bold)
    if key not in FONTS:FONTS[key]=ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib.ttf' if bold else 'segoeui.ttf'),size)
    return FONTS[key]
def ease(t):t=max(0,min(1,t));return 1-(1-t)**3
def text(d,xy,value,size=22,color=WHITE,bold=False):d.text(xy,value,font=font(size,bold),fill=color)
def wrap(d,value,size,width,bold=False):
    lines=[];line=''
    for word in value.split():
        trial=(line+' '+word).strip()
        if d.textlength(trial,font=font(size,bold))>width and line:lines.append(line);line=word
        else:line=trial
    if line:lines.append(line)
    return lines
def para(d,xy,value,size,width,color=WHITE,bold=False,lineheight=None):
    x,y=xy
    for line in wrap(d,value,size,width,bold):text(d,(x,y),line,size,color,bold);y+=lineheight or size+7
    return y
def box(d,r,fill=DARK,outline='#59516A',radius=22):d.rounded_rectangle(tuple(map(int,r)),radius,fill,outline,width=1)
def pill(d,x,y,label,color=GREEN,width=None):
    width=width or int(d.textlength(label,font=font(17,True)))+30
    box(d,(x,y,x+width,y+34),'#202737',color,17);text(d,(x+15,y+4),label,17,color,True)
def check(d,x,y,color=GREEN):d.line((x,y+8,x+7,y+15,x+20,y),fill=color,width=3)
def wavebars(d,x,y,t,width=180,color=PURPLE):
    for i in range(23):
        amp=5+19*abs(math.sin(t*5.1+i*.65))*abs(math.cos(t*2.4-i*.24))
        d.rounded_rectangle((int(x+i*width/23),int(y-amp),int(x+i*width/23+4),int(y+amp)),2,fill=color)
def active_line(scene,t):return next((line for line in scene['lines'] if line['start']<=t<line['end']),None)
def phone(d,x,y,t,scene,heading='Alex',mode='call'):
    box(d,(x,y,x+270,y+370),'#0C0E18','#90859F',32)
    box(d,(x+10,y+11,x+260,y+358),'#1B1E30','#272E45',23)
    d.rounded_rectangle((x+100,y+18,x+170,y+24),3,fill='#615D70')
    text(d,(x+27,y+48),'HARBOR KITCHEN',14,MUTED,True)
    d.ellipse((x+99,y+105,x+171,y+177),fill='#4E3A66',outline=PURPLE,width=2)
    text(d,(x+121,y+116),'A',35,WHITE,True)
    tw=d.textlength(heading,font=font(24,True));text(d,(x+135-tw/2,y+191),heading,24,WHITE,True)
    text(d,(x+62,y+231),'SIMULATED CALL',14,MUTED)
    line=active_line(scene,t)
    wavebars(d,x+47,y+286,t,color=GREEN if line and line['speaker']=='Caller' else PURPLE)
    if mode=='incoming':
        for n in range(3):
            phase=(t*.65+n/3)%1;radius=45+phase*48
            color=tuple(int(c*(1-phase)) for c in (110,83,150))
            d.ellipse((x+135-radius,y+141-radius,x+135+radius,y+141+radius),outline=color,width=2)
    else:
        d.ellipse((x+117,y+321,x+153,y+349),fill='#B66576')
        d.arc((x+124,y+329,x+146,y+341),180,360,fill=WHITE,width=3)
def order(d,x,y,t,modified=False,reveal=True):
    box(d,(x,y,x+600,y+330),'#F2EDE4','#DED5C8',25)
    ink='#262538';muted='#655E6D'
    text(d,(x+26,y+22),'ORDER #1042',16,muted,True);text(d,(x+395,y+22),'ALEX · TAKEOUT',16,muted,True)
    for i in range(2):
        a=ease((t-1-i*1.4)/.65) if reveal else 1
        if a<=0:continue
        off=int((1-a)*70);yy=y+70+i*83
        box(d,(x+21+off,yy,x+579+off,yy+70),'#FFFFFF','#DED7CF',14)
        text(d,(x+39+off,yy+10),'Tomato basil pasta',23,ink,True)
        text(d,(x+482+off,yy+10),'$14',23,ink,True)
        detail='No onions' if i==0 or modified else 'Standard preparation'
        text(d,(x+39+off,yy+40),detail,17,'#8B5139' if detail=='No onions' else muted)
    d.line((x+25,y+258,x+575,y+258),fill='#D1C6B9',width=1)
    text(d,(x+28,y+279),'Subtotal · before tax',20,muted)
    text(d,(x+466,y+272),'$28',32,ink,True)
def arrow(d,x1,y1,x2,y2,t):
    d.line((x1,y1,x2,y2),fill='#7D6D9B',width=3)
    d.polygon([(x2,y2),(x2-12,y2-7),(x2-12,y2+7)],fill=PURPLE)
    p=(t*.35)%1;x=x1+(x2-x1)*p;y=y1+(y2-y1)*p
    d.ellipse((x-6,y-6,x+6,y+6),fill=GREEN)
def subtitle(im,scene,t):
    line=active_line(scene,t)
    if not line:return
    d=ImageDraw.Draw(im)
    label={'Narrator':'NARRATOR','Caller':'ALEX · CUSTOMER / NEERJA','Jenny':'AI ASSISTANT / JENNY'}[line['speaker']]
    lines=wrap(d,line['text'],21,1160)
    height=42+len(lines)*28
    y=685-height
    box(d,(38,y,1242,685),'#0B0E1D','#4B425C',14)
    text(d,(58,y+10),label,13,GREEN if line['speaker']=='Caller' else PURPLE,True)
    for i,chunk in enumerate(lines):text(d,(58,y+33+i*28),chunk,21)
def frame(scene,t,global_t):
    dx=int(45+27*math.sin(global_t*.028));dy=int(25+12*math.sin(global_t*.035))
    im=BG.crop((dx,dy,dx+W,dy+H)).convert('RGBA');im.alpha_composite(MASK)
    d=ImageDraw.Draw(im)
    box(d,(38,29,77,68),'#B79ADB',None,10);text(d,(46,31),'ai',23,'#171225',True)
    text(d,(94,37),'AI FOR PURE PUBLIC USE',17,WHITE,True)
    pill(d,874,33,'ILLUSTRATIVE · SIMULATED EVENTS',PURPLE,366)
    text(d,(42,88),scene['time'],17,AMBER,True)
    text(d,(42,117),scene['title'],34,WHITE,True)
    kind=scene['kind'];entry=int((1-ease(t/.7))*45)
    if kind=='call':
        text(d,(68,230),'The dinner rush.',56,WHITE,True)
        text(d,(68,302),'Handled with care.',56,PURPLE,True)
        text(d,(72,398),'Harbor Kitchen · a fictional restaurant',24,MUTED)
        pill(d,72,455,'INCOMING ORDER CALL',GREEN,285)
        phone(d,899+entry,173,t,scene,mode='incoming')
    elif kind=='order':
        phone(d,95-entry,179,t,scene)
        arrow(d,390,350,505,350,t)
        order(d,553+entry,187,t)
        pill(d,553,531,'DRAFT · AWAITING CUSTOMER CONFIRMATION',AMBER,500)
    elif kind=='send':
        box(d,(55,190,475,525),'#171B2B','#6C6681')
        text(d,(80,215),'Alex confirms the order',27,WHITE,True)
        for i,label in enumerate(['Two pastas · $28 before tax','Pickup texts allowed','Late follow-up call allowed']):
            if t>1+i*1.2:check(d,85,280+i*55);text(d,(118,273+i*55),label,20)
        text(d,(82,472),'No marketing subscription',18,MUTED)
        trigger=scene['lines'][-1]['start']+1
        a=ease((t-trigger)/1.4)
        x=int(550+130*a);box(d,(x,230,x+275,445),'#F2EDE4','#D5C9BA',16)
        text(d,(x+23,251),'ORDER #1042',22,'#2D2939',True)
        text(d,(x+23,300),'2 × tomato basil pasta',19,'#50495A')
        text(d,(x+23,340),'One without onions',19,'#8B5139')
        text(d,(x+23,389),'Pickup · 6:30 PM',19,'#50495A')
        arrow(d,965,338,1062,338,t)
        text(d,(974,215),'KITCHEN',22,PURPLE,True)
        d.rounded_rectangle((1080,280,1212,407),15,fill='#242E3A',outline='#87789E',width=2)
        for yy in [306,331,356]:d.line((1100,yy,1190,yy),fill=GREEN,width=4)
        accepted=t>scene['duration']-1.05
        pill(d,650,489,'KITCHEN ACKNOWLEDGED' if accepted else 'SENDING · AWAITING ACKNOWLEDGEMENT',GREEN if accepted else AMBER,525)
    elif kind=='change':
        phone(d,95,179,t,scene)
        accepted=t>=scene['lines'][2]['start']
        order(d,553,187,t,modified=accepted,reveal=False)
        pill(d,553,531,'KITCHEN RECEIPT · CHANGE ACCEPTED' if accepted else 'CHANGE REQUEST · AWAITING KITCHEN',GREEN if accepted else AMBER,510)
        if accepted:
            p=(t-scene['lines'][2]['start'])
            if p<1.8:d.rounded_rectangle((568,327,1138,416),14,outline=GREEN,width=3)
        else:
            text(d,(590,348),'',20)
    elif kind=='ready':
        for x,title in [(45,'RECEIVED'),(455,'PREPARING'),(865,'READY FOR PICKUP')]:
            box(d,(x,193,x+370,541),'#171B2BEF','#5B536C',19)
            text(d,(x+23,216),title,20,GREEN if x==865 else MUTED,True)
        a=ease((t-3)/1.6);x=int(475+410*a)
        box(d,(x,280,x+330,461),'#F2EDE4','#E3DACD',18)
        text(d,(x+23,301),'#1042 · ALEX',25,'#2B2A39',True)
        text(d,(x+23,349),'2 pastas · both no onions',20,'#514A5A')
        text(d,(x+23,398),'6:30 PM pickup',21,'#514A5A',True)
        if a>.99:pill(d,879,485,'COLLECTED: NO',GREEN,315)
        else:pill(d,470,485,'WAITING FOR KITCHEN EVENT',AMBER,335)
    elif kind=='text':
        box(d,(57,219,385,505),'#171B2B','#62566F',22)
        text(d,(79,245),'Before contact',26,WHITE,True)
        for i,label in enumerate(['Kitchen marked ready','Not collected','Order-text consent']):
            check(d,84,311+i*54);text(d,(115,303+i*54),label,18)
        box(d,(465+entry,173,1205+entry,544),'#141927','#88789E',26)
        text(d,(495+entry,196),'MESSAGES / HARBOR KITCHEN',18,PURPLE,True)
        d.line((490+entry,239,1180+entry,239),fill='#65586F',width=1)
        msg='Hi Alex, your order is ready for pickup. Reply if your plans have changed.'
        count=min(len(msg),int(max(0,t-.5)*17))
        if count:
            box(d,(502+entry,273,1146+entry,416),'#3C3155','#9370B7',18)
            para(d,(525+entry,295),msg[:count],27,594)
        text(d,(505+entry,456),'Order update · simulated message',18,MUTED)
        text(d,(505+entry,490),'Delivery status tracked separately',17,MUTED)
    elif kind=='followup':
        box(d,(55,187,705,540),'#171B2B','#665975',24)
        text(d,(82,210),'A call only if every check passes',27,WHITE,True)
        gates=['Order still uncollected','No customer reply','Follow-up contact allowed']
        for i,label in enumerate(gates):
            a=ease((t-1-i*1.6)/.5)
            if a>0:
                yy=276+i*69;off=int((1-a)*40)
                box(d,(82+off,yy,676+off,yy+54),'#202D36','#3E675E',12)
                check(d,102+off,yy+16);text(d,(136+off,yy+10),label,22)
        calling=t>=scene['lines'][-1]['start']
        phone(d,883,173,t,scene,heading='Alex',mode='incoming' if calling else 'call')
        pill(d,82,494,'ONE FOLLOW-UP CALL' if calling else 'RECHECKING CURRENT STATUS',GREEN if calling else AMBER,560)
    elif kind=='handoff':
        box(d,(53,207,475,518),'#191B2B','#766382',24)
        text(d,(81,231),'ALEX · CUSTOMER',18,GREEN,True)
        para(d,(81,278),'“I’m about ten minutes away.”',34,346,WHITE,True)
        text(d,(81,453),'Reply recorded against order #1042',17,MUTED)
        arrow(d,498,355,620,355,t)
        box(d,(650+entry,188,1225+entry,546),'#1B242D','#729282',24)
        text(d,(679+entry,213),'PICKUP TEAM / STAFF HANDOFF',18,GREEN,True)
        text(d,(679+entry,261),'Alex is on the way.',34,WHITE,True)
        pill(d,679+entry,326,'ETA · ABOUT 10 MINUTES',GREEN,505)
        if t>=scene['lines'][-1]['start']+1:
            check(d,683+entry,402);text(d,(719+entry,391),'Staff update recorded',25)
        if t>=scene['lines'][-1]['start']+3:
            check(d,683+entry,458);text(d,(719+entry,447),'Further reminders stopped',25)
    subtitle(im,scene,t)
    d=ImageDraw.Draw(im)
    progress=min(1,global_t/DATA['duration'])
    d.rounded_rectangle((40,701,1240,705),2,fill='#49414F')
    d.rounded_rectangle((40,701,40+1200*progress,705),2,fill=PURPLE)
    return im.convert('RGB')

if __name__=='__main__':
    import sys
    if '--stills' in sys.argv:
        for i,scene in enumerate(DATA['scenes']):
            t=scene['duration']*.65
            frame(scene,t,scene['start']+t).save(OUT/f'review-{i:02}.jpg',quality=90)
        thumbs=[Image.open(OUT/f'review-{i:02}.jpg').resize((640,360)) for i in range(8)]
        sheet=Image.new('RGB',(1280,1440))
        for i,thumb in enumerate(thumbs):sheet.paste(thumb,((i%2)*640,(i//2)*360))
        sheet.save(OUT/'storyboard.jpg',quality=92)
        print('Storyboard rendered.')
    else:
        output=OUT/'restaurant-animated-direction-v1.mp4'
        args=[str(FF),'-hide_banner','-loglevel','warning','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','pipe:0','-i',str(OUT/'soundtrack.wav'),'-t',str(DATA['duration']),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',str(output)]
        with (OUT/'render.log').open('w') as log:
            proc=subprocess.Popen(args,stdin=subprocess.PIPE,stderr=log)
            index=0
            try:
                for number in range(math.ceil(DATA['duration']*FPS)):
                    now=number/FPS
                    while index<len(DATA['scenes'])-1 and now>=DATA['scenes'][index+1]['start']:index+=1
                    scene=DATA['scenes'][index]
                    proc.stdin.write(frame(scene,now-scene['start'],now).tobytes())
                    if number%(FPS*10)==0:print(f'Rendered {now:.0f}/{DATA["duration"]:.0f} seconds',flush=True)
            finally:proc.stdin.close()
            if proc.wait():raise RuntimeError((OUT/'render.log').read_text())
        print(f'Created {output.name}: {output.stat().st_size} bytes',flush=True)
