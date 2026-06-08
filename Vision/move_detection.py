# Previous board state
previous_board = {}

# Current board state
current_board = {}

# Create full chessboard
for row in range(8):
    for col in range(8):

        label = chr(65 + col) + str(8 - row)

        # Starting chess position
        if row in [0,1,6,7]:
            previous_board[label] = "Occupied"
        else:
            previous_board[label] = "Empty"

# Copy previous board
current_board = previous_board.copy()

# Simulate move E2 -> E4
current_board["E2"] = "Empty"
current_board["E4"] = "Occupied"

# Variables for move
from_square = ""
to_square = ""

# Compare boards
for square in previous_board:

    # Piece moved away
    if previous_board[square] == "Occupied" and current_board[square] == "Empty":
        from_square = square

    # Piece moved here
    if previous_board[square] == "Empty" and current_board[square] == "Occupied":
        to_square = square

# Print result
print("Detected Move:")

print(from_square, "->", to_square)