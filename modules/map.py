import pygame, pytmx
pygame.init()

class Map:
    def __init__(self, tmxMapPath):
        self.tmxData = pytmx.load_pygame(tmxMapPath)
        map_surface = pygame.Surface((
            self.tmx_data.width * self.tmx_data.tilewidth,
            self.tmx_data.height * self.tmx_data.tileheight
        ))
        self.mapSurface = None

    def DrawMap(self, screen):
        for layer in self.tmx_data.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                for x, y, gid in layer:
                    tile = self.tmx_data.get_tile_image_by_gid(gid)
                    if tile:
                        self.map_surface.blit(tile, (x * self.tmx_data.tilewidth, y *self.tmx_data.tileheight))

        screen.blit(self.map_surface, (0, 0))
