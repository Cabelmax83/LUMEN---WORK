# A reparer

import pygame
from modules.main import animations_folder
from modules.animation import Animation
pygame.init()

class Player():
    def __init__(self, numberOfAnimations, spriteWidth, spriteHeight):
        # Create a hierarchy for the animations
        self.playerAnimations = []
        for i in range(numberOfAnimations):
            self.playerAnimations.append(Animation(animations_folder, 84, 84, 8))

    def UpdatePlayer(self):
        # Update player direction
        keyboardKeys = pygame.key.get_pressed()
        self.dx = keyboardKeys[pygame.K_z] - keyboardKeys[pygame.K_s]
        self.dy = keyboardKeys[pygame.K_q] - keyboardKeys[pygame.K_d]
        self.directions = {
            (0, 0): None,
            (1, 0): 0,    # Right
            (1, -1): 2,   # Up-Right
            (0, -1): 1,   # Up
            (-1, -1): 3,  # Up-Left
            (-1, 0): 7,   # Left
            (-1, 1): 6,   # Down-Left
            (0, 1): 4,    # Down
            (1, 1): 5     # Down-Right
        }    
        self.direction = self.directions((self.dx, self.dy))
        # Update player animation and current state
        self.currentAnimation = 'IDLE'

    def DrawPlayer(self, screen, x, y):
        self.x = x; self.y = y
        for animation in self.animationsList:
            screen.blit(self.animationsList[self.animationsMeaning[self.currentAnimation][self.direction]])