# SCARA-01 J1 torque/speed and beltless gear-ratio screening — 2026-11-30

**Track:** Y1/Q1, [mechanical Issue #6](https://github.com/hamora1370/Physical-AI/issues/6). **Status:** illustrative sizing estimate using unverified assumed masses, NOT motor purchase advice or acceptance test. **Transmission decision:** no belt preferred; gearbox permitted, with provisional comparison of coaxial 5:1 / 10:1 / 20:1 reduction.

## Basis from current project

- Reference candidate geometry: L1=0.13 m, L2=0.11 m. The fully extended 2R arm is r=0.24 m.
- Previously exercised (but not measured) learning examples for mass and inertia: link1 m=0.15 kg at L1, J2 mass m=0.20 kg at r=0.13m, point-payload m=0.10kg at r=0.24m; see [gravity/bending/inertia checkpoint](2026-11-28-scara-gravity-bending-and-inertia.md).
- **Additional, not user-approved hypotheses for this calculation only:** second straight uniform link m=0.10 kg (its COM is L1+L2/2 from J1); wrist plus gripper m=0.15 kg at r=0.24m; payload m=0.10 kg at r=0.24m. Both link masses idealized as slender uniform line masses. J2 orientation fixed at q2=0 for maximum extension. No motor/gearbox mass on base enters moving-link inertia.
- No CAD, part weights, mass properties, speed requirements, acceleration limits, motor curves or mechanical bearing product is validated.

## Scalar inertia about vertical J1 at full extension

| Contribution | Formula | Inertia (kg*m^2) |
|---|---|---:|
| Link1 uniform m=0.15kg | m*L1²/3 | 0.0008450 |
| J2 lump m=0.20kg | m*L1² | 0.0033800 |
| Link2 uniform m=0.10kg | m*(L1² + L1*L2 + L2²/3) | 0.0035233 |
| Wrist/gripper lump m=0.15kg | m*(L1+L2)² | 0.0086400 |
| Payload lump m=0.10kg | m*(L1+L2)² | 0.0057600 |
| **Total** | | **0.0221483** |

At full extension, model center-of-mass radial mass moment is (0.15*(0.13/2)+0.20*.13+0.10*(.13+.11/2)+0.15*.24+0.10*.24)=0.11425 kg*m. Thus approximate **static bending moment on J1 supports** is 0.11425*9.81=**1.1208 N*m** about a horizontal axis, while *ideal gravity torque about vertical J1 yaw is zero*. The total static vertical weight is ~6.87 N. Bearings should be assessed for combined load with actual geometry, accelerations and dynamic forces; this is not a bearing life sizing.

## Hypothetical joint move

Assume 90° (pi/2 rad) of J1 rotation from rest to rest with an ideal symmetric triangular velocity profile, fixed J2, no additional disturbance. For total travel time t:

- alpha_peak = 4*(pi/2)/t² = 2pi/t² rad/s².
- omega_peak = 2*(pi/2)/t = pi/t rad/s.
- tau_joint,inertia = 0.0221483333*alpha_peak N*m.
- No gravity yaw torque in ideal horizontal SCARA. This calculation **excludes** torque from J2 simultaneous motion, gear rotor/input inertia, motor reflected inertia, friction, bearings, seal drag, dynamic disturbances, efficiency variability, coupling and control error.

| Total movement (s) | Peak joint speed (rpm) | Peak joint inertial torque (N*m) |
|---:|---:|---:|
| 2.00 | 15 | 0.03479 |
| 1.50 | 20 | 0.06185 |
| 1.00 | 30 | 0.13916 |
| 0.75 | 40 | 0.24740 |
| 0.50 | 60 | 0.55665 |

This simple profile has instantaneous acceleration changes at the beginning, midpoint and end (jerk discontinuities). Actual motion needs smoothed acceleration and physical limits; its peak acceleration may differ for the same total duration.

## 5:1 vs 10:1 vs 20:1, motor-side ideal demand

As a **single uniform comparative assumption**, let nominal gearbox efficiency eta=0.90 for all three ratios. This value is not a manufacturer rating and may vary by size, speed, lubrication and load. Motor speed peak = N * joint speed peak; ideal motor torque for external inertial joint load = joint torque/(N*eta).

| Move | N | Peak motor speed | Motor torque for external load only |
|---|---:|---:|---:|
| 90°/1.0 s | 5 | 150 rpm | 0.03092 N*m |
| 90°/1.0 s | 10 | 300 rpm | 0.01546 N*m |
| 90°/1.0 s | 20 | 600 rpm | 0.00773 N*m |
| 90°/0.5 s | 5 | 300 rpm | 0.12370 N*m |
| 90°/0.5 s | 10 | 600 rpm | 0.06185 N*m |
| 90°/0.5 s | 20 | 1200 rpm | 0.03092 N*m |

**Critical omitted drivetrain torque**: accelerating the motor rotor and gearbox input inertia requires additional motor torque, with rotor `tau_m,rotor = J_m*alpha_motor = J_m*N*alpha_joint`. Thus increasing N reduces motor torque due to output external load while increasing torque needed to accelerate its own rotor, and gearbox input inertia and friction can be important. Other Q1 loads may dominate the lightweight preliminary calculation. Do not claim 20:1 is categorically best.

## Selection direction and checks

- Initial comparison should prioritize **low-backlash, beltless, inline planetary 5:1 vs 10:1**. Evaluate 20:1 if a motor torque curve, reduction efficiency, stiffness, sizing or packaging motivates it. For illustration a 0.5s move creates 0.557 N*m joint inertial peak. A very rough screening envelope with ×2–3 margin on that ONE load component would be 1.1–1.7 N*m, **not an approved output torque specification or reliable factor of safety for all load cases**.
- Do not finalize ratio until physical or CAD mass properties, allowable move time and smooth trajectory, typical and worst J2 simultaneous motion, motor continuous and peak torque-speed curves/rotor inertia, gearhead peak/continuous rating, cyclic duty and heating, backlash and stiffness, gearbox efficiency, shaft/independent output support or integrated-bearing moment ratings, coupled loads and encoder location are known.
- Beware motor encoder reporting is not output joint feedback if gears/backlash/elasticity intervene. The learner specifically wants no belt but explicitly permits a gearbox.
- **Next one learner decision**: choose a provisional target for the 90° J1 move time (e.g. 1.0s gentle or 0.5s faster). This is not a requirement to freeze real pick/place cycle-time or tray geometry; only a screening motion assumption.
