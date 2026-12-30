from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import random,math
random.seed(23)
W,H=1200,630
im=Image.new("RGB",(W,H))
px=im.load()
for y in range(H):
 for x in range(W):
  t=max(0,1-math.hypot((x-925)/780,(y-360)/560))
  px[x,y]=(round(8+18*t),round(20+20*t),round(42+30*t))
d=ImageDraw.Draw(im)
for x in range(685,1200,48):d.line((x,0,x,H),fill=(27,52,78),width=1)
for y in range(0,H,45):d.line((675,y,1200,y),fill=(27,52,78),width=1)
for i in range(30):
 x=random.randrange(690,1180);y=random.randrange(180,600)
 d.ellipse((x,y,x+3,y+3),fill=(72,105,129))
# Vayuyaan original repository logo
d.polygon([(0,0),(512,0),(455,143),(0,143)],fill=(255,250,240))
logo=Image.open("assets/vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((426,114),Image.Resampling.LANCZOS)
im.paste(logo,(20,10),logo)
d=ImageDraw.Draw(im)
d.polygon([(490,0),(516,0),(462,144),(438,144)],fill=(251,164,34))
# water flow sensor body, illustrative rather than mechanical diagram
d.ellipse((785,241,1157,526),fill=(3,14,26))
d.rounded_rectangle((739,334,1152,435),radius=24,fill=(190,207,213),outline=(250,250,245),width=5)
d.rounded_rectangle((772,348,1120,419),radius=18,fill=(209,223,222),outline=(139,162,166),width=3)
d.rectangle((730,349,782,422),fill=(158,184,189),outline=(242,242,235),width=4)
d.rectangle((1111,349,1172,422),fill=(158,184,189),outline=(242,242,235),width=4)
for x in (741,755,768,1132,1145,1159):d.line((x,351,x,420),fill=(111,149,158),width=3)
d.ellipse((835,270,1059,494),fill=(24,87,117),outline=(61,171,194),width=8)
d.ellipse((858,290,1037,472),fill=(26,119,166),outline=(141,205,221),width=6)
for r in (34,64):
 d.arc((947-r,382-r,947+r,382+r),205,510,fill=(191,226,232),width=7)
d.ellipse((935,368,960,393),fill=(217,243,242))
# dark cable to 3-wire sensor leads
d.line([(934,274),(932,222),(886,191),(850,180)],fill=(19,27,32),width=18)
for i,col in enumerate(((239,73,56),(238,214,67),(20,22,27))):
 yy=165+i*12
 d.line((852,180,810,yy),fill=col,width=6)
# water flow visuals
for x,y in [(793,448),(830,474),(1096,464),(1139,451),(1010,535)]:
 d.ellipse((x-5,y-12,x+6,y+9),fill=(60,173,214),outline=(130,218,234),width=2)
for a in (65,95,125):
 d.arc((901-a,379-a,901+a,379+a),235,325,fill=(248,174,53),width=3)
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def txt(s,x,y,z,c):d.text((x,y),s,font=ImageFont.truetype(font,z),fill=c)
txt("YF-S201",48,208,87,(255,172,35))
txt("WATER FLOW",49,318,56,(253,251,245))
txt("SENSOR",49,393,68,(253,251,245))
d.rounded_rectangle((46,493,636,554),radius=15,fill=(249,165,35))
txt("ARDUINO | WIRING | CODE",65,508,27,(11,22,45))
im.save("assets/yf-s201-arduino-featured.webp","WEBP",quality=56,method=6)
im.save("assets/yf-s201-arduino-featured.jpg","JPEG",quality=68,optimize=True,progressive=True,subsampling=2)
for ext in ("webp","jpg"):
 f=Path("assets/yf-s201-arduino-featured."+ext)
 print(f,f.stat().st_size)
