import pyautogui
import pygetwindow as gw


class Action:
    def __init__(self, window_name, ratio=0.7, debug=False):
        self.ratio = ratio
        self.window = gw.getWindowsWithTitle(window_name)[0]
        self.window.activate()
        self.x, self.y = self.window.left, self.window.top
        self.width, self.height = self.window.width, self.window.height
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

    def moveTo(self, coordinates, click=True):
        x, y = coordinates
        offset_w, offset_h = self.windowOffset(self.width, self.height)
        game_w, game_h = self.adjustedWindowSize(self.width, self.height)
        mx = int(self.x + ((game_w * x) + offset_w))
        my = int(self.y + ((game_h * y) + offset_h))
        pyautogui.moveTo(mx, my)
        if click:
            pyautogui.leftClick()
