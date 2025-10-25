import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

def hex_corner(center, size, i):
    angle_deg = 60 * i - 30
    angle_rad = np.radians(angle_deg)
    return (center[0] + size * np.cos(angle_rad),
            center[1] + size * np.sin(angle_rad))

def create_hexagon(center, size):
    return patches.Polygon([hex_corner(center, size, i) for i in range(6)], closed=True)

def draw_hex_tiling(ax, cols, rows, size):
    dx = size * 3**0.5  # width of hexagon
    dy = size * 1.5     # vertical spacing

    for row in range(rows):
        for col in range(cols):
            x = col * dx
            if row % 2 == 1:
                x += dx / 2  # staggered
            y = row * dy
            hex_patch = create_hexagon((x, y), size)
            hex_patch.set_edgecolor('black')
            hex_patch.set_facecolor('white')
            ax.add_patch(hex_patch)

fig, ax = plt.subplots(figsize=(8, 6))
draw_hex_tiling(ax, cols=10, rows=10, size=0.5)
ax.set_aspect('equal')
ax.set_xlim(-1, 10)
ax.set_ylim(-1, 10)
plt.axis('off')
plt.show()
