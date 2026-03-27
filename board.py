class CheckersBoard:
    def __init__(self):
        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.setup_board()  

    def setup_board(self):
        # Set up the initial pieces on the board
        for row in range(3):
            for col in range(row % 2, 8, 2):
                self.board[row][col] = 'B'  # Black pieces
        for row in range(5, 8):
            for col in range(row % 2, 8, 2):
                self.board[row][col] = 'R'  # Red pieces

    def display(self):
        for row in self.board:
            print(' '.join(['.' if piece is None else piece for piece in row]))

    def move_piece(self, start, end):
        # Move a piece from start to end position
        piece = self.board[start[0]][start[1]]
        self.board[start[0]][start[1]] = None
        self.board[end[0]][end[1]] = piece

    def valid_move(self, start, end):
        # Implement the logic to check if a move is valid
        # For simplicity, this is a placeholder.
        return True

    def is_winner(self):
        # Check if there is a winner
        # For simplicity, this is a placeholder.
        return None
