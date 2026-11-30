# Next session — SCARA-01

**Updated:** 2026-11-30  
**Quarter:** Y1 / Q1 (ends 2027-01-24)  
**Next focused work:** resume mechanical [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) after ROS environment inventory.

## Next ONE teaching action

**SCARA-01 J1 support design — make a mechanical cross-section decision.** Reuse earlier learner work: arm weight on horizontally extended SCARA causes a bending/overturning moment on vertical J1 shaft/bearing support, while ideal gravity torque about that axis is zero. Compare one bearing vs vertically separated bearing pair and the load path from printed link into the metallic shaft/base. Ask for one qualitative reasoned choice of support layout; then add transmission, gearing, encoder placement and backlash stepwise, avoiding unverified material/dimension claims. Later link this back to joint measured-state and homing. No hardware fabrication or purchase required in Q1.

## Environment check now recorded

[2026-11-30 PhysicalAI ROS 2 readiness evidence](docs/evidence/2026-11-30-physicalai-ros-environment-readiness.md): **learner-reported** WSL distro `PhysicalAI`, Ubuntu 26.04.1, ROS 2 Lyrical after sourcing, installed `ros-lyrical-desktop` and `ros-dev-tools`, discoverable `ros2` and `rviz2` executables. **RViz GUI+3D grid rendered successfully** with `QT_QPA_PLATFORM=xcb rviz2` (user-supplied screenshot, ~31 fps, OpenGL 4.5), resolving the earlier `Invalid parentWindowHandle` rendering failure. No TF publisher is shown, so `Fixed Frame: map` / `No tf data` warn is expected; URDF/TF robot observation remains untested. **`gz`/`gazebo` commands not found** on PATH; no Gazebo simulation run or installation requested. The environment readiness inventory and RViz GUI check are complete; proceed to #6.

## Current learning evidence and unfinished gates

- [2026-11-30 analytic IK checkpoint](docs/evidence/2026-11-30-scara-analytic-ik-roundtrip-user-report.md): learner-reported **9/9 tests PASS**, with both elbow branches' IK→FK at Place (120,140) mm. New analytic IK implementation and test are learner-local WSL files, not yet committed in GitHub.
- [Issue #3](https://github.com/hamora1370/Physical-AI/issues/3) stays **OPEN**: code commit/review, workspace edges and invalid/unreachable targets, assumed joint limits, iterative non-convergence reporting. Learner explicitly postponed these to move on.
- [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) remains **OPEN**. Prior [gravity/bending/inertia checkpoint](docs/evidence/2026-11-28-scara-gravity-bending-and-inertia.md) is the starting point; avoid repetitive numeric drills.
- [Q1 scope ADR-0003](docs/decisions/ADR-0003-Q1-scope-and-simulation-fallback.md): Q1 physical prototype not required. ROS/URDF visualization/simulation remains a target, but executable presence alone does not validate GUI, robot motion or Gazebo; evidence-based kinematic fallback is allowed only with explicitly unmet gates.
- [Archived history](docs/evidence/2026-11-28-next-session-history.md). Preferred style: one engineering concept and meaningful qualitative exercise at a time.
