"""ROS 2 perception node — subscribes to sensors, feeds BCA, publishes actions.

This is a *reference* implementation. Production deployments should:
- Use proper ROS 2 lifecycle nodes
- Add QoS profiles tuned to each sensor
- Implement /people detection for sati threshold modulation
"""

from __future__ import annotations

try:
    import rclpy
    from rclpy.node import Node
    from sensor_msgs.msg import Image, Imu
    from std_msgs.msg import String
except ImportError as e:
    raise SystemExit(
        "ROS 2 (rclpy) not installed. Install with: pip install -e '..[embodied]' "
        "and source /opt/ros/humble/setup.bash"
    ) from e

from src.agent import BuddhistAgent


class EmbodiedBuddhistNode(Node):
    """Bridges ROS 2 sensors → BCA → ROS 2 actuators."""

    def __init__(self) -> None:
        super().__init__("buddhist_agent")
        self.agent = BuddhistAgent()

        # Subscribers (อายตนะ 6)
        self.create_subscription(Image, "/camera/image_raw", self.on_vision, 10)
        self.create_subscription(Imu, "/imu/data", self.on_proprio, 10)
        self.create_subscription(String, "/speech/transcribed", self.on_speech, 10)

        # Publisher (กรรม)
        self.action_pub = self.create_publisher(String, "/agent/response", 10)

        # Latest sensor cache
        self._cache: dict = {}
        self.get_logger().info("🪷 Embodied Buddhist Agent ready")

    def on_vision(self, msg: Image) -> None:
        self._cache["vision"] = f"image_{msg.width}x{msg.height}_t{msg.header.stamp.sec}"

    def on_proprio(self, msg: Imu) -> None:
        self._cache["proprio"] = (
            f"accel=({msg.linear_acceleration.x:.2f},"
            f"{msg.linear_acceleration.y:.2f},{msg.linear_acceleration.z:.2f})"
        )

    def on_speech(self, msg: String) -> None:
        """Speech triggers a full cognition cycle (synchronous for simplicity)."""
        input_data = {
            "text": msg.data,
            "vision": self._cache.get("vision"),
            "proprio": self._cache.get("proprio"),
        }
        result = self.agent.invoke(input_data)

        out = String()
        out.data = result.get("action", "")
        self.action_pub.publish(out)

        if not result.get("mindful_pass", True):
            self.get_logger().warn(
                f"sati blocked: {result.get('mindful_reason', '')}"
            )


def main() -> None:
    rclpy.init()
    node = EmbodiedBuddhistNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
