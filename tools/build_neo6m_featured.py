from PIL import Image,ImageDraw,ImageFont,ImageFilter
import math,random
from pathlib import Path
random.seed(7)
W,H=1200,630
im=Image.new("RGB",(W,H))
p=im.load()
for y in range(H):
 for x in range(W):
  w=max(0,1-math.hypot((x-910)/680,(y-380)/460))
  p[x,y]=(int(9+19*w),int(19+15*w),int(45+23*w))
d=ImageDraw.Draw(im)
for x in range(700,W,47):d.line((x,0,x,H),fill=(23,44,70))
for y in range(0,H,43):d.line((660,y,W,y),fill=(23,44,70))
for n in range(27):
 x=random.randrange(690,1190);y=random.randrange(155,605)
 d.ellipse((x,y,x+3,y+3),fill=(81,108,135))
for r in (250,290,330):
 d.arc((810-r,330-r,810+r,330+r),200,320,fill=(101,74,39),width=2)
for r in (102,140,177):
 d.arc((980-r,220-r,980+r,220+r),198,340,fill=(246,158,43),width=3)
# Use the ORIGINAL existing Vayuyaan logo asset, never a replacement
d.polygon([(0,0),(480,0),(430,130),(0,130)],fill=(255,250,239))
logo=Image.open("assets/vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((405,111),Image.Resampling.LANCZOS)
im.paste(logo,(21,10),logo)
d=ImageDraw.Draw(im)
d.polygon([(450,0),(483,0),(433,130),(401,130)],fill=(255,167,28))
shadow=Image.new("RGBA",(W,H),(0,0,0,0));sd=ImageDraw.Draw(shadow)
sd.rounded_rectangle((724,214,1148,542),radius=36,fill=(0,0,0,135))
im=Image.alpha_composite(im.convert("RGBA"),shadow.filter(ImageFilter.GaussianBlur(27)))
d=ImageDraw.Draw(im)
pcb=[(738,235),(1057,188),(1125,473),(814,527)]
d.polygon([(x+9,y+15) for x,y in pcb],fill=(4,16,30))
d.polygon(pcb,fill=(13,83,102),outline=(37,179,162),width=5)
d.line([(776,250),(825,494),(1106,457)],fill=(64,137,149),width=5)
d.line([(1036,212),(1070,459)],fill=(75,157,167),width=3)
for i in range(6):
 x=810+i*45;y=266-i*5;d.ellipse((x-4,y-4,x+4,y+4),fill=(229,172,68))
for i in range(7):
 x=830+i*34;y=476-i*5;d.rectangle((x,y,x+12,y+7),fill=(213,170,85))
d.rounded_rectangle((830,263,1047,414),radius=12,fill=(34,45,51))
d.rounded_rectangle((823,254,1040,405),radius=12,fill=(229,221,197),outline=(255,246,220),width=5)
d.rounded_rectangle((841,273,1022,389),radius=8,fill=(243,235,207),outline=(181,170,141),width=2)
d.rounded_rectangle((826,415,926,457),radius=6,fill=(10,25,29),outline=(81,125,130),width=3)
for i in range(9):
 y=418+4*i;d.rectangle((823,y,826,y+2),fill=(192,165,101));d.rectangle((925,y,929,y+2),fill=(192,165,101))
for i in range(5):
 x=1067+i*9;y=330+i*28;d.ellipse((x-5,y-4,x+6,y+6),fill=(228,178,79),outline=(11,39,36),width=2)
for r in (30,50,70):
 d.arc((1070-r,143-r,1070+r,143+r),185,340,fill=(250,171,61),width=3)
d.ellipse((1067,138,1077,148),fill=(255,190,74))
points=[(690,580),(740,562),(780,579),(830,566),(880,584),(940,562),(1000,584),(1080,561)]
d.line(points,fill=(255,167,45),width=3)
for x,y in (points[0],points[-1]):d.ellipse((x-6,y-6,x+6,y+6),fill=(255,167,45))
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def drawtext(x,y,s,size,color):
 d.text((x,y),s,font=ImageFont.truetype(font,size),fill=color)
drawtext(48,194,"NEO-6M",95,(255,168,27))
drawtext(48,310,"GPS MODULE",59,(249,251,255))
drawtext(49,407,"WITH ARDUINO",42,(247,250,252))
d.rounded_rectangle((46,498,606,557),radius=16,fill=(247,162,37))
drawtext(71,511,"WIRING | CODE | GPS FIX",26,(10,20,44))
im=im.convert("RGB")
out=Path("assets")
im.save(out/"neo-6m-gps-arduino-featured.webp","WEBP",quality=48,method=6)
im.save(out/"neo-6m-gps-arduino-featured.jpg","JPEG",quality=65,optimize=True,progressive=True,subsampling=2)
for f in (out/"neo-6m-gps-arduino-featured.webp",out/"neo-6m-gps-arduino-featured.jpg"):
 print(f,f.stat().st_size)
