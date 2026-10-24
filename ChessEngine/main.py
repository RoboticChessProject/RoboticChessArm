# Main file for engine
# Sets up board, connects engine, etc.

import pygame
from board import ChessBoard
from chessEngine import ChessEngine


def main():
    print("Welcome to the Chess Engine!")

    chess_board = ChessBoard()

    chess_board.create_board()
    chess_board.drawBoard()

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()
    
    # Set up board and engine here
    # For example:
    # board = Board()
    # engine = ChessEngine(board)
    # engine.start()


if __name__ == "__main__":
    main()

    