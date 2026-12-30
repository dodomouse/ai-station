# unslop

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[heydamir/unslop](https://github.com/heydamir/unslop)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 33644 |
| 评估时间 / Evaluated at | 2026-12-25T07:11:55Z |
| 快照时间 / Snapshot recorded at | 2026-12-25T07:09:03Z |

## 中文

让编码智能体检查网页的排版、配色和文案，按产品特点逐步调整界面。

智能体先标出间距不齐、装饰过多等问题，提出设计方向，再分轮修改仪表盘或落地页。

**环境要求** 支持 Codex、Claude Code 和 Google Antigravity，可处理 React、Vue 或普通 HTML/CSS 页面。

**使用限制** 抓取线上页面需要 Playwright 和 Chromium。制作改版过程短片还需要 FFmpeg。

**开始使用** 把仓库中的 `skills/unslop` 复制到项目的 `.agents/skills/`，在 Codex 中输入 `$unslop 检查首页首屏`。

**近期活动** [2026-12-18 · 7b01aa9](https://github.com/heydamir/unslop/commit/7b01aa91a3f0074dadc00d6d4b3d098ab12dcbfd) 调整了技能在生成图片前征求确认的步骤。

## English

Guide a coding agent through a UI review and refine typography, color and copy to fit the product.

The agent locates problems such as uneven spacing or distracting effects, proposes a direction, then revises the dashboard or landing page in stages.

**Requirements** Works with Codex, Claude Code and Google Antigravity on React, Vue or plain HTML/CSS pages.

**Limitations** Capturing a live page requires Playwright and Chromium. Recording a short redesign video also requires FFmpeg.

**Getting started** Copy `skills/unslop` into the project’s `.agents/skills/` directory and ask Codex to `$unslop the landing page hero`.

**Recent activity** [2026-12-18 · 7b01aa9](https://github.com/heydamir/unslop/commit/7b01aa91a3f0074dadc00d6d4b3d098ab12dcbfd) The skill now asks about image generation when proposing a design direction.

## Review evidence

2026-12-25 的 GitHub 快照记录了 33,644 Star，达到总量门槛。本次仅核对文档和仓库记录，未安装或运行上游项目。

The GitHub snapshot on 2026-12-25 recorded 33,644 stars, meeting the total-star threshold. This review covered documentation and repository records only. The software was not installed or run.

- [官方说明 / Official README](https://github.com/heydamir/unslop/blob/7b01aa91a3f0074dadc00d6d4b3d098ab12dcbfd/README.md)
- [仓库数据 / Repository metadata](https://api.github.com/repos/heydamir/unslop)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:11:55Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "unslop",
    "name": "unslop",
    "repository": "heydamir/unslop",
    "repo_node_id": "R_kgDOVb-mOA",
    "category": "development",
    "summary": {
      "zh-CN": "面向 Codex、Claude Code 与 Antigravity 的界面审查技能（$unslop），分轮优化 React、Vue 与 HTML/CSS 排版配色与文案。",
      "en": "Coding-agent UI review skill ($unslop) for Codex, Claude Code, and Antigravity that critiques spacing, typography, color, and copy across React, Vue, and HTML/CSS pages."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:11:55Z",
        "en": "2026-12-25T07:11:55Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体先标出间距不齐、装饰过多等问题，提出设计方向，再分轮修改仪表盘或落地页。",
        "en": "The agent locates problems such as uneven spacing or distracting effects, proposes a direction, then revises the dashboard or landing page in stages."
      },
      "source_url": "https://github.com/heydamir/unslop/blob/7b01aa91a3f0074dadc00d6d4b3d098ab12dcbfd/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/heydamir/unslop/commit/7b01aa91a3f0074dadc00d6d4b3d098ab12dcbfd",
        "occurred_at": "2026-12-18T15:01:00Z",
        "reviewed_at": "2026-12-25T07:11:55Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "调整了技能在生成图片前征求确认的步骤。",
          "en": "The skill now asks about image generation when proposing a design direction."
        }
      }
    ],
    "sources": [
      {
        "title": "官方说明 / Official README",
        "url": "https://github.com/heydamir/unslop/blob/7b01aa91a3f0074dadc00d6d4b3d098ab12dcbfd/README.md"
      },
      {
        "title": "仓库数据 / Repository metadata",
        "url": "https://api.github.com/repos/heydamir/unslop"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "ui-spacing-typography-audit",
        "iterative-frontend-redesign",
        "product-aligned-copy-palette-tuning",
        "live-page-capture-review"
      ],
      "inputs": [
        "html-css",
        "source-code",
        "url-webpage",
        "image"
      ],
      "outputs": [
        "html-css",
        "source-code",
        "video"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "$unslop",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "heydamir/unslop",
    "repo_node_id": "R_kgDOVb-mOA",
    "stargazers_count": 33644,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:09:03Z",
    "source_url": "https://api.github.com/repos/heydamir/unslop"
  }
}
```

</details>
