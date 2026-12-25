"""Ament Python packaging for the perception package.

This setup installs the detector implementation, package metadata, the ament
resource marker and launch description. Its console entry point creates the
ROS 2 executable named ``detector`` used by the launch file.
"""

from setuptools import setup

package_name = 'perception'

setup(
    name=package_name,
    version='0.0.0',
    # Ament can install this module as the detector executable's import target.
    py_modules=['detector'],
    data_files=[
        # Register the package with the ament resource index.
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        # Make the package manifest and launch description available at runtime.
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/detector.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Omar Seraj',
    maintainer_email='omarseraj17@gmail.com',
    description='Color detection node for LIMO',
    license='Apache License 2.0',
    entry_points={
        'console_scripts': [
            'detector = detector:main',
        ],
    },
)