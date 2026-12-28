"""Handed YAM offset mounting plate in the stock finger coordinate system (mm)."""

from math import cos, degrees, radians, tan

import build123d as bd

ORIGIN = (47.0, -220.578844631, 472.444388372)
HEIGHT = 68
NOSE_HEIGHT = 12
LENGTH = 69.342598646  # nose to inside face of mounting plate
WIDTH = 23.723453770
PLATE = 5
STEP_DEPTH = 1.5
STEP_HEIGHT = 21.5
PAD = 1
WEB = 4.5
FLANGE = 4
BREAK_Y = 16.346346377
BEND_R = 30
BEND = radians(2.496377934)
TAPER = radians(10)
FLARE = radians(21)
NOSE_WIDTH = 3.5
SLOPE = (HEIGHT - NOSE_HEIGHT) / LENGTH
ROOF_SCALE = (1 + SLOPE**2)**0.5
BORE_D = 4.2
BORE_X = 17.611726885
BORE_PITCH = 21
KEY_X = 10.6
KEY_WIDTH, KEY_HEIGHT, KEY_LENGTH = 4, 19, 5
RIB_R = 1.5
# Height, angle to the length axis, centre of the round edge at the plate.
RIBS = ((14.198196, 17.5, 19.935620), (36.3, 32.5, 19.729881))


def wall_x(y, depth=0):
    """Straight continuation after the tangent bend, offset normal to the wall."""
    return PAD + BEND_R + (y - BREAK_Y) * tan(BEND) - (BEND_R - depth) / cos(BEND)


def wall_path(depth, end_y):
    radius = BEND_R - depth
    centre = (PAD + BEND_R, BREAK_Y)
    arc = bd.CenterArc(centre, radius, 180, -degrees(BEND))
    return (bd.Line((PAD + depth, 0), arc @ 0) + arc
            + bd.Line(arc @ 1, (wall_x(end_y, depth), end_y)))


def roof(limit, inset=0):
    """Half-space below the sloped roof, inset perpendicular to its plane."""
    z = NOSE_HEIGHT - inset * ROOF_SCALE
    profile = bd.Plane.YZ * bd.Polygon(
        (0, -1), (limit, -1), (limit, z + limit * SLOPE), (0, z), align=None
    )
    return bd.extrude(profile, amount=WIDTH + 2)


def near(part, point):
    return min(part.edges(), key=lambda e: e.distance_to(point))


def blank(left):
    back = LENGTH + PLATE
    # The flank has two tapers joined by an R30 arc in plan.
    knee_y = (NOSE_WIDTH - WIDTH + LENGTH * tan(FLARE)) / (tan(FLARE) - tan(TAPER))
    knee = (NOSE_WIDTH + knee_y * tan(TAPER), knee_y)
    inner = wall_path(0, back)
    loop = inner + bd.Polyline(inner @ 1, (WIDTH, back), (WIDTH, LENGTH),
                               knee, (NOSE_WIDTH, 0), inner @ 0)
    outline = bd.make_face(loop)
    outline = bd.fillet(min(outline.vertices(), key=lambda v: v.distance_to((*knee, 0))), 30)
    frame = bd.extrude(outline, amount=HEIGHT) & roof(back + 1)
    z = 0 if left else HEIGHT - STEP_HEIGHT
    frame -= bd.Pos(0, back - STEP_DEPTH, z) * bd.Box(
        WIDTH + 1, STEP_DEPTH + 1, STEP_HEIGHT, align=bd.Align.MIN)
    frame = bd.fillet([near(frame, (WIDTH, LENGTH + 2, h)) for h in (0, HEIGHT)], 6)
    frame = bd.fillet(near(frame, (2, 0, NOSE_HEIGHT)), 3)
    # Round all three edges meeting at the outer nose corner together.
    frame = bd.fillet([near(frame, p) for p in (
        (2, 0, 0), (NOSE_WIDTH, 0, 6), (NOSE_WIDTH + 15 * tan(TAPER), 15, 0))], 2)
    shoulder = STEP_HEIGHT if left else HEIGHT - STEP_HEIGHT
    mid = back - STEP_DEPTH / 2
    frame = bd.fillet([near(frame, (x, mid, shoulder)) for x in (wall_x(mid), WIDTH)], 3)
    frame = bd.fillet([near(frame, (11, LENGTH, HEIGHT)),
                       near(frame, (wall_x(LENGTH + 1), LENGTH + 1, HEIGHT))], 1)
    short = back - STEP_DEPTH
    low = 0 if left else HEIGHT
    return bd.fillet([near(frame, p) for p in (
        (PAD, 7, 0), (11, back, HEIGHT - low), (11, short, low),
        (wall_x(short), short, (low + shoulder) / 2))], .5)


