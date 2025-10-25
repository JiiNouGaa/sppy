import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.colors as mcolors
from matplotlib.animation import FuncAnimation
import numpy as np

def hex_corner(center, size, i):
    angle_deg = 60 * i - 30
    angle_rad = np.radians(angle_deg)
    return (center[0] + size * np.cos(angle_rad),
            center[1] + size * np.sin(angle_rad))

def create_hexagon(center, size):
    return patches.Polygon([hex_corner(center, size, i) for i in range(6)], closed=True)

def generate_hex_grid(cols, rows, size):
    dx = size * 3**0.5
    dy = size * 1.5
    patches_list = []
    centers = []

    for row in range(rows):
        for col in range(cols):
            x = col * dx
            if row % 2 == 1:
                x += dx / 2
            y = row * dy
            center = (x, y)
            hex_patch = create_hexagon(center, size)
            hex_patch.set_edgecolor('black')
            patches_list.append(hex_patch)
            centers.append(center)
    return patches_list, centers

fig, ax = plt.subplots(figsize=(8, 6))
cols, rows, size = 10, 10, 0.5
hexes, centers = generate_hex_grid(cols, rows, size)
for hex_patch in hexes:
    ax.add_patch(hex_patch)

ax.set_aspect('equal')
ax.set_xlim(-1, cols * size * 2)
ax.set_ylim(-1, rows * size * 2)
plt.axis('off')

def update(frame):
    for hex_patch, center in zip(hexes, centers):
        # Animate color using sine wave + frame
        cx, cy = center
        hue = (np.sin(cx * 0.5 + frame * 0.1) + np.cos(cy * 0.5 + frame * 0.1)) * 0.5 + 0.5
        color = mcolors.hsv_to_rgb((hue, 1, 1))
        hex_patch.set_facecolor(color)
    return hexes

ani = FuncAnimation(fig, update, frames=200, interval=50, blit=False)
plt.show()
