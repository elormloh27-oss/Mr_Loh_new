from PIL import Image, ImageDraw, ImageFont
import pathlib, base64, io

ROOT = pathlib.Path(__file__).parent
A = ROOT / "assets"

# ---------- raster share image 1200x630 ----------
W, H = 1200, 630
bg = Image.new("RGB", (W, H), (20, 19, 16))
d = ImageDraw.Draw(bg)
# gold gradient band bottom
for x in range(W):
    t = x / W
    c = (int(156 + (239 - 156) * ((t * 2) % 1)), int(107 + (196 - 107) * ((t * 2) % 1)), int(0 + (76 - 0) * ((t * 2) % 1)))
    d.line([(x, H - 26), (x, H)], fill=c)

def font(bold=True, size=40):
    names = ["arialbd.ttf", "DejaVuSans-Bold.ttf"] if bold else ["arial.ttf", "DejaVuSans.ttf"]
    for n in names:
        p = pathlib.Path("C:/Windows/Fonts") / n
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()

cut = Image.open(A / "profile-cutout.png")
cut_h = 560
cut = cut.resize((int(cut.width * cut_h / cut.height), cut_h))
bg.paste(cut, (W - cut.width - 40, H - cut_h - 26), cut)

d.text((64, 170), "MR LOH", font=font(True, 44), fill=(233, 185, 73))
d.text((60, 222), "PORTFOLIO", font=font(True, 118), fill=(233, 185, 73))
d.text((64, 368), "Photography, design and film", font=font(False, 34), fill=(244, 242, 236))
d.text((64, 414), "Concerts, festivals and street photography.", font=font(False, 26), fill=(190, 186, 176))
bg.save(A / "share.jpg", quality=90)

# ---------- SVG share card (text + cutout image, same layout) ----------
buf = io.BytesIO()
cut_small = cut.resize((cut.width * 2 // 3, cut.height * 2 // 3))
cut_small.save(buf, format="PNG", optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode()
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9C6B00"/><stop offset="0.45" stop-color="#FFF2B2"/><stop offset="1" stop-color="#8F6200"/></linearGradient></defs>
<rect width="1200" height="630" fill="#141310"/>
<rect y="604" width="1200" height="26" fill="url(#g)"/>
<text x="64" y="214" font-family="Arial, sans-serif" font-size="44" font-weight="700" fill="#E9B949" letter-spacing="6">MR LOH</text>
<text x="58" y="340" font-family="Arial, sans-serif" font-size="118" font-weight="900" fill="#E9B949">PORTFOLIO</text>
<text x="64" y="402" font-family="Arial, sans-serif" font-size="34" fill="#F4F2EC">Photography, design and film</text>
<text x="64" y="448" font-family="Arial, sans-serif" font-size="26" fill="#BEBAB0">Concerts, festivals and street photography.</text>
<image href="profile-cutout.png" x="{W - cut.width - 40}" y="{H - cut_h - 26}" width="{cut.width}" height="{cut_h}"/>
</svg>'''
(A / "share.svg").write_text(svg, encoding="utf-8")

# ---------- circular profile SVG (avatars / favicons) ----------
prof = Image.open(A / "profile.jpg").convert("RGB")
buf = io.BytesIO()
prof.resize((256, 256)).save(buf, format="JPEG", quality=82)
pb64 = base64.b64encode(buf.getvalue()).decode()
psvg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256"><defs><clipPath id="c"><circle cx="128" cy="128" r="128"/></clipPath></defs><g clip-path="url(#c)"><image width="256" height="256" href="data:image/jpeg;base64,{pb64}"/></g></svg>'''
(A / "profile.svg").write_text(psvg, encoding="utf-8")

for n in ["share.jpg", "share.svg", "profile.svg"]:
    p = A / n
    print(n, p.stat().st_size // 1024, "KB")
