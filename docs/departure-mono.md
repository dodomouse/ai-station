# Departure Mono

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[rektdeckard/departure-mono](https://github.com/rektdeckard/departure-mono)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3775 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:15Z |

## 中文

### 主要功能

用像素等宽字体制作复古终端界面、状态栏和代码示例。

智能体可用 Homebrew 或 Nix 配置字体，在界面样式中固定字符宽度并预览多列数据。

### 环境与限制

macOS 可用 Homebrew，其他环境可从[发布页](https://github.com/rektdeckard/departure-mono/releases/latest)手动安装。上游建议字号取 11px 的整数倍以保持像素边缘清晰。

### 开始使用

在 macOS 运行 `brew install font-departure-mono`，在终端选择 Departure Mono，或在本机网页预览 `font: 22px "Departure Mono", monospace`。

[示例与用法](https://github.com/rektdeckard/departure-mono/blob/75152a3f1e6dacdd248a6c397c97dbf27e33eea0/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 9 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/rektdeckard/departure-mono) 在 2026-12-31T02:10:15Z 记录了 3,775 Star，达到 1,000 Star 门槛。[2026-11-28 · Issue](https://github.com/rektdeckard/departure-mono/issues/28)在近三个日历月内。Issue #28 提出了越南语支持建议。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Style retro terminals, status bars and code samples with a monospaced pixel font.

Agents can provision the font with Homebrew or Nix and preview fixed-width columns in an interface.

### Requirements and limitations

Use Homebrew on macOS or install manually from [Releases](https://github.com/rektdeckard/departure-mono/releases/latest). Upstream recommends multiples of 11px for crisp pixel edges.

### Getting started

Run `brew install font-departure-mono` on macOS. Select Departure Mono in your terminal or preview `font: 22px "Departure Mono", monospace` in a local page.

[Usage reference](https://github.com/rektdeckard/departure-mono/blob/75152a3f1e6dacdd248a6c397c97dbf27e33eea0/README.md)

### Review and sources

Listed as [item 9 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/rektdeckard/departure-mono) reported 3,775 stars at 2026-12-31T02:10:15Z, meeting the 1,000-star threshold. The [issue on 2026-11-28](https://github.com/rektdeckard/departure-mono/issues/28) falls within the three-month review window. Issue #28 proposed Vietnamese language support. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T02:14:48Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "departure-mono",
    "name": "Departure Mono",
    "repository": "rektdeckard/departure-mono",
    "repo_node_id": "R_kgDOMbNmoA",
    "category": "development",
    "summary": {
      "zh-CN": "用像素等宽字体制作复古终端界面、状态栏和代码示例。",
      "en": "Style retro terminals, status bars and code samples with a monospaced pixel font."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T02:14:48Z",
        "en": "2026-12-31T02:14:48Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可用 Homebrew 或 Nix 配置字体，在界面样式中固定字符宽度并预览多列数据。",
        "en": "Agents can provision the font with Homebrew or Nix and preview fixed-width columns in an interface."
      },
      "source_url": "https://github.com/rektdeckard/departure-mono/blob/75152a3f1e6dacdd248a6c397c97dbf27e33eea0/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/rektdeckard/departure-mono/issues/28",
        "occurred_at": "2026-11-28T07:36:33Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "Issue #28 提出了越南语支持建议。",
          "en": "Issue #28 proposed Vietnamese language support."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/rektdeckard/departure-mono/blob/75152a3f1e6dacdd248a6c397c97dbf27e33eea0/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/rektdeckard/departure-mono"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #9",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "cli",
        "dataset-corpus"
      ],
      "capabilities": [
        "pixel-typography",
        "monospace-fonts"
      ],
      "inputs": [
        "text",
        "html-css"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "brew install font-departure-mono",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "rektdeckard/departure-mono",
    "stargazers_count": 3775,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/rektdeckard/departure-mono",
    "repo_node_id": "R_kgDOMbNmoA",
    "last_success_at": "2026-12-31T02:10:15Z"
  }
}
```

</details>
