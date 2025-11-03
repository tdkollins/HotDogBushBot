from constants import BotConstants, DebugLevel
from logger import Logger
import cv2
import numpy as np
import mss
import pygetwindow as gw
import ctypes
import win32gui
import time

# Nit: Industry standard import ordering is:
# 1. Standard library imports
# 2. Third party imports
# 3. Local application/library imports
# e.g.

# import numpy as np
# import cv2
# import mss
# import pygetwindow as gw
# import ctypes
# import win32gui

# from constants import BotConstants, DebugLevel
# from logger import Logger


class Action:
    # Classes should have docstrings explaining what they do.
    def __init__(
        self,
        window_title=BotConstants.game_window_title.value,
        ratio=0.7,
        debug=DebugLevel.none,
    ):
        # recommend avoiding any logic in the constructor other than assignment and initialization.
        # Any additional calculations can be tossed to a setup function.
        # e.g. self.left, self.top, self.width, self.height = self._get_dimensions()

        # Generally, it should be really easy to look at an init function and understand what variables its storing.

        # Not 100% sure on this, but python class instances dont generally store their own logger.
        # Recommend googling some logging examples and best practices and following them.
        self.log = Logger("Action", debug)
        self.debug = debug
        self.ratio = ratio
        self.window_title = window_title

        windows = gw.getWindowsWithTitle(window_title)
        if not windows:
            raise ValueError(f"No window found with title {window_title}")
        window = windows[0]
        hwnd = window._hWnd
        self.window = window
        window.activate()
        max_retries = 10
        retries = 0
        while True:
            fg_hwnd = win32gui.GetForegroundWindow()
            if not fg_hwnd == hwnd and retries < max_retries:
                print("retrying")
                retries += 1
                time.sleep(0.1)
            else:
                break
            if retries == max_retries:
                raise ValueError(f"Can't get game window into focus")

        # Get the window area (excluding title bar and borders)
        left, top, right, bottom = win32gui.GetClientRect(hwnd)
        left, top = win32gui.ClientToScreen(hwnd, (left, top))
        right, bottom = win32gui.ClientToScreen(hwnd, (right, bottom))

        self.x, self.y = left, top
        self.width, self.height = right - left, bottom - top

        # Set game offsets
        self.screenshot = self.takeScreenshot()
        self.game_image, coordinates = self._getCroppedGame(self.screenshot)
        self.game_x = self.x + coordinates[0]
        self.game_y = self.y + coordinates[1]
        self.game_width = coordinates[2] - coordinates[0]
        self.game_height = coordinates[3] - coordinates[1]

        # This is a non-standard way of logging. Generally, we should use log.<level>(<message>).
        # Logging will only print up until the log level that its configured to.
        # This lets you do things such as log.debug(<message>), where the message is only printed if you configure your logger to debug mode when its initialized.
        # Again recommned looking up some logging examples and best practices for python.
        self.log.print(
            f"Client area position: ({self.x}, {self.y}), size: ({self.width}, {self.height})"
        )
        if self.debug == DebugLevel.verbose:
            self._showImage(self.screenshot, "screenshot")
            self._showImage(self.game_image, "game_image")

    def clickInGameCoordinates(self, coordinates, click=True):
        x, y = coordinates
        ox, oy = x + self.game_x, y + self.game_y
        if self.debug == DebugLevel.verbose:
            # Logging is almost always preferred to print statements for production code.
            print(f"Moving to absolute coordinates: {ox, oy}")
            print(f"Moving to game coordinates: {x, y}")
        ctypes.windll.user32.SetCursorPos(ox, oy)
        time.sleep(0.05)
        if click:
            ctypes.windll.user32.mouse_event(0x0002, 0, 0, 0, 0)
            ctypes.windll.user32.mouse_event(0x0004, 0, 0, 0, 0)
            # example of above. A more standard way of doing this would just be doing self.log.debug(<message>),
            # and the log level is configured at logger initialization time.
            if self.debug in (DebugLevel.normal, DebugLevel.verbose):
                print(
                    f"Clicked. Game coordinates: {x, y}. Absolute coordinates: {ox, oy}"
                )

    def clickInGameRelative(self, relative, click=True):
        x, y = relative
        if 0 >= x > 1 or 0 >= y > 1:
            raise ValueError(f"Relative coordinates should be between 0 to 1")
        rx = self.game_x + int(x * self.game_width)
        ry = self.game_y + int(y * self.game_height)
        if self.debug == DebugLevel.verbose:
            print(f"Moving to absolute coordinates: {rx, ry}")
            print(f"Moving to relative location: {x, y}")
        ctypes.windll.user32.SetCursorPos(rx, ry)
        time.sleep(0.05)
        if click:
            ctypes.windll.user32.mouse_event(0x0002, 0, 0, 0, 0)
            ctypes.windll.user32.mouse_event(0x0004, 0, 0, 0, 0)
            self.log.print(
                f"Clicked. Game coordinates: {x, y}. Absolute coordinates: {rx, ry}"
            )
            if self.debug == DebugLevel.verbose:
                cv2.circle(
                    self.game_image,
                    (int(x * self.game_width), int(y * self.game_height)),
                    radius=5,
                    color=(0, 255, 0),
                    thickness=-1,
                )
                self._showImage(self.game_image)

    def takeScreenshot(self):
        x, y, w, h = self.x, self.y, self.width, self.height

        bbox = {"top": y, "left": x, "width": w, "height": h}

        with mss.mss() as sct:
            sct_img = sct.grab(bbox)
            img = np.array(sct_img)
            img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

        return img

    def locate(
        self,
        template_image,
        source_image,
        threshold=0.5,
        region=None,
        color_filter=None,
        return_source_coordinate=True,
    ):
        """
        Returns the coordinate of the first found match of either the source image or the region.

        Args:
            - template_image (np.ndarray) - BGR/BGRA Image.
            - source_image (np.ndarray) - BGR/BGRA Image.
            - threshold (int) - Matching threshold.
            - region (bbox) - Bounding box given as ratios of source image (x0, y0, x1, y1). 0 <= x0, y0, x1, y1 <= 1.
            - color_filter (tuple[tuple[int, int, int], tuple[int, int, int]]) - RGB values (0-255) (lower_RGB, upper_RGB).
            - return_source_coordinate (bool) - Returns the coordinate of the match relative to the source image.

        Returns:
            - coordinate (tuple[x, y]) - coordinate of the first found match relative to either the source image or the region (x, y).
        """

        # Get region of image
        def getRegion(image, region):
            rx, ry, rx2, ry2 = region
            roi = image[int(ry * sh) : int(ry2 * sh), int(rx * sw) : int(rx2 * sw)]
            # Draw rectangle around region for debugging
            if self.debug == DebugLevel.verbose:
                image_copy = image.copy()
                cv2.rectangle(
                    image_copy,
                    (int(rx * sw), int(ry * sh)),
                    (int(rx2 * sw), int(ry2 * sh)),
                    (0, 255, 0),
                    1,
                )
                self._showImage(image_copy, "region")
            return roi

        # Shrink the template image to match the source image for template matching
        def shrinkTemplate(source_img, template_img):
            sh, sw = source_img.shape[:2]
            th, tw = template_img.shape[:2]
            t_ratio = th / tw
            if th > sh:
                template_img = cv2.resize(template_img, (int(sh / t_ratio), sh))
            if tw > sw:
                template_img = cv2.resize(template_img, (sw, int(sw / t_ratio)))
            return template_img

        if type(template_image) is str:
            template_image = cv2.imread(template_image)

        th, tw = template_image.shape[:2]
        sh, sw = source_image.shape[:2]
        roi = source_image

        if color_filter:
            lower, upper = color_filter
            source_mask = cv2.inRange(
                source_image, np.array(lower[::-1]), np.array(upper[::-1])
            )
            source_image = cv2.bitwise_and(source_image, source_image, mask=source_mask)

            template_mask = cv2.inRange(
                template_image, np.array(lower[::-1]), np.array(upper[::-1])
            )
            template_image = cv2.bitwise_and(
                template_image, template_image, mask=template_mask
            )

        if region:
            roi = getRegion(source_image, region)

        roi_h, roi_w = roi.shape[:2]
        if roi_h < th or roi_w < tw:
            template_image = shrinkTemplate(roi, template_image)

        result = cv2.matchTemplate(roi, template_image, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(result)
        if max_val < threshold:
            if self.debug in (DebugLevel.normal, DebugLevel.verbose):
                print(
                    f"No match found (matching val: {max_val} < threshold: {threshold})"
                )
            return None

        top_left = max_loc
        cx = top_left[0] + tw // 2
        cy = top_left[1] + th // 2

        if self.debug in (DebugLevel.normal, DebugLevel.verbose):
            # Draw debug elements on copy of orignal image
            source_image_copy = source_image.copy()
            roi_copy = source_image_copy
            if region:
                roi_copy = getRegion(source_image_copy, region)
            print(f"Match found! (matching val: {max_val} > threshold: {threshold})")
            if self.debug == DebugLevel.verbose:
                cv2.circle(
                    roi_copy, (cx, cy), radius=5, color=(0, 255, 0), thickness=-1
                )
                self._showImage(source_image_copy)
                self._showImage(template_image)

        if return_source_coordinate:
            rx, ry, _, _ = region
            cx, cy = (int(sw * rx) + cx, int(sh * ry) + cy)

        return (cx, cy)

    def _getCroppedGame(
        self,
        image,
        darkness_threshold=10,
    ):
        """
        Crop black bars out of image on all sides.

        Args:
            - image (np.ndarray) - BGR/BGRA Image.
            - darkness_threshold (int) - Darkness of black borders (defualt 10).

        Returns:
            - cropped - (np.ndarray) Cropped game area.
            - bbox (tuple) - bounding box coorindates of cropped image (x0, y0, x1, y1).
        """
        gray = (
            cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            if image.shape[2] == 3
            else cv2.cvtColor(image, cv2.COLOR_BGRA2GRAY)
        )
        h, w = gray.shape

        x0, x1 = 0, w
        y0, y1 = 0, h

        # --- BLACK BARS DETECTION ON ALL SIDES ---
        # Top
        for row in range(h):
            if np.mean(gray[row, :]) > darkness_threshold:
                y0 = row
                break
        # Bottom
        for row in range(h - 1, -1, -1):
            if np.mean(gray[row, :]) > darkness_threshold:
                y1 = row + 1
                break
        # Left
        for col in range(w):
            if np.mean(gray[:, col]) > darkness_threshold:
                x0 = col
                break
        # Right
        for col in range(w - 1, -1, -1):
            if np.mean(gray[:, col]) > darkness_threshold:
                x1 = col + 1
                break

        # Crop
        cropped = image[y0:y1, x0:x1]

        return cropped, (x0, y0, x1, y1)

    def takeGameScreenshot(self):
        self.game_image = self._getCroppedGame(self.takeScreenshot())[0]
        return self.game_image

    def _showImage(self, image, name="image"):
        cv2.imshow(name, image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
