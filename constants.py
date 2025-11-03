from enum import Enum

# My general question for this file is whether or not most of these need to be in its own dedicated constants file.
# E.g. A lot of the below seems like buisness logic that should be self contained to its own relevant class, unless its truly used in multiple locations.
# In an actual well maintained project, this file would likely be a nightmare to maintain.
# Its too general and would be touched by many teams working on different things, and is an introduction to a huge upstream dependency chain for no good reason.
# Additionally, if this file ever broke, it would effect many parts of the codebase which all import from this file.

# enums are generally capitalized in their naming:
# e.g. class DebugLevel(Enum):
#        VERBOSE = "verbose"
#        NORMAL = "normal"
#        NONE = "none"

class BotConstants(Enum):
    game_window_title = "Adobe Flash Player 32"


class DebugLevel(Enum):
    verbose = "verbose"
    normal = "normal"
    none = "none"


# constants doesn't seem to describe this class very well.
class Constants(Enum):
    max_tick = 60
    hotdog = "hotdog"
    burger = "burger"
    ketchup = "ketchup"
    mustard = "mustard"
    onion = "onion"
    soda = "soda"
    cola = "cola"
    fries = "fries"


class Toppings(Enum):
    ketchup = "ketchup"
    mustard = "mustard"
    onion = "onion"


class HotDog(Enum):
    raw_dog_location = (0.9, 0.85)
    bun_location = (0.35, 0.85)
    bun_prep_locations = [(0.34, 0.65), (0.39, 0.65), (0.45, 0.65)]
    cooked_dog_rgbs = ((170, 100, 20), (222, 115, 78))


class Burger(Enum):
    raw_patty_location = (0.75, 0.85)
    bun_location = (0.5, 0.85)
    bun_prep_locations = [(0.58, 0.54), (0.55, 0.62), (0.53, 0.72)]
    cooked_patty_rgbs = ((150, 100, 50), (182, 120, 80))


class Onion(Enum):
    raw_onion_location = (0.62, 0.85)
    pan_top_location = (0.67, 0.58)
    pan_bottom_location = (0.63, 0.71)
    cooked_onion_rgbs = ((255, 238, 251), (255, 240, 255))


class Regions(Enum):
    customers_order = [
        (0, 0, 0.2, 0.2),
        (0.2, 0, 0.4, 0.2),
        (0.4, 0, 0.6, 0.2),
        (0.6, 0, 0.8, 0.2),
        (0.8, 0, 1, 0.2),
    ]
    hotdog_grill = (0.82, 0.53, 0.99, 0.78)
    patty_grill = (0.7, 0.5, 0.88, 0.8)
    onion_pans = (0.57, 0.52, 0.73, 0.77)
    money_counter = (0, 0.46, 1, 0.53)
    fries = (0.1, 0.65, 0.27, 0.8)


class Locations(Enum):
    customers = [(0.11, 0.3), (0.31, 0.3), (0.51, 0.3), (0.71, 0.3), (0.91, 0.3)]
    ketchup = (0.02, 0.5)
    mustard = (0.06, 0.5)
    soda = (0.08, 0.85)
    cola = (0.03, 0.85)
    potato = (0.15, 0.85)
    trash = (0.05, 0.75)


class ImagePaths(Enum):
    image_path = "images"
    money = f"{image_path}/money.png"
    hotdog = f"{image_path}/hotdog.png"
    hotdog_ketchup = f"{image_path}/hotdog_ketchup.png"
    hotdog_mustard = f"{image_path}/hotdog_mustard.png"
    hotdog_onion = f"{image_path}/hotdog_onion.png"
    soda = f"{image_path}/soda.png"
    cola = f"{image_path}/cola.png"
    burger = f"{image_path}/burger.png"
    burger_ketchup = f"{image_path}/burger_ketchup.png"
    burger_mustard = f"{image_path}/burger_mustard.png"
    burger_onion = f"{image_path}/burger_onion.png"
    fries = f"{image_path}/fries.png"
    cooked_patty_image_path = f"{image_path}/cooked_patty.png"
    cooked_dog_image_path = f"{image_path}/cooked_dog.png"
    cooked_onion = f"{image_path}/cooked_onion.png"


class ColorFilters(Enum):
    money = ((200, 200, 200), (204, 204, 204))
    hotdog = ((189, 90, 40), (249, 214, 126))
    hotdog_ketchup = ((253, 66, 19), (260, 70, 20))
    hotdog_mustard = ((220, 180, 0), (260, 230, 60))
    hotdog_onion = ((214, 189, 207), (233, 218, 227))
    burger = ((170, 70, 0), (255, 200, 100))
    burger_ketchup = ((253, 66, 19), (260, 70, 20))
    burger_mustard = ((220, 180, 0), (260, 230, 60))
    burger_onion = ((255, 231, 249), (255, 235, 255))
    soda = ((208, 255, 14), (248, 255, 187))
    cola = ((75, 11, 0), (153, 51, 0))
    fries = ((125, 21, 6), (232, 39, 13))
