import cv2

# Load image
img = cv2.imread(r"E:\project Chess Hand\boarddd.jpg")

# Copy image
display = img.copy()

# Get image dimensions
height, width = img.shape[:2]

# Divide board into 8 rows and 8 columns
square_w = width // 8
square_h = height // 8

# Loop through rows and columns
for row in range(8):
    for col in range(8):

        # Calculate square coordinates
        x1 = col * square_w
        y1 = row * square_h

        x2 = x1 + square_w
        y2 = y1 + square_h

        # Create chess labels
        label = chr(65 + col) + str(8 - row)

        # Draw rectangle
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
cv2.imshow("Chess Grid", small)

cv2.waitKey(0)

cv2.destroyAllWindows()