# OpenUI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[thesysdev/openui](https://github.com/thesysdev/openui)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 21675 |
| 评估时间 / Evaluated at | 2026-12-09T04:04:16.869535Z |

## 中文

OpenUI 是一个框架无关的生成式 UI 框架，核心是紧凑、流式优先的 OpenUI Lang。组件库决定模型能生成什么，提示词由组件库生成，模型输出在 React、Vue、Svelte、Angular、SwiftUI 与 Jetpack Compose 中随 token 逐步渲染；同一语言还能编译成 Slack、Teams、Discord、Telegram、WhatsApp 的原生交互消息。

它帮助 AI 完成任务的方式是让模型输出结构化 UI 而非纯文本，限定在已注册的组件内，并附带 Agent Skill，使 Claude Code、Codex、Cursor、Copilot 等编码代理能搭建、构建和调试生成式 UI 应用。

### 主要功能

- OpenUI Lang：为流式输出设计的紧凑结构化 UI 语言，官方基准称比等效 JSON 少用最多 67% token。
- 内置图表、表单、表格、布局等组件库，可直接使用或扩展。
- 从允许的组件集合直接生成模型系统提示词，并用 Zod schema 定义类型化组件契约。
- 流式渲染器在 token 到达时逐步更新界面；提供聊天布局与无头状态适配层。
- `@openuidev/channels` 将输出编译为各聊天平台的原生可更新卡片。
- 提供 React、Vue、Svelte、Angular、SwiftUI、Jetpack Compose、Python 服务端与 CLI 等包。

### 环境要求

- 必需：按所用框架安装对应包（如 `npm install @openuidev/react-lang @openuidev/react-ui`），Node.js 与 npm 用于 npx CLI；Python 服务端用 `pip install openui-server`；SwiftUI 用 Swift Package Manager，Compose 用 Gradle。需要自备模型并按组件库生成系统提示词。
- 可选：聊天平台集成需对应平台凭据；浏览器直嵌用 `@openuidev/browser-bundle`；A2UI、LangChain/LangGraph、邮件等为按场景选择的包。
- 凭据：框架本身不需要密钥；若接入聊天频道或网关，按所选平台/服务配置凭据。

### 使用限制

- 官方声明 OpenUI 没有任何官方加密货币或代币，同名资产不受认可。
- 渲染需按目标框架选择对应运行时；聊天平台消息需平台侧凭据。
- token 节省数据是用 tiktoken（GPT-5 编码器）在 7 个场景测得，实际效果取决于输出内容。
- 模型需按生成的系统提示词输出 OpenUI Lang 才能被正确渲染；畸形输出需按 Agent Skill 的调试指引处理。

### 开始使用

1. 运行 `npx @openuidev/cli@latest create --name genui-chat-app` 生成端到端示例应用。
2. 或按需安装包，例如 `npm install @openuidev/react-lang @openuidev/react-ui` 或 `npm install @openuidev/lang-core`。
3. 定义组件库 → 生成系统提示词 → 发给模型 → 流式接收 OpenUI Lang → 用渲染器逐步呈现。
4. 可选：编码代理运行 `npx skills add thesysdev/skills --skill openui` 安装 Agent Skill。

### 来源

