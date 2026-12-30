# PageLM

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[CaviraOSS/PageLM](https://github.com/CaviraOSS/PageLM)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 2098 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343482Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T05:34:14.618574Z |

## 中文

PageLM（`CaviraOSS/PageLM`）受 NotebookLM 启发，是基于 Node.js、React 与 LangChain / LangGraph 构建的开源 AI 学习与教育平台，可将讲义、PDF、Word 文档、Markdown 笔记与视频字幕转化为交互式测验（Quiz）、闪卡（Flashcards）、结构化笔记、辩论练习与 AI 语音播客。

平台同时支持接入本地 Ollama 模型与 OpenAI、Anthropic、Google GenAI 等云端大模型接口，适合自托管构建围绕个人教材、课程资料与考试复习题库的伴学工作台。

### 主要功能

- **多格式学习资料解析与知识整理**：后端集成 `pdf-parse`、`pdf-lib`、`mammoth`、`docxtemplater`、`marked` 与 `youtube-transcript`，可导入 PDF、DOCX、Markdown 及 YouTube 字幕文本并切分索引。
- **交互式测验、闪卡、辩论与 ExamLab 工作台**：提供面向备考与主动回忆的服务模块（包括 `backend/src/services/quiz/index.ts`、`backend/src/services/debate/index.ts`、`backend/src/services/studio/index.ts` 与 `backend/src/agents/index.ts`），围绕上传资料生成练习题、闪卡与结构化笔记。
- **AI 学习播客与多后端语音合成**：通过 `backend/src/services/podcast/index.ts` 与 `backend/src/utils/tts/index.ts`（集成 `node-edge-tts`、`@google-cloud/text-to-speech`、`@google-cloud/speech` 与 `@speech-sdk/core`）将阅读材料合成为音频播客。
- **本地与云端多模型切换**：通过 `@langchain/ollama` 支持本地离线推理，也可配置 `@langchain/openai`、`@langchain/anthropic` 与 `@langchain/google-genai`，并使用 `@keyv/sqlite` 存储本地会话数据。

### 环境要求

- Node.js **>= 21.18.0**（见 `package.json` 的 `engines.node` 与 README 徽标），前端采用 React 18+ 与 TypeScript 5.0+。
- 本地运行大模型需预先启动 Ollama 服务，或通过 `.env`（参考 `.env.example`）配置所选云端大模型及语音服务的 API 密钥；仓库亦提供 `docker-compose.yml`、`setup.sh` 与 `setup.ps1`。

### 使用限制

- 仓库使用自定义的 `PageLM Community License`（见仓库根目录 `LICENSE.md`，GitHub API 识别为 `NOASSERTION`），商用或公开托管部署前需自行核对许可条款。
- 播客语音合成与部分在线语音/字幕能力在未配置本地替代后端时依赖网络连接或第三方云端语音 API（如 Edge TTS 或 Google Cloud Speech/TTS）。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 克隆仓库并参考 `.env.example` 配置模型与服务参数，可使用仓库提供的 `setup.sh`（Linux/macOS）、`setup.ps1`（Windows）或 `docker-compose.yml` 初始化环境。
2. 在满足 Node.js `>=21.18.0` 的环境中安装依赖，运行 `npm run dev` 启动开发服务，或执行 `npm run build` 与 `npm start`（运行 `node backend/dist/src/core/index.js`）启动编译后服务。
3. 在浏览器前端（入口 `frontend/src/main.tsx`）导入 PDF 或讲义材料，按需生成测验、闪卡、学习笔记或 AI 播客音频。

### 收录与来源

AI 时代任务可用性已依据官方 README、`package.json` 与前后端服务源码路径核对：可作为本地或自托管的教材解析、智能出题、闪卡制作与学习播客生成工作台。Star 为 2026-12-30T05:34:14.618574Z 的 GitHub API 快照（2098），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-26 · commit](https://github.com/CaviraOSS/PageLM/commit/99e57f9acc2706720151c6246496e2942fbdc53c)（`Merge pull request #186 from jperla/add-trustedrouter`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为复核窗口内的仓库维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/README.md)
- [包清单 / package.json](https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/package.json)
- [前端入口 / frontend/src/main.tsx](https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/frontend/src/main.tsx)
- [后端核心入口 / backend/src/core/index.ts](https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/backend/src/core/index.ts)
- [测验服务 / backend/src/services/quiz/index.ts](https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/backend/src/services/quiz/index.ts)
- [播客服务 / backend/src/services/podcast/index.ts](https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/backend/src/services/podcast/index.ts)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/CaviraOSS/PageLM)

