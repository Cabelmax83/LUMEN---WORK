import pygame, pytmx
pygame.init()

class Map:
    def __init__(self, tmxMapPath):
        self.tmxData = pytmx.load_pygame(tmxMapPath)
        self.mapSurface = pygame.Surface((
            self.tmxData.width * self.tmxData.tilewidth,
            self.tmxData.height * self.tmxData.tileheight
        ), pygame.SRCALPHA)
        self.scaledMap = self.mapSurface
        self.lastZoom = 1.0
        for layer in self.tmxData.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                for x, y, gid in layer:
                    tile = self.tmxData.get_tile_image_by_gid(gid)
                    if tile:
                        self.mapSurface.blit(tile, (x * self.tmxData.tilewidth, y *self.tmxData.tileheight))

        # Manage the collisions
        self.collisions = []
        collisionLayer = self.tmxData.get_layer_by_name('Collisions')

        for obj in collisionLayer:
            rect = pygame.Rect(obj.x, obj.y, obj.width, obj.height)
            self.collisions.append(rect)

    def DrawMap(self, screen, camera):   
        if camera.zoom != self.lastZoom:
            newSize = (
                int(self.mapSurface.get_width() * camera.zoom),
                int(self.mapSurface.get_height() * camera.zoom)
            )

            self.scaledMap = pygame.transform.scale(
                self.mapSurface,
                newSize
            )

            self.lastZoom = camera.zoom
  
        screen.blit(self.scaledMap, camera.Apply((0, 0)))

    def DrawCollisions(self, screen, camera):
        for i in self.collisions:
            for rect in self.collisions:
                pygame.draw.rect(screen, (0,0,255), camera.Apply(rect), 2)
