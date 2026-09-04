import cv2
import math
import time

from src.hand_tracking.detector import HandDetector
from src.hand_tracking.utils import HandUtils
from src.controllers.mouse_controller import MouseController
from src.gestures.air_click import AirClick


def main():

    # =====================================================
    # CAMERA
    # =====================================================

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Unable to open webcam.")
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    # =====================================================
    # INITIALIZE OBJECTS
    # =====================================================

    detector = HandDetector()
    mouse = MouseController()
    air_click = AirClick()

    # =====================================================
    # EMA CURSOR SMOOTHING
    # =====================================================

    prev_x = None
    prev_y = None

    alpha = 0.18

    # =====================================================
    # VIRTUAL CONTROL AREA
    # =====================================================

    frame_margin = 120

    # =====================================================
    # GESTURES
    # =====================================================

    # ☝️ Index finger
    AIR_CLICK_GESTURE = [0, 1, 0, 0, 0]

    # ✌️ Index + Middle
    SCROLL_GESTURE = [0, 1, 1, 0, 0]

    # =====================================================
    # PINCH DRAG SETTINGS
    # =====================================================

    pinch_threshold = 45

    pinch_start_frames = 4

    pinch_cooldown = 0.7

    pinch_counter = 0

    pinch_latched = False

    last_pinch_toggle = 0

    # =====================================================
    # SCROLL SETTINGS
    # =====================================================

    scroll_threshold = 15

    scroll_amount = 3

    scroll_previous_y = None

    # =====================================================
    # RIGHT CLICK SETTINGS
    # =====================================================

    right_click_latched = False

    right_click_cooldown = 0.7

    last_right_click = 0

    # =====================================================
    # AIR CLICK DISPLAY
    # =====================================================

    air_click_display_time = 0

    # =====================================================
    # MAIN LOOP
    # =====================================================

    while True:

        success, frame = cap.read()

        if not success:
            print("Failed to capture frame.")
            break

        # =================================================
        # MIRROR CAMERA
        # =================================================

        frame = cv2.flip(frame, 1)

        frame_h, frame_w = frame.shape[:2]

        # =================================================
        # VIRTUAL CONTROL AREA
        # =================================================

        cv2.rectangle(
            frame,
            (frame_margin, frame_margin),
            (
                frame_w - frame_margin,
                frame_h - frame_margin
            ),
            (0, 255, 255),
            2
        )

        # =================================================
        # HAND DETECTION
        # =================================================

        detector.process_frame(frame)

        frame = detector.draw_landmarks(frame)

        landmarks = detector.get_landmarks()

        hand_type = detector.get_hand_type()

        # =================================================
        # HAND DETECTED
        # =================================================

        if landmarks:

            # =================================================
            # FINGER DETECTION
            # =================================================

            fingers = HandUtils.fingers_up(
                landmarks,
                hand_type if hand_type else "Right"
            )

            count = HandUtils.count_fingers(fingers)

            # =================================================
            # INDEX FINGER
            # =================================================

            index_tip = landmarks[8]

            index_x = index_tip["x"]
            index_y = index_tip["y"]
            index_z = index_tip["z"]

            # =================================================
            # MIDDLE FINGER
            # =================================================

            middle_tip = landmarks[12]

            middle_x = middle_tip["x"]
            middle_y = middle_tip["y"]

            # =================================================
            # THUMB
            # =================================================

            thumb_tip = landmarks[4]

            thumb_x = thumb_tip["x"]
            thumb_y = thumb_tip["y"]

            # =================================================
            # PINCH DISTANCE
            # =================================================

            pinch_distance = math.sqrt(
                (index_x - thumb_x) ** 2
                +
                (index_y - thumb_y) ** 2
            )

            # =================================================
            # PINCH DETECTION
            # =================================================

            is_pinching = (
                pinch_distance < pinch_threshold
            )

            # =================================================
            # PINCH COUNTER
            # =================================================

            if is_pinching:

                pinch_counter += 1

            else:

                pinch_counter = 0
                pinch_latched = False

            # =================================================
            # PINCH TOGGLE DRAG
            # =================================================

            current_time = time.time()

            if (
                pinch_counter >= pinch_start_frames
                and not pinch_latched
                and (
                    current_time
                    - last_pinch_toggle
                    >= pinch_cooldown
                )
            ):

                pinch_latched = True

                last_pinch_toggle = current_time

                if not mouse.is_dragging:

                    mouse.drag_start()

                    print("PINCH DRAG START")

                else:

                    mouse.drag_end()

                    print("PINCH DRAG END")

            # =================================================
            # CONTROL AREA LIMIT
            # =================================================

            index_x = max(
                frame_margin,
                min(
                    index_x,
                    frame_w - frame_margin
                )
            )

            index_y = max(
                frame_margin,
                min(
                    index_y,
                    frame_h - frame_margin
                )
            )

            # =================================================
            # CAMERA → SCREEN
            # =================================================

            screen_x = int(
                (
                    index_x - frame_margin
                )
                * mouse.screen_width
                /
                (
                    frame_w - 2 * frame_margin
                )
            )

            screen_y = int(
                (
                    index_y - frame_margin
                )
                * mouse.screen_height
                /
                (
                    frame_h - 2 * frame_margin
                )
            )

            # =================================================
            # INITIALIZE EMA
            # =================================================

            if prev_x is None:

                prev_x = screen_x
                prev_y = screen_y

            # =================================================
            # EMA SMOOTHING
            # =================================================

            curr_x = (
                alpha * screen_x
                +
                (1 - alpha) * prev_x
            )

            curr_y = (
                alpha * screen_y
                +
                (1 - alpha) * prev_y
            )

            # =================================================
            # CURSOR / DRAG MOVEMENT
            # =================================================

            if mouse.is_dragging:

                mouse.drag_move(
                    int(curr_x),
                    int(curr_y)
                )

            else:

                mouse.move(
                    int(curr_x),
                    int(curr_y)
                )

            # =================================================
            # UPDATE EMA
            # =================================================

            prev_x = curr_x
            prev_y = curr_y

            # =================================================
            # AIR CLICK
            # =================================================

            if fingers == AIR_CLICK_GESTURE:

                if not mouse.is_dragging:

                    if air_click.detect(
                        index_z,
                        fingers
                    ):

                        mouse.left_click()

                        air_click_display_time = (
                            time.time()
                        )

                        print("AIR CLICK!")

            # =================================================
            # SCROLLING
            # =================================================

            if (
                fingers == SCROLL_GESTURE
                and not mouse.is_dragging
            ):

                if scroll_previous_y is None:

                    scroll_previous_y = middle_y

                else:

                    scroll_delta = (
                        scroll_previous_y
                        - middle_y
                    )

                    if scroll_delta > scroll_threshold:

                        mouse.scroll(
                            scroll_amount
                        )

                        scroll_previous_y = middle_y

                        print(
                            "SCROLL UP:",
                            scroll_delta
                        )

                    elif scroll_delta < -scroll_threshold:

                        mouse.scroll(
                            -scroll_amount
                        )

                        scroll_previous_y = middle_y

                        print(
                            "SCROLL DOWN:",
                            scroll_delta
                        )

            else:

                scroll_previous_y = None

            # =================================================
            # RIGHT CLICK DETECTION
            # =================================================

            # 🤟
            #
            # Index  = UP
            # Middle = UP
            # Ring   = UP
            # Pinky  = DOWN
            #
            # Thumb is intentionally ignored.

            right_click_gesture = (
                len(fingers) == 5
                and fingers[1] == 1
                and fingers[2] == 1
                and fingers[3] == 1
                and fingers[4] == 0
            )

            # =================================================
            # RIGHT CLICK
            # =================================================

            if right_click_gesture:

                current_time = time.time()

                if (
                    not right_click_latched
                    and
                    (
                        current_time
                        - last_right_click
                        >= right_click_cooldown
                    )
                    and
                    not mouse.is_dragging
                ):

                    mouse.right_click()

                    right_click_latched = True

                    last_right_click = current_time

                    print("RIGHT CLICK!")

            else:

                # Allow another right click
                # after fingers are lowered.

                right_click_latched = False

            # =================================================
            # STATUS
            # =================================================

            if mouse.is_dragging:

                status = "DRAGGING"

                status_color = (
                    0,
                    165,
                    255
                )

            elif is_pinching:

                status = "PINCH DETECTED"

                status_color = (
                    255,
                    0,
                    255
                )

            elif right_click_gesture:

                status = "RIGHT CLICK"

                status_color = (
                    0,
                    255,
                    255
                )

            elif fingers == SCROLL_GESTURE:

                status = "SCROLL MODE"

                status_color = (
                    255,
                    200,
                    0
                )

            elif fingers == AIR_CLICK_GESTURE:

                status = "CLICK MODE"

                status_color = (
                    0,
                    255,
                    0
                )

            elif fingers == [1, 1, 1, 1, 1]:

                status = "PALM DETECTED"

                status_color = (
                    255,
                    255,
                    255
                )

            else:

                status = "MOVE MODE"

                status_color = (
                    255,
                    255,
                    255
                )

            # =================================================
            # STATUS DISPLAY
            # =================================================

            cv2.putText(
                frame,
                status,
                (20, 160),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                status_color,
                2
            )

            # =================================================
            # AIR CLICK DISPLAY
            # =================================================

            if (
                time.time()
                - air_click_display_time
                < 0.5
            ):

                cv2.putText(
                    frame,
                    "AIR CLICK!",
                    (420, 60),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    3
                )

            # =================================================
            # RIGHT CLICK DISPLAY
            # =================================================

            if right_click_gesture:

                cv2.putText(
                    frame,
                    "RIGHT CLICK!",
                    (420, 60),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 255),
                    3
                )

            # =================================================
            # SCROLL DISPLAY
            # =================================================

            if fingers == SCROLL_GESTURE:

                cv2.putText(
                    frame,
                    "SCROLL MODE",
                    (420, 100),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (255, 200, 0),
                    2
                )

                cv2.putText(
                    frame,
                    "Move fingers UP / DOWN",
                    (20, 305),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.55,
                    (255, 200, 0),
                    2
                )

            # =================================================
            # HAND INFORMATION
            # =================================================

            cv2.putText(
                frame,
                f"Hand : {hand_type}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 255, 0),
                2
            )

            # =================================================
            # FINGER COUNT
            # =================================================

            cv2.putText(
                frame,
                f"Fingers : {count}",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            # =================================================
            # INDEX Z
            # =================================================

            cv2.putText(
                frame,
                f"Index Z : {index_z:.3f}",
                (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (255, 0, 255),
                2
            )

            # =================================================
            # PINCH DISTANCE
            # =================================================

            cv2.putText(
                frame,
                f"Pinch Distance : "
                f"{pinch_distance:.1f}",
                (20, 200),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                (0, 255, 255),
                2
            )

            # =================================================
            # DRAG STATUS
            # =================================================

            if mouse.is_dragging:

                drag_text = "DRAG ON"

                drag_color = (
                    0,
                    165,
                    255
                )

            else:

                drag_text = "DRAG OFF"

                drag_color = (
                    150,
                    150,
                    150
                )

            cv2.putText(
                frame,
                drag_text,
                (20, 235),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                drag_color,
                2
            )

            # =================================================
            # GESTURE PATTERN
            # =================================================

            cv2.putText(
                frame,
                f"Gesture : {fingers}",
                (20, 270),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (200, 200, 200),
                2
            )

            # =================================================
            # PINCH VISUALIZATION
            # =================================================

            if is_pinching:

                cv2.line(
                    frame,
                    (thumb_x, thumb_y),
                    (index_x, index_y),
                    (0, 0, 255),
                    3
                )

                cv2.circle(
                    frame,
                    (thumb_x, thumb_y),
                    8,
                    (0, 0, 255),
                    -1
                )

                cv2.circle(
                    frame,
                    (index_x, index_y),
                    8,
                    (0, 0, 255),
                    -1
                )

            # =================================================
            # RIGHT CLICK VISUALIZATION
            # =================================================

            if right_click_gesture:

                cv2.putText(
                    frame,
                    "INDEX + MIDDLE + RING",
                    (20, 340),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.55,
                    (0, 255, 255),
                    2
                )

        # =================================================
        # NO HAND DETECTED
        # =================================================

        else:

            pinch_counter = 0

            pinch_latched = False

            scroll_previous_y = None

            right_click_latched = False

            # ---------------------------------------------
            # SAFETY RELEASE
            # ---------------------------------------------

            if mouse.is_dragging:

                mouse.force_release()

                print(
                    "DRAG FORCE RELEASE"
                )

            # ---------------------------------------------
            # RESET EMA
            # ---------------------------------------------

            prev_x = None
            prev_y = None

            # ---------------------------------------------
            # RESET AIR CLICK
            # ---------------------------------------------

            air_click.reset()

            cv2.putText(
                frame,
                "NO HAND DETECTED",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

        # =================================================
        # DISPLAY
        # =================================================

        cv2.imshow(
            "AI Smart Virtual Mouse",
            frame
        )

        # =================================================
        # KEYBOARD
        # =================================================

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):

            break

    # =====================================================
    # FINAL SAFETY RELEASE
    # =====================================================

    mouse.force_release()

    # =====================================================
    # CLEANUP
    # =====================================================

    cap.release()

    detector.close()

    cv2.destroyAllWindows()


if __name__ == "__main__":

    main()