import pygame
import sys
import time

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tower of Hanoi")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 200, 0)
COLORS = [RED, BLUE, GREEN, (200, 100, 0), (100, 0, 200)]

# Game parameters
NUM_DISKS = 4
TOWER_WIDTH = 20
TOWER_HEIGHT = 200
BASE_Y = 580
TOWER_X = [150, 390, 630]

# Initialize towers
towers = [list(range(NUM_DISKS, 0, -1)), [], []]
selected_tower = None
move_count = 0
move_limit = None
difficulty_selected = False

def draw_text(text, size, x, y, color=BLACK):
    font = pygame.font.SysFont(None, size)
    rendered = font.render(text, True, color)
    screen.blit(rendered, (x, y))

def draw_towers():
    screen.fill(WHITE)
    for x in TOWER_X:
        pygame.draw.rect(screen, BLACK, (x, BASE_Y - TOWER_HEIGHT, TOWER_WIDTH, TOWER_HEIGHT))
    
    for tower_index, tower in enumerate(towers):
        for i, disk in enumerate(tower):
            disk_width = 40 + disk * 20
            disk_height = 20
            disk_x = TOWER_X[tower_index] - disk_width // 2 + TOWER_WIDTH // 2
            disk_y = BASE_Y - (i + 1) * disk_height
            color = COLORS[disk % len(COLORS)]
            pygame.draw.rect(screen, color, (disk_x, disk_y, disk_width, disk_height))

    draw_text(f"Moves: {move_count}", 36, WIDTH - 200, 20)
    if move_limit is not None:
        draw_text(f"Limit: {move_limit}", 36, WIDTH - 200, 60)

def get_tower_clicked(mouse_x):
    for i, x in enumerate(TOWER_X):
        if x - 50 < mouse_x < x + 50:
            return i
    return None

def is_valid_move(from_tower, to_tower):
    if not towers[from_tower]:
        return False
    if not towers[to_tower] or towers[from_tower][-1] < towers[to_tower][-1]:
        return True
    return False

def animate_move(from_tower, to_tower):
    disk = towers[from_tower][-1]
    disk_width = 40 + disk * 20
    disk_height = 20
    start_x = TOWER_X[from_tower] - disk_width // 2 + TOWER_WIDTH // 2
    end_x = TOWER_X[to_tower] - disk_width // 2 + TOWER_WIDTH // 2
    y = BASE_Y - (len(towers[from_tower])) * disk_height

    for x in range(start_x, end_x, int((end_x - start_x) / 20) or 1):
        draw_towers()
        pygame.draw.rect(screen, COLORS[disk % len(COLORS)], (x, y - 100, disk_width, disk_height))
        pygame.display.flip()
        pygame.time.delay(15)

# Game loop
running = True
game_over = False
while running:
    screen.fill(WHITE)

    # Difficulty selection screen
    if not difficulty_selected:
        draw_text("Choose Difficulty", 50, WIDTH // 2 - 150, 100)
        draw_text("1. Easy (Unlimited moves)", 36, WIDTH // 2 - 200, 200)
        draw_text("2. Medium (Limited but forgiving)", 36, WIDTH // 2 - 200, 250)
        draw_text("3. Hard (Must complete in minimum moves)", 36, WIDTH // 2 - 200, 300)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    move_limit = None
                    difficulty_selected = True
                elif event.key == pygame.K_2:
                    move_limit = int((2 ** NUM_DISKS - 1) * 1.5)
                    difficulty_selected = True
                elif event.key == pygame.K_3:
                    move_limit = 2 ** NUM_DISKS - 1
                    difficulty_selected = True
        continue

    draw_towers()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        elif event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            clicked_tower = get_tower_clicked(event.pos[0])
            if clicked_tower is not None:
                if selected_tower is None:
                    if towers[clicked_tower]:
                        selected_tower = clicked_tower
                else:
                    if is_valid_move(selected_tower, clicked_tower):
                        animate_move(selected_tower, clicked_tower)
                        disk = towers[selected_tower].pop()
                        towers[clicked_tower].append(disk)
                        move_count += 1
                    selected_tower = None
    
    # Check win condition
    if len(towers[2]) == NUM_DISKS and not game_over:
        game_over = True
        draw_text("You Won!", 50, WIDTH // 2 - 100, 50, (0, 150, 0))
    
    # Check move limit (for Medium/Hard)
    if move_limit is not None and move_count > move_limit and not game_over:
        game_over = True
        draw_text("You Lost! Out of Moves!", 50, WIDTH // 2 - 180, 50, (200, 0, 0))
    
    pygame.display.flip()

pygame.quit()
sys.exit()
