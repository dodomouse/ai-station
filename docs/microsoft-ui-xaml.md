# microsoft-ui-xaml

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/microsoft-ui-xaml](https://github.com/microsoft/microsoft-ui-xaml)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 8751 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

为 Windows 客户端选择现代控件，用 XAML 定义交互布局。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/microsoft-ui-xaml/blob/f6456bcaa6991145a8fb49e80d20296cd6f83ce9/README.md)了解技术资料。
- **输入与输出**　源代码 → HTML/CSS

### 环境要求

示例使用 Windows App SDK + WinUI 3。

### 使用限制

宿主框架和渲染环境会影响组件行为。需要在目标环境检查布局和交互。

### 开始使用

1. 参照 [`WinUI 3`](https://github.com/microsoft/microsoft-ui-xaml/blob/f6456bcaa6991145a8fb49e80d20296cd6f83ce9/README.md#L20) 核对所需文件和配置。
2. 在示例页面挂载一个组件，传入数据并检查交互。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/microsoft-ui-xaml) 在 2026-12-30T14:29:26Z 记录了 8751 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T11:19:49Z · commit](https://github.com/microsoft/microsoft-ui-xaml/commit/f6456bcaa6991145a8fb49e80d20296cd6f83ce9)。

本次为文档复核，未安装或运行上游项目。

## English

Compose Windows controls and declare interactive layouts in XAML.

### Features

- [Upstream reference](https://github.com/microsoft/microsoft-ui-xaml/blob/f6456bcaa6991145a8fb49e80d20296cd6f83ce9/README.md) · documentation
- **Inputs and outputs**　code → HTML/CSS

### Requirements

The example uses Windows App SDK + WinUI 3.

### Limitations

The host framework and renderer affect component behavior. Check layout and interaction in the target environment.

### Getting started

1. Open the upstream instructions at [`WinUI 3`](https://github.com/microsoft/microsoft-ui-xaml/blob/f6456bcaa6991145a8fb49e80d20296cd6f83ce9/README.md#L20) and check the settings for that revision.
2. Mount one component in a sample view, supply data and check interactions.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/microsoft-ui-xaml) recorded 8751 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T11:19:49Z](https://github.com/microsoft/microsoft-ui-xaml/commit/f6456bcaa6991145a8fb49e80d20296cd6f83ce9).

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
    "id": "microsoft-ui-xaml",
    "name": "microsoft-ui-xaml",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/microsoft-ui-xaml",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDI0ODA5MDM=",
    "category": "development",
    "summary": {
      "zh-CN": "为 Windows 客户端选择现代控件，用 XAML 定义交互布局。",
      "en": "Compose Windows controls and declare interactive layouts in XAML."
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
        "zh-CN": "为 Windows 客户端选择现代控件，用 XAML 定义交互布局。上游示例或接入说明见 WinUI 3。",
        "en": "Compose Windows controls and declare interactive layouts in XAML. See WinUI 3 in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/microsoft-ui-xaml/blob/f6456bcaa6991145a8fb49e80d20296cd6f83ce9/README.md#L20"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/microsoft-ui-xaml/commit/f6456bcaa6991145a8fb49e80d20296cd6f83ce9",
        "occurred_at": "2026-12-30T11:19:49Z",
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
        "url": "https://github.com/microsoft/microsoft-ui-xaml/blob/f6456bcaa6991145a8fb49e80d20296cd6f83ce9/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/microsoft-ui-xaml/blob/f6456bcaa6991145a8fb49e80d20296cd6f83ce9/README.md#L20"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/microsoft-ui-xaml"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "compose-windows-controls-declare-interactive-layouts-xaml",
        "ui-component-rendering"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "html-css"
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
    "full_name": "microsoft/microsoft-ui-xaml",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDI0ODA5MDM=",
    "stargazers_count": 8751,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/microsoft-ui-xaml"
  }
}
```

</details>
