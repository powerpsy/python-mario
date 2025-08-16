import pygame
import sys
from settings import WIDTH, HEIGHT, WHITE, PINK, GREEN, BLUE
from world import draw_ground, draw_cloud, draw_platforms
from world import draw_enemies
from player import Kirby

# Initialisation de Pygame et de la fenêtre
pygame.init()
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Kirby Python")
font = pygame.font.SysFont('Arial', 36)
font_small = pygame.font.SysFont('Consolas', 18)
# Debug overlay toggle
debug_enabled = True
clock = pygame.time.Clock()

# Instance
kirby = Kirby()

# Variables globales pour effets
inactive_timer = 0
particles = []  # list of [x,y,ttl]


def main():
    global inactive_timer, particles, debug_enabled
    running = True
    while running:
        jump_pressed = False
        keys = pygame.key.get_pressed()

        # Inactivity timer
        if not any([keys[pygame.K_LEFT], keys[pygame.K_RIGHT], keys[pygame.K_SPACE]]):
            inactive_timer += 1
        else:
            inactive_timer = 0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if event.key == pygame.K_SPACE:
                    jump_pressed = True
                # Inhale / capture (X) and swallow (C)
                if event.key == pygame.K_x:
                    kirby.start_inhale()
                if event.key == pygame.K_c:
                    kirby.swallow()
                # Toggle debug overlay (F3)
                if event.key == pygame.K_F3:
                    debug_enabled = not debug_enabled

        # Jump handling (only when pressed)
        if jump_pressed and kirby.on_ground:
            kirby.vel_y = -15
            kirby.on_ground = False

        # Move Kirby
        kirby.move(keys)

        # Particles: generate when moving horizontally
        if keys[pygame.K_LEFT] or keys[pygame.K_RIGHT]:
            particles.append([kirby.x, kirby.y + kirby.radius + 4, 20])

        # Update particles
        for p in particles:
            p[2] -= 1
        particles = [p for p in particles if p[2] > 0]
        if len(particles) > 30:
            particles = particles[-30:]

        # Draw
        if inactive_timer > 120:
            window.fill((0, 0, 120))
        else:
            window.fill(WHITE)

        draw_ground(window)
        draw_cloud(window, 100, 80)
        draw_cloud(window, 300, 50)
        draw_cloud(window, 600, 100)
        draw_platforms(window)

        # Kirby
        kirby.draw(window)
        
        # Draw particles
        if particles:
            for p in particles:
                pygame.draw.circle(window, (255, 0, 0), (int(p[0]), int(p[1])), 10)
            txt = font.render(f'PARTICULES : {len(particles)}', True, (255, 0, 0))
            window.blit(txt, (WIDTH//2 - 140, HEIGHT - 60))

        # Draw enemies
        draw_enemies(window)

        # Inactivity indicator
        if inactive_timer > 120:
            txt = font.render('INACTIF', True, (0, 255, 255))
            window.blit(txt, (WIDTH//2 - 80, HEIGHT//2 - 24))

        # Debug overlay
        if debug_enabled:
            overlay = pygame.Surface((260, 140), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            fps = int(clock.get_fps())
            lines = [
                f'FPS: {fps}',
                f'Kirby x,y: {int(kirby.x)},{int(kirby.y)}',
                f'vel_y: {kirby.vel_y}',
                f'on_ground: {kirby.on_ground}',
                f'particles: {len(particles)}',
                f'inactive: {inactive_timer}'
            ]
            for i, line in enumerate(lines):
                t = font_small.render(line, True, (255, 255, 255))
                overlay.blit(t, (8, 8 + i * 20))
            window.blit(overlay, (8, 8))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == '__main__':
    main()
