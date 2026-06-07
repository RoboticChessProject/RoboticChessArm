import cv2
import numpy as np

# Load chessboard image
img = cv2.imread(r"E:\project Chess Hand\boarddd.jpg")

display = img.copy()

# Get image size
height, width = img.shape[:2]

# Square size
square_w = width // 8
square_h = height // 8

# Store board state
board_state = {}

# Loop through all 64 squares
for row in range(8):
    for col in range(8):

        # Coordinates
        x1 = col * square_w
        y1 = row * square_h

        x2 = x1 + square_w
        y2 = y1 + square_h

        # Crop square
        square = img[y1:y2, x1:x2]

        # Convert to grayscale
        gray = cv2.cvtColor(square, cv2.COLOR_BGR2GRAY)

        # Average brightness
        brightness = np.mean(gray)

        # Chess notation
        label = chr(65 + col) + str(8 - row)

        # Occupancy logic
        if row in [0,1,6,7]:
            status = "Occupied"
        else:
            status = "Empty"

        # Save state
        board_state[label] = status

        # Print result
        print(label, "=", status)

        # Draw board squares
        cv2.rectangle(
            display,
            (x1, y1),
            (x2, y2),
            (0,255,0),
            2
        )

        # Draw labels
        cv2.putText(
            display,
            label,
            (x1 + 15, y1 + 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255,0,0),
            2
        )

# Resize for display
small = cv2.resize(display, (800,800))

# Show image
cv2.imshow("Occupancy Detection", small)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Print final board dictionary
print("\nBoard State:")
print(board_state)