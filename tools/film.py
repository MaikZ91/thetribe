import subprocess,sys,numpy as np
from PIL import Image,ImageOps
from concurrent.futures import ThreadPoolExecutor
I='/home/user/the-tribe-bot/tribe_autopilot/images/';O='/home/user/thetribe/';F=30
def vid(f,t,n):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ss',str(t),'-frames:v',str(n),'-r','30','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,810,456,3);return [Image.fromarray(x) for x in a]
def fit(im,W,H,fx,fy,z=1):
    w,h=im.size;s=max(W/w,H/h)*z;cw,ch=W/s,H/s
    x=min(max(fx*w-cw/2,0),w-cw);y=min(max(fy*h-ch/2,0),h-ch)
    return im.resize((W,H),Image.LANCZOS,box=(x,y,x+cw,y+ch))
A='/home/user/the-tribe-bot/docs/assets/story/';M,J=A+'ws-mix.mp4',A+'ws-jungs.mp4'
# (Quelle, Startzeit oder None, Dauer s, Fokus x, Fokus y)
C={'film1':((540,960),[(M,0,1.2,.5,.5),('gruppe-altstadt-hoch',None,.45,.42,.6),(M,1.25,.45,.5,.5),('rooftop-vier',None,.4,.55,.62)]),
'film2':((600,538),[(M,1.95,.45,.5,.33),('party-selfie-1',None,.45,.5,.55),(M,2.65,.45,.5,.36),('weekend-starter-tisch',None,.45,.6,.45),(M,3.35,.45,.5,.42),('rooftop-gruppe',None,.45,.6,.5),(M,4.15,.45,.5,.42),('anstossen-aperitif',None,.45,.5,.5),(M,4.8,.45,.5,.46),('cafe-tisch-gruppe',None,.45,.5,.5),('gruppe-altstadt-2',None,.45,.55,.5),('party-selfie-2',None,.5,.5,.55)]),
'film3':((600,770),[(J,1.5,.8,.5,.36),('gruppe-altstadt-hoch',None,.45,.5,.55),('party-selfie-1',None,.45,.35,.5),('kneipe-selfie-gruppe',None,.45,.5,.5),('rooftop-gruppe',None,.45,.72,.5),('dinner-restaurant',None,.45,.5,.5),('weekend-starter-tisch',None,.45,.78,.5),('wandern-selfie-wald',None,.45,.6,.5),('anstossen-aperitif',None,.45,.5,.5),('party-selfie-2',None,.5,.55,.5)])}
def bau(n):
    (W,H),L=C[n];fr=[]
    for q,t,d,fx,fy in L:
        k=round(d*F)
        if t is None:
            im=ImageOps.exif_transpose(Image.open(I+q+'.jpg')).convert('RGB');fr+=[fit(im,W,H,fx,fy,(1.29 if n=='film1' else 1.07)-.05*i/k) for i in range(k)]
        else:
            v=vid(M if q==M else J,t,k);v+=[v[-1]]*(k-len(v));fr+=[fit(x,W,H,fx,fy) for x in v]
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','slow','-crf','30','-profile:v','main','-pix_fmt','yuv420p','-g','30','-movflags','+faststart',O+n+'.mp4'],stdin=subprocess.PIPE)
    for f in fr:p.stdin.write(f.tobytes())
    # mini = Bildfolge fuer schwaches Netz und Stromsparmodus: ein Bild je Schnitt
    w=240;a=[];t=0
    for q,_,d,_,_ in L:
        a.append(fr[min(t+(round(d*F)*3//4),len(fr)-1)].resize((w,w*H//W),Image.LANCZOS));t+=round(d*F)
    a[0].save(O+n+'-mini.webp',save_all=True,append_images=a[1:],duration=[round(x[2]*1000) for x in L],loop=0,quality=36,method=6)
    a[1 if n=='film2' else 0].resize((130,130*H//W),Image.LANCZOS).save(O+n+'-tiny.webp',quality=38,method=6)
    return n,len(fr)/F
with ThreadPoolExecutor(3) as e:print(list(e.map(bau,C)))
