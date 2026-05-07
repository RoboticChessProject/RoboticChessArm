# Holds the UI and board
import pygame

# Initialize Pygame
pygame.init()

# Defining board
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Chess Game")



# Chess piece class
class ChessPiece():
    def __init__(self, color, piece_type):
        self.color = color
        self.piece_type = piece_type
        # Load the image for the piece based on its type and color
        self.image = pygame.image.load(f"assets/{color}_{piece_type}.png")

    def draw(self, screen, x, y):
        screen.blit(self.image, (x, y))

# Chess board class
# Make any neccessary changes to the functions, don't know if they work yet
class ChessBoard():
    def __init__(self):
        self.board = self.create_board()

    def create_board(self):
        # Create an 8x8 board with pieces in starting positions
        board = [[None for _ in range(8)] for _ in range(8)]
        # Add pieces to the board (simplified for demonstration)
        for i in range(8):
            board[1][i] = ChessPiece("black", "pawn")
            board[6][i] = ChessPiece("white", "pawn")
        # Add other pieces (rooks, knights, bishops, queen, king) here
        return board

    def draw(self, screen):
        # Draw the chessboard and pieces
        colors = [pygame.Color("white"), pygame.Color("gray")]
        for row in range(8):
            for col in range(8):
                color = colors[(row + col) % 2]
                pygame.draw.rect(screen, color, (col * 100, row * 100, 100, 100))
                piece = self.board[row][col]
                if piece:
                    piece.draw(screen, col * 100, row * 100)