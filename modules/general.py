import pygame
from player import Player
pygame.init()

screen = pygame.display.set_mode((800,600))

gameRunning = True

while gameRunning:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameRunning = False

    # Import the player
    hero = Player(2, 84, 84)

pygame.quit()