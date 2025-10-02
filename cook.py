from action import Action
from constants import Regions, HotDog, DebugLevel, ImagePaths
import cv2


class Cook:
    def __init__(self, debug=DebugLevel.normal):
        self.debug = debug
        self.action = Action(debug=self.debug)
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

    def placeHotdogBuns(self):
        """
        Place hotdog bun n times (default 3)
        """
        for _ in range(3):
            empty_spot = next(
                (i for i, b in enumerate(self.hotdog_bun_prep) if b == None), -1
            )
            if empty_spot >= 0:
                self.action.clickInGameRelative(HotDog.bun_location.value)
                self.hotdog_bun_prep[empty_spot] = ""
                if self.debug in (DebugLevel.normal, DebugLevel.verbose):
                    print(self.hotdog_bun_prep)
                    print("Placed bun!")

    def _placeCookedDogInBun(self, cooked_dog_coordinate):
        self.action.clickInGameCoordinates(cooked_dog_coordinate)
        empty_bun = next((i for i, b in enumerate(self.hotdog_bun_prep) if b == ""), -1)
        if empty_bun >= 0:
            self.action.clickInGameRelative(HotDog.bun_prep_locations.value[empty_bun])
            self.hotdog_bun_prep[empty_bun] = "hotdog(_,_,_)"
            if self.debug in (DebugLevel.normal, DebugLevel.verbose):
                print(self.hotdog_bun_prep)
