# Supabase

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[supabase/supabase](https://github.com/supabase/supabase)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 116668 |
| 评估时间 / Evaluated at | 2026-12-31T05:19:10Z |
| 快照时间 / Snapshot recorded at | 2026-12-31T05:17:10Z |

## 中文

### 主要功能

用 PostgreSQL 搭建应用后端，为网站提供登录、文件存储、实时订阅和自动生成的 API。

智能体可在本地建立测试表，将样例数据写入 PostgreSQL，再通过生成的 REST 接口核对前端读到的记录。

### 环境与限制

使用 npm 运行 CLI 需要 Node.js 20+。下例需要兼容 Docker API 的容器环境，首次启动会下载镜像。多个本地项目同时运行时，默认端口可能冲突。

### 开始使用

在项目目录运行 `npm install supabase --save-dev`，依次执行 `npx supabase init`、`npx supabase start`。打开输出中的 Studio 地址，在 SQL 编辑器运行 `select 1 as ready;`，确认返回一行。

[示例与用法](https://github.com/supabase/supabase/blob/462db7f633755ee69a5ea0c7d5f1d2268389cd3a/apps/docs/content/guides/local-development/cli/getting-started.mdx) · [README](https://github.com/supabase/supabase/blob/462db7f633755ee69a5ea0c7d5f1d2268389cd3a/README.md)

### 收录与来源

来自 [@Diko6677 的帖子第 11 项](https://x.com/Diko6677/status/2138200269473382865)。[GitHub API](https://api.github.com/repos/supabase/supabase) 在 2026-12-31T05:17:10Z 记录了 116,668 Star，达到 1,000 Star 门槛。[2026-12-31 · 提交](https://github.com/supabase/supabase/commit/462db7f633755ee69a5ea0c7d5f1d2268389cd3a)在近三个日历月内。这次提交为新版参考文档添加了提示词组件。本次核对了上游文档与仓库文件，未安装或运行软件。

## English

### Features

Build a PostgreSQL backend with authentication, file storage, realtime subscriptions and generated APIs for web apps.

An agent can create a local test table, insert sample records and check what the frontend receives through the generated REST API.

### Requirements and limitations

The npm CLI requires Node.js 20+. This example uses a Docker-compatible runtime and downloads images on first start. Concurrent local projects can compete for default ports.

### Getting started

Run `npm install supabase --save-dev` in the project, then `npx supabase init` and `npx supabase start`. Open the printed Studio URL and run `select 1 as ready;` in the SQL editor. Expect one row.

[Usage reference](https://github.com/supabase/supabase/blob/462db7f633755ee69a5ea0c7d5f1d2268389cd3a/apps/docs/content/guides/local-development/cli/getting-started.mdx) · [README](https://github.com/supabase/supabase/blob/462db7f633755ee69a5ea0c7d5f1d2268389cd3a/README.md)

### Review and sources

Listed as [item 11 in @Diko6677’s post](https://x.com/Diko6677/status/2138200269473382865). The [GitHub API](https://api.github.com/repos/supabase/supabase) reported 116,668 stars at 2026-12-31T05:17:10Z, meeting the 1,000-star threshold. The [commit on 2026-12-31](https://github.com/supabase/supabase/commit/462db7f633755ee69a5ea0c7d5f1d2268389cd3a) falls within the three-month review window. This commit added a prompt component to the beta reference documentation. This review covered upstream documentation and repository files. We did not install or run the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-31T05:19:10Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "supabase",
    "name": "Supabase",
    "repository": "supabase/supabase",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTQ1ODcxOTM=",
    "category": "data",
    "summary": {
      "zh-CN": "用 PostgreSQL 搭建应用后端，为网站提供登录、文件存储、实时订阅和自动生成的 API。",
      "en": "Build a PostgreSQL backend with authentication, file storage, realtime subscriptions and generated APIs for web apps."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-31T05:19:10Z",
        "en": "2026-12-31T05:19:10Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可在本地建立测试表，将样例数据写入 PostgreSQL，再通过生成的 REST 接口核对前端读到的记录。",
        "en": "An agent can create a local test table, insert sample records and check what the frontend receives through the generated REST API."
      },
      "source_url": "https://github.com/supabase/supabase/blob/462db7f633755ee69a5ea0c7d5f1d2268389cd3a/apps/docs/content/guides/local-development/cli/getting-started.mdx"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/supabase/supabase/commit/462db7f633755ee69a5ea0c7d5f1d2268389cd3a",
        "occurred_at": "2026-12-31T04:28:31Z",
        "reviewed_at": "2026-12-31T05:19:10Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "这次提交为新版参考文档添加了提示词组件。",
          "en": "This commit added a prompt component to the beta reference documentation."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/supabase/supabase/blob/462db7f633755ee69a5ea0c7d5f1d2268389cd3a/README.md"
      },
      {
        "title": "apps/docs/content/guides/local-development/cli/getting-started.mdx",
        "url": "https://github.com/supabase/supabase/blob/462db7f633755ee69a5ea0c7d5f1d2268389cd3a/apps/docs/content/guides/local-development/cli/getting-started.mdx"
      },
      {
        "title": "apps/docs/content/guides/local-development.mdx",
        "url": "https://github.com/supabase/supabase/blob/462db7f633755ee69a5ea0c7d5f1d2268389cd3a/apps/docs/content/guides/local-development.mdx"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/supabase/supabase"
      },
      {
        "title": "发现来源 / Discovery · @Diko6677 #11",
        "url": "https://x.com/Diko6677/status/2138200269473382865"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "cli",
        "http-api",
        "web-ui"
      ],
      "capabilities": [
        "postgres-database",
        "authentication",
        "realtime-subscriptions",
        "vector-search"
      ],
      "inputs": [
        "sql-tabular-data",
        "json-yaml"
      ],
      "outputs": [
        "sql-tabular-data",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "npx supabase start",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "supabase/supabase",
    "stargazers_count": 116668,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/supabase/supabase",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTQ1ODcxOTM=",
    "last_success_at": "2026-12-31T05:17:10Z"
  }
}
```

</details>
