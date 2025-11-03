# Its best practice to include module docstrings at the top of the file.
from cook import Cook
from action import Action
# * imports are generally bad practice. We want to import only the things neccessary, and nothing else.
# even if you're importing everything currently in the module, extending the module further will automatically and possibly unintentionally
# now import something extra into this module, because of the * import.
from constants import *
from order import Order
from server import Server
from moneyCollector import MoneyCollector
import keyboard
import time

# Generally, we want to avoid global variables.
# In this case, all of the below variables could be local in a main function.
# If something is global, it should have good justification why.
tick = 0
running = True
action = Action(debug=DebugLevel.none)
order = Order(action, debug=DebugLevel.none)
cook = Cook(action, debug=DebugLevel.verbose)
server = Server(action, order, cook, debug=DebugLevel.none)
money = MoneyCollector(action, debug=DebugLevel.none)

cook.placeHotdog(3)
cook.placeHotdogBuns(3)
cook.placePatty(3)
cook.placeBurgerBuns(3)
cook.fryFries()

while running:
    if tick > Constants.max_tick.value:
        tick = 0

    if tick % 2 == 0:
        action.takeGameScreenshot()
        cook.findCookedDog()
        cook.findCookedPatty()
        cook.findCookedOnion()

    if tick % 5 == 0:
        orders = order.getOrders()
        server.updateServingQueue(orders)
        server.attemptToFillOrder()
        cook.handleOnionCooking()

    if tick % 10 == 0:
        money.collectAllMoney()

    if tick % 30 == 0:
        cook.fryFries()

    if keyboard.is_pressed("q"):
        # There's a few more standardized ways to process a keyboard interrupt.
        # The drawbacks here is that it might not register if we press q but its not still pushed down by the time we reach this part of the cycle.
        # I recommend looking at event driven callbacks, the keyboard library seems to have it built in.
        print("Quitting!")
        # We can avoid the use of a state flag here by breaking out of the loop.
        # IMO you should avoid using state flags as much as posisble, they make things messy and are error prone.
        running = False

    time.sleep(0.1)
    tick += 1

# Python code entrypoints should have if __name__ == "__main__":
# See https://old.reddit.com/r/learnpython/comments/h058kk/what_is_the_benefit_of_using_main_and_if_name/
