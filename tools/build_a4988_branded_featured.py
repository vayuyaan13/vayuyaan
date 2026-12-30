from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math
W,H=1200,675
im=Image.new("RGB",(W,H))
px=im.load()
for y in range(H):
 for x in range(W):
  t=max(0,1-math.hypot((x-950)/760,(y-345)/585))
  px[x,y]=(round(11+17*t),round(20+19*t),round(43+26*t))
d=ImageDraw.Draw(im)
for x in range(675,W,49):d.line((x,0,x,H),fill=(28,49,73))
for y in range(0,H,44):d.line((670,y,W,y),fill=(28,49,73))
d.polygon([(0,0),(518,0),(460,143),(0,143)],fill=(255,252,245))
logo=Image.open("assets/vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((435,112),Image.Resampling.LANCZOS)
im.paste(logo,(20,12),logo)
d=ImageDraw.Draw(im)
d.polygon([(493,0),(519,0),(461,144),(439,144)],fill=(254,176,50))
# illustrative 16-pin A4988 driver carrier: 8 contacts per side, heatsink atop chip
d.rounded_rectangle((834,139,1053,571),radius=21,fill=(2,12,23))
d.rounded_rectangle((827,128,1047,558),radius=16,fill=(25,127,110),outline=(90,194,171),width=6)
for side in (806,1053):
 for i in range(8):
  y=159+i*49
  d.rounded_rectangle((side,y,side+19,y+28),radius=3,fill=(219,178,77),outline=(247,224,147),width=2)
for i in range(8):
 y=162+i*49
 d.ellipse((838,y,848,y+10),fill=(220,197,112))
 d.ellipse((1025,y,1035,y+10),fill=(220,197,112))
d.rounded_rectangle((857,245,1018,427),radius=13,fill=(23,39,48),outline=(96,112,119),width=6)
d.rounded_rectangle((876,264,999,404),radius=10,fill=(158,168,169),outline=(236,226,202),width=5)
for i in range(7):
 x=885+i*17
 d.line((x,278,x,391),fill=(90,104,115),width=7)
d.ellipse((872,172,942,241),fill=(54,63,63),outline=(219,205,173),width=5)
d.ellipse((894,194,920,218),fill=(18,28,38))
d.rounded_rectangle((880,474,1008,530),radius=7,fill=(12,75,65))
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def txt(t,x,y,z,c):d.text((x,y),t,font=ImageFont.truetype(font,z),fill=c)
txt("A4988",46,215,96,(255,175,45))
txt("STEPPER DRIVER",47,338,49,(255,252,246))
txt("WITH ARDUINO",47,419,46,(255,252,246))
d.rounded_rectangle((47,535,730,603),radius=14,fill=(251,171,42))
txt("WIRING | CODE | CURRENT LIMIT",66,555,25,(13,26,45))
im.save("assets/a4988-arduino-branded-featured.webp","WEBP",quality=58,method=6)
im.save("assets/a4988-arduino-branded-featured.jpg","JPEG",quality=70,optimize=True,progressive=True,subsampling=2)
for ext in ("webp","jpg"):
 f=Path("assets/a4988-arduino-branded-featured."+ext)
 print(f,f.stat().st_size)
