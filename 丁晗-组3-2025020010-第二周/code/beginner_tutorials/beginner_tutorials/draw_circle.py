#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class DrawCircleNode(Node):
    def __init__(self):
        super().__init__("draw_circle_node")
        # 创建速度话题发布者
        self.pub = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        # 10Hz 循环发送速度
        self.timer = self.create_timer(0.1, self.send_velocity)
        self.get_logger().info("开始画圆")

    def send_velocity(self):
        msg = Twist()
        # 线速度和角速度都设为1.0，一边前进一边转弯，轨迹就是圆
        msg.linear.x = 1.0
        msg.angular.z = 1.0
        self.pub.publish(msg)

def main():
    rclpy.init()
    node = DrawCircleNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()


