# Maple Mono

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[subframe7536/maple-font](https://github.com/subframe7536/maple-font)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 30538 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:15Z |

## 中文

### 主要功能

为代码编辑器、终端和网页定制等宽字体，控制连字、字形与中英文对齐。

智能体可按 `config.json` 批量构建字库，把 WOFF2 接入代码预览页，或为多语言终端选用带图标的 CJK 版本。

### 环境与限制

本地构建需要 Python 及项目依赖，也可使用 uv。CJK 字符占两个拉丁字符宽，能对齐表格，但正文间距较宽。

### 开始使用

在仓库根目录运行 `uv run build.py --format woff2 --dry` 检查配置，去掉 `--dry` 后构建。通过 `@font-face` 加载产物，检查代码块里的连字。

[示例与用法](https://github.com/subframe7536/maple-font/blob/7e775e86979c1e4d4e4db406889b1aa34b019167/documentation/cli.md) · [README](https://github.com/subframe7536/maple-font/blob/7e775e86979c1e4d4e4db406889b1aa34b019167/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 7 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/subframe7536/maple-font) 在 2026-12-31T02:10:15Z 记录了 30,538 Star，达到 1,000 Star 门槛。[2026-12-31 · 提交](https://github.com/subframe7536/maple-font/commit/7e775e86979c1e4d4e4db406889b1aa34b019167)在近三个日历月内。下载页调整了版本标题和文件大小的排版。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Customize a monospaced font for code, terminals and the web, including ligatures, glyphs and CJK alignment.

Agents can automate builds from `config.json`, embed WOFF2 in code previews or select a CJK edition with terminal icons.

### Requirements and limitations

Local builds use Python with the project dependencies or uv. CJK characters occupy two Latin cells, which aligns tables but adds space in prose.

### Getting started

From the checkout, inspect settings with `uv run build.py --format woff2 --dry`. Remove `--dry` to build, load the output via `@font-face` and check ligatures in a code block.

[Usage reference](https://github.com/subframe7536/maple-font/blob/7e775e86979c1e4d4e4db406889b1aa34b019167/documentation/cli.md) · [README](https://github.com/subframe7536/maple-font/blob/7e775e86979c1e4d4e4db406889b1aa34b019167/README.md)

### Review and sources

Listed as [item 7 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/subframe7536/maple-font) reported 30,538 stars at 2026-12-31T02:10:15Z, meeting the 1,000-star threshold. The [commit on 2026-12-31](https://github.com/subframe7536/maple-font/commit/7e775e86979c1e4d4e4db406889b1aa34b019167) falls within the three-month review window. This change aligned download sizes with edition titles on the website. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "maple-font",
    "name": "Maple Mono",
    "repository": "subframe7536/maple-font",
    "repo_node_id": "R_kgDOHJPY_Q",
    "category": "development",
    "summary": {
      "zh-CN": "为代码编辑器、终端和网页定制等宽字体，控制连字、字形与中英文对齐。",
      "en": "Customize a monospaced font for code, terminals and the web, including ligatures, glyphs and CJK alignment."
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
        "zh-CN": "智能体可按 `config.json` 批量构建字库，把 WOFF2 接入代码预览页，或为多语言终端选用带图标的 CJK 版本。",
        "en": "Agents can automate builds from `config.json`, embed WOFF2 in code previews or select a CJK edition with terminal icons."
      },
      "source_url": "https://github.com/subframe7536/maple-font/blob/7e775e86979c1e4d4e4db406889b1aa34b019167/documentation/cli.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/subframe7536/maple-font/commit/7e775e86979c1e4d4e4db406889b1aa34b019167",
        "occurred_at": "2026-12-31T00:18:27Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "下载页调整了版本标题和文件大小的排版。",
          "en": "This change aligned download sizes with edition titles on the website."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/subframe7536/maple-font/blob/7e775e86979c1e4d4e4db406889b1aa34b019167/README.md"
      },
      {
        "title": "documentation/cli.md",
        "url": "https://github.com/subframe7536/maple-font/blob/7e775e86979c1e4d4e4db406889b1aa34b019167/documentation/cli.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/subframe7536/maple-font"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #7",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "font-building",
        "typography",
        "cjk-alignment"
      ],
      "inputs": [
        "json-yaml",
        "text"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "uv run build.py --format woff2",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "subframe7536/maple-font",
    "stargazers_count": 30538,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/subframe7536/maple-font",
    "repo_node_id": "R_kgDOHJPY_Q",
    "last_success_at": "2026-12-31T02:10:15Z"
  }
}
```

</details>
