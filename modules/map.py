import pygame, pytmx
pygame.init()

class Map:
    def __init__(self, tmxMapPath):
        self.mapScaling = 2.5
        self.tmxData = pytmx.load_pygame(tmxMapPath)
        self.mapSurface = pygame.Surface((
            int(self.tmxData.width * self.tmxData.tilewidth * self.mapScaling),
            int(self.tmxData.height * self.tmxData.tileheight * self.mapScaling)
        ), pygame.SRCALPHA)
        self.dynamicObjects = []
        self.shadowObjects = []
        self.scaledMap = self.mapSurface
        self.lastZoom = 1.0
        for layer in self.tmxData.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                for x, y, gid in layer:
                    tile = self.tmxData.get_tile_image_by_gid(gid)

                    if tile:
                        scaledTile = pygame.transform.scale_by(
                            tile,
                            self.mapScaling
                        )

                        self.mapSurface.blit(
                            scaledTile,
                            (
                                round(x * self.tmxData.tilewidth * self.mapScaling),
                                round(y * self.tmxData.tileheight * self.mapScaling)
                            )
                        )
            elif isinstance(layer, pytmx.TiledObjectGroup):
                if layer.name == 'Nature' or layer.name == 'Decals':
                    for obj in layer:
                        if obj.image:
                            scaledImage = pygame.transform.scale_by(obj.image, self.mapScaling)
                            
                            # Formule exacte basée sur l'ancrage officiel (milieu de la base) :
                            # X = obj.x moins la moitié de la largeur de l'image (pour centrer)
                            # Y = obj.y moins toute la hauteur de l'image (pour poser le bas sur obj.y)
                            draw_x = obj.x - (obj.image.get_width() / 2)
                            draw_y = obj.y - obj.image.get_height()

                            dynamicObject = {
                                'image': scaledImage,
                                'coordinates': (
                                    round(draw_x * self.mapScaling),
                                    round(draw_y * self.mapScaling)
                                ),
                                # Le tri de profondeur utilise directement obj.y (la ligne des pieds)
                                'sort_y': obj.y * self.mapScaling
                            }
                            self.dynamicObjects.append(dynamicObject)
                elif layer.name == 'Shadows':
                    for obj in layer:
                        if obj.image:
                            scaledImage = pygame.transform.scale_by(
                                obj.image,
                                self.mapScaling
                            )

                            self.mapSurface.blit(
                                scaledImage,
                                (
                                    round(obj.x * self.mapScaling),
                                    round(obj.y * self.mapScaling)
                                )
                            )


       # Manage the collisions
        self.collisions = []
        collisionLayer = self.tmxData.get_layer_by_name('collisions')

        for obj in collisionLayer:
            # Si vos rectangles dans Tiled sont ancrés par leur base :
            draw_x = obj.x
            draw_y = obj.y

            rect = pygame.Rect(
                draw_x * self.mapScaling, 
                draw_y * self.mapScaling, 
                obj.width * self.mapScaling, 
                obj.height * self.mapScaling
            )
            self.collisions.append(rect)

    def DrawMap(self, screen, camera, player):   

        playerObject = {
            'name': player,
            'image': player.image,
            'coordinates': (player.x, player.y),
            'sort_y': player.sort_y
        }
        renderList = self.dynamicObjects.copy()

        # renderList.append(playerObject)

        renderList.sort(key=lambda obj: obj['sort_y'])

        for obj in renderList:
            screen.blit(
                obj['image'],
                camera.Apply(obj['coordinates'])
            )
        
        self.dynamicObjects.sort(key=lambda obj: obj['sort_y'])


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
        for obj in self.dynamicObjects:
            screen.blit(
                obj['image'],
                camera.Apply(obj['coordinates'])
            )

    def DrawCollisions(self, screen, camera):
        for i in self.collisions:
            for rect in self.collisions:
                pygame.draw.rect(screen, (0,0,255), camera.Apply(rect), 2)