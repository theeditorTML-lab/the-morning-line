import base64,struct,numpy as np
from playwright.sync_api import sync_playwright
from PIL import Image
out=[];
def add(name,w,h,b64):
    d=base64.b64decode(b64);assert len(d)==w*h//2,(name,len(d));out.append((name,w,h,d))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/ml3ds/tools/bake.html')
    keys=g.evaluate("[...new Set([...ST.map(s=>s[8]),...BR.map(b=>b[0][8]),...FI.map(f=>f[1])])]")
    import photos as PH,re
    keys=sorted(set(keys)|set(re.findall(r"^\{“?\"\w+\",\"(\w+)\",\{",open('../source/story.c').read(),re.M)));miss=[k for k in keys if PH.load('p',k) is None];print('no photograph:',miss)
    for k in keys:
        L=PH.load('p',k)
        if L is None:continue
        L=PH.develop(L)
        for s,w,h,c in(('p',226,142,2.5),('r',144,90,2.3),('t',96,60,2.1)): out.append((f'{s}_{k}',w,h,PH.news(L,w,h,c,.42 if s=='p' else .34,.5 if s=='p' else .8)))
        out.append((f'n_{k}',144,92,PH.news(L,144,92,2.3,0,.7)))# as the reporter sent it: a print, not yet a screen
    for e in g.evaluate("Object.entries(ENDS).map(([k,e])=>[k,e[1]])"):out.append(('e_'+e[0],400,240,PH.news(PH.develop(PH.load('e',e[1])),400,240,2.7)))
    for k,v in(('t_yes','yes'),('t_misprint','misprint'),('t_two','mastheads'),('t_barge','barge'),('t_errata','errata'),('t_farm','farm'),('t_merger','merger'),('cellar','cellar')):out.append(('e_'+k,400,240,PH.news(PH.develop(PH.load('e',v)),400,240,2.7)))
    out.append(('e_title',400,240,PH.news(PH.develop(PH.load('e','crowd2')),400,240,2.7)))
    for d in range(1,22):
        for l,v in((0,72),(1,32)): add(f'w_{d}_{l}',400,240,g.evaluate("([d,l])=>{S={day:d,loyalty:l};return gray('window',400,240)}",[d,v]))
    for k in g.evaluate("Object.keys(WHO)"):
        add('f_'+k,150,240,g.evaluate("k=>gray('',150,240,{k:1.2,bust:WHO[k][2]})",k)); add('m_'+k,24,32,g.evaluate("k=>gray('',24,32,{k:.34,dy:5,cell:1.5,bust:WHO[k][2]})",k))
    add('m_third',24,32,g.evaluate("()=>gray('',24,32,{k:.34,dy:5,cell:1.5,bust:{hair:1,beard:1,suit:90,skin:180}})"))
from PIL import ImageDraw,Image as I2
import math
def stamp(name,w,h,fn):
    q=8;im=I2.new('L',(w*q,h*q),255);d=ImageDraw.Draw(im);fn(d,lambda *a:[v*q for v in a],q);a=np.asarray(im.resize((w,h),I2.LANCZOS)).astype(float);v=np.clip(np.round(a/255*15),0,15).astype(np.uint8).ravel();out.append(('s_'+name,w,h,(v[0::2]|(v[1::2]<<4)).tobytes()))
def ministry(d,s,q):
    d.ellipse(s(1,1,43,43),fill=0);d.ellipse(s(3,3,41,41),fill=255);d.ellipse(s(4.5,4.5,39.5,39.5),fill=0)
    for r in(8,12):
        for a0 in(145,-35): d.arc(s(22-r,15-r,22+r,15+r),a0,a0+70,fill=255,width=int(1.7*q))
    d.polygon(s(22,14,14.5,36,17,36,22,20.5,27,36,29.5,36),fill=255);d.rectangle(s(17.5,28,26.5,29.8),fill=255);d.rectangle(s(19,23,25,24.5),fill=255)
    d.polygon(s(15.5,14.5,22,9.5,28.5,14.5,22,19.5),fill=255);d.ellipse(s(19.4,11.9,24.6,17.1),fill=0)
def paper(d,s,q):
    d.polygon(s(4,4,34,2,36,30,6,32),fill=0);d.polygon(s(6,6,32.4,4.2,34,28.2,7.8,30),fill=255)
    d.polygon(s(8,8,31,6.4,31.3,11,8.3,12.6),fill=0);d.polygon(s(8.6,15,19,14.3,19.8,26.5,9.4,27.2),fill=0)
    for i in range(4): d.polygon(s(21.5,14.6+i*3.6,31.6,13.9+i*3.6,31.7,15.6+i*3.6,21.6,16.3+i*3.6),fill=0)
def word(txt):
    def fn(d,s,q):
        from PIL import ImageFont
        import glob,io
        from fontTools.ttLib import TTFont
        ft=TTFont(glob.glob('/home/claude/dk/f/*league*/package/files/league-gothic-latin-400-normal.woff2')[0]);ft.flavor=None;bb=io.BytesIO();ft.save(bb)
        l=I2.new('L',(104*q,44*q),255);k=ImageDraw.Draw(l);k.rounded_rectangle(s(8,7,96,37),radius=3*q,outline=0,width=int(2.4*q));k.text((52*q,22*q),txt,font=ImageFont.truetype(io.BytesIO(bb.getvalue()),27*q),fill=0,anchor='mm')
        d._image.paste(l.rotate(8,resample=I2.BICUBIC,fillcolor=255),(0,0))
    return fn
stamp('proof',104,44,word('PROOF'));stamp('bozza',104,44,word('BOZZA'))
stamp('ministry',44,44,ministry);stamp('paper',40,34,paper)
names=[o[0] for o in out];print(len(out),sum(len(o[3]) for o in out)//1024,'KB')
f=open('../romfs/art.bin','wb');f.write(struct.pack('<I',len(out)));off=4+len(out)*32
for n,w,h,d in out: f.write(struct.pack('<20sHHII',n.encode(),w,h,off,len(d)));off+=len(d)
for o in out:f.write(o[3])
f.close()
def im(n):
    i=names.index(n);_,w,h,d=out[i];a=np.frombuffer(d,np.uint8);v=np.empty(w*h);v[0::2]=a&15;v[1::2]=a>>4;v=v.reshape(h,w)/15
    ink=np.array([27,24,21]);pa=np.array([239,231,210]);return Image.fromarray((ink+(pa-ink)*v[...,None]).astype(np.uint8))
s=Image.new('RGB',(1000,760));y=0;x=0
for n in['w_1_0','e_loyal','f_thale','p_fire','p_strike','p_rider','r_fire','t_fire','r_cat','t_cat','m_mila','m_osk','m_third','f_mila','p_crowd2']:
    i=im(n)
    if x+i.width>1000:x=0;y+=245
    s.paste(i,(x,y));x+=i.width+4
s.save('bake.png')