def recess():
    path = wall_path(WEB, LENGTH)
    loop = path + bd.Polyline(path @ 1, (WIDTH + 1, LENGTH), (WIDTH + 1, 0), path @ 0)
    tool = bd.extrude(bd.make_face(loop), amount=HEIGHT).translate((0, 0, FLANGE))
    tool = tool & roof(LENGTH, FLANGE)
    tool = bd.fillet(near(tool, (15, LENGTH, FLANGE)), 3)
    tool = bd.fillet(near(tool, (15, LENGTH, HEIGHT - FLANGE * ROOF_SCALE)), 2)
    return bd.fillet(near(tool, (wall_x(LENGTH, WEB), LENGTH, 25)), 1)


def rib(z, angle, x):
    """Triangular gusset with a half-round free edge tangent to both faces."""
    slope = tan(radians(angle))
    start = (wall_x(0, WEB) - x + LENGTH * slope) / (slope - tan(BEND))
    # Extend into the web so the cylindrical end dies inside it.
    y0 = start - 2 / (slope - tan(BEND))
    x0 = x + (y0 - LENGTH) * slope
    outline = bd.Polygon((x0, y0), (x, LENGTH), (wall_x(LENGTH, WEB) - 2, LENGTH), align=None)
    gusset = bd.extrude(outline, amount=2 * RIB_R).translate((0, 0, z - RIB_R))
    axis = bd.Plane(origin=(x0, y0, z), z_dir=(slope, 1, 0))
    edge = bd.Solid.make_cylinder(RIB_R, (LENGTH - y0) / cos(radians(angle)) + 1, axis)
    return gusset + edge


def carrier(left):
    frame = blank(left) - recess()
    frame = bd.fillet(near(frame, (WIDTH, LENGTH, HEIGHT / 2)), .8)
    for z, angle, x in RIBS:
        frame += rib(z, angle, x)
        y = LENGTH - 9
        frame = bd.fillet([near(frame, (wall_x(y, WEB), y, z + dz))
                           for dz in (-RIB_R, RIB_R)], .5)
    # Only the mounting pattern reverses in height. The gussets do not.
    hand = 1 if left else -1
    for offset in (-BORE_PITCH / 2, BORE_PITCH / 2):
        z = HEIGHT / 2 + hand * 2.3 + offset
        frame -= bd.Solid.make_cylinder(BORE_D / 2, PLATE + 2,
                                        bd.Plane(origin=(BORE_X, LENGTH - 1, z), z_dir=(0, 1, 0)))
    key_plane = bd.Plane(origin=(KEY_X, LENGTH + PLATE, HEIGHT / 2 + hand * 1.2),
                         x_dir=(1, 0, 0), z_dir=(0, 1, 0))
    key = bd.extrude(key_plane * bd.RectangleRounded(KEY_WIDTH, KEY_HEIGHT, 1), amount=KEY_LENGTH)
    key = bd.chamfer(key.faces().sort_by(bd.Axis.Y)[-1].edges(), .6)
    return frame + key


def plate(left):
    # Blend the stock shoulder and ribs before cutting at the screw seats.
    cut = bd.Plane(origin=(0, LENGTH, 0), z_dir=(0, 1, 0))
    return bd.split(carrier(left), bisect_by=cut, keep=bd.Keep.TOP)
