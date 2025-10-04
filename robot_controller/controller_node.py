import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class RobotController(Node):
    def __init__(self):
        super().__init__('controller_node')
        self.subscription = self.create_subscription(
            String,
            'task_list',
            self.task_callback,
            10
        )

    def task_callback(self, msg):
        self.get_logger().info(f'Received task: {msg.data}')
        # TODO: Add movement logic to go to waypoints

def main(args=None):
    rclpy.init(args=args)
    node = RobotController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
