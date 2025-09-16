import cv2
import numpy as np
import mss
import pygetwindow as gw
import ctypes


class Action:
    def __init__(self, window_title, ratio=0.7, debug=False):
        self.debug = debug
        self.ratio = ratio
        self.window_title = window_title

        windows = gw.getWindowsWithTitle(window_title)
        if not windows:
            raise ValueError(f"No window found with title {window_title}")
        window = windows[0]

        window.activate()

        self.x, self.y = window.left, window.top
        self.width, self.height = window.width, window.height
        self.window = window

        if debug:
            print(
                f"Window position: ({self.x}, {self.y}), size: ({self.width}, {self.height})"
            )

    def windowOffset(self, w, h):
        ow, oh = 0, 0
        if h / w < self.ratio:
            xr = h / self.ratio
            ow = (w - xr) / 2
        elif h / w > self.ratio:
            yr = w * self.ratio
            oh = (yr - h) / -2
        return (int(ow), int(oh))

    def adjustedWindowSize(self, w, h):
        aw, ah = w, h
        if h / w < self.ratio:
            aw = h / self.ratio
        elif h / w > self.ratio:
            ah = w * self.ratio
        return (int(aw), int(ah))

    def click(self, coordinates, click=True):
        x, y = coordinates
        offset_w, offset_h = self.windowOffset(self.width, self.height)
        game_w, game_h = self.adjustedWindowSize(self.width, self.height)
        mx = int(self.x + ((game_w * x) + offset_w))
        my = int(self.y + ((game_h * y) + offset_h))
        if self.debug:
            print(f"Moving to {mx}", f"Moving to {my}")
        ctypes.windll.user32.SetCursorPos(mx, my)
        if click:
            ctypes.windll.user32.mouse_event(0x0002, 0, 0, 0, 0)
            ctypes.windll.user32.mouse_event(0x0004, 0, 0, 0, 0)

    def screenshot(self, crop_title_bar=False):
        x, y, w, h = self.x, self.y, self.width, self.height

        if crop_title_bar:
            title_bar_height = 50
            border_width = 5
            x += border_width
            y += title_bar_height
            w -= 2 * border_width
            h -= title_bar_height + border_width

        bbox = {"top": y, "left": x, "width": w, "height": h}

        with mss.mss() as sct:
            sct_img = sct.grab(bbox)
            img = np.array(sct_img)
            img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

        return img
