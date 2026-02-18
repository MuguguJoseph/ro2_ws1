// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from my_robot_interfaces:msg/ActivateRobot.idl
// generated code does not contain a copyright notice

#ifndef MY_ROBOT_INTERFACES__MSG__DETAIL__ACTIVATE_ROBOT__STRUCT_HPP_
#define MY_ROBOT_INTERFACES__MSG__DETAIL__ACTIVATE_ROBOT__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__my_robot_interfaces__msg__ActivateRobot __attribute__((deprecated))
#else
# define DEPRECATED__my_robot_interfaces__msg__ActivateRobot __declspec(deprecated)
#endif

namespace my_robot_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct ActivateRobot_
{
  using Type = ActivateRobot_<ContainerAllocator>;

  explicit ActivateRobot_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->activate_robot_state = false;
    }
  }

  explicit ActivateRobot_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->activate_robot_state = false;
    }
  }

  // field types and members
  using _activate_robot_state_type =
    bool;
  _activate_robot_state_type activate_robot_state;

  // setters for named parameter idiom
  Type & set__activate_robot_state(
    const bool & _arg)
  {
    this->activate_robot_state = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    my_robot_interfaces::msg::ActivateRobot_<ContainerAllocator> *;
  using ConstRawPtr =
    const my_robot_interfaces::msg::ActivateRobot_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<my_robot_interfaces::msg::ActivateRobot_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<my_robot_interfaces::msg::ActivateRobot_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      my_robot_interfaces::msg::ActivateRobot_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<my_robot_interfaces::msg::ActivateRobot_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      my_robot_interfaces::msg::ActivateRobot_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<my_robot_interfaces::msg::ActivateRobot_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<my_robot_interfaces::msg::ActivateRobot_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<my_robot_interfaces::msg::ActivateRobot_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__my_robot_interfaces__msg__ActivateRobot
    std::shared_ptr<my_robot_interfaces::msg::ActivateRobot_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__my_robot_interfaces__msg__ActivateRobot
    std::shared_ptr<my_robot_interfaces::msg::ActivateRobot_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const ActivateRobot_ & other) const
  {
    if (this->activate_robot_state != other.activate_robot_state) {
      return false;
    }
    return true;
  }
  bool operator!=(const ActivateRobot_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct ActivateRobot_

// alias to use template instance with default allocator
using ActivateRobot =
  my_robot_interfaces::msg::ActivateRobot_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace my_robot_interfaces

#endif  // MY_ROBOT_INTERFACES__MSG__DETAIL__ACTIVATE_ROBOT__STRUCT_HPP_
