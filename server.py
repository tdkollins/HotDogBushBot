from constants import *
from collections import deque
from action import Action
from order import Order
from cook import Cook
from logger import Logger


class Server:
    # Nit: Server is a confusing name for a class due to its association with computing servers. Recommend something like "OrderProcessor" instead.
    def __init__(self, action: Action, order: Order, cook: Cook, debug=DebugLevel.none):
        self.log = Logger("Server", debug)

        self.action = action
        self.order = order
        self.cook = cook

        self.serving_queue = deque()
        self.current_orders = {0: {}, 1: {}, 2: {}, 3: {}, 4: {}}

    def updateServingQueue(self, new_orders):
        """
        Takes new orders and updates server's serving queue
        """
        for o in self.current_orders:
            if not self.current_orders[o] and new_orders[o]:
                self.current_orders[o] = new_orders[o]
                self.serving_queue.append({o: new_orders[o]})

        self.log.print("== Server's current orders: ==")
        for o in self.current_orders:
            self.log.print(f"customer #{o+1}: {self.current_orders[o]}")
        self.log.print("============ END ============\n")

    def attemptToFillOrder(self):
        if len(self.serving_queue) == 0:
            self.log.print("Nothing in serving queue!")
            return

        self.log.verbose(f"Current serving queue: {self.serving_queue}")
        currently_serving = self.serving_queue[0]
        if len(currently_serving) != 1:
            raise ValueError(
                f"Unexpected error. Currently serving should have ONLY one key \n currently_serving: {currently_serving}"
            )
        customer_num = list(currently_serving.keys())[0]

        self.log.print(f"Currently serving customer #{customer_num + 1}")
        self.log.verbose(f"Current ticket: {currently_serving}")

        removal = []
        for food_item, details in currently_serving[customer_num].items():
            if food_item == Constants.hotdog.value:
                self.log.verbose("Found hotdog attempting to serve hotdog.")
                if self._attemptToServeHotdog(customer_num, details):
                    removal.append((customer_num, Constants.hotdog.value))
            if food_item == Constants.burger.value:
                self.log.verbose("Found burger attempting to serve burger.")
                if self._attemptToServeBurger(customer_num, details):
                    removal.append((customer_num, Constants.burger.value))
            if food_item == Constants.soda.value:
                self.log.verbose("Found soda attempting to serve soda.")
                self._serveSoda(customer_num)
                removal.append((customer_num, Constants.soda.value))
            if food_item == Constants.cola.value:
                self.log.verbose("Found cola attempting to serve cola.")
                self._serveCola(customer_num)
                removal.append((customer_num, Constants.cola.value))
            if food_item == Constants.fries.value:
                if self._attemptToServeFries(customer_num):
                    self.log.verbose("Found fries attempting to serve fries")
                    removal.append((customer_num, Constants.fries.value))

        for r in removal:
            self._removeFoodItemFromQueue(r[0], r[1])

    def _attemptToServeHotdog(self, customer_num, toppings):
        # Check for avaiable plain hotdog
        hotdog_index = next(
            (
                i
                for i, b in enumerate(self.cook.getHotdogPrepTable())
                if b
                == {
                    Constants.hotdog.value: {
                        Toppings.ketchup.value: False,
                        Toppings.mustard.value: False,
                        Toppings.onion.value: toppings[Toppings.onion.value],
                    }
                }
            ),
            -1,
        )

        # If found apply toppings and serve
        if hotdog_index >= 0:
            # Ketchup topper
            if toppings[Toppings.ketchup.value]:
                self.action.clickInGameRelative(Locations.ketchup.value)
                self.action.clickInGameRelative(
                    HotDog.bun_prep_locations.value[hotdog_index]
                )

            # Mustard topper
            if toppings[Toppings.mustard.value]:
                self.action.clickInGameRelative(Locations.mustard.value)
                self.action.clickInGameRelative(
                    HotDog.bun_prep_locations.value[hotdog_index]
                )

            # Serve
            self.action.clickInGameRelative(
                HotDog.bun_prep_locations.value[hotdog_index]
            )
            self.action.clickInGameRelative(Locations.customers.value[customer_num])

            # Remove hotdog from prep table
            self.cook.removeHotdogFromPrepTable(hotdog_index)
            self.log.verbose(
                f"Removing from hotdog prep table: {self.cook.getHotdogPrepTable()}"
            )

            # Cook new hotdog
            if self.cook.placeHotdogBuns(1):
                self.cook.placeHotdog(1)
        else:
            self.log.verbose("Failed to serve hotdog.")
            return False
        self.log.verbose("Succesfully served hotdog.")
        return True

    def _attemptToServeBurger(self, customer_num, toppings):
        # Check for avaiable plain burger
        burger_index = next(
            (
                i
                for i, b in enumerate(self.cook.getBurgerPrepTable())
                if b
                == {
                    Constants.burger.value: {
                        Toppings.ketchup.value: False,
                        Toppings.mustard.value: False,
                        Toppings.onion.value: toppings[Toppings.onion.value],
                    }
                }
            ),
            -1,
        )

        # If found apply toppings and serve
        if burger_index >= 0:
            # Ketchup topper
            if toppings[Toppings.ketchup.value]:
                self.action.clickInGameRelative(Locations.ketchup.value)
                self.action.clickInGameRelative(
                    Burger.bun_prep_locations.value[burger_index]
                )

            # Mustard topper
            if toppings[Toppings.mustard.value]:
                self.action.clickInGameRelative(Locations.mustard.value)
                self.action.clickInGameRelative(
                    Burger.bun_prep_locations.value[burger_index]
                )

            # Serve
            self.action.clickInGameRelative(
                Burger.bun_prep_locations.value[burger_index]
            )
            self.action.clickInGameRelative(Locations.customers.value[customer_num])

            # Remove burger from prep table
            self.cook.removeBurgerFromPrepTable(burger_index)
            self.log.verbose(
                f"Removing from hotdog prep table: {self.cook.getBurgerPrepTable()}"
            )

            # Cook new burger
            if self.cook.placeBurgerBuns(1):
                self.cook.placePatty(1)
        else:
            self.log.verbose("Failed to serve burger.")
            return False
        self.log.verbose("Succesfully served burger.")
        return True

    def _serveSoda(self, customer_num):
        self.action.clickInGameRelative(Locations.soda.value)
        self.action.clickInGameRelative(Locations.customers.value[customer_num])

    def _serveCola(self, customer_num):
        self.action.clickInGameRelative(Locations.cola.value)
        self.action.clickInGameRelative(Locations.customers.value[customer_num])

    def _attemptToServeFries(self, customer_num) -> bool:
        found = self.action.locate(
            ImagePaths.fries.value,
            self.action.takeGameScreenshot(),
            region=Regions.fries.value,
            color_filter=(ColorFilters.fries.value),
        )
        if found:
            self.action.clickInGameCoordinates(found)
            self.action.clickInGameRelative(Locations.customers.value[customer_num])
            return True
        else:
            return False

    def _removeFoodItemFromQueue(self, cus_num, food_item, queue_index=0):
        self.log.verbose(f"Serving queue: {self.serving_queue}")
        self.log.print(f"Removing {food_item} from customer #{cus_num+1} ticket")
        del self.serving_queue[queue_index][cus_num][food_item]
        if self.serving_queue[queue_index][cus_num] == {}:
            self.serving_queue.popleft()
            self.current_orders[cus_num].clear()
            self.log.print(f"Customer ticket fully fulfilled removing customer.")
        self.log.verbose(f"Serving queue: {self.serving_queue}")

    def getCurrentOrders(self):
        return self.current_orders

    def getServingQueue(self):
        return self.serving_queue
