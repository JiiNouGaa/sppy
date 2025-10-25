import pygame
import math
import sys
from noise import pnoise2
import time

# --- CONFIGURATION ---
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
HEX_SIZE = 30
GRID_COLS, GRID_ROWS = 12, 10
BACKGROUND_COLOR = (10, 10, 20)
NOISE_SCALE = 0.1
TIME_SCALE = 0.5
ROTATION_AMPLITUDE = 2 * math.pi  # max rotation in radians per second

# --- INIT ---
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
start_time = time.time()

# --- UTILS ---
def hex_corner(center, size, angle_offset, i):
    angle_deg = 60 * i - 30 + math.degrees(angle_offset)
    angle_rad = math.radians(angle_deg)
    return (
        center[0] + size * math.cos(angle_rad),
        center[1] + size * math.sin(angle_rad),
    )

def create_rotated_hex(center, size, angle_offset):
    return [hex_corner(center, size, angle_offset, i) for i in range(6)]

def draw_hex_grid(surface, cols, rows, size, t):
    width = size * math.sqrt(3)
    height = size * 2
    vert_spacing = height * 0.75
    horiz_spacing = width

    for row in range(rows):
        for col in range(cols):
            x = col * horiz_spacing
            y = row * vert_spacing
            if row % 2 == 1:
                x += horiz_spacing / 2

            # Perlin noise-based rotation speed
            noise_val = pnoise2(col * NOISE_SCALE, row * NOISE_SCALE)
            angle = noise_val * ROTATION_AMPLITUDE * t * TIME_SCALE
            points = create_rotated_hex((x, y), size, angle)

            # Color varies with angle
            color_value = int((math.sin(angle) + 1) * 127.5)
            color = (color_value, 180, 220)
            pygame.draw.polygon(surface, color, points)
            pygame.draw.polygon(surface, (40, 40, 60), points, 1)

# --- MAIN LOOP ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    t = time.time() - start_time
    screen.fill(BACKGROUND_COLOR)
    draw_hex_grid(screen, GRID_COLS, GRID_ROWS, HEX_SIZE, t)

    pygame.display.flip()
    clock.tick(60)
