# tgfx

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/tgfx](https://github.com/Tencent/tgfx)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1635 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

在移动端用 GPU 绘制矢量图形和图像，借助平台示例对比渲染后端。

### 环境要求

示例环境为 Android NDK, Gradle, Vulkan。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/tgfx/blob/c7c50abde81841774867ad1464a1a29c38208ede/README.md)。

### 使用限制

Android 示例默认使用 OpenGL ES，切换 Vulkan 需要 Android 7.0 或更高版本。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/tgfx/blob/c7c50abde81841774867ad1464a1a29c38208ede/README.md#L149)，按示例准备输入和参数。入口为 `./gradlew assembleDebug -PcmakeArgs="-DTGFX_USE_VULKAN=ON"`。
2. 在设备上打开 Hello2D 示例，切换绘制用例并检查图形边缘与透明度。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/tgfx)于 2026-12-30T14:29:14Z 记录 1635 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/Tencent/tgfx/commit/c7c50abde81841774867ad1464a1a29c38208ede)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Draw vector graphics and images on mobile GPUs and compare rendering backends in platform demos.

### Requirements

The example uses Android NDK, Gradle, Vulkan. See the [project guide at the reviewed revision](https://github.com/Tencent/tgfx/blob/c7c50abde81841774867ad1464a1a29c38208ede/README.md) for setup details.

### Limitations

The Android demo defaults to OpenGL ES. Vulkan requires Android 7.0 or later.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/tgfx/blob/c7c50abde81841774867ad1464a1a29c38208ede/README.md#L149) to prepare the inputs and arguments for `./gradlew assembleDebug -PcmakeArgs="-DTGFX_USE_VULKAN=ON"`.
2. Run the Hello2D demo on a device and switch examples to inspect edges and opacity.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/tgfx) snapshot at 2026-12-30T14:29:14Z recorded 1635 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/Tencent/tgfx/commit/c7c50abde81841774867ad1464a1a29c38208ede) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "tgfx",
    "name": "tgfx",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/tgfx",
    "repo_node_id": "R_kgDOKiQSLQ",
    "category": "media",
    "summary": {
      "zh-CN": "在移动端用 GPU 绘制矢量图形和图像，借助平台示例对比渲染后端。",
      "en": "Draw vector graphics and images on mobile GPUs and compare rendering backends in platform demos."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在移动端用 GPU 绘制矢量图形和图像，借助平台示例对比渲染后端。",
        "en": "Draw vector graphics and images on mobile GPUs and compare rendering backends in platform demos."
      },
      "source_url": "https://github.com/Tencent/tgfx/blob/c7c50abde81841774867ad1464a1a29c38208ede/README.md#L149"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/tgfx/commit/c7c50abde81841774867ad1464a1a29c38208ede",
        "occurred_at": "2026-12-29T15:06:03Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/Tencent/tgfx/blob/c7c50abde81841774867ad1464a1a29c38208ede/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/tgfx/blob/c7c50abde81841774867ad1464a1a29c38208ede/README.md#L149"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/tgfx"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "gpu-drawing",
        "vector-rendering"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "android",
        "ios"
      ],
      "callable_entrypoint": "./gradlew assembleDebug -PcmakeArgs=\"-DTGFX_USE_VULKAN=ON\"",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/tgfx",
    "stargazers_count": 1635,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/tgfx",
    "repo_node_id": "R_kgDOKiQSLQ",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
