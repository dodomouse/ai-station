# WeVisOne-VL

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/WeVisOne-VL](https://github.com/Tencent/WeVisOne-VL)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1455 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

按文字查询定位图片中的对象，并对指定前景生成透明度蒙版。

### 环境要求

示例环境为 Python 3.10, Transformers, WeVisOne-VL-4B。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/WeVisOne-VL/blob/80ecbdddb9526727c312f2c837d97e0ddf04e01f/README.md)。

### 使用限制

检测示例接收类别列表，抠图示例接收单个目标描述，两者输出结构不同。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/WeVisOne-VL/blob/80ecbdddb9526727c312f2c837d97e0ddf04e01f/README.md#L219)，按示例准备输入和参数。入口为 `model.predict`。
2. 用一张内容已知的样图核对输出，保留原图、参数和结果以便比较。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/WeVisOne-VL)于 2026-12-30T14:29:14Z 记录 1455 Star，达到 1,000 Star 的收录门槛。[2026-11-24 的提交](https://github.com/Tencent/WeVisOne-VL/commit/80ecbdddb9526727c312f2c837d97e0ddf04e01f)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Locate objects with text queries and generate an alpha matte for a selected foreground.

### Requirements

The example uses Python 3.10, Transformers, WeVisOne-VL-4B. See the [project guide at the reviewed revision](https://github.com/Tencent/WeVisOne-VL/blob/80ecbdddb9526727c312f2c837d97e0ddf04e01f/README.md) for setup details.

### Limitations

Detection uses a class list while matting takes a foreground description. Handle their result formats separately.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/WeVisOne-VL/blob/80ecbdddb9526727c312f2c837d97e0ddf04e01f/README.md#L219) to prepare the inputs and arguments for `model.predict`.
2. Inspect the result on a known image. Keep the original, settings and output together for comparison.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/WeVisOne-VL) snapshot at 2026-12-30T14:29:14Z recorded 1455 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-24](https://github.com/Tencent/WeVisOne-VL/commit/80ecbdddb9526727c312f2c837d97e0ddf04e01f) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "wevisone-vl",
    "name": "WeVisOne-VL",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/WeVisOne-VL",
    "repo_node_id": "R_kgDOVTRG3Q",
    "category": "media",
    "summary": {
      "zh-CN": "按文字查询定位图片中的对象，并对指定前景生成透明度蒙版。",
      "en": "Locate objects with text queries and generate an alpha matte for a selected foreground."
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
        "zh-CN": "按文字查询定位图片中的对象，并对指定前景生成透明度蒙版。",
        "en": "Locate objects with text queries and generate an alpha matte for a selected foreground."
      },
      "source_url": "https://github.com/Tencent/WeVisOne-VL/blob/80ecbdddb9526727c312f2c837d97e0ddf04e01f/README.md#L219"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/WeVisOne-VL/commit/80ecbdddb9526727c312f2c837d97e0ddf04e01f",
        "occurred_at": "2026-11-24T07:27:57Z",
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
        "url": "https://github.com/Tencent/WeVisOne-VL/blob/80ecbdddb9526727c312f2c837d97e0ddf04e01f/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/WeVisOne-VL/blob/80ecbdddb9526727c312f2c837d97e0ddf04e01f/README.md#L219"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/WeVisOne-VL"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "open-vocabulary-detection",
        "alpha-matting"
      ],
      "inputs": [
        "image",
        "natural-language-prompt"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "model.predict",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/WeVisOne-VL",
    "stargazers_count": 1455,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/WeVisOne-VL",
    "repo_node_id": "R_kgDOVTRG3Q",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
