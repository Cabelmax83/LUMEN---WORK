import pygame, pytmx
pygame.init()

class Map:
    def __init__(self, tmxMapPath):
        self.tmxData = pytmx.load_pygame(tmxMapPath)
        self.mapSurface = pygame.Surface((
            self.tmxData.width * self.tmxData.tilewidth,
            self.tmxData.height * self.tmxData.tileheight
        ), pygame.SRCALPHA)
        for layer in self.tmxData.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                for x, y, gid in layer:
                    tile = self.tmxData.get_tile_image_by_gid(gid)
                    if tile:
                        self.mapSurface.blit(tile, (x * self.tmxData.tilewidth, y *self.tmxData.tileheight))

    def DrawMap(self, screen, camera):        
        screen.blit(self.mapSurface, camera.Apply((0, 0)))
