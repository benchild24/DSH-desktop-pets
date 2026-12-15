# Whale-girl face app icon: assets/icon.png, icon.ico, dock-icon.png, tray-icon-flash.png
import os
from PIL import Image, ImageDraw
here=os.path.dirname(os.path.abspath(__file__)); repo=os.path.dirname(os.path.dirname(here))
src=Image.open(os.path.join(repo,'custom','whale-theme','front.png')).convert('RGBA')
face=src.crop((70,8,460,398))  # head, ears and bows, square 390
def icon(size, ring=None, bg=(214,236,255,255), pad=0.04):
    S=size*4
    im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
    m=int(S*pad)
    d.ellipse((m,m,S-m,S-m),fill=bg)
    if ring: d.ellipse((m,m,S-m,S-m),outline=ring,width=int(S*0.07))
    # face clipped to the circle
    f=face.resize((S-2*m,S-2*m),Image.LANCZOS)
    mask=Image.new('L',(S,S),0); ImageDraw.Draw(mask).ellipse((m,m,S-m,S-m),fill=255)
    layer=Image.new('RGBA',(S,S),(0,0,0,0)); layer.paste(f,(m,m),f)
    im=Image.composite(Image.alpha_composite(im,layer),im,mask)
    if ring: ImageDraw.Draw(im).ellipse((m,m,S-m,S-m),outline=ring,width=int(S*0.08))
    return im.resize((size,size),Image.LANCZOS)
a=os.path.join(repo,'assets')
icon(1024,pad=0.12).save(os.path.join(a,'icon.png'))
icon(1024,pad=0.10).save(os.path.join(a,'dock-icon.png'))
icon(32,ring=(255,140,0,255),pad=0.02).save(os.path.join(a,'tray-icon-flash.png'))
icon(256,pad=0.03).save(os.path.join(a,'icon.ico'),sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
print('ok')
