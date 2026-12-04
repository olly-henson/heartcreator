# App icon = the member's symbol: italic capital R inside two wavy circles, on the purple glow.
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math
S=1024
bg=Image.new('RGB',(S,S),(12,6,16)); d=ImageDraw.Draw(bg)
for r in range(720,0,-6):
    t=1-r/720
    d.ellipse((S/2-r,S/2-r,S/2+r,S/2+r),fill=(int(12+63*t**1.1),int(6+14*t),int(16+86*t**1.1)))
img=bg.filter(ImageFilter.GaussianBlur(30)).convert('RGBA')
def ring(R,a,n,ph):
    return [(S/2+(R+a*math.sin(n*th+ph))*math.cos(th), S/2+(R+a*math.sin(n*th+ph))*math.sin(th)) for th in [i/900*2*math.pi for i in range(901)]]
rings=[ring(368,11,13,0),ring(312,10,13,math.pi*0.8)]
halo=Image.new('RGBA',(S,S),(0,0,0,0)); hd=ImageDraw.Draw(halo)
for p in rings: hd.line(p,fill=(225,166,255,170),width=34,joint='curve')
img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(18)))
ln=Image.new('RGBA',(S,S),(0,0,0,0)); ld=ImageDraw.Draw(ln)
for p in rings: ld.line(p,fill=(236,200,255,255),width=11,joint='curve')
img.alpha_composite(ln)
f=ImageFont.truetype("PlayfairDisplay-Italic.ttf",400); f.set_variation_by_name('Bold Italic')
tx=Image.new('RGBA',(S,S),(0,0,0,0)); td=ImageDraw.Draw(tx)
td.text((S/2,S/2+10),'R',font=f,fill=(255,255,255,255),anchor='mm')
g=Image.new('RGBA',(S,S),(0,0,0,0)); ImageDraw.Draw(g).text((S/2,S/2+10),'R',font=f,fill=(225,166,255,200),anchor='mm')
img.alpha_composite(g.filter(ImageFilter.GaussianBlur(22)))
img.alpha_composite(tx)
img=img.convert('RGB')
for n,name in [(512,'icon-512.png'),(192,'icon-192.png'),(180,'apple-touch-icon.png')]:
    img.resize((n,n),Image.LANCZOS).save('public/'+name)
