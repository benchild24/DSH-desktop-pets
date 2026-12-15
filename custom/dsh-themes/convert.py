import sys, os, math, time
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS=None
CROP=(80,0,560,360)  # 480x360 window around the character
def frames_of(path):
    im=Image.open(path); im.load()
    out=[]
    for i in range(120):
        x,y=(i%8)*640,(i//8)*360
        if y+360>im.height: break
        f=im.crop((x,y,x+640,y+360)).convert('RGBA').crop(CROP)
        if f.getchannel('A').getbbox() is None and out: break
        out.append(f)
    return out
def save(frames,dst,ms=83,q=80):
    frames[0].save(dst,save_all=True,append_images=frames[1:],duration=ms,loop=0,quality=q,method=4,lossless=False,allow_mixed=False)
def star(d,cx,cy,r,fill):
    pts=[]
    for k in range(10):
        a=-math.pi/2+k*math.pi/5; rr=r if k%2==0 else r*0.45
        pts.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    d.polygon(pts,fill=fill,outline=(120,80,0,255))
def dizzy(idle,head):
    hx,hy=head; out=[]
    n=36
    for i in range(n):
        t=i/n
        base=idle[i%len(idle)]
        ang=6*math.sin(2*math.pi*t*2)
        # rotate around the feet so she sways
        f=base.rotate(ang,resample=Image.BICUBIC,center=(240,322))
        ov=Image.new('RGBA',(base.width*2,base.height*2),(0,0,0,0)); d=ImageDraw.Draw(ov)
        for k in range(3):
            a=2*math.pi*(t*2+k/3)
            sx=(hx+80*math.cos(a))*2; sy=(hy+30+18*math.sin(a))*2
            star(d,sx,sy,30 if math.sin(a)>0 else 22,(255,220,60,255))
        ov=ov.resize(base.size,Image.LANCZOS)
        f=f.copy(); f.alpha_composite(ov); out.append(f)
    return out
if __name__=='__main__':
    src,dst=sys.argv[1],sys.argv[2]; os.makedirs(dst,exist_ok=True)
    head={'claude':(240,40),'gpt':(240,30)}[os.path.basename(src.rstrip('/'))]
    only=sys.argv[3].split(',') if len(sys.argv)>3 else None
    for fn in sorted(os.listdir(src)):
        name=fn[:-5]
        if only and name not in only: continue
        t=time.time(); fr=frames_of(os.path.join(src,fn))
        save(fr,os.path.join(dst,name+'.webp'))
        if name=='idle':
            save(dizzy(fr,head),os.path.join(dst,'dizzy.webp'))
            fr[0].save(os.path.join(dst,'_still.png'))
        print(name,len(fr),os.path.getsize(os.path.join(dst,name+'.webp'))//1024,'KB',round(time.time()-t,1),'s',flush=True)
