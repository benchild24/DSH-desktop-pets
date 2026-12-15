import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
root=sys.argv[1]; names=sys.argv[2].split(','); out=sys.argv[3]; frames=[0,30,60,90]
W=Image.new('RGBA',(640*len(frames)//2, 360*len(names)//2),(200,220,240,255))
for r,n in enumerate(names):
    im=Image.open(f'{root}/{n}.webp'); im.load()
    for c,i in enumerate(frames):
        f=im.crop(((i%8)*640,(i//8)*360,(i%8)*640+640,(i//8)*360+360)).resize((320,180))
        W.alpha_composite(f,(c*320,r*180))
W.save(out)
