# SCARA-01 — robust J1 moving-mass budget and load cases (2026-12-01)

**Issue:** [#6](https://github.com/hamora1370/Physical-AI/issues/6).
**Status:** new deliberately conservative *analytical design scenarios* in response to learner challenging earlier 0.70 and 2.00 kg totals. **Neither 4.5 nor 6.0kg is measured, validated CAD BOM, approved maximum, or a statistical bound.** No motor, gearbox or bearing ordered/selected. Continue physical sizing rather than shopping.

## Why previous 2 kg was inadequate

The rotating structure includes two links, J2 motor/gearbox/output bearings, J3 proximal drive motor and distal Z guide/screw/carriage, J4 wrist actuator/gear/support, motorized gripper, intended part, mounting hardware, wiring and belt/pulley mechanism for J3, plus rotating J1 output shaft/hub. J1 **base-fixed** motor and gearbox are excluded from J1 rotating inertia.

Illustrative non-matching but useful external mass reference: LS SAR5A 50 W motor about **0.38 kg** (vendor https://www.e-motionsupply.com/product_p/apm-sar5a.htm ); PLE060 1-stage planetary example **0.99kg** (different manufacturer / gearbox, not a paired purchased assembly, https://www.planetaryreducer.com/ple-series-precision-type-standard-reducer.html ). 0.38+0.99≈1.37kg *without* an output hub, fasteners, or independent bearing arrangement. These reference products demonstrate why a J2 fully installed assembly might substantially exceed a previously assumed 0.40-0.80kg. Such heavy drive parts should be assessed against **compact 240mm reach** and optimized if they cause undesirable J1 inertia.

## Radial mass model for fully extended J1 in the chosen architecture

**Model positions:** J1 at 0; candidate Link1 L1=0.13m (uniform), J2 at r=.13m; Link2 L2=.11m (uniform r=.13 to .24m); J3 motor proximal along Link2 at r=.17m, distal Z module effective center at r=.235m; J4, gripper and payload at r=.24m; miscellaneous effective center r=.17m; rotating hub center r=.02m. Real radial COM, cross-sectional mass, Z separation and mount coordinates still unknown. Inertia calculation fixes J2 at 0deg, fully extended (possible worst radial extension but not complete dynamic max). The distal assembly translates in Z and inertia about vertical J1 depends on its radial position, not its Z coordinate, though Z affects bearing moments from dynamic forces.

| Rotating component | r or distribution | 4.5kg design case | 6.0kg stress-test case |
|---|---|---:|---:|
| J1 output hub/rotating shaft | lump .02 m | .20kg | .25kg |
| First link | uniform [0,.13]m | .35kg | .50kg |
| J2 motor/reducer/bearings | lump .13m | 1.30kg | 1.70kg |
| Second link | uniform [.13,.24]m | .35kg | .50kg |
| J3 drive motor near J2 | lump .17m | .40kg | .55kg |
| Distal J3 screw/rail/carriage | lump .235m | .70kg | 1.00kg |
| J4 wrist drive/support | lump .24m | .55kg | .70kg |
| Powered gripper | lump .24m | .40kg | .50kg |
| Payload, kept fixed assumption | lump .24m | .10kg | .10kg |
| Fixtures, cables and J3 belt hardware | lump .17m | .15kg | .20kg |
| **Total** | | **4.50kg** | **6.00kg** |

## Inertia and bending computation

Uniform Link1 J1 rotational inertia: m*L1²/3; uniform Link2 about J1: m*(L1²+L1*L2+L2²/3); point masses J=m*r².

Gravity overturning moment under full extension (about horizontal J1 support axis): M=g * sum(m*r) with g=9.81m/s². Ideal gravity torque about vertical J1 yaw remains zero.

90° in t=1.0s rest-to-rest triangular speed test: alpha_peak=2*pi rad/s², peak joint speed=30rpm and tau_yaw,inertia=J*alpha. These are components, not complete motor or gearbox duty and no J2 coordinated motion, joint compliance, friction, reducer inertia, gearbox efficiency curves, shock, peak/continuous margin or real acceleration shaping.

| Quantity | Old provisional 2kg with J3 partly proximal | 4.5kg design | 6.0kg stress test |
|---|---:|---:|---:|
| J1 inertia kg·m² | ~0.0753167 | **0.1513858** | **0.2010433** |
| Ideal J1 peak yaw load accelerating torque N·m | ~0.4732 | **0.95119** | **1.26319** |
| Gravity overturning moment at J1 N·m | ~3.617 | **7.5586** | **10.0602** |
| Axial gravitational force N | 19.62 | **44.145** | **58.86** |
| Pure moment radial reaction component M/h per bearing at h=40mm N | ~90.4 | **189.0** | **251.5** |
| External-load-only motor torque at 10:1 and assumed eta=.90 N·m | ~0.0526 | **0.10569** | **0.14035** |

The 40mm bearing couple values are *not* final dynamic equivalent bearing loads or manufacturer sizing. Radial reaction due to yaw acceleration/centripetal force, vertical offsets and actual reaction distribution, fit/clearance, supporting print material creep and stiffness must also be assessed. **Previous 10mm J1 output shaft and 40mm bearing separation require complete re-analysis** (bending/torsion, deflection, fatigue and hub fit). No silent adoption of prior sizes.

## Subsystem and motor-sizing implications

- At 10:1 and 90°/s test, 6kg stress-case ideal external-load-only motor accelerating torque ~0.140Nm versus a prior *example* 50W LS nominal 0.159Nm (not a motor selection). **This leaves little apparent torque margin before reducer inertia, motor-rotor torque, friction, linked joint dynamics and duty**. Also high reflected inertia ratio may disqualify an otherwise sufficiently torquey drive without further gearing/tuning.
- Fixed stationary J1 motor+gear mass is excluded from rotating J1 inertia but must be included in fixed base support loads. J2 motor+gear, mounted at ~r=.13m in this architecture, is a heavy J1 inertial and bending contributor.
- Large heavy drives can create a mechanical mass/inertia feedback loop: larger J2 gearhead increases J1 load, which may force larger J1 drive/support. Thus heavy mass-case is a **design guardrail** and prompts weight reduction, not a target weight for the robot.
- Next: use actual mechanical sketches/CAD envelopes and realistic vendor drive mass to bound **J2, J3, J4 masses and their radial COMs**, then run J1/J2 coupled-acceleration load cases; next J1 shaft bearing contact geometry/deflection, gearbox RMS/peak checks and possible architecture optimizations. Keep no-belt J1 with optional gearbox; J3 motor remains proximal to J2 with short belt candidate.
