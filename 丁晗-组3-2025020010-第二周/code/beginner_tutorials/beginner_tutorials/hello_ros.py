#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

class HelloNode(Node):
    def __init__(self):
        super().__init__("hello_ros_node")
        self.get_logger().info("Hello ROS2!")

def main():
    rclpy.init()
    node = HelloNode()
    rclpy.shutdown()

if __name__ == "__main__":
    main()

