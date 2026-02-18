// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from my_robot_interfaces:msg/ActivateRobot.idl
// generated code does not contain a copyright notice

#ifndef MY_ROBOT_INTERFACES__MSG__DETAIL__ACTIVATE_ROBOT__BUILDER_HPP_
#define MY_ROBOT_INTERFACES__MSG__DETAIL__ACTIVATE_ROBOT__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "my_robot_interfaces/msg/detail/activate_robot__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace my_robot_interfaces
{

namespace msg
{

namespace builder
{

class Init_ActivateRobot_activate_robot_state
{
public:
  Init_ActivateRobot_activate_robot_state()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  ::my_robot_interfaces::msg::ActivateRobot activate_robot_state(::my_robot_interfaces::msg::ActivateRobot::_activate_robot_state_type arg)
  {
    msg_.activate_robot_state = std::move(arg);
    return std::move(msg_);
  }

private:
  ::my_robot_interfaces::msg::ActivateRobot msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::my_robot_interfaces::msg::ActivateRobot>()
{
  return my_robot_interfaces::msg::builder::Init_ActivateRobot_activate_robot_state();
}

}  // namespace my_robot_interfaces

#endif  // MY_ROBOT_INTERFACES__MSG__DETAIL__ACTIVATE_ROBOT__BUILDER_HPP_
