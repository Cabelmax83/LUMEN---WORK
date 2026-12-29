import pygame
from animation import Animation
from settings import clock, maps_folder, maps_folder_placeholder
from player import Player
from map import Map
from camera import Camera
pygame.init()

screen = pygame.display.set_mode((800,600))

# Import the camera 
camera = Camera(800, 600)

# Import the player
hero = Player(84, 84)

# Import the map
map = Map(maps_folder / "MAP_PROTOTYPE.tmx")

gameRunning = True
while gameRunning:

    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_f:
                hero.LanternEquiping()
        if event.type == pygame.QUIT:
            gameRunning = False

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

    pygame.display.flip()

pygame.quit()