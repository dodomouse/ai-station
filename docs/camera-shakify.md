# Camera Shakify

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[EatTheFuture/camera_shakify](https://github.com/EatTheFuture/camera_shakify)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1370 |
| 评估时间 / Evaluated at | 2026-12-29T07:23:28Z |

## 中文

智能体可在 Blender 中调用 `bpy.ops.object.camera_shake_add()`，为当前相机添加抖动，生成同一镜头的不同运镜版本。

### 主要功能

支持叠加多组抖动，分别调整强度、速度和时间偏移，也可手动控制时序。

### 环境要求

插件 0.5.0 及以上需要 Blender 4.4 或更高版本。Blender 4.2 或 4.3 可使用插件 0.3.x 或 0.4.x。

### 使用限制

添加抖动时，活动对象必须是相机。复制相机后可能共用辅助对象，PR #53 建议在烘焙动画前运行 Fix All Camera Shakes。

### 开始使用

启用插件并选中相机。在相机数据属性的 Camera Shakify 面板点击加号，选择抖动类型，播放时间线并调节 Influence。

### 收录与来源

[2026-12-27 · PR #53](https://github.com/EatTheFuture/camera_shakify/pull/53) · PR #53 提议补充复制相机后烘焙动画的操作说明。 [GitHub API](https://api.github.com/repos/EatTheFuture/camera_shakify) 在 2026-12-29T07:19:35Z 记录了 1370 Star，达到 1,000 Star 门槛。仅核对上游资料，未安装或运行项目。

[README](https://github.com/EatTheFuture/camera_shakify/blob/a59d9f91dd899dd5e8539dec1e7d5d2c69516920/README.md) · [Camera panel and operators](https://github.com/EatTheFuture/camera_shakify/blob/a59d9f91dd899dd5e8539dec1e7d5d2c69516920/__init__.py)

## English

An agent can call `bpy.ops.object.camera_shake_add()` in Blender to add shake to the active camera and produce variations of a shot.

### Features

Layer multiple shakes and adjust each one’s influence, speed and offset, or control timing manually.

### Requirements

Version 0.5.0 onward requires Blender 4.4 or later. For Blender 4.2 or 4.3, use add-on versions 0.3.x or 0.4.x.

### Limitations

The active object must be a camera. Duplicated cameras may share helper objects. PR #53 suggests running Fix All Camera Shakes before baking animation.

### Getting started

Enable the add-on and select a camera. Click the plus button in the Camera Shakify panel under camera data properties, choose a shake type and adjust Influence during playback.

### Review and sources

[2026-12-27 · PR #53](https://github.com/EatTheFuture/camera_shakify/pull/53) · PR #53 proposed instructions for baking animation after duplicating a camera. The [GitHub API](https://api.github.com/repos/EatTheFuture/camera_shakify) snapshot at 2026-12-29T07:19:35Z recorded 1370 stars, meeting the 1,000-star threshold. This review covered upstream documentation and code without installing or running the project.

[README](https://github.com/EatTheFuture/camera_shakify/blob/a59d9f91dd899dd5e8539dec1e7d5d2c69516920/README.md) · [Camera panel and operators](https://github.com/EatTheFuture/camera_shakify/blob/a59d9f91dd899dd5e8539dec1e7d5d2c69516920/__init__.py)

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
    "id": "camera-shakify",
    "name": "Camera Shakify",
    "repository": "EatTheFuture/camera_shakify",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODAzNjIzNTQ=",
    "category": "media",
    "summary": {
      "zh-CN": "Blender 相机抖动插件与 bpy 接口（camera_shake_add），支持在三维镜头上叠加多组可调强度、速度与时间偏移的手持运镜抖动。",
      "en": "Blender add-on and `bpy` Python operator (`bpy.ops.object.camera_shake_add()`) for layering empirically captured handheld camera-shake animations onto 3D shots."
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
        "zh-CN": "智能体可在 Blender 中调用 `bpy.ops.object.camera_shake_add()`，为当前相机添加抖动，生成同一镜头的不同运镜版本。",
        "en": "An agent can call `bpy.ops.object.camera_shake_add()` in Blender to add shake to the active camera and produce variations of a shot."
      },
      "source_url": "https://github.com/EatTheFuture/camera_shakify/blob/a59d9f91dd899dd5e8539dec1e7d5d2c69516920/__init__.py"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/EatTheFuture/camera_shakify/pull/53",
        "occurred_at": "2026-12-27T19:36:32Z",
        "reviewed_at": "2026-12-29T07:23:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #53 提议补充复制相机后烘焙动画的操作说明。",
          "en": "PR #53 proposed instructions for baking animation after duplicating a camera."
        }
      }
    ],
    "sources": [
      {
        "title": "README",
        "url": "https://github.com/EatTheFuture/camera_shakify/blob/a59d9f91dd899dd5e8539dec1e7d5d2c69516920/README.md"
      },
      {
        "title": "Camera panel and operators",
        "url": "https://github.com/EatTheFuture/camera_shakify/blob/a59d9f91dd899dd5e8539dec1e7d5d2c69516920/__init__.py"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "blender-addon",
        "python-sdk"
      ],
      "capabilities": [
        "handheld-camera-shake-simulation",
        "multi-layer-shake-influence-blending",
        "bpy-automated-shot-variation"
      ],
      "inputs": [
        "3d-mesh-scene",
        "source-code"
      ],
      "outputs": [
        "3d-mesh-scene",
        "video"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows",
        "cross-platform"
      ],
      "callable_entrypoint": "bpy.ops.object.camera_shake_add()",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "EatTheFuture/camera_shakify",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODAzNjIzNTQ=",
    "stargazers_count": 1370,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-29T07:19:35Z",
    "source_url": "https://api.github.com/repos/EatTheFuture/camera_shakify"
  }
}
```

</details>
