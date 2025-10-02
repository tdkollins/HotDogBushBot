from constants import DebugLevel


class Logger:
    def __init__(self, class_name, debug_level: DebugLevel):
        self.class_name = class_name
        self.debug_level = debug_level

    def print(self, message):
        if self.debug_level in (DebugLevel.normal, DebugLevel.verbose):
            print(f"[{DebugLevel.normal.value.upper()}][{self.class_name}] {message}")

    def verbose(self, message):
        if self.debug_level == DebugLevel.verbose:
            print(f"[{DebugLevel.verbose.value.upper()}][{self.class_name}] {message}")
