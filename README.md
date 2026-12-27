# Dream Gripper

<p align="center">
  <img src="readme_images/main.jpeg" alt="Dream Gripper mounted on the DK1 robot arm" width="860">
</p>

This repository contains 3D-printable, open-source grippers for the DK1 arm
from [The Robot Learning Company](https://www.robot-learning.co/). The main
design is the **Dream Gripper**: it picks up small objects such as O-rings
while still holding larger objects such as mugs, using only standard
3D-printing materials and grip tape. A single Dream Gripper uses less than EUR 5 of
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

Pick a version, then print its backbone and insert (STL). Use the CAD model if
you want to change the design.

### Dream Gripper versions

| Version | CAD model | Backbone (STL) | Insert (STL) |
|---|---|---|---|
| **v1.1** | [Fusion 360](3D-Files/v1.1/TRLC/Dream%20Gripper%20v1.1%20TRLC.f3d) | [PLA-CF](3D-Files/v1.1/TRLC/Backbone%20v1.1%20TRLC%20PLA-CF.stl) or [PA-CF](3D-Files/v1.1/TRLC/Backbone%20v1.1%20TRLC%20PA-CF.stl) | [TPU95A](3D-Files/v1.1/TRLC/TPU%20Insert%20v1.1.stl) |
| **v1.2** | [Fusion 360](3D-Files/v1.2/TRLC/Dream%20Gripper%20v1.2%20TRLC.f3d) | [PLA-CF](3D-Files/v1.2/TRLC/Backbone%20v1.2%20TRLC%20PLA-CF.stl) | [TPU95A](3D-Files/v1.2/TRLC/TPU%20Insert%20v1.2.stl) |
| **v2.3** | [STEP](3D-Files/v2.3/TRLC/Dream%20Gripper%20v2.3%20TRLC.step) | [PAHT-CF](3D-Files/v2.3/TRLC/Backbone%20v2.3%20TRLC.stl) | [TPU 83A](3D-Files/v2.3/TRLC/TPU%20Insert%20v2.3.stl) |
| **v2.4** | [STEP](3D-Files/v2.4/TRLC/Dream%20Gripper%20v2.4%20TRLC.step) | [PAHT-CF](3D-Files/v2.4/TRLC/Backbone%20v2.4%20TRLC.stl) | [TPU 83A](3D-Files/v2.4/TRLC/TPU%20Insert%20v2.4.stl) |

### Tentacle

| Finger (STL) | Holder (STL) |
|---|---|
| [TPU95A](3D-Files/Tentacle.stl) | [PLA-CF or PLA](3D-Files/Tentacle%20Holder.stl) |

## Versions

- **v1.1** - the original gripper design.
- **v1.2** - a modified v1.1 with reduced backbone bending and more inside grip.
  This helps with wide, flat objects such as PCBs and tasks that need a stronger
  grip on a small surface, such as pulling open a zip bag.
- **v2.3** - the smaller v2, with a slide-in honeycomb TPU insert.
- **v2.4** - the larger, more stable version of v2.3.

## Dream Gripper v2.3 and v2.4

<p align="center">
  <img src="readme_images/v2.3-v2.4-size-render.jpg" alt="Render of v2.3 (left) and v2.4 (right) at the same scale" width="860">
</p>

Both versions pair a curved, open backbone with a wider honeycomb TPU insert.
The insert slides into a slot in the back of the backbone. This gives a rigid connection,
and the insert is still easy to swap. Both use the same mounting foot for the
TRLC-DK1.

| | v2.3 | v2.4 |
|---|---|---|
| Finger length, including foot | 97 mm | 117 mm |
| Finger depth | 34.5 mm | 40.1 mm |

<table>
  <tr>
    <td width="50%">
      <img src="readme_images/v2.3-render.jpg" alt="Render of a pair of v2.3 fingers">
    </td>
    <td width="50%">
      <img src="readme_images/v2.4-render.jpg" alt="Render of a pair of v2.4 fingers">
    </td>
  </tr>
  <tr>
    <td align="center">v2.3 (render)</td>
    <td align="center">v2.4 (render)</td>
  </tr>
</table>

Print the backbone in **PAHT-CF** and the insert in **TPU 83A**. One gripper
needs two backbones and two inserts. The left and right fingers are the same
part.

### Printed

<table>
  <tr>
    <td width="50%">
      <img src="readme_images/v2-photo-finger.jpg" alt="Printed v2.3 finger with a white TPU insert">
    </td>
    <td width="50%">
      <img src="readme_images/v2-photo-arm-side.jpg" alt="Printed v2.4 fingers on the DK1 gripper, seen from the side">
    </td>
  </tr>
  <tr>
    <td align="center">v2.3</td>
    <td align="center">v2.4</td>
  </tr>
</table>

## Gallery

These photos show the v1 design.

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
| Rigid backbone (v1.1, v1.2) | PLA-CF | [Bambu Lab PLA-CF](https://eu.store.bambulab.com/products/pla-cf) | EUR 26.99 |
| Rigid backbone (v2.3, v2.4) | PAHT-CF | [Bambu Lab PAHT-CF](https://eu.store.bambulab.com/products/paht-cf) | EUR 53.99 |
| Soft insert (v1.1, v1.2) | TPU95A | [TPU95A filament](https://www.amazon.de/dp/B09KKZLZVR?ref=ppx_yo2ov_dt_b_fed_asin_title) | ~EUR 30.00 |
| Soft insert (v2.3, v2.4) | TPU 83A | [eSUN TPE-83A](https://eu.esun3d.com/elastic-tpe-83a-product) (also sold as TPU-83A) | EUR 36.99 |
| Contact surface | Grip tape | [Grip tape](https://www.amazon.de/dp/B0FB8LQ29P?ref=ppx_yo2ov_dt_b_fed_asin_title&th=1) | EUR 16.99 |

The v1.1 backbone is also available as a PA-CF (carbon-fiber nylon) variant.
PLA-CF is stiffer but quite brittle; PA-CF is tougher. Since PA-CF needs a bit
more clearance on the arm mount, the PA-CF STL is exported with slightly larger
tolerances. Print the STL that matches your material.

## Design Notes

### Gripper Tip

The tip is part of the rigid backbone (PLA-CF on v1.1 and v1.2, PAHT-CF on v2.3
and v2.4), covered with a thin layer of grip tape. This **fingernail design**
lets the gripper exert more force on small objects while keeping a slim profile.

### TPU Insert

The middle section uses a soft TPU insert that grips larger objects more firmly
by increasing the contact surface. Objects with sharp corners benefit too: the
TPU wraps the grip tape layer around the edges of the object.

## Assembly

### v1.1 and v1.2

1. Print the backbone in **PLA-CF** and the insert in **TPU95A**.
2. Remove all supports from both parts.
3. Press the TPU insert into the backbone slots. A tight fit is intended.
4. Lay the assembly gripping-side down on a strip of grip tape.
5. Trace the outline onto the back of the tape and cut out the shape.
6. Leave extra tape toward the inside of the gripper so the tape can extend over
   the TPU by a few centimeters on each side. This helps prevent loosening over
   time.

### v2.3 and v2.4

1. Print two backbones in **PAHT-CF** and two inserts in **TPU 83A**.
2. Remove all supports.
3. Put the back of the insert through the wide end of the backbone slot, near the
   foot, then slide it toward the tip until it sits firmly.
4. Lay the assembly gripping-side down on a strip of grip tape.
5. Trace the outline onto the back of the tape, cut out the shape and stick it on
   the gripping side.

To change the insert, slide it back toward the foot and take it out.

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
& **[Janne Stiefel](https://jannestiefel.com/)** at **[Dream Machines](https://dream-machines.eu/)**.

- v1.1 by **Sixtus Klein**.
- v1.2, v2.3 and v2.4 by **[Janne Stiefel](https://jannestiefel.com/)**.

The Tentacle Gripper is adapted from the soft finger design in
**[TRLC-DK1](https://github.com/robot-learning-co/trlc-dk1)** by The Robot
Learning Company.
