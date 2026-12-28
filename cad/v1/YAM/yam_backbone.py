"""Build the left and right Dream Gripper v1 backbones for YAM (mm)."""

from pathlib import Path

import build123d as bd
import numpy as np
import trimesh

import backbone as dream
import yam_mount as yam

OUTPUT = Path(__file__).resolve().parents[3] / "3D-Files" / "v1" / "YAM"

# Work in the left offset carrier's local frame. The nose sits at the bare
# carrier surface, leaving the same tape allowance as the offset tips.
NOSE_X = yam.PAD
ROOT_X = NOSE_X - dream.TIP_Y
SEAT = yam.LENGTH
MID = yam.HEIGHT / 2
ROOT_RUN = dream.FORK_START - 1
ROOT_EDGE = yam.WIDTH - 1.5  # land inside the donor plate's rounded edge
HEAD_RADIUS = 4
HEAD_RUN = 22               # 16 mm shank + 4 mm head + rounded runout
RUNOUT_RADIUS = 1.5
DRIVER_RADIUS = 2.25


def mounted_arm():
    """Keep the regular insert seat, tip and centerline; trim only the heel."""
    arm = dream.arm().rotate(bd.Axis.Z, -90).translate((ROOT_X, SEAT, MID - dream.MID))
    # The Dream arm is wider in X than the available flat screw seat. Ramp
    # down to the seat before the open fork starts, without scaling the arm.
    wedge = bd.Polygon(
        (ROOT_EDGE, SEAT), (ROOT_X + 1, SEAT), (ROOT_X + 1, SEAT - ROOT_RUN),
        (ROOT_X, SEAT - ROOT_RUN), align=None,
    )
    return arm - bd.extrude(wedge, amount=yam.HEIGHT, dir=(0, 0, 1))


def screw_access(x, z):
    """Clear the head's insertion path, then just the shaft of the driver."""
    axis = bd.Plane(origin=(x, SEAT, z), z_dir=(0, -1, 0))
    head = bd.Solid.make_cylinder(HEAD_RADIUS, HEAD_RUN, axis)
    head = bd.fillet(head.faces().sort_by(bd.Axis.Y)[0].edges(), RUNOUT_RADIUS)
    return head + bd.Solid.make_cylinder(DRIVER_RADIUS, dream.TIP_X, axis)


def build(side):
    if side not in ("left", "right"):
        raise ValueError("Expected left or right")

    plate = yam.plate(side == "left")
    cut = bd.Plane(origin=(0, SEAT, 0), z_dir=(0, 1, 0))
    section = bd.section(plate, section_by=cut.offset(yam.PLATE / 2))
    bore1, bore2 = section.face().inner_wires()
    arm = mounted_arm()
    for bore in (bore1, bore2):
        x, _, z = bore.bounding_box().center()
        arm -= screw_access(x, z)
    carrier = plate + arm
    if not carrier.is_valid or len(carrier.solids()) != 1:
        raise ValueError(f"Invalid {side} YAM backbone")
    solid = carrier.solids()[0].translate(yam.ORIGIN)
    if side == "right":
        solid = solid.mirror(bd.Plane.YZ)
    solid.label = f"Dream YAM {side}"
    return solid


def export(solid, dest):
    vertices, faces = solid.tessellate(.01, .07)
    # STL stores float32 coordinates. Merge coincident vertices at that precision
    # and discard collapsed triangles at the ends of the blends before slicing.
    points = np.asarray([tuple(v) for v in vertices], dtype=np.float32)
    mesh = trimesh.Trimesh(points, faces)
    mesh.update_faces(mesh.nondegenerate_faces())
    mesh.remove_unreferenced_vertices()
    if not mesh.is_volume or mesh.body_count != 1:
        raise ValueError(f"Not a single watertight carrier: {dest}")
    if not bd.export_step(solid, dest.with_suffix(".step")):
        raise OSError(f"STEP export failed: {dest}")
    mesh.export(dest.with_suffix(".stl"))
    print(f"{dest} (.step, .stl)")


if __name__ == "__main__":
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for side in ("left", "right"):
        export(build(side), OUTPUT / f"Backbone v1 YAM {side.title()}")
