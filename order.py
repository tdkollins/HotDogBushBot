from constants import DebugLevel, Regions, ImagePaths, ColorFilters, Constants, Toppings
from action import Action
import cv2


class Order:
    def __init__(self, action: Action, debug=DebugLevel.none):
        self.debug = debug
        self.orders = {}
        self.customerRegions = Regions.customers_order.value
        self.action = action

    def getOrders(self):
        """
        Loop thru all customers and return a dict of orders for each customer
        """
        self.orders = {
            0: {},
            1: {},
            2: {},
            3: {},
            4: {},
        }
        self.action.takeGameScreenshot()
        self._locateHotdogs()
        self._locateFriesAndDrinks()
        self._locateBurgers()
        if self.debug in (DebugLevel.normal, DebugLevel.verbose):
            print("== Getting Orders: ==")
            for o in self.orders:
                print(f"customer #{o+1}'s order", self.orders[o])
            print("======= END ========")
        return self.orders

    def _locateHotdogs(self):
        """
        Function for determining the if there's a hotdog order and what type
        """
        hotdog = cv2.imread(ImagePaths.hotdog.value)
        ketchup = cv2.imread(ImagePaths.hotdog_ketchup.value)
        mustard = cv2.imread(ImagePaths.hotdog_mustard.value)
        onion = cv2.imread(ImagePaths.hotdog_onion.value)

        for i, c in enumerate(self.customerRegions):
            hasKetchup, hasMustard, hasOnion = False, False, False
            if not self.action.locate(
                hotdog,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.hotdog.value),
            ):
                continue

            # Check for ketchup
            if self.action.locate(
                ketchup,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.hotdog_ketchup.value),
            ):
                hasKetchup = True

            # Check for mustard
            if self.action.locate(
                mustard,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.hotdog_mustard.value),
            ):
                hasMustard = True

            # Check for onion
            if self.action.locate(
                onion,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.hotdog_onion.value),
            ):
                hasOnion = True

            self.orders[i][Constants.hotdog.value] = {
                Toppings.ketchup.value: hasKetchup,
                Toppings.mustard.value: hasMustard,
                Toppings.onion.value: hasOnion,
            }

    def _locateBurgers(self):
        """
        Function for determining the if there's a hotdog order and what type
        """
        burger = cv2.imread(ImagePaths.burger.value)
        ketchup = cv2.imread(ImagePaths.burger_ketchup.value)
        mustard = cv2.imread(ImagePaths.burger_mustard.value)
        onion = cv2.imread(ImagePaths.burger_onion.value)

        for i, c in enumerate(self.customerRegions):
            hasKetchup, hasMustard, hasOnion = False, False, False
            if not self.action.locate(
                burger,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.burger.value),
            ):
                continue
            # Check for ketchup
            if self.action.locate(
                ketchup,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.burger_ketchup.value),
            ):
                hasKetchup = True

            # Check for mustard
            if self.action.locate(
                mustard,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.hotdog_mustard.value),
            ):
                hasMustard = True

            # Check for onion
            if self.action.locate(
                onion,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.burger_onion.value),
            ):
                hasOnion = True

            self.orders[i][Constants.burger.value] = {
                Toppings.ketchup.value: hasKetchup,
                Toppings.mustard.value: hasMustard,
                Toppings.onion.value: hasOnion,
            }

    def _locateFriesAndDrinks(self):
        """
        Function for finding fries and drinks orders
        """
        soda = cv2.imread(ImagePaths.soda.value)
        cola = cv2.imread(ImagePaths.cola.value)
        fries = cv2.imread(ImagePaths.fries.value)

        for i, c in enumerate(self.customerRegions):
            if self.action.locate(
                soda,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.soda.value),
            ):
                self.orders[i][Constants.soda.value] = True
            if self.action.locate(
                cola,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.cola.value),
            ):
                self.orders[i][Constants.cola.value] = True
            if self.action.locate(
                fries,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.fries.value),
            ):
                self.orders[i][Constants.fries.value] = True
