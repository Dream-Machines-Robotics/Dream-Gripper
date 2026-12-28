"""Dream Gripper v1 arm reconstructed from the TRLC backbone STLs (mm).

+X runs from the mounting plate to the tip. The insert faces -Y.
"""

import build123d as bd

SPAN = 13
MID = SPAN / 2
ROOT_DEPTH = 20
ROOT_RUN = 15
TIP_X = 86
TIP_Y = -25
TIP_DEPTH = 2
TIP_SPAN = 2
TAPER_START = 61
SLOT_WIDTH = 3
SLOTS = ((26, 34), (46, 54), (62.5, 67.5))
FORK_WIDTH = 5
FORK_START = 5
FORK_END = 47.52792


def spine_y(x):
    return (TIP_Y + TIP_DEPTH) * (x - ROOT_RUN) / (TIP_X - ROOT_RUN)


def arm_outline():
    """XY silhouette: R5 heel, long curved waist and concave nose relief."""
    heel = (21.897963, -17.255093)
    waist = (26.884724, -14.123920)
    bend = (47.534977, -15.549603)
    neck = (TAPER_START, spine_y(TAPER_START) - 3)
    lip = (TIP_X - 4.041214, spine_y(TIP_X - 4.041214) - 3)
    tip = (TIP_X, TIP_Y)
    loop = (
        bd.Polyline((0, 0), (0, -ROOT_DEPTH), (ROOT_RUN, -ROOT_DEPTH),
                    (20, -22), heel)
        + bd.ThreePointArc(heel, (23.250637, -15.346703), waist)
        + bd.Line(waist, bend)
        + bd.ThreePointArc(bend, (55.675068, -16.624762), neck)
        + bd.Line(neck, lip)
        + bd.ThreePointArc(lip, (TIP_X - 1.830544, TIP_Y + .298122), tip)
        + bd.Polyline(tip, (TIP_X, TIP_Y + TIP_DEPTH), (ROOT_RUN, 0), (0, 0))
    )
    return bd.extrude(bd.make_face(loop), amount=SPAN)


def nose_envelope():
    """Symmetric XZ taper. Stations are fractions of the run and span reduction."""
    stations = ((0, 0), (.1582, .0230), (.31735, .0851), (.46867, .17614),
                (.60452, .28696), (.72921, .42241), (.84079, .58844),
                (.91246, .73416), (.9700, .8942), (1, 1))
    inset = (SPAN - TIP_SPAN) / 2
    points = [(TAPER_START + t * (TIP_X - TAPER_START), u * inset) for t, u in stations]
    upper = [(x, SPAN - z) for x, z in reversed(points)]
    border = (bd.Line((0, 0), points[0]) + bd.Spline(*points)
              + bd.Line(points[-1], upper[0]) + bd.Spline(*upper)
              + bd.Polyline(upper[-1], (0, SPAN), (0, 0)))
    return bd.extrude(bd.Plane.XZ * bd.make_face(border), amount=abs(TIP_Y) + 2, both=True)


def arm():
    """The wide fork is open on the spine; three narrower slots go right through."""
    body = arm_outline() & nose_envelope()
    start = (FORK_START, -2.934404)
    turn = (FORK_START + 4.655622, -7.922530)
    pocket = (bd.Line((FORK_START, 1), start)
              + bd.ThreePointArc(start, (FORK_START + 1.641778, -6.638772), turn)
              + bd.Polyline(turn, (FORK_END, spine_y(FORK_END)),
                            (FORK_END, 1), (FORK_START, 1)))
    tool = bd.extrude(bd.make_face(pocket), amount=FORK_WIDTH)
    body -= tool.translate((0, 0, MID - FORK_WIDTH / 2))
    for x0, x1 in SLOTS:
        body -= bd.Pos(x0, TIP_Y - 1, MID - SLOT_WIDTH / 2) * bd.Box(
            x1 - x0, abs(TIP_Y) + 2, SLOT_WIDTH, align=bd.Align.MIN)
    return body
