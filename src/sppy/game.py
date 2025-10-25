import pygame
import math
import sys

# --- CONFIGURATION ---
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
HEX_SIZE = 30  # distance from center to corner
GRID_COLS = 20
GRID_ROWS = 18
BACKGROUND_COLOR = (10, 10, 20)

# --- HEXAGON UTILS ---
def hex_corner(center, size, i):
    angle_deg = 60 * i - 30
    angle_rad = math.radians(angle_deg)
    return (center[0] + size * math.cos(angle_rad),
            center[1] + size * math.sin(angle_rad))

def create_hexagon_points(center, size):
    return [hex_corner(center, size, i) for i in range(6)]

def draw_hex_grid(surface, cols, rows, size):
    width = size * math.sqrt(3)
    height = size * 2
    vert_spacing = height * 0.75
    horiz_spacing = width

    for row in range(rows):
        for col in range(cols):
            x = col * horiz_spacing
            y = row * vert_spacing
            if row % 2 == 1:
                x += horiz_spacing / 2  # staggered row
            points = create_hexagon_points((x, y), size)
            color = (50 + int(x) % 205, 50 + int(y) % 205, 150)  # generative color
            pygame.draw.polygon(surface, color, points, 0)
            pygame.draw.polygon(surface, (30, 30, 30), points, 1)

# --- MAIN LOOP ---
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(BACKGROUND_COLOR)
    draw_hex_grid(screen, GRID_COLS, GRID_ROWS, HEX_SIZE)

    pygame.display.flip()
    clock.tick(60)
