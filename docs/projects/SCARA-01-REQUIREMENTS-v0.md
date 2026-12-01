# SCARA-01 — Requirements v0 (workcell and geometry)

**Draft started:** 2026-11-04  
**Status:** `EARLY LEARNING BASELINE — illustrative XY targets; physical engineering requirements deferred`. Learner accepted the revised Place XY test point on 2026-11-04. This is **not** a validated physical workcell specification.  
**Issue:** [#6 — SCARA-01 workcell, printable mechanism and requirements](https://github.com/hamora1370/Physical-AI/issues/6)  
**Source of existing constraints:** [SCARA-01 concept](SCARA-01-CONCEPT.md), [robot-learning architecture](SCARA-01-LEARNING-PLATFORM.md), [Q1 roadmap](../roadmap/Q1-2026-10.md). Do not confuse early examples or assistant proposals with user-approved dimensions.

## A. Intended task / scope

- **CONFIRMED design intent:** compact benchtop, low-energy, mostly FFF-printable SCARA for slow transfer of small non-hazardous 3-D-printed parts between two stationary tray locations, with initial manually entered pick/place positions.
- **CONFIRMED concept:** **R-R-P-R** (J1 base yaw, J2 elbow yaw, J3 vertical slide, J4 tool yaw around Z) with a **separate actuator** for a printable two-parallel-jaw gripper. The learner requires in-plane part rotation but **not** roll, pitch or flipping.
- **CONFIRMED direction:** design as a future Physical AI/robot-learning platform, preserving real joint observation, reproducible timestamps, observable gripper state and a safe local control authority independent of ROS 2/AI.
- **NOT CONFIRMED:** actual tray size/coordinates, representative part range, allowable robot footprint, cycle time, accuracy or repeatability requirements; any motor, encoder, Z mechanism, gripper gearing or final structural material.

## B. Coordinate convention / axes

Adopt the conceptual model, **not yet validated in CAD**:

- Base origin `O=(0,0)` at J1 vertical axis; X/Y horizontal, Z positive upwards, positive joint rotations CCW viewed from above.
- Link lengths between J1–J2 and J2–tool-center axes: `L1`, `L2`.
- For ideal rigid planar model, with angles in radians:
  - `x = L1*cos(q1) + L2*cos(q1+q2)`
  - `y = L1*sin(q1) + L2*sin(q1+q2)`
  - `yaw = q1 + q2 + q4`
  - `z = z_ref + q3` is provisional: direction, absolute reference and stroke to be established.
- Gripper jaw opening has independent actuation; it is **not** the fifth pose DOF.
- Mechanical travel of J1, J2, J4, collision geometry, joint zero and tool offsets: **TBD**.

## C. Workcell XY test points (learning baseline, not an approved physical layout)

The earlier example `Place=(160,200) mm` lies outside the proposed compact 2R arm's ideal range; do **not** retain it as a reachable target.

| Quantity / point (base XY, mm) | Value | Status / verification |
|---|---|---|
| Link 1, L1 | 130 mm | Provisional candidate; not measured/approved |
| Link 2, L2 | 110 mm | Provisional candidate; not measured/approved |
| Ideal minimum radius | `abs(130-110)=20 mm` | **Geometric only**, before joints/collisions |
| Ideal maximum radius | `130+110=240 mm` | **Geometric only**, before joints/collisions |
| Previous example Pick `(200,0)` | `r=200 mm` | Geometrically reachable; **not** a confirmed physical tray coordinate |
| Previous example Place `(160,200)` | `r=sqrt(160^2+200^2)=256.125 mm` | **Unreachable** even ideally with these links |
| **Learner-accepted XY test point** Place `(120,140)` | `r=sqrt(120^2+140^2)=184.391 mm` | **Accepted for introductory FK/IK exercises only**; not an approved tray placement |
| Illustrative transfer | `(200,0) -> (120,140)` in XY | **Place accepted for FK/IK XY tests; Pick remains a useful previous example**, not separately approved as a physical tray coordinate or collision-safe motion |

No workspace mask, full arm/gripper collision assessment, tray dimensions, intermediate transfer waypoints, singularity clearance, Z lift/return trajectory or joint-limited IK check has been established. The two targets should only be treated as candidates for forthcoming geometry tests; **radial reachability is necessary, not sufficient**.

### Top-down text sketch (not to scale)

```text
                      +Y
                       ^
                       |    Place (120,140) [accepted XY test]
                       |      o
                       |
            J1 O(0,0)  +------------------------> +X
                       |               o  Pick? (200,0)
                       |
              prior Place (160,200): OUTSIDE 240 mm ideal reach
```

The sketch describes **target centers**, not full tray rectangles. Real tray dimensions and collision zones must be supplied separately before approving a workcell.

## D. Part, grasp and mechanism hypotheses — deliberately deferred

**Explicit learner decision, 2026-11-04:** do **not** request or select detailed tray dimensions, part dimensions, grasp envelope, payload values, or precise Z clearance at this introductory stage. Those physical constraints are only needed when transitioning from ideal 2R XY kinematics to mechanism sizing and collision-aware physical task design. Earlier numbers remain illustrative and **are not task requirements**.

| Requirement | Candidate hypothesis | Decision / test still needed |
|---|---|---|
| Typical printed part | Earlier **40×30×30 mm** illustration | User to provide min/max dimensions and grasp face; not approved |
| Payload | Early **50–100 g** working range | User confirmation; wrist/gripper mass and loading not yet calculated |
| Jaw opening | Concept note **0–40 mm** candidate (other early discussions mentioned ~50 mm) | Not reconciled nor confirmed; derive from actual part orientations + finger clearance |
| Vertical transfer | Approx **60–80 mm** travel candidate | Confirm tray rim height, part height, safe Z clearance, jaw/tool length and vertical axis convention |
| Construction | Prefer printable structural links/covers and gripper; metal shafts/bearings/fasteners as required | Evaluate PETG/ASA stiffness, creep, transmission, insert and mechanism design later |
| Orientation | User-confirmed **yaw-only** part rotation by independent J4 | Confirm actual yaw range, clearance, cable twist, tool/grasp orientations |
| Precision | TBD | Distinguish absolute accuracy vs repeatability; develop measurement procedure and acceptance targets |
| Speed/cycle time | Slow, low energy (qualitative only) | Specify max speed, acceleration, timing and supervised test acceptance after constraints known |

## E. Robot-learning readiness and safety checklist (architecture-level, NOT implemented)

- [ ] Proposed observable joint states J1/J2/J3/J4 with homing/zero and physical or explicitly justified estimated joint position; commands are never logged as if they were measurements.
- [ ] Gripper aperture/status feedback and optional grasp success sensor concept.
- [ ] Time-stamped requested action, applied command, actual position/velocity (velocity may be estimated), gripper state, fault/status, clock source and calibration ID in an event/episode draft.
- [ ] ROS 2 host handles goals/trajectory/coordinating; **local actuator controller** enforces bounded motion, timeouts/watchdog, limit response and fault state. Separate effective stop and physical protections.
- [ ] Design Z loss-of-power behavior; never assume unpowered vertical actuator safely holds a load.
- [ ] Preserve consistent frame/axis conventions in future CAD, 2R FK/IK, URDF and simulated task.
- [ ] Reserve physical space and wiring/cable routing for future camera, no camera required to pass Q1.

## F. Scope gate and next incremental lesson

**Completed for the current introductory XY learning scope:** settled on revised **Place=(120,140) mm** as a learner-accepted FK/IK test target under provisional L1=130 mm, L2=110 mm. Retain **Pick=(200,0) mm** as the existing illustrative test point, not a learner-confirmed physical tray layout. Rejected previous Place=(160,200) mm as radially unreachable. This is sufficient geometry for the **initial ideal planar FK/IK exercises**.

**Intentionally deferred by learner:** numerical tray/part envelopes, heights, grip loads, mounting footprint, final joint stops, and physical placement. Avoid reopening these details in the initial teaching stage. The **engineering-grade requirements and full Issue #6 acceptance criteria remain OPEN** until later mechanical design / collision-aware evaluation; do not mislabel placeholder values as accepted specs.

**Next immediate learning task:** concise conceptual ROS 2 host → local motor controller → actuator/encoder feedback and watchdog separation (one simple diagram and one meaningful check); then begin independently implemented 2R FK/IK in Week 3 using the illustrative XY test points and explicit assumptions.

**Schedule boundary:** PD torque/second-order numerical work paused by agreement 2026-11-04. Brief ROS/local controller architecture review follows v0 workcell decision; Weeks 3–4 (Nov 9–22) independent 2R FK/IK in [Issue #3](https://github.com/hamora1370/Physical-AI/issues/3) remains mandatory. Guided P exercise was completed and evidenced in [2026-11-04 control note](../evidence/2026-11-04-scara-discrete-p-simulation.md).

## G. J1 power transmission preference — 2026-11-30 (corrected)

**Learner clarification (explicit):** for J1, favor **beltless, coaxial transmission from the motor (optionally through a gearbox) to the J1 output shaft**. The learner did **NOT** request elimination of the gearbox or insist on a motor-to-joint 1:1 torque-motor design. An appropriate **gear reduction remains expressly allowed** and its ratio/type will be determined after torque, speed, stiffness, space and cost assessment.

**Motivation stated by the learner:** eliminating the belt avoids its tension-related extra radial load on pulley-shaft bearings and reduces a potential source of compliance / perceived play. This remains a learner design preference, **not final hardware selection**.

**Candidate configurations for comparison:**

1. **Motor + coaxial gearbox + separately supported J1 shaft**, connected using a suitably torsionally stiff coupling (or another engineered compact interface). Gear reduction is allowed and the preferred starting alternative to check; the output shaft's own bearing arrangement reacts the arm's bending/overturning moment instead of passing it by default into motor/gearbox bearings.
2. **Motor + coaxial gearbox with rated integral output bearing**, only if its manufacturer supports the required axial/radial and overturning moment loads; a separate supported shaft may still be preferable.
3. **True 1:1 direct motor-to-shaft** only if peak/continuous torque and size make it viable; it is **not** the learner's required choice.
4. **Belt transmission** remains an alternate contingency if design evidence later justifies it; user preference is to avoid it.

**Engineering considerations:** properly tensioned timing belts can have low backlash but add elasticity and radial pretension loads; a geared beltless drive removes belt effects, **not gearbox backlash or torsional compliance**. Planetary, strain-wave, cycloidal, and other gearboxes have varying backlash, efficiency and rigidity. Distinguish motor-angle from **actual output J1 angle** when specifying encoders, especially with gear reduction. Review gearbox load ratings, shaft bearings, torque/speed/acceleration, coupling alignment, stiffness and cost before approval.

**Current decision:** **beltless and gearbox-permitted** J1 transmission, preliminary preference for a separately supported output shaft with motor/gearbox driving it coaxially. Ratio, gearbox type, bearing configuration and coupling are not yet specified or validated. No hardware tested or purchased.

**Next engineering exercise:** establish bending/axial load path through J1 output bearings and the torque-only path through any motor/gearbox coupling in a conceptual cross-section, then assess geared motor options.

## H. J3 motor placement — 2026-12-01 provisional engineering choice

**User delegated the J3 packaging choice to the assistant. Selected for the next conceptual CAD/sizing iteration:** place the **J3 vertical-axis drive motor on Link 2 near J2**, and retain the Z leadscrew, linear guide, carriage, J4 and gripper at the **distal end of Link 2**. Drive J3 using a short, enclosed, properly tensioned **synchronous timing belt**, with independently supported screw/pulley bearings and a dedicated tensioning adjustment. The motor moves with Link 2 when J2 rotates; it is **not base-mounted**. This is a layout proposal, not proof it will physically fit.

**Scope note:** user explicitly prefers **no belt in J1**; using a short belt to drive J3 does **not** reverse that J1 decision. A near-tool coaxial J3 motor/lead-screw is a simpler fallback if belt packaging, backlash/compliance, serviceability or minimal-system cost makes remote drive impractical. Do not assume J3 timing-belt backlash is zero, nor omit radial belt preload on bearings.

**Correcting the mass-relocation interpretation:** the 0.50kg J3 assembly in the revised moving-mass scenario is **not** all relocatable. As a sensitivity example, only **0.20kg motor** is moved from a distal radius `r=0.24m` to a more plausible proximal Link-2 centroid `r=0.17m` (~40mm beyond J2), while 0.30kg of J3 mechanics stays near the tool. This changes previous illustrative fully extended J1 inertia `0.0810567→0.0753167kg·m²` (−7.1% **before** adding belt/pulley/tensioner mass), and for the chosen 90° in 1.0s gives ideal J1 acceleration torque `0.5093→0.4732Nm`. At rest, static J1 bending moment reduces `3.7543→3.6170Nm` before additional hardware mass. The relocatable motor's isolated contribution to J2 rotational inertia changes by `0.2*(0.11²−0.04²)=0.00210kg·m²`. These numbers are illustrative only; actual motor mass/position, interference with J2, belt path and supporting structure must be validated in CAD.

**Safety and accuracy gates:** motor-to-screw belt and screw drive must be qualified for tension-induced bearing loads, compliance/positioning, low-speed drive torque and vertical-axis holding. Include J3 home/limits and safe **power-loss anti-drop** strategy (brake, gravity-safe mechanism, counterbalance, or other engineered protective method); never assume a ball screw is self-locking. Consider clearance between proximal J3 motor, J2 assembly, J4 cables and moving Z components. Actual architecture choice will be revised if CAD proves it not suitable.

**Immediate next sizing action:** update the parametric BOM and XY mass distribution with the remote-motor architecture, include belt/pulley/tensioner mass, then check J1/J2 peak and RMS motion torque and bearing stiffness. Keep all dimensions/weights provisional until CAD and parts are confirmed.
