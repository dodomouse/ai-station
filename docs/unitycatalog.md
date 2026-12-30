# Unity Catalog

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[unitycatalog/unitycatalog](https://github.com/unitycatalog/unitycatalog)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 4075 |
| 评估时间 / Evaluated at | 2026-12-19T04:00:22.659398Z |

## 中文

Unity Catalog 是开放的多模态数据与 AI 治理目录，用统一接口治理表格数据、非结构化资产、智能体、MCP 与 AI 资产。其 Unity Ontology（原型，随 1.0 推出）为 AI 智能体与人提供受治理的上下文层。

它帮助 AI 完成任务：内置 MCP 端点让智能体检索已治理的业务定义与知识，并按调用者权限过滤返回内容。

### 主要功能

- 统一目录：治理表格数据、文件、函数、AI 模型等资产，兼容 Apache Hive metastore API 与 Iceberg REST catalog API，Apache 2.0 许可，为 LF AI & Data 沙箱项目。
- 多格式与多引擎：通过 UniForm 支持 Delta Lake、Iceberg、Hudi，以及 Parquet、JSON、CSV 等；开放 API 可供多种计算引擎读取。
- Unity Ontology：Pages/Typed Pages 提供带审核流的业务概念定义与 RDF/OWL 导入导出；Snippets 与 Connectors 从 wiki、词汇表、Markdown 同步知识；Domains 提供标签化业务域与访问过滤。
- 智能体就绪：内置 Streamable HTTP MCP 端点 `/api/2.1/unity-catalog/mcp/ontology`，暴露 ontology_search 等工具供智能体调用。

### 环境要求

- 必需：克隆仓库、`JAVA_HOME` 指向 JDK 17 或更高（17、21、25 已测试）、用 `build/sbt package` 编译，再用 `bin/start-uc-server` 启动服务；CLI 通过 `bin/uc` 使用。
- 可选：用 DuckDB 1.0 及 `uc_catalog`、`delta` 扩展查询（示例 secret 仅为本地占位 TOKEN 'not-used'、ENDPOINT http://127.0.0.1:8080、AWS_REGION us-east-2，非真实凭据，实际按所用数据源配置）；UI 需 Node 与 Bun；也可用 Docker 构建。
- 企业防火墙下可选设置 `MAVEN_PROXY_URL`、`NPM_PROXY_URL`。

### 使用限制

- README 声明 API 仍在演进，不应假定稳定。
- Unity Ontology 目前是 `ontology` 分支上的原型，随 1.0 才正式推出。
- DuckDB 示例中的 token 仅用于本地连接，不代表生产凭据；基础服务安装不包含 UI 与 DuckDB 扩展。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 克隆仓库，设置 JDK 17+ 的 `JAVA_HOME`，运行 `build/sbt package`，再 `bin/start-uc-server`。
2. 在另一终端用 `bin/uc table list --catalog unity --schema default` 等命令浏览目录，按 [CLI 文档](https://github.com/unitycatalog/unitycatalog/blob/main/docs/usage/cli.md)操作。
3. 需要 UI 时另装 Node 与 Bun，进入 `/ui` 执行 `bun install`、`bun run start`；DuckDB 集成按需安装扩展并建立连接。

### 收录与来源

AI 任务用途已依据官方 README 核对。Star 为 2026-12-19T04:00:22.659398Z 的快照，总 Star 达到 ≥1000 条件。

近期活动：[2026-12-19 · commit](https://github.com/unitycatalog/unitycatalog/commit/60e4a4afaa68c81daa1f73ee8772a511717d4be5)，以 NamedTemporaryFile 写入本地模式参数，位于复核窗口内。

本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

- [Official README](https://github.com/unitycatalog/unitycatalog/blob/main/README.md)

## English

Unity Catalog is an open, multimodal governance and ontology platform for data and AI, governing tabular data, unstructured assets, agents, MCPs, and AI assets through a unified interface. Its Unity Ontology (prototype, coming in 1.0) is a governed context layer for AI agents and people.

It helps AI complete tasks: a built-in MCP endpoint lets agents retrieve governed business definitions and knowledge, filtered by caller permissions.

### Features

- Unified catalog for tables, files, functions, and AI models; compatible with the Apache Hive metastore API and Iceberg REST catalog API; Apache 2.0, an LF AI & Data sandbox project.
- Multi-format and multi-engine: Delta Lake, Iceberg, and Hudi via UniForm, plus Parquet, JSON, CSV, with open APIs readable by leading engines.
- Unity Ontology: Pages/Typed Pages with draft/publish review and RDF/OWL import/export; Snippets and Connectors syncing knowledge from wikis, glossaries, and Markdown; Domains with tag-backed access control.
- Agent-ready: a built-in Streamable HTTP MCP endpoint `/api/2.1/unity-catalog/mcp/ontology` exposing ontology_search and related tools.

### Requirements

- Required: clone the repo, set `JAVA_HOME` to JDK 17+ (17, 21, 25 tested), build with `build/sbt package`, and start with `bin/start-uc-server`; the CLI is used via `bin/uc`.
- Optional: DuckDB 1.0 with `uc_catalog` and `delta` extensions for queries (the example secret uses a local placeholder TOKEN 'not-used', ENDPOINT http://127.0.0.1:8080, AWS_REGION us-east-2, not real credentials; configure per your data source); the UI needs Node and Bun; Docker builds are also available.
- `MAVEN_PROXY_URL` and `NPM_PROXY_URL` are optional for corporate firewalls.

### Limitations

- The README states APIs are evolving and should not be assumed stable.
- Unity Ontology is currently a prototype on the `ontology` branch, arriving with 1.0.
- The DuckDB token is a local placeholder, not a production credential; the basic server install does not include the UI or DuckDB extensions.
- This is a documentation review; the upstream project was not installed or run.

### Getting started

1. Clone the repo, set `JAVA_HOME` to JDK 17+, run `build/sbt package`, then `bin/start-uc-server`.
2. In another terminal, browse with `bin/uc table list --catalog unity --schema default` and see the [CLI docs](https://github.com/unitycatalog/unitycatalog/blob/main/docs/usage/cli.md).
3. For the UI, install Node and Bun, enter `/ui`, run `bun install` and `bun run start`; install DuckDB extensions only as needed.

### Review and sources

The documented AI task use was reviewed. The Star snapshot at 2026-12-19T04:00:22.659398Z meets the total-Star threshold of 1,000.

Recent activity: [2026-12-19 · commit](https://github.com/unitycatalog/unitycatalog/commit/60e4a4afaa68c81daa1f73ee8772a511717d4be5), writing local-mode arguments through NamedTemporaryFile, within the review window.

This is a documentation review; the upstream project was not installed or run. Licensing is not an admission criterion.

- [Official README](https://github.com/unitycatalog/unitycatalog/blob/main/README.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/unitycatalog/unitycatalog/commit/60e4a4afaa68c81daa1f73ee8772a511717d4be5) (2026-12-19T01:20:33Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-19T04:00:22.659398Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "unitycatalog",
    "name": "Unity Catalog",
    "repository": "unitycatalog/unitycatalog",
    "repo_node_id": "R_kgDOMI92_g",
    "category": "data",
    "summary": {
      "zh-CN": "开放的多模态数据与 AI 治理目录，兼容 Hive/Iceberg 接口并提供 bin/uc CLI 与 MCP 端点，供智能体检索受权限治理的业务上下文。",
      "en": "Open multimodal catalog for lakehouse tables and AI assets with Hive/Iceberg REST APIs, a bin/uc CLI, and an HTTP MCP ontology endpoint for governed agent context."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-19T04:00:22.659398Z",
        "en": "2026-12-19T04:00:22.659398Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "开放的多模态数据与 AI 治理目录，Unity Ontology 通过 MCP 为智能体提供受治理的上下文检索。",
        "en": "An open multimodal catalog for data and AI, with an ontology exposing governed context to agents over MCP."
      },
      "source_url": "https://github.com/unitycatalog/unitycatalog/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/unitycatalog/unitycatalog/commit/60e4a4afaa68c81daa1f73ee8772a511717d4be5",
        "occurred_at": "2026-12-19T01:20:33Z",
        "reviewed_at": "2026-12-19T04:00:22.659398Z",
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
        "url": "https://github.com/unitycatalog/unitycatalog/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "cli",
        "http-api",
        "mcp-server",
        "web-ui"
      ],
      "capabilities": [
        "multimodal-data-ai-governance",
        "lakehouse-table-catalog-api",
        "mcp-governed-ontology-search",
        "permission-filtered-agent-context"
      ],
      "inputs": [
        "sql-tabular-data",
        "json-yaml",
        "markdown"
      ],
      "outputs": [
        "json-yaml",
        "sql-tabular-data",
        "text"
      ],
      "platforms": [
        "cross-platform",
        "docker"
      ],
      "callable_entrypoint": "bin/uc",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "unitycatalog/unitycatalog",
    "repo_node_id": "R_kgDOMI92_g",
    "stargazers_count": 4075,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-19T04:00:22.659398Z",
    "source_url": "https://api.github.com/repos/unitycatalog/unitycatalog"
  }
}
```

</details>
