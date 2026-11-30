# Next session — SCARA-01

**Updated:** 2026-11-30  
**Quarter:** Y1 / Q1 (ends 2027-01-24)  
**Next focused work:** resume mechanical [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) after ROS environment inventory.

## Next ONE teaching action

**Confirm one illustrative J1 motion-time assumption, not a physical workcell commitment.** The learner's beltless, gearbox-permitted J1 comparison now has [preliminary inertia and 5:1 / 10:1 / 20:1 screening calculations](docs/evidence/2026-11-30-scara-j1-gear-ratio-screening.md). With candidate 130/110 mm links and deliberately provisional moving masses, fully extended J1 inertia is ~0.022148 kg*m²; a 90° rest-to-rest triangular-speed move demands ~0.139 Nm acceleration torque / 30rpm peak at 1.0s, versus ~0.557 Nm / 60rpm at 0.5s. These numbers exclude drivetrain rotor/gear inertia, other joint motion, friction and component life. Ask which **screening scenario** (gentle 1.0s or faster 0.5s) to take into first-pass drive sizing; it is not a physical tray or cycle-time specification. Then study a realistic motor torque-speed curve and 5:1 vs 10:1 gearhead, shaft bearing combined loads, encoder location, backlash and Iranian quote. Do not select/buy hardware based on the toy torque values; retain both ratios as candidates.

## Environment check now recorded

[2026-11-30 PhysicalAI ROS 2 readiness evidence](docs/evidence/2026-11-30-physicalai-ros-environment-readiness.md): **learner-reported** WSL distro `PhysicalAI`, Ubuntu 26.04.1, ROS 2 Lyrical after sourcing, installed `ros-lyrical-desktop` and `ros-dev-tools`, discoverable `ros2` and `rviz2` executables. **RViz GUI+3D grid rendered successfully** with `QT_QPA_PLATFORM=xcb rviz2` (user-supplied screenshot, ~31 fps, OpenGL 4.5), resolving the earlier `Invalid parentWindowHandle` rendering failure. No TF publisher is shown, so `Fixed Frame: map` / `No tf data` warn is expected; URDF/TF robot observation remains untested. **`gz`/`gazebo` commands not found** on PATH; no Gazebo simulation run or installation requested. The environment readiness inventory and RViz GUI check are complete; proceed to #6.

## Current learning evidence and unfinished gates

- [2026-11-30 analytic IK checkpoint](docs/evidence/2026-11-30-scara-analytic-ik-roundtrip-user-report.md): learner-reported **9/9 tests PASS**, with both elbow branches' IK→FK at Place (120,140) mm. New analytic IK implementation and test are learner-local WSL files, not yet committed in GitHub.
- [Issue #3](https://github.com/hamora1370/Physical-AI/issues/3) stays **OPEN**: code commit/review, workspace edges and invalid/unreachable targets, assumed joint limits, iterative non-convergence reporting. Learner explicitly postponed these to move on.
- [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) remains **OPEN**. Learner's provisional **beltless J1 transmission with gearbox permitted** preference is recorded in [SCARA requirements v0](docs/projects/SCARA-01-REQUIREMENTS-v0.md) and Issue #6; next verify support bearing load path and motor feasibility. The [J1 ratio-screening evidence](docs/evidence/2026-11-30-scara-j1-gear-ratio-screening.md) builds on the [gravity/bending/inertia checkpoint](docs/evidence/2026-11-28-scara-gravity-bending-and-inertia.md). All size/speed figures remain unapproved assumptions; avoid repetitive arithmetic drills.
- [Q1 scope ADR-0003](docs/decisions/ADR-0003-Q1-scope-and-simulation-fallback.md): Q1 physical prototype not required. ROS/URDF visualization/simulation remains a target, but executable presence alone does not validate GUI, robot motion or Gazebo; evidence-based kinematic fallback is allowed only with explicitly unmet gates.
- [Archived history](docs/evidence/2026-11-28-next-session-history.md). Preferred style: one engineering concept and meaningful qualitative exercise at a time.
