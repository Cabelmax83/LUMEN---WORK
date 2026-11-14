import pygame
from modules.main import SpriteSheetCutter, assets_folder
from pathlib import Path
pygame.init()


class Animation:
    def __init__(self, folderPath, spriteWidth, spriteHeight, numberOfDirections):

        self.animationList = []

        for animationFolder in folderPath.iterdir():

            if not animationFolder.is_dir():
                continue

            currentAnimation = {
                "Name": animationFolder.name,
                "Animations": []
            }

            for directionFolder in animationFolder.iterdir():

                if not directionFolder.is_dir():
                    continue

                currentDirectionAnimation = {
                    "Name": directionFolder.name,
                    "AnimationFrames": []
                }

                for spriteSheet in directionFolder.glob("*.png"):

                    frames = SpriteSheetCutter(
                        spriteSheet,
                        spriteWidth,
                        spriteHeight
                    )

                    currentDirectionAnimation["AnimationFrames"].extend(frames)

                currentAnimation["Animations"].append(
                    currentDirectionAnimation
                )

            self.animationList.append(currentAnimation)

        