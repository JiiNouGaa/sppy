# goal: explore logic that can make patterns
import pyglet
from pyglet import gl
import math
import sys
import time

from geometry.plane import (
    reg_poly_corners,
    get_point,
    find_midpoint,
    ant_lerp
)

# from .two_shape_sixfold import (
#     hex_to_star,
#     central_hex_points
# )


def hex_to_star(points, center, offset):
    # todo: check that offset doesn't exceed magnitude from point to center
    star_points = []
    # sides, tuples of three vectors, index 1 is the midpoint
    sides = [] # I think there will be math that obsoletes this, but it will help get there
    if len(points) != 6:
        raise ValueError("hex_to_star: 6 vectors reqd")
    for i in range(6):
        star_points.append(points[i-1])
        p1 = points[i-1]
        p2 = points[i]
        mid = find_midpoint(p1, p2)
        off_mid = ant_lerp(center, mid, 70)
        star_points.append(off_mid)
        sides.append((p1, off_mid, p2))
    return star_points, sides

# radius of circle enclosing the hex
def draw_pattern(batch, center, radius):
    """Draw a pattern using pyglet shapes.

    Args:
        batch: pyglet.graphics.Batch to add shapes to
        center: tuple (x, y) center point
        radius: radius of the enclosing circle

    Returns:
        list of pyglet shapes that were created
    """
    color = (0, 180, 220, 255)
    color_2 = (200, 180, 100, 255)

    hex_points = reg_poly_corners(center, radius, 6, 0)
    star_points, sides = hex_to_star(hex_points, center, 50)

    # Convert points to flat vertex list for pyglet
    hex_vertices = []
    for point in hex_points:
        hex_vertices.extend([point[0], point[1]])

    star_vertices = []
    for point in star_points:
        star_vertices.extend([point[0], point[1]])

    # Create shapes and add to batch
    shapes = []

    # Draw hex polygon
    hex_shape = pyglet.shapes.Polygon(*hex_vertices, color=color[:3], batch=batch)
    shapes.append(hex_shape)

    # Draw star polygon
    star_shape = pyglet.shapes.Polygon(*star_vertices, color=color_2[:3], batch=batch)
    shapes.append(star_shape)

    return shapes

def draw_grid(surface, center, size, cols=1, rows=1):
    grid_offset = 2 * size * math.cos(math.radians(30))
    row_start = center
    row_start = (
        center[0] - (cols * grid_offset / 2),
        center[1] - (rows * grid_offset / 2)
    )
    for row in range(rows):
        parity = row % 2
        # value originally based on center
        # point = center
        current_col_point = row_start
        for col in range(cols): 
            draw_pattern(surface, current_col_point, size)
            current_col_point = get_point(current_col_point, grid_offset, 0)
        row_start = get_point(row_start, grid_offset, 60 + 60 * parity) 

    # draw_pattern(surface, center, size)
    # point_2 = get_point(center, grid_offset, 0)
    # point_3 = get_point(point_2, grid_offset, 0)
    # draw_pattern(surface, point_2, size)
    # draw_pattern(surface, point_3, size)

