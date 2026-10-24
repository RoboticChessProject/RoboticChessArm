# This program is the brain of the chess engine
from controller import sendToRobot

import chess # Using this for now to test the chess engine, but will eventually be replaced with our own implementation
# Do pip install chess to use this library
PIECE_VALUES  = {
    "Pawn": 1,
    "Knight": 3,
    "Bishop": 3,
    "Rook": 5,
    "Queen": 9,
    "King": 1000
}

class ChessEngine:
    def __init__(self, board):
        self.board = chess.Board() # Change to board when hooking up our own board implementation

    def start(self):
        # Main loop for the chess engine
        while True:
            # Get the current state of the board
            current_state = self.board.get_state()

            # Determine the best move based on the current state
            best_move = self.calculate_best_move(current_state)

            # Send the best move to the robot controller
            sendToRobot(best_move)

    def calculate_best_move(self, state):
        # Placeholder for move calculation logic
        # This should implement your chess engine's algorithm to determine the best move
        return "e2e4"  # Example move (pawn from e2 to e4)
    
    