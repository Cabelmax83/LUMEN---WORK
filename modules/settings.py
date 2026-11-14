import pygame
from pathlib import Path

assets_folder = Path(__file__).parent.parent / "assets"
animations_folder = assets_folder / "animations"
maps_folder = assets_folder / "maps"

clock = pygame.time.Clock()