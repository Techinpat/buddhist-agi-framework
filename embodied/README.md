# Embodied Buddhist Agent (ROS 2)

This module extends the BCA with physical embodiment via ROS 2 — adding genuine **kāya-āyatana** (body sense base) and **rūpa-khandha** (form aggregate) channels beyond the symbolic text agent.

## Architecture

```
┌─────────────────────────────────────────────────┐
│  ROS 2 Topics                                    │
│  /camera/image_raw   → จักขุ (vision)            │
│  /audio/raw          → โสต (hearing)             │
│  /imu/data           → กาย (proprioception)      │
│  /sensors/touch      → กาย (haptic)              │
└──────────────┬──────────────────────────────────┘
               ↓
   embodied_perception_node.py  (multimodal encoder)
               ↓
        BuddhistAgent (BCA core)
               ↓
   embodied_action_node.py  (publishes /cmd_vel, /speech)
```

## Setup (Ubuntu 22.04 + ROS 2 Humble)

```bash
sudo apt install ros-humble-desktop python3-colcon-common-extensions
pip install -e "../[embodied]"
source /opt/ros/humble/setup.bash
```

## Run

```bash
# Terminal 1: simulator (e.g., Gazebo)
ros2 launch buddhist_sim demo.launch.py

# Terminal 2: BCA brain
python embodied/perception_node.py

# Terminal 3: action publisher
python embodied/action_node.py
```

## Safety Note

Embodied agents have higher harm potential than text agents. The `sati` threshold is automatically tightened (default τ = 0.4 instead of 0.6) when the perception node detects nearby humans via the `/people` topic.
