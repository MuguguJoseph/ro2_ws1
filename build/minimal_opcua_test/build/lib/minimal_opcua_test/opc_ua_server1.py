#!/usr/bin/env python3
import asyncio
import logging
import rclpy
from rclpy.node import Node
from asyncua import Server, ua


class FullRobotOpcUaServer(Node):
    def __init__(self):
        # Initialize ROS 2 Node
        super().__init__("robot_opcua_server")
        self.get_logger().info("ROS 2 OPC UA Server Started")

        # OPC UA Server setup
        self.ua_server = Server()
        # Listen on all interfaces so the client (172.16.40.3) can connect
        self.endpoint = "opc.tcp://172.16.40.116:4840"

        self.ua_idx = None
        self.ua_nodes = {}

    async def init_opcua(self):
        """Initialize the OPC UA server with variables matching the Client"""
        await self.ua_server.init()
        self.ua_server.set_endpoint(self.endpoint)
        self.ua_server.set_server_name("ROS2 Robot Server")

        # --- NAMESPACE HACK ---
        # Your Client expects 'ns=3'.
        # asyncua starts at ns=2. We register a 'dummy' namespace first
        # to occupy ns=2, so our real namespace gets ns=3.
        await self.ua_server.register_namespace(
            "http://dummy.namespace"
        )  # This becomes ns=2

        uri = "http://robotics.digitaltwins.robot"
        self.ua_idx = await self.ua_server.register_namespace(uri)  # This becomes ns=3

        self.get_logger().info(
            f"Registered Namespace '{uri}' at index {self.ua_idx} (Client expects 3)"
        )

        # Get Objects node
        objects = self.ua_server.get_objects_node()

        # Create 'robot' folder
        # We force the NodeID to match the pattern: s="robot"
        self.robot_folder = await objects.add_folder(
            f'ns={self.ua_idx};s="robot"', "robot"
        )

        # --- 1. Create Boolean Control Variables ---
        # Note: We explicitly set the NodeID to match your Client's strings exactly: s="robot"."name"

        # activate_plc
        nid = f'ns={self.ua_idx};s="robot"."activate_plc"'
        self.ua_nodes["activate_plc"] = await self.robot_folder.add_variable(
            nid, "activate_plc", True, varianttype=ua.VariantType.Boolean
        )
        await self.ua_nodes["activate_plc"].set_writable()

        # activate_robot
        nid = f'ns={self.ua_idx};s="robot"."activate_robot"'
        self.ua_nodes["activate_robot"] = await self.robot_folder.add_variable(
            nid, "activate_robot", False, varianttype=ua.VariantType.Boolean
        )
        await self.ua_nodes["activate_robot"].set_writable()

        # robot_ready
        nid = f'ns={self.ua_idx};s="robot"."robot_ready"'
        self.ua_nodes["robot_ready"] = await self.robot_folder.add_variable(
            nid, "robot_ready", False, varianttype=ua.VariantType.Boolean
        )
        await self.ua_nodes["robot_ready"].set_writable()

        # --- 2. Create Gripper Variable ---
        # gripper_arm (Client expects Float)
        nid = f'ns={self.ua_idx};s="robot"."gripper_arm"'
        self.ua_nodes["gripper_arm"] = await self.robot_folder.add_variable(
            nid, "gripper_arm", 0.0, varianttype=ua.VariantType.Float
        )
        await self.ua_nodes["gripper_arm"].set_writable()

        # --- 3. Create Joint Positions (1-7) ---
        for i in range(1, 8):
            # Client ID: ns=3;s="robot"."xArm.Joint_{i}Pos"
            nid = f'ns={self.ua_idx};s="robot"."xArm.Joint_{i}Pos"'
            name = f"xArm.Joint_{i}Pos"

            self.ua_nodes[name] = await self.robot_folder.add_variable(
                nid, name, 0.0, varianttype=ua.VariantType.Float
            )
            await self.ua_nodes[name].set_writable()

        # --- 4. Create Joint Velocities (1-7) ---
        for i in range(1, 8):
            # Client ID: ns=3;s="robot"."velocity_{i}"
            nid = f'ns={self.ua_idx};s="robot"."velocity_{i}"'
            name = f"velocity_{i}"

            self.ua_nodes[name] = await self.robot_folder.add_variable(
                nid, name, 0.0, varianttype=ua.VariantType.Float
            )
            await self.ua_nodes[name].set_writable()

        self.get_logger().info(f"OPC UA Server Initialized at {self.endpoint}")
        self.get_logger().info("Variables created with Client-matching Node IDs.")

    async def run(self):
        """Main execution loop"""
        await self.init_opcua()

        async with self.ua_server:
            self.get_logger().info("OPC UA Server is serving...")

            while rclpy.ok():
                # 1. Process ROS messages
                rclpy.spin_once(self, timeout_sec=0)

                # 2. (Optional) Read values written by the Client to verify communication
                # Example: Read 'activate_plc' which the client writes
                try:
                    plc_val = await self.ua_nodes["activate_plc"].get_value()
                    # Just logging it occasionally so we know it works (optional)
                    # self.get_logger().info(f"Current PLC State: {plc_val}")
                except Exception:
                    pass

                # 3. Yield to asyncio so the server can respond to the client
                await asyncio.sleep(0.01)


# --- SYNC / ASYNC WRAPPERS FOR ROS 2 EXECUTION ---


async def run_server(args=None):
    rclpy.init(args=args)
    node = FullRobotOpcUaServer()

    try:
        await node.run()
    except KeyboardInterrupt:
        pass
    finally:
        if rclpy.ok():
            node.destroy_node()
            rclpy.shutdown()


def main(args=None):
    try:
        asyncio.run(run_server(args))
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
