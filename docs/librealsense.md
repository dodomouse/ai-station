# librealsense

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[realsenseai/librealsense](https://github.com/realsenseai/librealsense)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 9152 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

librealsense 是面向 RealSense 深度相机的跨平台 SDK（含 C++ 核心库与 `pyrealsense2` Python 绑定）；程序可用 `pyrealsense2.pipeline` 采集彩色与深度流、读取相机内外参并测量像素距离，服务于三维视觉、空间重建与机器人感知。

### 主要功能

可设置分辨率、帧率和像素格式。相机内外参可用于关联彩色图像与深度数据。

### 环境要求

实时示例需要兼容的 RealSense 深度相机和 Python 绑定。Jetson 上需匹配 JetPack 与 Python 版本。

### 使用限制

示例要求相机支持 640×480、30 帧每秒的 Z16 深度流。读数为零的像素应排除。

### 开始使用

连接相机，运行 `pip install pyrealsense2`。在仓库根目录执行 `python wrappers/python/examples/python-tutorial-1-depth.py`，终端会用字符显示一米内的物体轮廓。

### 收录与来源

[2026-11-15 · Commit 50d06ec](https://github.com/realsenseai/librealsense/commit/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160) · 将 2.59.2 版合入主分支。 [GitHub API](https://api.github.com/repos/realsenseai/librealsense) 在 2026-12-29T08:40:53Z 记录了 9152 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/realsenseai/librealsense/blob/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160/readme.md) · [Python bindings](https://github.com/realsenseai/librealsense/blob/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160/wrappers/python/readme.md) · [Depth tutorial](https://github.com/realsenseai/librealsense/blob/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160/wrappers/python/examples/python-tutorial-1-depth.py)

## English

librealsense is the cross-platform SDK for RealSense depth cameras with C++ APIs and `pyrealsense2` Python bindings; applications use `pyrealsense2.pipeline` to stream color and Z16 depth frames, query calibration parameters, and measure 3D distances for computer vision and robotics.

### Features

Configure resolution, frame rate and pixel format. Camera intrinsics and extrinsics help relate color images to depth measurements.

### Requirements

The live example needs a supported RealSense depth camera and Python bindings. On Jetson, match the Python version to JetPack.

### Limitations

The example requests a 640×480 Z16 depth stream at 30 fps. Exclude pixels with zero depth readings.

### Getting started

Connect the camera and run `pip install pyrealsense2`. From the repository root, run `python wrappers/python/examples/python-tutorial-1-depth.py` to see a text rendering of objects within one meter.

### Review and sources

[2026-11-15 · Commit 50d06ec](https://github.com/realsenseai/librealsense/commit/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160) · Merged release 2.59.2 into the main development line. The [GitHub API](https://api.github.com/repos/realsenseai/librealsense) snapshot at 2026-12-29T08:40:53Z recorded 9152 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/realsenseai/librealsense/blob/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160/readme.md) · [Python bindings](https://github.com/realsenseai/librealsense/blob/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160/wrappers/python/readme.md) · [Depth tutorial](https://github.com/realsenseai/librealsense/blob/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160/wrappers/python/examples/python-tutorial-1-depth.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-29T08:44:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "librealsense",
    "name": "librealsense",
    "repository": "realsenseai/librealsense",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NjM3NDE5OQ==",
    "category": "data",
    "summary": {
      "zh-CN": "面向 RealSense 深度相机的跨平台 C++/Python SDK（pyrealsense2），支持彩色与深度流采集、相机标定读取及三维视觉感知。",
      "en": "Cross-platform RealSense SDK with C++ APIs and pyrealsense2 Python bindings for streaming RGB-D color and Z16 depth frames, querying calibration, and 3D vision/robotics."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-29T08:44:51Z",
        "en": "2026-12-29T08:44:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 Python 中用 `pyrealsense2.pipeline` 接收相机帧，读取目标像素的深度，为机器人估计物体距离。",
        "en": "Use `pyrealsense2.pipeline` to receive camera frames and sample pixel depths to estimate object distances."
      },
      "source_url": "https://github.com/realsenseai/librealsense/blob/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160/wrappers/python/readme.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/realsenseai/librealsense/commit/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160",
        "occurred_at": "2026-11-15T13:37:18Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "将 2.59.2 版合入主分支。",
          "en": "Merged release 2.59.2 into the main development line."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/realsenseai/librealsense/blob/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160/readme.md"
      },
      {
        "title": "Python bindings",
        "url": "https://github.com/realsenseai/librealsense/blob/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160/wrappers/python/readme.md"
      },
      {
        "title": "Depth tutorial",
        "url": "https://github.com/realsenseai/librealsense/blob/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160/wrappers/python/examples/python-tutorial-1-depth.py"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "c-cpp-sdk",
        "python-sdk"
      ],
      "capabilities": [
        "rgbd-depth-and-color-streaming",
        "camera-intrinsics-extrinsics-calibration",
        "pixel-depth-distance-measurement",
        "cross-platform-realsense-driver-sdk"
      ],
      "inputs": [
        "sensor-telemetry",
        "image"
      ],
      "outputs": [
        "image",
        "sensor-telemetry"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "windows",
        "macos"
      ],
      "callable_entrypoint": "pyrealsense2.pipeline",
      "constraints": [
        "requires-hardware-device",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "realsenseai/librealsense",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NjM3NDE5OQ==",
    "stargazers_count": 9152,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:40:53Z",
    "source_url": "https://api.github.com/repos/realsenseai/librealsense"
  }
}
```

</details>
