"""Check rendered slides. Usage: python check.py <day folder>

For every slides/NN.png prints: the empty space above the footer (px at 1080x1350),
OVERFLOW if the red overflow outline is there, and the file size (X allows 5 MB per image).
Also writes contact sheets (9 slides per row) to the system temp folder to look at.
Needs Pillow.
"""
import glob, os, sys, tempfile
from PIL import Image

row = lambda im: im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata()
day = sys.argv[1]
fs = sorted(glob.glob(os.path.join(day, "slides", "*.png")))
if not fs: sys.exit("no slides: run render.sh first")
print("size", Image.open(fs[0]).size)
bad = 0
for f in fs:
    im = Image.open(f).convert("RGB"); k = im.size[0] / 1080
    px = im.getpixel((int(6 * k), int(700 * k)))
    red = px[0] > 240 and px[1] < 30 and px[2] < 30
    g = im.convert("L").resize((1080, 1350)); y = 1255
    while y > 100 and min(row(g.crop((84, y, 996, y + 1)))) >= 150: y -= 1
    mb = os.path.getsize(f) / 1e6
    flag = ("OVERFLOW " if red else "") + ("BIG GAP " if 1255 - y > 120 else "") + ("OVER 5MB" if mb > 5 else "")
    bad += bool(red or mb > 5)
    print(os.path.basename(f)[:-4], "gap", 1255 - y, f"{mb:.1f} MB", flag)
out = tempfile.gettempdir()
for i in range(0, len(fs), 9):
    sheet = Image.new("RGB", (9 * 360, 450), "white")
    for j, f in enumerate(fs[i:i + 9]): sheet.paste(Image.open(f).resize((360, 450)), (j * 360, 0))
    p = os.path.join(out, f"carousel-sheet{i // 9}.png"); sheet.save(p); print("sheet", p)
print("problems:", bad)
