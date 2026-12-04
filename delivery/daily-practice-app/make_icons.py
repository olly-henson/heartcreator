# App icon: glowing white heart outline on the purple glow (brand heart; neutral name "Daily Practice").
from PIL import Image, ImageDraw, ImageFilter
import math
S=1024
bg=Image.new('RGB',(S,S),(12,6,16)); d=ImageDraw.Draw(bg)
for r in range(720,0,-6):
    t=1-r/720
    d.ellipse((S/2-r,S/2-r,S/2+r,S/2+r),fill=(int(12+63*t**1.1),int(6+14*t),int(16+86*t**1.1)))
img=bg.filter(ImageFilter.GaussianBlur(30)).convert('RGBA')
def heart(t,sc):
    x=16*math.sin(t)**3
    y=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
    return (S/2+x*sc, S*0.48-y*sc)
pts=[heart(i/600*2*math.pi,18) for i in range(601)]
halo=Image.new('RGBA',(S,S),(0,0,0,0)); ImageDraw.Draw(halo).line(pts,fill=(225,166,255,200),width=60,joint='curve')
img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(28)))
ln=Image.new('RGBA',(S,S),(0,0,0,0)); ImageDraw.Draw(ln).line(pts,fill=(255,255,255,255),width=34,joint='curve')
img.alpha_composite(ln)
img=img.convert('RGB')
for n,name in [(512,'icon-512.png'),(192,'icon-192.png'),(180,'apple-touch-icon.png')]:
    img.resize((n,n),Image.LANCZOS).save('public/'+name)
