# dawn

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/dawn](https://github.com/google/dawn)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1265 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在原生应用调用 WebGPU 接口，跨图形后端执行渲染任务。

### 主要功能

- 可从[上游文档](https://github.com/google/dawn/blob/522bc7abdf0aeebc6a9fc66a70a90291d515f0a5/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 图像

### 环境要求

示例使用 C/C++ + WebGPU。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`webgpu.h`](https://github.com/google/dawn/blob/522bc7abdf0aeebc6a9fc66a70a90291d515f0a5/README.md#L15) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/dawn) 在 2026-12-30T14:30:46Z 记录了 1265 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T12:16:35Z · commit](https://github.com/google/dawn/commit/522bc7abdf0aeebc6a9fc66a70a90291d515f0a5)。

本次为文档复核，未安装或运行上游项目。

## English

Use native WebGPU interfaces and render across graphics backends.

### Features

- [Upstream reference](https://github.com/google/dawn/blob/522bc7abdf0aeebc6a9fc66a70a90291d515f0a5/README.md) · C/C++ SDK
- **Inputs and outputs**　code → images

### Requirements

The example uses C/C++ + WebGPU.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`webgpu.h`](https://github.com/google/dawn/blob/522bc7abdf0aeebc6a9fc66a70a90291d515f0a5/README.md#L15) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/dawn) recorded 1265 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T12:16:35Z](https://github.com/google/dawn/commit/522bc7abdf0aeebc6a9fc66a70a90291d515f0a5).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "dawn",
    "name": "dawn",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/dawn",
    "repo_node_id": "R_kgDOKcBZBg",
    "category": "media",
    "summary": {
      "zh-CN": "在原生应用调用 WebGPU 接口，跨图形后端执行渲染任务。",
      "en": "Use native WebGPU interfaces and render across graphics backends."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在原生应用调用 WebGPU 接口，跨图形后端执行渲染任务。上游示例或接入说明见 webgpu.h。",
        "en": "Use native WebGPU interfaces and render across graphics backends. See webgpu.h in the upstream reference."
      },
      "source_url": "https://github.com/google/dawn/blob/522bc7abdf0aeebc6a9fc66a70a90291d515f0a5/README.md#L15"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/dawn/commit/522bc7abdf0aeebc6a9fc66a70a90291d515f0a5",
        "occurred_at": "2026-12-30T12:16:35Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 commit 的时间在复核日前三个日历月内。",
          "en": "This commit falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/google/dawn/blob/522bc7abdf0aeebc6a9fc66a70a90291d515f0a5/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/dawn/blob/522bc7abdf0aeebc6a9fc66a70a90291d515f0a5/README.md#L15"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/dawn"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "use-native-webgpu-interfaces-render-across-graphics-backends",
        "graphics-processing"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/dawn",
    "repo_node_id": "R_kgDOKcBZBg",
    "stargazers_count": 1265,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/dawn"
  }
}
```

</details>
