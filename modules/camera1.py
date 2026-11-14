import pygame
pygame.init()

class Camera():
    def __init__(self, width, height):
        self.x = 0; self.y = 0
        self.width, self.height = width, height
        self.offset = pygame.Vector2(self.x, self.y)
        self.zoom = 1.0

    def UpdateCamera(self, target):
        # Center the camera
        self.offset.x = target.x - self.width /2
        self.offset.y = target.y - self.height /2

    def Apply(self, position):
        self.center = pygame.Vector2(self.width / 2, self.height / 2)
        screenPosition = (position - self.offset) * self.zoom
        return screenPosition
