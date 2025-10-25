import math

# get a grid of hexes
def get_degrees_at_ray(sides, angle_offset):
    return [60 * i - 30 + math.degrees(angle_offset) for i in range(sides)]

def get_point(point, length, angle):
    angle_rad = math.radians(angle)
    return (
        point[0] + length * math.cos(angle_rad),
        point[1] + length * math.sin(angle_rad),
    )

def reg_poly_corners(center, size, sides, angle_offset=0):
    spokes = get_degrees_at_ray(sides, angle_offset)
    return [get_point(center, size, deg) for deg in spokes]

# transform hexes
# get midpoints
def find_midpoint(vector_1, vector_2):
    x_sum = vector_1[0] + vector_2[0]
    y_sum = vector_1[1] + vector_2[1]
    return (x_sum/2, y_sum/2)
# move midpoints
# points: list of 6 vectors, assumed to be a hexagon
# center: a vector central to those points
# offset: scalar value, pulling the midpoints toward the center
def ant_lerp(p1, p2, percent):
    # find angle
    delta_y = (p1[1] - p2[1])
    delta_x = (p1[0] - p2[0])
    theta = math.atan2(delta_y, delta_x)
    # find magnitude
    distance = math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)
    offset = distance * (percent / 100)
    return (
        p1[0] - (math.cos(theta) * offset),
        p1[1] - (math.sin(theta) * offset)
    )