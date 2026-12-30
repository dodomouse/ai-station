# WindowsAppSDK-Samples

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/WindowsAppSDK-Samples](https://github.com/microsoft/WindowsAppSDK-Samples)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 1041 |
| 评估时间 / Evaluated at | 2026-12-30T14:51:41Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

复用 Windows ML 样例执行本地 ONNX 推理，比较硬件加速路径。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/WindowsAppSDK-Samples/blob/a2ad205ac9a4a4e85892e0d3e95d833b4e279a34/README.md)了解技术资料、Python接口、C/C++接口。
- **输入与输出**　模型权重 → 文本

### 环境要求

示例使用 Windows + Windows ML + ONNX。

### 使用限制

GPU 或 NPU 加速需要受支持的设备与驱动，先以 CPU 路径为参照。

### 开始使用

1. 参照 [`Samples/WindowsML`](https://github.com/microsoft/WindowsAppSDK-Samples/blob/a2ad205ac9a4a4e85892e0d3e95d833b4e279a34/README.md#L20) 核对所需文件和配置。
2. 选一份 ONNX 样例，保持输入一致，对照 CPU 与可用加速器的推理结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/WindowsAppSDK-Samples) 在 2026-12-30T14:30:54Z 记录了 1041 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T00:03:29Z · commit](https://github.com/microsoft/WindowsAppSDK-Samples/commit/a2ad205ac9a4a4e85892e0d3e95d833b4e279a34)。

本次为文档复核，未安装或运行上游项目。

## English

Run local ONNX inference with Windows ML samples and compare hardware acceleration paths.

### Features

- [Upstream reference](https://github.com/microsoft/WindowsAppSDK-Samples/blob/a2ad205ac9a4a4e85892e0d3e95d833b4e279a34/README.md) · documentation, Python SDK, C/C++ SDK
- **Inputs and outputs**　weights → text

### Requirements

The example uses Windows + Windows ML + ONNX.

### Limitations

GPU and NPU acceleration require compatible hardware and drivers. Start with a CPU baseline.

### Getting started

1. Open the upstream instructions at [`Samples/WindowsML`](https://github.com/microsoft/WindowsAppSDK-Samples/blob/a2ad205ac9a4a4e85892e0d3e95d833b4e279a34/README.md#L20) and check the settings for that revision.
2. Select an ONNX sample and compare CPU and accelerator results with identical inputs.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/WindowsAppSDK-Samples) recorded 1041 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T00:03:29Z](https://github.com/microsoft/WindowsAppSDK-Samples/commit/a2ad205ac9a4a4e85892e0d3e95d833b4e279a34).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:51:41Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "windowsappsdk-samples",
    "name": "WindowsAppSDK-Samples",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/WindowsAppSDK-Samples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTc4ODMxMjI=",
    "category": "knowledge",
    "summary": {
      "zh-CN": "复用 Windows ML 样例执行本地 ONNX 推理，比较硬件加速路径。",
      "en": "Run local ONNX inference with Windows ML samples and compare hardware acceleration paths."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:51:41Z",
        "en": "2026-12-30T14:51:41Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "复用 Windows ML 样例执行本地 ONNX 推理，比较硬件加速路径。上游示例或接入说明见 Samples/WindowsML。",
        "en": "Run local ONNX inference with Windows ML samples and compare hardware acceleration paths. See Samples/WindowsML in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/WindowsAppSDK-Samples/blob/a2ad205ac9a4a4e85892e0d3e95d833b4e279a34/README.md#L20"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/WindowsAppSDK-Samples/commit/a2ad205ac9a4a4e85892e0d3e95d833b4e279a34",
        "occurred_at": "2026-12-23T00:03:29Z",
        "reviewed_at": "2026-12-30T14:51:41Z",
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
        "url": "https://github.com/microsoft/WindowsAppSDK-Samples/blob/a2ad205ac9a4a4e85892e0d3e95d833b4e279a34/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/WindowsAppSDK-Samples/blob/a2ad205ac9a4a4e85892e0d3e95d833b4e279a34/README.md#L20"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/WindowsAppSDK-Samples"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "documentation-book",
        "python-sdk",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "run-local-onnx-inference-windows-ml-samples-compare-hardware-acceleration-p",
        "guided-programming-exercises"
      ],
      "inputs": [
        "model-weights"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "windows"
      ],
      "constraints": [
        "windows-only"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/WindowsAppSDK-Samples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTc4ODMxMjI=",
    "stargazers_count": 1041,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/WindowsAppSDK-Samples"
  }
}
```

</details>