## English

PageLM (`CaviraOSS/PageLM`) is an open-source AI-powered education and study platform inspired by NotebookLM, built with Node.js, React, TypeScript, and LangChain/LangGraph to turn study materials into interactive quizzes, flashcards, structured notes, debate exercises, and AI-narrated podcasts.

It supports both local inference via Ollama and cloud LLM providers (OpenAI, Anthropic, and Google GenAI), providing a self-hosted workspace for exam preparation and document-grounded active learning.

### Features

- **Multi-format study material ingestion**: Integrates `pdf-parse`, `pdf-lib`, `mammoth`, `docxtemplater`, `marked`, and `youtube-transcript` to parse PDFs, Word documents, Markdown notes, and YouTube transcripts.
- **Interactive quizzes, flashcards, debates, and studio workflows**: Ships dedicated backend modules (`backend/src/services/quiz/index.ts`, `backend/src/services/debate/index.ts`, `backend/src/services/studio/index.ts`, and `backend/src/agents/index.ts`) alongside ExamLab/study tools to generate practice questions and summaries from uploaded sources.
- **AI study podcast synthesis**: Converts study materials into spoken audio podcasts through `backend/src/services/podcast/index.ts` and `backend/src/utils/tts/index.ts` (`node-edge-tts`, `@google-cloud/text-to-speech`, `@google-cloud/speech`, and `@speech-sdk/core`).
- **Local Ollama and cloud LLM support**: Connects to local models via `@langchain/ollama` or cloud APIs via `@langchain/openai`, `@langchain/anthropic`, and `@langchain/google-genai`, backed by SQLite storage (`@keyv/sqlite`).

### Requirements

- Node.js **>= 21.18.0** (`engines.node` in `package.json`), with a React 18+ and TypeScript 5.0+ frontend/backend toolchain.
- Either a local Ollama instance or configured API credentials in `.env` (modeled on `.env.example`) for cloud LLM and speech services; `docker-compose.yml`, `setup.sh`, and `setup.ps1` are included for setup.

### Limitations

