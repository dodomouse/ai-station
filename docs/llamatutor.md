# Llama Tutor

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Nutlope/llamatutor](https://github.com/Nutlope/llamatutor)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 2056 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343540Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T05:34:14.618574Z |

## 中文

`Llama Tutor`（`Nutlope/llamatutor`）是基于 Next.js App Router、Together AI（Meta Llama 3.1 70B）与 Exa 网页搜索 API 构建的 AI 私人导师 Web 应用，针对用户输入的任意学习主题实时检索网页来源并展开对话式分步辅导。

学习者与开发教学原型智能体或教育 Web 应用的工程师，可复用或自托管 `Llama Tutor` 的检索增强教学工作流：通过 Exa 搜索主题资料、使用 `@mozilla/readability` 与 `jsdom` 提取网页正文上下文，再驱动大模型以流式 Markdown 交互开展个性化讲解。

### 主要功能

- **结合实时搜索的个性化主题辅导**：输入想学习的知识点后，利用 `exa-js` 搜索外部参考网页并结合 `@mozilla/readability` 提取可读正文，辅助 Llama 3.1 70B 生成有上下文依据的对话式教学内容。
- **流式对话与 Markdown 教学渲染**：基于 Next.js App Router、Tailwind CSS、`eventsource-parser` 与 `react-markdown` 构建流式问答界面，并使用 `llama3-tokenizer-js` 处理分词计数。
- **可观测性与限流架构参考**：集成 Helicone 进行 LLM 调用可观测性追踪、`next-plausible` 站点分析，并在 `package.json` 中引入 `@upstash/redis` 与 `@upstash/ratelimit` 支撑接口限流。

### 环境要求

- 本地开发与部署需要 Node.js 环境（`package.json` 开发依赖指向 `@types/node` `^20`，使用 Next.js `16.3.8` 与 React `19.2.9`）。
- 需参照仓库 `.example.env` 创建 `.env`，并配置 Together AI（模型推理）、Exa（搜索检索）与 Helicone（可观测性）等外部服务的 API Key。

### 使用限制

- 强依赖 Together AI、Exa 等云端 API 服务，不支持脱离网络的纯本地离线推理，且大模型与检索生成内容仍需学习者交叉核对事实准确性。
- 上游仓库根目录未提供显式开源许可证文件（GitHub API `license` 为空）；按现行目录规则，许可不作为准入条件，商业或二次分发前请自行确认上游授权边界。
- 本次为文档复核，未安装或运行上游项目。PR 仅作为窗口内活动证据，不代表变更已合并。许可不作为本次准入条件。

### 开始使用

1. 克隆 `Nutlope/llamatutor` 仓库，复制 `.example.env` 为 `.env`，填入 Together AI、Exa 与 Helicone 账号的 API Key。
2. 执行 `npm install` 安装依赖，并运行 `npm run dev` 启动本地 Next.js 开发服务器（生产构建使用 `npm run build` 与 `npm run start`）。
3. 在浏览器打开本地地址或访问 [llamatutor.com](https://llamatutor.com)，输入学习主题开始检索增强的对话式学习。

### 收录与来源

AI 任务用途已依据官方 `README.md`、`package.json` 及顶层工程结构核对。Star 为 2026-12-30T05:34:14.618574Z 的 GitHub API 快照（2056），达到总量 ≥ 1,000 条件。

近期活动：[2026-10-23 · Commit e29ac56](https://github.com/Nutlope/llamatutor/commit/e29ac56679d60140b451466b2b17151cb000d88a)（合并 Next.js 16.3.8 安全升级 PR #21）及 [2026-12-10 · PR #22](https://github.com/Nutlope/llamatutor/pull/22)。

本次为文档复核，未安装或运行上游项目。PR 仅作为活动证据，不代表变更已合并。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/Nutlope/llamatutor/blob/e29ac56679d60140b451466b2b17151cb000d88a/README.md)
- [包清单 / package.json](https://github.com/Nutlope/llamatutor/blob/e29ac56679d60140b451466b2b17151cb000d88a/package.json)
- [代理中间件源码 / proxy.ts](https://github.com/Nutlope/llamatutor/blob/e29ac56679d60140b451466b2b17151cb000d88a/proxy.ts)
- [官方网站 / Official website](https://llamatutor.com)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/Nutlope/llamatutor)

## English

`Llama Tutor` (`Nutlope/llamatutor`) is a Next.js App Router web application that acts as a personal AI tutor powered by Meta Llama 3.1 70B on Together AI and real-time web retrieval via Exa.

Learners and developers prototyping search-grounded educational chat applications can deploy or adapt `Llama Tutor` to fetch topic sources with `exa-js`, extract clean article bodies via `@mozilla/readability` and `jsdom`, and stream interactive Markdown lessons tailored to a user's prompt.

### Features

- **Search-grounded personal tutoring**: Combines `exa-js` web search with `jsdom` and `@mozilla/readability` content extraction so Llama 3.1 70B tutoring sessions incorporate live web context on the requested subject.
- **Streaming Next.js chat workspace**: Built with Next.js App Router (`next` `16.3.8`), Tailwind CSS, `eventsource-parser`, `react-markdown`, and `llama3-tokenizer-js` for responsive conversational lessons.
- **Observability and rate-limiting stack**: Integrates Helicone for LLM request observability, Plausible (`next-plausible`) for analytics, and Upstash Redis rate limiting (`@upstash/redis`, `@upstash/ratelimit`).

### Requirements

- Node.js 20+ development runtime (`@types/node` `^20` in `package.json`) to build and run the Next.js TypeScript web app.
- API keys configured in `.env` (modeled on `.example.env`) for Together AI, Exa, and Helicone.

### Limitations

- Requires active external cloud API accounts (Together AI, Exa, Helicone) and does not provide offline local model execution; learners should verify LLM-generated explanations against primary references.
- The upstream repository does not currently include an SPDX `LICENSE` file in its root (`license_spdx: null`); licensing is not a catalog admission criterion, so verify upstream permissions before redistribution.
- This is a documentation review; the upstream software was not installed or run. A PR establishes repository activity only, not a merged change. Licensing is not an admission criterion.

### Getting started

1. Clone `Nutlope/llamatutor`, copy `.example.env` to `.env`, and add your Together AI, Exa, and Helicone API keys.
2. Run `npm install` followed by `npm run dev` to start the local Next.js development server (or `npm run build` and `npm run start` for production).
3. Open the local web UI in a browser (or visit [llamatutor.com](https://llamatutor.com)) and enter a topic to start an interactive tutoring session.

### Review and sources

The tutoring stack, dependencies, and setup steps were reviewed against `README.md`, `package.json`, and `proxy.ts`. The Star snapshot at 2026-12-30T05:34:14.618574Z records 2056 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-10-23 · Commit e29ac56](https://github.com/Nutlope/llamatutor/commit/e29ac56679d60140b451466b2b17151cb000d88a) (merged PR #21 upgrading Next.js to 16.3.8) and [2026-12-10 · PR #22](https://github.com/Nutlope/llamatutor/pull/22).

This is a documentation review; the upstream software was not installed or run. A PR establishes activity only, not a merged change. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/Nutlope/llamatutor/blob/e29ac56679d60140b451466b2b17151cb000d88a/README.md)
- [包清单 / package.json](https://github.com/Nutlope/llamatutor/blob/e29ac56679d60140b451466b2b17151cb000d88a/package.json)
- [代理中间件源码 / proxy.ts](https://github.com/Nutlope/llamatutor/blob/e29ac56679d60140b451466b2b17151cb000d88a/proxy.ts)
- [官方网站 / Official website](https://llamatutor.com)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/Nutlope/llamatutor)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343540Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "llamatutor",
    "name": "Llama Tutor",
    "repository": "Nutlope/llamatutor",
    "repo_node_id": "R_kgDOMYSMaw",
    "category": "knowledge",
    "summary": {
      "zh-CN": "基于 Next.js、Together AI（Llama 3.1 70B）与 Exa 实时网页检索构建的 AI 私人导师 Web 应用，支持网页正文提取与流式 Markdown 个性化问答辅导。",
      "en": "Next.js AI personal tutor web app powered by Meta Llama 3.1 70B on Together AI and Exa search with webpage Readability extraction and streaming Markdown conversational lessons."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343540Z",
        "en": "2026-12-30T05:34:22.343540Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "整合 Exa 搜索、Mozilla Readability 正文抽取与 Llama 3.1 70B 流式推理实现个性化学科辅导，可直接自托管或作为教育检索对话应用模板复用。",
        "en": "Combines Exa web search, Mozilla Readability extraction, and Together AI Llama 3.1 70B streaming inference into a reusable search-grounded personal tutoring workspace."
      },
      "source_url": "https://github.com/Nutlope/llamatutor/blob/e29ac56679d60140b451466b2b17151cb000d88a/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Nutlope/llamatutor/commit/e29ac56679d60140b451466b2b17151cb000d88a",
        "occurred_at": "2026-10-23T16:41:48Z",
        "reviewed_at": "2026-12-30T05:34:22.343540Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "默认分支合并升级 Next.js 16.3.8 的安全更新 PR #21，位于近 3 个日历月复核窗口内。",
          "en": "Default-branch merge commit for PR #21 upgrading Next.js to 16.3.8 within the three-calendar-month review window."
        }
      },
      {
        "type": "pr",
        "url": "https://github.com/Nutlope/llamatutor/pull/22",
        "occurred_at": "2026-12-10T12:52:32Z",
        "reviewed_at": "2026-12-30T05:34:22.343540Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的 PR #22 更新活动，作为近 3 个日历月窗口内的补充活动记录，不代表变更已合并。",
          "en": "Recorded GitHub PR #22 update within the three-calendar-month review window; establishes repository activity without implying a merged change."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/Nutlope/llamatutor/blob/e29ac56679d60140b451466b2b17151cb000d88a/README.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/Nutlope/llamatutor/blob/e29ac56679d60140b451466b2b17151cb000d88a/package.json"
      },
      {
        "title": "代理中间件源码 / proxy.ts",
        "url": "https://github.com/Nutlope/llamatutor/blob/e29ac56679d60140b451466b2b17151cb000d88a/proxy.ts"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://llamatutor.com"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/Nutlope/llamatutor"
      }
    ],
    "discovery": {
      "kind": "github_search",
      "query_id": "github_edu_discovery"
    },
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "personalized-topic-tutoring",
        "web-search-grounded-explanations",
        "webpage-readability-extraction",
        "streaming-markdown-lesson-chat"
      ],
      "inputs": [
        "natural-language-prompt",
        "url-webpage"
      ],
      "outputs": [
        "markdown",
        "text"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-api-key",
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "Nutlope/llamatutor",
    "repo_node_id": "R_kgDOMYSMaw",
    "stargazers_count": 2056,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/Nutlope/llamatutor"
  }
}
```

</details>
