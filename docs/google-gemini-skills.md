# Gemini API Skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6634 |
| 评估时间 / Evaluated at | 2026-12-19T04:00:14.485769Z |

## 中文

Gemini API Skills 是面向 Gemini API、SDK 与模型交互的 skills 库。它用轻量技能为智能体补充上下文，弥补语言模型知识截止时间与最新 SDK、最佳实践之间的差距。

官方评测显示，加入该 skill 后智能体按最佳实践生成正确 API 代码的比例提升至 Gemini 3 Flash 87%、Gemini 3.1 Pro 96%。它帮助 AI 完成与 Gemini API 相关的开发任务。

### 主要功能

- `gemini-api-dev`：用 Interactions API 与 Decisions API 构建应用，覆盖文本生成、多轮对话、流式输出、函数调用、结构化输出、图像/音乐/音频生成与转写、TTS、managed agents、Deep Research，并提供 Python 与 TypeScript SDK 指引。
- `gemini-api-cli`：通过 `gemini-api` 在 shell 调用 Gemini API，覆盖文本与媒体生成、文件与 YouTube 分析、转写、Deep Research 及 `--jq`/`--body` 脚本。
- `gemini-embeddings-rag`：用 Gemini embeddings 与 File Search 构建 RAG，覆盖向量存储、元数据过滤与引用。
- `gemini-live-api-dev` 与 `gemini-omni-flash-api`：实时双向音视频、视频生成与编辑；`genie-4-live-world`：实时交互式 3D/视频世界生成。

### 环境要求

- 必需：一个受支持的 AI 编码助手或 CLI 来安装并使用 skills，README 给出多种任选方式：Vercel skills CLI、Context7 skills CLI、Antigravity（含 AGY CLI）、Claude Code、Cursor、OpenAI Codex。
- 凭据：安装 skill 本身不需要 API 密钥；实际调用 Gemini API 时须按 Gemini API 另行配置凭据，README 未列出具体变量名，不在此假定。
- 可选：各 skill 对应特定模型或 API（如 gemini-live-1、gemini-embedding-2 等），按所用功能选用，基础安装不自动包含全部模型能力。

### 使用限制

