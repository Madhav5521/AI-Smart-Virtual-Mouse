class HandLandmarks:
    """
    Stores and manages MediaPipe hand landmarks.
    """

    def __init__(self):
        self.landmarks = []

    def update(self, hand_landmarks, width, height):
        """
        Convert normalized MediaPipe landmarks
        into pixel coordinates.
        """

        self.landmarks.clear()

        for idx, lm in enumerate(hand_landmarks.landmark):

            self.landmarks.append(
                {
                    "id": idx,
                    "x": int(lm.x * width),
                    "y": int(lm.y * height),
                    "z": float(lm.z),
                    "visibility": 1.0,
                }
            )

    def get_all(self):
        """
        Return all landmarks.
        """
        return self.landmarks

    def get(self, landmark_id):
        """
        Return a specific landmark.
        """

        if 0 <= landmark_id < len(self.landmarks):
            return self.landmarks[landmark_id]

        return None

    def clear(self):
        """
        Clear stored landmarks.
        """
        self.landmarks.clear()

    def __len__(self):
        return len(self.landmarks)

    def __bool__(self):
        return len(self.landmarks) > 0