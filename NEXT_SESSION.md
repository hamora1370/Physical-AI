# Next session — SCARA-01

**Updated:** 2026-11-30  
**Quarter:** Y1 / Q1 (ends 2027-01-24)  
**Next focused work:** resume mechanical [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) after ROS environment inventory.

## Next ONE teaching action

**Stay on J1 structural sizing, not vendor/model shopping.** Learner explicitly redirected work back to the engineering method after comparisons of LS servo and Iranian suppliers. [New 2026-12-01 shaft/bearing sizing checkpoint](docs/evidence/2026-12-01-scara-j1-shaft-bearing-preliminary-sizing.md): candidate J1 moving mass ~0.7kg (unverified) yields overturning moment 1.121N·m and vertical weight ~6.87N at extended position; 40mm separation yields ~28N bearing radial reaction couple component. With illustrative shaft torque *assumed* 1N·m, ideal d=8mm solid steel produces ~28.2MPa nominal von Mises vs d=10mm ~14.4MPa and (10/8)^4≈2.44x bending stiffness. **10mm steel shaft and 40mm support spacing are CAD placeholders**, not approved design; standard 6000 10×26×8mm is only a geometry candidate. Next compare bearing arrangement, shaft deflection, tilt / joint-output accuracy and carrier rigidity in one focused engineering step before moving back to gearbox motor peak/RMS curves. Continue preserving beltless, gearbox-allowed coaxial drivetrain and 90° in 1.0s educational sizing scenario. No shopping/listing searches unless user requests.

## Environment check now recorded

[2026-11-30 PhysicalAI ROS 2 readiness evidence](docs/evidence/2026-11-30-physicalai-ros-environment-readiness.md): **learner-reported** WSL distro `PhysicalAI`, Ubuntu 26.04.1, ROS 2 Lyrical after sourcing, installed `ros-lyrical-desktop` and `ros-dev-tools`, discoverable `ros2` and `rviz2` executables. **RViz GUI+3D grid rendered successfully** with `QT_QPA_PLATFORM=xcb rviz2` (user-supplied screenshot, ~31 fps, OpenGL 4.5), resolving the earlier `Invalid parentWindowHandle` rendering failure. No TF publisher is shown, so `Fixed Frame: map` / `No tf data` warn is expected; URDF/TF robot observation remains untested. **`gz`/`gazebo` commands not found** on PATH; no Gazebo simulation run or installation requested. The environment readiness inventory and RViz GUI check are complete; proceed to #6.

## Current learning evidence and unfinished gates

- [2026-11-30 analytic IK checkpoint](docs/evidence/2026-11-30-scara-analytic-ik-roundtrip-user-report.md): learner-reported **9/9 tests PASS**, with both elbow branches' IK→FK at Place (120,140) mm. New analytic IK implementation and test are learner-local WSL files, not yet committed in GitHub.
- [Issue #3](https://github.com/hamora1370/Physical-AI/issues/3) stays **OPEN**: code commit/review, workspace edges and invalid/unreachable targets, assumed joint limits, iterative non-convergence reporting. Learner explicitly postponed these to move on.
- [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) remains **OPEN**. [Latest 1s J1 drive screen](docs/evidence/2026-11-30-scara-j1-1sec-motor-gearhead-screening.md) retains 5:1 and 10:1 as candidate ratios. Learner's provisional **beltless J1 transmission with gearbox permitted** preference is recorded in [SCARA requirements v0](docs/projects/SCARA-01-REQUIREMENTS-v0.md) and Issue #6; next verify support bearing load path and motor feasibility. The [J1 ratio-screening evidence](docs/evidence/2026-11-30-scara-j1-gear-ratio-screening.md) builds on the [gravity/bending/inertia checkpoint](docs/evidence/2026-11-28-scara-gravity-bending-and-inertia.md). All size/speed figures remain unapproved assumptions; avoid repetitive arithmetic drills.
- [Q1 scope ADR-0003](docs/decisions/ADR-0003-Q1-scope-and-simulation-fallback.md): Q1 physical prototype not required. ROS/URDF visualization/simulation remains a target, but executable presence alone does not validate GUI, robot motion or Gazebo; evidence-based kinematic fallback is allowed only with explicitly unmet gates.
- [Archived history](docs/evidence/2026-11-28-next-session-history.md). Preferred style: one engineering concept and meaningful qualitative exercise at a time.
