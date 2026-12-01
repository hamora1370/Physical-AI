# SCARA-01 J1 moving-mass budget correction — 2026-12-01

**Context:** [Mechanical Issue #6](https://github.com/hamora1370/Physical-AI/issues/6). The learner objected, correctly, that the previous **0.70 kg illustrative total** omitted or understated the complete moving J2 drive, J3 vertical motion assembly, J4 wrist drive, gripper, cable brackets and payload. The earlier model is now considered **under-scoped for mechanical sizing**, although it remains a valid introductory math exercise. This is a new **2.00 kg hypothetical screening budget, NOT user-approved actual mass** or CAD evidence.

## Component budget and moment-arm assumptions (J1 rotating whole assembly, J2 fixed at extension)

- L1=130 mm, L2=110 mm (candidate geometry; not physical measurements).
- J1 motor+gearhead fixed to base is **not part of rotating arm inertia**, but output shaft, hubs and rotating fasteners (if any) must eventually be included.
- J2 motor+gearhead on arm1 rotates with J1. The J3 linear module and its motor, J4 reducer, gripper, end-effector and payload can rotate with J1 depending on exact transmission; their actual positions are **architecture-dependent**.
- Conservative simplification in this scenario: J3 is lumped at r=240mm, even though its actual motor could be closer to J2. Link2 is modeled as a uniform beam spanning r=130–240mm. Wiring/brackets are lumped at r=170mm.

| Component | Assumed m, kg | J1 radial model | J contribution kg·m² | Static mass×radius kg·m |
|---|---:|---|---:|---:|
| Link1 (uniform) | 0.20 | r 0–0.13m | 0.0011267 | 0.01300 |
| J2 drive | 0.40 | r=0.13m | 0.0067600 | 0.05200 |
| Link2 (uniform) | 0.18 | r 0.13–0.24m | 0.0063420 | 0.03330 |
| J3 vertical axis assembly | 0.50 | lump r=0.24m | 0.0288000 | 0.12000 |
| J4 wrist drive | 0.25 | lump r=0.24m | 0.0144000 | 0.06000 |
| Gripper mechanism | 0.25 | lump r=0.24m | 0.0144000 | 0.06000 |
| Payload | 0.10 | lump r=0.24m | 0.0057600 | 0.02400 |
| Brackets/wiring | 0.12 | lump r=0.17m | 0.0034680 | 0.02040 |
| **Total** | **2.00** | | **0.0810567** | **0.38270** |

**Revised outputs:** J1 max-extension `J_load=0.0810567kg·m²`; total static gravity force ~19.62N; horizontal bending moment due to gravity `M=0.38270×9.81=3.7543Nm`. At two bearing centers with vertical spacing h=40mm, the **pure-moment radial reaction couple component** `M/h=93.9N` per bearing, before other reaction loads and dynamic effects. **Ideal gravity yaw torque remains zero** for a vertical J1 axis.

With previous learner-selected 90° in 1.0s symmetric triangular-speed example, `alpha_peak=2*pi=6.2832rad/s²`, `omega_peak=30rpm`:
`T_load,inertia=0.0810567×6.2832=0.5093Nm` for J1 alone with q2 fixed and all masses rigidly following its rotation.

Illustrative external-load-only motor torques at assumed gearhead eta=0.90:
- 5:1 → 0.11318Nm at 150rpm peak
- 10:1 → 0.05659Nm at 300rpm peak
- 20:1 → 0.02829Nm at 600rpm peak
These exclude motor and gearbox input/output inertias, motion of J2, friction, cyclic torque RMS, flexibility/jerk, mechanical shocks, safety margins and controller dynamics. Do not claim selection of motor or ratio from these values.

For an example servo rotor J=2.0e-6kg·m², hypothetical reflected external load ratio `J_load/(N²J_motor)` = **1621:1 (5:1), 405:1 (10:1), 101:1 (20:1)**, *before reducer reflected inertia*; those exceed an example 30:1 load-inertia guidance in a prior LS motor family source. That guideline is NOT a universal hard limit and its applicability to a chosen motor and drive must be verified. No specific 50W servo / ratio is confirmed viable.

## Why this correction matters

**J3 near the tool** can dominate J1 inertia: the assumed 0.5kg at r=.24m contributes 0.0288kg·m² (~35.5% of new J1 total), greater than either rigid link. Moving J3 motor mass nearer J2 reduces inertia quadratically; packaging or remote transmission may offset with other mechanics. Do not optimize J1 before considering J2/J3 mechanical arrangement.

**Earlier 10mm output shaft / 40mm bearing spacing are geometry placeholders, not approved design sizes.** Static overturning moment and bearing couple component are now ~3.35x prior study, and full dynamics require verification. Shaft strength and structural stiffness are different acceptance criteria.

## Next engineering action

Create a **parametric rotating Bill of Masses** for J1 with a rough **radial position**, even without final CAD (e.g. minimum/central/maximum cases); keep geometry and joint placements as design hypotheses. Then use realistic q1/q2 duty and actuator-inertia data for motor/gearhead sizing. Review support stiffness, preload and deflection with the increased bending moment before ordering any bearings or motor. Do not ask for detailed tray dimensions or force fixed product/brand selection.
