from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math
W,H=1200,675
im=Image.new("RGB",(W,H))
pix=im.load()
for y in range(H):
 for x in range(W):
  k=max(0,1-math.hypot((x-926)/780,(y-364)/600))
  pix[x,y]=(round(10+18*k),round(21+20*k),round(43+31*k))
d=ImageDraw.Draw(im)
for x in range(677,W,47):d.line((x,0,x,H),fill=(31,53,79))
for y in range(0,H,45):d.line((663,y,W,y),fill=(31,53,79))
# actual Vayuyaan logo in a clean header
d.polygon([(0,0),(519,0),(455,143),(0,143)],fill=(255,252,244))
logo=Image.open("assets/vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((435,112),Image.Resampling.LANCZOS)
im.paste(logo,(20,12),logo)
d=ImageDraw.Draw(im)
d.polygon([(494,0),(521,0),(458,144),(435,144)],fill=(252,171,39))
# clearly illustrative 28BYJ-48 blue-cased circular geared stepper motor
cx,cy=945,337
d.ellipse((766,168,1124,526),fill=(3,11,22))
d.ellipse((758,159,1117,518),fill=(102,113,123),outline=(214,217,218),width=9)
d.ellipse((785,186,1090,491),fill=(39,64,93),outline=(118,154,183),width=8)
for radius,color,width in [(136,(71,106,143),5),(107,(48,79,116),5),(72,(74,122,166),4)]:
 d.ellipse((cx-radius,cy-radius,cx+radius,cy+radius),outline=color,width=width)
d.ellipse((900,290,990,382),fill=(175,181,180),outline=(242,235,208),width=8)
d.ellipse((929,319,961,352),fill=(48,58,65),outline=(219,220,206),width=5)
# mounting lugs visible at ends
for a in (45,225):
 x=cx+188*math.cos(math.radians(a));y=cy+188*math.sin(math.radians(a))
 d.rounded_rectangle((x-23,y-18,x+23,y+18),radius=10,fill=(190,193,189),outline=(242,236,212),width=3)
 d.ellipse((x-7,y-7,x+7,y+7),fill=(25,32,41))
# driver board separate to avoid wrong implied physical connections
d.rounded_rectangle((836,528,1054,645),radius=13,fill=(18,115,87),outline=(93,190,160),width=5)
for k in range(7):
 x=853+k*25
 d.rectangle((x,564,x+13,593),fill=(25,48,53),outline=(152,174,158),width=2)
for k in range(4):
 d.ellipse((861+k*32,607,876+k*32,622),fill=(255,171,45))
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def txt(v,x,y,size,col):d.text((x,y),v,font=ImageFont.truetype(font,size),fill=col)
txt("28BYJ-48",46,215,82,(255,178,43))
txt("STEPPER MOTOR",46,335,55,(252,253,249))
txt("SPEED & STEPS",48,414,48,(252,253,249))
d.rounded_rectangle((46,540,690,611),radius=14,fill=(251,172,42))
txt("ARDUINO + ULN2003 TUNING",66,562,26,(15,27,45))
im.save("assets/28byj48-branded-featured.webp","WEBP",quality=58,method=6)
im.save("assets/28byj48-branded-featured.jpg","JPEG",quality=70,optimize=True,progressive=True,subsampling=2)
for ext in ("webp","jpg"):
 f=Path("assets/28byj48-branded-featured."+ext)
 print(f,f.stat().st_size)
