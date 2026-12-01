# SCARA-01 — J1 bearing arrangement, shaft bending/torsion, and section concept (2026-12-01)

**Issue:** [#6](https://github.com/hamora1370/Physical-AI/issues/6).
**Status:** concept-level supported analytic screening, NOT final detailed engineering drawing, tolerance/preload calculation, validated FEA, measured accuracy, approved motor/bearing/shaft selection or hardware purchase.
**Direct user request:** complete next J1 shaft/bearing sizing stage with detailed engineering explanation.
**Project geometry/load basis:** [component mass/COM and two-joint coupling model](2026-12-01-scara-mass-com-joint-coupling.md). Candidate Link1 130mm + Link2 110mm; masses *hypothetical* 4.5kg design / 6.0kg stress. Coaxial, beltless J1 drive with gearbox permitted.

## 1. Resolve independent load paths

- Axial static weight `F_z ≈ 44.1/58.9 N`.
- Gravity overturning (about a **horizontal** axis) `M_b≈7.519/10.011Nm` for fully extended J2.
- Example peak **yaw motor drive** torque in the artificial simultaneous 90°/1s, start extended, ideal two-joint trajectory `T_yaw≈1.74/2.31Nm` (load only; not validated design peak or RMS motor/gear duty).
- Never add M_b to yaw actuator torque; vertical-axis ideal SCARA gravity yaw torque is zero.
- Output shaft/bearings → stiff housing → fixed base must carry weight, radial and overturning reactions. Motor/reducer/coupling nominally transfers yaw torque; do not make standard motor bearings carry moment by default. Need avoid axial overload and radial load through coupling via alignment.

For two *ideal point radial supports* with effective vertical center distance h, pure applied overturning moment gives opposing radial reaction magnitudes `R≈M_b/h`. For h=30,40,50,60mm this yields design 4.5kg≈251,188,150,125N and 6kg≈334,250,200,167N each, **not bearing equivalent dynamic load or life**. True angular-contact reaction centers differ from nominal geometric center and depend on contact angle/preload.

## 2. Compare candidate supports

**A two deep-groove bearings** (e.g. 6002 15×32×9) economic and easy, can carry some axial load; but radial clearance, housing alignment, axial locating/floating and load-tilt affect precision. **B opposed angular-contact bearings in O/DB layout** with engineered matched pair/spacer/controlled preload has effective moment stiffness and bidirectional axial support: the engineering preference for J1. Preloaded spaced angular bearings require precisely specified shaft/housing spacers, faces and thermal expansion accommodation; never simply use generic unmatched bearings with arbitrary tightening. **C a crossed-roller bearing** can carry radial+axial+moment in a compact integrated unit, but has significant seat accuracy/price/availability impact and is not required by the current Q1 design.

Manufacturer references: NSK Angular Contact Bearings — https://www.nsk.com/products/ball-bearings/angular-contact-ball-bearings/ ; NSK preload https://www.nsk.com/tools-resources/abc-bearings/preload/ ; THK Cross-Roller https://www.thk.com/eu/en/products/cross_roller_ring/cross_roller_ring/ ; SKF 6002 https://www.skf.com/group/products/rolling-bearings/ball-bearings/deep-groove-ball-bearings/productid-6002-2Z .
**Dimensional references** 7004 angular contact 20×42×12: https://www.nsk.com/in-en/engineering/products/bearings/ball-bearings/angular-contact-ball-bearings/single-row-angular-contact-ball-bearings/7004aw-acbb-sr.html ; 7204 angular contact 20×47×14: https://www.skf.com/uk/products/rolling-bearings/ball-bearings/angular-contact-ball-bearings/single-row-angular-contact-ball-bearings/productid-7204%20BECBP . These are *dimensional options*, not qualified installation bearing part numbers, matched pair classes or Iran price/stock.

## 3. Shaft strength calculations

Conservatively combine the **separately obtained** model maxima `M_b=10.0111Nm`, `T_yaw=2.313Nm` as a conceptual strength screen; this is neither a verified simultaneous load case nor an ultimate/impact load.

Solid steel shaft (no keyway, shoulders, notch, eccentricity) approximate `E=200GPa`, `G=79GPa`. At constant diameter d, nominal `sigma_b=32M/(πd³)`; `tau=16T/(πd³)`; `sigma_vm=sqrt(sigma_b²+3tau²)`.

| d(mm) | nominal von Mises MPa |
|---:|---:|
| 10 | 104.0 |
| 12 | 60.2 |
| 15 | 30.8 |
| 16 | 25.4 |
| 18 | 17.8 |
| 20 | 13.0 |

Low nominal stress isn't proof of yield, endurance or accurate output. Design fatigue, grooves, bearing shoulder fillets, hub connection and transient/stop loads separately. `M_b` is a static external applied moment while the yaw torque comes from an idealized dynamic trajectory.

## 4. Shaft bending and cantilevered flange tilt (ideal supports)

Model two ideal *translationally fixed, rotationally free* bearings at z=0 and z=h=50mm, upper-end arm-flange location at z=h+a where a=15mm overhang. Apply a pure bending moment M at the flange. This is a textbook Euler–Bernoulli beam simplification, ignoring bearing radial clearance, bearing/housing bending, bolt seating and link flex. Reaction couple ~M/h. With steel shaft cross-section second moment I=πd⁴/64:

- Slope at flange `theta_top = M*(h/3+a)/(E*I)`.
- Lateral translation of top flange `y_top=M*(a*h/3+a²/2)/(E*I)`.
- Rigid planar arm reach R=240mm; **vertical** tip deflection due to support-axis tilt `delta_tip_vertical ≈ y_top + R*theta_top`, calculated absolute magnitudes. This is NOT a horizontal XY joint position-error prediction. Stable elastic deflection may affect absolute accuracy more than repeatability, depending motion/load repeatability.

For **6kg static gravity moment M=10.0111Nm**:

| d mm | theta_top mrad | top flange translation mm | tip vertical motion including tilt mm |
|---:|---:|---:|---:|
| 10 | 3.229 | 0.03696 | 0.812 |
| 12 | 1.557 | 0.01783 | 0.392 |
| 15 | 0.638 | 0.00730 | 0.160 |
| 16 | 0.493 | 0.00564 | 0.124 |
| 18 | 0.308 | 0.00352 | 0.077 |
| 20 | 0.202 | 0.00231 | 0.051 |

**Non-obvious spacing trade-off:** increasing h decreases the static *radial bearing reaction* M/h but for this specific ideal simply supported shaft with fixed end moment also increases the unsupported **shaft elastic bending slope** via h/3 term. The net real assembly deflection depends on bearing radial/moment stiffness, shaft span, overhang, housing compliance and their interaction; do not automatically maximize h without evaluating the system.

## 5. Shaft torsion (ideal example)

Assume effective shaft torque-transmitting length L=75mm and `T=2.313Nm`. `J_p=πd⁴/32`; `phi=T*L/(G*J_p)`, projected tangential displacement at a 240mm arm reach `R*phi`:

| d mm | twist deg | projected tangential movement mm |
|---:|---:|---:|
| 10 | .12815 | .5368 |
| 12 | .06180 | .2589 |
| 15 | .02531 | .1060 |
| 20 | .00801 | .0336 |

This estimates shaft torsion *alone*, not backlash, reducer elasticity, coupling compliance or actual XY accuracy. Shaft torsional length 75mm is not yet fixed; actual layout can shift these figures.

## 6. Provisional concept section selection

**New provisional first-CAD envelope:** **steel J1 output shaft nominal d=20mm**, **two opposed angular contact bearings in DB/O arrangement**, target effective radial support spacing **h≈50mm**, target arm flange above upper support **a≈15mm**. Product *dimension references* 7004(20×42×12) or 7204(20×47×14); qualified matching/preloading and combined load ratings still TBD. The 15mm shaft variant remains available if later CAD/supplier/accuracy results justify it. These choices **supersede** the outdated 10mm-shaft 40mm-spaced early geometry placeholders as the *new tentative layout to evaluate*, not procurement decision.

**Mechanical load path and assembly plan:** arm bolted to a rigid metal output flange/hub; symmetric shaft supported by an axial locating, opposed angular-contact pair with manufacturer-specified DB preload; shaft shoulders/ground spacers/lock nut retain inner rings, a sufficiently stiff metal bearing cartridge with shoulders/caps retains outer rings. Metal cartridge fixed to base frame; printable outer covers allowed but avoid relying on FDM plastic alone as *precision preloaded bearing seats*, where creep, print tolerances and differential expansion can degrade geometry. Gearmotor fixed below housing, aligned torsionally stiff coupling to shaft and **no unsupported arm overturning load into ordinary gearbox/motor bearings**. Review thermal expansion effect on preset preload, ring fit, shaft axial end float, seal/grease, replacement access, motor-side shaft coupling dimension, and possible through-bore for wiring. If precise output angular state is required, provide space for encoder on output side.

**Important BOM feedback:** a plain solid steel 20mm shaft 80mm long alone weighs about `7850 kg/m³ * π*(.020²)/4*.080 ≈0.197kg` before hub, shoulder/nut. The prior 0.20–0.25kg *entire rotating J1 hub+shaft* placeholder could now be LOW, although this base-near-axis mass contributes little J1 load inertia or bending moment. Rebuild BOM with real CAD.

## 7. Engineering qualification still missing

- CAD shaft axial geometry and nominal bearing shoulder/fillet geometry, housing outer diameter/length and machining feasibility; tolerances for shaft/housing bores and bearing preload.
- Paired angular-contact matched/set or universal bearing specifications and DB support effective centers, preload force, torque, stiffness, bearing static/dynamic equivalent load/life and combined axial+radial application. Preloading too high reduces life and increases friction/heat.
- Housing stiffness (prefer metal precision seat), bolted joint compliance, load-induced tilt, bearing clearance/elastic deflection, link composite FDM deflection, gear/coupling shaft torsion, encoder and backlash; vertical tip error budget.
- Real coupled J1/J2 motions / J3 height and emergency stopping / shock loads / fatigue and duty cycle; the synthetic peak T=2.31Nm is not a sufficient ultimate shaft torque.
- Measure after a prototype: J1 output-axis radial and axial runout, static reversible tip displacement under known moment/payload, backlash after reversals, bearing preload friction and temperature and zero-reference stability.
- Do not use any of the chosen numeric placeholders as validated CAD or purchase-ready part sizes.

**Next focused task:** dimensioned cross-sectional CAD with bearing supports, shoulder/locknut/preload spacers + rigour on fit/preload and stiffness budget; then J2 equivalent analysis and motor-reducer match.
