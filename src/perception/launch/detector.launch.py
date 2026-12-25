"""Launch the color detector with the perception package's console executable."""

from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='perception',
            executable='detector',
            name='detector_basic',
            output='screen',
        ),
    ])