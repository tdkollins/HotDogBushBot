from constants import DebugLevel, Regions, ImagePaths, ColorFilters
from action import Action
import cv2


class Order:
    def __init__(self, debug=DebugLevel.none):
        self.debug = debug
        self.orders = {
            "customer1": [],
            "customer2": [],
            "customer3": [],
            "customer4": [],
            "customer5": [],
        }
        self.customerRegions = Regions.customers_order.value
        self.action = Action(debug=self.debug)

    def getOrders(self):
        """
        Loop thru all customers and return a list of orders of each customer
        """
        self.orders = {
            "customer1": [],
            "customer2": [],
            "customer3": [],
            "customer4": [],
            "customer5": [],
        }
        self._locateHotdogs()
        self._locateSodasAndFries()
        self._locateBurgers()
        return self.orders

    def _locateHotdogs(self):
        """
        Function for determining the if there's a hotdog order and what type
        """
        hotdog = cv2.imread(ImagePaths.hotdog.value)
        ketchup = cv2.imread(ImagePaths.hotdog_ketchup.value)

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

            self.orders[f"customer{i+1}"].append(
                f"hotdog({'ketchup' if hasKetchup else '_'},"
                f"{'mustard' if hasMustard else '_'},"
                f"{'onion' if hasOnion else '_'})"
            )

    def _locateBurgers(self):
        """
        Function for determining the if there's a hotdog order and what type
        """
        burger = cv2.imread(ImagePaths.burger.value)
        burger_ketchup = cv2.imread(ImagePaths.burger_ketchup.value)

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
                burger_ketchup,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.burger_ketchup.value),
            ):
                hasKetchup = True

            self.orders[f"customer{i+1}"].append(
                f"burger({'ketchup' if hasKetchup else '_'},"
                f"{'mustard' if hasMustard else '_'},"
                f"{'onion' if hasOnion else '_'})"
            )

    def _locateSodasAndFries(self):
        """
        Function for finding soda orders
        """
        soda = cv2.imread(ImagePaths.soda.value)
        fries = cv2.imread(ImagePaths.fries.value)
        for i, c in enumerate(self.customerRegions):
            if self.action.locate(
                soda,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.soda.value),
            ):
                self.orders[f"customer{i+1}"].append("soda")
            if self.action.locate(
                fries,
                self.action.game_image,
                region=c,
                color_filter=(ColorFilters.fries.value),
            ):
                self.orders[f"customer{i+1}"].append("fries")
