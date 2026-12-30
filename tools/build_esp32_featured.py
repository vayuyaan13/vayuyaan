from PIL import Image, ImageDraw, ImageFont
import cairosvg, io
cairosvg.svg2png(url="assets/what-is-esp32-featured.svg", write_to="/tmp/esp32.png", output_width=1200, output_height=675)
im=Image.open("/tmp/esp32.png").convert("RGBA")
logo=Image.open("assets/vayuyaan-logo.png").convert("RGBA")
logo.thumbnail((205,70), Image.Resampling.LANCZOS)
# branded plaque with the original Vayuyaan logo
d=ImageDraw.Draw(im)
d.rounded_rectangle((44,38,295,132),radius=16,fill=(20,12,48,235),outline=(251,147,32,255),width=2)
im.alpha_composite(logo,(62,48))
font="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
d=ImageDraw.Draw(im)
d.text((65,155),"WHAT IS",font=ImageFont.truetype(font,31),fill=(255,255,255,255),stroke_width=1,stroke_fill=(20,12,48,255))
d.text((65,194),"ESP32?",font=ImageFont.truetype(font,62),fill=(251,147,32,255),stroke_width=1,stroke_fill=(20,12,48,255))
d.text((67,270),"Wi-Fi  |  Bluetooth  |  IoT",font=ImageFont.truetype(font,19),fill=(242,237,255,255))
im.convert("RGB").save("assets/what-is-esp32-featured.webp","WEBP",quality=86,method=6)
