# Mage

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/Mage](https://github.com/microsoft/Mage)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1827 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

通过轻量多模态模型理解图片与视频，生成流式内容描述。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/Mage/blob/ebe8581c2b28581ee204e94685b23dc5f65b3437/README.md)了解Python接口。
- **输入与输出**　图像 / 视频 → 文本

### 环境要求

示例使用 Python + Mage-VL。

### 使用限制

输入尺寸和预处理要匹配所选模型。更换权重后应重新核对输出。

### 开始使用

1. 参照 [`mage_vl/README.md`](https://github.com/microsoft/Mage/blob/ebe8581c2b28581ee204e94685b23dc5f65b3437/README.md#L47) 核对所需文件和配置。
2. 准备一个已知内容的样本，按示例预处理并检查预测。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/Mage) 在 2026-12-30T14:30:51Z 记录了 1827 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-02T14:58:08Z · commit](https://github.com/microsoft/Mage/commit/ebe8581c2b28581ee204e94685b23dc5f65b3437)。

本次为文档复核，未安装或运行上游项目。

## English

Interpret images and videos with a compact multimodal model and stream descriptions.

### Features

- [Upstream reference](https://github.com/microsoft/Mage/blob/ebe8581c2b28581ee204e94685b23dc5f65b3437/README.md) · Python SDK
- **Inputs and outputs**　images / video → text

### Requirements

The example uses Python + Mage-VL.

### Limitations

Match input size and preprocessing to the model. Recheck outputs after switching weights.

### Getting started

1. Open the upstream instructions at [`mage_vl/README.md`](https://github.com/microsoft/Mage/blob/ebe8581c2b28581ee204e94685b23dc5f65b3437/README.md#L47) and check the settings for that revision.
2. Preprocess one known sample as shown and inspect its predictions.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/Mage) recorded 1827 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-02T14:58:08Z](https://github.com/microsoft/Mage/commit/ebe8581c2b28581ee204e94685b23dc5f65b3437).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "mage",
    "name": "Mage",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/Mage",
    "repo_node_id": "R_kgDOS7DTag",
    "category": "media",
    "summary": {
      "zh-CN": "通过轻量多模态模型理解图片与视频，生成流式内容描述。",
      "en": "Interpret images and videos with a compact multimodal model and stream descriptions."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过轻量多模态模型理解图片与视频，生成流式内容描述。上游示例或接入说明见 mage_vl/README.md。",
        "en": "Interpret images and videos with a compact multimodal model and stream descriptions. See mage_vl/README.md in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/Mage/blob/ebe8581c2b28581ee204e94685b23dc5f65b3437/README.md#L47"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/Mage/commit/ebe8581c2b28581ee204e94685b23dc5f65b3437",
        "occurred_at": "2026-11-02T14:58:08Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/Mage/blob/ebe8581c2b28581ee204e94685b23dc5f65b3437/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/Mage/blob/ebe8581c2b28581ee204e94685b23dc5f65b3437/README.md#L47"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/Mage"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "interpret-images-videos-compact-multimodal-model-stream-descriptions",
        "vision-model-inference"
      ],
      "inputs": [
        "image",
        "video"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/Mage",
    "repo_node_id": "R_kgDOS7DTag",
    "stargazers_count": 1827,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/Mage"
  }
}
```

</details>
