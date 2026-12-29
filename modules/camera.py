import pygame
pygame.init()

class Camera():
    def __init__(self, width, height):
        self.x = 0; self.y = 0
        self.width, self.height = width, height
        self.offset = pygame.Vector2(self.x, self.y)
        self.zoom = 1.4
        self.center = pygame.Vector2(self.width/2, self.height/2)
        self.smoothness = 0.10

    def UpdateCamera(self, target):
        # Center the camera and update it with smoothness
        self.targetX = target.x - self.width / (2.2*self.zoom)
        self.targetY = target.y - self.height / (2.2*self.zoom)
        self.offset.x = self.offset.x + (self.targetX - self.offset.x) * self.smoothness
        self.offset.y = self.offset.y + (self.targetY - self.offset.y) * self.smoothness

    def Apply(self, position, image=None):
        # Manage the apply method for rects
        if isinstance(position, pygame.Rect):
            relativePosition = pygame.Vector2(position.topleft) - self.offset
            screenPosition = relativePosition * self.zoom

            return pygame.Rect(
                int(screenPosition.x),
                int(screenPosition.y),
                int(position.width * self.zoom),
                int(position.height * self.zoom)
            )
        relativePosition = pygame.Vector2(position) - self.offset
        screenPosition = relativePosition * self.zoom
        if image != None:
            newSize = (
                    int(image.get_width() * self.zoom),
                    int(image.get_height() * self.zoom) 
                )

            image = pygame.transform.scale(image, newSize)  
            return image, screenPosition
        
        return screenPosition   
