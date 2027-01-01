import struct,glob,io
from PIL import Image,ImageFont,ImageDraw
from fontTools.ttLib import TTFont
B='/home/claude/dk/f/'
def tt(p):
    f=TTFont(glob.glob(B+p)[0]);f.flavor=None;b=io.BytesIO();f.save(b);return b.getvalue()
LG=tt('*league*/package/files/league-gothic-latin-400-normal.woff2');OS=tt('*old-standard*/package/files/*latin-400-normal.woff2');OB=tt('*old-standard*/package/files/*latin-700-normal.woff2');UF=tt('*unifraktur*/package/files/*latin-700-normal.woff2');PL=tt('*plex*/package/files/*latin-500-normal.woff2');PB=tt('*plex*/package/files/*latin-700-normal.woff2')
L=[('H46',LG,46,1),('H38',LG,38,1),('H28',LG,28,1),('H24',LG,24,1),('H19',LG,19.5,.9),('H15',LG,16,.85),('B15',OS,16,.62),('B13',OS,13.5,.6),('B12',OS,12,.55),('U12',PL,13,.85),('UB12',PB,13,.85),('U10',PL,11,.8),('M44',UF,41,1),('M28',UF,30,1),('H13',LG,14.5,.8),('H12',LG,13,.75),('HN',LG,13,.7)]
H=lambda n:open(f'fnt/{n}.ttf','rb').read()
# the hands that write to you: large and small
L+=[('TE1',H('special-elite'),14,.8),('TE2',H('special-elite'),12.5,.75),('JA1',H('caveat6'),19,.8),('JA2',H('caveat6'),16.5,.75),('MI1',H('patrick-hand'),17,.8),('MI2',H('patrick-hand'),14.5,.75),('OS1',H('kalam'),15,.75),('OS2',H('kalam'),13,.7),('RU1',H('courgette'),14,.8),('RU2',H('courgette'),12.5,.75),('WR1',H('handlee'),16,.5),('WR2',H('handlee'),14,.45),('ED1',H('covered-by-your-grace'),18,.8),('ED2',H('covered-by-your-grace'),15.5,.75),('TE0',H('special-elite'),23,.85)]
L+=[('HO1',H('cutive-mono'),14.5,.62),('HO2',H('cutive-mono'),12.5,.6),('VA1',H('courier-prime'),14,.8),('VA2',H('courier-prime'),12,.8),('KE1',H('architects-daughter'),14.5,.5),('KE2',H('architects-daughter'),12.5,.48),('LE1',H('shadows'),17,.62),('LE2',H('shadows'),14.5,.6),('AD1',H('dancing'),17,.75),('AD2',H('dancing'),15,.72),('LI1',H('fell'),16.5,.68),('LI2',H('fell'),14.5,.64)]
CH=[chr(c) for c in range(32,127)]+list('“”‘’–—…éè×±−àìíòóùúÀÈÉÌÒÙ«»°çâêîôûëïüœæÇÂÊÎÔÛËÏŒÆñáÑÁÍÓÚ¿¡\u00a0')
fo=open('../romfs/fonts.bin','wb');fo.write(struct.pack('<I',len(L)));blobs=[];
for n,d,s,gm in L:
    f=ImageFont.truetype(io.BytesIO(d),s);asc,desc=f.getmetrics();g=[];bits=[];off=0;half=0
    for c in CH:
        a=int(round(f.getlength(c)*(.72 if n=='HN' else 1)));bb=f.getbbox(c);w=max(0,bb[2]-bb[0]);h=max(0,bb[3]-bb[1])
        if w==0 or h==0:g.append((ord(c),a,0,0,0,0,off));continue
        im=Image.new('L',(w,h));ImageDraw.Draw(im).text((-bb[0],-bb[1]),c,font=f,fill=255)
        if n=='HN':
            F=ImageFont.truetype(io.BytesIO(d),s*4);B=F.getbbox(c);im=Image.new('L',(B[2]-B[0],h*4));ImageDraw.Draw(im).text((-B[0],-bb[1]*4),c,font=F,fill=255);w=max(1,round((B[2]-B[0])/4*.72));im=im.resize((w,h),Image.LANCZOS);a=max(w+1,round(F.getlength(c)/4*.72))
        px=[min(15,round((v/255)**gm*15)) for v in im.getdata()]
        if len(px)&1:px.append(0)
        by=bytes(px[i]|px[i+1]<<4 for i in range(0,len(px),2));g.append((ord(c),a,w,h,bb[0],bb[1],off));bits.append(by);off+=len(by)
    g.sort();data=b''.join(bits);blobs.append(struct.pack('<HHI',int(asc+desc),len(g),len(data))+b''.join(struct.pack('<HbBBbbxI',c,a,w,h,x,y,o) for c,a,w,h,x,y,o in g)+data)
    print(n,asc+desc,len(data))
for b in blobs:fo.write(struct.pack('<I',len(b))+b)
open('../source/fontids.h','w').write('enum{'+','.join('F_'+l[0] for l in L)+',F_N};\n')
