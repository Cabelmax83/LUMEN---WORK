import pygame
from settings import inventory_folder
pygame.init()

class Inventory():
    def __init__(self, x, y, slotWidth, slotHeight):
        self.x, self.y = x,y
        self.slotWidth, self.slotHeight = slotWidth, slotHeight
        self.image = pygame.image.load(inventory_folder / 'inventoryExample.png')
        self.width, self.height = self.image.get_width(), self.image.get_height()
        self.imageScaled = pygame.transform.scale(self.image, (self.width*0.3, self.height*0.3))
        self.isOpenned = False

    def DrawInventory(self, screen):
        screen.blit(self.imageScaled, (self.x, self.y))