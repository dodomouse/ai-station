# Elasticsearch

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[elastic/elasticsearch](https://github.com/elastic/elasticsearch)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 79257 |
| 评估时间 / Evaluated at | 2026-12-10T04:00:24.758490Z |

## 中文

Elasticsearch 是分布式搜索与分析引擎、可扩展数据存储与向量数据库，针对生产规模的海量数据做近实时搜索与相关性排序，也是 Elastic Stack 的基础。它支持向量检索、全文检索、日志、指标、APM 与安全日志，并可集成生成式 AI 应用。

它帮助 AI 完成检索增强生成（RAG）与向量检索等任务：把文档写入索引后，通过 REST API 或客户端进行语义/关键词查询，为智能体提供知识检索能力。

### 主要功能

- 检索与分析：对海量数据集做近实时搜索；提供全文检索、向量搜索、日志、指标、应用性能监控（APM）与安全日志等能力。
- RAG 与生成式 AI：README 明确列出 RAG 与向量搜索用例，可作为生成式 AI 应用的检索后端。
- 数据写入与查询：通过 REST API 提交 JSON 文档，用 `_bulk` 以 NDJSON 批量写入；使用 `_search` 查询，并在 Kibana 的 Dev Tools 与 Discover 中交互探索和构建可视化。
- 本地与生产部署：可用 `start-local` 脚本在 Docker 中同时启动 Elasticsearch 与 Kibana；生产可用 Elastic Cloud 托管或自行下载安装。
- 客户端与源码：提供多种语言客户端与 REST API；源码用 Gradle 构建，可用 `./gradlew localDistro` 生成本地发行包。

### 环境要求

- 本地开发/测试必需：Docker Desktop；Windows 上还需 WSL。`start-local` 脚本会创建 `elastic-start-local` 目录并用 Docker 启动 Elasticsearch 与 Kibana。
- 生产环境：选择 Elastic Cloud 托管部署，或从 elastic.co 下载并安装自管集群；升级按官方升级文档操作。
- 凭据：本地脚本为 `elastic` 用户生成随机密码并存入 `.env`，同时生成 `ES_LOCAL_API_KEY`；用 API Key 或基本认证连接客户端。
- 可选：`start-local` 附带一个月试用许可证（含全部功能），期满后回退到免费开源的 Basic；可用 curl 或任意语言客户端，Kibana 为可选组件。

### 使用限制

- `start-local` 仅用于本地开发与测试，README 明确警告不可用于生产：禁用 HTTPS、使用基本认证、仅通过 localhost 访问。
- 一个月试用期满后许可证回退为 Basic 免费版，功能按订阅层级区分。
- 向量检索与 RAG 需要按用例准备数据与索引；README 的示例引导位于独立的 elasticsearch-labs 仓库。
- 从源码构建需要 Gradle，并需按目标平台运行对应 assemble 任务。

### 开始使用

1. 本地测试：安装 Docker Desktop（Windows 需 WSL），运行 `curl -fsSL https://elastic.co/start-local | sh`。
2. 从生成的 `.env` 读取 elastic 用户密码与 `ES_LOCAL_API_KEY`；Elasticsearch 在 http://localhost:9200，Kibana 在 http://localhost:5601。
3. 用 curl 或语言客户端创建索引、写入文档并执行搜索；也可在 Kibana 的 Dev Tools 与 Discover 中操作。
4. 生产用途改用 Elastic Cloud 或自管安装，并按官方升级文档维护版本。

### 收录与来源

AI 任务用途（RAG、向量检索）、功能、环境与限制依据官方 README 核对。Star 为 2026-12-10T04:00:24Z 的 GitHub API 快照（79257），达到总量 ≥1,000 条件；近 1 个日历月 Star 净增缺少基线，未作为依据。

近期活动：[2026-12-10 · commit](https://github.com/elastic/elasticsearch/commit/26cb794acc57d3c86649348ee43fd3506c9871c7)。

本次为文档复核，未安装或运行上游项目；上述提交只证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/elastic/elasticsearch/blob/main/README.asciidoc)
- [Reference documentation](https://www.elastic.co/guide/en/elasticsearch/reference/current/index.html)
- [Elasticsearch labs](https://github.com/elastic/elasticsearch-labs)

## English

Elasticsearch is a distributed search and analytics engine, scalable data store, and vector database optimized for speed and relevance on production-scale workloads; it is the foundation of the Elastic Stack. It supports vector search, full-text search, logs, metrics, APM, and security logs, and integrates with generative AI applications.

It helps AI complete tasks such as retrieval-augmented generation (RAG) and vector search: after documents are indexed, REST APIs or clients run semantic and keyword queries to give agents a knowledge-retrieval backend.

### Features

- Search and analytics: near real-time search over massive datasets, with full-text search, vector search, logs, metrics, application performance monitoring, and security logs.
- RAG and generative AI: the README explicitly lists RAG and vector search use cases, allowing Elasticsearch to serve as the retrieval backend for generative AI apps.
- Data ingestion and querying: submit JSON documents through REST APIs, bulk-load NDJSON with `_bulk`, query with `_search`, and explore interactively in Kibana's Dev Tools and Discover.
- Local and production deployment: the `start-local` script starts Elasticsearch and Kibana together in Docker; for production use Elastic Cloud or a self-managed download.
- Clients and source: multiple language clients and a REST API are available; the source builds with Gradle, and `./gradlew localDistro` produces a local distribution.

### Requirements

- Required for local development/testing: Docker Desktop, plus WSL on Windows. The `start-local` script creates an `elastic-start-local` folder and starts Elasticsearch and Kibana with Docker.
- Production: choose a managed Elastic Cloud deployment or download and install a self-managed cluster from elastic.co; upgrades follow the official upgrade documentation.
- Credentials: the local script generates a random password for the `elastic` user in `.env` and an `ES_LOCAL_API_KEY`; connect clients with the API key or basic authentication.
- Optional: `start-local` ships a one-month trial license with all features, after which it reverts to the free and open Basic license; curl or any language client works, and Kibana is optional.

### Limitations

- `start-local` is for local development and testing only; the README explicitly warns against production use: HTTPS is disabled, basic authentication is used, and access is limited to localhost.
- After the one-month trial, the license reverts to the free Basic tier, with features varying by subscription level.
- Vector search and RAG require data and indexes prepared for the use case; the README points to the separate elasticsearch-labs repository for example notebooks.
- Building from source requires Gradle and the appropriate assemble task for the target platform.

### Getting started

1. For local testing, install Docker Desktop (WSL on Windows) and run `curl -fsSL https://elastic.co/start-local | sh`.
2. Read the generated `elastic` password and `ES_LOCAL_API_KEY` from `.env`; Elasticsearch is at http://localhost:9200 and Kibana at http://localhost:5601.
3. Use curl or a language client to create an index, add documents, and search; you can also work in Kibana's Dev Tools and Discover.
4. For production, switch to Elastic Cloud or a self-managed install and follow the official upgrade documentation.

### Review and sources

The documented AI task use (RAG and vector search), features, requirements, and limitations were reviewed. The Star figure is a GitHub API snapshot at 2026-12-10T04:00:24Z (79257), meeting the total-Star threshold of 1,000; the one-calendar-month net-Star baseline is unavailable and was not used.

Recent activity: [2026-12-10 · commit](https://github.com/elastic/elasticsearch/commit/26cb794acc57d3c86649348ee43fd3506c9871c7).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/elastic/elasticsearch/blob/main/README.asciidoc)
- [Reference documentation](https://www.elastic.co/guide/en/elasticsearch/reference/current/index.html)
- [Elasticsearch labs](https://github.com/elastic/elasticsearch-labs)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/elastic/elasticsearch/commit/26cb794acc57d3c86649348ee43fd3506c9871c7) (2026-12-10T03:55:07Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-10T04:00:24.758490Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "elasticsearch",
    "name": "Elasticsearch",
    "repository": "elastic/elasticsearch",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MDc3NzU=",
    "category": "data",
    "summary": {
      "zh-CN": "分布式搜索分析引擎与向量数据库，提供 REST API 与 Docker 本地部署，支持全文检索、向量相似度查询、日志指标分析及 RAG 检索后端。",
      "en": "Distributed search, analytics, and vector database engine with REST APIs and Docker deployment for full-text search, vector similarity, observability, and RAG."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-10T04:00:24.758490Z",
        "en": "2026-12-10T04:00:24.758490Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "分布式搜索与分析引擎及向量数据库，为 RAG 和向量检索等 AI 任务提供检索后端。",
        "en": "A distributed search and analytics engine and vector database that serves as a retrieval backend for RAG and vector search."
      },
      "source_url": "https://github.com/elastic/elasticsearch/blob/main/README.asciidoc"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/elastic/elasticsearch/commit/26cb794acc57d3c86649348ee43fd3506c9871c7",
        "occurred_at": "2026-12-10T03:55:07Z",
        "reviewed_at": "2026-12-10T04:00:24.758490Z",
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
        "url": "https://github.com/elastic/elasticsearch/blob/main/README.asciidoc"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "http-api",
        "docker-service",
        "cli"
      ],
      "capabilities": [
        "vector-similarity-search",
        "full-text-search",
        "rag-retrieval-backend",
        "bulk-ndjson-ingestion",
        "log-metrics-analytics"
      ],
      "inputs": [
        "json-yaml",
        "text",
        "vector-embedding"
      ],
      "outputs": [
        "json-yaml",
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform",
        "docker",
        "linux",
        "macos",
        "windows"
      ],
      "callable_entrypoint": "curl -fsSL https://elastic.co/start-local | sh",
      "constraints": [
        "source-available-components",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "elastic/elasticsearch",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MDc3NzU=",
    "stargazers_count": 79257,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-10T04:00:24.758490Z",
    "source_url": "https://api.github.com/repos/elastic/elasticsearch"
  }
}
```

</details>
