# Rack-and-Pinion Gripper

I designed a 3D-printed gripper for our team’s automated packing system. One servo drives both jaws, and the gripper meets the 100 g mass limit. I modelled all five parts in Autodesk Inventor and programmed the arm in Python.

<p align="center">
  <img src="Media/mounted-gripper.jpg" alt="Printed gripper mounted on the robot with the cover off. The white pinion sits between the two racks." width="260">
</p>

<p align="center">
  <img src="CAD/inventor.jpg" alt="Gripper assembly in Autodesk Inventor" height="184">
  <img src="Media/mounting-face.jpg" alt="Mounting face of the printed housing and shortened jaws" height="184">
  <img src="Media/open-housing.jpg" alt="The revised gripper with the cover removed" height="184">
</p>

**Gripper design and arm programming** — Hafi Imran, McMaster Engineering (Fall 2026)  
**Tools** — Autodesk Inventor, FDM 3D printing, Python

---

## Contents

- [How it works](#how-it-works)
- [Hardware](#hardware)
- [Mechanical design](#mechanical-design)
- [Testing](#testing)
- [What I would change](#what-i-would-change)

---

## How it works

A barcode scan determines the packing order. My Python routine moves the arm to the pickup coordinates for each item, closes the jaws and lifts the item. The jaws open again over the basket.

My [early sketch](Media/three-gear-sketch.jpg) used three gears. I wanted the jaws to move in straight lines, so I put a toothed rack on each jaw and placed a single pinion between them. As the pinion turns, the two racks travel equal distances in opposite directions.

[Move the jaws and explore the assembly](https://hafiimran.github.io/gripper.html)

## Hardware

| Part | Qty | Function |
| --- | ---: | --- |
| [Base](CAD/base.png) and [cover](CAD/cover.png) | 1 each | Guide the racks and keep them in contact with the pinion |
| [Front jaw](CAD/front-jaw.png) and [rear jaw](CAD/rear-jaw.png) | 1 each | Grip the item with rubber tape on the contact faces |
| [Pinion](CAD/pinion.png) | 1 | Transfer rotation from the servo to both racks |
| M3 screws and nuts | 2 pairs | Fasten the base to the arm’s mounting platform |

## Mechanical design

The cover had to sit low enough to keep the racks engaged with the pinion, but high enough to let them slide. We tested four versions of the gripper.

<p align="center">
  <img src="CAD/assembly.png" alt="Exploded assembly drawing showing the cover, pinion, two jaws, base and mounting hardware" width="660">
</p>

| What happened during testing | What changed |
| --- | --- |
| One jaw caught on the other as they opened. | We made the opening in the bridge wider and taller so the other jaw could pass through. |
| The gripper tipped forward on the arm. | I shortened the jaws and secured the base with two M3 screws. The gripper stayed level. |
| The racks lifted inside the housing. | We added a cover to hold them down. |
| The cover pressed on the racks and the pinion stalled. | I lengthened the base and increased the clearance under the cover. |

## Testing

The arm reached **all six pickup positions**. In full order tests, the gripper reliably lifted the first two items. After a release, the jaws sometimes opened far enough for a rack to slip off the pinion. The arm could still reach the next item, but the jaws could no longer close around it.

## What I would change

The original stops only limited how far the jaws could close. I worked with my team to propose a [stop at the other end of each rack](CAD/proposed-stop.jpg) to limit the opening.

I’d test the widest item first, then run the full order repeatedly to check that both racks stay engaged after each release.
