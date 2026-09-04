import time


class AirClick:
    """
    Stable Air Click detector using forward movement
    of the index finger along the Z-axis.

    The detector accumulates forward Z movement over
    multiple frames instead of requiring one large
    Z-axis jump.
    """

    def __init__(self):

        # Previous Z position
        self.previous_z = None

        # Accumulated forward movement
        self.forward_movement = 0.0

        # Minimum accumulated movement required
        # for an Air Click
        self.click_threshold = 0.035

        # Ignore very tiny Z-axis noise
        self.noise_threshold = 0.003

        # Minimum time between clicks
        self.cooldown = 0.6

        # Time of last click
        self.last_click = 0

        # Number of frames used to confirm movement
        self.movement_frames = 0

        # Maximum frames allowed for one movement
        self.max_movement_frames = 12

    def detect(self, current_z, fingers=None):
        """
        Detect Air Click using accumulated forward
        movement along the Z-axis.

        Parameters
        ----------
        current_z : float
            Current Z position of index finger.

        fingers : list, optional
            Current finger pattern.

        Returns
        -------
        bool
            True when Air Click is detected.
        """

        # -------------------------------------------------
        # First frame
        # -------------------------------------------------

        if self.previous_z is None:

            self.previous_z = current_z
            self.forward_movement = 0.0
            self.movement_frames = 0

            return False

        # -------------------------------------------------
        # Calculate Z movement
        # -------------------------------------------------

        delta = self.previous_z - current_z

        # Update previous Z
        self.previous_z = current_z

        # -------------------------------------------------
        # Ignore tiny MediaPipe Z noise
        # -------------------------------------------------

        if abs(delta) < self.noise_threshold:

            return False

        # -------------------------------------------------
        # Forward movement
        # -------------------------------------------------

        if delta > 0:

            self.forward_movement += delta

            self.movement_frames += 1

        else:

            # If the finger moves backward,
            # reduce accumulated movement slightly.
            self.forward_movement *= 0.6

            self.movement_frames = max(
                0,
                self.movement_frames - 1
            )

        # -------------------------------------------------
        # Limit movement window
        # -------------------------------------------------

        if self.movement_frames > self.max_movement_frames:

            self.forward_movement = 0.0
            self.movement_frames = 0

        # -------------------------------------------------
        # Cooldown
        # -------------------------------------------------

        current_time = time.time()

        if (
            current_time - self.last_click
            < self.cooldown
        ):

            return False

        # -------------------------------------------------
        # Air Click detected
        # -------------------------------------------------

        if (
            self.forward_movement
            >= self.click_threshold
        ):

            self.last_click = current_time

            # Reset after click
            self.forward_movement = 0.0
            self.movement_frames = 0

            return True

        return False

    def reset(self):
        """
        Reset Air Click tracking.
        """

        self.previous_z = None

        self.forward_movement = 0.0

        self.movement_frames = 0