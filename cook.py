from action import Action
from constants import *
from logger import Logger
import cv2


class Cook:
    def __init__(self, action: Action, debug=DebugLevel.normal):
        self.log = Logger("Cook", debug)
        self.debug = debug
        self.action = action

        self.hotdog_bun_prep = [None, None, None]

    def findCookedDog(self):
        """
        If a cooked dog is found return the coordinates to it otherwise None
        """
        cooked_dog_coordinate = self.action.locate(
            cv2.imread(ImagePaths.cooked_dog_image_path.value),
            self.action.takeGameScreenshot(),
            region=Regions.hotdog_grill.value,
            threshold=0.2,
            color_filter=(HotDog.cooked_dog_rgbs.value),
            return_source_coordinate=True,
        )
        if cooked_dog_coordinate:
            self._placeCookedDogInBun(cooked_dog_coordinate)
        return None

    def placeHotdog(self, n=3):
        """
        Place hotdog n times (default 3)
        """
        for _ in range(n):
            self.action.clickInGameRelative(HotDog.raw_dog_location.value)
            print("Placed dog!")

    def placeHotdogBuns(self, n=3):
        """
        Place hotdog bun n times (default 3)
        """
        for _ in range(n):
            empty_spot = next(
                (i for i, b in enumerate(self.hotdog_bun_prep) if b == None), -1
            )
            if empty_spot >= 0:
                self.action.clickInGameRelative(HotDog.bun_location.value)
                self.hotdog_bun_prep[empty_spot] = {}
                if self.debug in (DebugLevel.normal, DebugLevel.verbose):
                    print(self.hotdog_bun_prep)
                    print("Placed bun!")
            else:
                return False
        return True

    def _placeCookedDogInBun(self, cooked_dog_coordinate):
        self.action.clickInGameCoordinates(cooked_dog_coordinate)
        empty_bun = next((i for i, b in enumerate(self.hotdog_bun_prep) if b == {}), -1)
        if empty_bun >= 0:
            self.action.clickInGameRelative(HotDog.bun_prep_locations.value[empty_bun])
            self.hotdog_bun_prep[empty_bun] = {
                Constants.hotdog.value: {
                    Toppings.ketchup.value: False,
                    Toppings.mustard.value: False,
                    Toppings.onion.value: False,
                }
            }
            if self.debug in (DebugLevel.normal, DebugLevel.verbose):
                print(self.hotdog_bun_prep)

    def fryFries(self):
        self.action.clickInGameRelative(Locations.potato.value)
        self.log.print("Frying fries")

    def getHotdogPrepTable(self):
        print("Hotdog prep table:", self.hotdog_bun_prep)
        return self.hotdog_bun_prep

    def removeHotdogFromPrepTable(self, hotdog_index):
        self.hotdog_bun_prep[hotdog_index] = None
