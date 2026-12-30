from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import math
W,H=1200,630
im=Image.new("RGB",(W,H))
p=im.load()
for y in range(H):
 for x in range(W):
  k=max(0,1-math.hypot((x-915)/775,(y-340)/555))
  p[x,y]=(round(10+16*k),round(20+18*k),round(42+27*k))
d=ImageDraw.Draw(im)
for x in range(680,1200,48):d.line((x,0,x,H),fill=(30,50,76))
for y in range(0,630,44):d.line((675,y,1200,y),fill=(30,50,76))
d.polygon([(0,0),(514,0),(456,142),(0,142)],fill=(255,251,242))
logo=Image.open("assets/vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((424,111),Image.Resampling.LANCZOS)
im.paste(logo,(21,12),logo)
d=ImageDraw.Draw(im)
d.polygon([(494,0),(518,0),(462,142),(439,142)],fill=(250,164,34))
# Large 12V fan, product-style graphic, not a wiring diagram
cx,cy=963,353
d.ellipse((763,153,1163,553),fill=(3,12,24),outline=(70,102,121),width=7)
d.rounded_rectangle((778,167,1149,538),radius=43,fill=(30,42,52),outline=(160,173,184),width=8)
d.ellipse((804,195,1123,510),fill=(8,16,25),outline=(117,135,145),width=8)
d.ellipse((825,214,1104,491),fill=(29,48,63),outline=(59,80,95),width=4)
for a in range(0,360,45):
 ang=math.radians(a)
 px0=cx+69*math.cos(ang);py0=cy+69*math.sin(ang)
 poly=[]
 for rr,shift in [(67,-27),(121,-19),(125,37),(66,35)]:
  theta=ang+math.radians(shift)
  poly.append((round(cx+rr*math.cos(theta)),round(cy+rr*math.sin(theta))))
 d.polygon(poly,fill=(94,122,139),outline=(149,178,191),width=3)
d.ellipse((899,289,1027,417),fill=(22,35,46),outline=(163,177,187),width=8)
d.ellipse((931,321,995,385),fill=(251,166,42),outline=(255,198,82),width=4)
for x in (802,1125):
 for y in (191,512):
  d.ellipse((x-8,y-8,x+8,y+8),fill=(12,21,28),outline=(213,196,113),width=3)
# three-wire PWM lines as visual motif only
d.line([(771,431),(722,470),(688,470)],fill=(251,168,53),width=5)
d.line([(772,446),(716,489),(687,489)],fill=(63,164,209),width=5)
d.line([(772,462),(716,509),(687,509)],fill=(45,53,62),width=5)
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def tx(s,x,y,z,c):d.text((x,y),s,font=ImageFont.truetype(font,z),fill=c)
tx("12V DC FAN",47,201,75,(255,170,35))
tx("WITH ARDUINO",47,306,49,(252,252,246))
tx("PWM CONTROL",47,390,48,(252,252,246))
d.rounded_rectangle((47,494,657,559),radius=15,fill=(250,164,35))
tx("WIRING | MOSFET | CODE",66,512,27,(14,27,46))
im.save("assets/12v-dc-fan-arduino-featured.webp","WEBP",quality=57,method=6)
im.save("assets/12v-dc-fan-arduino-featured.jpg","JPEG",quality=69,optimize=True,progressive=True,subsampling=2)
for ext in ("webp","jpg"):
 f=Path("assets/12v-dc-fan-arduino-featured."+ext)
 print(f,f.stat().st_size)
