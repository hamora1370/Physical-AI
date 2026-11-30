# PhysicalAI WSL2 ROS 2 / RViz / Gazebo environment readiness — 2026-11-30

**Scope:** time-boxed, non-destructive environment inventory under [ADR-0003](../decisions/ADR-0003-Q1-scope-and-simulation-fallback.md), related to [ROS issue #2](https://github.com/hamora1370/Physical-AI/issues/2). **Provenance:** learner-supplied shell transcript; assistant has not executed commands in the user's WSL.

## Commands submitted

```bash
echo "=== WSL / Ubuntu ==="
echo "WSL_DISTRO_NAME=${WSL_DISTRO_NAME:-unset}"
grep PRETTY_NAME /etc/os-release

echo "=== ROS 2 ==="
echo "ROS_DISTRO=${ROS_DISTRO:-unset}"
ls /opt/ros 2>/dev/null
if [ -f /opt/ros/lyrical/setup.bash ]; then
    source /opt/ros/lyrical/setup.bash
fi
echo "ROS_DISTRO after source=${ROS_DISTRO:-unset}"

echo "=== Available tools ==="
for cmd in ros2 rviz2 gz gazebo; do
    command -v "$cmd" || echo "$cmd: not found"
done

echo "=== Installed packages ==="
dpkg-query -W ros-lyrical-desktop ros-dev-tools 2>&1
```

## Learner-supplied output

```text
=== WSL / Ubuntu ===
WSL_DISTRO_NAME=PhysicalAI
PRETTY_NAME="Ubuntu 26.04.1 LTS"
=== ROS 2 ===
ROS_DISTRO=unset
lyrical
ROS_DISTRO after source=lyrical
=== Available tools ===
/opt/ros/lyrical/bin/ros2
/opt/ros/lyrical/bin/rviz2
gz: not found
gazebo: not found
=== Installed packages ===
ros-dev-tools   1.0.3
ros-lyrical-desktop     0.13.0-3resolute.20260919.194812
```

## Conclusions supported by output

- `PhysicalAI` is the active WSL distribution and reports Ubuntu 26.04.1 LTS.
- The current shell initially had no `ROS_DISTRO` set; sourcing `/opt/ros/lyrical/setup.bash` set `ROS_DISTRO=lyrical`. This indicates a shell-environment setup issue if a user expects ROS automatically sourced; it is **not** evidence of failed ROS installation.
- `ros2` and `rviz2` binaries are discoverable in `/opt/ros/lyrical/bin`. The **RViz2 GUI and rendering are now demonstrated** by the follow-up screenshot described below; robot-specific ROS frame visualization is still not demonstrated.
- `dpkg-query` returned installed `ros-lyrical-desktop` (version `0.13.0-3resolute.20260919.194812`) and `ros-dev-tools` (`1.0.3`).
- Neither `gz` nor `gazebo` is available on `PATH` in this sourced shell. This **does not prove** every Gazebo-related package is absent and no Gazebo simulation has been attempted or confirmed.
- Existing earlier cross-language talker/listener evidence remains separately recorded: [2026-10-23 check](2026-10-23-ros2-talker-listener.md). This check alone does not repeat it.

## Next steps and limits

1. **Visual test completed:** RViz2 GUI and 3D grid successfully rendered using `QT_QPA_PLATFORM=xcb rviz2`; no installation was needed. The remaining `Fixed Frame: map` / `No tf data` warning is normal without a TF publishing node, and is **not** a robot frame validation.
2. Proceed to mechanical [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) next, as agreed; no need to block on installing Gazebo. After preliminary CAD/kinematics, choose ROS URDF/RViz visualization path; test proper Gazebo simulation separately if warranted. RViz is primarily visualization and does not itself establish physical dynamics or contact simulation.
3. Do **not** claim that Gazebo, robot TF visualization, URDF, Xacro, simulated pick/place, safety logic, or measured hardware are validated merely from successful RViz GUI rendering. No destructive changes or installations were made in this test.

## Follow-up GUI launch evidence — 2026-11-30

The learner attempted `rviz2` after sourcing Lyrical and first reported a failure to create the OGRE/GLX render window:

```text
[ERROR] ... Could not open file: /home/hamora1370/.rviz2/persistent_settings
[INFO] ... Stereo is NOT SUPPORTED
[INFO] ... OpenGl version: 4.5 (GLSL 4.5)
[ERROR] ... rviz::RenderSystem: error creating render window: RenderingAPIException: Invalid parentWindowHandle (wrong server or screen) in GLXWindow::create
```

The learner then tried the process-local Qt platform override:

```bash
QT_QPA_PLATFORM=xcb rviz2
```

**PASS, GUI and renderer:** User-supplied screenshot shows a visible RViz window, Displays and Views panels, the 3D grid rendering correctly, and an approximately `31 fps` indicator. The follow-up terminal output reports OpenGL 4.5 and `Stereo is NOT SUPPORTED` info entries; the prior `Invalid parentWindowHandle` error is absent. This supports that the **X11/XCB Qt backend works** in the learner's current WSL graphical environment. `LIBGL_ALWAYS_SOFTWARE=1` was not required for the successful run.

**Residual warning:** RViz Global Status reads Warn and Fixed Frame is `map` with `No tf data` in the screenshot; there is no reported active TF broadcaster or loaded robot model, so the warning is expected and cannot be scored as an error in GUI rendering or as a successful robot-frame test. A `~/.rviz2/persistent_settings` file-open error still appears but does not prevent the GUI from starting. No claim is made about the cause, persistence or write permissions without additional diagnostics.

**Limits and next action:** Mark **RViz2 window creation and 3D grid rendering PASS**. Keep **URDF/RobotModel + TF display UNTESTED** and Gazebo **not available from current PATH**, not failed after simulation testing. Proceed to mechanical Issue #6; save TF/URDF work for the ROS model integration phase.
