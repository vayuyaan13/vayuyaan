from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import cairosvg, io, re
p=Path("assets")
svg=(p/"arduino-16x2-i2c-lcd-wiring-code-featured.svg").read_text()
# Retain all component artwork; replace the old brand heading with the actual logo.
svg=re.sub(r'<text x="72" y="95"[^>]*>.*?</text>', '', svg)
svg=re.sub(r'<text x="72" y="610"[^>]*>.*?</text>', '', svg)
art=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGB")
im=Image.new("RGB",(1200,675),"#211747")
im.paste(art,(0,22))
d=ImageDraw.Draw(im)
d.rounded_rectangle((65,38,330,115),radius=10,fill="white")
logo=Image.open(p/"vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((245,65))
im.paste(logo,(75,44),logo)
im.save(p/"arduino-16x2-i2c-lcd-branded-featured.webp",quality=83,method=6)
im.save(p/"arduino-16x2-i2c-lcd-branded-featured.jpg",quality=88,optimize=True)
page=Path("arduino-16x2-i2c-lcd-wiring-code/index.html")
s=page.read_text()
alt="Illustration of a green 16×2 I2C LCD connected to Arduino Uno with Vayuyaan branding"
s,n=re.subn(r'<img src="../assets/arduino-16x2-i2c-lcd-wiring-code-featured.svg"[^>]*>', '<picture><source srcset="../assets/arduino-16x2-i2c-lcd-branded-featured.webp" type="image/webp"><img src="../assets/arduino-16x2-i2c-lcd-branded-featured.jpg" alt="'+alt+'" title="16×2 I2C LCD with Arduino Uno" width="1200" height="675" fetchpriority="high" decoding="async"></picture>',s,count=1)
assert n==1
s=s.replace("assets/arduino-16x2-i2c-lcd-wiring-code-featured.svg","assets/arduino-16x2-i2c-lcd-branded-featured.webp").replace("assets/social/arduino-16x2-i2c-lcd-wiring-code.jpg","assets/arduino-16x2-i2c-lcd-branded-featured.jpg").replace('property="og:image:height" content="630"','property="og:image:height" content="675"')
page.write_text(s)
for f in p.glob("arduino-16x2-i2c-lcd-branded-featured.*"): print(f,f.stat().st_size)
