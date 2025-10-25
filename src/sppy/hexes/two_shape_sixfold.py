# reference p65 of Designa
# this is a modification of a tiling of hexagons and triangles
import math
from .hexes_to_patterns import reg_poly_corners

def find_midpoint(vector_1, vector_2):
    x_sum = vector_1[0] + vector_2[0]
    y_sum = vector_1[1] + vector_2[1]
    return (x_sum/2, y_sum/2)
# identify the seed point, or center of the first hex
# from this point create a hex
def central_hex_points(center):
    return reg_poly_corners(center, 50, 6, 0)
# get the midpoints of the sides of the hex

# points: list of 6 vectors, assumed to be a hexagon
# center: a vector central to those points
# offset: scalar value, pulling the midpoints toward the center 
def hex_to_star(points, center, offset):
    # todo: check that offset doesn't exceed magnitude from point to center
    star_points = []
    # sides, tuples of three vectors, index 1 is the midpoint
    sides = [] # I think there will be math that obsoletes this, but it will help get there
    if len(points) != 6:
        raise ValueError("hex_to_star: 6 vectors reqd")
    for i in range(6):
        star_points.append(points[i])
        p1 = points[i-1]
        p2 = points[i]
        mid = find_midpoint(p1, p2)
        slope = (mid[1] - center[1]) / (mid[0] - center[0])
        distance = math.sqrt((mid[0] - center[0])^2 + (mid[0] - center[0])^2)
        if not offset < distance:
            raise ValueError("cannot offset past center")
        # this is actually the pythageorean and I know C
        theta = math.atan(slope)
        offset_mid = (math.sin(theta) * offset, math.cos(theta) * offset)
        # HERE: pull mid toward center by the offset value
        star_points.append(offset_mid)
        sides.append((p1, offset_mid, p2))
    return star_points, sides
    # logically:
    # depth 1:
    # pull the midpoints toward the center, forming the "star"
    # for each side, rotate its adjacent side 180 degrees about their common point
    # collect each of these points, these are petals
    # depth 2:
    # copy the star by translating it point-to-opposite-point
        # take the difference of the point to its opposite
        # add this value to every point in the star
        # from these new points, create a star
    # for new stars, founding point already has petals
    # could use the founding point to prevent rework
    # could check if existing side is already in a petal, exponential checks / depth
# useful insights:
# each point is shared by exactly two petals and exactly two stars
# this is a modification of a tiling of hexagons and triangles