import cv2
import numpy as np

# Load chessboard image
img = cv2.imread(r"E:\project Chess Hand\boarddd.jpg")

# Copy image
display = img.copy()

# Get image dimensions
height, width = img.shape[:2]

# Divide board
square_w = width // 8
square_h = height // 8

# Store board state
board_state = {}

# Loop through board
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

        # Create chess notation
        label = chr(65 + col) + str(8 - row)

        # TEMPORARY occupancy logic
        if row in [0,1,6,7]:
            status = "Occupied"
        else:
            status = "Empty"

        # Save state
        board_state[label] = status

        # Print result
        print(label, "=", status)

        # Draw square
        cv2.rectangle(
            display,
            (x1, y1),
            (x2, y2),
            (0,255,0),
            2
        )

        # Draw label
        cv2.putText(
            display,
            label,
            (x1 + 10, y1 + 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255,0,0),
            2
        )

# Resize image
small = cv2.resize(display, (800,800))

# Show result
cv2.imshow("Occupancy Detection", small)

cv2.waitKey(0)

cv2.destroyAllWindows()

# Print final dictionary
print("\nBoard State:")
print(board_state)