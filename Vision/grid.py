import cv2

img = cv2.imread(r"E:\project Chess Hand\boarddd.jpg")

display = img.copy()

height, width = img.shape[:2]

square_w = width // 8
square_h = height // 8

for row in range(8):
    for col in range(8):

        x1 = col * square_w
        y1 = row * square_h

        x2 = x1 + square_w
        y2 = y1 + square_h

        label = chr(65 + col) + str(8 - row)

        cv2.rectangle(
            display,
            (x1, y1),
            (x2, y2),
            (0,255,0),
            2
        )

        cv2.putText(
            display,
            label,
            (x1 + 15, y1 + 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255,0,0),
            2
        )

small = cv2.resize(display, (800,800))

cv2.imshow("Board", small)

cv2.waitKey(0)
cv2.destroyAllWindows()