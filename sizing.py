#!/usr/bin/env python3
"""SCARA-01 parametric mechanical sizing study (standard library only).

Run: python3 sizing.py
     python3 sizing.py --case heavy --shaft-mm 15 --bearing-gap-mm 60
     python3 sizing.py --self-test

LEARNING MAP
  1. Mass/COM:  M = sum(m), r_com = sum(m*r)/M.
  2. Inertia:   J = sum(m*r**2) (plus distributed-link inertia).
  3. Dynamics:  tau = M(q)*q_ddot + velocity-coupling terms.
  3a. Kinetic friction (output-side): Coulomb sign(omega) + viscous b*omega.
  3b. Ideal ratio optimum for a single joint: N*=sqrt(J_load/J_motor).
  3c. Nonideal drive screen: gear power flow, motor torque-speed limits.
  3d. Motion profiles: triangular, trapezoidal, minimum-jerk quintic S-curve.
  4. Bearings:  reaction due to an overturning couple ~ moment / spacing.
  5. Shaft:     stress scales as 1/d**3; bending/twist as 1/d**4.

All default masses, radii, geometry, trajectory and material parameters are
HYPOTHESES for comparing designs, not measurements or certified component sizes.
This program is NOT a robot controller or a complete safety/life calculation.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import ceil, cos, degrees, hypot, log, pi, sin, sqrt

G = 9.81  # gravitational acceleration [m/s^2]


@dataclass(frozen=True)
class Component:
    name: str
    base_kg: float
    heavy_kg: float
    location: str  # hub | link1 | at_j2 | link2 | on_link2
    s_from_j2_m: float = 0.0  # only for on_link2

    def mass(self, case: str) -> float:
        return self.base_kg if case == "base" else self.heavy_kg


# EDIT HERE FIRST.  The 4.5/6.0 kg values are assumed screening cases only.
PARTS = (
    Component("J1 rotating shaft + hub", .20, .25, "hub"),
    Component("Link 1 (uniform)", .35, .50, "link1"),
    Component("J2 motor, gearbox, supports", 1.30, 1.70, "at_j2"),
    Component("Link 2 (uniform)", .35, .50, "link2"),
    Component("J3 motor near J2", .40, .55, "on_link2", .040),
    Component("J3 distal Z guide + screw", .70, 1.00, "on_link2", .105),
    Component("J4 wrist drive", .55, .70, "on_link2", .110),
    Component("Powered gripper", .40, .50, "on_link2", .110),
    Component("Payload (assumed)", .10, .10, "on_link2", .110),
    Component("Cables, mounts, J3 belt", .15, .20, "on_link2", .040),
)


@dataclass(frozen=True)
class Geometry:
    l1_m: float = .130
    l2_m: float = .110
    # The hub's COM is ON J1; this is its assumed radius of gyration, not COM offset.
    hub_gyration_radius_m: float = .020


@dataclass(frozen=True)
class Mechanics:
    shaft_d_m: float = .020
    bearing_span_m: float = .050  # idealized effective support spacing
    flange_overhang_m: float = .015
    shaft_torsion_length_m: float = .075
    young_pa: float = 200e9
    shear_pa: float = 79e9
    move_angle_rad: float = pi / 2
    move_time_s: float = 1.0
    gear_ratio: float = 10.0
    gear_efficiency: float = .90  # illustrative constant efficiency
    motor_rotor_inertia_kgm2: float = 2e-6  # NOT a selected motor
    # Joint-output EXTERNAL kinetic friction, excluding internal gearbox loss.
    # Defaults ZERO: measured friction is currently unknown. Do not treat demo
    # CLI values as specifications for the robot.
    j1_coulomb_nm: float = 0.0
    j1_viscous_nms_per_rad: float = 0.0
    j2_coulomb_nm: float = 0.0
    j2_viscous_nms_per_rad: float = 0.0


@dataclass(frozen=True)
class MassProperties:
    total_kg: float
    x_com_m: float
    y_com_m: float
    j1_kgm2: float
    j2_kgm2: float
    link2_mass_kg: float
    link2_local_com_m: float
    coupling_B_kgm2: float  # l1 * sum(m*s) for link2-attached assembly

    @property
    def radial_com_m(self) -> float:
        return hypot(self.x_com_m, self.y_com_m)

    @property
    def gravity_moment_nm(self) -> float:
        return self.total_kg * G * self.radial_com_m


def component_contribution(
    item: Component, case: str, geo: Geometry, q2_rad: float
) -> tuple[float, float, float, float, float, float]:
    """Returns mass, J1-COM x/y, J1 inertia, J2 inertia and link2 first moment.

    The x,y returned are coordinates of this item's COM (not mass moments).
    Links are ideal slender uniform line segments. Other parts are point masses.
    """
    m, l1, l2 = item.mass(case), geo.l1_m, geo.l2_m
    c, s = cos(q2_rad), sin(q2_rad)
    if item.location == "hub":
        return m, 0.0, 0.0, m * geo.hub_gyration_radius_m**2, 0.0, 0.0
    if item.location == "link1":
        return m, l1 / 2, 0.0, m * l1**2 / 3, 0.0, 0.0
    if item.location == "at_j2":
        return m, l1, 0.0, m * l1**2, 0.0, 0.0
    if item.location == "link2":
        x, y = l1 + l2 / 2 * c, l2 / 2 * s
        j2 = m * l2**2 / 3
        j1 = m * (l1**2 + l1 * l2 * c + l2**2 / 3)
        return m, x, y, j1, j2, m * l2 / 2
    if item.location == "on_link2":
        r = item.s_from_j2_m
        x, y = l1 + r * c, r * s
        return m, x, y, m * (l1**2 + r**2 + 2*l1*r*c), m*r**2, m*r
    raise ValueError(f"Unknown location: {item.location}")


def mass_properties(case: str, q2_rad: float, geo: Geometry) -> MassProperties:
    total = mx = my = j1 = j2 = first = distal = 0.0
    for part in PARTS:
        m, x, y, i1, i2, ms = component_contribution(part, case, geo, q2_rad)
        total += m
        mx += m*x
        my += m*y
        j1 += i1
        j2 += i2
        first += ms
        if part.location in ("link2", "on_link2"):
            distal += m
    return MassProperties(total, mx/total, my/total, j1, j2, distal,
                          first/distal, geo.l1_m * first)


def triangular_profile(t_s: float, duration_s: float, angle_rad: float) -> tuple[float, float, float]:
    """Position, velocity, acceleration for a rest-to-rest triangular speed move."""
    half = duration_s / 2
    a = 4 * angle_rad / duration_s**2
    if t_s <= half:
        return .5*a*t_s**2, a*t_s, a
    dt = t_s-half
    vpeak = a*half
    return angle_rad/2 + vpeak*dt - .5*a*dt**2, vpeak-a*dt, -a



def motion_profile(t_s: float, duration_s: float, angle_rad: float,
                   kind: str = "triangular",
                   ramp_fraction: float = 0.25) -> tuple[float, float, float, float]:
    """Return q [rad], velocity [rad/s], acceleration [rad/s²], jerk [rad/s³].

    All three cover the SAME angle in the SAME time, starting/stopping at rest.
    Triangular acceleration jumps at 0, T/2, T; trapezoid at 0, ramp edges,
    T. Their jerk is a distribution of impulses at those transitions, not a
    finite continuous-time number. In these cases return 0 only for the jerk
    INSIDE the constant-acceleration segments; do NOT interpret this as
    jerk-free motion.
    S-curve is the standard quintic minimum-integral-squared-jerk trajectory:
      q/theta = 10u³ - 15u⁴ + 6u⁵.
    Velocity and acceleration start/end at zero, jerk is finite ON the
    segment; jerk generally jumps at the rest-to-motion boundaries.
    No independent velocity/acceleration/jerk caps are imposed here.
    """
    if duration_s <= 0 or angle_rad <= 0:
        raise ValueError("duration and positive travel angle required")
    if t_s < 0 or t_s > duration_s:
        raise ValueError("time must be between 0 and duration")
    T, A = duration_s, angle_rad
    if kind == "triangular":
        q, w, a = triangular_profile(t_s, T, A)
        return q, w, a, 0.0  # segment-interior jerk only; discontinuities exist
    if kind == "trapezoidal":
        if not 0 < ramp_fraction <= .5:
            raise ValueError("trapezoid ramp fraction must be in (0,0.5]")
        tr = ramp_fraction*T
        a = A/(tr*(T-tr))
        peak_w = a*tr
        if t_s <= tr:
            return .5*a*t_s**2, a*t_s, a, 0.0
        if t_s <= T-tr:
            return .5*a*tr**2 + peak_w*(t_s-tr), peak_w, 0.0, 0.0
        remaining = T-t_s
        return A-.5*a*remaining**2, a*remaining, -a, 0.0
    if kind == "s-curve":
        u = t_s/T
        q = A*(10*u**3-15*u**4+6*u**5)
        w = (A/T)*(30*u**2-60*u**3+30*u**4)
        a = (A/T**2)*(60*u-180*u**2+120*u**3)
        j = (A/T**3)*(60-360*u+360*u**2)
        return q, w, a, j
    raise ValueError(f"Unknown motion profile: {kind}")


def motion_profile_stats(
    case: str, geo: Geometry, mech: Mechanics, kind: str,
    ramp_fraction: float = .25, samples: int = 4000,
) -> dict[str, float]:
    """J1-only at fixed q2=0: exact same movement duration and angle.

    Peak/RMS are for ideal LOAD inertia torque only (no motor rotor/gear,
    friction, gear efficiency or simultaneous J2 motion). Jerk peaks for
    triangular/trapezoidal are deliberately NOT finite.
    """
    if samples <= 0:
        raise ValueError("samples must be > 0")
    Jload = mass_properties(case, 0, geo).j1_kgm2
    T = mech.move_time_s
    vpeak = apeak = jpeak = sumsq = 0.0
    # midpoint samples avoid most discontinuity endpoints; profile equations
    # provide exact extrema for the selected common shapes below.
    for i in range(samples):
        t = T*(i+.5)/samples
        _, v, a, j = motion_profile(t, T, mech.move_angle_rad, kind, ramp_fraction)
        vpeak = max(vpeak, abs(v))
        apeak = max(apeak, abs(a))
        jpeak = max(jpeak, abs(j))
        sumsq += (Jload*a)**2
    A=mech.move_angle_rad
    if kind == "triangular":
        vpeak = 2*A/T
        apeak = 4*A/T**2
        jpeak = float("inf")
    elif kind == "trapezoidal":
        f = ramp_fraction
        vpeak = A/(T*(1-f))
        apeak = A/(f*(1-f)*T**2)
        jpeak = float("inf")
    elif kind == "s-curve":
        vpeak = 1.875*A/T
        apeak = (10*sqrt(3)/3)*A/T**2
        jpeak = 60*A/T**3  # maximum |jerk| occurs at endpoints within segment
    return {
        "max_rpm": vpeak*60/(2*pi),
        "max_accel_rads2": apeak,
        "max_jerk_rads3": jpeak,
        "peak_load_torque_nm": Jload*apeak,
        "rms_load_torque_nm": sqrt(sumsq/samples),
        "average_rpm": (A/T)*60/(2*pi),
    }


def print_motion_profiles(case: str, geo: Geometry, mech: Mechanics,
                          ramp_fraction: float) -> None:
    print("\nStep 3d: Compare motion profiles at identical angle and duration")
    print("  Ideal J1-alone inertia loading, J2 locked, no friction or gear losses.")
    print("  A trapezoid's ramp_fraction applies to EACH accel/decel portion.")
    print("  S-curve = quintic minimum-jerk trajectory, NOT an arbitrary segmented S-ramp.")
    print("  profile         avg_rpm  peak_rpm  max_alpha  max_jerk   peakNm   RMSNm")
    for kind in ("triangular", "trapezoidal", "s-curve"):
        st = motion_profile_stats(case, geo, mech, kind, ramp_fraction)
        jerk = ("impulses" if st["max_jerk_rads3"] == float("inf")
                else f"{st['max_jerk_rads3']:.2f}")
        print(f"  {kind:13} {st['average_rpm']:8.2f} {st['max_rpm']:9.2f} "
              f"{st['max_accel_rads2']:10.3f} {jerk:>10} "
              f"{st['peak_load_torque_nm']:8.4f} {st['rms_load_torque_nm']:7.4f}")
    print("  Jerk [rad/s^3]: triangular/trapezoidal have abrupt acceleration")
    print("  transitions (theoretical impulses); quintic has finite in-segment")
    print("  jerk, but jerk may jump at the start/end boundaries.")
    print("  Changing profiles changes peak speed, acceleration and RMS torque.")
    print("  Do not treat smoothness as proof of lowest motor peak torque or")
    print("  use these single-axis values as a qualified motor/gearbox selection.")


def joint_torques(
    case: str, q2: float, w1: float, w2: float, a1: float, a2: float, geo: Geometry
) -> tuple[float, float]:
    """Ideal 2R horizontal rigid-arm joint torques [Nm], NO motor/gear inertia.

    M11=J1(q2), M12=J2+B*cos(q2), M22=J2, B=l1*sum(m*s).
    The velocity terms capture simplified centrifugal/Coriolis coupling.
    """
    mass = mass_properties(case, q2, geo)
    B = mass.coupling_B_kgm2
    m11 = mass.j1_kgm2
    m12 = mass.j2_kgm2 + B*cos(q2)
    m22 = mass.j2_kgm2
    tau1 = m11*a1 + m12*a2 - B*sin(q2)*(2*w1*w2 + w2*w2)
    tau2 = m12*a1 + m22*a2 + B*sin(q2)*w1*w1
    return tau1, tau2




def ideal_inertia_ratio_screen(jload_kgm2: float, rotor_kgm2: float,
                               alpha_out_rads2: float, n_out_rpm: float,
                               ratio: float) -> tuple[float, float, float, float]:
    """Ideal positive-acceleration *single-axis* motor torque components.

    Load term Jload*alpha_out/N; rotor term Jrotor*N*alpha_out.
    No gearbox losses or inertia, no 2R coupling, no friction, no payload contact.
    Return load Nm, rotor Nm, total Nm, reflected inertia ratio Jload/(N*N*Jrotor).
    """
    if min(jload_kgm2, rotor_kgm2, alpha_out_rads2, n_out_rpm, ratio) <= 0:
        raise ValueError("Ideal ratio inputs must be strictly positive.")
    load_nm = jload_kgm2 * alpha_out_rads2 / ratio
    rotor_nm = rotor_kgm2 * ratio * alpha_out_rads2
    return load_nm, rotor_nm, load_nm + rotor_nm, jload_kgm2/(ratio**2*rotor_kgm2)


def print_ratio_study(case: str, geo: Geometry, mech: Mechanics,
                      motor_max_rpm: float | None = None) -> None:
    """Educational constrained/unconstrained ratio screening for J1 alone.

    This has a different scope from the earlier coupled J1/J2 90-deg simulation:
    J2 remains fixed at q2=0, so Jload remains constant during J1 motion.
    """
    jload = mass_properties(case, 0.0, geo).j1_kgm2
    jm = mech.motor_rotor_inertia_kgm2
    n_star = sqrt(jload/jm)
    alpha = 4*mech.move_angle_rad/mech.move_time_s**2
    n_out = (2*mech.move_angle_rad/mech.move_time_s)*60/(2*pi)
    ratios = (10.0, 20.0, 50.0, 100.0, n_star)
    print("\nStep 3b: IDEAL single-axis inertia-match ratio study (J2 locked, eta=1)")
    print("  The total-motor-acceleration-torque minimum occurs where Jload/N^2 = Jrotor.")
    print(f"  Jload={jload:.7f} kg m^2, Jrotor={jm:.2e} kg m^2, "
          f"N*=sqrt(Jload/Jrotor)={n_star:.1f}:1")
    if motor_max_rpm is not None:
        cap = motor_max_rpm / n_out
        print(f"  Motor peak speed limit {motor_max_rpm:.0f} rpm -> max N={cap:.1f}:1 "
              f"at this trajectory's peak {n_out:.1f} output rpm")
        if cap < 1:
            print("  WARNING: even N=1 exceeds this motor-speed limit.")
        else:
            print(f"  Ideal model's speed-feasible torque-minimizing candidate: "
                  f"N={min(n_star, cap):.1f}:1 (NOT a real gear selection)")
    else:
        print("  No speed limit provided. Use --motor-max-rpm for a hypothetical cap.")
    print("  N       motor rpm   Tload Nm   Trotor Nm  Ttotal Nm  Jload_ref/Jrotor  speed")
    for N in ratios:
        l, r, total, mismatch = ideal_inertia_ratio_screen(jload, jm, alpha, n_out, N)
        maxrpm = N*n_out
        status = "OK" if motor_max_rpm is None or maxrpm <= motor_max_rpm + 1e-8 else "OVER"
        print(f"  {N:6.1f}   {maxrpm:8.0f}   {l:8.5f}   {r:9.5f}   "
              f"{total:9.5f}       {mismatch:8.1f}:1    {status}")
    print("  NOT modeled: gearbox stages/inertia/efficiency/backlash, thermal limits,")
    print("  real speed-torque envelope, J1/J2 cross-coupling and emergency stops.")



@dataclass(frozen=True)
class DriveAssumptions:
    """HYPOTHETICAL motor+gear parameters; not a selected product or measured data."""
    motor_continuous_nm: float = 0.16
    motor_peak_nm: float = 0.48
    motor_base_rpm: float = 3000.0
    motor_max_rpm: float = 5000.0
    stage_forward_eta: float = 0.97
    stage_reverse_eta: float = 0.95
    stage_max_ratio: float = 10.0
    gear_input_inertia_per_stage_kgm2: float = 0.0
    dwell_s: float = 0.0


def gearbox_stage_screen(ratio: float, drive: DriveAssumptions) -> tuple[int, float, float]:
    """Illustrative MINIMUM number of stages if each stage ratio <= stage_max_ratio.

    This is not a gear manufacturer selection; feasible ratio combinations, torque
    ratings and stage topology must still be confirmed in a real catalogue.
    """
    if ratio < 1:
        raise ValueError("This educational gear study requires ratio >= 1.")
    stages = max(1, ceil(log(ratio) / log(drive.stage_max_ratio) - 1e-12))
    return (stages, drive.stage_forward_eta**stages,
            drive.stage_reverse_eta**stages)


def motor_torque_capacity_nm(rpm: float, drive: DriveAssumptions) -> tuple[float, float]:
    """Illustrative continuous and transient torque envelope at abs motor speed.

    Constant torque up to base speed, constant POWER above it to max speed.
    This is a classroom curve; real servo motor AND drive curves are mandatory.
    Returns (continuous, peak), and (0,0) above maximum speed.
    """
    speed = abs(rpm)
    if speed > drive.motor_max_rpm + 1e-10:
        return 0.0, 0.0
    scale = min(1.0, drive.motor_base_rpm / max(speed, 1e-12))
    return drive.motor_continuous_nm * scale, drive.motor_peak_nm * scale


def motor_torque_from_joint_nm(
    joint_torque_nm: float, output_speed_rad_s: float,
    output_acceleration_rad_s2: float, ratio: float,
    eta_forward: float, eta_reverse: float,
    input_inertia_kgm2: float,
) -> tuple[float, str]:
    """Signed motor torque = transmitted joint load + input inertia acceleration.

    Forward power transfer: joint_tau*joint_omega > 0;
      T_transmitted = joint_tau / (N * eta_forward).
    Backdrive/regeneration: joint_tau*joint_omega < 0;
      T_transmitted = eta_reverse * joint_tau / N.

    At zero joint power we use the IDEAL static transmission convention as a
    placeholder, NOT a static holding/breakaway calculation. Internal gear
    friction is represented only by stage efficiencies (not output Coulomb b).
    The input inertia is motor rotor + any *separately specified* equivalent
    gear input inertia, to avoid silently assuming unknown gearbox internals.
    """
    power = joint_torque_nm * output_speed_rad_s
    if power > 1e-12:
        transmitted = joint_torque_nm/(ratio * eta_forward)
        mode = "motoring"
    elif power < -1e-12:
        transmitted = joint_torque_nm * eta_reverse/ratio
        mode = "backdriving"
    else:
        transmitted = joint_torque_nm/ratio
        mode = "zero-power (unqualified)"
    return transmitted + input_inertia_kgm2 * ratio * output_acceleration_rad_s2, mode


def drive_ratio_screen(
    case: str, geo: Geometry, mech: Mechanics, drive: DriveAssumptions,
    ratio: float, samples: int = 2000,
) -> dict[str, float | int | bool]:
    """J1 ONLY, with J2 held at q2=0: a motion-phase torque-speed screen.

    Samples midpoint of a synthetic 90deg/1s triangular speed trajectory.
    Returns signed motor-torque peak magnitude, RMS over move+zero-torque dwell,
    speed feasibility, peak-envelope feasibility, and a conservative constant
    minimum-continuous-torque comparison. This is NOT a thermal model or safety gate.
    """
    stages, eta_f, eta_r = gearbox_stage_screen(ratio, drive)
    inertia = mass_properties(case, 0.0, geo).j1_kgm2
    input_j = (mech.motor_rotor_inertia_kgm2
               + stages*drive.gear_input_inertia_per_stage_kgm2)
    if samples <= 0:
        raise ValueError("Number of samples must be positive.")
    sum_sq, max_abs, max_rpm, peak_util = 0.0, 0.0, 0.0, 0.0
    speed_ok = peak_ok = True
    regen_samples = 0
    for i in range(samples):
        t = mech.move_time_s*(i+.5)/samples
        _, omega, alpha = triangular_profile(t, mech.move_time_s,
                                             mech.move_angle_rad)
        # J2 is fixed. Add EXTERNAL output joint kinetic friction once.
        output_tau = (inertia*alpha
                      + kinetic_friction_nm(omega, mech.j1_coulomb_nm,
                                           mech.j1_viscous_nms_per_rad))
        tm, mode = motor_torque_from_joint_nm(
            output_tau, omega, alpha, ratio, eta_f, eta_r, input_j)
        if mode == "backdriving":
            regen_samples += 1
        speed_rpm = abs(ratio*omega)*60/(2*pi)
        max_rpm = max(max_rpm, speed_rpm)
        continuous, peak = motor_torque_capacity_nm(speed_rpm, drive)
        if speed_rpm > drive.motor_max_rpm + 1e-9:
            speed_ok = False
        if peak == 0.0:
            peak_ok = False
        else:
            utilization = abs(tm)/peak
            peak_util = max(peak_util, utilization)
            if utilization > 1.0 + 1e-9:
                peak_ok = False
        max_abs = max(max_abs, abs(tm))
        sum_sq += tm*tm
    # Zero torque during dwell is a consciously simplified assumption for the
    # vertical-axis yaw joint; holding/friction/static disturbance not modeled.
    rms = sqrt(sum_sq/samples*mech.move_time_s/(mech.move_time_s+drive.dwell_s))
    min_cont, _ = motor_torque_capacity_nm(max_rpm, drive)
    rms_ok = (min_cont > 0 and rms <= min_cont + 1e-10)
    return {
        "ratio": ratio, "stages": stages, "eta_forward": eta_f,
        "eta_reverse": eta_r, "peak_nm": max_abs, "rms_nm": rms,
        "max_rpm": max_rpm, "peak_util": peak_util,
        "speed_ok": speed_ok, "peak_ok": peak_ok,
        "rms_ok": rms_ok, "regen_fraction": regen_samples/samples,
        "continuous_capacity_at_peak_speed_nm": min_cont,
    }


def print_drive_study(
    case: str, geo: Geometry, mech: Mechanics, drive: DriveAssumptions,
) -> None:
    print("\nStep 3c: NONIDEAL educational drive screening (J1 alone, J2 locked)")
    print("  All motor and gearbox values below are illustrative, NOT a catalogued pair.")
    print(f"  Motor continuous={drive.motor_continuous_nm:.3f} Nm, transient peak="
          f"{drive.motor_peak_nm:.3f} Nm up to {drive.motor_base_rpm:.0f} rpm;")
    print(f"  assumed constant-power decline to {drive.motor_max_rpm:.0f} rpm max.")
    print(f"  Per-stage eta forward={drive.stage_forward_eta:.3f}, reverse="
          f"{drive.stage_reverse_eta:.3f}; ratio/stage<={drive.stage_max_ratio:g}.")
    print(f"  Added gear input inertia/stage={drive.gear_input_inertia_per_stage_kgm2:.2e} kgm2"
          f"; dwell={drive.dwell_s:.2f} s (zero holding torque assumed).")
    print("  N   stage  etaF etaR   maxrpm   peakNm   RMSNm  speed  peak  RMS  backdrive")
    jload = mass_properties(case, 0.0, geo).j1_kgm2
    n_star = sqrt(jload/mech.motor_rotor_inertia_kgm2)
    ratios = tuple(sorted(set((5., 10., 20., 30., 50., 75., 100., 150., 200.,
                               n_star, mech.gear_ratio))))
    for n in ratios:
        d = drive_ratio_screen(case, geo, mech, drive, n)
        ok = lambda k: "OK" if d[k] else "FAIL"
        print(f"  {n:5.1f} {d['stages']:5d}  {d['eta_forward']:.3f} "
              f"{d['eta_reverse']:.3f} {d['max_rpm']:8.0f} "
              f"{d['peak_nm']:8.4f} {d['rms_nm']:7.4f} "
              f" {ok('speed_ok'):>4} {ok('peak_ok'):>4} {ok('rms_ok'):>4} "
              f"{d['regen_fraction']:.2f}")
    print("  Peak checks use hypothetical speed-dependent MOTOR capacity at EACH instant.")
    print("  RMS check is conservative: RMS torque < lowest motor continuous capacity")
    print("  over move speed range. It is not a thermal certification or full cycle.")
    print("  Gear backdriving assumes a reversible transmission. Some reducers")
    print("  exhibit very different reverse characteristics or cannot backdrive.")
    print("  J1+J2 simultaneous motion, real torque-speed curves, actual gear inertia,")
    print("  high/low-speed efficiency, preloads, static friction and shocks need validation.")


def kinetic_friction_nm(
    omega_rad_s: float, coulomb_nm: float, viscous_nms_per_rad: float
) -> float:
    """Positive drive torque needed to OVERCOME kinetic joint friction [Nm].

    For nonzero motion: T = Tc*sign(omega) + b*omega.
    At omega=0, we return 0 solely as a trajectory-sampling convention;
    real STATIC friction may take any value in a finite interval, and
    breakaway/stiction torque is NOT predicted by this function.
    This is output-side joint/bearing/link friction; do NOT count gear
    internal losses here and again through gear efficiency.
    """
    if omega_rad_s > 0:
        return coulomb_nm + viscous_nms_per_rad * omega_rad_s
    if omega_rad_s < 0:
        return -coulomb_nm + viscous_nms_per_rad * omega_rad_s
    return 0.0


def coupled_motion(
    case: str, geo: Geometry, mech: Mechanics, samples: int = 4000,
    include_friction: bool = True,
) -> tuple[float, float, float, float]:
    """Ideal 2R trajectory; optional hypothesized kinetic friction on outputs."""
    peak1 = peak2 = sumsq1 = sumsq2 = 0.0
    # Avoid exactly the discontinuity t = T/2: sample each interval at midpoint.
    for i in range(samples):
        t = mech.move_time_s * (i + .5) / samples
        q2, w2, a2 = triangular_profile(t, mech.move_time_s, mech.move_angle_rad)
        _q1, w1, a1 = triangular_profile(t, mech.move_time_s, mech.move_angle_rad)
        t1, t2 = joint_torques(case, q2, w1, w2, a1, a2, geo)
        if include_friction:
            t1 += kinetic_friction_nm(w1, mech.j1_coulomb_nm, mech.j1_viscous_nms_per_rad)
            t2 += kinetic_friction_nm(w2, mech.j2_coulomb_nm, mech.j2_viscous_nms_per_rad)
        peak1 = max(peak1, abs(t1))
        peak2 = max(peak2, abs(t2))
        sumsq1 += t1*t1
        sumsq2 += t2*t2
    return peak1, peak2, sqrt(sumsq1 / samples), sqrt(sumsq2 / samples)


def shaft_screen(bend_nm: float, yaw_torque_nm: float, reach_m: float, m: Mechanics) -> dict[str, float]:
    """Ideal solid uniform steel beam and ideal point support reactions.

    Real bearing clearance, preload stiffness, housing compliance, shaft steps,
    loads outside idealized end couple and fatigue are all NOT INCLUDED.
    """
    d, h, a, E = m.shaft_d_m, m.bearing_span_m, m.flange_overhang_m, m.young_pa
    I = pi*d**4/64
    Jp = pi*d**4/32
    sigma = 32*bend_nm/(pi*d**3)
    tau = 16*yaw_torque_nm/(pi*d**3)
    slope = bend_nm*(h/3 + a)/(E*I)
    displacement = bend_nm*(a*h/3 + a*a/2)/(E*I)
    phi = yaw_torque_nm*m.shaft_torsion_length_m/(m.shear_pa*Jp)
    return {
        "moment_reaction_n": bend_nm/h,
        "von_mises_mpa": sqrt(sigma*sigma+3*tau*tau)/1e6,
        "tilt_mrad": slope*1e3,
        "flange_translation_mm": displacement*1e3,
        "tip_vertical_from_shaft_mm": (displacement+reach_m*slope)*1e3,
        "twist_deg": degrees(phi),
        "tip_tangential_from_shaft_mm": reach_m*phi*1e3,
    }


def print_case(case: str, geo: Geometry, mech: Mechanics) -> None:
    name = "4.5 kg design hypothesis" if case == "base" else "6.0 kg heavier hypothesis"
    mass = mass_properties(case, 0.0, geo)
    a_peak = 4*mech.move_angle_rad/mech.move_time_s**2
    w_peak_rpm = (2*mech.move_angle_rad/mech.move_time_s)*60/(2*pi)
    one_axis_tau = mass.j1_kgm2*a_peak
    ideal_pk1, ideal_pk2, ideal_rms1, ideal_rms2 = coupled_motion(
        case, geo, mech, include_friction=False
    )
    pk1, pk2, rms1, rms2 = coupled_motion(case, geo, mech)
    beam = shaft_screen(mass.gravity_moment_nm, pk1, geo.l1_m+geo.l2_m, mech)

    print(f"\n=== {name} ===")
    print("Step 1: Mass and center of mass (q2=0, fully extended)")
    print("  m [kg]  x_COM [mm]  J1 [kg m^2]  J2 [kg m^2]   component")
    for part in PARTS:
        mv, x, _, j1, j2, _ = component_contribution(part, case, geo, 0.0)
        print(f"  {mv:5.2f}     {x*1000:7.1f}     {j1:9.6f}    {j2:9.6f}   {part.name}")
    print(f"  TOTAL {mass.total_kg:.2f} kg; COM from J1: {mass.x_com_m*1e3:.1f} mm")
    print(f"  J1 inertia: {mass.j1_kgm2:.6f} kg m^2; J2: {mass.j2_kgm2:.6f} kg m^2")
    print(f"  Mass on the J2 output: {mass.link2_mass_kg:.2f} kg at s={mass.link2_local_com_m*1e3:.1f} mm")

    print("Step 2: Gravity -> J1 support loads (NOT J1 yaw motor torque)")
    print(f"  Axial weight: {mass.total_kg*G:.2f} N; overturning: {mass.gravity_moment_nm:.3f} N m")
    print(f"  Ideal bearing radial couple per side: M/h={beam['moment_reaction_n']:.1f} N")

    print("Step 3: Motion -> motor/gearbox output load (ideal model only)")
    print(f"  J1 {degrees(mech.move_angle_rad):.0f} deg in {mech.move_time_s:.2f} s: "
          f"alpha peak={a_peak:.3f} rad/s^2, omega peak={w_peak_rpm:.1f} rpm")
    print(f"  J1-only load inertia peak: {one_axis_tau:.3f} N m")
    print(f"  Ideal 2R dynamics, no friction: J1 peak={ideal_pk1:.3f}, RMS={ideal_rms1:.3f}; "
          f"J2 peak={ideal_pk2:.3f}, RMS={ideal_rms2:.3f} N m")
    print(f"  Hypothesized OUTPUT friction: J1 Tc={mech.j1_coulomb_nm:.3f} N m, "
          f"b={mech.j1_viscous_nms_per_rad:.3f} N m s/rad; "
          f"J2 Tc={mech.j2_coulomb_nm:.3f}, b={mech.j2_viscous_nms_per_rad:.3f}")
    print(f"  Dynamics + kinetic friction: J1 peak={pk1:.3f}, RMS={rms1:.3f}; "
          f"J2 peak={pk2:.3f}, RMS={rms2:.3f} N m")
    motor_load_only = pk1/(mech.gear_ratio*mech.gear_efficiency)
    rotor_only = mech.motor_rotor_inertia_kgm2*mech.gear_ratio*a_peak
    print(f"  Illustrative J1 gear {mech.gear_ratio:g}:1: peak motor speed "
          f"{w_peak_rpm*mech.gear_ratio:.0f} rpm")
    print(f"  Rough MOTION-side magnitude only: peak |T_out|/(N*eta)={motor_load_only:.4f} "
          f"+ rotor accel magnitude~{rotor_only:.4f} = {motor_load_only+rotor_only:.4f} N m")
    print("  (Not correct for all braking/regenerative phases; gearbox loss, static friction,")
    print("   gear inertia, real efficiency, duty and emergencies remain unmodeled.)")

    print("Step 4: Shaft/bearing idealized stress and deflection")
    print(f"  Shaft {mech.shaft_d_m*1000:.0f} mm, h={mech.bearing_span_m*1000:.0f} mm, "
          f"overhang={mech.flange_overhang_m*1000:.0f} mm")
    print(f"  von Mises={beam['von_mises_mpa']:.2f} MPa; "
          f"shaft-only tilt={beam['tilt_mrad']:.3f} mrad")
    print(f"  Shaft-only tip vertical displacement={beam['tip_vertical_from_shaft_mm']:.3f} mm")
    print(f"  Shaft-only twist={beam['twist_deg']:.4f} deg; "
          f"tip tangential shift={beam['tip_tangential_from_shaft_mm']:.3f} mm")
    print("  (Not predicted total robot accuracy; bearing/housing/link compliances absent.)")


def self_test() -> None:
    geo = Geometry()
    base, heavy = (mass_properties(c, 0, geo) for c in ("base", "heavy"))
    def close(actual: float, expected: float, tol: float = 1e-5) -> None:
        assert abs(actual-expected) < tol, (actual, expected)
    close(base.total_kg, 4.5)
    close(heavy.total_kg, 6.0)
    close(base.x_com_m, .17033)
    close(heavy.x_com_m, .17008)
    close(base.j1_kgm2, .1513858)
    close(heavy.j1_kgm2, .2010433)
    close(base.j2_kgm2, .0227142)
    close(heavy.j2_kgm2, .0299717)
    close(base.gravity_moment_nm, 7.5194, .001)
    close(heavy.gravity_moment_nm, 10.0111, .001)
    assert base.j1_kgm2 > base.j2_kgm2 > 0
    # The J2 motor housing mass belongs to J1, not J2 output inertial load.
    j2_drive = next(p for p in PARTS if p.location == "at_j2")
    assert component_contribution(j2_drive, "base", geo, 0.0)[4] == 0.0
    # At full extension q2=0 and all rates zero, dynamic terms reduce to M(q)*q_ddot.
    t1, t2 = joint_torques("base", 0, 0, 0, 1, 0, geo)
    close(t1, base.j1_kgm2)
    close(t2, base.j2_kgm2 + base.coupling_B_kgm2)
    # Signed kinetic friction: opposes motion; STATIC stiction remains unknown.
    close(kinetic_friction_nm(3.0, .08, .015), .125)
    close(kinetic_friction_nm(-3.0, .08, .015), -.125)
    close(kinetic_friction_nm(0.0, .08, .015), 0.0)
    # Ideal ratio optimum: equal reflected-load and rotor inertia, and a local minimum.
    jm, jl = 2e-6, heavy.j1_kgm2
    nstar = sqrt(jl/jm)
    close(nstar, 317.051494, 1e-4)
    left = ideal_inertia_ratio_screen(jl, jm, 2*pi, 30, nstar/1.1)[2]
    opt = ideal_inertia_ratio_screen(jl, jm, 2*pi, 30, nstar)[2]
    right = ideal_inertia_ratio_screen(jl, jm, 2*pi, 30, nstar*1.1)[2]
    assert opt < left and opt < right
    close(ideal_inertia_ratio_screen(jl, jm, 2*pi, 30, nstar)[3], 1.0, 1e-9)
    # A reversible gear loses power in BOTH directions, but torque mapping differs.
    close(motor_torque_from_joint_nm(1, 1, 0, 10, .9, .9, 0)[0], 1/9)
    close(motor_torque_from_joint_nm(-1, 1, 0, 10, .9, .9, 0)[0], -.09)
    close(motor_torque_from_joint_nm(1, -1, 0, 10, .9, .9, 0)[0], .09)
    # At equal speed, more stages should have lower assumed efficiency.
    hypothetical = DriveAssumptions()
    assert gearbox_stage_screen(100, hypothetical)[0] == 2
    assert gearbox_stage_screen(10, hypothetical)[0] == 1
    close(motor_torque_capacity_nm(3000, hypothetical)[0], .16)
    close(motor_torque_capacity_nm(5000, hypothetical)[0], .096)
    assert motor_torque_capacity_nm(5500, hypothetical) == (0.0, 0.0)
    d_ok = drive_ratio_screen("heavy", geo, Mechanics(), hypothetical, 10, 160)
    d_bad = drive_ratio_screen("heavy", geo, Mechanics(), hypothetical, 317, 160)
    assert d_ok["speed_ok"] and not d_bad["speed_ok"]
    assert d_ok["peak_nm"] > 0 and d_ok["rms_nm"] > 0
    assert d_ok["peak_ok"] and d_ok["rms_ok"]
    # Energy balance: motoring input power exceeds output, regeneration smaller.
    fwd_nm, _ = motor_torque_from_joint_nm(1, 2, 0, 10, .9, .8, 0)
    rev_nm, _ = motor_torque_from_joint_nm(-1, 2, 0, 10, .9, .8, 0)
    close(fwd_nm*(10*2), 1*2/.9)
    close(rev_nm*(10*2), (-1*2)*.8)
    # Profiles must share displacement/time and endpoint velocities.
    for profile in ("triangular", "trapezoidal", "s-curve"):
        q0, w0, _, _ = motion_profile(0, 1, pi/2, profile)
        qT, wT, _, _ = motion_profile(1, 1, pi/2, profile)
        close(q0, 0)
        close(qT, pi/2)
        close(w0, 0)
        close(wT, 0)
    tri = motion_profile_stats("heavy", geo, Mechanics(), "triangular")
    trap = motion_profile_stats("heavy", geo, Mechanics(), "trapezoidal")
    smooth = motion_profile_stats("heavy", geo, Mechanics(), "s-curve")
    close(tri["average_rpm"], 15)
    close(tri["max_rpm"], 30)
    close(trap["max_rpm"], 20)
    close(smooth["max_rpm"], 28.125)
    close(tri["max_accel_rads2"], 2*pi)
    close(trap["max_accel_rads2"], 8*pi/3)
    close(smooth["max_jerk_rads3"], 30*pi)
    assert trap["rms_load_torque_nm"] < tri["rms_load_torque_nm"]
    # Turning the example friction on must alter the trajectory torques.
    demo = Mechanics(j1_coulomb_nm=.08, j1_viscous_nms_per_rad=.015)
    ideal = coupled_motion("heavy", geo, demo, include_friction=False)
    with_friction = coupled_motion("heavy", geo, demo, include_friction=True)
    assert any(abs(a-b)>1e-4 for a,b in zip(ideal,with_friction))
    print("Reference sizing checks passed (illustrative reference model only).")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--case", choices=("base", "heavy", "both"), default="both")
    parser.add_argument("--shaft-mm", type=float, default=20.0)
    parser.add_argument("--bearing-gap-mm", type=float, default=50.0)
    parser.add_argument("--overhang-mm", type=float, default=15.0)
    parser.add_argument("--torsion-length-mm", type=float, default=75.0)
    parser.add_argument("--move-time-s", type=float, default=1.0)
    parser.add_argument("--ratio", type=float, default=10.0)
    parser.add_argument("--drive-study", action="store_true",
                        help="hypothetical reversible gearbox + motor speed-torque screening")
    parser.add_argument("--motor-cont-nm", type=float, default=0.16,
                        help="hypothetical motor continuous torque to base speed [Nm]")
    parser.add_argument("--motor-peak-nm", type=float, default=0.48,
                        help="hypothetical motor transient peak torque to base speed [Nm]")
    parser.add_argument("--motor-base-rpm", type=float, default=3000.0,
                        help="hypothetical motor constant-torque upper speed [rpm]")
    parser.add_argument("--stage-forward-eff", type=float, default=0.97)
    parser.add_argument("--stage-reverse-eff", type=float, default=0.95)
    parser.add_argument("--gear-inertia-per-stage", type=float, default=0.0,
                        help="hypothetical equivalent input inertia per gear stage [kg*m^2]")
    parser.add_argument("--dwell-s", type=float, default=0.0,
                        help="zero-torque pause appended to J1 move for RMS illustration [s]")
    parser.add_argument("--profile-study", action="store_true",
                        help="compare triangular, trapezoidal and quintic S-curve J1 motion")
    parser.add_argument("--ramp-fraction", type=float, default=.25,
                        help="trapezoid acceleration fraction per end of move, (0, 0.5]")
    parser.add_argument("--ratio-study", action="store_true",
                        help="print educational single-axis inertia-optimum gear ratio comparison")
    parser.add_argument("--motor-max-rpm", type=float, default=None,
                        help="hypothetical maximum motor speed for ratio / drive study [rpm]")
    parser.add_argument("--rotor-inertia-kgm2", type=float, default=2e-6,
                        help="assumed J1 motor rotor inertia [kg*m^2], NOT measured")
    parser.add_argument("--j1-coulomb", type=float, default=0.0,
                        help="hypothetical output Coulomb friction J1 [Nm]")
    parser.add_argument("--j2-coulomb", type=float, default=0.0,
                        help="hypothetical output Coulomb friction J2 [Nm]")
    parser.add_argument("--j1-viscous", type=float, default=0.0,
                        help="hypothetical output viscous coefficient J1 [Nm*s/rad]")
    parser.add_argument("--j2-viscous", type=float, default=0.0,
                        help="hypothetical output viscous coefficient J2 [Nm*s/rad]")
    parser.add_argument("--self-test", action="store_true", help="check reference equations and mass budget")
    args = parser.parse_args()
    for flag in ("shaft_mm", "bearing_gap_mm", "move_time_s", "ratio", "torsion_length_mm"):
        if getattr(args, flag) <= 0:
            parser.error(f"--{flag.replace('_', '-')} must be > 0")
    if args.motor_cont_nm <= 0 or args.motor_peak_nm < args.motor_cont_nm:
        parser.error("require --motor-peak-nm >= --motor-cont-nm > 0")
    if args.motor_base_rpm <= 0:
        parser.error("--motor-base-rpm must be > 0")
    if args.drive_study and args.motor_max_rpm is not None and args.motor_max_rpm < args.motor_base_rpm:
        parser.error("--motor-max-rpm must be >= --motor-base-rpm")
    if not 0 < args.stage_forward_eff <= 1 or not 0 < args.stage_reverse_eff <= 1:
        parser.error("gear stage efficiencies must be in (0,1]")
    if args.drive_study and args.ratio < 1:
        parser.error("--ratio must be >= 1 in the gearbox drive study")
    if not 0 < args.ramp_fraction <= .5:
        parser.error("--ramp-fraction must be in (0,0.5]")
    if args.gear_inertia_per_stage < 0 or args.dwell_s < 0:
        parser.error("gear inertia and dwell time must be nonnegative")
    if args.motor_max_rpm is not None and args.motor_max_rpm <= 0:
        parser.error("--motor-max-rpm must be > 0")
    if args.rotor_inertia_kgm2 <= 0:
        parser.error("--rotor-inertia-kgm2 must be > 0")
    if args.overhang_mm < 0:
        parser.error("--overhang-mm must be >= 0")
    for flag in ("j1_coulomb", "j2_coulomb", "j1_viscous", "j2_viscous"):
        if getattr(args, flag) < 0:
            parser.error(f"--{flag.replace('_', '-')} must be >= 0")
    return args


def main() -> None:
    args = parse_args()
    if args.self_test:
        self_test()
        return
    geo = Geometry()
    mech = Mechanics(shaft_d_m=args.shaft_mm/1000,
                     bearing_span_m=args.bearing_gap_mm/1000,
                     flange_overhang_m=args.overhang_mm/1000,
                     shaft_torsion_length_m=args.torsion_length_mm/1000,
                     move_time_s=args.move_time_s, gear_ratio=args.ratio,
                     motor_rotor_inertia_kgm2=args.rotor_inertia_kgm2,
                     j1_coulomb_nm=args.j1_coulomb,
                     j2_coulomb_nm=args.j2_coulomb,
                     j1_viscous_nms_per_rad=args.j1_viscous,
                     j2_viscous_nms_per_rad=args.j2_viscous)
    print("SCARA-01 | PARAMETRIC SIZING STUDY | UNVALIDATED HYPOTHESES")
    print("Assumptions: J2=0 extended for COM/shaft; simultaneous ideal J1/J2 trial for dynamics.")
    # This optional study is a distinct 1-axis educational thought experiment.
    drive = None
    if args.drive_study:
        drive = DriveAssumptions(
            motor_continuous_nm=args.motor_cont_nm,
            motor_peak_nm=args.motor_peak_nm,
            motor_base_rpm=args.motor_base_rpm,
            motor_max_rpm=max(5000.0, args.motor_base_rpm) if args.motor_max_rpm is None else args.motor_max_rpm,
            stage_forward_eta=args.stage_forward_eff,
            stage_reverse_eta=args.stage_reverse_eff,
            gear_input_inertia_per_stage_kgm2=args.gear_inertia_per_stage,
            dwell_s=args.dwell_s,
        )
    for case in (("base", "heavy") if args.case == "both" else (args.case,)):
        print_case(case, geo, mech)
        if args.ratio_study:
            print_ratio_study(case, geo, mech, args.motor_max_rpm)
        if drive is not None:
            print_drive_study(case, geo, mech, drive)
        if args.profile_study:
            print_motion_profiles(case, geo, mech, args.ramp_fraction)
    print("\nNEXT LEARNING CHECK: Change one assumption, predict which result changes and why.")
    print("Not included: real bearing preload/life, housing and link flexibility, fatigue, shock, actual CAD BOM.")


if __name__ == "__main__":
    main()
