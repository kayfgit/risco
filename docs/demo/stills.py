"""Cuts the README's still pictures out of demo.gif: python stills.py"""
from pathlib import Path

from PIL import Image, ImageDraw

HERE = Path(__file__).parent
OUT = HERE.parent / "images"
RADIUS = 20

# name: (frame of demo.gif, top, bottom). Pick new ones after a new take.
STILLS = {
    "stroke": (84, 28, 432),
    "search": (308, 404, 744),
    "icons": (392, 28, 432),
}

gif = Image.open(HERE / "demo.gif")
for name, (frame, top, bottom) in STILLS.items():
    gif.seek(frame)
    still = gif.convert("RGB").crop((0, top, gif.width, bottom))
    # Round the corners at four times the size, then shrink, so they come out smooth.
    mask = Image.new("L", (still.width * 4, still.height * 4), 0)
    box = (0, 0, mask.width - 1, mask.height - 1)
    ImageDraw.Draw(mask).rounded_rectangle(box, RADIUS * 4, fill=255)
    still.putalpha(mask.resize(still.size, Image.Resampling.LANCZOS))
    still.save(OUT / f"{name}.png", optimize=True)
