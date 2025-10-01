from constants import DebugLevel, Regions, FoodImagePaths, FoodColorFilters
from action import Action
import cv2


class Orders:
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
        self._locateHotdogs()
        return self.orders

    def _locateHotdogs(self):
        hotdog = cv2.imread(FoodImagePaths.hotdog.value)
        ketchup = cv2.imread(FoodImagePaths.hotdog_ketchup.value)

        for i, c in enumerate(self.customerRegions):
            hasKetchup, hasMustard, hasOnion = False, False, False
            if not self.action.locate(
                hotdog,
                self.action.game_image,
                region=c,
                color_filter=(FoodColorFilters.hotdog.value),
            ):
                continue

            # Check for ketchup
            if self.action.locate(
                ketchup,
                self.action.game_image,
                region=c,
                color_filter=(FoodColorFilters.hotdog_ketchup.value),
            ):
                hasKetchup = True

            self.orders[f"customer{i+1}"].append(
                f"hotdog({'ketchup' if hasKetchup else '_'},"
                f"{'mustard' if hasMustard else '_'},"
                f"{'onion' if hasOnion else '_'})"
            )
