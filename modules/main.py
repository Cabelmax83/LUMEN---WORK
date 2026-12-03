import pygame

from settings import clock, maps_folder_placeholder
from player import Player
from map import Map
from camera import Camera
from inventory import Inventory


pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("LUMEN")

camera = Camera(800, 600)
hero = Player(84, 84)
inventory = Inventory(150, 220, 125.5, 125.5)

# Cette ligne charge forest_path_map.tmx.
map = Map(maps_folder_placeholder / "forest_path_map.tmx")

gameRunning = True

while gameRunning:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameRunning = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_e:
                inventory.isOpenned = not inventory.isOpenned

            elif event.key == pygame.K_f and not inventory.isOpenned:
                hero.isHoldingLantern = True

    screen.fill((0, 0, 0))

    hero.UpdatePlayer(dt, map.tmxData, map.collisions)
    camera.UpdateCamera(hero)

    map.DrawMap(screen, camera, hero)
    hero.DrawPlayer(screen, camera)

    if inventory.isOpenned:
        inventory.DrawInventory(screen)

    pygame.display.flip()

pygame.quit()