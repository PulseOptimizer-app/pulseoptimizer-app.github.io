"""Turns the Vanta repo's UI screenshots (the "UI screenshots" workflow, branch ui-shots-out) into the site's pictures.

The build machine has no games and no real clips, so a few spots are touched up to show what a player would see:
the version under the logo, the clip thumbnails and the clip editor's picture (frames of the home page's own demo
arena), the clip title, and a warning that only appears on the build machine (PresentMon isn't there).

    python tools/polish_shots.py SHOTS_DIR SCENE_DIR VERSION FONTS_DIR

SCENE_DIR holds scene-frame.png (922x362) and scene-t1..t3.png (440x248), captured from index.html's demo.
FONTS_DIR is the Vanta repo's src/PulseOptimizer/Assets/Fonts.
"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

shots, scenes, version, fonts = sys.argv[1:5]
out = os.path.join(os.path.dirname(__file__), "..", "img", "shots")


def font(name, size):
    return ImageFont.truetype(os.path.join(fonts, name), size)


def fill_rows(im, box, sample_x):
    """Paints a box with the colour found at sample_x on each of its rows (keeps panel gradients)."""
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        d.line([(x0, y), (x1, y)], fill=im.getpixel((sample_x, y)))


def version_label(im):
    fill_rows(im, (114, 18, 150, 38), 152)
    ImageDraw.Draw(im).text((119, 21), version, font=font("Archivo-Regular.ttf", 12), fill=(110, 110, 124))


def paste_rounded(im, pic, box, r=12, top_only=True):
    x0, y0, x1, y1 = box
    # clear what was there (its corners would show past the rounding), with the page colour beside it
    ImageDraw.Draw(im).rectangle([x0, y0, x1 - 1, y0 + r], fill=im.getpixel((x0 - 4, y0 + r)))
    pic = pic.resize((x1 - x0, y1 - y0), Image.LANCZOS)
    mask = Image.new("L", pic.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, pic.width - 1, pic.height - 1 + (r if top_only else 0)], r, fill=255)
    im.paste(pic, (x0, y0), mask)


def load(name):
    return Image.open(os.path.join(shots, name)).convert("RGB")


def save(im, name):
    im.save(os.path.join(out, name), "WEBP", quality=90, method=6)
    print("wrote", name)


t = [Image.open(os.path.join(scenes, f"scene-t{i}.png")).convert("RGB") for i in (1, 2, 3)]

# Clips library: real-looking thumbnails instead of FFmpeg's test patterns
im = load("04-clips.png")
version_label(im)
paste_rounded(im, t[0], (559, 296, 1000, 544))
paste_rounded(im, t[1], (559, 626, 1000, 800))
save(im, "clips.webp")

# Clip editor: a frame in the player and a title in the title box
im = load("92-clip-editor.png")
version_label(im)
im.paste(Image.open(os.path.join(scenes, "scene-frame.png")).convert("RGB").resize((922, 362), Image.LANCZOS), (299, 172))
fill_rows(im, (336, 122, 805, 150), 808)
ImageDraw.Draw(im).text((341, 124), "3K on Haven", font=font("Archivo-SemiBold.ttf", 19), fill=(244, 243, 248))
save(im, "editor.webp")

# Measure: the build machine has no PresentMon; a player's copy does
im = load("09-measure.png")
version_label(im)
fill_rows(im, (300, 166, 1100, 192), 1150)
save(im, "measure.webp")

for src, name in [("07-diagnose.png", "diagnose.webp"), ("13-cleanup.png", "debloat.webp"), ("03-games.png", "games.webp")]:
    im = load(src)
    version_label(im)
    save(im, name)
