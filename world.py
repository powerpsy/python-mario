import pygame
from settings import WIDTH, HEIGHT, GREEN, BLUE

platforms = [
    (150, 400, 200, 20),
    (450, 300, 180, 20),
    (300, 200, 120, 20),
    (600, 500, 150, 20)
]

# Simple enemies list: each enemy is a dict with x,y,w,h
enemies = [
    {'id': 'e1', 'x': 200, 'y': 360, 'w': 32, 'h': 32},
    {'id': 'e2', 'x': 480, 'y': 260, 'w': 32, 'h': 32},
]


def draw_platforms(surface):
    for plat in platforms:
        pygame.draw.rect(surface, (160, 82, 45), plat)


def draw_ground(surface):
    ground_height = 100
    pygame.draw.rect(surface, GREEN, (0, HEIGHT - ground_height, WIDTH, ground_height))


def draw_cloud(surface, x, y):
    pygame.draw.ellipse(surface, BLUE, (x, y, 80, 40))
    pygame.draw.ellipse(surface, BLUE, (x + 30, y - 10, 60, 30))
    pygame.draw.ellipse(surface, BLUE, (x + 50, y + 10, 50, 25))


def draw_enemies(surface):
    for e in enemies:
        pygame.draw.rect(surface, (200, 50, 50), (e['x'], e['y'], e['w'], e['h']))


def spawn_enemy(x, y, w=32, h=32):
    eid = f'e{len(enemies)+1}'
    enemies.append({'id': eid, 'x': x, 'y': y, 'w': w, 'h': h})
