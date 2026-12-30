# RADIO

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/RADIO](https://github.com/NVlabs/RADIO)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2023 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

提取不同分辨率图像的全局和空间表征，用于图像匹配与下游视觉模型。

### 环境要求

示例环境为 Python, PyTorch, C-RADIOv5。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/RADIO/blob/22e6bdf89b6e62400d048cefe9f738b9174b6f79/README.md)。

### 使用限制

Torch Hub 旧缓存可能不识别新模型名，需核对所选版本和本地缓存。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/RADIO/blob/22e6bdf89b6e62400d048cefe9f738b9174b6f79/README.md#L51)，按示例准备输入和参数。入口为 `torch.hub.load`。
2. 分别输入两个分辨率的图像，核对全局表征与空间特征的形状。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/RADIO)于 2026-12-30T14:29:20Z 记录 2023 Star，达到 1,000 Star 的收录门槛。[2026-12-28 的提交](https://github.com/NVlabs/RADIO/commit/22e6bdf89b6e62400d048cefe9f738b9174b6f79)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Extract global and spatial representations at different resolutions for matching and downstream vision models.

### Requirements

The example uses Python, PyTorch, C-RADIOv5. See the [project guide at the reviewed revision](https://github.com/NVlabs/RADIO/blob/22e6bdf89b6e62400d048cefe9f738b9174b6f79/README.md) for setup details.

### Limitations

Older Torch Hub caches may lack new model IDs. Check the requested version against the cached source.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/RADIO/blob/22e6bdf89b6e62400d048cefe9f738b9174b6f79/README.md#L51) to prepare the inputs and arguments for `torch.hub.load`.
2. Try two image sizes and inspect the shapes of the global descriptors and spatial features.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/RADIO) snapshot at 2026-12-30T14:29:20Z recorded 2023 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-28](https://github.com/NVlabs/RADIO/commit/22e6bdf89b6e62400d048cefe9f738b9174b6f79) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:50:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "radio",
    "name": "RADIO",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/RADIO",
    "repo_node_id": "R_kgDOK3fzfg",
    "category": "media",
    "summary": {
      "zh-CN": "提取不同分辨率图像的全局和空间表征，用于图像匹配与下游视觉模型。",
      "en": "Extract global and spatial representations at different resolutions for matching and downstream vision models."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:50:51Z",
        "en": "2026-12-30T14:50:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提取不同分辨率图像的全局和空间表征，用于图像匹配与下游视觉模型。",
        "en": "Extract global and spatial representations at different resolutions for matching and downstream vision models."
      },
      "source_url": "https://github.com/NVlabs/RADIO/blob/22e6bdf89b6e62400d048cefe9f738b9174b6f79/README.md#L51"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/RADIO/commit/22e6bdf89b6e62400d048cefe9f738b9174b6f79",
        "occurred_at": "2026-12-28T18:36:59Z",
        "reviewed_at": "2026-12-30T14:50:51Z",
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
        "url": "https://github.com/NVlabs/RADIO/blob/22e6bdf89b6e62400d048cefe9f738b9174b6f79/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/RADIO/blob/22e6bdf89b6e62400d048cefe9f738b9174b6f79/README.md#L51"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/RADIO"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "visual-feature-extraction",
        "image-embeddings"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "vector-embedding"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "torch.hub.load",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVlabs/RADIO",
    "stargazers_count": 2023,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/RADIO",
    "repo_node_id": "R_kgDOK3fzfg",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
