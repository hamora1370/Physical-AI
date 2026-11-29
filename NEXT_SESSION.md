# Next session — SCARA-01

**Updated:** 2026-11-30  
**Quarter:** Y1 / Q1 (ends 2027-01-24)  
**Immediate priority:** environment readiness check for the PhysicalAI WSL2 distro, then resume mechanical [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6).

## Next ONE action — time-boxed environment check

**Collect actual environment evidence before installing software.** From the `PhysicalAI` WSL2 distro, check Linux release; `ROS_DISTRO` and `/opt/ros`; installed `ros-lyrical-desktop`, `ros-dev-tools`, and ROS 2 command availability; discover presence of `rviz2`, `gz`, and `gazebo`; capture outputs. Do not assume RViz/Gazebo were installed or working from previous talker/listener checks. Aim for a brief, ~30-minute readiness check, not a mandatory installation session. Link outcome to [Issue #2](https://github.com/hamora1370/Physical-AI/issues/2) / [ADR-0003](docs/decisions/ADR-0003-Q1-scope-and-simulation-fallback.md).

**Following this check:** return to mechanical [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) (J1 shaft/bearing load path, structural stiffness, transmissions, candidate measured-state-capable actuators/encoders). Encoder vs homing should appear **in that mechanical/feedback sequence**, not as an unscheduled standalone lesson before environment readiness.

## Latest evidence and limits

- [2026-11-30 analytic IK checkpoint](docs/evidence/2026-11-30-scara-analytic-ik-roundtrip-user-report.md): learner-reported 9/9 root unittest PASS, including Place (120,140) mm IK→FK for both elbow branches. Original FK tests remain verified. IK analytic source and new root IK test are **local to learner WSL** and have not been committed/reviewed in GitHub; they printed diagnostic angles on import.
- [Issue #3](https://github.com/hamora1370/Physical-AI/issues/3) stays **OPEN** for code review/commit, boundaries, unreachable, limits, and numerical solver failure statuses. The learner explicitly chose to pause IK checks to study newer topics; do not imply closure.
- [Mechanical concepts evidence](docs/evidence/2026-11-28-scara-gravity-bending-and-inertia.md): gravity/overturning moment, single-axis inertia and motor mass placement. No physical hardware is verified.
- [Q1 scope ADR-0003](docs/decisions/ADR-0003-Q1-scope-and-simulation-fallback.md): physical prototype not required; J4 dynamic simulation optional; ROS/URDF preferred, kinematic fallback only after documented blocker and without marking unperformed simulation PASS.
- [Archived earlier resume points](docs/evidence/2026-11-28-next-session-history.md). Style: one practical concept or check at a time, avoid duplicate administrative work.
