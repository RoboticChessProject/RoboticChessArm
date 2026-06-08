# Initial board memory

board_memory = {

    "A8": "black_rook",
    "B8": "black_knight",
    "C8": "black_bishop",
    "D8": "black_queen",
    "E8": "black_king",
    "F8": "black_bishop",
    "G8": "black_knight",
    "H8": "black_rook",

    "A7": "black_pawn",
    "B7": "black_pawn",
    "C7": "black_pawn",
    "D7": "black_pawn",
    "E7": "black_pawn",
    "F7": "black_pawn",
    "G7": "black_pawn",
    "H7": "black_pawn",

    "A6": "empty",
    "B6": "empty",
    "C6": "empty",
    "D6": "empty",
    "E6": "empty",
    "F6": "empty",
    "G6": "empty",
    "H6": "empty",

    "A5": "empty",
    "B5": "empty",
    "C5": "empty",
    "D5": "empty",
    "E5": "empty",
    "F5": "empty",
    "G5": "empty",
    "H5": "empty",

    "A4": "empty",
    "B4": "empty",
    "C4": "empty",
    "D4": "empty",
    "E4": "empty",
    "F4": "empty",
    "G4": "empty",
    "H4": "empty",

    "A3": "empty",
    "B3": "empty",
    "C3": "empty",
    "D3": "empty",
    "E3": "empty",
    "F3": "empty",
    "G3": "empty",
    "H3": "empty",

    "A2": "white_pawn",
    "B2": "white_pawn",
    "C2": "white_pawn",
    "D2": "white_pawn",
    "E2": "white_pawn",
    "F2": "white_pawn",
    "G2": "white_pawn",
    "H2": "white_pawn",

    "A1": "white_rook",
    "B1": "white_knight",
    "C1": "white_bishop",
    "D1": "white_queen",
    "E1": "white_king",
    "F1": "white_bishop",
    "G1": "white_knight",
    "H1": "white_rook"
}

# Print board memory
for square in board_memory:

    print(square, "=", board_memory[square])