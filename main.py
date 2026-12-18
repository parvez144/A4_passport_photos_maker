from PIL import Image
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
import os

src = r"C:\Users\IT-PC\Downloads\spk.jpg"
im = Image.open(src).convert("RGB")

# Crop minimally to the 3.5:4.5 passport-photo aspect ratio, keeping the full head/shoulders.
target_ratio = 4 / 5
w, h = im.size
current_ratio = w / h
if current_ratio < target_ratio:
    new_h = int(round(w / target_ratio))
    top = max(0, (h - new_h) // 2)
    im = im.crop((0, top, w, top + new_h))
else:
    new_w = int(round(h * target_ratio))
    left = max(0, (w - new_w) // 2)
    im = im.crop((left, 0, left + new_w, h))

# Resolution check: 4 x 5 cm at 300 DPI needs ~472 x 590 px
min_w, min_h = round(4 / 2.54 * 300), round(5 / 2.54 * 300)
cw, ch = im.size
if cw < min_w or ch < min_h:
    dpi = min(cw / (4 / 2.54), ch / (5 / 2.54))
    print(f"WARNING: Image is {cw}x{ch}px (~{dpi:.0f} DPI). "
          f"Recommended at least {min_w}x{min_h}px for 300 DPI print quality.")
else:
    print(f"Resolution OK: {cw}x{ch}px")

out_dir = os.path.dirname(os.path.abspath(__file__))
out_img = os.path.join(out_dir, "passport_photo_cropped.jpg")
im.save(out_img, quality=95)

pdf_path = os.path.join(out_dir, "A4_passport_photos.pdf")
page_w, page_h = A4
photo_w, photo_h = 4*cm, 5*cm  # 4:5 ratio
cols, rows = 4, 5
gap_x, gap_y = 0.35*cm, 0.35*cm
grid_w = cols*photo_w + (cols-1)*gap_x
grid_h = rows*photo_h + (rows-1)*gap_y
start_x = (page_w-grid_w)/2
start_y = (page_h-grid_h)/2

c = canvas.Canvas(pdf_path, pagesize=A4)
c.setTitle("A4 Passport Size Photo Sheet")
for r in range(rows):
    for col in range(cols):
        x = start_x + col*(photo_w+gap_x)
        y = page_h - start_y - photo_h - r*(photo_h+gap_y)
        c.drawImage(ImageReader(im), x, y, width=photo_w, height=photo_h, preserveAspectRatio=False, mask='auto')
        # Light trim outline around each photo
        c.setStrokeColor(HexColor("#B8B8B8"))
        c.setLineWidth(0.25)
        c.rect(x, y, photo_w, photo_h, stroke=1, fill=0)
c.showPage()
c.save()

print(f"Created: {pdf_path}")
print(f"Layout: {cols*rows} photos, each 4 × 5 cm, A4 portrait.")
