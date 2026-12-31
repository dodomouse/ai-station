# Flexoki

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[kepano/flexoki](https://github.com/kepano/flexoki)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3982 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:16Z |

## 中文

### 主要功能

将纸张与油墨配色用于网页正文、代码高亮和编辑器主题。

智能体可从仓库的 CSS 变量表读取色值，为应用生成浅色与深色主题。

### 环境与限制

原生 CSS 支持自定义属性即可。Tailwind 4 的 `replacement.css` 会替换原配色，如需保留原色板，请使用 `namespaced.css`。

### 开始使用

引入 `css/flexoki.css`，将正文背景设为 `var(--flexoki-paper)`，文字设为 `var(--flexoki-black)`。再检查链接和高亮文字是否易读。

[示例与用法](https://github.com/kepano/flexoki/blob/8d723bac4a9ac46adfdf99d42155286977aac72a/css/flexoki.css) · [README](https://github.com/kepano/flexoki/blob/8d723bac4a9ac46adfdf99d42155286977aac72a/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 11 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/kepano/flexoki) 在 2026-12-31T02:10:16Z 记录了 3,982 Star，达到 1,000 Star 门槛。[2026-10-04 · Issue](https://github.com/kepano/flexoki/issues/162)在近三个日历月内。Issue #162 请求适配 Beeper。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Apply paper and ink colors to prose, syntax highlighting and editor themes.

Agents can read the CSS variables in the repository and build light and dark application themes.

### Requirements and limitations

Use CSS custom properties. For Tailwind 4, `replacement.css` replaces the existing palette. Choose `namespaced.css` to preserve it.

### Getting started

Load `css/flexoki.css`, set the page background to `var(--flexoki-paper)` and text to `var(--flexoki-black)`. Check links and highlighted text for readability.

[Usage reference](https://github.com/kepano/flexoki/blob/8d723bac4a9ac46adfdf99d42155286977aac72a/css/flexoki.css) · [README](https://github.com/kepano/flexoki/blob/8d723bac4a9ac46adfdf99d42155286977aac72a/README.md)

### Review and sources

Listed as [item 11 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/kepano/flexoki) reported 3,982 stars at 2026-12-31T02:10:16Z, meeting the 1,000-star threshold. The [issue on 2026-10-04](https://github.com/kepano/flexoki/issues/162) falls within the three-month review window. Issue #162 requested a Beeper theme. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "flexoki",
    "name": "Flexoki",
    "repository": "kepano/flexoki",
    "repo_node_id": "R_kgDOKdYavw",
    "category": "development",
    "summary": {
      "zh-CN": "将纸张与油墨配色用于网页正文、代码高亮和编辑器主题。",
      "en": "Apply paper and ink colors to prose, syntax highlighting and editor themes."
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
        "zh-CN": "智能体可从仓库的 CSS 变量表读取色值，为应用生成浅色与深色主题。",
        "en": "Agents can read the CSS variables in the repository and build light and dark application themes."
      },
      "source_url": "https://github.com/kepano/flexoki/blob/8d723bac4a9ac46adfdf99d42155286977aac72a/css/flexoki.css"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/kepano/flexoki/issues/162",
        "occurred_at": "2026-10-04T17:28:50Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "Issue #162 请求适配 Beeper。",
          "en": "Issue #162 requested a Beeper theme."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/kepano/flexoki/blob/8d723bac4a9ac46adfdf99d42155286977aac72a/README.md"
      },
      {
        "title": "css/flexoki.css",
        "url": "https://github.com/kepano/flexoki/blob/8d723bac4a9ac46adfdf99d42155286977aac72a/css/flexoki.css"
      },
      {
        "title": "tailwind/README.md",
        "url": "https://github.com/kepano/flexoki/blob/8d723bac4a9ac46adfdf99d42155286977aac72a/tailwind/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/kepano/flexoki"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #11",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "dataset-corpus"
      ],
      "capabilities": [
        "color-palettes",
        "syntax-highlighting",
        "theme-design"
      ],
      "inputs": [
        "html-css",
        "source-code"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "css/flexoki.css",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "kepano/flexoki",
    "stargazers_count": 3982,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/kepano/flexoki",
    "repo_node_id": "R_kgDOKdYavw",
    "last_success_at": "2026-12-31T02:10:16Z"
  }
}
```

</details>
