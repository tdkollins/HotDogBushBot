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
        self.onion_cooking = [False, False]
        self.hotdogNeedsOnion = True
        self.burgerNeedsOnion = True

    def findCookedDog(self):
        """
        If a cooked dog is found place it into a empty bun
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

    def findCookedPatty(self):
        """
        If a cooked patty is found place it into a empty bun
        """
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

    def findCookedOnion(self):
        cooked_onion_coordinate = self.action.locate(
            ImagePaths.cooked_onion.value,
            self.action.takeGameScreenshot(),
            region=(Regions.onion_pans.value),
            color_filter=(Onion.cooked_onion_rgbs.value),
            return_source_coordinate=True,
        )
        if not cooked_onion_coordinate:
            return

        # Look for first plain hotdog
        hotdog_index = next(
            (
                i
                for i, b in enumerate(self.hotdog_bun_prep)
                if b
                == {
                    Constants.hotdog.value: {
                        Toppings.ketchup.value: False,
                        Toppings.mustard.value: False,
                        Toppings.onion.value: False,
                    }
                }
            ),
            -1,
        )

        # Look for first plain burger
        burger_index = next(
            (
                i
                for i, b in enumerate(self.burger_bun_prep)
                if b
                == {
                    Constants.burger.value: {
                        Toppings.ketchup.value: False,
                        Toppings.mustard.value: False,
                        Toppings.onion.value: False,
                    }
                }
            ),
            -1,
        )

        self.action.clickInGameCoordinates(cooked_onion_coordinate)

        if hotdog_index != -1 and self.hotdogNeedsOnion:
            self.action.clickInGameRelative(
                HotDog.bun_prep_locations.value[hotdog_index]
            )
            self.hotdog_bun_prep[hotdog_index] = {
                Constants.hotdog.value: {
                    Toppings.ketchup.value: False,
                    Toppings.mustard.value: False,
                    Toppings.onion.value: True,
                }
            }
            self.hotdogNeedsOnion = False
        elif burger_index != -1 and self.burgerNeedsOnion:
            self.action.clickInGameRelative(
                Burger.bun_prep_locations.value[burger_index]
            )
            self.burger_bun_prep[burger_index] = {
                Constants.burger.value: {
                    Toppings.ketchup.value: False,
                    Toppings.mustard.value: False,
                    Toppings.onion.value: True,
                }
            }
            self.burgerNeedsOnion = False
        else:
            # This shouldnt happen but if it does trash the onion
            self.action.clickInGameRelative(Locations.trash.value)

        # Removed from pan so no longer cooking
        for e, i in enumerate(self.onion_cooking):
            if e:
                self.onion_cooking[i] = False

    def handleOnionCooking(self):
        """
        The strategy here is to always keep one hotdog bun that HAS a dog
        and burger bun that HAS a patty with onions at all times.
        Only cook onion when that one gets served.
        """
        needs = True
        for hotdog in self.hotdog_bun_prep:
            self.log.verbose(f"Checking if hotdog has onion: {hotdog}")
            if hotdog and hotdog[Constants.hotdog.value][Toppings.onion.value]:
                needs = False
                self.log.print("Hotdog doesnt need onions")
                break
        if needs:
            self.hotdogNeedsOnion = True

        needs = True
        for burger in self.burger_bun_prep:
            self.log.verbose(f"Checking if burger has onion: {burger}")
            if burger and burger[Constants.burger.value][Toppings.onion.value]:
                needs = False
                self.log.print("Burger doesnt need onions")
                break
        if needs:
            self.burgerNeedsOnion = True

        self.log.verbose(f"Hotdog onion needs: {self.hotdogNeedsOnion}")
        self.log.verbose(f"Burger onion needs: {self.burgerNeedsOnion}")

        if self.hotdogNeedsOnion and not all(self.onion_cooking):
            self.log.print("Hotdog needs onions! Cooking")
            self.action.clickInGameRelative(Onion.raw_onion_location.value)
            for e, i in enumerate(self.onion_cooking):
                if not e:
                    self.onion_cooking[i] = True

        if self.burgerNeedsOnion and not all(self.onion_cooking):
            self.log.print("Burger needs onions! Cooking")
            self.action.clickInGameRelative(Onion.raw_onion_location.value)
            for e, i in enumerate(self.onion_cooking):
                if not e:
                    self.onion_cooking[i] = True

        self.log.verbose(f"Onion pan state: {self.onion_cooking}")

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
