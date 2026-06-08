import cv2
import os

# Load chessboard image
img = cv2.imread(r"E:\project Chess Hand\boarddd.jpg")

display = img.copy()

# Template folder
template_folder = r"E:\RoboticChessArm\Vision\templates"

# Load templates
templates = {}

for file in os.listdir(template_folder):

    path = os.path.join(template_folder, file)

    template = cv2.imread(path)

    template = cv2.resize(template, (80,80))

    piece_name = file.replace(".png", "")

    templates[piece_name] = template

# Image size
height, width = img.shape[:2]

# Square size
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

        # Resize square
        square = cv2.resize(square, (80,80))

        # Chess notation
        label = chr(65 + col) + str(8 - row)

        # Best match tracking
        best_match = "empty"
        best_confidence = 0

        # Compare with all templates
        for piece_name in templates:

            template = templates[piece_name]

            result = cv2.matchTemplate(
                square,
                template,
                cv2.TM_CCOEFF_NORMED
            )

            _, confidence, _, _ = cv2.minMaxLoc(result)

            # Keep best match
            if confidence > best_confidence:

                best_confidence = confidence
                best_match = piece_name

        # Confidence threshold
        if best_confidence < 0.45:
            best_match = "empty"

        # Save board state
        board_state[label] = best_match

        # Print result
        print(label, "=", best_match,
              "| confidence =", round(best_confidence,2))

        # Draw grid
        cv2.rectangle(
            display,
            (x1,y1),
            (x2,y2),
            (0,255,0),
            2
        )

        # Draw label
        cv2.putText(
            display,
            label,
            (x1+5, y1+20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255,0,0),
            1
        )

# Resize display
small = cv2.resize(display, (800,800))

# Show result
cv2.imshow("Full Piece Recognition", small)

cv2.waitKey(0)

cv2.destroyAllWindows()

# Final board state
print("\nFINAL BOARD STATE:\n")

for square in board_state:

    print(square, "=", board_state[square])