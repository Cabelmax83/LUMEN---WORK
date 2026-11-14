import pygame, math
from animation import Animation
from settings import animations_folder, clock
pygame.init()

class Player():
    def __init__(self, numberOfAnimations, spriteWidth, spriteHeight):
        # Create a hierarchy for the animations
        self.playerAnimations = Animation(animations_folder, spriteWidth, spriteHeight, numberOfAnimations)

        # Manage the player variables
        self.x = 0
        self.y = 0
        self.speed = 350
        self.currentAnimation = 'IDLE'
        self.animationCount = 0
        self.direction = 4
        self.animationStrToInt = {
            'IDLE': 0,
            'RUN': 1
        }

    def UpdatePlayer(self, dt):
        # Update player direction
        keyboardKeys = pygame.key.get_pressed()
        self.dy = keyboardKeys[pygame.K_s] - keyboardKeys[pygame.K_z]
        self.dx = keyboardKeys[pygame.K_d] - keyboardKeys[pygame.K_q]
        self.directions = {
            (1, 0): 0,    # Right
            (1, -1): 2,   # Up-Right
            (0, -1): 1,   # Up
            (-1, -1): 3,  # Up-Left
            (-1, 0): 7,   # Left
            (-1, 1): 6,   # Down-Left
            (0, 1): 4,    # Down
            (1, 1): 5     # Down-Right
        }    
        # Update player animation and current state
        if self.dx != 0 or self.dy != 0:
            self.direction = self.directions[(self.dx, self.dy)]
            self.currentAnimation = 'RUN'
            lenght = math.sqrt(self.dx**2 + self.dy**2)
            self.dx /= lenght
            self.dy /= lenght
        else:
            self.currentAnimation = 'IDLE'
            

        # Update the player position
        self.x += self.dx * self.speed * dt
        self.y += self.dy * self.speed * dt
        # Increasing and resetting the animationCount
        self.animationCount += 10*dt
        self.sprite = self.playerAnimations.animationList[self.animationStrToInt[self.currentAnimation]]['Animations'][self.direction]['AnimationFrames']
        if self.animationCount >= len(self.sprite):
            self.animationCount = 0


    def DrawPlayer(self, screen, camera):
        # for animation in self.animationsList:
        #     screen.blit(self.animationsList[self.animationsMeaning[self.currentAnimation][self.direction]])
        self.scaledImage = pygame.transform.scale_by(self.image, camera.zoom)
        screen_position = camera.Apply((self.x,self.y))
        screen.blit(self.sprite[math.floor(self.animationCount)], screen_position)