# Dream Gripper

<p align="center">
  <img src="readme_images/v2-large-photo-arm-side.jpg" alt="Printed Dream Gripper v2 Large fingers mounted on the DK1 arm" width="320">
</p>

This repository contains 3D-printable, open-source grippers for the TRLC-DK1 arm
from [The Robot Learning Company](https://www.robot-learning.co/). The main
design is the **Dream Gripper**: it picks up small objects such as O-rings
while still holding larger objects such as mugs, using only standard
3D-printing materials and grip tape. The repo also includes the **Tentacle
Gripper**, a soft TPU gripper adapted from TRLC's soft finger design.

## Grippers

| | Gripper | Materials | Files |
|---|---|---|---|
| <img src="readme_images/v2-render.jpg" alt="Render of a pair of Dream Gripper v2 fingers" width="240"> | **[Dream Gripper v2](#dream-gripper-v2-and-v2-large)**<br>Rigid backbone with a soft insert.<br>Finger length: 97 mm | Backbone: PAHT-CF<br>Insert: TPU 83A | [CAD (STEP)](3D-Files/v2/TRLC/Dream%20Gripper%20v2%20TRLC.step)<br>[Backbone&nbsp;(STL)](3D-Files/v2/TRLC/Backbone%20v2%20TRLC.stl)<br>[Insert (STL)](3D-Files/v2/TRLC/TPU%20Insert%20v2.stl) |
| <img src="readme_images/v2-large-render.jpg" alt="Render of a pair of Dream Gripper v2 Large fingers" width="240"> | **[Dream Gripper v2 Large](#dream-gripper-v2-and-v2-large)**<br>The larger, more stable size of v2.<br>Finger length: 117 mm | Backbone: PAHT-CF<br>Insert: TPU 83A | [CAD (STEP)](3D-Files/v2%20Large/TRLC/Dream%20Gripper%20v2%20Large%20TRLC.step)<br>[Backbone&nbsp;(STL)](3D-Files/v2%20Large/TRLC/Backbone%20v2%20Large%20TRLC.stl)<br>[Insert (STL)](3D-Files/v2%20Large/TRLC/TPU%20Insert%20v2%20Large.stl) |
| <img src="readme_images/main.jpeg" alt="Pair of printed Dream Gripper v1 fingers standing on a table" width="240"> | **[Dream Gripper v1](#older-versions)**<br>The earlier design, replaced by v2.<br>Finger length: 96 mm | Backbone: PLA-CF<br>Insert: TPU95A | [v1.2 CAD (Fusion 360)](3D-Files/v1.2/TRLC/Dream%20Gripper%20v1.2%20TRLC.f3d)<br>[v1.2 Backbone (STL)](3D-Files/v1.2/TRLC/Backbone%20v1.2%20TRLC%20PLA-CF.stl)<br>[v1.2 Insert (STL)](3D-Files/v1.2/TRLC/TPU%20Insert%20v1.2.stl)<br>[v1.1 files](#older-versions) |
| <img src="readme_images/tentacle.jpeg" alt="Tentacle Gripper mounted on the DK1 arm, fingers open" width="240"> | **[Tentacle Gripper](#tentacle-gripper)**<br>Soft, fully flexible fingers. | Finger: TPU95A<br>Holder: PLA-CF or PLA | [Finger (STL)](3D-Files/Tentacle.stl)<br>[Holder (STL)](3D-Files/Tentacle%20Holder.stl) |

A new version number is a new iteration that replaces the previous one. A name
such as "Large" is a different size of the same version. Assembly steps and
photos for v1, and the v1.1 files, are under [Older versions](#older-versions).

## Dream Gripper v2 and v2 Large

<p align="center">
  <img src="readme_images/v2-sizes-render.jpg" alt="Render of a v2 finger (left) and a v2 Large finger (right) at the same scale" width="860">
</p>
<p align="center">v2 (left) and v2 Large (right) at the same scale (render)</p>

Both sizes pair a curved, open backbone with a honeycomb TPU insert that is wider
than in v1. The insert slides into a slot in the back of the backbone. This gives
a rigid connection, and the insert is still easy to swap. Both use the same
mounting foot for the TRLC-DK1.

| | v2 | v2 Large |
|---|---|---|
| Finger length, including foot | 97 mm | 117 mm |
| Finger depth | 34.5 mm | 40.1 mm |

<table>
  <tr>
    <td width="50%">
      <img src="readme_images/v2-photo-finger.jpg" alt="Printed v2 finger with a white TPU insert, without grip tape">
    </td>
    <td width="50%">
      <img src="readme_images/v2-large-photo-arm-side.jpg" alt="Printed v2 Large fingers with grip tape on the DK1 gripper">
    </td>
  </tr>
  <tr>
    <td align="center">v2, printed, before adding grip tape</td>
    <td align="center">v2 Large, printed and mounted on the arm</td>
  </tr>
</table>

These two sizes were first published as v2.3 (now v2) and v2.4 (now v2 Large).

### Print and assemble v2

The steps are the same for both sizes. The left and right fingers are the same
part.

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
  <tr>
    <td align="center">The tips touch first</td>
    <td align="center">Fully closed</td>
  </tr>
</table>

### Print the Tentacle

Print the [finger](3D-Files/Tentacle.stl) in **TPU95A** and the
[holder](3D-Files/Tentacle%20Holder.stl) in a stiffer material such as
**PLA-CF** or plain **PLA**.

## Materials

| Material | Used for | Example | Price |
|---|---|---|---|
| PAHT-CF | Backbone of v2 and v2 Large | [Bambu Lab PAHT-CF](https://eu.store.bambulab.com/products/paht-cf) | EUR 53.99 |
| TPU 83A | Insert of v2 and v2 Large | [eSUN TPE-83A](https://eu.esun3d.com/elastic-tpe-83a-product) (also sold as TPU-83A) | EUR 36.99 |
| TPU95A | Tentacle finger, insert of v1.1 and v1.2 | [TPU95A filament](https://www.amazon.de/dp/B09KKZLZVR?ref=ppx_yo2ov_dt_b_fed_asin_title) | ~EUR 30.00 |
| PLA-CF | Tentacle holder, backbone of v1.1 and v1.2 | [Bambu Lab PLA-CF](https://eu.store.bambulab.com/products/pla-cf) | EUR 26.99 |
| Grip tape | Contact surface of all Dream Grippers | [Grip tape](https://www.amazon.de/dp/B0FB8LQ29P?ref=ppx_yo2ov_dt_b_fed_asin_title&th=1) | EUR 16.99 |

## Design notes

These notes apply to all versions of the Dream Gripper. It is designed around a
linear-rail platform. Its fingers deflect visibly, which can help robot learning
policies infer grip force.

### Gripper tip

The tip is part of the rigid backbone, covered with a thin layer of grip tape.
This **fingernail design** lets the gripper exert more force on small objects
while keeping a slim profile.

### TPU insert

The middle section uses a soft TPU insert that grips larger objects more firmly
by increasing the contact surface. Objects with sharp corners benefit too: the
TPU wraps the grip tape layer around the edges of the object.

## Older versions

Dream Gripper v2 replaces these versions. The files stay available.

<details>
<summary><b>Dream Gripper v1.1 and v1.2: files, assembly and photos</b></summary>

<br>

- **v1.1** - the original gripper design.
- **v1.2** - a modified v1.1 with reduced backbone bending and more inside grip.
  This helps with wide, flat objects such as PCBs and tasks that need a stronger
  grip on a small surface, such as pulling open a zip bag.

| Version | CAD model | Backbone (STL) | Insert (STL) |
|---|---|---|---|
| **v1.1** | [Fusion 360](3D-Files/v1.1/TRLC/Dream%20Gripper%20v1.1%20TRLC.f3d) | [PLA-CF](3D-Files/v1.1/TRLC/Backbone%20v1.1%20TRLC%20PLA-CF.stl) or [PA-CF](3D-Files/v1.1/TRLC/Backbone%20v1.1%20TRLC%20PA-CF.stl) | [TPU95A](3D-Files/v1.1/TRLC/TPU%20Insert%20v1.1.stl) |
| **v1.2** | [Fusion 360](3D-Files/v1.2/TRLC/Dream%20Gripper%20v1.2%20TRLC.f3d) | [PLA-CF](3D-Files/v1.2/TRLC/Backbone%20v1.2%20TRLC%20PLA-CF.stl) | [TPU95A](3D-Files/v1.2/TRLC/TPU%20Insert%20v1.2.stl) |

The v1.1 backbone is also available as a PA-CF (carbon-fiber nylon) variant.
PLA-CF is stiffer but quite brittle; PA-CF is tougher. Since PA-CF needs a bit
more clearance on the arm mount, the PA-CF STL is exported with slightly larger
tolerances. Print the STL that matches your material.

**Print and assemble v1.1 and v1.2**

1. Print the backbone in **PLA-CF** and the insert in **TPU95A**.
2. Remove all supports from both parts.
3. Press the TPU insert into the backbone slots. A tight fit is intended.
4. Lay the assembly gripping-side down on a strip of grip tape.
5. Trace the outline onto the back of the tape and cut out the shape.
6. Leave extra tape toward the inside of the gripper so the tape can extend over
   the TPU by a few centimeters on each side. This helps prevent loosening over
   time.

A single v1 gripper in PLA-CF and TPU95A uses less than EUR 5 of printed
material.

**Photos of the v1 design**

<table>
  <tr>
    <td colspan="2">
      <img src="readme_images/main.jpeg" alt="Pair of v1 fingers standing on a table">
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="readme_images/actuator.jpeg" alt="v1 fingers holding a round metal actuator">
    </td>
    <td width="50%">
      <img src="readme_images/side.jpeg" alt="v1 fingers on the arm, with grip tape on the gripping side">
    </td>
  </tr>
  <tr>
    <td width="50%">
      <img src="readme_images/top.jpeg" alt="v1 fingers on the arm, opened wide">
    </td>
    <td width="50%">
      <img src="readme_images/o-ring.jpeg" alt="v1 fingers picking up an O-ring">
    </td>
  </tr>
</table>

</details>

## Credits

Built by **[Sixtus Klein](https://www.linkedin.com/in/sixtus-klein-a41421265/?skipRedirect=true)**
& **[Janne Stiefel](https://jannestiefel.com/)** at **[Dream Machines](https://dream-machines.eu/)**.

- v1.1 by **Sixtus Klein**.
- v1.2, v2 and v2 Large by **[Janne Stiefel](https://jannestiefel.com/)**.

The Tentacle Gripper is adapted from the soft finger design in
**[TRLC-DK1](https://github.com/robot-learning-co/trlc-dk1)** by The Robot
Learning Company.
