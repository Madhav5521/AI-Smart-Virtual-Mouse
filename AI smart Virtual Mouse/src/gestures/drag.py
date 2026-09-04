import time


class DragGesture:
    """
    Drag & Drop Gesture

    Open Palm (5 fingers) held for 0.8 sec
        -> Start Drag

    Fist (0 fingers)
        -> End Drag
    """

    def __init__(self):

        self.dragging = False

        self.start_time = None

        # Hold open palm for this duration
        self.hold_time = 0.8

    def detect(self, fingers):

        # -------------------------
        # OPEN PALM
        # -------------------------
        if fingers == [1, 1, 1, 1, 1]:

            if self.start_time is None:
                self.start_time = time.time()

            elif (
                time.time() - self.start_time
            ) >= self.hold_time:

                if not self.dragging:
                    self.dragging = True
                    return "START"

        else:
            self.start_time = None

        # -------------------------
        # CLOSE FIST
        # -------------------------
        if self.dragging and fingers == [0, 0, 0, 0, 0]:

            self.dragging = False
            self.start_time = None

            return "STOP"

        return None

    def is_dragging(self):
        return self.dragging