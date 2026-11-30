import pygame
from spriteSheetCutter import SpriteSheetCutter
from pathlib import Path


class Animation:
    def __init__(self, folderPath, spriteWidth, spriteHeight):
        self.animationList = {}

        for animationFolder in sorted(folderPath.iterdir()):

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
                        spriteHeight,
                        frameNumber=8
                    )

                    currentDirectionAnimation["AnimationFrames"].extend(frames)

                currentAnimation["Animations"].append(
                    currentDirectionAnimation
                )

            self.animationList[animationFolder.name] = currentAnimation