近三个月活动：[2026-12-08 · commit](https://github.com/thesysdev/openui/commit/3fc8310a284378ce19401d12e8a1ac746769f5e2)（网关文档更新）。Star 快照 21675，评估时间 2026-12-09T04:04:16Z。本次为文档复核，未安装或运行上游项目。

- [Official README](https://github.com/thesysdev/openui/blob/main/README.md)
- [Documentation](https://openui.com)
- [Agent Skill source](https://github.com/thesysdev/skills/tree/main/skills/openui)

## English

OpenUI is a framework-agnostic generative UI framework built around a compact, streaming-first language called OpenUI Lang. Your component library defines what the model may generate, prompts are generated from that library, and output is rendered progressively in React, Vue, Svelte, Angular, SwiftUI, and Jetpack Compose. `@openuidev/channels` compiles the same output into native, interactive messages for Slack, Teams, Discord, Telegram, and WhatsApp.

It supports AI tasks by letting models emit structured UI instead of plain text, restricted to registered components, and ships an Agent Skill so coding agents such as Claude Code, Codex, Cursor, and Copilot can scaffold, build, and debug generative UI apps.

### Features

- OpenUI Lang: a compact language for streamable structured UI; the README reports up to 67% fewer tokens than equivalent JSON.
- Built-in component libraries for charts, forms, tables, and layouts, usable or extendable.
- System prompts generated from the allowed component set, with typed contracts via Zod schemas.
- Streaming renderer updates the UI progressively; headless state and adapters are available.
- `@openuidev/channels` compiles output into native, in-place-updating cards for chat platforms.
- Packages cover React, Vue, Svelte, Angular, SwiftUI, Jetpack Compose, Python servers, and a CLI.

### Requirements

- Required: install the package for your framework (e.g. `npm install @openuidev/react-lang @openuidev/react-ui`) with Node.js/npm for the npx CLI; Python servers use `pip install openui-server`; SwiftUI uses Swift Package Manager and Compose uses Gradle. Bring your own model and generate the system prompt from the component library.
- Optional: chat platform integrations need that platform's credentials; `@openuidev/browser-bundle` for CDN/iframe embeds; A2UI, LangChain/LangGraph, and email packages are scenario-specific.
- Credentials: the framework itself needs none; configure credentials only for the chat platform or gateway you choose.

### Limitations

- The project states it has no official cryptocurrency or token; assets using the name are unaffiliated.
- Rendering requires the matching runtime per framework; chat messages require platform-side credentials.
- Token savings were measured with tiktoken (GPT-5 encoder) across seven scenarios; actual savings depend on output.
- Models must emit OpenUI Lang per the generated system prompt; malformed output is handled via the documented Agent Skill debugging flow.

### Getting started

1. Run `npx @openuidev/cli@latest create --name genui-chat-app` to scaffold an end-to-end app.
2. Or install only what you need, e.g. `npm install @openuidev/react-lang @openuidev/react-ui` or `npm install @openuidev/lang-core`.
3. Define a component library → generate a system prompt → send it to the model → stream OpenUI Lang → render progressively.
4. Optional: run `npx skills add thesysdev/skills --skill openui` to install the Agent Skill in your coding agent.

### Sources

Recent activity: [2026-12-08 · commit](https://github.com/thesysdev/openui/commit/3fc8310a284378ce19401d12e8a1ac746769f5e2) (gateway docs update). Star snapshot 21675, evaluated at 2026-12-09T04:04:16Z. Documentation review; the upstream project was not installed or run.

- [Official README](https://github.com/thesysdev/openui/blob/main/README.md)
- [Documentation](https://openui.com)
- [Agent Skill source](https://github.com/thesysdev/skills/tree/main/skills/openui)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/thesysdev/openui/commit/3fc8310a284378ce19401d12e8a1ac746769f5e2) (2026-12-08T19:33:29Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-09T04:04:16.869535Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "openui",
    "name": "OpenUI",
    "repository": "thesysdev/openui",
    "repo_node_id": "R_kgDONXs8_A",
    "category": "development",
    "summary": {
      "zh-CN": "跨框架生成式 UI 开发套件、CLI 与编码智能体技能，通过紧凑的 OpenUI Lang 让模型流式渲染前端组件与聊天平台交互卡片。",
      "en": "Framework-agnostic generative UI SDK, CLI, and Agent Skill streaming compact OpenUI Lang from LLMs into live React, Vue, Svelte, SwiftUI, Compose, and IM components."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-09T04:04:16.869535Z",
        "en": "2026-12-09T04:04:16.869535Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "生成式 UI 框架，用 OpenUI Lang 让模型流式输出可渲染界面，并提供编码代理技能。",
        "en": "A generative UI framework where models stream structured UI via OpenUI Lang, with an agent skill."
      },
      "source_url": "https://github.com/thesysdev/openui/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/thesysdev/openui/commit/3fc8310a284378ce19401d12e8a1ac746769f5e2",
        "occurred_at": "2026-12-08T19:33:29Z",
        "reviewed_at": "2026-12-09T04:04:16.869535Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/thesysdev/openui/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk",
        "python-sdk",
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "token-efficient-generative-ui-streaming",
        "schema-derived-llm-system-prompts",
        "multi-framework-ui-component-rendering",
        "chat-platform-interactive-card-compilation"
      ],
      "inputs": [
        "natural-language-prompt",
        "json-yaml",
        "text"
      ],
      "outputs": [
        "html-css",
        "source-code",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "browser",
        "ios",
        "android"
      ],
      "callable_entrypoint": "npx @openuidev/cli@latest create",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "thesysdev/openui",
    "repo_node_id": "R_kgDONXs8_A",
    "stargazers_count": 21675,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-09T04:04:16.869535Z",
    "source_url": "https://api.github.com/repos/thesysdev/openui"
  }
}
```

</details>
