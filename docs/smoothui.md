# SmoothUI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[educlopez/smoothui](https://github.com/educlopez/smoothui)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1208 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:13Z |

## 中文

### 主要功能

用命令行将带动效的输入框、浮层和交互组件加入 React 项目。

智能体可用 `npx smoothui-cli list` 查找组件，再将选中的源码加入项目并修改属性。

### 环境与限制

需要 Node.js、React、Tailwind CSS 和 Motion。示例的 `@/` 路径别名要与项目配置一致。

### 开始使用

运行 `npx smoothui-cli add siri-orb`，从生成的文件导入 `SiriOrb`，渲染 `<SiriOrb size="200px" />`。

[示例与用法](https://github.com/educlopez/smoothui/blob/fbf32559e151466c539075b40bb226583445b2f1/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 2 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/educlopez/smoothui) 在 2026-12-31T02:10:13Z 记录了 1,208 Star，达到 1,000 Star 门槛。[2026-12-30 · 提交](https://github.com/educlopez/smoothui/commit/fbf32559e151466c539075b40bb226583445b2f1)在近三个日历月内。合并了减少组件安装开销的修改。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Install animated inputs, popovers and other interactive components in a React project from the command line.

Agents can discover components with `npx smoothui-cli list`, add their source to a project and customize props.

### Requirements and limitations

Use Node.js, React, Tailwind CSS and Motion. Adjust the examples’ `@/` import alias to match the project.

### Getting started

Run `npx smoothui-cli add siri-orb`, import `SiriOrb` from the generated file and render `<SiriOrb size="200px" />`.

[Usage reference](https://github.com/educlopez/smoothui/blob/fbf32559e151466c539075b40bb226583445b2f1/README.md)

### Review and sources

Listed as [item 2 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/educlopez/smoothui) reported 1,208 stars at 2026-12-31T02:10:13Z, meeting the 1,000-star threshold. The [commit on 2026-12-30](https://github.com/educlopez/smoothui/commit/fbf32559e151466c539075b40bb226583445b2f1) falls within the three-month review window. This merge reduced registry installation overhead. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "smoothui",
    "name": "SmoothUI",
    "repository": "educlopez/smoothui",
    "repo_node_id": "R_kgDOMRkYPA",
    "category": "development",
    "summary": {
      "zh-CN": "用命令行将带动效的输入框、浮层和交互组件加入 React 项目。",
      "en": "Install animated inputs, popovers and other interactive components in a React project from the command line."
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
        "zh-CN": "智能体可用 `npx smoothui-cli list` 查找组件，再将选中的源码加入项目并修改属性。",
        "en": "Agents can discover components with `npx smoothui-cli list`, add their source to a project and customize props."
      },
      "source_url": "https://github.com/educlopez/smoothui/blob/fbf32559e151466c539075b40bb226583445b2f1/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/educlopez/smoothui/commit/fbf32559e151466c539075b40bb226583445b2f1",
        "occurred_at": "2026-12-30T20:23:41Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "合并了减少组件安装开销的修改。",
          "en": "This merge reduced registry installation overhead."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/educlopez/smoothui/blob/fbf32559e151466c539075b40bb226583445b2f1/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/educlopez/smoothui"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #2",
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
        "react-components",
        "motion-animation",
        "component-installation"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "npx smoothui-cli add siri-orb",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "educlopez/smoothui",
    "stargazers_count": 1208,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/educlopez/smoothui",
    "repo_node_id": "R_kgDOMRkYPA",
    "last_success_at": "2026-12-31T02:10:13Z"
  }
}
```

</details>
