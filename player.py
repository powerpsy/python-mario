import pygame
from settings import WIDTH, HEIGHT, PINK
from world import platforms, enemies
from assets import get_image


class Kirby:
    def __init__(self):
        self.x = WIDTH // 2
        self.y = HEIGHT // 2
        self.radius = 32
        self.speed = 5
        self.vel_y = 0
        self.on_ground = False
        self.state = "idle"
        self.frame = 0
        self.frame_timer = 0

        # assets
        self.img_idle = get_image('kirby_idle.png')
        self.img_walk = get_image('kirby_walk.png')
        self.img_jump = get_image('kirby_jump.png')
        # inhale state
        self.captured = None  # enemy id captured

    def draw(self, surface):
        # If images available, blit them; else fallback to circle
        img = None
        if self.state == 'jump' and self.img_jump:
            img = self.img_jump
        elif self.state == 'walk' and self.img_walk:
            img = self.img_walk
        elif self.img_idle:
            img = self.img_idle

        if img:
            rect = img.get_rect(center=(int(self.x), int(self.y)))
            surface.blit(img, rect)
        else:
            # Simple animation using color/frame
            if self.state == "jump":
                color = (255, 105, 180)
            elif self.state == "walk":
                color = (255, 160, 203) if self.frame == 0 else PINK
            elif self.state == "inactive":
                color = (0, 0, 120)
            else:
                color = PINK
            pygame.draw.circle(surface, color, (int(self.x), int(self.y)), self.radius)
        # If captured enemy, draw an indicator
        if self.captured:
            pygame.draw.circle(surface, (255, 255, 0), (int(self.x), int(self.y) - self.radius - 6), 6)

    # Inhale / capture
    def start_inhale(self):
        # find nearest enemy within range
        for e in enemies:
            ex, ey, ew, eh = e['x'], e['y'], e['w'], e['h']
            dx = abs((self.x) - (ex + ew / 2))
            dy = abs((self.y) - (ey + eh / 2))
            if dx < 48 and dy < 48:
                self.captured = e['id']
                # remove from world
                enemies.remove(e)
                return True
        return False

    def swallow(self):
        if self.captured:
            # For now, swallowing simply clears captured and sets a state
            self.state = 'idle'
            # In a real implementation we'd grant a power
            self.captured = None
            return True
        return False

    def move(self, keys):
        moving = False
        if keys[pygame.K_LEFT]:
            self.x -= self.speed
            moving = True
        if keys[pygame.K_RIGHT]:
            self.x += self.speed
            moving = True

        # Gravité
        self.vel_y += 1
        self.y += self.vel_y

        # Collision avec le sol
        ground_level = HEIGHT - 100 - self.radius
        if self.y > ground_level:
            self.y = ground_level
            self.vel_y = 0
            self.on_ground = True
        else:
            self.on_ground = False

        # Collision avec les plateformes
        kirby_rect = pygame.Rect(self.x - self.radius, self.y - self.radius, self.radius * 2, self.radius * 2)
        for plat in platforms:
            plat_rect = pygame.Rect(plat)
            if kirby_rect.colliderect(plat_rect):
                if self.vel_y > 0 and self.y - self.radius < plat[1] < self.y + self.radius:
                    self.y = plat[1] - self.radius
                    self.vel_y = 0
                    self.on_ground = True

        # Limites
        self.x = max(self.radius, min(WIDTH - self.radius, self.x))

        # Etat
        if not self.on_ground:
            self.state = "jump"
        elif moving:
            self.state = "walk"
        else:
            self.state = "idle"

        # Animation frame
        if self.state == "walk":
            self.frame_timer += 1
            if self.frame_timer > 8:
                self.frame = (self.frame + 1) % 2
                self.frame_timer = 0
        else:
            self.frame = 0
            self.frame_timer = 0
