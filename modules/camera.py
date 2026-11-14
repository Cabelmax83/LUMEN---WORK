<<<<<<< HEAD
import pygame, math, pytmx
from pathlib import Path

pygame.init()

# CONFIGURATION
assets_folder = Path(__file__).parent / "assets"

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("My Game")

clock = pygame.time.Clock()

hero_x = 100
hero_y = 100
hero_speed = 5

hero_direction = 0
hero_animation = "idle"

idle = []
run = []
count = 0

ZOOM = 1.0
MIN_ZOOM = 1.0
MAX_ZOOM = 4.0
ZOOM_STEP = 0.25

CAMERA_SMOOTHNESS = 0.10

camera_x = 0.0
camera_y = 0.0

# CHARGEMENT DES SPRITES

def SpriteSheetCutter(image_path, sprite_width, sprite_height):
    sprite_sheet = pygame.image.load(image_path).convert_alpha()
    sheet_width, sheet_height = sprite_sheet.get_size()

    sprites = []

    for y in range(0, sheet_height, sprite_height):
        for x in range(0, sheet_width, sprite_width):
            rect = pygame.Rect(x, y, sprite_width, sprite_height)
            sprites.append(sprite_sheet.subsurface(rect))

    return sprites


def load_sprites(sprite_list, folder_name):
    folder_path = assets_folder / folder_name

    for file in sorted(folder_path.iterdir()):
        if file.suffix.lower() in [".png", ".jpg", ".jpeg"]:
            sprite_list.append(
                [SpriteSheetCutter(str(file), 84, 84)]
            )


load_sprites(idle, "idle")
load_sprites(run, "run")


# CHARGEMENT DE LA MAP

tmx_data = pytmx.load_pygame("assets/map_test.tmx")

map_surface = pygame.Surface((
    tmx_data.width * tmx_data.tilewidth,
    tmx_data.height * tmx_data.tileheight
), pygame.SRCALPHA)

for layer in tmx_data.visible_layers:
    if isinstance(layer, pytmx.TiledTileLayer):
        for x, y, gid in layer:
            tile = tmx_data.get_tile_image_by_gid(gid)

            if tile:
                map_surface.blit(
                    tile,
                    (x * tmx_data.tilewidth,
                     y * tmx_data.tileheight)
                )


# CACHE DU ZOOM
zoomed_map = None
zoomed_sprites = {}

def update_zoom():
    global zoomed_map, zoomed_sprites

    map_width = max(1, int(map_surface.get_width() * 0.25 * ZOOM))
    map_height = max(1, int(map_surface.get_height() * 0.25 * ZOOM))

    zoomed_map = pygame.transform.scale(
        map_surface,
        (map_width, map_height)
    )

    zoomed_sprites.clear()

    for direction in idle:
        for frames in direction:
            for sprite in frames:
                size = (
                    max(1, int(sprite.get_width() * 0.25 * ZOOM)),
                    max(1, int(sprite.get_height() * 0.25 * ZOOM))
                )
                zoomed_sprites[id(sprite)] = pygame.transform.scale(
                    sprite, size
                )

    for direction in run:
        for frames in direction:
            for sprite in frames:
                size = (
                    max(1, int(sprite.get_width() * 0.25 * ZOOM)),
                    max(1, int(sprite.get_height() * 0.25 * ZOOM))
                )
                zoomed_sprites[id(sprite)] = pygame.transform.scale(
                    sprite, size
                )


update_zoom()


# BOUCLE PRINCIPALE

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEWHEEL:

            old_zoom = ZOOM

            ZOOM += event.y * ZOOM_STEP
            ZOOM = max(MIN_ZOOM, min(ZOOM, MAX_ZOOM))

            if ZOOM != old_zoom:
                update_zoom()


    # DÉPLACEMENT

    keys = pygame.key.get_pressed()

    dx = keys[pygame.K_d] - keys[pygame.K_q]
    dy = keys[pygame.K_s] - keys[pygame.K_z]

    directions = {
        (1, 0): 0,
        (1, -1): 2,
        (0, -1): 1,
        (-1, -1): 3,
        (-1, 0): 7,
        (-1, 1): 6,
        (0, 1): 4,
        (1, 1): 5
    }

    if dx or dy:

        hero_animation = "run"
        hero_direction = directions[(dx, dy)]

        length = math.sqrt(dx**2 + dy**2)

        dx /= length
        dy /= length

    else:
        hero_animation = "idle"


    hero_x += dx * hero_speed
    hero_y += dy * hero_speed


    # ANIMATION

    count += 0.10

    if math.floor(count) >= 8:
        count = 0

    frame_index = math.floor(count)

    if hero_animation == "idle":
        player_image = idle[hero_direction][0][frame_index]
    else:
        player_image = run[hero_direction][0][frame_index]

    player_image = zoomed_sprites[id(player_image)]


    # CAMÉRA

    player_world_x = hero_x * 0.25 * ZOOM
    player_world_y = hero_y * 0.25 * ZOOM

    target_x = player_world_x - SCREEN_WIDTH / 2
    target_y = player_world_y - SCREEN_HEIGHT / 2

    camera_x += (target_x - camera_x) * CAMERA_SMOOTHNESS
    camera_y += (target_y - camera_y) * CAMERA_SMOOTHNESS


    # AFFICHAGE

    screen.fill((0, 0, 0))

    screen.blit(
        zoomed_map,
        (-round(camera_x), -round(camera_y))
    )

    player_x = player_world_x - camera_x
    player_y = player_world_y - camera_y

    screen.blit(
        player_image,
        (round(player_x), round(player_y))
    )

    pygame.display.flip()

    clock.tick(60)


pygame.quit()
=======
import pygame
pygame.init()

class Camera():
    def __init__(self):
        self.x = 0
        self.y = 0
        self.offset = pygame.Vector2(self.x, self.y)
>>>>>>> dd0e42a (Update LUMEN)
