#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from opcua import Client, ua
import time
import threading
import math
from sensor_msgs.msg import JointState
from std_msgs.msg import Bool


class DualOpcUaClient(Node):
    def __init__(self):
        super().__init__("dual_opcua_client")
        self.get_logger().info("Starting DUAL OPC UA Client (Master/Replica Mode)...")

        # ======================================================================
        # 1. CONFIGURATION
        # ======================================================================

        # --- Server 1 (The REPLICA/TWIN) ---
        # We will WRITE to this server, but ignore its control signals
        self.declare_parameter("server1_url", "opc.tcp://172.16.40.116:4840")
        self.url_1 = self.get_parameter("server1_url").value

        # --- Server 2 (The MASTER/PLC) ---
        # We will READ control signals from this server
        self.declare_parameter("server2_url", "opc.tcp://172.16.40.3:4840")
        self.url_2 = self.get_parameter("server2_url").value

        # Auth
        self.declare_parameter("opcua_user", "")
        self.declare_parameter("opcua_password", "")
        self.opcua_user = self.get_parameter("opcua_user").value
        self.opcua_password = self.get_parameter("opcua_password").value

        # --- Node IDs ---
        self.declare_parameter("activate_plc_node_id", 'ns=3;s="robot"."activate_plc"')
        self.declare_parameter(
            "activate_robot_node_id", 'ns=3;s="robot"."activate_robot"'
        )
        self.declare_parameter("gripper_arm_node_id", 'ns=3;s="robot"."gripper_arm"')
        self.declare_parameter("robot_ready_node_id", 'ns=3;s="robot"."robot_ready"')

        self.id_plc = self.get_parameter("activate_plc_node_id").value
        self.id_active = self.get_parameter("activate_robot_node_id").value
        self.id_gripper = self.get_parameter("gripper_arm_node_id").value
        self.id_ready = self.get_parameter("robot_ready_node_id").value

        # Joint IDs
        self.joint_pos_ids = []
        self.joint_vel_ids = []
        for i in range(7):
            # Positions
            p_name = f"opcua_joint_pos_{i+1}_node_id"
            p_def = f'ns=3;s="robot"."xArm.Joint_{i+1}Pos"'
            self.declare_parameter(p_name, p_def)
            self.joint_pos_ids.append(self.get_parameter(p_name).value)

            # Velocities
            v_name = f"opcua_joint_vel_{i+1}_node_id"
            v_def = f'ns=3;s="robot"."velocity_{i+1}"'
            self.declare_parameter(v_name, v_def)
            self.joint_vel_ids.append(self.get_parameter(v_name).value)

        # ======================================================================
        # 2. SHARED STATE
        # ======================================================================
        self.shutdown_in_progress = False

        # Data from ROS to write to OPC UA
        self.latest_joint_positions = [0.0] * 7
        self.latest_joint_velocities = [0.0] * 7
        self.latest_drive_joint = None
        self.joint_states_received_first_time = False

        # Internal logic states
        self.activate_plc_state = True
        self.activate_robot_state = False  # This will be controlled by Server 2
        self.robot_ready_state = False

        # --- ROS2 Setup ---
        self.activate_robot_pub = self.create_publisher(
            Bool, "activate_robot_signal", 10
        )
        self.joint_state_subscriber = self.create_subscription(
            JointState, "joint_states", self.joint_state_callback, 10
        )

        # ======================================================================
        # 3. CLIENT SETUP
        # ======================================================================

        # --- Client 1 (Replica) ---
        self.client_1 = Client(self.url_1)
        self.nodes_1 = {}
        if self.opcua_user:
            self.client_1.set_user(self.opcua_user)
        if self.opcua_password:
            self.client_1.set_password(self.opcua_password)

        # --- Client 2 (Master) ---
        self.client_2 = Client(self.url_2)
        self.nodes_2 = {}
        if self.opcua_user:
            self.client_2.set_user(self.opcua_user)
        if self.opcua_password:
            self.client_2.set_password(self.opcua_password)

        # --- Start Threads ---
        # Worker 1: REPLICA (Read Only Status, Write Everything)
        self.thread_1 = threading.Thread(target=self._worker_1)
        self.thread_1.daemon = True
        self.thread_1.start()

        # Worker 2: MASTER (Read Control Signals)
        self.thread_2 = threading.Thread(target=self._worker_2)
        self.thread_2.daemon = True
        self.thread_2.start()

    # ==========================================================================
    # ROS CALLBACKS
    # ==========================================================================
    def joint_state_callback(self, msg: JointState):
        if len(msg.position) >= 7:
            self.latest_joint_positions = list(msg.position[:7])
            self.joint_states_received_first_time = True
        if len(msg.velocity) >= 7:
            self.latest_joint_velocities = list(msg.velocity[:7])
        if len(msg.position) >= 8:
            self.latest_drive_joint = msg.position[7]

    # ==========================================================================
    # WORKER LOGIC
    # ==========================================================================

    def _worker_1(self):
        """Worker for Server 1 (REPLICA) - 172.16.40.116"""
        # is_master = False because this is the Digital Twin/Local Server
        while rclpy.ok() and not self.shutdown_in_progress:
            self._manage_connection(
                self.client_1, "Server 1 (Replica)", self.nodes_1, is_master=False
            )
            time.sleep(0.5)  # Faster update for smooth twin movement

    def _worker_2(self):
        """Worker for Server 2 (MASTER) - 172.16.40.3"""
        # is_master = True because this is the Real PLC sending 'True'
        while rclpy.ok() and not self.shutdown_in_progress:
            self._manage_connection(
                self.client_2, "Server 2 (Master)", self.nodes_2, is_master=True
            )
            time.sleep(0.5)

    def _manage_connection(self, client, server_name, node_storage, is_master):
        """
        Generic function.
        If is_master=True: We READ 'activate_robot' from here.
        If is_master=False: We WRITE 'activate_robot' to here (syncing it).
        """
        try:
            # 1. CHECK CONNECTION
            try:
                client.get_endpoints()
            except Exception:
                try:
                    self.get_logger().info(f"Connecting to {server_name}...")
                    client.connect()
                    self.get_logger().info(f"Connected to {server_name}!")

                    # Load Nodes
                    node_storage["plc"] = client.get_node(self.id_plc)
                    node_storage["active"] = client.get_node(self.id_active)
                    node_storage["gripper"] = client.get_node(self.id_gripper)
                    node_storage["ready"] = client.get_node(self.id_ready)
                    node_storage["joints"] = [
                        client.get_node(nid) for nid in self.joint_pos_ids
                    ]
                    node_storage["vels"] = [
                        client.get_node(nid) for nid in self.joint_vel_ids
                    ]

                    self._write_bool(node_storage["ready"], True)
                except Exception as e:
                    self.get_logger().error(f"Failed to connect {server_name}: {e}")
                    return

            # 2. WRITE COMMON DATA (Joints, Gripper, PLC state)
            # Both servers get these updates
            if self.joint_states_received_first_time:
                self._write_joints(
                    node_storage["joints"], node_storage["vels"], server_name
                )

            self._write_bool(node_storage["plc"], self.activate_plc_state)
            self._write_bool(node_storage["ready"], True)

            if self.latest_drive_joint is not None:
                self._write_float(node_storage["gripper"], self.latest_drive_joint)

            # 3. HANDLE 'ACTIVATE_ROBOT' (The Fix)
            if is_master:
                # MASTER MODE: Read from Server, Update ROS
                val = node_storage["active"].get_value()
                if val != self.activate_robot_state:
                    self.activate_robot_state = val
                    self._publish_activate_robot_state()
                    self.get_logger().info(
                        f"CONTROL UPDATE from {server_name}: Active = {val}"
                    )
            else:
                # REPLICA MODE: Do NOT read. Write internal state TO Server.
                # This forces Server 1 to match Server 2, preventing the conflict.
                self._write_bool(node_storage["active"], self.activate_robot_state)

        except Exception as e:
            self.get_logger().error(f"Error in loop for {server_name}: {e}")

    # ==========================================================================
    # HELPER WRITES
    # ==========================================================================

    def _write_joints(self, joint_nodes, vel_nodes, server_name):
        try:
            for i, rad in enumerate(self.latest_joint_positions):
                deg = math.degrees(rad)
                dv = ua.DataValue(ua.Variant(float(deg), ua.VariantType.Float))
                joint_nodes[i].set_value(dv)

            for i, rad_s in enumerate(self.latest_joint_velocities):
                deg_s = math.degrees(rad_s)
                dv = ua.DataValue(ua.Variant(float(deg_s), ua.VariantType.Float))
                vel_nodes[i].set_value(dv)
        except Exception:
            pass

    def _write_bool(self, node, value):
        try:
            # Check if value is different before writing to save bandwidth/logs
            # (Optimization skipped for simplicity, asyncua handles this well)
            dv = ua.DataValue(ua.Variant(value, ua.VariantType.Boolean))
            node.set_value(dv)
        except Exception:
            pass

    def _write_float(self, node, value):
        try:
            dv = ua.DataValue(ua.Variant(float(value), ua.VariantType.Float))
            node.set_value(dv)
        except Exception:
            pass

    def _publish_activate_robot_state(self):
        msg = Bool()
        msg.data = self.activate_robot_state
        self.activate_robot_pub.publish(msg)

    def on_shutdown(self):
        self.shutdown_in_progress = True
        try:
            if self.nodes_1.get("ready"):
                self.nodes_1["ready"].set_value(
                    ua.DataValue(ua.Variant(False, ua.VariantType.Boolean))
                )
            self.client_1.disconnect()
        except:
            pass
        try:
            if self.nodes_2.get("ready"):
                self.nodes_2["ready"].set_value(
                    ua.DataValue(ua.Variant(False, ua.VariantType.Boolean))
                )
            self.client_2.disconnect()
        except:
            pass


def main(args=None):
    rclpy.init(args=args)
    node = DualOpcUaClient()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.on_shutdown()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
