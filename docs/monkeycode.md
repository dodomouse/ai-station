# 百智办公 MonkeyAI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[chaitin/MonkeyAI](https://github.com/chaitin/MonkeyAI)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 文档与效率 / Documents and productivity |
| 状态 / Status | 已收录 / Included |
| Star | 5606 |
| 许可证 / License | AGPL-3.0-only |
| 评估时间 / Evaluated at | 2026-12-30T02:54:04Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T02:51:25.970537+00:00 |

## 中文

团队可在 MonkeyAI 中把表格和资料整理成演示文稿，管理员可按成员分配模型、知识库和 MCP 工具。

### 用途与功能

- 管理员在网页后台添加团队模型、知识库和技能，按成员或群组授权，查看用量、费用与审计记录。
- 在连接器中填写 MCP 服务地址，测试连接后选择可共享的工具。使用个人凭据的成员还需在客户端完成认证。

### 环境与限制

[自托管指南](https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/monkeyai/README.en.md)区分了发布版和源码部署。发布版安装程序面向 x64 或 ARM64 Linux 服务器。官方免费版最多 10 个席位。公开源码的 Compose 环境使用 PostgreSQL、pgvector 和 RustFS，[默认成员写入实现](https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/monkeyai/backend/member/empty.go)无法创建首位管理员。即使服务健康检查通过，登录仍需要可用的成员写入实现。

自托管时，外部模型和工具仍会收到调用所需的内容。历史 AGPL 核验只覆盖主仓服务端和管理后台，未核验 agent 和插件子模块，字体与素材另有条款。

### 开始使用

1. 按[官方 README](https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/README.md)下载客户端。试用时填入 `https://demo.work.baizhi.cloud/`，用邮箱验证码登录。使用团队服务器时请管理员先开通账号和模型权限。
2. 选择模型，提供一份示例销售表，要求按地区汇总销售额并生成汇报幻灯片。对照原表核对合计数。
3. 开发者可携带 OAuth 访问令牌调用 [`GET /api/v1/models`](https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/monkeyai/backend/api/agent.en.md)，读取可选模型和网关信息。调用 `POST /mcp/connectors/{id}` 需单独签发带 `mcp:invoke` 权限的密钥，该路径适用于无需上游认证的连接器。

### 收录与来源

用户于 2026-11-17 提交原仓链接，当时的复核未设 Star 门槛。 原仓 `chaitin/MonkeyCode` 与现仓的 GitHub 节点 ID 一致。

