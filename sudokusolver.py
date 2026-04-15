import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 540, 620
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sudoku Playable + Solver")

FONT = pygame.font.SysFont("comicsans", 40)
SMALL_FONT = pygame.font.SysFont("comicsans", 25)

# Boards
EASY = [
    [5,3,0,0,7,0,0,0,0],
    [6,0,0,1,9,5,0,0,0],
    [0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],
    [4,0,0,8,0,3,0,0,1],
    [7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],
    [0,0,0,4,1,9,0,0,5],
    [0,0,0,0,8,0,0,7,9]
]

MEDIUM = [
    [0,0,0,2,6,0,7,0,1],
    [6,8,0,0,7,0,0,9,0],
    [1,9,0,0,0,4,5,0,0],
    [8,2,0,1,0,0,0,4,0],
    [0,0,4,6,0,2,9,0,0],
    [0,5,0,0,0,3,0,2,8],
    [0,0,9,3,0,0,0,7,4],
    [0,4,0,0,5,0,0,3,6],
    [7,0,3,0,1,8,0,0,0]
]

HARD = [
    [0,0,0,0,0,0,0,1,2],
    [0,0,0,0,0,7,0,0,0],
    [0,0,1,0,9,0,0,0,0],
    [0,0,0,0,0,0,3,0,0],
    [0,0,0,5,0,9,0,0,0],
    [0,0,4,0,0,0,0,0,0],
    [0,0,0,0,7,0,5,0,0],
    [0,0,0,1,0,0,0,0,0],
    [9,2,0,0,0,0,0,0,0]
]

CELL_SIZE = WIDTH // 9

selected = None
board = [row[:] for row in EASY]
original = [row[:] for row in EASY]

# ---------- Solver ----------

def find_empty(b):
    for i in range(9):
        for j in range(9):
            if b[i][j] == 0:
                return (i, j)
    return None


def valid(b, num, pos):
    for j in range(9):
        if b[pos[0]][j] == num and pos[1] != j:
            return False

    for i in range(9):
        if b[i][pos[1]] == num and pos[0] != i:
            return False

    box_x = pos[1] // 3
    box_y = pos[0] // 3
    for i in range(box_y*3, box_y*3 + 3):
        for j in range(box_x*3, box_x*3 + 3):
            if b[i][j] == num and (i, j) != pos:
                return False

    return True


def solve(b):
    find = find_empty(b)
    if not find:
        return True
    row, col = find

    for num in range(1, 10):
        if valid(b, num, (row, col)):
            b[row][col] = num
            if solve(b):
                return True
            b[row][col] = 0
    return False

# ---------- Drawing ----------

def draw():
    WIN.fill((255,255,255))

    for i in range(9):
        for j in range(9):
            if board[i][j] != 0:
                color = (0,0,0) if original[i][j] != 0 else (0,0,255)
                text = FONT.render(str(board[i][j]), True, color)
                WIN.blit(text, (j*CELL_SIZE+15, i*CELL_SIZE+5))

    for i in range(10):
        thick = 4 if i % 3 == 0 else 1
        pygame.draw.line(WIN, (0,0,0), (0, i*CELL_SIZE), (WIDTH, i*CELL_SIZE), thick)
        pygame.draw.line(WIN, (0,0,0), (i*CELL_SIZE, 0), (i*CELL_SIZE, WIDTH), thick)

    if selected:
        pygame.draw.rect(WIN, (255,0,0), (selected[1]*CELL_SIZE, selected[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE), 3)

    WIN.blit(SMALL_FONT.render("E", True, (0,0,0)), (30, 560))
    WIN.blit(SMALL_FONT.render("M", True, (0,0,0)), (120, 560))
    WIN.blit(SMALL_FONT.render("H", True, (0,0,0)), (210, 560))
    WIN.blit(SMALL_FONT.render("S: Solve", True, (0,0,0)), (320, 560))

    pygame.display.update()

# ---------- Main ----------

def main():
    global selected, board, original

    clock = pygame.time.Clock()
    running = True

    while running:
        clock.tick(30)  # FIX: keeps window alive
        draw()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                if y < 540:
                    selected = (y // CELL_SIZE, x // CELL_SIZE)

            if event.type == pygame.KEYDOWN:
                if selected and original[selected[0]][selected[1]] == 0:
                    if event.unicode.isdigit() and event.unicode != '0':
                        num = int(event.unicode)
                        if valid(board, num, selected):
                            board[selected[0]][selected[1]] = num

                    if event.key == pygame.K_BACKSPACE:
                        board[selected[0]][selected[1]] = 0

                if event.key == pygame.K_e:
                    board = [row[:] for row in EASY]
                    original = [row[:] for row in EASY]
                if event.key == pygame.K_m:
                    board = [row[:] for row in MEDIUM]
                    original = [row[:] for row in MEDIUM]
                if event.key == pygame.K_h:
                    board = [row[:] for row in HARD]
                    original = [row[:] for row in HARD]

                if event.key == pygame.K_s:
                    solve(board)


if __name__ == "__main__":
    main()