import pygame
import math
import sys
from noise import pnoise2
import time

# --- CONFIGURATION ---
SCREEN_WIDTH, SCREEN_HEIGHT = 800, 600
SCREEN_CENTER = (SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
HEX_SIZE = 30
GRID_COLS, GRID_ROWS = 12, 10
BACKGROUND_COLOR = (10, 10, 20)
NOISE_SCALE = 0.1
TIME_SCALE = 0.5
R_AMP = 2 * math.pi  # max rotation in radians per second
RADIUS = 3

# --- INIT ---
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
start_time = time.time()


draw_mapper = {
    "circle": lambda surface, color, center, radius: pygame.draw.circle(surface,color,center,radius)
}



class ObjManager():
    def __init__(self, screen):
        self.screen = screen
        self.objects = []
        # could house schemas for these that validate during error catching

    def add_obj(self, type, color, position, shape):
        self.objects.append({
            "type": type,
            "color": color,
            "position": position, # either a tuple or a function of time
            "shape": shape # whatever location data is needed to draw the obj
        })
    
    def render(self, t):
        for obj in self.objects:
            pos = obj.get("position")
            if type(pos) != tuple:
                pos = pos(t)
            draw_mapper[obj.get("type")](
                self.screen,
                obj.get("color"),
                pos,
                obj.get("shape")
            )

manager = ObjManager(screen)
manager.add_obj(
    "circle",
    "yellow",
    SCREEN_CENTER,
    40
)
manager.add_obj(
    "circle",
    "blue",
    lambda t: (math.cos(R_AMP * t * TIME_SCALE),math.sin(R_AMP * t * TIME_SCALE)),
    10
)
# I need to properly create the angle to feed the cos function.

# --- MAIN LOOP ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    t = time.time() - start_time
    screen.fill(BACKGROUND_COLOR)
    manager.render(t)

    pygame.display.flip()
    clock.tick(60)
