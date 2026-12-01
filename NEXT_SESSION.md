# Next session — SCARA-01

**Updated:** 2026-11-30  
**Quarter:** Y1 / Q1 (ends 2027-01-24)  
**Next focused work:** resume mechanical [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) after ROS environment inventory.

## Next ONE teaching action

**Continue J1/J2 sizing with a provisional proximal J3 motor layout, not more vendor shopping.** Learner delegated the J3 packaging choice. Assistant chose **J3 drive motor on Link 2 near J2**, with the leadscrew/vertical guide/carriage at the distal J3 tool axis and a short timing-belt drive contained within Link 2. This does **not** change the beltless **J1** architecture. Source: [requirements section H](docs/projects/SCARA-01-REQUIREMENTS-v0.md). This is a conceptual CAD/sizing choice, **not hardware/CAD validated**. Fallback if package/tension/compliance fails: compact motor coaxial to J3 screw at distal Link 2.

Correct earlier oversimplification: cannot move entire ~0.50kg hypothetical J3 mechanism to J2; only motor is potentially relocated. Example motor m=0.20kg center moves r=.24→.17m (Link 2, ~40mm from J2), from hypothetical full-extension baseline J1 inertia 0.0810567→**0.0753167kg·m²** (~7.1% lower *before added belt/pulley/support mass*). J1 90° in 1s load inertia torque 0.5093→**0.4732Nm**, static overturning 3.7543→**3.6170Nm**. Remaining rail/screw/carriage and J4/gripper stay distal. Reduced J2 inertia for displaced 0.2kg motor by ~0.00210kg·m². **Do not treat hypothetical mass or location as confirmed, and don't cite prior 25% entire-J3 shift as realistic.**

**Single next engineering task:** revise the parametric BOM with **distal/non-relocatable** vs **movable motor** masses and added belt/tensioner hardware; compare J1/J2 peak torque and shaft/bearing stiffness under this updated layout. Include J3 gravity-safe power-loss holding/braking/stop planning, pulley bearing belt pretension, and J2 motor clearance when design advances. No new mechanical component is yet chosen or purchased. No additional arbitrary student numerical exercises.

## Environment check now recorded

[2026-11-30 PhysicalAI ROS 2 readiness evidence](docs/evidence/2026-11-30-physicalai-ros-environment-readiness.md): **learner-reported** WSL distro `PhysicalAI`, Ubuntu 26.04.1, ROS 2 Lyrical after sourcing, installed `ros-lyrical-desktop` and `ros-dev-tools`, discoverable `ros2` and `rviz2` executables. **RViz GUI+3D grid rendered successfully** with `QT_QPA_PLATFORM=xcb rviz2` (user-supplied screenshot, ~31 fps, OpenGL 4.5), resolving the earlier `Invalid parentWindowHandle` rendering failure. No TF publisher is shown, so `Fixed Frame: map` / `No tf data` warn is expected; URDF/TF robot observation remains untested. **`gz`/`gazebo` commands not found** on PATH; no Gazebo simulation run or installation requested. The environment readiness inventory and RViz GUI check are complete; proceed to #6.

## Current learning evidence and unfinished gates

- [2026-11-30 analytic IK checkpoint](docs/evidence/2026-11-30-scara-analytic-ik-roundtrip-user-report.md): learner-reported **9/9 tests PASS**, with both elbow branches' IK→FK at Place (120,140) mm. New analytic IK implementation and test are learner-local WSL files, not yet committed in GitHub.
- [Issue #3](https://github.com/hamora1370/Physical-AI/issues/3) stays **OPEN**: code commit/review, workspace edges and invalid/unreachable targets, assumed joint limits, iterative non-convergence reporting. Learner explicitly postponed these to move on.
- [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) remains **OPEN**. [Latest 1s J1 drive screen](docs/evidence/2026-11-30-scara-j1-1sec-motor-gearhead-screening.md) retains 5:1 and 10:1 as candidate ratios. Learner's provisional **beltless J1 transmission with gearbox permitted** preference is recorded in [SCARA requirements v0](docs/projects/SCARA-01-REQUIREMENTS-v0.md) and Issue #6; next verify support bearing load path and motor feasibility. The [J1 ratio-screening evidence](docs/evidence/2026-11-30-scara-j1-gear-ratio-screening.md) builds on the [gravity/bending/inertia checkpoint](docs/evidence/2026-11-28-scara-gravity-bending-and-inertia.md). All size/speed figures remain unapproved assumptions; avoid repetitive arithmetic drills.
- [Q1 scope ADR-0003](docs/decisions/ADR-0003-Q1-scope-and-simulation-fallback.md): Q1 physical prototype not required. ROS/URDF visualization/simulation remains a target, but executable presence alone does not validate GUI, robot motion or Gazebo; evidence-based kinematic fallback is allowed only with explicitly unmet gates.
- [Archived history](docs/evidence/2026-11-28-next-session-history.md). Preferred style: one engineering concept and meaningful qualitative exercise at a time.
