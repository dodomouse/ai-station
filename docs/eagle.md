# Eagle

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/Eagle](https://github.com/NVlabs/Eagle)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 3910 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

按文字或视觉提示批量定位图像中的目标，生成区域坐标。

### 环境要求

示例环境为 Python, LocateAnything, FlashAttention。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/Eagle/blob/06edcff802dbdd167d196c7a1c5b44929e07d951/README.md)。

### 使用限制

需使用 Embodied 下对应模型及批量输入格式，FlashAttention 运行时依赖兼容显卡。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/Eagle/blob/06edcff802dbdd167d196c7a1c5b44929e07d951/Embodied/document/lam/README.md#L209)，按示例准备输入和参数。入口为 `python batch_infer.py`。
2. 用一张内容已知的样图核对输出，保留原图、参数和结果以便比较。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/Eagle)于 2026-12-30T14:29:20Z 记录 3910 Star，达到 1,000 Star 的收录门槛。[2026-11-07 的提交](https://github.com/NVlabs/Eagle/commit/06edcff802dbdd167d196c7a1c5b44929e07d951)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Localize objects in batches of images using text or visual cues and return region coordinates.

### Requirements

The example uses Python, LocateAnything, FlashAttention. See the [project guide at the reviewed revision](https://github.com/NVlabs/Eagle/blob/06edcff802dbdd167d196c7a1c5b44929e07d951/README.md) for setup details.

### Limitations

Use the matching Embodied model and batch input format. FlashAttention needs compatible hardware.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/Eagle/blob/06edcff802dbdd167d196c7a1c5b44929e07d951/Embodied/document/lam/README.md#L209) to prepare the inputs and arguments for `python batch_infer.py`.
2. Inspect the result on a known image. Keep the original, settings and output together for comparison.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/Eagle) snapshot at 2026-12-30T14:29:20Z recorded 3910 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-07](https://github.com/NVlabs/Eagle/commit/06edcff802dbdd167d196c7a1c5b44929e07d951) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "eagle",
    "name": "Eagle",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/Eagle",
    "repo_node_id": "R_kgDOMOxAIA",
    "category": "media",
    "summary": {
      "zh-CN": "按文字或视觉提示批量定位图像中的目标，生成区域坐标。",
      "en": "Localize objects in batches of images using text or visual cues and return region coordinates."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "按文字或视觉提示批量定位图像中的目标，生成区域坐标。",
        "en": "Localize objects in batches of images using text or visual cues and return region coordinates."
      },
      "source_url": "https://github.com/NVlabs/Eagle/blob/06edcff802dbdd167d196c7a1c5b44929e07d951/Embodied/document/lam/README.md#L209"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/Eagle/commit/06edcff802dbdd167d196c7a1c5b44929e07d951",
        "occurred_at": "2026-11-07T10:07:09Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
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
        "url": "https://github.com/NVlabs/Eagle/blob/06edcff802dbdd167d196c7a1c5b44929e07d951/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/Eagle/blob/06edcff802dbdd167d196c7a1c5b44929e07d951/Embodied/document/lam/README.md#L209"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/Eagle"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "visual-grounding",
        "batch-object-localization"
      ],
      "inputs": [
        "image",
        "natural-language-prompt"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python batch_infer.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVlabs/Eagle",
    "stargazers_count": 3910,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/Eagle",
    "repo_node_id": "R_kgDOMOxAIA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
