# SCARA-01 — parameterized moving-mass allocation, J1/J2 COM and coupled-load screen (2026-12-01)

**Issue:** [#6](https://github.com/hamora1370/Physical-AI/issues/6).
**Status:** conceptual engineering screen based on **unapproved** component masses, proposed layout and nominal geometry, not CAD, real dimensions, verified assembly mass or accepted motor/bearing qualification. Supersedes the former ~2kg mass hypothesis for sizing. Follows the [4.5kg/6kg initial budget](2026-12-01-j1-mass-budget-robust-scenarios.md) and [J3 proximal motor design choice](../projects/SCARA-01-REQUIREMENTS-v0.md). **No purchase or approved final design.**

## Literature sanity checks, not a component selection

- The LS Mecapion SAR5A 50W servo motor is listed with 0.38kg mass by a specialist supplier: https://www.e-motionsupply.com/product_p/apm-sar5a.htm
- The Neugart PLE gearhead family manufacturer lists **PLE040** mass 0.4–0.5kg and **PLE060** 0.9–1.3kg depending on configuration: https://www.neugart.com/de-de/getriebe/economy-getriebe/ple . Motor+reducer+bearing/hub could plausibly approach or exceed the earlier J2 budget; **these are not a paired purchased kit or selected motor/gearbox**.
- A HIWIN MGN12H linear guide block is ~0.054kg and rail ~0.65kg/m; a single 150mm rail+block is ~0.1515kg before lead screw, screw bearings, carriage, support, fasteners, cabling and J3 belt: https://www.dks-bearing.com/hiwin-mgn12h-linear-guideways/ . This is only an order-of-magnitude reference and not a selected J3 mechanism.

## Chosen layout and moving-mass table

Candidate rigid fully extended planar lengths `L1=0.130m`, `L2=0.110m`. **J1 motor+gear reducer fixed to base excluded** from J1 moving mass, while **rotating output hub and shaft** are included. J2 motor/reducer are assumed mounted to Link1 at J2, so they contribute to J1 rotation but **not** to J2 output assembly rotation (neglect motor rotor, reducer internals, output hub and their rotational inertia). The proximal J3 motor is assumed mounted on Link2 at local `s=0.040m` from J2, driving distal Z screw via short J3 timing belt. J3 distal mechanism is approximated as a lump at `s=0.105m`; J4, gripper and payload at `s=0.110m`. J3 carriage translates in Z, but actual COM XY offset remains TBD. Brackets/wiring approximated at s=0.040m on Link2. Uniform idealized links (cross-section COM and intrinsic yaw polar moments neglected).

| Subassembly | Moving with J2 output? | Assumed COM X from J1 at q2=0 | Design mass kg | Stress mass kg |
|---|---|---:|---:|---:|
| J1 rotating hub/shaft | No | **0 mm (axisymmetric)** | 0.20 | 0.25 |
| Link1 uniform | No | 65 mm | 0.35 | 0.50 |
| J2 motor/gear/support on Link1 | No | 130 mm | 1.30 | 1.70 |
| Link2 uniform | Yes | 185 mm | 0.35 | 0.50 |
| J3 motor near J2 | Yes | 170 mm | 0.40 | 0.55 |
| Distal J3 Z module | Yes | 235 mm | 0.70 | 1.00 |
| J4 wrist drive | Yes | 240 mm | 0.55 | 0.70 |
| Gripper, powered | Yes | 240 mm | 0.40 | 0.50 |
| Payload, illustrative | Yes | 240 mm | 0.10 | 0.10 |
| Wiring/mounts/J3 transmission | Yes | 170 mm | 0.15 | 0.20 |
| **Total** | | | **4.50** | **6.00** |

**Important subtlety:** the symmetric output hub center of mass lies on J1 axis `r_COM≈0`; it can nonetheless have finite polar inertia. To retain continuity with earlier toy model, assume an *illustrative radius of gyration* `k=20mm` for its J1 polar inertia (`I=m k²`). Treating 20mm as an off-center COM for static bending would be incorrect; previous static-moment calculation overstated by 0.0392 and 0.04905 Nm respectively. No real hub geometry is known; this is a small approximation and should be replaced by CAD.

## Computed COM, inertias, initial gravity and bearing loads

Take the J1 x-axis along the fully extended arms. Link1 is uniform 0..L1 and Link2 uniform L1..L1+L2. For all bodies:
- `x_COM = sum(m*x)/M_total` with symmetric hub x=0.
- `I_J1 = I_hub + m_link1*L1²/3 + m_J2*L1² + m_link2*(L1² + L1*L2 + L2²/3) + Σ_other m_i r_i²`.
- At max extension the **gravity** overturning support moment `M_gravity=g Σ m x`. Ideal gravity yaw torque about vertical J1 remains zero.
- For the output link group that rotates relative to J2, local inertia `I_J2 = m_link2*L2²/3 + Σ_{attached link2} m_i s_i²`. It does **not** include stationary-on-Link1 J2 motor/gear support, though its rotor/gear internal dynamic terms remain unmodeled.

| Quantity | 4.5kg design | 6.0kg stress |
|---|---:|---:|
| Fully extended x_COM from J1 | **0.17033m** | **0.17008m** |
| J1 inertial load at q2=0 | **0.1513858kg*m²** | **0.2010433kg*m²** |
| J2 inertial load relative to J2, local Link2 group | **0.0227142kg*m²** | **0.0299717kg*m²** |
| Link2 attached group mass (moves with J2) | **2.65kg** | **3.55kg** |
| Link2 attached group COM distance s from J2 | **0.08689m** | **0.08606m** |
| Gravity support bending moment J1 at q2=0 | **7.5194Nm** | **10.0111Nm** |
| Gravity weight (axial for upright J1) | **44.145N** | **58.86N** |
| Gravity moment pure radial reaction couple at 40mm bearing separation | **188.0N** | **250.3N** |

For 4.5kg, J3 distal+J4+gripper+payload (mass 1.75kg) contributes **0.0991375kg*m² =65.49%** of J1 inertia; for 6kg, mass 2.30kg contributes **0.130105kg*m² =64.71%**. The distal group's contribution to local J2 inertia is about **90%**. A lighter J4/Z/gripper package offers higher inertial benefit per unit mass reduction than removing equal mass at J2.

Note bearing radial couples here account for static moment **only**; dynamic forces, vertical offsets, axial sharing, bearing clearance/preload/lifetime, shaft overhang, stiffness of 3D-printed housing and shock remain uncalculated. Earlier d=10mm / h=40mm are unapproved placeholders.

## Configuration-dependent, coupled J1/J2 planar dynamics (new screen)

Let `s` be distance from J2 along Link2 for attached link2 masses. Define `m_d` mass of Link2 plus all J3/J4/gripper/payload/wiring attached to Link2; `C=Σm*s` (including uniform link2 average s=L2/2); `D=I_J2`; `B=L1*C`; and `A=I_J1(q2=0)-2B`. Then the simplified rigid-2R planar mass matrix (holding J3 position and treating all distal masses as static rigid attachments, no actuator inertias) is:

`M11(q2)=A+2B cos(q2)`
`M12(q2)=M21(q2)=D+B cos(q2)`
`M22(q2)=D`

Corresponding yaw torques (gravity yaw terms zero for horizontal planar SCARA):
`tau1=M11*alpha1+M12*alpha2 - B sin(q2)*(2*omega1*omega2+omega2²)`
`tau2=M12*alpha1+D*alpha2 + B sin(q2)*omega1²`

This includes ideal Coriolis/centrifugal coupling; excludes rotor/gear reflected inertia, friction, gearbox elasticity, J3 moving and J4 spinning inertia, external forces and any emergency stop. At `q2=0`, `omega1=omega2=0` and `alpha1=alpha2=2*pi rad/s²` (both axes initially accelerate together), torque is `tau1=(M11+M12)*alpha` and `tau2=(M12+D)*alpha`.

| At q2=0, both axes start accelerating +2πrad/s² | 4.5kg | 6.0kg |
|---|---:|---:|
| M11 = initial I_J1 | 0.151386 | 0.201043 |
| M12 | 0.052647 | 0.069687 |
| M22 = I_J2 | 0.022714 | 0.029972 |
| **tau1 at start (N*m)** | **1.282** | **1.701** |
| **tau2 at start (N*m)** | **0.474** | **0.626** |
| If J1 accelerates alone and J2 holds position, J2 reaction torque (N*m) | **0.331** | **0.438** |

### Full illustrative simultaneous movement profile

To demonstrate further transient effects, assume **both** J1 and J2 each rotate +90° in 1.0 second **synchronously**, starting at q2=0, symmetric triangular speed (0–0.5s alpha=+2π, 0.5–1s alpha=−2π, speeds 0→π→0rad/s). This is **not a requested robot trajectory**, not independently collision-safe, and has **discontinuous acceleration / unrealistic jerk at switch**. Applying above model to this prescribed trajectory gives approximate maxima over its 1s length:

| Ideal 1-second synchronized 2R test | 4.5kg | 6.0kg |
|---|---:|---:|
| `max |tau1|` | **1.74Nm** | **2.31Nm** |
| `max |tau2|` | **0.63Nm** | **0.83Nm** |
| `RMS(tau1)` over 1s (continuous integration) | **1.15Nm** | **1.53Nm** |
| `RMS(tau2)` over 1s | **0.40Nm** | **0.53Nm** |

These are **ideal load-only joint torques for this synthetic profile**, not validated worst-case duty-cycle envelope, motor-side continuous torque/thermal qualification or an approved sizing specification. Other motion/impact conditions may produce higher loads. **Do not multiply arbitrary safety factor and declare motor chosen**. Smooth trajectory profiles alter peak values; evaluate actual task and stop conditions before hardware sizing.

## Engineering decision and next one step

1. Preserve **4.5kg design / 6.0kg stress** for conservative early screening, but avoid assuming 6.0kg is a physical maximum; remeasure all relevant assemblies in CAD, incl actual gear reducer geometry/material and real shaft/bearing/hub and J3 distribution.
2. Keep J3 motor proximal along Link2 and distal lift mechanism, but check whether a real remote motor+short belt fits the 110mm Link2 (cables, pulley radii, J2 clearance, enclosure).
3. Prioritize **reducing distal J3, J4 and gripper mass** before using a larger motor/gearhead. Every 0.20kg removed at r=0.24m lowers fully extended J1 inertia by 0.01152kg*m² and local J2 inertia by 0.00242kg*m²; reducing 0.20kg at J2 r=0.13m lowers J1 inertia by 0.00338kg*m².
4. Next: reassess **J1/J2 support stiffness and bearings under the heavier gravity and coupled motion loads**; obtain actual 3D mechanical envelopes and parameterized screw/guide support. Do not select J1/J2 motor and reduction ratio from simplified torque alone.
