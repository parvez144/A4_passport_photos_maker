# A4 Passport Photos Maker

Creates a print-ready A4 PDF sheet of passport-size photos from a single image.

## Features

- Center-crops the photo to a **4:5** aspect ratio
- Lays out **20 photos (4 × 5 grid)**, each **4 × 5 cm**, on an A4 portrait page
- Light grey trim outline around each photo for easy cutting
- Warns if the image resolution is below 300 DPI for print
- Saves the cropped photo as a JPG too

## Requirements

- Python 3.8+
- Pillow
- reportlab

## Setup

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

## Usage

1. Open `main.py` and set the photo path:
   ```python
   src = r"C:\path\to\your\photo.jpg"
   ```
2. Run:
   ```bash
   python main.py
   ```
3. Output files (in the project folder):
   - `A4_passport_photos.pdf` — print sheet
   - `passport_photo_cropped.jpg` — single cropped photo

## Printing Tips

- Print the PDF at **Actual size / 100%** — turn off "Fit to page".
- Use a source image of at least **472 × 591 px** for sharp 300 DPI output.
- Photo paper gives the best results.

## Customization

Edit these values in `main.py`:

| Variable | Default | Description |
|---|---|---|
| `target_ratio` | `4 / 5` | Crop aspect ratio |
| `photo_w, photo_h` | `4cm, 5cm` | Printed photo size |
| `cols, rows` | `4, 5` | Grid layout |
| `gap_x, gap_y` | `0.35cm` | Spacing between photos |
