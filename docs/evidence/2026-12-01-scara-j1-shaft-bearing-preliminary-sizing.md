# SCARA-01 — J1 shaft and bearing spacing sizing screen (2026-12-01)

**Issue:** [#6](https://github.com/hamora1370/Physical-AI/issues/6). **Status:** provisional, analytic study only; not a validated shaft or bearing selection, no CAD/physical measurements. Learner explicitly wishes to continue core sizing, avoiding vendor/model-shopping detours.

## Existing, carried-forward scenario

- J1 rest-to-rest move = **90 degrees in 1.0 seconds**, simple symmetric triangular-speed motion. J2 fixed at full extension for elementary single-joint screen. Reference L1=130 mm and L2=110 mm; component-mass hypotheses totaling 0.70 kg, **not real measured masses**.
- From [prior model](2026-11-30-scara-j1-gear-ratio-screening.md): J_joint ~0.0221483 kg*m², peak output angular speed 30rpm, alpha_peak=6.283 rad/s², peak yaw inertia torque ~0.1392 N*m. Ideal gravity torque around J1 vertical axis is zero.
- Static vertical weight at support ~6.87N and overturning bending moment about a **horizontal** axis ~1.121 N*m for fully extended arm. Actual bearing reactions will vary under dynamic motion and load location.

## Independent shaft support bearing couple

For an ideal pure overturning couple M reacted by two radial force reactions separated vertically by center distance h:

`F_radial_reaction_component ≈ M/h`.

| Bearing center separation h | Radial force magnitude due to pure moment |
|---|---:|
| 25 mm | 44.8N per reaction |
| 30 mm | 37.4N per reaction |
| 40 mm | 28.0N per reaction |
| 50 mm | 22.4N per reaction |

This is **only the couple component**; real radial/axial load sharing, bearing layout, shaft overhang, stiffness, preload, and dynamic load must be evaluated before selecting a specific bearing and applying manufacturer's rating. In particular two deep-groove ball bearings are **not automatically an adequately preloaded precision spindle arrangement**.

## Solid circular metallic shaft stress comparison (illustrative only)

Assume shaft is plain solid, with no fillets/keyways/holes, nominal stress without concentration. Use previously derived static bending M=1.121 N*m, and introduce an **arbitrary illustrative screening torque** `T=1.0 N*m` about vertical axis (NOT established as true required torque; model peak acceleration component only ~0.1392Nm and dynamic factors remain unknown):

`sigma_b = 32M/(pi d³)`, `tau_t = 16T/(pi d³)`, `sigma_vm=sqrt(sigma_b²+3*tau_t²)`.

| d | bending stress | torsional shear | von Mises equivalent |
|---|---:|---:|---:|
| 6mm | 52.9 MPa | 23.6 MPa | 66.8 MPa |
| 8mm | 22.3 MPa | 10.0 MPa | 28.2 MPa |
| 10mm | 11.4 MPa | 5.1 MPa | 14.4 MPa |
| 12mm | 6.6 MPa | 3.0 MPa | 8.4 MPa |

No yield/fatigue allowable, stress concentration, actual shaft span and overhang, connection torque, support stiffness, material grade, manufacturing tolerances, radial clearance or lubrication has been validated. Low nominal stress **does not demonstrate adequate rigidity or precision**.

Flexural rigidity `EI` for circular section scales with `d^4`; a 10mm shaft is `(10/8)^4 ≈ 2.44` times as stiff in bending as an 8mm shaft of identical geometry, length and material. Torsional stiffness likewise scales with `d^4/L` for equal shear modulus. Distinguish the gearbox input/output torsional span from the vertical bearing center separation.

Illustration of precision sensitivity: for upper vs lower bearing lateral deflection difference `delta=0.01mm` across h=40mm, small-angle tilt `theta≈delta/h=0.00025rad`; across 240mm arm reach this would project to approximately `0.060mm` of tip positional motion. This **illustrates sensitivity**, not predicted bearing clearance or actual robot error. Loading and geometry could couple differently depending direction and constraints.

## Initial CAD placeholders and next gate

- Beltless, coaxial motor→optional reduction gearbox→appropriate coupling/interface→**independently bearing-supported J1 output shaft**→arm. Offload static arm bending moment to the independently fixed bearing carrier/base rather than assuming motor bearings are structural supports.
- **Shaft d=10 mm (steel), bearing center spacing h≈40 mm** are initial geometry placeholders for a sketch, NOT frozen or safety-approved dimensions. A candidate standard bearing with 10mm bore is **6000-series nominal 10×26×8mm**, but bearing type, fit, dynamic/static ratings, radial/axial rating, arrangement, lubrication and preload are **not chosen**. Angular contact bearings or crossed-roller support might prove better for rigidity.
- Investigate axial reaction path (shoulder/retainer, locating vs floating arrangement), coupling misalignment, bearing bearing-housing stiffness (printed polymers creep/anisotropy), shaft shoulder/keyway stress, angular backlash and total joint compliance.
- For actual selection, next evaluate realistic **bending deflection and torsional twist**, bearings' radial clearance/preload, shaft span/overhang and gripper positioning error, then update gearing + motor requirements using actual mass/inertia (including J2 coordinated motion). No component purchase based on this study.
