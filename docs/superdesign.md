# SuperDesign

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[superdesigndev/superdesign](https://github.com/superdesigndev/superdesign)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 7764 |
| 评估时间 / Evaluated at | 2026-12-31T02:14:48Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T02:10:18Z |

## 中文

### 主要功能

在 VS Code 或 Cursor 中用自然语言生成界面原型、线框图和可复用组件。

智能体可根据描述修改选中的组件。设计保存在项目的 `.superdesign/` 目录，方便复制方案并比较不同布局。

### 环境与限制

上游已停止积极维护这款旧版 IDE 扩展，当前网页产品另行提供。扩展需要配置模型，可连接本地兼容 OpenAI API 的服务。

### 开始使用

从编辑器扩展市场安装 SuperDesign，打开同名侧栏，配置模型并输入「设计一个含邮箱输入框和提交按钮的登录页」。预览后复制组件到项目中。

[示例与用法](https://github.com/superdesigndev/superdesign/blob/49e2b9dd9615c6dae936b326b1ddb85d4f1d6f19/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 18 项](https://x.com/Diko6677/status/2138208001563529237)。[GitHub API](https://api.github.com/repos/superdesigndev/superdesign) 在 2026-12-31T02:10:18Z 记录了 7,764 Star，达到 1,000 Star 门槛。[2026-12-21 · PR 更新](https://github.com/superdesigndev/superdesign/pull/103)在近三个日历月内。PR #103 提议接入 Atlas Cloud，复核时仍未合并。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Generate UI mockups, wireframes and reusable components from prompts in VS Code or Cursor.

An agent can revise a selected component from instructions. Designs stay in the project’s `.superdesign/` folder for duplication and comparison.

### Requirements and limitations

Upstream no longer actively maintains this original IDE extension. The current web app is separate. Configure a model provider or connect a local OpenAI-compatible endpoint.

### Getting started

Install SuperDesign from the editor marketplace, open its sidebar and configure a model. Ask for a sign-in screen with an email field and submit button. Preview the result and copy the component into your project.

[Usage reference](https://github.com/superdesigndev/superdesign/blob/49e2b9dd9615c6dae936b326b1ddb85d4f1d6f19/README.md)

### Review and sources

Listed as [item 18 in @Diko6677’s post](https://x.com/Diko6677/status/2138208001563529237). The [GitHub API](https://api.github.com/repos/superdesigndev/superdesign) reported 7,764 stars at 2026-12-31T02:10:18Z, meeting the 1,000-star threshold. The [pull request update on 2026-12-21](https://github.com/superdesigndev/superdesign/pull/103) falls within the three-month review window. PR #103 proposed Atlas Cloud support and remained unmerged at review time. This review covered upstream documentation and repository files. We did not install or run the software.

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
    "id": "superdesign",
    "name": "SuperDesign",
    "repository": "superdesigndev/superdesign",
    "repo_node_id": "R_kgDOO-ySGg",
    "category": "development",
    "summary": {
      "zh-CN": "在 VS Code 或 Cursor 中用自然语言生成界面原型、线框图和可复用组件。",
      "en": "Generate UI mockups, wireframes and reusable components from prompts in VS Code or Cursor."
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
        "zh-CN": "智能体可根据描述修改选中的组件。设计保存在项目的 `.superdesign/` 目录，方便复制方案并比较不同布局。",
        "en": "An agent can revise a selected component from instructions. Designs stay in the project’s `.superdesign/` folder for duplication and comparison."
      },
      "source_url": "https://github.com/superdesigndev/superdesign/blob/49e2b9dd9615c6dae936b326b1ddb85d4f1d6f19/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/superdesigndev/superdesign/pull/103",
        "occurred_at": "2026-12-21T15:44:24Z",
        "reviewed_at": "2026-12-31T02:14:48Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #103 提议接入 Atlas Cloud，复核时仍未合并。",
          "en": "PR #103 proposed Atlas Cloud support and remained unmerged at review time."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/superdesigndev/superdesign/blob/49e2b9dd9615c6dae936b326b1ddb85d4f1d6f19/README.md"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/superdesigndev/superdesign"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #18",
        "url": "https://x.com/Diko6677/status/2138208001563529237"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "ide-plugin"
      ],
      "capabilities": [
        "ui-prototyping",
        "wireframing",
        "component-generation"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "SuperDesign sidebar",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "superdesigndev/superdesign",
    "stargazers_count": 7764,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/superdesigndev/superdesign",
    "repo_node_id": "R_kgDOO-ySGg",
    "last_success_at": "2026-12-31T02:10:18Z"
  }
}
```

</details>
