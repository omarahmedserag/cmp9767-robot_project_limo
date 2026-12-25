"""Packaging configuration for the perception ROS 2 package."""

from setuptools import setup

package_name = 'perception'

setup(
    name=package_name,
    version='0.0.0',
    py_modules=['detector'],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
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