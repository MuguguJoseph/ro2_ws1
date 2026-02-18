// generated from rosidl_generator_c/resource/idl__functions.h.em
// with input from my_robot_interfaces:msg/ActivateRobot.idl
// generated code does not contain a copyright notice

#ifndef MY_ROBOT_INTERFACES__MSG__DETAIL__ACTIVATE_ROBOT__FUNCTIONS_H_
#define MY_ROBOT_INTERFACES__MSG__DETAIL__ACTIVATE_ROBOT__FUNCTIONS_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stdlib.h>

#include "rosidl_runtime_c/visibility_control.h"
#include "my_robot_interfaces/msg/rosidl_generator_c__visibility_control.h"

#include "my_robot_interfaces/msg/detail/activate_robot__struct.h"

/// Initialize msg/ActivateRobot message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * my_robot_interfaces__msg__ActivateRobot
 * )) before or use
 * my_robot_interfaces__msg__ActivateRobot__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_my_robot_interfaces
bool
my_robot_interfaces__msg__ActivateRobot__init(my_robot_interfaces__msg__ActivateRobot * msg);

/// Finalize msg/ActivateRobot message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_my_robot_interfaces
void
my_robot_interfaces__msg__ActivateRobot__fini(my_robot_interfaces__msg__ActivateRobot * msg);

/// Create msg/ActivateRobot message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * my_robot_interfaces__msg__ActivateRobot__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_my_robot_interfaces
my_robot_interfaces__msg__ActivateRobot *
my_robot_interfaces__msg__ActivateRobot__create();

/// Destroy msg/ActivateRobot message.
/**
 * It calls
 * my_robot_interfaces__msg__ActivateRobot__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_my_robot_interfaces
void
my_robot_interfaces__msg__ActivateRobot__destroy(my_robot_interfaces__msg__ActivateRobot * msg);

/// Check for msg/ActivateRobot message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_my_robot_interfaces
bool
my_robot_interfaces__msg__ActivateRobot__are_equal(const my_robot_interfaces__msg__ActivateRobot * lhs, const my_robot_interfaces__msg__ActivateRobot * rhs);

/// Copy a msg/ActivateRobot message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_my_robot_interfaces
bool
my_robot_interfaces__msg__ActivateRobot__copy(
  const my_robot_interfaces__msg__ActivateRobot * input,
  my_robot_interfaces__msg__ActivateRobot * output);

/// Initialize array of msg/ActivateRobot messages.
/**
 * It allocates the memory for the number of elements and calls
 * my_robot_interfaces__msg__ActivateRobot__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_my_robot_interfaces
bool
my_robot_interfaces__msg__ActivateRobot__Sequence__init(my_robot_interfaces__msg__ActivateRobot__Sequence * array, size_t size);

/// Finalize array of msg/ActivateRobot messages.
/**
 * It calls
 * my_robot_interfaces__msg__ActivateRobot__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_my_robot_interfaces
void
my_robot_interfaces__msg__ActivateRobot__Sequence__fini(my_robot_interfaces__msg__ActivateRobot__Sequence * array);

/// Create array of msg/ActivateRobot messages.
/**
 * It allocates the memory for the array and calls
 * my_robot_interfaces__msg__ActivateRobot__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_my_robot_interfaces
my_robot_interfaces__msg__ActivateRobot__Sequence *
my_robot_interfaces__msg__ActivateRobot__Sequence__create(size_t size);

/// Destroy array of msg/ActivateRobot messages.
/**
 * It calls
 * my_robot_interfaces__msg__ActivateRobot__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_my_robot_interfaces
void
my_robot_interfaces__msg__ActivateRobot__Sequence__destroy(my_robot_interfaces__msg__ActivateRobot__Sequence * array);

/// Check for msg/ActivateRobot message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_my_robot_interfaces
bool
my_robot_interfaces__msg__ActivateRobot__Sequence__are_equal(const my_robot_interfaces__msg__ActivateRobot__Sequence * lhs, const my_robot_interfaces__msg__ActivateRobot__Sequence * rhs);

/// Copy an array of msg/ActivateRobot messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_my_robot_interfaces
bool
my_robot_interfaces__msg__ActivateRobot__Sequence__copy(
  const my_robot_interfaces__msg__ActivateRobot__Sequence * input,
  my_robot_interfaces__msg__ActivateRobot__Sequence * output);

#ifdef __cplusplus
}
#endif

#endif  // MY_ROBOT_INTERFACES__MSG__DETAIL__ACTIVATE_ROBOT__FUNCTIONS_H_
