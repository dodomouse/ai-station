# OpenCV

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[opencv/opencv](https://github.com/opencv/opencv)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 92247 |
| 评估时间 / Evaluated at | 2026-12-29T08:44:51Z |

## 中文

计算机视觉与图像处理流水线可用 C++/Python（`cv2`）接口处理图像与视频，例如调用 `cv2.calibrateCamera` 估计相机内参矩阵和畸变系数，再用 `cv2.undistort` 校正送入视觉模型的图像。

### 主要功能

仓库示例支持棋盘格和 ChArUco 标定板，可输出重投影均方根误差和校正后的图片。

### 环境要求

需要 Python、NumPy、包含 `cv2.aruco` 的 OpenCV 绑定，以及仓库中的示例代码和图片。

### 使用限制

棋盘格尺寸按内角点数填写。换用不同相机时，应以该相机在工作分辨率下拍摄的多角度照片重新标定。

### 开始使用

进入 `samples/python`，执行 `python calibrate.py` 处理自带的棋盘格照片。在终端查看矩阵和误差，在 `output` 目录检查校正图。

### 收录与来源

[2026-12-29 · Commit f7b7576](https://github.com/opencv/opencv/commit/f7b7576188f56055e9f9fcf06c5a0b26eb8456ec) · 修复示例程序中的 Pylint 警告。 [GitHub API](https://api.github.com/repos/opencv/opencv) 在 2026-12-29T08:40:54Z 记录了 92247 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/opencv/opencv/blob/f7b7576188f56055e9f9fcf06c5a0b26eb8456ec/README.md) · [Camera calibration example](https://github.com/opencv/opencv/blob/f7b7576188f56055e9f9fcf06c5a0b26eb8456ec/samples/python/calibrate.py)

## English

Computer-vision pipelines can process images and video with OpenCV's C++ and Python (`cv2`) APIs, such as estimating camera intrinsics and distortion coefficients via `cv2.calibrateCamera` and rectifying frames with `cv2.undistort` before model inference.

### Features

The sample supports chessboard and ChArUco targets and reports RMS reprojection error alongside corrected images.

### Requirements

Use Python, NumPy and OpenCV bindings with `cv2.aruco`, plus the repository’s sample code and images.

### Limitations

Specify the chessboard size in inner corners. For a different camera, recalibrate with images taken from multiple angles at its operating resolution.

### Getting started

From `samples/python`, run `python calibrate.py` on the bundled chessboard images. Check the matrix and error in the terminal and inspect corrected images under `output`.

### Review and sources

[2026-12-29 · Commit f7b7576](https://github.com/opencv/opencv/commit/f7b7576188f56055e9f9fcf06c5a0b26eb8456ec) · Fixed a Pylint warning in the samples. The [GitHub API](https://api.github.com/repos/opencv/opencv) snapshot at 2026-12-29T08:40:54Z recorded 92247 stars, meeting the 1,000-star threshold. This review covered upstream materials without installing or running the project.

[README](https://github.com/opencv/opencv/blob/f7b7576188f56055e9f9fcf06c5a0b26eb8456ec/README.md) · [Camera calibration example](https://github.com/opencv/opencv/blob/f7b7576188f56055e9f9fcf06c5a0b26eb8456ec/samples/python/calibrate.py)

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
    "id": "opencv",
    "name": "OpenCV",
    "repository": "opencv/opencv",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MTA4MDUx",
    "category": "data",
    "summary": {
      "zh-CN": "通用 C++ 与 Python（cv2）计算机视觉基础库，支持图像与视频帧处理、棋盘格/ChArUco 相机内参标定、镜头畸变校正及视觉模型前处理。",
      "en": "General-purpose C++ and Python (cv2) computer-vision library for image/video processing, camera calibration, lens undistortion, marker detection, and DNN preprocessing."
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
        "zh-CN": "机器人视觉程序可用 `cv2.calibrateCamera` 估计相机矩阵和畸变系数，再用 `cv2.undistort` 校正送入视觉模型的图像。",
        "en": "Robot vision pipelines can estimate the camera matrix and distortion coefficients with `cv2.calibrateCamera`, then correct frames with `cv2.undistort` before model inference."
      },
      "source_url": "https://github.com/opencv/opencv/blob/f7b7576188f56055e9f9fcf06c5a0b26eb8456ec/samples/python/calibrate.py"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/opencv/opencv/commit/f7b7576188f56055e9f9fcf06c5a0b26eb8456ec",
        "occurred_at": "2026-12-29T07:47:11Z",
        "reviewed_at": "2026-12-29T08:44:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "修复示例程序中的 Pylint 警告。",
          "en": "Fixed a Pylint warning in the samples."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/opencv/opencv/blob/f7b7576188f56055e9f9fcf06c5a0b26eb8456ec/README.md"
      },
      {
        "title": "Camera calibration example",
        "url": "https://github.com/opencv/opencv/blob/f7b7576188f56055e9f9fcf06c5a0b26eb8456ec/samples/python/calibrate.py"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "c-cpp-sdk",
        "python-sdk"
      ],
      "capabilities": [
        "image-and-video-frame-processing",
        "camera-intrinsics-calibration",
        "lens-distortion-rectification",
        "fiducial-charuco-detection",
        "vision-preprocessing-pipelines"
      ],
      "inputs": [
        "image",
        "video"
      ],
      "outputs": [
        "image",
        "video",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "android",
        "ios",
        "cuda-gpu"
      ],
      "callable_entrypoint": "cv2.calibrateCamera",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "opencv/opencv",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MTA4MDUx",
    "stargazers_count": 92247,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T08:40:54Z",
    "source_url": "https://api.github.com/repos/opencv/opencv"
  }
}
```

</details>
