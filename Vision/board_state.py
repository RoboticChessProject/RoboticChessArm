# Create empty dictionary
board_state = {}

# Create chessboard
for row in range(8):
    for col in range(8):

        # Create chess notation
        label = chr(65 + col) + str(8 - row)

        # Starting chess setup
        if row in [0,1,6,7]:
            board_state[label] = "Occupied"
        else:
            board_state[label] = "Empty"

# Print full board
print("Current Board State:\n")

for square in board_state:

    print(square, "=", board_state[square])