[GitHub 仓库数据](https://api.github.com/repos/chaitin/MonkeyAI)于 2026-12-30 记录了 5,606 Star，达到1,000 Star 的总量门槛。在[2026-12-29 的提交](https://github.com/chaitin/MonkeyAI/commit/61badd67566da39ddbc1c6c6b02169fe85a90cea)中，维护者调整了语音计费迁移，避免全表校验，并清理已升级数据库的计费类别约束。

本次核对了官方文档和提交记录，未安装或运行上游项目。许可沿用历史记录。

## English

Turn spreadsheets and notes into slide decks in a shared AI workspace. Administrators control access to models, knowledge bases and MCP tools.

### Uses and features

- Add team models, knowledge bases and skills in the web console, grant access by member or group, and inspect usage, charges and audit records.
- Test an MCP server URL and select the tools to share. Members sign in through the client when a connector requires individual credentials.

### Requirements and limits

The [deployment guide](https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/monkeyai/README.en.md) distinguishes the packaged installer for x64 or ARM64 Linux from source builds. The free plan allows up to ten seats. The public Compose stack uses PostgreSQL, pgvector and RustFS. Its [default member writers](https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/monkeyai/backend/member/empty.go) cannot create the first administrator. Sign-in requires working member writers even when health checks pass.

External models and tools receive relevant content even on a self-hosted instance. The historical AGPL review covered the main server and admin console only. The agent and plugin submodules were unverified, and fonts and assets have separate terms.

### Getting started

1. Download the client from the [README](https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/README.md). For the demo, enter `https://demo.work.baizhi.cloud/` and sign in with an email code. On a team server, ask the administrator for an account and model access.
2. Select a model and attach a sample sales sheet. Ask for regional totals and a briefing deck, then check the totals against the sheet.
3. Call [`GET /api/v1/models`](https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/monkeyai/backend/api/agent.en.md) with an OAuth access token to retrieve model choices and gateway information. For connectors without upstream authentication, `POST /mcp/connectors/{id}` requires a separate invocation key with the `mcp:invoke` scope.

### Review and provenance

The user submitted the original repository on 2026-11-17. That review had no star threshold. The GitHub node ID matches the former repository `chaitin/MonkeyCode`.

The [GitHub snapshot](https://api.github.com/repos/chaitin/MonkeyAI) recorded 5,606 stars on 2026-12-30, meeting the 1,000-star threshold. [Commit on 2026-12-29](https://github.com/chaitin/MonkeyAI/commit/61badd67566da39ddbc1c6c6b02169fe85a90cea) — The speech billing migration skips full-table validation and removes category constraints from previously upgraded databases.

This review covered upstream documentation and commit history. The software was not installed or run. License details come from the earlier review.

## Review evidence

<details>
<summary>可核验快照 / Verifiable snapshot</summary>

```json
{
  "evaluated_at": "2026-12-30T02:54:04Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "monkeycode",
    "name": "MonkeyAI",
    "repository": "chaitin/MonkeyAI",
    "repo_node_id": "R_kgDOPBePpg",
    "category": "productivity",
    "summary": {
      "zh-CN": "团队可在 MonkeyAI 中把表格和资料整理成演示文稿，管理员可按成员分配模型、知识库和 MCP 工具。",
      "en": "Turn spreadsheets and notes into slide decks in a shared AI workspace. Administrators control access to models, knowledge bases and MCP tools."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T02:54:04Z",
        "en": "2026-12-30T02:54:04Z"
      },
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "AGPL-3.0-only",
      "osi_approved": true,
      "source_url": "https://github.com/chaitin/MonkeyCode/blob/a7589284e39e71c76fc11e1cea4167ba456430b9/LICENSE",
      "license_sha256": "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0",
      "source_commit": "a7589284e39e71c76fc11e1cea4167ba456430b9",
      "reviewed_at": "2026-11-17T07:03:12.282893+00:00",
      "evidence_pinned_at": "2026-11-17T07:03:12.282893+00:00",
      "evidence_status": "hash_matched",
      "scope_note": {
        "zh-CN": "根 AGPL v3 原文覆盖本条收录的 monkeyai 服务端与管理后台代码。agent、plugins 子模块以及官网字体、素材、模型权重和外部服务不因此获得同一许可；仅确认主仓代码范围。",
        "en": "The root AGPL v3 text covers the monkeyai server and admin-console code included here. It does not establish the same license for the agent or plugins submodules, website fonts/assets, model weights or external services; this review confirms only the main-repository code scope."
      }
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "成员在客户端选用获授权的模型，提交销售表和汇报要求，生成摘要表或演示稿。集成程序可通过 Agent API 查询可用模型。",
        "en": "A member selects an authorized model and submits sales data and briefing instructions to produce a summary table or slides. Integrations can query the available models through the Agent API."
      },
      "source_url": "https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/chaitin/MonkeyAI/commit/61badd67566da39ddbc1c6c6b02169fe85a90cea",
        "occurred_at": "2026-12-29T04:52:22Z",
        "reviewed_at": "2026-12-30T02:54:04Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "调整语音计费迁移，避免全表校验，并清理已升级数据库的计费类别约束。",
          "en": "The speech billing migration skips full-table validation and removes category constraints from previously upgraded databases."
        },
        "reviewed_files": [
          "monkeyai/backend/migrations/000078_asr_models.up.sql",
          "monkeyai/backend/migrations/000079_billing_drop_category_checks.down.sql",
          "monkeyai/backend/migrations/000079_billing_drop_category_checks.up.sql"
        ]
      }
    ],
    "sources": [
      {
        "url": "https://api.github.com/repos/chaitin/MonkeyAI",
        "accessed_at": "2026-12-30T02:51:25.970537+00:00"
      },
      {
        "url": "https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/README.md",
        "accessed_at": "2026-12-30T02:54:04Z"
      },
      {
        "url": "https://github.com/chaitin/MonkeyAI/commit/61badd67566da39ddbc1c6c6b02169fe85a90cea",
        "accessed_at": "2026-12-30T02:54:04Z"
      },
      {
        "url": "https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/monkeyai/backend/api/agent.en.md",
        "accessed_at": "2026-12-30T02:54:04Z"
      },
      {
        "url": "https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/monkeyai/backend/internal/app/app.go",
        "accessed_at": "2026-12-30T02:54:04Z"
      },
      {
        "url": "https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/monkeyai/backend/member/empty.go",
        "accessed_at": "2026-12-30T02:54:04Z"
      },
      {
        "url": "https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/monkeyai/README.en.md",
        "accessed_at": "2026-12-30T02:54:04Z"
      },
      {
        "url": "https://github.com/chaitin/MonkeyAI/blob/61badd67566da39ddbc1c6c6b02169fe85a90cea/monkeyai/backend/README.en.md",
        "accessed_at": "2026-12-30T02:54:04Z"
      }
    ],
    "discovery": {
      "kind": "user_submission",
      "submitted_date": "2026-11-17",
      "source_url": "https://github.com/chaitin/MonkeyCode",
      "repository_url": "https://github.com/chaitin/MonkeyCode"
    },
    "name_zh": "百智办公 MonkeyAI",
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "web-ui",
        "desktop-app",
        "http-api",
        "mcp-server",
        "docker-service"
      ],
      "capabilities": [
        "spreadsheet-analysis",
        "presentation-generation",
        "model-access-control",
        "mcp-tool-routing",
        "usage-auditing"
      ],
      "inputs": [
        "natural-language-prompt",
        "office-doc-ppt-xlsx",
        "text",
        "source-code",
        "json-yaml"
      ],
      "outputs": [
        "office-doc-ppt-xlsx",
        "text",
        "source-code",
        "json-yaml"
      ],
      "platforms": [
        "linux",
        "docker",
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": "GET /api/v1/models"
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOPBePpg",
    "full_name": "chaitin/MonkeyAI",
    "stargazers_count": 5606,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "AGPL-3.0-only",
    "api_license_spdx": "AGPL-3.0",
    "license_sha256": "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0",
    "last_success_at": "2026-12-30T02:51:25.970537+00:00",
    "default_branch": "main",
    "default_branch_sha": "61badd67566da39ddbc1c6c6b02169fe85a90cea",
    "source_url": "https://api.github.com/repos/chaitin/MonkeyAI"
  },
  "review_history": [
    {
      "evaluated_at": "2026-11-17T07:03:12.282893+00:00",
      "snapshot": {
        "schema_version": 1,
        "repo_node_id": "R_kgDOPBePpg",
        "full_name": "chaitin/MonkeyCode",
        "stargazers_count": 5244,
        "archived": false,
        "disabled": false,
        "visibility": "public",
        "license_spdx": "AGPL-3.0-only",
        "api_license_spdx": "AGPL-3.0",
        "license_sha256": "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0",
        "last_success_at": "2026-11-17T06:55:40.135267+00:00"
      },
      "activity_evidence": [
        {
          "type": "commit",
          "occurred_at": "2026-11-16T12:35:41Z",
          "reviewed_at": "2026-11-17T07:03:12.282893+00:00",
          "url": "https://github.com/chaitin/MonkeyCode/commit/3f7820a0ad0983449792d9953eda9ee2e332a872",
          "qualifies": true,
          "reason": {
            "zh-CN": "修复独立认证 MCP 工具的启停配置兼容，保留既有工具 ID，并兼容省略工具名称的旧配置请求。",
            "en": "Restores compatibility for independently authenticated MCP tool toggles, preserves existing tool IDs and supports older configuration requests omitting the tool name."
          },
          "reviewed_files": [
            "monkeyai/backend/internal/mcp/service.go",
            "monkeyai/backend/internal/mcp/tools.go",
            "monkeyai/backend/internal/mcp/query.sql"
          ]
        }
      ],
      "sources": [
        {
          "url": "https://github.com/chaitin/MonkeyCode",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        },
        {
          "url": "https://github.com/chaitin/MonkeyCode/blob/a7589284e39e71c76fc11e1cea4167ba456430b9/README.md",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        },
        {
          "url": "https://github.com/chaitin/MonkeyCode/blob/a7589284e39e71c76fc11e1cea4167ba456430b9/LICENSE",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        },
        {
          "url": "https://github.com/chaitin/MonkeyCode/commit/3f7820a0ad0983449792d9953eda9ee2e332a872",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        },
        {
          "url": "https://github.com/chaitin/MonkeyCode/blob/a7589284e39e71c76fc11e1cea4167ba456430b9/monkeyai/README.md",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        },
        {
          "url": "https://github.com/chaitin/MonkeyCode/blob/a7589284e39e71c76fc11e1cea4167ba456430b9/monkeyai/docker-compose.yml",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        },
        {
          "url": "https://github.com/chaitin/MonkeyCode/blob/a7589284e39e71c76fc11e1cea4167ba456430b9/monkeyai/backend/Dockerfile",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        },
        {
          "url": "https://github.com/chaitin/MonkeyCode/blob/a7589284e39e71c76fc11e1cea4167ba456430b9/monkeyai/admin/Dockerfile",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        },
        {
          "url": "https://github.com/chaitin/MonkeyCode/blob/a7589284e39e71c76fc11e1cea4167ba456430b9/monkeyai/backend/go.mod",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        },
        {
          "url": "https://github.com/chaitin/MonkeyCode/blob/a7589284e39e71c76fc11e1cea4167ba456430b9/.gitmodules",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        },
        {
          "url": "https://github.com/chaitin/MonkeyCode/blob/a7589284e39e71c76fc11e1cea4167ba456430b9/monkeyai/backend/internal/app/app.go",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        },
        {
          "url": "https://github.com/chaitin/MonkeyCode/blob/a7589284e39e71c76fc11e1cea4167ba456430b9/monkeyai/backend/member/empty.go",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        },
        {
          "url": "https://github.com/chaitin/MonkeyCode/blob/a7589284e39e71c76fc11e1cea4167ba456430b9/monkeyai/backend/internal/identity/password.go",
          "accessed_at": "2026-11-17T07:03:12.282893+00:00"
        }
      ],
      "quality_review": {
        "zh-CN": "按用户要求收录，供查找团队 AI 办公工具和研究源码使用。已核对主仓 AGPL 许可及近期 MCP 兼容修复；本条确认的开源范围为 monkeyai 服务端与管理后台代码。agent 与官方插件子模块未完成许可核验，字体和其他素材另有条款。已知部署限制保留在环境说明中，未运行上游。",
        "en": "Included at the user’s request as a reference for team AI office tools and source study. The root AGPL license and recent MCP compatibility fixes were reviewed. The verified open-source scope covers the monkeyai server and admin-console code; the agent and official plugin submodules have not completed license verification, and fonts and other assets have separate terms. Known deployment limits are retained above; upstream software was not run.",
        "verification_level": "docs"
      }
    }
  ]
}
```

</details>
