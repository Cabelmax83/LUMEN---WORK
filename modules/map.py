import pygame
import pytmx


class Map:
    def __init__(self, tmxMapPath):
        self.mapScale = 3
        self.tmxData = pytmx.load_pygame(tmxMapPath)

        mapWidth = self.tmxData.width * self.tmxData.tilewidth
        mapHeight = self.tmxData.height * self.tmxData.tileheight

        self.mapSurface = pygame.Surface(
            (mapWidth, mapHeight),
            pygame.SRCALPHA
        )

        self.dynamicObjects = []
        self.collisions = []

        # Dessine les couches de tuiles et les ombres à leur taille d'origine.
        for layer in self.tmxData.visible_layers:
            if isinstance(layer, pytmx.TiledTileLayer):
                for x, y, gid in layer:
                    if gid == 0:
                        continue

                    image = self.tmxData.get_tile_image_by_gid(gid)
                    if image is not None:
                        self.mapSurface.blit(
                            image,
                            (
                                x * self.tmxData.tilewidth,
                                y * self.tmxData.tileheight
                            )
                        )

            elif isinstance(layer, pytmx.TiledObjectGroup):
                if layer.name == "Shadows":
                    for obj in layer:
                        if obj.image is not None:
                            self.mapSurface.blit(
                                obj.image,
                                (round(obj.x), round(obj.y))
                            )

                elif layer.name in ("Nature", "Decals"):
                    for obj in layer:
                        if obj.image is not None:
                            self.dynamicObjects.append({
                                "image": obj.image,
                                "coordinates": (
                                    round(obj.x),
                                    round(obj.y)
                                ),
                                "sort_y": obj.y + obj.height
                            })

        # Charge les rectangles de collision si la couche existe.
        try:
            collisionLayer = self.tmxData.get_layer_by_name("collisions")
        except ValueError:
            collisionLayer = None

        if collisionLayer is not None:
            for obj in collisionLayer:
                self.collisions.append(
                    pygame.Rect(
                        round(obj.x),
                        round(obj.y),
                        round(obj.width),
                        round(obj.height)
                    )
                )

        self.lastZoom = None
        self.scaledMap = self.mapSurface

    def DrawMap(self, screen, camera, player):
        # L'échelle x3 s'applique à la carte affichée.
        # Les positions restent dans les unités d'origine pour la caméra.
        combinedZoom = self.mapScale * camera.zoom

        if combinedZoom != self.lastZoom:
            newSize = (
                max(1, round(self.mapSurface.get_width() * combinedZoom)),
                max(1, round(self.mapSurface.get_height() * combinedZoom))
            )
            self.scaledMap = pygame.transform.scale(
                self.mapSurface,
                newSize
            )
            self.lastZoom = combinedZoom

        # Place le fond agrandi selon l'offset de la caméra.
        mapPosition = pygame.Vector2(-camera.offset.x, -camera.offset.y)
        mapPosition *= combinedZoom
        screen.blit(self.scaledMap, mapPosition)

        # Garde les objets dans les coordonnées et le tri du script d'origine.
        renderList = self.dynamicObjects.copy()
        renderList.append({
            "image": player.image,
            "coordinates": (player.x, player.y),
            "sort_y": player.sort_y
        })
        renderList.sort(key=lambda item: item["sort_y"])

        for item in renderList:
            image = item["image"]
            zoomedImage = pygame.transform.scale(
                image,
                (
                    max(1, round(image.get_width() * combinedZoom)),
                    max(1, round(image.get_height() * combinedZoom))
                )
            )

            # Même transformation pour leurs positions que pour le fond.
            objectPosition = pygame.Vector2(item["coordinates"])
            objectPosition -= camera.offset
            objectPosition *= combinedZoom

            screen.blit(zoomedImage, objectPosition)

    def DrawCollisions(self, screen, camera):
        combinedZoom = self.mapScale * camera.zoom

        for rect in self.collisions:
            scaledRect = pygame.Rect(
                round((rect.x - camera.offset.x) * combinedZoom),
                round((rect.y - camera.offset.y) * combinedZoom),
                round(rect.width * combinedZoom),
                round(rect.height * combinedZoom)
            )

            pygame.draw.rect(
                screen,
                (0, 0, 255),
                scaledRect,
                2
            )