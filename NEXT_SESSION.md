# Next session — SCARA-01

**Updated:** 2026-11-30  
**Quarter:** Y1 / Q1 (ends 2027-01-24)  
**Next focused work:** resume mechanical [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) after ROS environment inventory.

## Next ONE teaching action

**Use corrected conservative whole-moving-arm J1 mass budget; no motor/gear buying.** Learner challenged 2kg as optimistic. This older illustrative number is **superseded for engineering sizing** by unverified but more protective **4.5kg design calculation** and **6.0kg stress-test calculation**, detailed with per-subassembly mass and radial center-of-mass assumptions in [robust J1 mass budget](docs/evidence/2026-12-01-j1-mass-budget-robust-scenarios.md). These are not validated actual CAD masses, absolute safe maximums, probability bands or learner-approved product specifications. Evidence for the concern: a specific LS SAR5A 50W motor alone is ~0.38kg while a representative PLE060 planetary reducer alone is ~0.99kg, suggesting that earlier 0.4kg for a complete J2 drive was insufficient if that class of parts is used.

Keep candidate L1=.13m L2=.11m, J3 motor *on Link2 near J2* with short belt, distal Z support, J4 wrist and gripper. Fully extended with J2 fixed, 90° in 1.0s triangular-speed scenario:
- **4.5kg** -> J1 rotating inertia ~**0.15139 kg·m²**, ideal yaw load acceleration peak ~**0.951 N·m**, static overturning **7.559 N·m**, vertical weight **44.1N**, ideal 40mm support spacing pure moment couple **189N** per bearing.
- **6.0kg** -> ~**0.20104 kg·m²**, ideal yaw accel peak **1.263 N·m**, static overturning **10.060 N·m**, weight **58.9N**, ideal 40mm bearing couple **252N** per bearing.
- Previous ~0.7kg and 2.0kg examples are math history, **not current sizing baseline**. Earlier steel d=10mm / h=40mm bearing design, 10:1 gear ratio and 50W servo are unvalidated placeholders, not approved selections.

**Single next engineering activity:** produce a rough dimensioned mass/COM allocation for **J2 drive + J3 distal assembly + J4 drive/gripper** using actual CAD envelopes or verifiable subcomponent mass. Decide where to reduce distal actuator/gear mass, before another motor/bearing sizing pass. Then recompute J1/J2 coupled-acceleration and support deflection for both 4.5 and 6.0kg cases. Stay on mechanical engineering, no new supplier shopping unless the user requests it.

## Environment check now recorded

[2026-11-30 PhysicalAI ROS 2 readiness evidence](docs/evidence/2026-11-30-physicalai-ros-environment-readiness.md): **learner-reported** WSL distro `PhysicalAI`, Ubuntu 26.04.1, ROS 2 Lyrical after sourcing, installed `ros-lyrical-desktop` and `ros-dev-tools`, discoverable `ros2` and `rviz2` executables. **RViz GUI+3D grid rendered successfully** with `QT_QPA_PLATFORM=xcb rviz2` (user-supplied screenshot, ~31 fps, OpenGL 4.5), resolving the earlier `Invalid parentWindowHandle` rendering failure. No TF publisher is shown, so `Fixed Frame: map` / `No tf data` warn is expected; URDF/TF robot observation remains untested. **`gz`/`gazebo` commands not found** on PATH; no Gazebo simulation run or installation requested. The environment readiness inventory and RViz GUI check are complete; proceed to #6.

## Current learning evidence and unfinished gates

- [2026-11-30 analytic IK checkpoint](docs/evidence/2026-11-30-scara-analytic-ik-roundtrip-user-report.md): learner-reported **9/9 tests PASS**, with both elbow branches' IK→FK at Place (120,140) mm. New analytic IK implementation and test are learner-local WSL files, not yet committed in GitHub.
- [Issue #3](https://github.com/hamora1370/Physical-AI/issues/3) stays **OPEN**: code commit/review, workspace edges and invalid/unreachable targets, assumed joint limits, iterative non-convergence reporting. Learner explicitly postponed these to move on.
- [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) remains **OPEN**. [Latest 1s J1 drive screen](docs/evidence/2026-11-30-scara-j1-1sec-motor-gearhead-screening.md) retains 5:1 and 10:1 as candidate ratios. Learner's provisional **beltless J1 transmission with gearbox permitted** preference is recorded in [SCARA requirements v0](docs/projects/SCARA-01-REQUIREMENTS-v0.md) and Issue #6; next verify support bearing load path and motor feasibility. The [J1 ratio-screening evidence](docs/evidence/2026-11-30-scara-j1-gear-ratio-screening.md) builds on the [gravity/bending/inertia checkpoint](docs/evidence/2026-11-28-scara-gravity-bending-and-inertia.md). All size/speed figures remain unapproved assumptions; avoid repetitive arithmetic drills.
- [Q1 scope ADR-0003](docs/decisions/ADR-0003-Q1-scope-and-simulation-fallback.md): Q1 physical prototype not required. ROS/URDF visualization/simulation remains a target, but executable presence alone does not validate GUI, robot motion or Gazebo; evidence-based kinematic fallback is allowed only with explicitly unmet gates.
- [Archived history](docs/evidence/2026-11-28-next-session-history.md). Preferred style: one engineering concept and meaningful qualitative exercise at a time.
