import pygame
import math
import sys
import time


from hexes.hexes_to_patterns import (
    draw_grid
)

# --- CONFIGURATION ---
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
SCREEN_CENTER = (SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
HEX_SIZE = 30
GRID_COLS, GRID_ROWS = 12, 10
BACKGROUND_COLOR = (10, 10, 20)
NOISE_SCALE = 0.1
TIME_SCALE = 0.5


# --- INIT ---
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
start_time = time.time()


# --- MAIN LOOP ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    t = time.time() - start_time
    screen.fill(BACKGROUND_COLOR)
    # draw_pattern(screen, SCREEN_CENTER)
    draw_grid(screen, SCREEN_CENTER, 50, 7, 7)

    pygame.display.flip()
    clock.tick(60)