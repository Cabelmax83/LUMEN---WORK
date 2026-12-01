import pygame
from pathlib import Path

assets_folder = Path(__file__).parent.parent / "assets"
animations_folder = assets_folder / "animations"
maps_folder = assets_folder / "maps"
inventory_folder = assets_folder / "inventory"
maps_folder_placeholder = assets_folder / "maps" / "placeholder_test_zone"

clock = pygame.time.Clock()