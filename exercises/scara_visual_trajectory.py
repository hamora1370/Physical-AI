#!/usr/bin/env python3
"""SCARA-01 visual trajectory lesson. Publishes synthetic joint states only.

Use only with the isolated RRPR teaching model, never a physical robot.
No controller, encoder feedback, collision checking or actuator limits.
Run: python3 exercises/scara_visual_trajectory.py --self-test
     python3 exercises/scara_visual_trajectory.py --duration 3
"""

import argparse
import math

JOINTS = ["j1", "j2", "j3", "j4"]
START = (0.0, math.pi / 2, 0.04, -math.pi / 2)
END = (math.pi / 2, math.pi / 2, 0.04, -math.pi)
HOLD_S = 2.0
RATE_HZ = 20.0


def trajectory(t, duration):
    """Position and velocity after a clamped, quintic rest-to-rest move."""
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("duration must be finite and positive")
    u = min(1.0, max(0.0, t / duration))
    blend = 10*u**3 - 15*u**4 + 6*u**5
    blend_rate = 30*u**2 * (1-u)**2 / duration
    q = [a + (b-a)*blend for a, b in zip(START, END)]
    dq = [(b-a)*blend_rate for a, b in zip(START, END)]
    return q, dq


def self_test():
    for t, expected in [(-1, START), (0, START), (1, END), (2, END)]:
        q, dq = trajectory(t, 1)
        assert all(math.isclose(a, b, abs_tol=1e-12) for a,b in zip(q, expected))
        assert all(v == 0 for v in dq)
    for i in range(101):
        q, dq = trajectory(i/100, 1)
        assert math.isclose(q[0]+q[1]+q[3], 0, abs_tol=1e-12)
        assert math.isclose(dq[0]+dq[1]+dq[3], 0, abs_tol=1e-12)
        assert q[1] == START[1] and q[2] == START[2]
        assert dq[1] == dq[2] == 0
    q, dq = trajectory(.5, 1)
    assert math.isclose(q[0], math.pi/4)
    assert math.isclose(dq[0], 1.875*math.pi/2)
    assert math.isclose(dq[3], -dq[0])
    for bad in (0,-1,float("nan"),float("inf")):
        try:
            trajectory(0,bad)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid duration accepted")
    print("PASS: endpoints, rest, 101 constant-yaw samples, midpoint and duration validation")


def run_ros(duration):
    # Imports here keep numerical self-test usable without ROS.
    import rclpy
    from rclpy.node import Node
    from sensor_msgs.msg import JointState

    class VisualTrajectory(Node):
        def __init__(self):
            super().__init__("scara_visual_trajectory")
            self.publisher = self.create_publisher(JointState, "joint_states", 10)
            self.start = self.get_clock().now()
            self.timer = self.create_timer(1 / RATE_HZ, self.tick)
            self.finished = False
            self.get_logger().info("Synthetic states only. Hold 2 s, move, then hold final pose.")

        def tick(self):
            now = self.get_clock().now()
            t = (now - self.start).nanoseconds / 1e9 - HOLD_S
            q, dq = trajectory(t, duration)
            msg = JointState()
            msg.header.stamp = now.to_msg()
            msg.name = JOINTS
            msg.position = q
            msg.velocity = dq
            self.publisher.publish(msg)
            if t >= duration and not self.finished:
                self.finished = True
                self.get_logger().info("Trajectory complete. Publishing final virtual pose; Ctrl+C to exit.")

    rclpy.init(args=[])
    node = VisualTrajectory()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--duration", type=float, default=1.0)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    if not math.isfinite(args.duration) or args.duration <= 0:
        parser.error("--duration must be finite and positive")
    run_ros(args.duration)


if __name__ == "__main__":
    main()
