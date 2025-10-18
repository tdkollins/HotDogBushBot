from action import Action
from constants import DebugLevel, ImagePaths, ColorFilters, Regions
import cv2


class MoneyCollector:
    def __init__(self, action: Action, debug=DebugLevel.none):
        self.debug = debug
        self.action = action

    def collectMoney(self):
        money_coordinate = self._findMoney()
        if money_coordinate:
            self.action.clickInGameCoordinates(money_coordinate)

    def collectAllMoney(self):
        if self.debug in (DebugLevel.normal, DebugLevel.verbose):
            print("Collecting all money")
        money_coordinate = self._findMoney()
        # TODO: Should break loop early if too many attempts to grab money
        while money_coordinate:
            if self.debug in (DebugLevel.normal, DebugLevel.verbose):
                print(f"Ooo! Collecting money at {money_coordinate}.")
            self.action.clickInGameCoordinates(money_coordinate)
            money_coordinate = self._findMoney()
        if self.debug in (DebugLevel.normal, DebugLevel.verbose):
            print("Collected all money!")

    def _findMoney(self):
        return self.action.locate(
            cv2.imread(ImagePaths.money.value),
            self.action.takeGameScreenshot(),
            region=Regions.money_counter.value,
            color_filter=(ColorFilters.money.value),
            return_source_coordinate=True,
        )