- README 声明这不是 Google 官方支持的产品，也不纳入 Google 开源软件漏洞奖励计划。
- `vertex-ai-api-dev` 已迁移到 google/skills 仓库。
- skills 通过补充上下文缓解知识差距，并不保证消除模型错误；评测数据来自官方博客。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 按 README Installation 选择一种方式安装，例如 `npx skills add google-gemini/gemini-skills --list` 浏览，或 `npx skills add google-gemini/gemini-skills --skill gemini-api-dev` 安装指定 skill。
2. 按所用助手配置 Gemini API 凭据后，让智能体调用相应 skill 完成 API 代码或 RAG 等任务。
3. 参考 [官方文档](https://aistudio.google.com/docs/coding-agents.md) 配置编码助手与 Gemini API MCP、Skills。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-19T04:00:14.485769Z 的快照，总 Star 达到 ≥1000 条件。

近期活动：[2026-12-18 · commit](https://github.com/google-gemini/gemini-skills/commit/f4f25e3c8b55af599231b0a00f97dfd56d031cb2)，加入 gemini-helium skill，位于复核窗口内。

本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

- [Official README](https://github.com/google-gemini/gemini-skills/blob/main/README.md)

## English

Gemini API Skills is a library of skills for the Gemini API, SDK and model interactions. It adds lightweight context to agents, closing the gap between a model's training cutoff and newer SDKs and best practices.

Official evaluations report that adding the skill raised correct, best-practice API code generation to 87% with Gemini 3 Flash and 96% with Gemini 3.1 Pro. It helps AI complete Gemini API development tasks.

### Features

- `gemini-api-dev`: build apps with the Interactions and Decisions APIs, covering text, chat, streaming, function calling, structured output, image/music/audio generation and transcription, TTS, managed agents, Deep Research, and Python/TypeScript SDKs.
- `gemini-api-cli`: call the Gemini API from the shell via `gemini-api`, covering text and media generation, file and YouTube analysis, transcription, Deep Research, and `--jq`/`--body` scripting.
- `gemini-embeddings-rag`: RAG with Gemini embeddings and File Search, covering vector stores, metadata filters, and citations.
- `gemini-live-api-dev` and `gemini-omni-flash-api`: real-time bidirectional audio/video and video generation/editing; `genie-4-live-world`: real-time interactive 3D/video world generation.

### Requirements

- Required: a supported coding assistant or CLI to install and use skills. The README offers interchangeable options: Vercel skills CLI, Context7 skills CLI, Antigravity (including AGY CLI), Claude Code, Cursor, and OpenAI Codex.
- Credentials: installing a skill needs no API key; actually calling the Gemini API requires separate credentials per the Gemini API. The README lists no specific variable names, so none are assumed here.
- Optional: each skill targets specific models or APIs (e.g. gemini-live-1, gemini-embedding-2); basic installation does not automatically include every model capability.

### Limitations

- The README states this is not an officially supported Google product and is not eligible for the Google Open Source Software Vulnerability Rewards Program.
- The `vertex-ai-api-dev` skill has moved to the google/skills repository.
- Skills mitigate the knowledge gap by adding context but do not guarantee error-free output; evaluation figures come from the official blog.
- This is a documentation review; the upstream project was not installed or run.

### Getting started

1. Follow README Installation to pick a method, e.g. `npx skills add google-gemini/gemini-skills --list` to browse, or `npx skills add google-gemini/gemini-skills --skill gemini-api-dev` to install one skill.
2. Configure Gemini API credentials for your assistant, then have the agent invoke the relevant skill for API code, RAG, and other tasks.
3. Refer to the [official docs](https://aistudio.google.com/docs/coding-agents.md) for setting up coding agents with Gemini API MCP and Skills.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-19T04:00:14.485769Z meets the total-Star threshold of 1,000.

Recent activity: [2026-12-18 · commit](https://github.com/google-gemini/gemini-skills/commit/f4f25e3c8b55af599231b0a00f97dfd56d031cb2), adding the gemini-helium skill, within the review window.

This is a documentation review; the upstream project was not installed or run. Licensing is not an admission criterion.

- [Official README](https://github.com/google-gemini/gemini-skills/blob/main/README.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/google-gemini/gemini-skills/commit/f4f25e3c8b55af599231b0a00f97dfd56d031cb2) (2026-12-18T16:38:38Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-19T04:00:14.485769Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "google-gemini-skills",
    "name": "Gemini API Skills",
    "repository": "google-gemini/gemini-skills",
    "repo_node_id": "R_kgDORJyZjA",
    "category": "development",
    "summary": {
      "zh-CN": "面向编程智能体的 Gemini API 技能库（含 gemini-api CLI 指引），辅助编写最新 SDK、向量 RAG 与实时音视频交互代码。",
      "en": "Agent skill library and gemini-api CLI workflows guiding coding assistants on current Gemini Python/TypeScript SDKs, embeddings RAG, and Live multimodal APIs."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-19T04:00:14.485769Z",
        "en": "2026-12-19T04:00:14.485769Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向 Gemini API、SDK 与模型交互的 skills 库，帮助智能体按最佳实践生成正确的 API 代码。",
        "en": "A library of skills for the Gemini API, SDK and model interactions that helps agents generate correct API code."
      },
      "source_url": "https://github.com/google-gemini/gemini-skills/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-gemini/gemini-skills/commit/f4f25e3c8b55af599231b0a00f97dfd56d031cb2",
        "occurred_at": "2026-12-18T16:38:38Z",
        "reviewed_at": "2026-12-19T04:00:14.485769Z",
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
        "url": "https://github.com/google-gemini/gemini-skills/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "gemini-sdk-code-generation",
        "gemini-api-shell-invocation",
        "embeddings-file-search-rag",
        "realtime-live-audio-video-api",
        "interactive-world-generation-guidance"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code"
      ],
      "outputs": [
        "source-code",
        "json-yaml",
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx skills add google-gemini/gemini-skills --skill gemini-api-dev",
      "constraints": [
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "full_name": "google-gemini/gemini-skills",
    "repo_node_id": "R_kgDORJyZjA",
    "stargazers_count": 6634,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-19T04:00:14.485769Z",
    "source_url": "https://api.github.com/repos/google-gemini/gemini-skills"
  }
}
```

</details>
