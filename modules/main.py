import pygame, math, pytmx
from pathlib import Path
pygame.init()

assets_folder = Path(__file__).parent.parent / "assets"
animations_folder = assets_folder / "animations"

hero_direction = 0
hero_animation = "idle"
hero_x = 100
hero_y = 100
hero_speed = 4

idle = []
run = []
count = 0

animations = {
    "idle": idle,
    "run": run
}

screen = pygame.display.set_mode((800, 600))
game_surface = pygame.Surface((800, 600))
ZOOM = 1.0

title = pygame.display.set_caption("My Game")

clock = pygame.time.Clock()

def SpriteSheetCutter(image_path, sprite_width, sprite_height):
    sprite_sheet = pygame.image.load(image_path).convert_alpha()
    sheet_width, sheet_height = sprite_sheet.get_size()
    sprites = [
                sprite_sheet.subsurface(pygame.Rect(x, y, sprite_width, sprite_height))
                for y in range(0, sheet_height, sprite_height)
                for x in range(0, sheet_width, sprite_width)
              ]

    return sprites

def load_sprites(list, folder_name):
    folder_path = animations_folder / folder_name
    for file in folder_path.iterdir():
        list_ = []
        if file.suffix in [".png", ".jpg", ".jpeg"]:
            list_.append(SpriteSheetCutter(str(file), 84, 84))
        list.append(list_)

load_sprites(idle, "idle")
load_sprites(run, "run")

# Load de la map
tmx_data = pytmx.load_pygame('assets/map_test.tmx')

map_surface = pygame.Surface((
    tmx_data.width * tmx_data.tilewidth,
    tmx_data.height * tmx_data.tileheight
))

for layer in tmx_data.visible_layers:
    if isinstance(layer, pytmx.TiledTileLayer):
        for x, y, gid in layer:
            tile = tmx_data.get_tile_image_by_gid(gid)
            if tile:
                map_surface.blit(tile, (x * tmx_data.tilewidth, y * tmx_data.tileheight))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEWHEEL:
            ZOOM += event.y * 0.25
            ZOOM = max(1.0, min(ZOOM, 4.0))

    keys = pygame.key.get_pressed()
    dx = keys[pygame.K_d] - keys[pygame.K_q]
    dy = keys[pygame.K_s] - keys[pygame.K_z]
    directions = {
        (0, 0): None,
        (1, 0): 0,    # Right
        (1, -1): 2,   # Up-Right
        (0, -1): 1,   # Up
        (-1, -1): 3,  # Up-Left
        (-1, 0): 7,   # Left
        (-1, 1): 6,   # Down-Left
        (0, 1): 4,    # Down
        (1, 1): 5     # Down-Right
    }        

    if dx or dy:
        hero_animation = "run"
        hero_direction = directions.get((dx, dy))

        lenght = math.sqrt(dx**2 + dy**2)
        dx /= lenght
        dy /= lenght
    else:
        hero_animation = "idle"

    hero_x += dx * hero_speed
    hero_y += dy * hero_speed

    count += 0.10

    zoomed_map = pygame.transform.scale(
    map_surface,
    (int(map_surface.get_width() * 0.25 * ZOOM),
     int(map_surface.get_height() * 0.25 * ZOOM))
    )

    game_surface.blit(zoomed_map, (0, 0))

    if math.floor(count) >= 8:
        count = 0

    sprite = animations[hero_animation][hero_direction][0]
    frame = [math.floor(count)]
    game_surface.blit(animations[hero_animation][hero_direction][0][math.floor(count)], (hero_x, hero_y))

    zoomed_surface = pygame.transform.scale(
        game_surface,
        (int(800 * ZOOM), int(600 * ZOOM))
    )

    screen.fill((0, 0, 0))
    screen.blit(zoomed_surface, (0, 0))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()