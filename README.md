# Dream Gripper

<p align="center">
  <img src="readme_images/main.jpeg" alt="Dream Gripper mounted on the DK1 robot arm" width="860">
</p>

This repository contains 3D-printable, open-source grippers for the DK1 arm
from [The Robot Learning Company](https://www.robot-learning.co/). The main
design is the **Dream Gripper**: it picks up small objects such as O-rings
while still holding larger objects such as mugs, using only standard
3D-printing materials and grip tape. A single gripper uses less than EUR 1 of
printed material. The repo also includes the
[Tentacle Gripper](#tentacle-gripper), a soft TPU gripper adapted from TRLC's
soft finger design.

## Highlights

- 3D-printable rigid backbone with a soft TPU insert.
- Slim rigid tips for precise contact on small objects.
- Larger compliant contact area for bigger or sharper objects.
- Strong enough for heavy everyday objects while staying easy to reproduce.
- Visible deflection that can help robot learning policies infer grip force.
- Designed around a linear-rail platform.
- Source model and printable STL files included.

## Files

| File | Variant | Purpose |
|---|---|---|
| [Dream Gripper TRLC.f3d](3D-Files/Dream%20Gripper%20TRLC.f3d) | Regular | Fusion 360 source model |
| [Dream Gripper TRLC Jumbo.f3d](3D-Files/Dream%20Gripper%20TRLC%20Jumbo.f3d) | Jumbo | Fusion 360 source model |
| [PLA-CF Backbone.stl](3D-Files/PLA-CF%20Backbone.stl) | Regular | Rigid printed backbone |
| [PA-CF Backbone.stl](3D-Files/PA-CF%20Backbone.stl) | Regular | Rigid printed backbone, PA-CF variant |
| [PLA-CF Backbone Jumbo.stl](3D-Files/PLA-CF%20Backbone%20Jumbo.stl) | Jumbo | Rigid printed backbone |
| [TPU Insert.stl](3D-Files/TPU%20Insert.stl) | Regular | Soft printed insert |
| [TPU Insert Jumbo.stl](3D-Files/TPU%20Insert%20Jumbo.stl) | Jumbo | Soft printed insert |
| [Tentacle.stl](3D-Files/Tentacle.stl) | Tentacle | Flexible printed gripper |
| [Tentacle Holder.stl](3D-Files/Tentacle%20Holder.stl) | Tentacle | Rigid mount for the tentacle |

## Variants

The design currently has two variations:

1. **Regular** - the original gripper design.
2. **Jumbo** - a modified version with reduced backbone bending and more inside
   grip. This helps with wide, flat objects such as PCBs and tasks that need a
   stronger grip on a small surface, such as pulling open a zip bag.

## Gallery

<table>
  <tr>
    <td width="50%">
      <img src="readme_images/actuator.jpeg" alt="Dream Gripper actuator detail">
    </td>
    <td width="50%">
      <img src="readme_images/side.jpeg" alt="Side view of the Dream Gripper">
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="readme_images/top.jpeg" alt="Top view of the Dream Gripper">
    </td>
    <td width="50%">
      <img src="readme_images/o-ring.jpeg" alt="Dream Gripper picking up an O-ring">
    </td>
  </tr>
</table>

## Materials

| Component | Material | Example | Price |
|---|---|---|---|
| Rigid backbone | PLA-CF | [Bambu Lab PLA-CF](https://eu.store.bambulab.com/products/pla-cf) | EUR 26.99 |
| Soft insert | TPU95A | [TPU95A filament](https://www.amazon.de/dp/B09KKZLZVR?ref=ppx_yo2ov_dt_b_fed_asin_title) | ~EUR 30.00 |
| Contact surface | Grip tape | [Grip tape](https://www.amazon.de/dp/B0FB8LQ29P?ref=ppx_yo2ov_dt_b_fed_asin_title&th=1) | EUR 16.99 |

The regular backbone is also available as a PA-CF (carbon-fiber nylon) variant.
PLA-CF is stiffer but quite brittle; PA-CF is tougher. Since PA-CF needs a bit
more clearance on the arm mount, the PA-CF STL is exported with slightly larger
tolerances. Print the STL that matches your material.

## Design Notes

### Gripper Tip

The tip is rigid PLA-CF covered with a thin layer of grip tape. This
**fingernail design** lets the gripper exert more force on small objects while
keeping a slim profile.

### TPU Insert

The middle section uses a soft TPU insert that grips larger objects more firmly
by increasing the contact surface. Objects with sharp corners benefit too: the
TPU wraps the grip tape layer around the edges of the object.

## Assembly

1. Print the backbone in **PLA-CF** and the insert in **TPU95A**.
2. Remove all supports from both parts.
3. Press the TPU insert into the backbone slots. A tight fit is intended.
4. Lay the assembly gripping-side down on a strip of grip tape.
5. Trace the outline onto the back of the tape and cut out the shape.
6. Leave extra tape toward the inside of the gripper so the tape can extend over
   the TPU by a few centimeters on each side. This helps prevent loosening over
   time.

## Tentacle Gripper

<p align="center">
  <img src="readme_images/tentacle.jpeg" alt="Tentacle Gripper mounted on the DK1 arm, fingers open" width="860">
</p>

The Tentacle is a soft, fully flexible gripper. It is a slightly adjusted
version of the
[soft finger](https://github.com/robot-learning-co/trlc-dk1/tree/main/hardware/follower_gripper_STLs)
from the TRLC-DK1 repo:

- The finger gets narrower toward the front, making it easier to grasp
  objects.
- The holder lets the gripper fully close instead of leaving a permanent gap
  when closed.
- The holder angles the fingers slightly so the tips touch first.

<table>
  <tr>
    <td width="50%">
      <img src="readme_images/tentacle-grasp-tips.jpeg" alt="Tentacle Gripper closing with the tips touching first">
    </td>
    <td width="50%">
      <img src="readme_images/tentacle-grasp-full.jpeg" alt="Tentacle Gripper fully closed without a gap">
    </td>
  </tr>
</table>

Print the [Tentacle](3D-Files/Tentacle.stl) in **TPU95A** and the
[Tentacle Holder](3D-Files/Tentacle%20Holder.stl) in a stiffer material such as
**PLA-CF** or plain **PLA**.

## Credits

Built by **[Sixtus Klein](https://www.linkedin.com/in/sixtus-klein-a41421265/?skipRedirect=true)**
at **[Dream Machines](https://dream-machines.eu/)**.

Jumbo modifications by **[Janne Stiefel](https://jannestiefel.com/)**.

The Tentacle Gripper is adapted from the soft finger design in
**[TRLC-DK1](https://github.com/robot-learning-co/trlc-dk1)** by The Robot
Learning Company.
