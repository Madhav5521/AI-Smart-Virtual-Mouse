import math


class HandUtils:
    """
    Utility functions for hand gesture recognition.
    """

    @staticmethod
    def fingers_up(landmarks, hand_type):
        """
        Returns:
        [Thumb, Index, Middle, Ring, Pinky]

        1 = Finger Up
        0 = Finger Down
        """

        if not landmarks:
            return []

        fingers = []

        # -------------------------
        # Thumb
        # -------------------------
        thumb_tip = landmarks[4]
        thumb_ip = landmarks[3]

        if hand_type == "Right":
            fingers.append(
                1 if thumb_tip["x"] < thumb_ip["x"] else 0
            )
        else:
            fingers.append(
                1 if thumb_tip["x"] > thumb_ip["x"] else 0
            )

        # -------------------------
        # Other Fingers
        # -------------------------
        finger_tips = [8, 12, 16, 20]
        finger_pips = [6, 10, 14, 18]

        for tip, pip in zip(finger_tips, finger_pips):

            if landmarks[tip]["y"] < landmarks[pip]["y"]:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers

    @staticmethod
    def count_fingers(fingers):
        """
        Count raised fingers.
        """

        if not fingers:
            return 0

        return sum(fingers)

    @staticmethod
    def distance(point1, point2):
        """
        Euclidean distance between two landmarks.
        """

        return math.sqrt(
            (point1["x"] - point2["x"]) ** 2 +
            (point1["y"] - point2["y"]) ** 2
        )

    @staticmethod
    def midpoint(point1, point2):
        """
        Midpoint of two landmarks.
        """

        return {
            "x": (point1["x"] + point2["x"]) // 2,
            "y": (point1["y"] + point2["y"]) // 2
        }

    @staticmethod
    def finger_is_up(landmarks, tip, pip):
        """
        Check whether a finger is raised.
        """

        return landmarks[tip]["y"] < landmarks[pip]["y"]

    @staticmethod
    def is_fist(fingers):
        """
        Returns True if all fingers are closed.
        """

        return fingers == [0, 0, 0, 0, 0]

    @staticmethod
    def only_index(fingers):
        """
        Returns True if only index finger is raised.
        """

        return fingers == [0, 1, 0, 0, 0]

    @staticmethod
    def only_index_middle(fingers):
        """
        Returns True if only index and middle fingers are raised.
        """

        return fingers == [0, 1, 1, 0, 0]

    @staticmethod
    def open_palm(fingers):
        """
        Returns True if all fingers are raised.
        """

        return fingers == [1, 1, 1, 1, 1]

    @staticmethod
    def victory_sign(fingers):
        """
        Returns True for the V gesture.
        """

        return fingers == [0, 1, 1, 0, 0]