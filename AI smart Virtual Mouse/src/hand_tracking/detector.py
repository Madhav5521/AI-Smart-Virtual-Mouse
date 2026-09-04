import cv2
import mediapipe as mp

from .landmarks import HandLandmarks


class HandDetector:
    """
    MediaPipe Hand Detection
    """

    def __init__(
        self,
        static_image_mode=False,
        max_num_hands=1,
        min_detection_confidence=0.65,
        min_tracking_confidence=0.65,
    ):

        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            static_image_mode=static_image_mode,
            max_num_hands=max_num_hands,
            model_complexity=1,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )

        self.drawer = mp.solutions.drawing_utils

        self.landmarks = HandLandmarks()

        self.results = None
        self.hand_type = None

    def process_frame(self, frame):
        """
        Detect hands from webcam frame.
        """

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Improve performance
        rgb.flags.writeable = False
        self.results = self.hands.process(rgb)
        rgb.flags.writeable = True

        self.landmarks.clear()
        self.hand_type = None

        if self.results and self.results.multi_hand_landmarks:

            h, w = frame.shape[:2]

            hand = self.results.multi_hand_landmarks[0]

            self.landmarks.update(
                hand,
                w,
                h
            )

            if self.results.multi_handedness:

                self.hand_type = (
                    self.results
                    .multi_handedness[0]
                    .classification[0]
                    .label
                )

        return self.results

    def draw_landmarks(self, frame):
        """
        Draw hand landmarks and landmark IDs.
        """

        if not self.results:
            return frame

        h, w = frame.shape[:2]

        if self.results.multi_hand_landmarks:

            for hand_landmarks in self.results.multi_hand_landmarks:

                # Draw Skeleton
                self.drawer.draw_landmarks(
                    frame,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS,
                    self.drawer.DrawingSpec(
                        color=(0, 255, 0),
                        thickness=2,
                        circle_radius=4,
                    ),
                    self.drawer.DrawingSpec(
                        color=(255, 0, 0),
                        thickness=2,
                    ),
                )

                # Draw Landmark IDs
                for idx, lm in enumerate(hand_landmarks.landmark):

                    x = int(lm.x * w)
                    y = int(lm.y * h)

                    cv2.circle(
                        frame,
                        (x, y),
                        4,
                        (0, 255, 255),
                        -1,
                    )

                    cv2.putText(
                        frame,
                        str(idx),
                        (x + 5, y - 5),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.45,
                        (255, 255, 255),
                        1,
                        cv2.LINE_AA,
                    )

        return frame

    def get_landmarks(self):
        return self.landmarks.get_all()

    def get_hand_type(self):
        return self.hand_type

    def get_results(self):
        return self.results

    def is_hand_detected(self):
        return (
            self.results is not None
            and self.results.multi_hand_landmarks is not None
        )

    def close(self):
        self.hands.close()