# Next session — SCARA-01

**Updated:** 2026-11-30  
**Quarter:** Y1 / Q1 (ends 2027-01-24)  
**Next focused work:** resume mechanical [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) after ROS environment inventory.

## Next ONE teaching action

**J1 motor+gearhead compatibility gate, not another arbitrary torque calculation.** Learner chose a **90° J1 rest-to-rest move in 1.0 second** as provisional motor sizing scenario, continuing the **coaxial beltless gearbox-allowed** decision. The [new sizing and Iran market check](docs/evidence/2026-11-30-scara-j1-1sec-motor-gearhead-screening.md) gives full-extended-arm J≈0.022148 kg·m², peak J1 speed 30rpm and ideal inertial torque 0.139Nm. Using η=0.9 and an illustrative 50W servo rotor inertia 3.6×10^-6 kg·m² yields subtotal motor acceleration torques ~0.0310Nm @150rpm (5:1) or ~0.0157Nm @300rpm (10:1), **without motor-gear input inertia, friction, simultaneously moving J2 or life/duty**. Keep both ratios alive; 10:1 is a CAD placeholder, not chosen purchase.

**One next task:** compare the *real* 24–48V motor + matching gearbox + drive mechanical interfaces and torque-speed curves against the locally listed HBS57 closed-loop stepper alternative. Check shaft diameter, input clamp, flange bolt pattern, gearbox backlash/efficiency/output bearing max moment and continuously available speed torque before declaring any compatible pair. Leadshine ELVM4005 50W 0.16Nm rated reference has **unverified Iran supply**; the locally listed 57EBP105ALC+HBS57 package has 8mm shaft and 2.5Nm *holding* rating but lacks published speed/torque curve; Iranian listings have inconsistent, changing prices, so **old 8.664m toman price should not be treated as current**. This step should not become a purchase or finalized CAD requirement.

## Environment check now recorded

[2026-11-30 PhysicalAI ROS 2 readiness evidence](docs/evidence/2026-11-30-physicalai-ros-environment-readiness.md): **learner-reported** WSL distro `PhysicalAI`, Ubuntu 26.04.1, ROS 2 Lyrical after sourcing, installed `ros-lyrical-desktop` and `ros-dev-tools`, discoverable `ros2` and `rviz2` executables. **RViz GUI+3D grid rendered successfully** with `QT_QPA_PLATFORM=xcb rviz2` (user-supplied screenshot, ~31 fps, OpenGL 4.5), resolving the earlier `Invalid parentWindowHandle` rendering failure. No TF publisher is shown, so `Fixed Frame: map` / `No tf data` warn is expected; URDF/TF robot observation remains untested. **`gz`/`gazebo` commands not found** on PATH; no Gazebo simulation run or installation requested. The environment readiness inventory and RViz GUI check are complete; proceed to #6.

## Current learning evidence and unfinished gates

- [2026-11-30 analytic IK checkpoint](docs/evidence/2026-11-30-scara-analytic-ik-roundtrip-user-report.md): learner-reported **9/9 tests PASS**, with both elbow branches' IK→FK at Place (120,140) mm. New analytic IK implementation and test are learner-local WSL files, not yet committed in GitHub.
- [Issue #3](https://github.com/hamora1370/Physical-AI/issues/3) stays **OPEN**: code commit/review, workspace edges and invalid/unreachable targets, assumed joint limits, iterative non-convergence reporting. Learner explicitly postponed these to move on.
- [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) remains **OPEN**. [Latest 1s J1 drive screen](docs/evidence/2026-11-30-scara-j1-1sec-motor-gearhead-screening.md) retains 5:1 and 10:1 as candidate ratios. Learner's provisional **beltless J1 transmission with gearbox permitted** preference is recorded in [SCARA requirements v0](docs/projects/SCARA-01-REQUIREMENTS-v0.md) and Issue #6; next verify support bearing load path and motor feasibility. The [J1 ratio-screening evidence](docs/evidence/2026-11-30-scara-j1-gear-ratio-screening.md) builds on the [gravity/bending/inertia checkpoint](docs/evidence/2026-11-28-scara-gravity-bending-and-inertia.md). All size/speed figures remain unapproved assumptions; avoid repetitive arithmetic drills.
- [Q1 scope ADR-0003](docs/decisions/ADR-0003-Q1-scope-and-simulation-fallback.md): Q1 physical prototype not required. ROS/URDF visualization/simulation remains a target, but executable presence alone does not validate GUI, robot motion or Gazebo; evidence-based kinematic fallback is allowed only with explicitly unmet gates.
- [Archived history](docs/evidence/2026-11-28-next-session-history.md). Preferred style: one engineering concept and meaningful qualitative exercise at a time.
