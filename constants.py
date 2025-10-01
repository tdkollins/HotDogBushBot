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
    cooked_dog_rgbs = ((216, 116, 81), (240, 140, 100))
    cooked_dog_image_path = "images/cooked_dog.png"


class Regions(Enum):
    customer1 = (0, 0, 0.2, 0.2)
    customer2 = (0.2, 0, 0.4, 0.2)
    customer3 = (0.4, 0, 0.6, 0.2)
    customer4 = (0.6, 0, 0.8, 0.2)
    customer5 = (0.8, 0, 1, 0.2)
    customers = [
        customer1,
        customer2,
        customer3,
        customer4,
        customer5,
    ]
    grill = (0.75, 0.55, 0.9, 0.78)
    pan1 = ()
    pan2 = ()


class FoodImagePaths(Enum):
    image_path = "images"
    hotdog = f"{image_path}/hotdog.png"
    hotdog_ketchup = f"{image_path}/hotdog_ketchup.png"


class FoodColorFilters(Enum):
    hotdog = ((189, 90, 40), (249, 214, 126))
    hotdog_ketchup = ((253, 66, 19), (260, 70, 20))
