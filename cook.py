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
        self.burger_bun_prep = [None, None, None]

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

    def findCookedPatty(self):
        cooked_patty_coordinate = self.action.locate(
            cv2.imread(ImagePaths.cooked_patty_image_path.value),
            self.action.takeGameScreenshot(),
            region=Regions.patty_grill.value,
            threshold=0.2,
            color_filter=(Burger.cooked_patty_rgbs.value),
            return_source_coordinate=True,
        )
        if cooked_patty_coordinate:
            self._placeCookedPattyInBun(cooked_patty_coordinate)
        return None

    def placeHotdog(self, n):
        """
        Place hotdog n times
        """
        for _ in range(n):
            self.action.clickInGameRelative(HotDog.raw_dog_location.value)
            self.log.print("Placed dog!")

    def placeHotdogBuns(self, n):
        """
        Place hotdog bun n times
        """
        for _ in range(n):
            empty_spot = next(
                (i for i, b in enumerate(self.hotdog_bun_prep) if b == None), -1
            )
            if empty_spot >= 0:
                self.action.clickInGameRelative(HotDog.bun_location.value)
                self.hotdog_bun_prep[empty_spot] = {}
                self.log.print("Placed hotdog bun!")
            else:
                return False
        return True

    def placePatty(self, n):
        for _ in range(n):
            self.action.clickInGameRelative(Burger.raw_patty_location.value)
            self.log.print("Placed patty!")

    def placeBurgerBuns(self, n):
        for _ in range(n):
            empty_spot = next(
                (i for i, b in enumerate(self.burger_bun_prep) if b == None), -1
            )
            if empty_spot >= 0:
                self.action.clickInGameRelative(Burger.bun_location.value)
                self.burger_bun_prep[empty_spot] = {}
                self.log.print("Placed burger bun!")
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
        self.log.print(self.hotdog_bun_prep)

    def _placeCookedPattyInBun(self, cooked_patty_coordinate):
        self.action.clickInGameCoordinates(cooked_patty_coordinate)
        empty_bun = next((i for i, b in enumerate(self.burger_bun_prep) if b == {}), -1)
        if empty_bun >= 0:
            self.action.clickInGameRelative(Burger.bun_prep_locations.value[empty_bun])
            self.burger_bun_prep[empty_bun] = {
                Constants.burger.value: {
                    Toppings.ketchup.value: False,
                    Toppings.mustard.value: False,
                    Toppings.onion.value: False,
                }
            }
        self.log.print(self.burger_bun_prep)

    def fryFries(self):
        self.action.clickInGameRelative(Locations.potato.value)
        self.log.print("Frying fries")

    def getHotdogPrepTable(self):
        self.log.print(f"Hotdog prep table: {self.hotdog_bun_prep}")
        return self.hotdog_bun_prep

    def getBurgerPrepTable(self):
        self.log.print(f"Burger prep table: {self.burger_bun_prep}")
        return self.burger_bun_prep

    def removeBurgerFromPrepTable(self, burger_index):
        self.burger_bun_prep[burger_index] = None

    def removeHotdogFromPrepTable(self, hotdog_index):
        self.hotdog_bun_prep[hotdog_index] = None
