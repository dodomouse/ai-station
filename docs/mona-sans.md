# Mona Sans

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[github/mona-sans](https://github.com/github/mona-sans)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4263 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:15Z |

## 中文

### 主要功能

用一套可变字体为网页标题和正文分别调整字重、宽度和光学尺寸。

智能体可在 CSS 中声明字体轴范围，生成共用同一份 WOFF2 文件的标题和正文样式。

### 环境与限制

需要支持可变字体的浏览器。各版本提供的轴不同，使用前检查文件名内的轴列表。

### 开始使用

从[发布页](https://github.com/github/mona-sans/releases/latest)下载包含 `wdth,wght,opsz,ital` 的 MonaSansVF。按 README 声明 `@font-face`，为标题设置 `font-weight: 700`，为正文开启 `font-optical-sizing: auto`。

[示例与用法](https://github.com/github/mona-sans/blob/4bc6ba8b354c36b4fb66d32cd67b4c1f2beb0a06/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 8 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/github/mona-sans) 在 2026-12-31T02:10:15Z 记录了 4,263 Star，达到 1,000 Star 门槛。[2026-12-25 · PR](https://github.com/github/mona-sans/pull/152)在近三个日历月内。PR #152 提议升级发布流程的依赖。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Set weight, width and optical size separately for headings and body copy with one variable font family.

Agents can declare axis ranges in CSS and generate heading and body styles that share a WOFF2 file.

### Requirements and limitations

Use a browser with variable font support. Editions differ in axis coverage, so check the axis list in the filename.

### Getting started

Get MonaSansVF with `wdth,wght,opsz,ital` from [Releases](https://github.com/github/mona-sans/releases/latest). Follow the README’s `@font-face` declaration, set `font-weight: 700` on headings and `font-optical-sizing: auto` on body text.

[Usage reference](https://github.com/github/mona-sans/blob/4bc6ba8b354c36b4fb66d32cd67b4c1f2beb0a06/README.md)

### Review and sources

Listed as [item 8 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/github/mona-sans) reported 4,263 stars at 2026-12-31T02:10:15Z, meeting the 1,000-star threshold. The [pull request on 2026-12-25](https://github.com/github/mona-sans/pull/152) falls within the three-month review window. PR #152 proposed a dependency update for the release workflow. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "mona-sans",
    "name": "Mona Sans",
    "repository": "github/mona-sans",
    "repo_node_id": "R_kgDOH0yDZA",
    "category": "development",
    "summary": {
      "zh-CN": "用一套可变字体为网页标题和正文分别调整字重、宽度和光学尺寸。",
      "en": "Set weight, width and optical size separately for headings and body copy with one variable font family."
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
        "zh-CN": "智能体可在 CSS 中声明字体轴范围，生成共用同一份 WOFF2 文件的标题和正文样式。",
        "en": "Agents can declare axis ranges in CSS and generate heading and body styles that share a WOFF2 file."
      },
      "source_url": "https://github.com/github/mona-sans/blob/4bc6ba8b354c36b4fb66d32cd67b4c1f2beb0a06/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/github/mona-sans/pull/152",
        "occurred_at": "2026-12-25T22:33:24Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #152 提议升级发布流程的依赖。",
          "en": "PR #152 proposed a dependency update for the release workflow."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/github/mona-sans/blob/4bc6ba8b354c36b4fb66d32cd67b4c1f2beb0a06/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/github/mona-sans"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #8",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "dataset-corpus"
      ],
      "capabilities": [
        "variable-fonts",
        "web-typography"
      ],
      "inputs": [
        "html-css",
        "text"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "@font-face",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "github/mona-sans",
    "stargazers_count": 4263,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/github/mona-sans",
    "repo_node_id": "R_kgDOH0yDZA",
    "last_success_at": "2026-12-31T02:10:15Z"
  }
}
```

</details>
