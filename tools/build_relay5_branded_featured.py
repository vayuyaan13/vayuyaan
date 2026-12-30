from PIL import Image, ImageDraw
from pathlib import Path
import cairosvg, io, re
p=Path("assets")
svg=(p/"relay-featured.svg").read_text()
svg=re.sub(r'<text x="64" y="65"[^>]*>.*?</text>','',svg)
svg=svg.replace('M474 NaNL490 undefinedL474 NaN','M474 323L490 335L474 347').replace('M834 NaNL850 #70d6adL834 #70d6ad12','M834 323L850 335L834 347')
svg=svg.replace('y="125"','y="160"').replace('font-size="36"','font-size="42"')
art=Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).convert("RGB")
im=Image.new("RGB",(1200,675),"#111b29")
im.paste(art,(0,22))
d=ImageDraw.Draw(im)
d.rounded_rectangle((64,34,324,106),radius=10,fill="white")
logo=Image.open(p/"vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((240,60))
im.paste(logo,(74,40),logo)
im.save(p/"arduino-5v-relay-branded-featured.webp",quality=83,method=6)
im.save(p/"arduino-5v-relay-branded-featured.jpg",quality=88,optimize=True)
page=Path("arduino-5v-relay-module-wiring-control/index.html")
s=page.read_text()
alt="Arduino Uno controlling a 5V relay module with separate COM, NO and NC switch contacts"
s,n=re.subn(r'<img src="../assets/relay-featured.svg"[^>]*>', '<picture><source srcset="../assets/arduino-5v-relay-branded-featured.webp" type="image/webp"><img src="../assets/arduino-5v-relay-branded-featured.jpg" alt="'+alt+'" title="5V relay module with Arduino Uno" width="1200" height="675" fetchpriority="high" decoding="async"></picture>',s,count=1)
assert n==1
s=s.replace("assets/relay-featured.svg","assets/arduino-5v-relay-branded-featured.webp").replace("assets/social/arduino-5v-relay-module.jpg","assets/arduino-5v-relay-branded-featured.jpg").replace('property="og:image:height" content="630"','property="og:image:height" content="675"')
s=s.replace('Arduino 5V relay module with switching contacts for low-voltage control projects.',alt)
page.write_text(s)
