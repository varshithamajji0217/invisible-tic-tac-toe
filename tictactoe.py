import pygame
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 600
ROWS, COLS = 3, 3
CELL_SIZE = WIDTH // COLS
LINE_COLOR = (0, 0, 0)
BG_COLOR = (255, 255, 255)

# Colors
HIDDEN_COLOR = (200, 200, 200)
X_COLOR = (255, 0, 0)
O_COLOR = (0, 0, 255)

# Create screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Invisible Tic Tac Toe")

# Fonts
font = pygame.font.SysFont("Arial", 80)
small_font = pygame.font.SysFont("Arial", 40)

# Game state
board = [["" for _ in range(COLS)] for _ in range(ROWS)]
current_player = "X"
game_over = False
reveal = False

def draw_board():
    screen.fill(BG_COLOR)
    
    # Draw grid
    for r in range(1, ROWS):
        pygame.draw.line(screen, LINE_COLOR, (0, r * CELL_SIZE), (WIDTH, r * CELL_SIZE), 4)
    for c in range(1, COLS):
        pygame.draw.line(screen, LINE_COLOR, (c * CELL_SIZE, 0), (c * CELL_SIZE, HEIGHT), 4)

    # Draw cells
    for r in range(ROWS):
        for c in range(COLS):
            rect = pygame.Rect(c * CELL_SIZE, r * CELL_SIZE, CELL_SIZE, CELL_SIZE)
            if reveal or game_over:  # Show marks only after reveal
                if board[r][c] == "X":
                    text = font.render("X", True, X_COLOR)
                    screen.blit(text, text.get_rect(center=rect.center))
                elif board[r][c] == "O":
                    text = font.render("O", True, O_COLOR)
                    screen.blit(text, text.get_rect(center=rect.center))
            else:
                pygame.draw.rect(screen, HIDDEN_COLOR, rect)

def check_winner():
    # Rows
    for r in range(ROWS):
        if board[r][0] == board[r][1] == board[r][2] != "":
            return board[r][0]
    # Cols
    for c in range(COLS):
        if board[0][c] == board[1][c] == board[2][c] != "":
            return board[0][c]
    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] != "":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != "":
        return board[0][2]
    return None

def check_draw():
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] == "":
                return False
    return True

# Game loop
clock = pygame.time.Clock()
running = True
winner = None

while running:
    clock.tick(30)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if not game_over and event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            row, col = y // CELL_SIZE, x // CELL_SIZE

            if board[row][col] == "":
                board[row][col] = current_player
                winner = check_winner()
                if winner or check_draw():
                    game_over = True
                else:
                    current_player = "O" if current_player == "X" else "X"

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:  # Reveal board
                reveal = True
            if event.key == pygame.K_n:  # New game
                board = [["" for _ in range(COLS)] for _ in range(ROWS)]
                current_player = "X"
                game_over = False
                reveal = False
                winner = None

    draw_board()

    if game_over:
        msg = f"Winner: {winner}" if winner else "It's a Draw!"
        text = small_font.render(msg + " | Press R to Reveal", True, (0, 150, 0))
        screen.blit(text, (20, HEIGHT - 50))

    pygame.display.flip()

pygame.quit()
sys.exit()
