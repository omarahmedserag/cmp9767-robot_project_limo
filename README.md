# CMP9767 LIMO Robot Project

This repository provides a ROS 2 Humble workspace and Gazebo simulation assets for autonomous mapping and perceptual demonstrations with the AgileX LIMO. The primary implemented ROS 2 package is `perception`, which converts a camera image stream into timestamped red-object polygons. The remaining assets support the LIMO simulator, world-based testing, mapping configuration and development in a VS Code dev container.

## System Overview

- `src/perception/` contains the red-region detector, its executable entry point and its ROS 2 launch description.
- `src/config/mapper_params_online_async.yaml` tunes SLAM Toolbox for online mapping, scan matching and loop closure.
- `src/*.world` files are Gazebo Classic SDF worlds used for indoor navigation and mapping experiments.
- `src/building.world/model.sdf` is a reusable static building model embedded by `building1.world`.
- `my_map.yaml` and `my_map_obstacle.yaml` describe the two PGM occupancy-map images; the PGM files are map data rather than source code.
- `run_launch.sh` resolves a requested Gazebo world and launches the external `limo_gazebosim` package.
- `.devcontainer/` defines the L-CAS ROS 2 development environment, while `.github/workflows/` validates its construction.

## Development Environment

Open the repository in VS Code and select **Reopen in Container**. The container definition in `.devcontainer/devcontainer.json` starts the L-CAS Humble image, exposes the virtual desktop on forwarded port `5801`, selects the `ros` user and enables optional GPU access for accelerated Gazebo rendering.

The post-create script sources ROS 2 and the mounted L-CAS overlay, builds workspace packages with symlink installation and adds shell aliases for RViz and a separate tidybot demonstration. The initial build uses `--continue-on-error`, so inspect `colcon` output and resolve package-specific failures rather than assuming the workspace is complete because the script exits successfully.

## Building the Workspace

Inside the dev container:

```bash
cd /workspaces/cmp9767-robot_project_limo
colcon build --symlink-install
source install/setup.bash
```

Symlink installation allows Python source changes in `src/perception/detector.py` to take effect without rebuilding the package for every edit.

## Launching the Simulator

The supplied shell launcher expects the repository at `/workspaces/cmp9767-robot_project_limo`:

```bash
./run_launch.sh
./run_launch.sh src/rally1.world
./run_launch.sh /absolute/path/to/world.world
```

With no argument, it selects `src/rally_obstacle.world`. Relative paths are resolved from the workspace root. The script sources Humble and the workspace overlay, if present, then launches:

```bash
ros2 launch limo_gazebosim limo_gazebo_diff.launch.py world:=<world-path>
```

The availability of `limo_gazebosim` and `limo_description` depends on the container image or workspace overlay; they are external dependencies in this repository.

## Running the Perception Node

After building and sourcing the workspace:

```bash
ros2 launch perception detector.launch.py
```

The node subscribes to `/limo/depth_camera_link/image_raw` as a `sensor_msgs/msg/Image`, converts the frame to an OpenCV BGR image and applies a conservative red-colour threshold. A contour analysis retains regions larger than `100` pixels squared and publishes one `geometry_msgs/msg/PolygonStamped` message per detection on `/object_polygon`. Each output reuses the input image header, preserving its timestamp and camera coordinate frame.

The node opens an annotated camera frame and a red-region mask while `visualisation` remains enabled. GUI availability depends on the desktop or display configuration.

## Mapping Configuration

`src/config/mapper_params_online_async.yaml` defines a SLAM Toolbox profile for odometry frame `odom`, map frame `map`, robot frame `base_footprint`, LaserScan input `/scan`, online mapping and loop closure. The profile uses a `0.05 m` map resolution and an `8 m` maximum LiDAR range. It should be passed to the SLAM Toolbox node used in a particular launch configuration; no launch file in this repository currently loads it automatically.

## Gazebo Assets

- `building1.world` contains a perimeter and internal-wall layout named `building.world`.
- `maze.world` contains a smaller irregular maze layout.
- `rally1.world` and `rally.world` provide separate larger rally-course layouts.
- `rally_obstacle.world` is the default launch target and additionally contains the LIMO model, static-style obstacles and several primitive dynamic models.

The wall and obstacle geometries provide both collision and visual representations. Each world stores a Gazebo `<state>` snapshot for startup state and a GUI orbit-camera view.
