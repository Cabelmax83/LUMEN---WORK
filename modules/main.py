import pygame
from animation import Animation
from settings import clock, maps_folder, maps_folder_placeholder
from player import Player
from map import Map
from camera import Camera
from inventory import Inventory
pygame.init()

screen = pygame.display.set_mode((800,600))

# Import the camera 
camera = Camera(800, 600)

# Import the player
hero = Player(84, 84)

# Import the inventory
inventory = Inventory(150, 220, 125.5, 125.5)

# Import the map
map = Map(maps_folder_placeholder / "forest_path_map.tmx")

gameRunning = True
while gameRunning:

    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameRunning = False

        if event.type == pygame.KEYDOWN:
            # Open the inventory with the key 'e'
            if event.key == pygame.K_e:
                if not inventory.isOpenned:
                    inventory.isOpenned = True
                else:
                    inventory.isOpenned = False
            if event.key == pygame.K_f:
                if not inventory.isOpenned:
                    hero.isHoldingLantern = True

    screen.fill((0, 0, 0))

    # Update the player
    hero.UpdatePlayer(dt, map.tmxData, map.collisions)

    # Update the camera
    camera.UpdateCamera(hero)

    # Draw the map
    map.DrawMap(screen, camera, hero)

    # Draw the map collisions for debug
    # map.DrawCollisions(screen, camera)

    # Draw the player
    hero.DrawPlayer(screen, camera)

    # Manage the visibility of the inventory
    if inventory.isOpenned == True:
        # Draw the inventory
        inventory.DrawInventory(screen)

    pygame.display.flip()

pygame.quit()