import pygame, math, pytmx
from pathlib import Path
pygame.init()

screen = pygame.display.set_mode((800, 600))
game_surface = pygame.Surface((800, 600))
ZOOM = 1.0

title = pygame.display.set_caption("My Game")

# Load de la map
tmx_data = pytmx.load_pygame('assets/map_test.tmx')

running = True
while running:

        if event.type == pygame.MOUSEWHEEL:
            ZOOM += event.y * 0.25
            ZOOM = max(1.0, min(ZOOM, 4.0))      

    zoomed_map = pygame.transform.scale(
    map_surface,
    (int(map_surface.get_width() * 0.25 * ZOOM),
     int(map_surface.get_height() * 0.25 * ZOOM))
    )

    game_surface.blit(zoomed_map, (0, 0))

    zoomed_surface = pygame.transform.scale(
        game_surface,
        (int(800 * ZOOM), int(600 * ZOOM))
    )

    screen.fill((0, 0, 0))
    screen.blit(zoomed_surface, (0, 0))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()