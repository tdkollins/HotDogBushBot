from enum import Enum


class BotConstants(Enum):
    game_window_title = "Adobe Flash Player 32"


class DebugLevel(Enum):
    verbose = "verbose"
    normal = "normal"
    none = "none"


class HotDog(Enum):
    raw_dog_location = (0.9, 0.85)
    bun_location = (0.35, 0.85)
    bun_prep_locations = [(0.34, 0.65), (0.39, 0.65), (0.45, 0.65)]
    cooked_dog_rgbs = ((170, 100, 20), (222, 115, 78))
    cooked_dog_image_path = "images/cooked_dog.png"


class Regions(Enum):
    customers_order = [
        (0, 0, 0.2, 0.2),
        (0.2, 0, 0.4, 0.2),
        (0.4, 0, 0.6, 0.2),
        (0.6, 0, 0.8, 0.2),
        (0.8, 0, 1, 0.2),
    ]
    hotdog_grill = (0.82, 0.53, 0.99, 0.78)
    pan1 = ()
    pan2 = ()
    money_counter = (0, 0.46, 1, 0.53)


class Locations(Enum):
    customers = [(0.11, 0.3), (0.31, 0.3), (0.51, 0.3), (0.71, 0.3), (0.91, 0.3)]
    ketchup = (0.02, 0.5)


class ImagePaths(Enum):
    image_path = "images"
    money = f"{image_path}/money.png"
    hotdog = f"{image_path}/hotdog.png"
    hotdog_ketchup = f"{image_path}/hotdog_ketchup.png"


class ColorFilters(Enum):
    money = ((200, 200, 200), (204, 204, 204))
    hotdog = ((189, 90, 40), (249, 214, 126))
    hotdog_ketchup = ((253, 66, 19), (260, 70, 20))
