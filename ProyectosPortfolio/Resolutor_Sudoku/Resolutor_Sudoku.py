import pygame
import time

# Inicializa Pygame
pygame.init()

# Dimensiones de la ventana
WIDTH = 540
HEIGHT = 540
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku Solver")

# Colores (formato RGB)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREY = (200, 200, 200)
BLUE = (0, 0, 255)

# Tablero de Sudoku (0 representa espacios vacíos)
board = [
    [7, 8, 0, 4, 0, 0, 1, 2, 0],
    [6, 0, 0, 0, 7, 5, 0, 0, 9],
    [0, 0, 0, 6, 0, 1, 0, 7, 8],
    [0, 0, 7, 0, 4, 0, 2, 6, 0],
    [0, 0, 1, 0, 5, 0, 9, 3, 0],
    [9, 0, 4, 0, 6, 0, 0, 0, 5],
    [0, 7, 0, 3, 0, 0, 0, 1, 2],
    [1, 2, 0, 0, 0, 7, 4, 0, 0],
    [0, 4, 9, 2, 0, 6, 0, 0, 7]
]

# Funcion que dibuja la cuadricula del Sudoku
def draw_grid(win):
    block_size = WIDTH // 9
    for i in range(10):
        line_width = 3 if i % 3 == 0 else 1
        pygame.draw.line(win, BLACK, (0, i * block_size), (WIDTH, i * block_size), line_width)
        pygame.draw.line(win, BLACK, (i * block_size, 0), (i * block_size, HEIGHT), line_width)

# Dibujar numeros actuales en tablero 
def draw_numbers(win, board):
    font = pygame.font.SysFont("comicsans", 40)
    block_size = WIDTH // 9
    for i in range(9):
        for j in range(9):
            if board[i][j] != 0:
                text = font.render(str(board[i][j]), True, BLACK)
                win.blit(text, (j * block_size + 20, i * block_size + 10))

# Validar si es correcto colocar un numero segun la posicion
def is_valid(board, num, pos):
    # Fila
    for i in range(9):
        if board[pos[0]][i] == num and pos[1] != i:
            return False
    # Columna
    for i in range(9):
        if board[i][pos[1]] == num and pos[0] != i:
            return False
    # Cuadro 3x3
    box_x = pos[1] // 3
    box_y = pos[0] // 3
    for i in range(box_y * 3, box_y * 3 + 3):
        for j in range(box_x * 3, box_x * 3 + 3):
            if board[i][j] == num and (i, j) != pos:
                return False
    return True

# Funcion para encontrar la siguiente celda vacia
def find_empty(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None

# Redibuja el contenido de la ventana 
def redraw_window(win, board):
    win.fill(WHITE)
    draw_grid(win)
    draw_numbers(win, board)
    pygame.display.update()

# Funcion recursiva para resolver Sudoku
def solve(board):
    empty = find_empty(board)
    if not empty:
        return True
    row, col = empty

    for i in range(1, 10):
        if is_valid(board, i, (row, col)):
            board[row][col] = i
            redraw_window(WIN, board)
            pygame.time.delay(50)  # Pausa para visualización
            if solve(board):
                return True
            board[row][col] = 0
            redraw_window(WIN, board)
            pygame.time.delay(50)

    return False

# Funcion principal del juego 
def main():
    run = True
    redraw_window(WIN, board) # Muestra tablero
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    solve(board)
        pygame.display.update() # Actualiza ventana constantemente

    pygame.quit()

# Llamar afuncion principal 
main()
