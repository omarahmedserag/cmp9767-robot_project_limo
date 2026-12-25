"""Launch description for the LIMO red-object perception node.

This file connects the installed ``detector`` console entry point to the
``perception`` package. It starts only the Python node; the camera, Gazebo
world and SLAM components must be running independently.
"""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    """Return the launch description that starts ``detector_basic`` on screen."""
    return LaunchDescription([
        Node(
            # Resolve this package and executable from the ament/colcon install.
            package='perception',
            executable='detector',
            # This ROS name is independent of the executable name and can be
            # resolved consistently with ros2 node utilities.
            name='detector_basic',
            output='screen',
        ),
    ])