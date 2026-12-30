from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
import cairosvg, io, re
p=Path("assets")
im=Image.new("RGB",(1200,675),"#101d32")
d=ImageDraw.Draw(im)
src=Image.open(io.BytesIO(cairosvg.svg2png(url=str(p/"arduino-096-oled-featured.svg")))).convert("RGB")
# Preserve the original component illustration, excluding its old headline.
art=src.crop((35,265,1160,575))
art=ImageOps.contain(art,(1080,320))
im.paste(art,((1200-art.width)//2,300))
d.rounded_rectangle((45,28,320,110),12,fill="white")
logo=Image.open(p/"vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((250,65))
im.paste(logo,(58,36),logo)
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
d.text((48,132),"0.96-inch OLED",font=ImageFont.truetype(font,68),fill="#ffae48")
d.text((48,220),"Arduino I2C wiring & code",font=ImageFont.truetype(font,42),fill="white")
im.save(p/"arduino-096-oled-branded-featured.webp",quality=83,method=6)
im.save(p/"arduino-096-oled-branded-featured.jpg",quality=88,optimize=True)
page=Path("arduino-096-inch-oled-i2c-wiring-code/index.html")
s=page.read_text()
old='<img src="../assets/arduino-096-oled-featured.svg"'
assert old in s
s=re.sub(r'<img src="../assets/arduino-096-oled-featured.svg"[^>]*>', '<picture><source srcset="../assets/arduino-096-oled-branded-featured.webp" type="image/webp"><img src="../assets/arduino-096-oled-branded-featured.jpg" alt="Illustrated 0.96-inch OLED display and Arduino Uno connected over I2C, with Vayuyaan branding" title="0.96-inch OLED Arduino I2C wiring and code" width="1200" height="675" fetchpriority="high" decoding="async"></picture>',s,count=1)
s=s.replace("assets/arduino-096-oled-featured.svg","assets/arduino-096-oled-branded-featured.webp").replace("assets/social/arduino-096-inch-oled-i2c-wiring-code.jpg","assets/arduino-096-oled-branded-featured.jpg").replace('property="og:image:height" content="630"','property="og:image:height" content="675"')
page.write_text(s)
for x in p.glob("arduino-096-oled-branded-featured.*"): print(x,x.stat().st_size)
