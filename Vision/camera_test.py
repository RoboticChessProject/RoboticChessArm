import cv2

# Open webcam
cap = cv2.VideoCapture(0)

while True:

    # Capture frame
    ret, frame = cap.read()

    # Show frame
    cv2.imshow("Chess Camera", frame)

    # Press q to quit
    if cv2.waitKey(1) == ord('q'):
        break

# Release camera
cap.release()

cv2.destroyAllWindows()