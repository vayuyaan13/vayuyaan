from PIL import Image,ImageDraw,ImageFont,ImageFilter
from pathlib import Path
import random,math
random.seed(19)
W,H=1200,630
im=Image.new("RGB",(W,H))
pix=im.load()
for y in range(H):
 for x in range(W):
  t=max(0,1-math.hypot((x-890)/750,(y-320)/525))
  pix[x,y]=(int(8+18*t),int(19+16*t),int(40+27*t))
d=ImageDraw.Draw(im)
for x in range(690,W,55):d.line([(x,0),(x,H)],fill=(23,41,65),width=1)
for y in range(0,H,46):d.line([(690,y),(W,y)],fill=(23,41,65),width=1)
for x in range(705,1200,54):
 for y in range(20,620,54):
  if random.random()<.46:d.ellipse((x,y,x+3,y+3),fill=(65,89,110))
# hero central MQ-3 module with detailed metal sensor mesh
d.rounded_rectangle((765,187,1119,537),radius=27,fill=(6,17,30),outline=(33,134,150),width=4)
d.rounded_rectangle((777,194,1105,525),radius=24,fill=(23,94,115),outline=(63,167,177),width=4)
for q in range(4):
 d.rectangle((802+q*72,500,828+q*72,524),fill=(200,166,70))
for pos in [(800,220),(1079,220),(800,486),(1079,486)]:
 x,y=pos;d.ellipse((x-9,y-9,x+9,y+9),fill=(5,30,35),outline=(188,164,86),width=4)
d.rounded_rectangle((805,438,994,481),radius=7,fill=(10,27,34),outline=(166,197,192),width=2)
for q in range(13):
 x=812+q*14;d.line((x,441,x,476),fill=(74,111,114),width=2)
d.rounded_rectangle((1015,438,1082,486),radius=4,fill=(17,28,39),outline=(112,132,139),width=3)
# sensor cylinder centered
cx,cy=942,335
d.ellipse((823,238,1061,455),fill=(8,19,28),outline=(210,177,101),width=7)
d.ellipse((840,224,1042,423),fill=(167,174,165),outline=(245,238,211),width=10)
d.ellipse((855,239,1027,410),fill=(68,81,80),outline=(208,215,199),width=7)
for i in range(-7,8):
 x=cx+i*11
 rr=77**2-(x-cx)**2
 if rr>0:
  q=math.sqrt(rr)
  d.line((x,cy-q,x,cy+q),fill=(131,144,137),width=2)
for j in range(-7,8):
 y=cy+j*11
 rr=77**2-(y-cy)**2
 if rr>0:
  q=math.sqrt(rr)
  d.line((cx-q,y,cx+q,y),fill=(132,146,137),width=2)
d.ellipse((862,256,1021,416),outline=(236,231,213),width=6)
# small warm-up motif, but no erroneous technical claim
for angle in (12,45,88):
 x=cx+116*math.cos(math.radians(angle));y=cy-120*math.sin(math.radians(angle))
 d.arc((x-17,y-17,x+17,y+17),190,350,fill=(252,170,48),width=3)
# logo is the actual existing site logo, not generated
d.polygon([(0,0),(512,0),(455,140),(0,140)],fill=(255,251,242))
logo=Image.open("assets/vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((430,112),Image.Resampling.LANCZOS)
im.paste(logo,(23,11),logo)
d=ImageDraw.Draw(im)
d.polygon([(491,0),(515,0),(461,141),(437,141)],fill=(249,162,32))
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def tx(txt,x,y,size,color):
 d.text((x,y),txt,font=ImageFont.truetype(font,size),fill=color,stroke_width=0)
tx("MQ-3",51,192,111,(255,163,26))
tx("ALCOHOL",51,310,64,(253,252,245))
tx("SENSOR",51,392,67,(253,252,245))
d.rounded_rectangle((49,500,668,558),radius=14,fill=(248,164,38))
tx("ARDUINO | WIRING | CODE",70,512,30,(12,23,43))
d.line((692,580,1147,580),fill=(255,164,33),width=3)
for x in (695,1147):d.ellipse((x-5,575,x+5,585),fill=(255,170,40))
im.save("assets/mq3-alcohol-sensor-arduino-featured.webp","WEBP",quality=57,method=6)
im.save("assets/mq3-alcohol-sensor-arduino-featured.jpg","JPEG",quality=69,optimize=True,progressive=True,subsampling=2)
for ext in ("webp","jpg"):
 p=Path("assets/mq3-alcohol-sensor-arduino-featured."+ext)
 print(p,p.stat().st_size)
