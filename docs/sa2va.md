# Sa2VA

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[bytedance/Sa2VA](https://github.com/bytedance/Sa2VA)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1714 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:12Z |

## 中文

### 主要功能

按文本描述在图像或视频中定位对象，生成像素级分割掩码。

### 环境要求

示例环境为 Python, uv, ByteDance/Sa2VA-8B。安装与配置参见[对应版本的项目说明](https://github.com/bytedance/Sa2VA/blob/c2c28a683627c6900e9652c253e205e9ecf4e563/README.md)。

### 使用限制

需指定输入目录、模型及输出目录，旧版 InternVL 骨干使用 legacy 环境。

### 开始使用

1. 打开[上游用法](https://github.com/bytedance/Sa2VA/blob/c2c28a683627c6900e9652c253e205e9ecf4e563/projects/sa2va/README.md#L85)，按示例准备输入和参数。入口为 `python projects/sa2va/demo/demo.py`。
2. 用一张内容已知的样图核对输出，保留原图、参数和结果以便比较。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/bytedance/Sa2VA)于 2026-12-30T14:29:12Z 记录 1714 Star，达到 1,000 Star 的收录门槛。[2026-10-30 的提交](https://github.com/bytedance/Sa2VA/commit/c2c28a683627c6900e9652c253e205e9ecf4e563)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Locate objects described in text and produce pixel masks for images or video.

### Requirements

The example uses Python, uv, ByteDance/Sa2VA-8B. See the [project guide at the reviewed revision](https://github.com/bytedance/Sa2VA/blob/c2c28a683627c6900e9652c253e205e9ecf4e563/README.md) for setup details.

### Limitations

Specify input, model and output paths. Older InternVL backbones use the legacy environment.

### Getting started

1. Follow the [upstream example](https://github.com/bytedance/Sa2VA/blob/c2c28a683627c6900e9652c253e205e9ecf4e563/projects/sa2va/README.md#L85) to prepare the inputs and arguments for `python projects/sa2va/demo/demo.py`.
2. Inspect the result on a known image. Keep the original, settings and output together for comparison.

### Review and sources

The [GitHub API](https://api.github.com/repos/bytedance/Sa2VA) snapshot at 2026-12-30T14:29:12Z recorded 1714 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-30](https://github.com/bytedance/Sa2VA/commit/c2c28a683627c6900e9652c253e205e9ecf4e563) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:35:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "sa2va",
    "name": "Sa2VA",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "bytedance/Sa2VA",
    "repo_node_id": "R_kgDONmlIfQ",
    "category": "media",
    "summary": {
      "zh-CN": "按文本描述在图像或视频中定位对象，生成像素级分割掩码。",
      "en": "Locate objects described in text and produce pixel masks for images or video."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:35:36Z",
        "en": "2026-12-30T14:35:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "按文本描述在图像或视频中定位对象，生成像素级分割掩码。",
        "en": "Locate objects described in text and produce pixel masks for images or video."
      },
      "source_url": "https://github.com/bytedance/Sa2VA/blob/c2c28a683627c6900e9652c253e205e9ecf4e563/projects/sa2va/README.md#L85"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/bytedance/Sa2VA/commit/c2c28a683627c6900e9652c253e205e9ecf4e563",
        "occurred_at": "2026-10-30T06:00:21Z",
        "reviewed_at": "2026-12-30T14:35:36Z",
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
        "url": "https://github.com/bytedance/Sa2VA/blob/c2c28a683627c6900e9652c253e205e9ecf4e563/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/bytedance/Sa2VA/blob/c2c28a683627c6900e9652c253e205e9ecf4e563/projects/sa2va/README.md#L85"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/bytedance/Sa2VA"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "referring-segmentation",
        "visual-grounding"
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
      "callable_entrypoint": "python projects/sa2va/demo/demo.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "bytedance/Sa2VA",
    "stargazers_count": 1714,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/bytedance/Sa2VA",
    "repo_node_id": "R_kgDONmlIfQ",
    "last_success_at": "2026-12-30T14:29:12Z"
  }
}
```

</details>
