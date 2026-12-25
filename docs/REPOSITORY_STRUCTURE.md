# Repository structure

```text
.
├── .devcontainer/
│   ├── devcontainer.json
│   └── post-create.sh
├── .github/
│   └── workflows/
│       └── dev-container.yml
├── src/
│   ├── building.world/
│   │   ├── model.config
│   │   └── model.sdf
│   ├── config/
│   │   └── mapper_params_online_async.yaml
│   ├── perception/
│   │   ├── launch/
│   │   │   └── detector.launch.py
│   │   ├── resource/
│   │   │   └── perception
│   │   ├── detector.py
│   │   ├── package.xml
│   │   └── setup.py
│   ├── .keep
│   ├── building1.world
│   ├── maze.world
│   ├── rally.world
│   ├── rally1.world
│   └── rally_obstacle.world
├── docs/
│   └── REPOSITORY_STRUCTURE.md
├── .dockerignore
├── .gitignore
├── LICENSE
├── README.md
├── my_map.pgm
├── my_map.yaml
├── my_map_obstacle.pgm
├── my_map_obstacle.yaml
└── run_launch.sh
```

## Root directory

| Path | Description |
| --- | --- |
| `.devcontainer/` | Configure the ROS 2 development container and dependencies. |
| `.github/workflows/` | Define automated GitHub Actions workflows. |
| `src/` | Contain the ROS 2 perception package, SLAM mapping configuration and Gazebo simulation assets. |
| `docs/` | Document repository structure and file responsibilities. |
| `.dockerignore` | Exclude unnecessary files from the Docker build context. |
| `.gitignore` | Exclude generated files and local development artefacts from version control. |
| `LICENSE` | Define the Apache 2.0 software licensing terms. |
| `README.md` | Document project architecture, installation, configuration and execution. |
| `my_map.pgm` | Store the occupancy grid image of the mapped environment. |
| `my_map.yaml` | Define occupancy map resolution, origin and occupancy thresholds. |
| `my_map_obstacle.pgm` | Store the occupancy grid image of the obstacle environment. |
| `my_map_obstacle.yaml` | Define occupancy map parameters for the obstacle environment. |
| `run_launch.sh` | Automate the execution of the ROS 2 launch configuration. |

## Development container

| Path | Description |
| --- | --- |
| `.devcontainer/devcontainer.json` | Define the L-CAS Humble CUDA and OpenGL development image, forwarded desktop port, ROS user, VS Code extensions and optional GPU requirements. |
| `.devcontainer/post-create.sh` | Source ROS 2 and L-CAS overlays, build the workspace with symlink installation, configure shell aliases and set the XFCE desktop wallpaper. |

## GitHub Actions

| Path | Description |
| --- | --- |
| `.github/workflows/dev-container.yml` | Run a pull-request and push workflow that builds the VS Code dev-container configuration without publishing an image. |

## Source workspace

| Path | Description |
| --- | --- |
| `src/.keep` | Preserve the otherwise empty workspace source directory in Git. |
| `src/building.world/` | Store the reusable Gazebo model and registry metadata for the static building environment. |
| `src/building.world/model.config` | Register `building.world` as a Gazebo model and identify `model.sdf` as its SDF version 1.7 description. |
| `src/building.world/model.sdf` | Define a static Gazebo building from grey collision and visual wall boxes plus a door, with fixed transforms and 2.0 to 2.5 metre wall heights. |
| `src/building1.world` | Instantiate the reusable building model in a Gazebo world with a 100 metre ground plane, directional lighting, ODE physics and a saved GUI camera view. |
| `src/config/` | Store ROS 2 configuration parameters used by the repository's mapping setup. |
| `src/config/mapper_params_online_async.yaml` | Configure SLAM Toolbox asynchronous online mapping, Ceres scan matching, 5 centimetre occupancy resolution, loop closure and 8 metre LiDAR range processing. |
| `src/maze.world` | Provide a compact Gazebo indoor maze with static grey walls, a door, a ground plane and the standard 1 millisecond ODE simulation step. |
| `src/rally.world` | Provide a large Gazebo rally-course environment formed by extensive static wall geometry and a grey ground plane. |
| `src/rally1.world` | Provide an alternate dense rally-course layout for mapping and localization experiments with numerous static wall segments. |
| `src/rally_obstacle.world` | Provide the default obstacle environment with a rally-course wall layout, an embedded LIMO Gazebo model, dynamic primitive obstacles and Gazebo ROS sensor and differential-drive plugins. |
| `src/perception/` | Contain the ROS 2 ament-Python package that detects red regions in LIMO camera images. |
| `src/perception/detector.py` | Implement a red-object perception node that converts BGR camera frames, thresholds red pixels, filters contours by area and publishes bounding polygons. |
| `src/perception/launch/` | Store ROS 2 launch descriptions for the perception package. |
| `src/perception/launch/detector.launch.py` | Launch the `perception` package's `detector` executable as the `detector_basic` ROS 2 node with screen output. |
| `src/perception/package.xml` | Declare the `perception` package metadata, Apache 2.0 licence and ament-Python dependencies on rclpy, sensor messages, geometry messages, cv_bridge and OpenCV. |
| `src/perception/resource/` | Store ament package-index resource markers for the perception package. |
| `src/perception/resource/perception` | Mark the installed `perception` package for discovery by the ament resource index. |
| `src/perception/setup.py` | Configure ament-Python installation of the detector module, package manifest, launch description and `detector = detector:main` console entry point. |

## Documentation

| Path | Description |
| --- | --- |
| `docs/REPOSITORY_STRUCTURE.md` | Describe the complete repository directory tree and the purpose of every relevant file and directory. |
