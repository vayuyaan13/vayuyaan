from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
import random,math
random.seed(41)
W,H=1200,630
im=Image.new("RGB",(W,H))
p=im.load()
for y in range(H):
 for x in range(W):
  a=max(0,1-math.hypot((x-920)/780,(y-335)/570))
  p[x,y]=(round(8+16*a),round(18+17*a),round(42+24*a))
d=ImageDraw.Draw(im)
for x in range(665,1200,42):d.line((x,0,x,H),fill=(25,46,72),width=1)
for y in range(0,630,42):d.line((660,y,1200,y),fill=(25,46,72),width=1)
for i in range(28):
 x=random.randrange(685,1170);y=random.randrange(145,610)
 d.ellipse((x,y,x+3,y+3),fill=(66,92,112))
# Real existing Vayuyaan logo
d.polygon([(0,0),(515,0),(455,144),(0,144)],fill=(255,250,240))
logo=Image.open("assets/vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((426,112),Image.Resampling.LANCZOS)
im.paste(logo,(21,12),logo)
d=ImageDraw.Draw(im)
d.polygon([(495,0),(518,0),(461,144),(439,144)],fill=(250,160,28))
# two radio modules, stylized schematic-like product art
def radio(x,y,scale=1.0,angle=0):
 bw,bh=int(135*scale),int(220*scale)
 d.rounded_rectangle((x+9,y+12,x+bw+9,y+bh+12),radius=9,fill=(2,9,17))
 d.rounded_rectangle((x,y,x+bw,y+bh),radius=8,fill=(22,88,114),outline=(63,163,179),width=4)
 # PCB border traces and chip
 d.rounded_rectangle((x+int(27*scale),y+int(65*scale),x+int(106*scale),y+int(140*scale)),radius=5,fill=(10,26,33),outline=(101,127,136),width=3)
 for i in range(5):
  px=x+int((21+i*22)*scale)
  d.line((px,y+int(30*scale),px,y+int(61*scale)),fill=(111,165,175),width=3)
  d.rectangle((px-5,y+int(198*scale),px+8,y+int(218*scale)),fill=(234,190,79))
 for i in range(5):
  xx=x+int((40+i*14)*scale)
  d.line((xx,y+int(75*scale),xx,y+int(128*scale)),fill=(82,108,113),width=2)
 d.arc((x+int(29*scale),y+int(13*scale),x+int(109*scale),y+int(75*scale)),190,350,fill=(242,190,83),width=4)
 for i in range(4):
  xx=x+int(8*scale)+int(i*23*scale)
  d.line((xx,y+int(154*scale),xx+int(30*scale),y+int(184*scale)),fill=(69,150,157),width=2)
radio(745,245,1.08)
radio(985,266,0.96)
# actual wireless connection is conceptual, not wiring
for radius in (58,85,112):
 d.arc((883-radius,331-radius,883+radius,331+radius),280,80,fill=(246,161,42),width=4)
d.ellipse((877,327,889,339),fill=(255,180,60))
# chip hero micrographic and label
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def txt(s,x,y,z,col):d.text((x,y),s,font=ImageFont.truetype(font,z),fill=col)
txt("nRF24L01+",48,209,69,(255,169,35))
txt("WIRELESS",48,296,67,(252,252,248))
txt("WITH ARDUINO",48,382,44,(252,252,248))
d.rounded_rectangle((46,490,652,558),radius=16,fill=(247,166,38))
txt("2.4 GHz  |  WIRING  |  CODE",67,511,26,(13,24,45))
d.line((695,578,1150,578),fill=(245,165,42),width=3)
for x in (695,1150):d.ellipse((x-5,573,x+5,583),fill=(255,176,54))
im.save("assets/nrf24l01-arduino-featured.webp","WEBP",quality=57,method=6)
im.save("assets/nrf24l01-arduino-featured.jpg","JPEG",quality=69,optimize=True,progressive=True,subsampling=2)
for ext in ("webp","jpg"):
 f=Path("assets/nrf24l01-arduino-featured."+ext)
 print(f,f.stat().st_size)
