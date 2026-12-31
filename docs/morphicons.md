# Morphicons

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[guillermolg00/morphicons](https://github.com/guillermolg00/morphicons)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3351 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:17Z |

## 中文

### 主要功能

用弹簧动画在两个 SVG 图标之间过渡，也可手动控制变形进度。

智能体可将菜单的开关状态绑定到 `MorphIcon`，让菜单图标随状态切换为关闭图标。

### 环境与限制

React 示例需要 Lucide 的图标数据或 SVG 路径字符串。使用 `lucide` 包提供的数据，避免传入 `lucide-react` 组件。

### 开始使用

在 React 项目中运行 `npm install morphicons lucide`。从 `morphicons/react` 导入 `MorphIcon`，从 `lucide` 导入 `Menu` 和 `X`，切换布尔状态 `open` 查看 `<MorphIcon icon={open ? X : Menu} />` 的效果。

[示例与用法](https://github.com/guillermolg00/morphicons/blob/8c3e3c7cd717b2381f8f35cf6c245afd80d8d7df/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 14 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/guillermolg00/morphicons) 在 2026-12-31T02:10:17Z 记录了 3,351 Star，达到 1,000 Star 门槛。[2026-10-24 · 提交](https://github.com/guillermolg00/morphicons/commit/8c3e3c7cd717b2381f8f35cf6c245afd80d8d7df)在近三个日历月内。该提交为 2.0.2 版本发布做准备。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Animate transitions between SVG icons with spring motion or control the morph progress directly.

An agent can bind `MorphIcon` to menu state so the menu icon changes into a close icon when opened.

### Requirements and limitations

The React example expects Lucide icon data or an SVG path string. Use data from `lucide` and avoid passing `lucide-react` components.

### Getting started

Run `npm install morphicons lucide` in a React project. Import `MorphIcon` from `morphicons/react` and `Menu` and `X` from `lucide`. Toggle the boolean `open` to preview `<MorphIcon icon={open ? X : Menu} />`.

[Usage reference](https://github.com/guillermolg00/morphicons/blob/8c3e3c7cd717b2381f8f35cf6c245afd80d8d7df/README.md)

### Review and sources

Listed as [item 14 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/guillermolg00/morphicons) reported 3,351 stars at 2026-12-31T02:10:17Z, meeting the 1,000-star threshold. The [commit on 2026-10-24](https://github.com/guillermolg00/morphicons/commit/8c3e3c7cd717b2381f8f35cf6c245afd80d8d7df) falls within the three-month review window. The commit prepared the 2.0.2 release. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "morphicons",
    "name": "Morphicons",
    "repository": "guillermolg00/morphicons",
    "repo_node_id": "R_kgDOTp_r_A",
    "category": "development",
    "summary": {
      "zh-CN": "用弹簧动画在两个 SVG 图标之间过渡，也可手动控制变形进度。",
      "en": "Animate transitions between SVG icons with spring motion or control the morph progress directly."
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
        "zh-CN": "智能体可将菜单的开关状态绑定到 `MorphIcon`，让菜单图标随状态切换为关闭图标。",
        "en": "An agent can bind `MorphIcon` to menu state so the menu icon changes into a close icon when opened."
      },
      "source_url": "https://github.com/guillermolg00/morphicons/blob/8c3e3c7cd717b2381f8f35cf6c245afd80d8d7df/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/guillermolg00/morphicons/commit/8c3e3c7cd717b2381f8f35cf6c245afd80d8d7df",
        "occurred_at": "2026-10-24T06:41:34Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该提交为 2.0.2 版本发布做准备。",
          "en": "The commit prepared the 2.0.2 release."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/guillermolg00/morphicons/blob/8c3e3c7cd717b2381f8f35cf6c245afd80d8d7df/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/guillermolg00/morphicons"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #14",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "svg-morphing",
        "icon-animation",
        "react-components"
      ],
      "inputs": [
        "svg-diagram",
        "source-code"
      ],
      "outputs": [
        "svg-diagram",
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "morphicons/react",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "guillermolg00/morphicons",
    "stargazers_count": 3351,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/guillermolg00/morphicons",
    "repo_node_id": "R_kgDOTp_r_A",
    "last_success_at": "2026-12-31T02:10:17Z"
  }
}
```

</details>
