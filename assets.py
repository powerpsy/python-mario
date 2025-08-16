import pygame
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent / 'assets' / 'sprites'
_cache = {}


def get_image(name):
    if name in _cache:
        return _cache[name]
    p = ASSETS_DIR / name
    if p.exists():
        try:
            img = pygame.image.load(str(p)).convert_alpha()
            _cache[name] = img
            return img
        except Exception:
            _cache[name] = None
            return None
    _cache[name] = None
    return None
