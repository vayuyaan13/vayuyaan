from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math,random
random.seed(44)
W,H=1200,630
im=Image.new("RGB",(W,H))
p=im.load()
for y in range(H):
 for x in range(W):
  t=max(0,1-math.hypot((x-930)/780,(y-345)/560))
  p[x,y]=(round(8+18*t),round(19+19*t),round(43+30*t))
d=ImageDraw.Draw(im)
for x in range(683,1200,48): d.line((x,0,x,H),fill=(25,49,73))
for y in range(0,H,43): d.line((670,y,1200,y),fill=(25,49,73))
d.polygon([(0,0),(512,0),(458,144),(0,144)],fill=(255,251,241))
logo=Image.open("assets/vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((426,112),Image.Resampling.LANCZOS)
im.paste(logo,(21,11),logo)
d=ImageDraw.Draw(im)
d.polygon([(492,0),(518,0),(464,144),(440,144)],fill=(251,164,35))
# compact blue PCB containing four independent relay cubes
d.rounded_rectangle((731,212,1180,530),radius=22,fill=(2,12,27))
d.rounded_rectangle((725,205,1172,518),radius=18,fill=(22,91,127),outline=(61,168,198),width=5)
for i in range(4):
 x=755+i*101
 d.rounded_rectangle((x+6,252,x+102,410),radius=11,fill=(2,23,54))
 d.rounded_rectangle((x,243,x+95,399),radius=10,fill=(28,65,126),outline=(108,166,205),width=4)
 d.line((x+10,259,x+85,259),fill=(167,195,217),width=2)
 d.rounded_rectangle((x+12,283,x+83,323),radius=3,fill=(48,79,142))
 d.line((x+15,345,x+80,345),fill=(115,169,208),width=3)
 d.rounded_rectangle((x+27,415,x+68,475),radius=5,fill=(19,32,34),outline=(230,182,77),width=3)
 for n in range(3):
  tx=x+34+n*12
  d.ellipse((tx-3,460,tx+4,468),fill=(235,189,89))
 d.ellipse((x+45,225,x+53,233),fill=(85,241,152))
for x in (746,1149):
 for y in (226,492):
  d.ellipse((x-8,y-8,x+8,y+8),fill=(8,38,64),outline=(214,194,107),width=3)
d.line((775,500,1127,500),fill=(83,169,190),width=3)
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def txt(v,x,y,z,c):d.text((x,y),v,font=ImageFont.truetype(font,z),fill=c)
txt("4-CHANNEL",46,204,70,(255,170,35))
txt("RELAY MODULE",47,303,57,(254,252,247))
txt("WITH ARDUINO",48,384,47,(254,252,247))
d.rounded_rectangle((46,496,657,557),radius=15,fill=(249,165,35))
txt("WIRING | CODE | TESTING",65,511,28,(11,24,46))
im.save("assets/arduino-4-channel-relay-featured.webp","WEBP",quality=57,method=6)
im.save("assets/arduino-4-channel-relay-featured.jpg","JPEG",quality=69,optimize=True,progressive=True,subsampling=2)
for ext in ("webp","jpg"):
 f=Path("assets/arduino-4-channel-relay-featured."+ext)
 print(f,f.stat().st_size)
