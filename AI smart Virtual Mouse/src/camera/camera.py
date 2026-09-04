import cv2

cap = cv2.VideoCapture(0)


while True:
    success, frame = cap.read()

    cv2.imshow("AI Smart Virtual Mouse", frame)
    frame = cv2.flip(frame,1)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()