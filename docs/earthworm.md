# Earthworm

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[cuixueshe/earthworm](https://github.com/cuixueshe/earthworm)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 知识与学习 / Knowledge and learning |
| 状态 / Status | 已收录 / Included |
| Star | 11388 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343512Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T05:34:14.618574Z |

## 中文

Earthworm（`cuixueshe/earthworm`，AGPL-3.0 许可）是围绕“整句输入、连词成句、翻译默写与主动回忆”设计的开源英语学习全栈 Web 应用，帮助认识零散单词的学习者通过闯关打字方式训练完整英语句子输出。

项目采用 `pnpm` Workspace 单仓架构（`apps/` 与 `packages/`），包含前端客户端、后端 API、数据库模式与课程包导入脚本，支持通过 Docker Compose 在本地自托管部署并导入自定义英语句型课程包进行刻意练习。

### 主要功能

- **整句打字与翻译默写闯关**：以完整英语句子为核心练习单元，结合译文提示、键盘整句输入与基础重复复习，强化英语造句与语序记忆。
- **前后端分离单仓与课程入库脚本**：在 `pnpm` Workspace 中拆分 `client`、`api`、`@earthworm/schema`、`@earthworm/db` 与 `@earthworm/xingrong-courses`，支持通过 `pnpm db:init` 与 `pnpm db:upload` 初始化数据库并导入文本句子课程包。
- **Docker Compose 本地基础服务编排**：仓库内置 `docker-compose.yml` 与 `logto_db_init_data.zip`，封装自托管所需的 PostgreSQL、Redis 与 Logto 认证数据库初始化流程。

### 环境要求

- Node.js（仓库含 `.node-version`）与 `pnpm`（`package.json` 指定 `packageManager` 为 `pnpm@9.3.0`）。
- 本地自托管依赖 **Docker / Docker Compose** 以启动配套的 PostgreSQL、Redis 与 Logto 身份认证服务。

### 使用限制

- 上游 README 明确区分本开源仓库（`cuixueshe/earthworm`，AGPL-3.0 自托管原型）与同一团队独立重写的商业托管平台 **句乐部（Julebu，`julebu.co` / `julebu.ai`）**：本开源仓库仅包含整句翻译打字练习、基础文本句子包、手动课程配置与基础重复；README 对比表中列出的音素级口语评测、视频单句循环、B 站/YouTube/OCR 课程编辑器、FSRS 间隔重复与内置 AI 导师属于商业版 Julebu，不在本开源仓库内。
- 自托管流程需要同时配置并启动 Docker、PostgreSQL、Redis 与 Logto，相比纯静态前端单词工具部署步骤更多。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 克隆仓库并安装指定版本 `pnpm`，运行 `pnpm install` 安装 Workspace 依赖，随后执行 `pnpm docker:start`（`docker-compose up -d`）启动 PostgreSQL、Redis 与 Logto 容器。
2. 按官方 [`README.zh-CN.md`](https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/README.zh-CN.md) 或 [`README.md`](https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/README.md) 配置环境变量，运行 `pnpm db:init` 与 `pnpm db:upload` 初始化表结构并写入句子课程数据。
3. 分别运行 `pnpm dev:serve` 与 `pnpm dev:client` 启动后端 API 与前端练习界面，在浏览器中开始整句拼写与默写训练。

### 收录与来源

AI 时代任务可用性已依据官方中英文 README 与 `package.json` 核对：可作为自托管英语整句默写与主动回忆训练环境，配合智能体整理的文本句型包导入数据库开展针对性句法输出练习。Star 为 2026-12-30T05:34:14.618574Z 的 GitHub API 快照（11388），满足总 Star ≥ 1,000 条件。

近期活动：[2026-11-30 · commit](https://github.com/cuixueshe/earthworm/commit/46fbdb2b8bf388c3f6020d9aeffef28da1d86493)（`docs(readme): upgrade Julebu bridge, align Pro/Pro+ tiers & add UTM t…`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为复核窗口内的仓库维护活动证据（按现行标准文档更新计入活动），不代表实机运行验证。许可不作为本次准入条件（上游采用 AGPL-3.0 许可）。

- [官方英文 README / Official README](https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/README.md)
- [官方中文 README / Chinese README](https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/README.zh-CN.md)
- [包清单 / package.json](https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/package.json)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/cuixueshe/earthworm)

## English

Earthworm (`cuixueshe/earthworm`, AGPL-3.0) is an open-source full-stack English-learning web application centered on active whole-sentence typing, translation drills, dictation, and active recall—helping learners move beyond isolated word recognition to typing complete English sentences in a game-like practice flow.

Organized as a `pnpm` workspace monorepo (`apps/` and `packages/`), it ships the web client, API server, database schema, and course-upload scripts together with a Docker Compose stack for self-hosting.

### Features

- **Whole-sentence typing and translation drills**: Practices complete English sentence construction through prompt-driven typing, dictation, and basic repetition.
- **Full-stack `pnpm` monorepo with course upload scripts**: Separates `client`, `api`, `@earthworm/schema`, `@earthworm/db`, and `@earthworm/xingrong-courses`, providing `pnpm db:init` and `pnpm db:upload` scripts to initialize schemas and load text sentence packs.
- **Docker Compose backing infrastructure**: Includes `docker-compose.yml` and `logto_db_init_data.zip` to spin up PostgreSQL, Redis, and Logto authentication services locally.

### Requirements

- Node.js (pinned via `.node-version`) and `pnpm` (`pnpm@9.3.0` declared in `package.json`).
- **Docker / Docker Compose** to run the required PostgreSQL, Redis, and Logto backing containers for self-hosting.

### Limitations

- The upstream README explicitly distinguishes this open-source repository (`cuixueshe/earthworm`, an `AGPL-3.0` self-hosted prototype offering whole-sentence typing/translation drills, basic text sentence packs, manual course setup, and basic repetition) from **Julebu** (`julebu.co` / `julebu.ai`), an independently rewritten proprietary commercial platform by the same team; features listed for Julebu (such as phoneme-level speaking evaluation, video/audio slicing, Bilibili/YouTube/OCR course import, FSRS scheduling, dependency trees, and the in-context AI tutor) are proprietary to Julebu and not part of this repository.
- Self-hosting requires provisioning PostgreSQL, Redis, and Logto via Docker rather than opening a standalone static webpage.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Clone the repository, install workspace dependencies with `pnpm install`, and launch backing containers via `pnpm docker:start` (`docker-compose up -d`).
2. Follow [`README.md`](https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/README.md) or [`README.zh-CN.md`](https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/README.zh-CN.md) to configure environment variables, then initialize the database and seed course packs with `pnpm db:init` and `pnpm db:upload`.
3. Start the API backend (`pnpm dev:serve`) and web client (`pnpm dev:client`) to practice whole-sentence typing drills in the browser.

### Review and sources

AI-era task usability was reviewed against the official English and Chinese READMEs and `package.json`: learners and AI study workflows can prepare structured English sentence packs and load them into a self-hosted Earthworm instance for active whole-sentence typing and recall drills. The Star snapshot at 2026-12-30T05:34:14.618574Z records 11388 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-11-30 · commit](https://github.com/cuixueshe/earthworm/commit/46fbdb2b8bf388c3f6020d9aeffef28da1d86493) (`docs(readme): upgrade Julebu bridge, align Pro/Pro+ tiers & add UTM t…`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only (documentation updates qualify under the current policy), not runtime validation. Licensing is not an admission criterion (upstream uses AGPL-3.0).

- [官方英文 README / Official README](https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/README.md)
- [官方中文 README / Chinese README](https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/README.zh-CN.md)
- [包清单 / package.json](https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/package.json)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/cuixueshe/earthworm)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343512Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "earthworm",
    "name": "Earthworm",
    "repository": "cuixueshe/earthworm",
    "repo_node_id": "R_kgDOLDZbdg",
    "category": "knowledge",
    "summary": {
      "zh-CN": "围绕整句打字、翻译默写与主动回忆设计的 AGPL-3.0 开源英语学习全栈 Web 应用，提供 pnpm 前后端单仓、句子课程包数据库导入脚本与基于 Docker Compose（PostgreSQL/Redis/Logto）的自托管部署。",
      "en": "AGPL-3.0 open-source English-learning web app built around active whole-sentence typing, translation drills, and recall, shipping a pnpm full-stack monorepo with sentence-pack upload scripts and Docker Compose self-hosting."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343512Z",
        "en": "2026-12-30T05:34:22.343512Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "支持通过数据库初始化与课程上传脚本导入结构化文本句型包，可与智能体生成的英语例句和翻译练习材料配合构建自托管整句默写训练环境。",
        "en": "Provides database initialization and course-upload scripts for structured text sentence packs, enabling AI study workflows to feed generated sentence drills into a self-hosted whole-sentence typing trainer."
      },
      "source_url": "https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/cuixueshe/earthworm/commit/46fbdb2b8bf388c3f6020d9aeffef28da1d86493",
        "occurred_at": "2026-11-30T08:22:12Z",
        "reviewed_at": "2026-12-30T05:34:22.343512Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的 README 文档更新提交，证明近三个日历月复核窗口内存在仓库活动（现行标准允许文档更新计入活动），不代表实机运行验证。",
          "en": "Recorded README documentation commit establishes repository activity within the three-calendar-month review window (documentation commits qualify under current policy); it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方英文 README / Official README",
        "url": "https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/README.md"
      },
      {
        "title": "官方中文 README / Chinese README",
        "url": "https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/README.zh-CN.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/cuixueshe/earthworm/blob/46fbdb2b8bf388c3f6020d9aeffef28da1d86493/package.json"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/cuixueshe/earthworm"
      }
    ],
    "discovery": {
      "kind": "github_search",
      "query_id": "github_edu_discovery"
    },
    "ai_profile": {
      "subdomain": "personal-productivity-utilities",
      "interfaces": [
        "web-ui",
        "http-api",
        "docker-service"
      ],
      "capabilities": [
        "english-whole-sentence-typing-practice",
        "translation-and-dictation-drills",
        "active-recall-sentence-repetition",
        "self-hosted-sentence-course-upload"
      ],
      "inputs": [
        "text",
        "sql-tabular-data"
      ],
      "outputs": [
        "text",
        "html-css"
      ],
      "platforms": [
        "browser",
        "docker",
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-docker",
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "cuixueshe/earthworm",
    "repo_node_id": "R_kgDOLDZbdg",
    "stargazers_count": 11388,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/cuixueshe/earthworm"
  }
}
```

</details>
