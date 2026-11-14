import pygame

def SpriteSheetCutter(image_path, sprite_width, sprite_height, frameNumber=None):
    sprite_sheet = pygame.image.load(image_path).convert_alpha()
    sheet_width, sheet_height = sprite_sheet.get_size()
    sprites = [
                sprite_sheet.subsurface(pygame.Rect(x, y, sprite_width, sprite_height))
                for y in range(0, sheet_height, sprite_height)
                for x in range(0, sheet_width, sprite_width)
              ]

    if not frameNumber == None:
        sprites = sprites[:frameNumber]

    return sprites