# Next session — SCARA-01

**Updated:** 2026-11-30  
**Quarter:** Y1 / Q1 (ends 2027-01-24)  
**Current teaching focus:** measured joint state, encoder reference and homing (SN01 / C01), connecting the SCARA mechanical design to robot feedback.

## Next ONE teaching action

**How can SCARA-01 know the actual J1 angle immediately after power-on?** Explain absolute versus incremental encoders, motor-side versus joint-side feedback, the role of gear ratio and backlash, and why an incremental encoder without persistent reference normally needs a safe homing/calibration procedure. Start with one qualitative J1 thought experiment rather than another IK calculation or ROS infrastructure check. No hardware is assumed.

## Latest evidence / work remaining

- [2026-11-30 two-branch analytic IK checkpoint](docs/evidence/2026-11-30-scara-analytic-ik-roundtrip-user-report.md): **learner-reported 9/9 Python unit tests PASS** in their WSL checkout. `test_ik_fk_roundtrip` exercised `up` and `down` branches of Place (120,140) mm; both yielded x=0.120000,y=0.140000m when fed into FK. Previous eight FK tests also pass. The test output includes joint angle prints on importing `scara_ik_analytic.py`, a minor side effect still to clean up.
- Analytical IK script `exercises/01_robot_math/scara_ik_analytic.py` and root test `tests/test_scara_ik_analytic.py` are **currently reported as local WSL files, not yet committed** to GitHub; exact code and full boundary coverage not independently inspected.
- [Issue #3](https://github.com/hamora1370/Physical-AI/issues/3) remains **OPEN**: code commit/review, unreachable and radial boundary targets, joint limits, and explicit iterative numerical failure status still pending. User **explicitly requested a pause on IK and to move to newer topics**; do not insist on completing it in the next teaching session. Leave follow-up visible in issue/evidence, not the next teaching action.
- Prior [mechanical bending/inertia checkpoint](docs/evidence/2026-11-28-scara-gravity-bending-and-inertia.md) supports future shaft/bearing and actuator design; [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) is still open.
- [Q1 plan](docs/roadmap/Q1-2026-10.md) / [ADR-0003](docs/decisions/ADR-0003-Q1-scope-and-simulation-fallback.md): no Q1 physical build; RViz/Gazebo environment readiness still unverified. ROS/URDF preferred, evidence-based fallback permitted without calling unperformed gates passed.
- Historical details: [2026-11-28 resume archive](docs/evidence/2026-11-28-next-session-history.md), [Jacobian IK evidence](docs/evidence/2026-11-28-scara-jacobian-ik-checkpoint.md).

## Guiding style

One engineering concept and one meaningful qualitative check at a time. Treat `q_commanded`, `q_motor_measured`, and `q_joint_measured` as distinct, and connect them to mechanical backlash, safety and eventual observed-state logs. Avoid repeated math drills or unnecessary bookkeeping.
