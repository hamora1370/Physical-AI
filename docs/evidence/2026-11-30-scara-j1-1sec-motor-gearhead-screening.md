# SCARA-01 J1 — 90° in 1 second: preliminary motor & gearbox screening (2026-11-30)

**Status:** engineering assumption selected by learner and compared against vendor-reported examples; not a purchase decision, verified speed/torque test, CAD part mass, or accepted Q1 hardware design. Context: [earlier load and ratio screening](2026-11-30-scara-j1-gear-ratio-screening.md), [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6).

## User-selected scenario

- 90° rest-to-rest around J1 **in exactly 1.0 s** for a teaching/sizing scenario; *not* a finalized machine cycle-time or part-handling requirement.
- Simple symmetric triangular speed profile, half acceleration, half deceleration, J2 fixed fully extended, 130/110 mm link hypotheses, mass hypotheses totaling 0.7 kg; full-extension load moment J_L=0.0221483333 kg·m² from previous evidence.
- Peak angular acceleration alpha=2*pi rad/s²; peak joint speed 30rpm; peak joint inertial torque J_L*alpha=0.139162Nm; average speed 15rpm. Ideal gravity torque about vertical J1 = 0; static bending moment about horizontal base axis ~1.1208 Nm and axial weight ~6.867 N still require J1 output bearing load-path checks.
- Nominal (assumed, not verified for specific gearbox at low load) gearbox efficiency eta=0.90 and rotor inertia J_m=3.6e-6 kg*m², from example Leadshine ELVM4005V48FH-B25-HD 50W, see supplier: https://leadshineindia.com/products/elvm-series-servo-motor-elvm4005v48fh-b25-hd .

## Motor-side accelerating torque screening (NOT complete motor torque)

Approximate drive torque:
`T_motor = (J_L * alpha)/(eta*N) + J_m * N * alpha + J_gear_input * N * alpha + T_friction + T_other`.
The table below sets the **last three terms to zero** (gear input inertia / friction / linked axes remain unknown):

| Ratio | peak motor rpm | output inertia torque / eta/N (Nm) | motor-rotor torque (Nm) | subtotal (Nm) |
|---|---:|---:|---:|---:|
| 5:1 | 150 | 0.030925 | 0.000113 | 0.031038 |
| 10:1 | 300 | 0.015462 | 0.000226 | 0.015689 |
| 20:1 | 600 | 0.007731 | 0.000452 | 0.008184 |

The motor-rotor inertia term depends on the exact selected motor and actual output gearing; don't generalize that 10:1 is inherently better or that rotor inertia is always negligible. Torque vs velocity, continuous duty/RMS with load/holding friction and reflected inertia must be checked before selection.

## Representative motor ratings and market reality

