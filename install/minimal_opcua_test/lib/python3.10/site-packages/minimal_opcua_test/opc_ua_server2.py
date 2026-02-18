#!/usr/bin/env python3
import asyncio
import logging
import rclpy
from rclpy.node import Node
from asyncua import Server, ua


class MinimalOpcUaServer(Node):
    def __init__(self):
        # Initialize ROS 2 Node
        super().__init__("minimal_opcua_server")
        self.get_logger().info("ROS 2 Node Started")

        # OPC UA Server setup
        self.ua_server = Server()
        self.endpoint = (
            "opc.tcp://172.16.40.116:4840"  # 0.0.0.0 listens on all interfaces
        )
        self.ua_namespace = "ros2_opcua_minimal"
        self.ua_idx = None
        self.ua_nodes = {}

    async def init_opcua(self):
        """Initialize the OPC UA server settings"""
        await self.ua_server.init()
        self.ua_server.set_endpoint(self.endpoint)
        self.ua_server.set_server_name("ROS2 OPC UA Server")

        # Register namespace
        uri = f"http://ros2.opcua.{self.ua_namespace}"
        self.ua_idx = await self.ua_server.register_namespace(uri)

        # Create a sample variable just to prove it works
        objects = self.ua_server.get_objects_node()
        self.ua_nodes["ros_time"] = await objects.add_variable(
            self.ua_idx, "ROSTime", 0.0, varianttype=ua.VariantType.Double
        )
        # Allow the variable to be written to by clients (optional)
        await self.ua_nodes["ros_time"].set_writable()

        self.get_logger().info(f"OPC UA Initialized at {self.endpoint}")

    async def run(self):
        """Main execution loop handling both ROS 2 and OPC UA"""

        # Initialize OPC UA
        await self.init_opcua()

        # Start OPC UA Server context
        async with self.ua_server:
            self.get_logger().info("OPC UA Server is serving...")

            # This is the main loop that keeps both ROS and OPC UA alive
            while rclpy.ok():
                # 1. Handle ROS 2 callbacks (non-blocking)
                rclpy.spin_once(self, timeout_sec=0)

                # 2. Update OPC UA variable with current ROS Time (Example logic)
                current_time = self.get_clock().now().seconds_nanoseconds()[0]
                await self.ua_nodes["ros_time"].write_value(float(current_time))

                # 3. Yield control to asyncio loop so OPC UA handles requests
                await asyncio.sleep(0.01)


async def run_server(args=None):
    rclpy.init(args=args)
    node = MinimalOpcUaServer()

    try:
        await node.run()
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            node.destroy_node()
            rclpy.shutdown()


# 2. Create a SYNCHRONOUS main function for setup.py to call
def main(args=None):
    try:
        # This wrapper triggers the async event loop
        asyncio.run(run_server(args))
    except KeyboardInterrupt:
        pass


# 3. Keep this for direct execution (python3 file.py)
if __name__ == "__main__":
    main()
