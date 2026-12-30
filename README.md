# Dream Gripper

This repository contains 3D-printable, open-source grippers for the TRLC-DK1 arm
from [The Robot Learning Company](https://www.robot-learning.co/). There are
two designs: the **Dream Gripper**, with a rigid backbone and a soft insert, and
the **Tentacle Gripper**, with fully soft fingers.

## Grippers

| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; | Gripper | Size | Materials | Files |
|---|---|---|---|---|
| <img src="readme_images/v2-render.jpg" alt="Render of a pair of Dream Gripper v2 fingers" width="140"> | **[Dream&nbsp;Gripper v2](#dream-gripper-v2-and-v2-large)**<br>Rigid backbone with a soft insert. | L:&nbsp;97&nbsp;mm<br>D:&nbsp;34.5&nbsp;mm | Backbone: PAHT‑CF<br>Insert: TPU&nbsp;83A | [CAD&nbsp;(STEP)](3D-Files/v2/TRLC/Dream%20Gripper%20v2%20TRLC.step)<br>[Backbone&nbsp;(STL)](3D-Files/v2/TRLC/Backbone%20v2%20TRLC.stl)<br>[Insert&nbsp;(STL)](3D-Files/v2/TRLC/TPU%20Insert%20v2.stl) |
| <img src="readme_images/v2-large-render.jpg" alt="Render of a pair of Dream Gripper v2 Large fingers" width="140"> | **[Dream&nbsp;Gripper v2&nbsp;Large](#dream-gripper-v2-and-v2-large)**<br>The larger, more stable size of v2. | L:&nbsp;117&nbsp;mm<br>D:&nbsp;40.1&nbsp;mm | Backbone: PAHT‑CF<br>Insert: TPU&nbsp;83A | [CAD&nbsp;(STEP)](3D-Files/v2%20Large/TRLC/Dream%20Gripper%20v2%20Large%20TRLC.step)<br>[Backbone&nbsp;(STL)](3D-Files/v2%20Large/TRLC/Backbone%20v2%20Large%20TRLC.stl)<br>[Insert&nbsp;(STL)](3D-Files/v2%20Large/TRLC/TPU%20Insert%20v2%20Large.stl) |
| <img src="readme_images/v1-render.jpg" alt="Render of a pair of Dream Gripper v1 fingers" width="140"> | **[Dream&nbsp;Gripper v1](#older-versions)**<br>The original design, replaced by v2. | L:&nbsp;96&nbsp;mm<br>D:&nbsp;35.1&nbsp;mm | Backbone: PLA‑CF or PA‑CF<br>Insert: TPU95A | [CAD&nbsp;(Fusion&nbsp;360)](3D-Files/v1/TRLC/Dream%20Gripper%20v1%20TRLC.f3d)<br>[Backbone PLA‑CF&nbsp;(STL)](3D-Files/v1/TRLC/Backbone%20v1%20TRLC%20PLA-CF.stl)<br>[Backbone PA‑CF&nbsp;(STL)](3D-Files/v1/TRLC/Backbone%20v1%20TRLC%20PA-CF.stl)<br>[Insert&nbsp;(STL)](3D-Files/v1/TRLC/TPU%20Insert%20v1.stl) |
| <img src="readme_images/v1-wide-render.jpg" alt="Render of a pair of Dream Gripper v1 Wide fingers" width="140"> | **[Dream&nbsp;Gripper v1&nbsp;Wide](#older-versions)**<br>v1 with a larger insert and less backbone bending. | L:&nbsp;96&nbsp;mm<br>D:&nbsp;36.2&nbsp;mm | Backbone: PLA‑CF<br>Insert: TPU95A | [CAD&nbsp;(Fusion&nbsp;360)](3D-Files/v1%20Wide/TRLC/Dream%20Gripper%20v1%20Wide%20TRLC.f3d)<br>[Backbone&nbsp;(STL)](3D-Files/v1%20Wide/TRLC/Backbone%20v1%20Wide%20TRLC%20PLA-CF.stl)<br>[Insert&nbsp;(STL)](3D-Files/v1%20Wide/TRLC/TPU%20Insert%20v1%20Wide.stl) |
| <img src="readme_images/tentacle.jpeg" alt="Tentacle Gripper mounted on the DK1 arm, fingers open" width="140"> | **[Tentacle&nbsp;Gripper](#tentacle-gripper)**<br>Soft, fully flexible fingers. | L:&nbsp;98&nbsp;mm<br>D:&nbsp;37.9&nbsp;mm | Finger: TPU95A<br>Holder: PLA‑CF or PLA | [Finger&nbsp;(STL)](3D-Files/Tentacle.stl)<br>[Holder&nbsp;(STL)](3D-Files/Tentacle%20Holder.stl) |

L is the finger length including the foot. D is the finger depth including the soft
insert, without grip tape.

## Materials

| Material | Used for | Example | Price |
|---|---|---|---|
| PAHT‑CF | Backbone of v2 and v2 Large | [Bambu Lab PAHT‑CF](https://eu.store.bambulab.com/products/paht-cf) | EUR&nbsp;53.99 |
| TPU 83A | Insert of v2 and v2 Large | [eSUN TPE‑83A](https://eu.esun3d.com/elastic-tpe-83a-product) (also sold as TPU‑83A) | EUR&nbsp;36.99 |
| TPU95A | Tentacle finger, insert of v1 and v1&nbsp;Wide | [TPU95A filament](https://www.amazon.de/dp/B09KKZLZVR?ref=ppx_yo2ov_dt_b_fed_asin_title) | ~EUR&nbsp;30.00 |
| PLA‑CF | Tentacle holder, backbone of v1 and v1&nbsp;Wide | [Bambu Lab PLA‑CF](https://eu.store.bambulab.com/products/pla-cf) | EUR&nbsp;26.99 |
| Grip&nbsp;tape | Contact surface of all Dream Grippers | [Grip tape](https://www.amazon.de/dp/B0FB8LQ29P?ref=ppx_yo2ov_dt_b_fed_asin_title&th=1) | EUR&nbsp;16.99 |

## Dream Gripper v2 and v2 Large

<p align="center">
  <img src="readme_images/v2-sizes-render.jpg" alt="Render of a v2 finger (left) and a v2 Large finger (right) at the same scale" width="860">
</p>
<p align="center">v2 (left) and v2 Large (right) at the same scale (render)</p>

The Dream Gripper picks up small objects such as O-rings while still holding
larger objects such as mugs, using only standard 3D-printing materials and grip
tape.

Both sizes pair a curved, open backbone with a honeycomb TPU insert that is wider
than in v1 and v1 Wide. The insert slides into a slot in the back of the backbone. This gives
a rigid connection, and the insert is still easy to swap. Both use the same
mounting foot for the TRLC-DK1.

<table>
  <tr>
    <td width="50%">
      <img src="readme_images/v2-photo-finger.jpg" alt="Printed v2 finger with a white TPU insert">
    </td>
    <td width="50%">
      <img src="readme_images/v2-large-photo-arm-side.jpg" alt="Printed v2 Large fingers with grip tape on the DK1 gripper">
    </td>
  </tr>
  <tr>
    <td align="center">v2, printed</td>
    <td align="center">v2 Large, mounted on the arm</td>
  </tr>
</table>

A new version number is a new iteration that replaces the previous one. A name
such as "Large" or "Wide" is a variant of the same version. These two sizes were
first published as v2.3 (now v2) and v2.4 (now v2 Large).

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

Dream Gripper v2 replaces these versions. The files stay available. v1 and v1 Wide
were first published as v1.1 (now v1) and v1.2 (now v1 Wide).

<details>
<summary><b>Dream Gripper v1 and v1 Wide: files, assembly and photos</b></summary>

<br>

- **v1** - the original gripper design.
- **v1 Wide** - a modified v1 with a larger insert, reduced backbone bending and
  more inside grip. This helps with wide, flat objects such as PCBs and tasks
  that need a stronger grip on a small surface, such as pulling open a zip bag.
  The fingers are as long as in v1.

| Version | CAD model | Backbone (STL) | Insert (STL) |
|---|---|---|---|
| **v1** | [Fusion 360](3D-Files/v1/TRLC/Dream%20Gripper%20v1%20TRLC.f3d) | [PLA-CF](3D-Files/v1/TRLC/Backbone%20v1%20TRLC%20PLA-CF.stl) or [PA-CF](3D-Files/v1/TRLC/Backbone%20v1%20TRLC%20PA-CF.stl) | [TPU95A](3D-Files/v1/TRLC/TPU%20Insert%20v1.stl) |
| **v1 YAM** | [STEP](3D-Files/v1/YAM/Backbone%20v1%20YAM.step) | [Backbone](3D-Files/v1/YAM/Backbone%20v1%20YAM.stl) | [TPU95A](3D-Files/v1/TRLC/TPU%20Insert%20v1.stl) |
| **v1 Wide** | [Fusion 360](3D-Files/v1%20Wide/TRLC/Dream%20Gripper%20v1%20Wide%20TRLC.f3d) | [PLA-CF](3D-Files/v1%20Wide/TRLC/Backbone%20v1%20Wide%20TRLC%20PLA-CF.stl) | [TPU95A](3D-Files/v1%20Wide/TRLC/TPU%20Insert%20v1%20Wide.stl) |

The v1 YAM backbone is the same part on the left and right, so print it twice and
turn one by 180°. Its printed fit and strength are untested.

The v1 TRLC backbone is also available as a PA-CF (carbon-fiber nylon) variant.
PLA-CF is stiffer but quite brittle; PA-CF is tougher. Since PA-CF needs a bit
more clearance on the arm mount, the PA-CF STL is exported with slightly larger
tolerances. Print the STL that matches your material.

**Print and assemble v1 and v1 Wide**

1. Print the backbone in **PLA-CF** and the insert in **TPU95A**.
2. Remove all supports from both parts.
3. Press the TPU insert into the backbone slots. A tight fit is intended.
4. Lay the assembly gripping-side down on a strip of grip tape.
5. Trace the outline onto the back of the tape and cut out the shape.
6. Leave extra tape toward the inside of the gripper so the tape can extend over
   the TPU by a few centimeters on each side. This helps prevent loosening over
   time.

A single v1 or v1 Wide gripper in PLA-CF and TPU95A uses less than EUR 5 of
printed material.

**Photos**

<table>
  <tr>
    <td colspan="2">
      <img src="readme_images/main.jpeg" alt="Printed v1 finger (left) and v1 Wide finger (right) standing on a table">
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center">v1 (left) and v1 Wide (right)</td>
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
  <tr>
    <td colspan="2" align="center">v1, mounted on the arm</td>
  </tr>
</table>

</details>

## Credits

Built by **[Sixtus Klein](https://www.linkedin.com/in/sixtus-klein-a41421265/?skipRedirect=true)**
& **[Janne Stiefel](https://jannestiefel.com/)** at **[Dream Machines](https://dream-machines.eu/)**.

- v1 by **Sixtus Klein**.
- v1 Wide, v2 and v2 Large by **[Janne Stiefel](https://jannestiefel.com/)**.

The Tentacle Gripper is adapted from the soft finger design in
**[TRLC-DK1](https://github.com/robot-learning-co/trlc-dk1)** by The Robot
Learning Company.
