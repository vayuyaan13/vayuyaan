from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import random,math
random.seed(29)
W,H=1200,630
im=Image.new("RGB",(W,H))
pix=im.load()
for y in range(H):
 for x in range(W):
  t=max(0,1-math.hypot((x-940)/780,(y-340)/560))
  pix[x,y]=(round(9+17*t),round(19+18*t),round(42+30*t))
d=ImageDraw.Draw(im)
for x in range(680,1200,48):d.line((x,0,x,H),fill=(28,48,74))
for y in range(0,630,44):d.line((670,y,1200,y),fill=(28,48,74))
d.polygon([(0,0),(512,0),(456,144),(0,144)],fill=(255,251,241))
logo=Image.open("assets/vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((427,112),Image.Resampling.LANCZOS)
im.paste(logo,(21,11),logo)
d=ImageDraw.Draw(im)
d.polygon([(492,0),(518,0),(462,144),(438,144)],fill=(250,163,32))
# battery pack: single 3S pack illustration with correctly labelled nominal rating
d.rounded_rectangle((734,231,1132,493),radius=29,fill=(3,13,27))
d.rounded_rectangle((723,218,1120,478),radius=25,fill=(27,38,48),outline=(158,174,184),width=7)
d.rounded_rectangle((745,238,1097,458),radius=18,fill=(47,57,66),outline=(91,105,117),width=3)
for x in (752,858,965):
 d.rounded_rectangle((x,251,x+92,445),radius=10,fill=(72,85,97),outline=(120,133,141),width=3)
 d.rounded_rectangle((x+10,270,x+82,312),radius=7,fill=(26,38,45))
d.rounded_rectangle((772,344,1066,421),radius=12,fill=(255,172,43))
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def txt(s,x,y,z,c):d.text((x,y),s,font=ImageFont.truetype(font,z),fill=c)
txt("3S  LiPo",803,357,37,(15,23,38))
txt("11.1V  |  2200mAh",779,403,19,(18,30,48))
# insulated wires and balance connector, concept not a wiring diagram
d.line([(817,221),(805,176),(780,149)],fill=(225,66,57),width=13)
d.line([(842,219),(830,162),(810,143)],fill=(16,18,24),width=13)
d.rounded_rectangle((750,125,822,154),radius=6,fill=(224,227,219),outline=(141,149,144),width=3)
for x in (763,779,795,811):d.rectangle((x,131,x+8,147),fill=(72,84,91))
d.line([(1030,219),(1081,178),(1098,165)],fill=(255,193,76),width=6)
d.line([(1045,219),(1101,184),(1112,167)],fill=(23,28,36),width=6)
d.rounded_rectangle((1084,137,1154,171),radius=6,fill=(224,225,218),outline=(127,137,143),width=3)
for x in (1097,1114,1131,1147):d.rectangle((x,143,x+6,165),fill=(111,123,120))
for x,y in [(750,503),(812,525),(1085,517),(1139,487)]:
 d.ellipse((x-3,y-3,x+4,y+4),fill=(247,160,36))
txt("3S LiPo",46,197,93,(255,170,38))
txt("11.1V BATTERY",46,313,57,(251,252,246))
txt("2200mAh",46,391,61,(251,252,246))
d.rounded_rectangle((46,495,662,555),radius=15,fill=(249,165,37))
txt("VOLTAGE | CHARGING | STORAGE",65,510,23,(14,25,45))
im.save("assets/3s-lipo-battery-featured.webp","WEBP",quality=57,method=6)
im.save("assets/3s-lipo-battery-featured.jpg","JPEG",quality=69,optimize=True,progressive=True,subsampling=2)
for ext in ("webp","jpg"):
 f=Path("assets/3s-lipo-battery-featured."+ext)
 print(f,f.stat().st_size)
