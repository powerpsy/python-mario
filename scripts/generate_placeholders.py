from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPRITES = ROOT / 'assets' / 'sprites'

SPRITES.mkdir(parents=True, exist_ok=True)

samples = [
    ('kirby_idle.png', (64, 64), 'KIRBY'),
    ('kirby_walk.png', (128, 64), 'WALK'),
    ('kirby_jump.png', (64, 64), 'JUMP'),
    ('enemy_patrol.png', (64, 64), 'ENMY'),
]

for name, size, txt in samples:
    img = Image.new('RGBA', size, (255, 0, 255, 255))
    d = ImageDraw.Draw(img)
    try:
        f = ImageFont.load_default()
        w, h = d.textsize(txt, font=f)
        d.text(((size[0]-w)/2, (size[1]-h)/2), txt, font=f, fill=(255,255,255,255))
    except Exception:
        pass
    img.save(SPRITES / name)

print('Placeholders generated in', SPRITES)
