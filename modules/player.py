import pygame, math
from animation import Animation
from settings import animations_folder, clock
pygame.init()

class Player():
    def __init__(self, spriteWidth, spriteHeight):
        # Create a hierarchy for the animations
        self.playerAnimations = Animation(animations_folder, spriteWidth, spriteHeight)

        # Manage the player variables
        self.x = 100
        self.y = 200
        self.speed = 350
        self.spriteWidth, self.spriteHeight = spriteWidth, spriteHeight
        self.spriteWidth, self.spriteHeight = spriteWidth, spriteHeight
        self.spriteWidthAdjusted, self.spriteHeightAdjusted = 32, 18
        self.rect = pygame.Rect(
            self.x + 26,
            self.y + 56,
            self.spriteWidthAdjusted,
            self.spriteHeightAdjusted
        )
        self.currentAnimation = 'IDLE'
        self.animationCount = 0
        self.direction = 4
        self.isHoldingLantern = False

    def UpdatePlayer(self, dt, tmxData, collisions):
        # Variables de Map
        self.mapTmx = tmxData
        self.mapWidth = self.mapTmx.width * self.mapTmx.tilewidth
        self.mapHeight = self.mapTmx.height * self.mapTmx.tileheight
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
            self.currentAnimation = 'run'
            lenght = math.sqrt(self.dx**2 + self.dy**2)
            self.dx /= lenght
            self.dy /= lenght
        elif self.isHoldingLantern:
            self.currentAnimation = 'lantern_taking'
        else:
            self.currentAnimation = 'idle'


        # Update the player Y-sorting
        self.sort_y = self.y + self.spriteHeight

        # Verifying the player collisions
        self.moveX = self.dx * self.speed * dt
        self.moveY = self.dy * self.speed * dt
        predictedRect = self.rect.copy()
        predictedRect.x += round(self.moveX)

        for rect in collisions:
            if predictedRect.colliderect(rect):
                self.moveX = 0
                break

        predictedRect = self.rect.copy()
        predictedRect.y += round(self.moveY)

        for rect in collisions:
            if predictedRect.colliderect(rect):
                self.moveY = 0
                break

        # Update the player position
        self.x += self.moveX
        self.y += self.moveY

        self.rect.x = round(self.x + 26)
        self.rect.y = round(self.y + 56)

        # Increasing and resetting the animationCount
        self.animationCount += 10*dt
        self.sprite = self.playerAnimations.animationList[self.currentAnimation]['Animations'][self.direction]['AnimationFrames']
        if self.animationCount >= len(self.sprite):
            self.animationCount = 0
         # Player image
        self.image = self.sprite[math.floor(self.animationCount)]

    def LanternEquiping(self):
        # Catch when the player wants to take the lantern
        if self.isHoldingLantern:
            self.isHoldingLantern = False
        else:
            self.isHoldingLantern = True


    def DrawPlayer(self, screen, camera):
        self.image, self.position = camera.Apply((self.x,self.y), self.image)
        screen.blit(self.image, self.position)