from cook import Cook
from action import Action
from constants import *
from order import Order
from server import Server
from moneyCollector import MoneyCollector
import keyboard
import time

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
        print("Quitting!")
        running = False

    time.sleep(0.1)
    tick += 1
