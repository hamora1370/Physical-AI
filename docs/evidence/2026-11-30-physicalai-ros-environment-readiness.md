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
- `ros2` and `rviz2` binaries are discoverable in `/opt/ros/lyrical/bin`. **Not yet demonstrated:** successful RViz2 GUI launch, rendering or ROS frame visualization under WSLg.
- `dpkg-query` returned installed `ros-lyrical-desktop` (version `0.13.0-3resolute.20260919.194812`) and `ros-dev-tools` (`1.0.3`).
- Neither `gz` nor `gazebo` is available on `PATH` in this sourced shell. This **does not prove** every Gazebo-related package is absent and no Gazebo simulation has been attempted or confirmed.
- Existing earlier cross-language talker/listener evidence remains separately recorded: [2026-10-23 check](2026-10-23-ros2-talker-listener.md). This check alone does not repeat it.

## Next steps and limits

1. **Optional short visual test:** launch `rviz2` in the same sourced WSL2 GUI-capable session; record whether the GUI opens and its errors if any. No package installation needed for inventory.
2. Proceed to mechanical [Issue #6](https://github.com/hamora1370/Physical-AI/issues/6) next, as agreed; no need to block on installing Gazebo. After preliminary CAD/kinematics, choose ROS URDF/RViz visualization path; test proper Gazebo simulation separately if warranted. RViz is primarily visualization and does not itself establish physical dynamics or contact simulation.
3. Do **not** claim that Gazebo, RViz graphical rendering, URDF, Xacro, simulated pick/place, safety logic, or measured hardware are validated based on executable/package presence alone. No destructive changes or installations were made in this test.
