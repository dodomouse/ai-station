# FreeMoCap

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[freemocap/freemocap](https://github.com/freemocap/freemocap)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 11218 |
| 评估时间 / Evaluated at | 2026-12-29T07:23:28Z |

## 中文

用 `freemocap` 启动图形界面，跟踪视频中的人体关键点。动画工作流可调用 `export_to_blender()` 将处理好的录制数据写入 `.blend` 文件。

### 主要功能

支持相机标定、多视角三角测量和骨架重建，可逐帧检查动作轨迹。

### 环境要求

建议使用 Python 3.11。macOS 或无兼容显卡的电脑选 CPU 版，配有受支持 NVIDIA 显卡的 Windows 或 Linux 电脑可选 CUDA 版。导出时需安装 Blender。

### 使用限制

直接安装基础包会缺少跟踪器。当前 Blender 导出器只接受 MediaPipe 结果，其他检测器的录制数据需用 MediaPipe 重新处理。

### 开始使用

运行 `pip install 'freemocap[cpu]'` 或 `pip install 'freemocap[cuda]'`，再运行 `freemocap`。标定相机后录制一段短动作，用 MediaPipe 处理并导出到 Blender。

### 收录与来源

[2026-11-11 · Commit 18901a2](https://github.com/freemocap/freemocap/commit/18901a2f4a1007aee25184de8ba37e7c535356b3) · 版本号更新至 v2.0.0-alpha.26。 [GitHub API](https://api.github.com/repos/freemocap/freemocap) 在 2026-12-29T07:19:41Z 记录了 11218 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/freemocap/freemocap/blob/18901a2f4a1007aee25184de8ba37e7c535356b3/README.md) · [Python and tracker dependencies](https://github.com/freemocap/freemocap/blob/18901a2f4a1007aee25184de8ba37e7c535356b3/pyproject.toml) · [Blender export](https://github.com/freemocap/freemocap/blob/18901a2f4a1007aee25184de8ba37e7c535356b3/freemocap/core/blender/export_to_blender.py)

## English

Launch the interface with `freemocap` to track body landmarks in video. Animation pipelines can call `export_to_blender()` to turn a processed recording into a `.blend` file.

### Features

Calibrate cameras, triangulate landmarks across views and reconstruct a skeleton to inspect motion frame by frame.

### Requirements

Use Python 3.11. Choose CPU tracking on macOS or machines without a supported GPU. Windows and Linux systems with a compatible NVIDIA GPU can use CUDA. Export requires Blender.

### Limitations

The base package omits the tracker. The Blender exporter currently accepts only MediaPipe results. Reprocess recordings made with other detectors using MediaPipe before export.

### Getting started

Run `pip install 'freemocap[cpu]'` or `pip install 'freemocap[cuda]'`, then launch `freemocap`. Calibrate the cameras, record a short movement, process it with MediaPipe and export to Blender.

### Review and sources

[2026-11-11 · Commit 18901a2](https://github.com/freemocap/freemocap/commit/18901a2f4a1007aee25184de8ba37e7c535356b3) · Bumped the version to v2.0.0-alpha.26. The [GitHub API](https://api.github.com/repos/freemocap/freemocap) snapshot at 2026-12-29T07:19:41Z recorded 11218 stars, meeting the 1,000-star threshold. This review covered upstream documentation and code without installing or running the project.

[README](https://github.com/freemocap/freemocap/blob/18901a2f4a1007aee25184de8ba37e7c535356b3/README.md) · [Python and tracker dependencies](https://github.com/freemocap/freemocap/blob/18901a2f4a1007aee25184de8ba37e7c535356b3/pyproject.toml) · [Blender export](https://github.com/freemocap/freemocap/blob/18901a2f4a1007aee25184de8ba37e7c535356b3/freemocap/core/blender/export_to_blender.py)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-29T07:23:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "freemocap",
    "name": "FreeMoCap",
    "repository": "freemocap/freemocap",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNTczNjI4MDM=",
    "category": "media",
    "summary": {
      "zh-CN": "无标记三维动作捕捉界面与 Python 工具（freemocap），支持多机位标定、MediaPipe 关键点三角测量、骨架重建与 Blender 导出。",
      "en": "Markerless 3D motion-capture GUI and Python toolkit (freemocap, export_to_blender()) for multi-camera calibration, MediaPipe triangulation, and Blender .blend export."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-29T07:23:28Z",
        "en": "2026-12-29T07:23:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 `freemocap` 启动图形界面，跟踪视频中的人体关键点。动画工作流可调用 `export_to_blender()` 将处理好的录制数据写入 `.blend` 文件。",
        "en": "Launch the interface with `freemocap` to track body landmarks in video. Animation pipelines can call `export_to_blender()` to turn a processed recording into a `.blend` file."
      },
      "source_url": "https://github.com/freemocap/freemocap/blob/18901a2f4a1007aee25184de8ba37e7c535356b3/pyproject.toml"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/freemocap/freemocap/commit/18901a2f4a1007aee25184de8ba37e7c535356b3",
        "occurred_at": "2026-11-11T17:44:06Z",
        "reviewed_at": "2026-12-29T07:23:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "版本号更新至 v2.0.0-alpha.26。",
          "en": "Bumped the version to v2.0.0-alpha.26."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/freemocap/freemocap/blob/18901a2f4a1007aee25184de8ba37e7c535356b3/README.md"
      },
      {
        "title": "Python and tracker dependencies",
        "url": "https://github.com/freemocap/freemocap/blob/18901a2f4a1007aee25184de8ba37e7c535356b3/pyproject.toml"
      },
      {
        "title": "Blender export",
        "url": "https://github.com/freemocap/freemocap/blob/18901a2f4a1007aee25184de8ba37e7c535356b3/freemocap/core/blender/export_to_blender.py"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "desktop-app",
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "markerless-3d-motion-capture",
        "multi-camera-calibration",
        "mediapipe-landmark-triangulation",
        "skeleton-trajectory-reconstruction",
        "blender-scene-export"
      ],
      "inputs": [
        "video"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "windows",
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "freemocap",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "freemocap/freemocap",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNTczNjI4MDM=",
    "stargazers_count": 11218,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T07:19:41Z",
    "source_url": "https://api.github.com/repos/freemocap/freemocap"
  }
}
```

</details>
