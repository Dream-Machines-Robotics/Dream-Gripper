# Dream Gripper v1 for YAM

Print one [backbone](../../../3D-Files/v1/YAM) per side and two standard
[v1 TPU inserts](../../../3D-Files/v1/TRLC/TPU%20Insert%20v1.stl). Check that
both mounts sit flush. The tips reach 91 mm from the mounting face, 16.66 mm
beyond stock. Check clearances before moving the arm. Printed fit and strength
are untested.

To regenerate the STL and STEP files, run `python yam_backbone.py` here
with `build123d`, `numpy` and `trimesh` installed.

- `backbone.py` rebuilds the v1 arm and insert slots.
- `yam_mount.py` models the left and right mounting plates, holes and keys.
- `yam_backbone.py` joins the parts, clears the screw paths and exports both sides.
