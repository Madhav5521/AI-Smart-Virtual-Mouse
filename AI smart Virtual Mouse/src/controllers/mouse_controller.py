import pyautogui


class MouseController:
    """
    Controls system mouse operations for the AI Smart Virtual Mouse.
    """

    def __init__(self):

        # -------------------------------------------------
        # Screen resolution
        # -------------------------------------------------

        self.screen_width, self.screen_height = pyautogui.size()

        # -------------------------------------------------
        # PyAutoGUI configuration
        # -------------------------------------------------

        pyautogui.FAILSAFE = False
        pyautogui.PAUSE = 0

        # -------------------------------------------------
        # Drag state
        # -------------------------------------------------

        self.is_dragging = False

    # =====================================================
    # LIMIT SCREEN COORDINATES
    # =====================================================

    def _clamp_coordinates(self, x, y):

        x = int(max(
            0,
            min(x, self.screen_width - 1)
        ))

        y = int(max(
            0,
            min(y, self.screen_height - 1)
        ))

        return x, y

    # =====================================================
    # NORMAL MOUSE MOVEMENT
    # =====================================================

    def move(self, x, y):
        """
        Move the cursor normally.
        """

        x, y = self._clamp_coordinates(x, y)

        pyautogui.moveTo(
            x,
            y,
            duration=0
        )

    # =====================================================
    # START DRAG
    # =====================================================

    def drag_start(self):
        """
        Press and hold the left mouse button.
        """

        if self.is_dragging:
            return

        pyautogui.mouseDown(
            button="left"
        )

        self.is_dragging = True

    # =====================================================
    # MOVE DURING DRAG
    # =====================================================

    def drag_move(self, x, y):
        """
        Move cursor while the left mouse button
        remains pressed.
        """

        if not self.is_dragging:
            return

        x, y = self._clamp_coordinates(x, y)

        pyautogui.moveTo(
            x,
            y,
            duration=0
        )

    # =====================================================
    # END DRAG
    # =====================================================

    def drag_end(self):
        """
        Release the left mouse button.
        """

        if not self.is_dragging:
            return

        pyautogui.mouseUp(
            button="left"
        )

        self.is_dragging = False

    # =====================================================
    # FORCE RELEASE
    # =====================================================

    def force_release(self):
        """
        Safety method to make sure the left mouse
        button is released.
        """

        try:

            pyautogui.mouseUp(
                button="left"
            )

        except Exception:
            pass

        self.is_dragging = False

    # =====================================================
    # LEFT CLICK
    # =====================================================

    def left_click(self):
        """
        Perform a left mouse click.
        """

        if self.is_dragging:
            return

        pyautogui.click(
            button="left"
        )

    # =====================================================
    # RIGHT CLICK
    # =====================================================

    def right_click(self):
        """
        Perform a right mouse click.
        """

        if self.is_dragging:
            return

        pyautogui.click(
            button="right"
        )

    # =====================================================
    # DOUBLE CLICK
    # =====================================================

    def double_click(self):
        """
        Perform a double click.
        """

        if self.is_dragging:
            return

        pyautogui.doubleClick()

    # =====================================================
    # SCROLL
    # =====================================================

    def scroll(self, amount):
        """
        Scroll the currently active application.

        Positive amount:
            Scroll up

        Negative amount:
            Scroll down
        """

        # Never scroll while dragging
        if self.is_dragging:
            return

        try:

            amount = int(amount)

            pyautogui.scroll(
                amount
            )

        except Exception as e:

            print(
                f"Scroll error: {e}"
            )

    # =====================================================
    # GET SCREEN SIZE
    # =====================================================

    def get_screen_size(self):
        """
        Return screen resolution.
        """

        return (
            self.screen_width,
            self.screen_height
        )