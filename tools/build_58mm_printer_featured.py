from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math,random
random.seed(58)
W,H=1200,630
im=Image.new("RGB",(W,H))
p=im.load()
for y in range(H):
 for x in range(W):
  t=max(0,1-math.hypot((x-935)/730,(y-345)/550))
  p[x,y]=(round(9+17*t),round(19+18*t),round(45+30*t))
d=ImageDraw.Draw(im)
for x in range(680,W,47):d.line((x,0,x,H),fill=(29,52,76))
for y in range(0,H,46):d.line((675,y,1200,y),fill=(29,52,76))
# approved original logo from repository
d.polygon([(0,0),(510,0),(459,143),(0,143)],fill=(255,251,241))
logo=Image.open("assets/vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((423,111),Image.Resampling.LANCZOS)
im.paste(logo,(22,12),logo)
d=ImageDraw.Draw(im)
d.polygon([(494,0),(517,0),(465,143),(441,143)],fill=(249,162,32))
# 58mm thermal receipt printer in perspective, no real brand or false buttons
d.rounded_rectangle((755,283,1070,489),radius=30,fill=(3,11,22))
d.rounded_rectangle((747,267,1062,476),radius=28,fill=(55,67,79),outline=(166,182,190),width=7)
d.rounded_rectangle((772,275,1038,376),radius=20,fill=(29,40,51),outline=(113,136,152),width=4)
d.rounded_rectangle((783,348,1027,385),radius=9,fill=(7,14,22),outline=(175,182,177),width=4)
# paper comes from print slot
paper=[(829,369),(987,369),(994,564),(821,564)]
d.polygon([(x+7,y+8) for x,y in paper],fill=(4,12,24))
d.polygon(paper,fill=(250,247,235),outline=(211,212,208),width=3)
for y in (409,430,451,481,505):
 d.rounded_rectangle((846,y,972,y+7),radius=3,fill=(138,149,156))
d.rectangle((845,530,904,538),fill=(168,171,173))
d.rectangle((912,530,966,538),fill=(168,171,173))
d.rounded_rectangle((801,292,1008,336),radius=10,fill=(76,85,93))
d.ellipse((1018,301,1037,320),fill=(76,227,153),outline=(141,239,185),width=2)
# smartphone pairing
d.rounded_rectangle((1035,161,1183,404),radius=21,fill=(5,13,27),outline=(169,186,203),width=7)
d.rounded_rectangle((1049,184,1170,370),radius=9,fill=(20,56,86))
for r in (28,46,67):
 d.arc((1108-r,255-r,1108+r,255+r),216,320,fill=(249,171,53),width=4)
d.ellipse((1104,249,1114,259),fill=(255,190,75))
d.rounded_rectangle((1081,326,1139,340),radius=6,fill=(34,162,202))
# wireless link
for r in (47,75):
 d.arc((1011-r,240-r,1011+r,240+r),210,320,fill=(252,177,68),width=4)
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def txt(s,x,y,size,color):
 d.text((x,y),s,font=ImageFont.truetype(font,size),fill=color)
txt("58mm",48,206,91,(255,169,35))
txt("BLUETOOTH",48,308,59,(255,252,246))
txt("THERMAL PRINTER",48,386,43,(255,252,246))
d.rounded_rectangle((47,494,676,556),radius=15,fill=(250,165,37))
txt("SETUP | PAIRING | FIXES",67,508,28,(12,25,45))
im.save("assets/58mm-bluetooth-thermal-printer-featured.webp","WEBP",quality=57,method=6)
im.save("assets/58mm-bluetooth-thermal-printer-featured.jpg","JPEG",quality=69,optimize=True,progressive=True,subsampling=2)
for e in ("webp","jpg"):
 f=Path("assets/58mm-bluetooth-thermal-printer-featured."+e)
 print(f,f.stat().st_size)
