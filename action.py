import cv2
import numpy as np
import mss
import pygetwindow as gw
import ctypes
import win32gui


class Action:
    def __init__(self, window_title, ratio=0.7, debug=False):
        self.debug = debug
        self.ratio = ratio
        self.window_title = window_title

        windows = gw.getWindowsWithTitle(window_title)
        if not windows:
            raise ValueError(f"No window found with title {window_title}")
        window = windows[0]
        self.window = window
        window.activate()

        # Get the window area (excluding title bar and borders)
        hwnd = window._hWnd
        left, top, right, bottom = win32gui.GetClientRect(hwnd)
        left, top = win32gui.ClientToScreen(hwnd, (left, top))
        right, bottom = win32gui.ClientToScreen(hwnd, (right, bottom))

        self.x, self.y = left, top
        self.width, self.height = right - left, bottom - top

        # Set game offsets
        _, coordinates = self.getCroppedGame(self.screenshot())
        self.game_x = self.x + coordinates[0]
        self.game_y = self.y + coordinates[1]
        self.game_width = coordinates[2] - coordinates[0]
        self.game_height = coordinates[3] - coordinates[1]

        if debug:
            print(
                f"Client area position: ({self.x}, {self.y}), size: ({self.width}, {self.height})"
            )

    def clickInGameCoordinates(self, coordinates, click=True):
        x, y = coordinates
        ox, oy = x + self.game_x, y + self.game_y
        if self.debug:
            print(f"Moving to absolute coordinates: {ox, oy}")
            print(f"Moving to game coordinates: {x, y}")
        ctypes.windll.user32.SetCursorPos(ox, oy)
        if click:
            ctypes.windll.user32.mouse_event(0x0002, 0, 0, 0, 0)
            ctypes.windll.user32.mouse_event(0x0004, 0, 0, 0, 0)

    def clickInGameRelative(self, relative, click=True):
        x, y = relative
        if 0 >= x > 1 or 0 >= y > 1:
            raise ValueError(f"Relative coordinates should be between 0 to 1")
        rx = self.game_x + int(x * self.game_width)
        ry = self.game_y + int(y * self.game_height)
        if self.debug:
            print(f"Moving to absolute coordinates: {rx, ry}")
            print(f"Moving to relative location: {x, y}")
        ctypes.windll.user32.SetCursorPos(rx, ry)
        if click:
            ctypes.windll.user32.mouse_event(0x0002, 0, 0, 0, 0)
            ctypes.windll.user32.mouse_event(0x0004, 0, 0, 0, 0)

    def screenshot(self):
        x, y, w, h = self.x, self.y, self.width, self.height

        bbox = {"top": y, "left": x, "width": w, "height": h}

        with mss.mss() as sct:
            sct_img = sct.grab(bbox)
            img = np.array(sct_img)
            img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

        return img
    def getCroppedGame(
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