- Distributed under the custom `PageLM Community License` (`LICENSE.md`, reported as `NOASSERTION` by GitHub's license detector); review `LICENSE.md` before commercial or hosted multi-user deployment.
- Audio podcast synthesis and transcript fetching rely on network access or cloud speech providers (such as Edge TTS or Google Cloud Speech/TTS) unless local alternatives are configured.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Clone the repository, copy `.env.example` to `.env` to configure your Ollama endpoint or LLM/TTS API keys, or run `setup.sh` / `setup.ps1` / `docker-compose.yml`.
2. With Node.js `>=21.18.0`, install dependencies and start development mode via `npm run dev`, or build and launch the backend with `npm run build` followed by `npm start` (`node backend/dist/src/core/index.js`).
3. Open the React web interface (`frontend/src/main.tsx`), upload lecture notes or PDFs, and generate quizzes, flashcards, notes, or study podcasts.

### Review and sources

AI-era task usability was reviewed against the official README, `package.json`, and SHA-pinned service entrypoints for document-to-quiz, flashcard, debate, and podcast generation. The Star snapshot at 2026-12-30T05:34:14.618574Z records 2098 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-26 · commit](https://github.com/CaviraOSS/PageLM/commit/99e57f9acc2706720151c6246496e2942fbdc53c) (`Merge pull request #186 from jperla/add-trustedrouter`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/README.md)
- [包清单 / package.json](https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/package.json)
- [前端入口 / frontend/src/main.tsx](https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/frontend/src/main.tsx)
- [后端核心入口 / backend/src/core/index.ts](https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/backend/src/core/index.ts)
- [测验服务 / backend/src/services/quiz/index.ts](https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/backend/src/services/quiz/index.ts)
- [播客服务 / backend/src/services/podcast/index.ts](https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/backend/src/services/podcast/index.ts)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/CaviraOSS/PageLM)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343482Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "pagelm",
    "name": "PageLM",
    "repository": "CaviraOSS/PageLM",
    "repo_node_id": "R_kgDOPnawQQ",
    "category": "knowledge",
    "summary": {
      "zh-CN": "受 NotebookLM 启发的开源 AI 学习与教育平台（Node.js/React/LangChain），支持接入本地 Ollama 或云端大模型将 PDF、Word、Markdown 与视频字幕转化为交互式测验、闪卡、笔记、辩论练习与语音播客。",
      "en": "NotebookLM-inspired open-source AI study platform (Node.js/React/LangChain) supporting local Ollama and cloud LLMs to transform PDFs, DOCX, Markdown, and YouTube transcripts into quizzes, flashcards, notes, debates, and TTS podcasts."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343482Z",
        "en": "2026-12-30T05:34:22.343482Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "基于 LangChain/LangGraph 编排本地 Ollama 或云端 LLM 与 TTS 服务，把课程 PDF、文档与字幕自动转化为结构化笔记、交互测验、闪卡与学习播客。",
        "en": "Orchestrates local Ollama or cloud LLMs and TTS backends with LangChain/LangGraph to turn study PDFs, documents, and transcripts into interactive quizzes, flashcards, notes, debates, and audio podcasts."
      },
      "source_url": "https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/CaviraOSS/PageLM/commit/99e57f9acc2706720151c6246496e2942fbdc53c",
        "occurred_at": "2026-12-26T03:40:19Z",
        "reviewed_at": "2026-12-30T05:34:22.343482Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的主分支合并提交（Merge pull request #186 from jperla/add-trustedrouter），证明近三个日历月复核窗口内存在仓库维护活动，不代表实机运行验证。",
          "en": "Recorded commit merging pull request #186 (add-trustedrouter) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/README.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/package.json"
      },
      {
        "title": "前端入口 / frontend/src/main.tsx",
        "url": "https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/frontend/src/main.tsx"
      },
      {
        "title": "后端核心入口 / backend/src/core/index.ts",
        "url": "https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/backend/src/core/index.ts"
      },
      {
        "title": "测验服务 / backend/src/services/quiz/index.ts",
        "url": "https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/backend/src/services/quiz/index.ts"
      },
      {
        "title": "播客服务 / backend/src/services/podcast/index.ts",
        "url": "https://github.com/CaviraOSS/PageLM/blob/99e57f9acc2706720151c6246496e2942fbdc53c/backend/src/services/podcast/index.ts"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/CaviraOSS/PageLM"
      }
    ],
    "discovery": {
      "kind": "github_search",
      "query_id": "github_edu_discovery"
    },
    "ai_profile": {
      "subdomain": "ai-books-courses-atlases",
      "interfaces": [
        "web-ui",
        "http-api",
        "docker-service"
      ],
      "capabilities": [
        "study-material-to-quiz-generation",
        "flashcard-and-study-note-synthesis",
        "ai-study-podcast-tts-generation",
        "debate-and-exam-practice",
        "ollama-and-cloud-llm-study-workspace"
      ],
      "inputs": [
        "pdf-document",
        "office-doc-ppt-xlsx",
        "markdown",
        "url-webpage",
        "natural-language-prompt"
      ],
      "outputs": [
        "text",
        "markdown",
        "audio",
        "html-css"
      ],
      "platforms": [
        "cross-platform",
        "browser",
        "docker"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "CaviraOSS/PageLM",
    "repo_node_id": "R_kgDOPnawQQ",
    "stargazers_count": 2098,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/CaviraOSS/PageLM"
  }
}
```

</details>
