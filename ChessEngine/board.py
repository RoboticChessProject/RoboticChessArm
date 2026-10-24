# Holds the UI and board
import pygame

# Initialize Pygame
pygame.init()

# Defining board
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Chess Game")

#Colours
WHITE = (255, 255, 255)
BROWN = (139, 69, 19)
YELLOW = (255, 255, 0)

SQUARE_SIZE = 100 

###################

# Chess piece class
class ChessPiece():
    def __init__(self, color, pieceType, image):
        self.color = color
        self.pieceType = pieceType
        # Load the image for the piece based on its type and color
        self.image = pygame.image.load(image)
        self.image = pygame.transform.scale(self.image, (SQUARE_SIZE, SQUARE_SIZE))  # Scale image to fit square
        self.has_Moved = False

    def draw(self, x, y):
        # Draw the piece on the screen at the specified position
        screen.blit(self.image, (x, y)) 


#####################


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
            board[1][i] = ChessPiece("black", "pawn", "ChessImages/black_pawn.png")
            board[6][i] = ChessPiece("white", "pawn", "ChessImages/white_pawn.png")
        # Add other pieces (rooks, knights, bishops, queen, king) here

        # Black rooks
        board[0][0] = ChessPiece("black", "rook", "ChessImages/black_rook.png")
        board[0][7] = ChessPiece("black", "rook", "ChessImages/black_rook.png")

        # White rooks
        board[7][0] = ChessPiece("white", "rook", "ChessImages/white_rook.png")
        board[7][7] = ChessPiece("white", "rook", "ChessImages/white_rook.png")

        # Black knights
        board[0][1] = ChessPiece("black", "knight", "ChessImages/black_knight.png")
        board[0][6] = ChessPiece("black", "knight", "ChessImages/black_knight.png")

        # White knights
        board[7][1] = ChessPiece("white", "knight", "ChessImages/white_knight.png")
        board[7][6] = ChessPiece("white", "knight", "ChessImages/white_knight.png")

        # Black bishops
        board[0][2] = ChessPiece("black", "bishop", "ChessImages/black_bishop.png")
        board[0][5] = ChessPiece("black", "bishop", "ChessImages/black_bishop.png")

        # White bishops
        board[7][2] = ChessPiece("white", "bishop", "ChessImages/white_bishop.png")
        board[7][5] = ChessPiece("white", "bishop", "ChessImages/white_bishop.png")

        # Black queen and king
        board[0][3] = ChessPiece("black", "queen", "ChessImages/black_queen.png")
        board[0][4] = ChessPiece("black", "king", "ChessImages/black_king.png")

        # White queen and king
        board[7][3] = ChessPiece("white", "queen", "ChessImages/white_queen.png")
        board[7][4] = ChessPiece("white", "king", "ChessImages/white_king.png")


        return board

    def drawBoard(self):
        # Draw the chessboard and pieces
        colors = [pygame.Color("white"), pygame.Color("gray")]
        for row in range(8):
            for col in range(8):
                color = WHITE if (row + col) % 2 == 0 else BROWN
                pygame.draw.rect(screen, color, pygame.Rect(col * SQUARE_SIZE, row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))

        pygame.display.flip()
        
    def getValidMoves(self, piece, row, col):
        moves = []
        if piece.pieceType == "pawn":
            direction = -1 if piece.color == "white" else 1 # Moves up for white, down for black
            if 0 <= row + direction < 8 and self.board[row + direction][col] is None:
                moves.append((row + direction, col))
                if (piece.color == "white" and row == 6) or (piece.color == "black" and row == 1):
                    if self.board[row + 2 * direction][col] is None:
                        moves.append((row + 2 * direction, col))




class Player():
    def __init__(self, color):
        self.current_player_color = color
        self.selected_piece = None
        self.selected_piece_position = None


    

    
###################