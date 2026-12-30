# Hindsight

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[hindsightai/hindsight](https://github.com/hindsightai/hindsight)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 77126 |
| 许可证 / License | MIT |
| 评估时间 / Evaluated at | 2026-12-30T02:53:43Z |

## 中文

Hindsight 为智能体跨会话保存事实和经历，按语义、关键词、关系和时间检索记忆，也能结合检索结果生成回答。

### 用途与功能

- 用 `bank_id` 区分项目或用户。智能体通过 `retain` 写入对话或工作记录，模型从中提取事实、实体、时间和关系。
- 需要原有事实时用 `recall`。它合并向量、关键词、关系图和时间检索的结果，重排后按令牌预算返回。需要解释多次决策之间的联系时用 `reflect` 生成综合回答。
- 支持 Python、TypeScript 和 Go 客户端。MCP 客户端可连接 `http://localhost:8888/mcp/{bank_id}/`，将占位符换成实际库名。

### 环境与限制

Docker 支持 Linux、macOS 和 Windows。单容器方案要持久化内置 PostgreSQL 的数据目录。Intel Mac 嵌入式安装应选 `hindsight-all-slim`。事实提取和综合回答可选用通过 Ollama 运行的本地模型。使用外部服务时需评估数据去向和费用。综合回答可能遗漏或误解记录，关键结论应与检索结果核对。

### 开始使用

按[官方 README](https://github.com/hindsightai/hindsight/blob/f96517530ee95852d5a47dcee320c6f61d1c493a/README.md)设置 `HINDSIGHT_API_LLM_API_KEY`，启动 `images.hindsight.ai/hindsight:latest`，将数据卷挂载到 `/home/hindsight/.pg0`。API 使用 8888 端口，管理界面使用 9999 端口。执行 `pip install hindsight-client` 后运行以下示例，查看同一项目库中的发布日记录。

```python
from hindsight_client import Hindsight

client = Hindsight(base_url="http://localhost:8888")
client.retain(bank_id="atlas", content="Atlas ships every Tuesday.")
print(client.recall(bank_id="atlas", query="When does Atlas ship?"))
```

### 收录与来源

原仓库为 `vectorize-io/hindsight`。此前复核的 [v1.2.1](https://github.com/hindsightai/hindsight/releases/tag/v1.2.1)（2026-11-10）统一了标识符校验并限制了分页令牌预算。

最初通过「逛逛GitHub」的第三方索引发现本项目。以下两篇微信文章的日期和链接来自该索引，未直接阅读原文。

- 2026-10-05：[盘点 20 个 9 月份 GitHub 上顶顶顶的开源项目。](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247537550&idx=1&sn=29715a80ebde4036ab57651905d6bc3f)
- 2026-09-27：[推荐 8 个最近火火火火的开源项目，登上 GitHub 今日热榜。](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247537385&idx=1&sn=6f57abbd0554d6288c4aa1b3566ef704)

此前也核对了公开文章的署名、日期与仓库链接。

- 2026-10-06：[盘点 20 个 9 月份 GitHub 上顶顶顶的开源项目。](https://www.woshipm.com/share/6473850.html)
- 2026-09-28：[推荐 8 个最近火火火火的开源项目，登上 GitHub 今日热榜。](https://www.woshipm.com/share/6470709.html)

[最近提交](https://github.com/hindsightai/hindsight/commit/f96517530ee95852d5a47dcee320c6f61d1c493a)（2026-12-28）调整了 JSON 处理方式。API 和审计日志改用 pydantic_core，移除了对 orjson 的依赖。[GitHub API](https://api.github.com/repos/hindsightai/hindsight) 于 2026-12-30 记录了 77,126 星，达到 1,000 星门槛。本次核对了文档和提交，未安装或运行上游项目。

## English

Hindsight stores facts and experiences across agent sessions, retrieves them by meaning, keyword, relationship and time, and can synthesize answers from those memories.

### Uses and features

- Use a separate `bank_id` for each project or user. Pass conversations or work notes to `retain` to extract facts, entities, dates and relationships.
- Call `recall` for matching facts. It combines vector, keyword, graph and time searches, reranks the matches and fits them into a token budget. Use `reflect` to synthesize an answer across decisions.
- Connect via Python, TypeScript or Go, or point an MCP client at `http://localhost:8888/mcp/{bank_id}/` with the chosen bank ID.

### Requirements and limits

Docker runs on Linux, macOS and Windows. Persist the bundled PostgreSQL data in the single-container setup. For embedded use on Intel Macs, install `hindsight-all-slim`. Fact extraction and synthesis can use a local model via Ollama. Check data handling and costs when using an external provider. Compare important conclusions with retrieved facts because synthesis may omit or misinterpret records.

### Getting started

Follow the [README](https://github.com/hindsightai/hindsight/blob/f96517530ee95852d5a47dcee320c6f61d1c493a/README.md) to set `HINDSIGHT_API_LLM_API_KEY` and start `images.hindsight.ai/hindsight:latest` with a volume mounted at `/home/hindsight/.pg0`. The API listens on port 8888 and the UI on 9999. Run `pip install hindsight-client`, then use the same project bank to store and retrieve a release schedule.

```python
from hindsight_client import Hindsight

client = Hindsight(base_url="http://localhost:8888")
client.retain(bank_id="atlas", content="Atlas ships every Tuesday.")
print(client.recall(bank_id="atlas", query="When does Atlas ship?"))
```

### Review and provenance

Previously hosted at `vectorize-io/hindsight`, the project standardized identifier validation and capped pagination token budgets in [v1.2.1](https://github.com/hindsightai/hindsight/releases/tag/v1.2.1) on 2026-11-10.

The original review traced the project through a third-party index of 逛逛GitHub articles. It checked author attribution, dates and repository links on public articles. The indexed WeChat originals were not read. See the Chinese section for links.

[Latest commit](https://github.com/hindsightai/hindsight/commit/f96517530ee95852d5a47dcee320c6f61d1c493a) (2026-12-28). The API and audit log switched JSON handling from orjson to pydantic_core. The [GitHub API](https://api.github.com/repos/hindsightai/hindsight) reported 77,126 stars on 2026-12-30, meeting the 1,000-star threshold. This review covered documentation and commit changes without installing or running the software.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T02:53:43Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "hindsight",
    "name": "Hindsight",
    "repository": "hindsightai/hindsight",
    "repo_node_id": "R_kgDOQMFwdQ",
    "category": "ai",
    "tags": [],
    "forms": [
      "service",
      "library",
      "cli"
    ],
    "platforms": [],
    "aliases": {
      "zh-CN": [
        "Hindsight"
      ],
      "en": [
        "Hindsight"
      ]
    },
    "summary": {
      "zh-CN": "Hindsight 为智能体跨会话保存事实和经历，按语义、关键词、关系和时间检索记忆，也能结合检索结果生成回答。",
      "en": "Hindsight stores facts and experiences across agent sessions, retrieves them by meaning, keyword, relationship and time, and can synthesize answers from those memories."
    },
    "use_cases": {
      "zh-CN": [
        "跨会话找回项目决策",
        "从多条历史记录综合回答"
      ],
      "en": [
        "Recall project decisions across sessions",
        "Answer questions across several prior records"
      ]
    },
    "alternatives": [],
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T02:53:43Z",
        "en": "2026-12-30T02:53:43Z"
      },
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "MIT",
      "osi_approved": true,
      "license_sha256": "01fde0bedf83bdc185065d7af524a61690efe576a67f922eaff3a1280c17b63a",
      "source_url": "https://github.com/vectorize-io/hindsight/blob/937216ffb7eed86df2088842b67dd3c4bc2ec3b1/LICENSE",
      "reviewed_at": "2026-11-16T14:34:40.048Z",
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "937216ffb7eed86df2088842b67dd3c4bc2ec3b1"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/hindsightai/hindsight/commit/f96517530ee95852d5a47dcee320c6f61d1c493a",
        "occurred_at": "2026-12-28T21:22:35Z",
        "reviewed_at": "2026-12-30T02:53:43Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "API 和审计日志改用 pydantic_core 处理 JSON，移除了对 orjson 的依赖。",
          "en": "The API and audit log switched JSON handling from orjson to pydantic_core."
        },
        "reviewed_files": [
          "hindsight-api-slim/hindsight_api/api/http.py",
          "hindsight-api-slim/hindsight_api/engine/audit.py"
        ]
      }
    ],
    "sources": [
      {
        "url": "https://api.github.com/repos/hindsightai/hindsight",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/hindsightai/hindsight/commit/f96517530ee95852d5a47dcee320c6f61d1c493a",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/hindsightai/hindsight/blob/f96517530ee95852d5a47dcee320c6f61d1c493a/README.md",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/hindsightai/hindsight/blob/f96517530ee95852d5a47dcee320c6f61d1c493a/LICENSE",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/hindsightai/hindsight/releases/tag/v1.2.1",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/vectorize-io/hindsight/blob/main/README.md",
        "accessed_at": "2026-11-16T14:34:40.048Z",
        "supports": {
          "zh-CN": "用途、功能、环境、限制和入门；文档复核，未安装试用。",
          "en": "Uses, features, requirements, limits and setup; documentation review, not a hands-on test."
        }
      },
      {
        "url": "https://github.com/vectorize-io/hindsight/blob/937216ffb7eed86df2088842b67dd3c4bc2ec3b1/LICENSE",
        "accessed_at": "2026-11-16T14:34:40.048Z",
        "supports": {
          "zh-CN": "许可正文与文件摘要。",
          "en": "License text and file digest."
        }
      },
      {
        "url": "https://www.noking.tech/github-radar/data/library.json",
        "accessed_at": "2026-11-16T14:34:40.048Z",
        "supports": {
          "zh-CN": "第三方索引中的公众号文章归属、时间与项目发现线索；非原文阅读证据。",
          "en": "Third-party account attribution, article dates and discovery leads; not proof of reading the originals."
        }
      },
      {
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247537550&idx=1&sn=29715a80ebde4036ab57651905d6bc3f",
        "accessed_at": "2026-11-16T14:34:40.048Z",
        "supports": {
          "zh-CN": "索引记录的文章链接：2026-10-05 盘点 20 个 9 月份 GitHub 上顶顶顶的开源项目。；本次未直接读取。",
          "en": "Article link recorded in the index: 2026-10-05; not directly read in this review."
        }
      },
      {
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247537385&idx=1&sn=6f57abbd0554d6288c4aa1b3566ef704",
        "accessed_at": "2026-11-16T14:34:40.048Z",
        "supports": {
          "zh-CN": "索引记录的文章链接：2026-09-27 推荐 8 个最近火火火火的开源项目，登上 GitHub 今日热榜。；本次未直接读取。",
          "en": "Article link recorded in the index: 2026-09-27; not directly read in this review."
        }
      },
      {
        "url": "https://www.woshipm.com/share/6473850.html",
        "accessed_at": "2026-11-16T14:26:02.487400+00:00",
        "published_date": "2026-10-06",
        "author": "逛逛GitHub",
        "supports": {
          "zh-CN": "作者公开发表或授权的文章；已核对署名、日期与仓库链接。",
          "en": "Author-published or authorized public article; attribution, date and repository links checked."
        }
      },
      {
        "url": "https://www.woshipm.com/share/6470709.html",
        "accessed_at": "2026-11-16T14:26:01.891924+00:00",
        "published_date": "2026-09-28",
        "author": "逛逛GitHub",
        "supports": {
          "zh-CN": "作者公开发表或授权的文章；已核对署名、日期与仓库链接。",
          "en": "Author-published or authorized public article; attribution, date and repository links checked."
        }
      }
    ],
    "ai_profile": {
      "subdomain": "agent-memory-context",
      "interfaces": [
        "python-sdk",
        "js-ts-sdk",
        "go-sdk",
        "mcp-server",
        "http-api",
        "cli",
        "web-ui",
        "docker-service"
      ],
      "capabilities": [
        "fact-extraction",
        "cross-session-memory",
        "hybrid-retrieval",
        "memory-synthesis"
      ],
      "inputs": [
        "text",
        "natural-language-prompt"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "linux",
        "macos",
        "windows",
        "docker"
      ],
      "constraints": [
        "local-offline-capable"
      ],
      "callable_entrypoint": "http://localhost:8888/mcp/{bank_id}/"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "编码智能体可以把项目决策写入指定记忆库，在下一次会话中检索相关事实，或调用 reflect 综合多条记录回答问题。",
        "en": "A coding agent can save project decisions to a bank, retrieve the underlying facts in a later session or use reflect to answer a question across several records."
      },
      "source_url": "https://github.com/hindsightai/hindsight/blob/f96517530ee95852d5a47dcee320c6f61d1c493a/README.md"
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOQMFwdQ",
    "full_name": "hindsightai/hindsight",
    "stargazers_count": 77126,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "MIT",
    "license_sha256": "01fde0bedf83bdc185065d7af524a61690efe576a67f922eaff3a1280c17b63a",
    "last_success_at": "2026-12-30T02:51:22.942204+00:00",
    "api_license_spdx": "MIT",
    "source_url": "https://api.github.com/repos/hindsightai/hindsight"
  },
  "previous_review": {
    "evaluated_at": "2026-11-16T14:34:40.048Z",
    "snapshot": {
      "schema_version": 1,
      "repo_node_id": "R_kgDOQMFwdQ",
      "full_name": "vectorize-io/hindsight",
      "stargazers_count": 61351,
      "archived": false,
      "disabled": false,
      "visibility": "public",
      "license_spdx": "MIT",
      "license_sha256": "01fde0bedf83bdc185065d7af524a61690efe576a67f922eaff3a1280c17b63a",
      "last_success_at": "2026-11-16T14:19:44.847Z"
    },
    "activity_evidence": [
      {
        "type": "release",
        "url": "https://github.com/vectorize-io/hindsight/releases/tag/v1.2.1",
        "occurred_at": "2026-11-10T14:34:26Z",
        "reason": {
          "zh-CN": "正式版统一bank、alias和mental model的标识校验，并限制分页token量。",
          "en": "The formal release unifies identifiers for banks, aliases and mental models and bounds page token budgets."
        },
        "reviewed_at": "2026-11-16T14:34:40.048Z",
        "qualifies": true
      }
    ],
    "quality_review": {
      "basis": {
        "zh-CN": "具备完整记忆服务、检索接口和SDK，且有运行时缺陷修复。",
        "en": "Provides a memory service, retrieval APIs and SDKs with runtime defect fixes."
      },
      "low_star": false
    }
  }
}
```

</details>