- **Leadshine ELVM4005V48FH-B25-HD**: vendor-listed 40-mm frame low-voltage servo, 50W, 24–48V family, rated 0.16 Nm and peak 0.48 Nm, rated speed 3000 rpm, 2500 ppr incremental encoder, rotor inertia 0.036×10^-4 kg m², mass ~0.33 kg; https://www.leadshine.com/product-detail/ELVM4005V48FH-B25-HD.html and Indian authorized distributor https://leadshineindia.com/products/elvm-series-servo-motor-elvm4005v48fh-b25-hd . This is an **engineering reference**; local Iranian price and actual stock NOT verified, and matching low-voltage drive needed.
- **Leadshine ELVM4010 100W**: low-voltage 24–48V series, 0.32 Nm rated, 3000rpm; official https://www.leadshine.com/product-detail/ELVM4010V48FH-B25-HD.html . Iran current stock/price not verified.
- **Delta ECMA-C20401RS 100W** 220V AC servo listed in Iran, 0.32 Nm rated with matching drive required; https://sevinsanat.com/product/servo-motor-without-brake-delta-a2-series-code-ecma-c20401rs/ . Its higher price/AC system can be disadvantageous to low-energy benchtop learning unless justified.
- **57EBP105ALC + HBS57** low-voltage 20–50V closed-loop stepper package listed by Partineh, NEMA23, shaft diameter 8mm, specified ~2.5Nm **holding** torque, step/direction interface, **speed-torque curve not supplied** (seller explicitly says manufacturer didn't publish). On newer page snapshot ~23.513m toman and another recent category page 26.157m toman; **old cached 8.664m figure was obsolete and should not be reported as current**. https://partineh.com/product/%D8%A7%D8%B3%D8%AA%D9%BE%D8%B1-%D9%85%D9%88%D8%AA%D9%88%D8%B1-%D9%86%D9%85%D8%A7-23-%D8%A7%D9%86%DA%A9%D9%88%D8%AF%D8%B1-%D8%AF%D8%A7%D8%B1-%DA%AF%D8%B4%D8%AA%D8%A7%D9%88%D8%B1-25KgCm-%D9%85%D8%AF%D9%84-57EBP98ALC-%D8%A8%D9%87-%D9%87%D9%85%D8%B1%D8%A7%D9%87-%D8%AF%D8%B1%D8%A7%DB%8C%D9%88%D8%B1 and https://partineh.com/category/industrial-electromotor . Motor is physically large and likely oversized for illustrative load. The encoder on motor is not an output J1 encoder.
- **HQM SE070-05-14 and SE070-10-14** 70mm inline planetary gearboxes have Iranian retailer listings, each **16.56m toman** in some newer snapshots, with 5:1/10:1 respectively; https://partineh.com/product/%DA%AF%DB%8C%D8%B1%D8%A8%DA%A9%D8%B3-%D8%AE%D9%88%D8%B1%D8%B4%DB%8C%D8%AF%DB%8C-%D8%AF%D9%86%D8%AF%D9%87-%D8%B5%D8%A7%D9%81-%D9%85%D8%AF%D9%84-SE070-05-14-%D9%86%D8%B3%D8%A8%D8%AA-%D8%AA%D8%A8%D8%AF%DB%8C%D9%84-51-%D8%A8%D8%B1%D9%86%D8%AF-HQM and https://partineh.com/product/%DA%AF%DB%8C%D8%B1%D8%A8%D9%83%D8%B3-%D8%AE%D9%88%D8%B1%D8%B4%D9%8A%D8%AF%D9%8A-%D8%AF%D9%86%D8%AF%D9%87-%D8%B5%D8%A7%D9%81-%D9%85%D8%AF%D9%84-SE070-10-14-%D9%86%D8%B3%D8%A8%D8%AA-%D8%AA%D8%A8%D8%AF%D9%8A%D9%84-101-%D8%A8%D8%B1%D9%86%D8%AF-HQM . Category and older cached pages give different prices, so price is **volatile; quote before purchase**. Listing has '14mm shaft diameter' with unspecified side; never claim it directly fits a given 8mm or 5mm motor shaft. Backlash, efficiency, max gearbox/input/output torque, rotor/input inertia, max radial/axial/tilting loads and bearing data are NOT verified.
- **FSA PLE60 10:1** product listing explicitly shows **out of stock** even though category pages may show a historical price; it also specifies a 14mm input aperture and 1.75kg body. Do not recommend as in-stock from price alone. https://partineh.com/product/%DA%AF%DB%8C%D8%B1%D8%A8%D9%83%D8%B3-%D8%AE%D9%88%D8%B1%D8%B4%D9%8A%D8%AF%D9%8A-%D9%85%D8%AF%D9%84-PLE-60-%D9%86%D8%B3%D8%A8%D8%AA-%D8%AA%D8%A8%D8%AF%D9%8A%D9%84-101-%D8%A8%D8%B1%D9%86%D8%AF-FSA- .

## Output shaft bending support simple screen

At 0.7kg static moving parts and full extension, support sees ~6.87N vertical load and ~1.121 N*m horizontal bending couple. If the J1 shaft uses two properly selected bearings with vertical spacing h=40mm, a *pure moment idealization* gives the opposing radial bearing reaction couple `F=M/h=28.0N` each; with h=30mm, ~37.4N; at 50mm, ~22.4N. These are not actual bearing equivalent dynamic loads or manufacturer load ratings. For bearing selection account for loads in addition to the couple, shaft fit, spacing, support flexure, preloading, lifetime and acceleration-induced inertial forces. Motor gearbox should transmit drive torque and not simply be assumed to support arm bending.

## Interim conclusion

The example target at 10:1 is only **0.0157 Nm motor accelerating torque** plus unmodeled contributions, at **300rpm peak**. The 50W leadshine example has **0.16Nm nominal** and peak **0.48Nm**, but this is a rated-nameplate comparison and not evidence the 50W product is stocked in Iran or that 50W is mandatory. At eta 0.9, rated 0.16Nm corresponds to nominal *idealized* joint driving torque ~1.44Nm at 10:1, compared with 0.139Nm nominal inertial load screen; ratio ~10.3, before accounting for duty, heat, and losses. Therefore even 50W may be more than the learning model requires.

**First CAD placeholder:** coaxial beltless 10:1 reduction remains reasonable for layout, **5:1 also viable**; don't commit a gearbox to production. For low-voltage future hardware compare a qualified 24–48V servo with integrated encoder + matched drive against a locally sourced closed-loop stepper, with complete *costed and mechanically compatible* kits. Shaft dimensions / input flange fit must be checked. If output angle measurement is essential for Physical-AI observation, design an actual joint encoder, not motor-only position. Never assume ROS or AI implements independent safety stop.

**Next action:** obtain actual motor torque-speed curve and matching gearbox backlash, stiffness, torque ratings, mounting dimensions, gear inertia and combined bearing loading. Reject candidates with missing critical data rather than equating in-stock listing with engineering fitness. No buying without verification.
