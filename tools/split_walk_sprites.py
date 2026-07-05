from pathlib import Path
from collections import deque

from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
SPRITES = ROOT / "sprites"


def edge_alpha(im, threshold=244):
    rgba = im.convert("RGBA")
    pix = rgba.load()
    w, h = rgba.size
    seen = bytearray(w * h)
    q = deque()

    def is_bg(x, y):
        r, g, b, a = pix[x, y]
        if a < 8:
            return True
        return r >= threshold and g >= threshold and b >= threshold

    def push(x, y):
        i = y * w + x
        if not seen[i] and is_bg(x, y):
            seen[i] = 1
            q.append((x, y))

    for x in range(w):
        push(x, 0)
        push(x, h - 1)
    for y in range(h):
        push(0, y)
        push(w - 1, y)

    while q:
        x, y = q.popleft()
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx < w and 0 <= ny < h:
                push(nx, ny)

    for y in range(h):
        for x in range(w):
            if seen[y * w + x]:
                pix[x, y] = (255, 255, 255, 0)
    return rgba


def trim(im, pad=12):
    box = im.getbbox()
    if not box:
        return im
    l, t, r, b = box
    l = max(0, l - pad)
    t = max(0, t - pad)
    r = min(im.width, r + pad)
    b = min(im.height, b + pad)
    return im.crop((l, t, r, b))


def fit_to_canvas(im, size, target_h, anchor="center", baseline_pad=20):
    im = trim(edge_alpha(im), 14)
    if im.height > target_h:
        scale = target_h / im.height
        im = im.resize((max(1, round(im.width * scale)), max(1, round(im.height * scale))), Image.LANCZOS)
    canvas = Image.new("RGBA", size, (255, 255, 255, 0))
    if anchor == "left":
        x = 18
    elif anchor == "right":
        x = size[0] - im.width - 18
    else:
        x = (size[0] - im.width) // 2
    y = size[1] - im.height - baseline_pad
    canvas.alpha_composite(im, (x, y))
    return canvas


def split_sheet(path):
    sheet = Image.open(path).convert("RGB")
    cells = []
    for row in range(3):
        for col in range(4):
            x0 = round(sheet.width * col / 4)
            x1 = round(sheet.width * (col + 1) / 4)
            y0 = round(sheet.height * row / 3)
            y1 = round(sheet.height * (row + 1) / 3)
            cell = sheet.crop((x0 + 2, y0 + 2, x1 - 2, y1 - 2))
            cells.append(cell)
    return cells


def save_pair(cell, name, target_h=356, anchor="center", size=(900, 420)):
    fit_to_canvas(cell, size, target_h=target_h, anchor=anchor).save(SPRITES / name)


def save_obj(cell, name, target_h=180):
    cleaned = trim(edge_alpha(cell), 10)
    if cleaned.height > target_h:
        scale = target_h / cleaned.height
        cleaned = cleaned.resize((max(1, round(cleaned.width * scale)), max(1, round(cleaned.height * scale))), Image.LANCZOS)
    cleaned.save(SPRITES / name)


def contact(paths, out):
    thumbs = []
    for path in paths:
        im = Image.open(SPRITES / path).convert("RGBA")
        im.thumbnail((220, 118), Image.LANCZOS)
        tile = Image.new("RGBA", (230, 126), (245, 248, 250, 255))
        tile.alpha_composite(im, ((230 - im.width) // 2, (126 - im.height) // 2))
        thumbs.append(tile)
    cols = 4
    rows = (len(thumbs) + cols - 1) // cols
    grid = Image.new("RGBA", (cols * 230, rows * 126), (255, 255, 255, 255))
    for i, tile in enumerate(thumbs):
        grid.alpha_composite(tile, ((i % cols) * 230, (i // cols) * 126))
    grid.convert("RGB").save(SPRITES / out, quality=92)


motion = split_sheet(SPRITES / "walk-motion-sheet-v3-magnific.png")
motion_names = [
    "walk_pair_v3_walk1.png",
    "walk_pair_v3_walk2.png",
    "walk_pair_v3_walk3.png",
    "walk_pair_v3_walk4.png",
    "walk_pair_v3_sniff.png",
    "walk_pair_v3_pee.png",
    "walk_pair_v3_run1.png",
    "walk_pair_v3_run2.png",
    "walk_pair_v3_run3.png",
    "walk_pair_v3_run4.png",
    "walk_pair_v3_fear.png",
    "walk_pair_v3_comfort.png",
]
for cell, name in zip(motion, motion_names):
    save_pair(cell, name, target_h=360)

cats = split_sheet(SPRITES / "walk-cats-sheet-v1-magnific.png")
cat_object_names = [
    "walk_cats_idle_v1.png",
    "walk_cats_angry_v1.png",
    "walk_cats_chase_v1.png",
    "walk_cats_behind_v1.png",
]
for cell, name in zip(cats[:4], cat_object_names):
    save_obj(cell, name, target_h=170)

cat_pair_names = [
    "walk_pair_cat_scared_v1.png",
    "walk_pair_cat_run1_v1.png",
    "walk_pair_cat_run2_v1.png",
    "walk_pair_cat_run3_v1.png",
]
for cell, name in zip(cats[4:8], cat_pair_names):
    save_pair(cell, name, target_h=360)

save_pair(cats[8], "walk_atlas_hurt_v1.png", target_h=350)
save_pair(cats[9], "walk_atlas_cry_v1.png", target_h=350)
save_pair(cats[10], "walk_pair_comfort_v1.png", target_h=366)
save_pair(cats[11], "walk_pair_reassured_v1.png", target_h=366)

contact(motion_names + cat_object_names + cat_pair_names + [
    "walk_atlas_hurt_v1.png",
    "walk_atlas_cry_v1.png",
    "walk_pair_comfort_v1.png",
    "walk_pair_reassured_v1.png",
], "walk-v3-generated-contact.jpg")
