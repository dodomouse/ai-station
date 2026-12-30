# OmniParser

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/OmniParser](https://github.com/microsoft/OmniParser)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 25717 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

解析屏幕截图，标出可交互区域并生成图标说明。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/OmniParser/blob/a25511420c0785b4d1b92c0809aabf29cbb01285/README.md)了解Web界面。
- **输入与输出**　桌面画面 → JSON/YAML / 图像

### 环境要求

示例使用 Python 3.12 + Gradio + OmniParser weights。

### 使用限制

输入尺寸和预处理要匹配所选模型。更换权重后应重新核对输出。

### 开始使用

1. 参照 [`python gradio_demo.py`](https://github.com/microsoft/OmniParser/blob/a25511420c0785b4d1b92c0809aabf29cbb01285/README.md#L67) 核对所需文件和配置。
2. 输入一张带按钮的截图，逐项比较图标描述、边界框和真实位置。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/OmniParser) 在 2026-12-30T14:29:26Z 记录了 25717 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-25T00:07:50Z · commit](https://github.com/microsoft/OmniParser/commit/a25511420c0785b4d1b92c0809aabf29cbb01285)。

本次为文档复核，未安装或运行上游项目。

## English

Parse desktop screenshots and label interactive regions with icon descriptions.

### Features

- [Upstream reference](https://github.com/microsoft/OmniParser/blob/a25511420c0785b4d1b92c0809aabf29cbb01285/README.md) · web UI
- **Inputs and outputs**　screenshots → JSON/YAML / images

### Requirements

The example uses Python 3.12 + Gradio + OmniParser weights.

### Limitations

Match input size and preprocessing to the model. Recheck outputs after switching weights.

### Getting started

1. Open the upstream instructions at [`python gradio_demo.py`](https://github.com/microsoft/OmniParser/blob/a25511420c0785b4d1b92c0809aabf29cbb01285/README.md#L67) and check the settings for that revision.
2. Compare icon captions and bounding boxes against visible buttons in a screenshot.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/OmniParser) recorded 25717 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-25T00:07:50Z](https://github.com/microsoft/OmniParser/commit/a25511420c0785b4d1b92c0809aabf29cbb01285).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "omniparser",
    "name": "OmniParser",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/OmniParser",
    "repo_node_id": "R_kgDOM0ZqYg",
    "category": "automation",
    "summary": {
      "zh-CN": "解析屏幕截图，标出可交互区域并生成图标说明。",
      "en": "Parse desktop screenshots and label interactive regions with icon descriptions."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "解析屏幕截图，标出可交互区域并生成图标说明。上游示例或接入说明见 python gradio_demo.py。",
        "en": "Parse desktop screenshots and label interactive regions with icon descriptions. See python gradio_demo.py in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/OmniParser/blob/a25511420c0785b4d1b92c0809aabf29cbb01285/README.md#L67"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/OmniParser/commit/a25511420c0785b4d1b92c0809aabf29cbb01285",
        "occurred_at": "2026-11-25T00:07:50Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/OmniParser/blob/a25511420c0785b4d1b92c0809aabf29cbb01285/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/OmniParser/blob/a25511420c0785b4d1b92c0809aabf29cbb01285/README.md#L67"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/OmniParser"
      }
    ],
    "ai_profile": {
      "subdomain": "desktop-mobile-automation",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "parse-desktop-screenshots-label-interactive-regions-icon-descriptions",
        "vision-model-inference"
      ],
      "inputs": [
        "desktop-screen"
      ],
      "outputs": [
        "json-yaml",
        "image"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "python gradio_demo.py"
    }
  },
  "snapshot": {
    "full_name": "microsoft/OmniParser",
    "repo_node_id": "R_kgDOM0ZqYg",
    "stargazers_count": 25717,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/OmniParser"
  }
}
```

</details>
