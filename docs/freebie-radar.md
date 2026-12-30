# Resource Radar (Freebie Radar)

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ZiChuanLan/Resource-radar](https://github.com/ZiChuanLan/Resource-radar)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 6575 |
| 许可证 / License | MIT |
| 评估时间 / Evaluated at | 2026-12-30T02:53:43Z |

## 中文

资源雷达汇总 RSS、GitHub 和社区帖子，用规则和可选的 AI 审核去重、分类和评分，供机器人拉取或推送到 Telegram。

### 用途与功能

- 汇总开源项目、软件优惠和新闻。先用屏蔽词过滤，再按来源选择是否送审。模型可区分限免、折扣和普通资讯，给出获取条件和质量评分，并合并不同来源的同一事件。
- 可按关键词、价格和类别设置 Telegram 即时或批量推送。个人机器人也可主动拉取 JSON 条目，回传已推送的条目 ID 和用户反馈。

### 环境与限制

Docker 部署需持久化 `/data` 下的 SQLite 数据。源码要求 Node.js 22.5+。采集受来源可达性、登录状态和限流影响。启用云端审核时，模型服务会接收条目内容和提示词，开启偏好学习还会加入收藏与忽略样本，可能产生费用。领取条件和有效期应回原站核实。

### 开始使用

1. 按[部署说明](https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/README.md)设置 `ADMIN_TOKEN`，启动镜像 `zichuanlan/freebie-radar:latest`，访问 `http://127.0.0.1:8788/health` 检查服务。选好来源后，可在[AI 引擎](https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/docs/ai.md)配置模型、端点和密钥。
2. 按[机器人接入文档](https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/docs/bot-integration.md)签发独立令牌，保存到 `BOT_TOKEN` 后执行下方请求。按评分排序只从最高分的 500 条中筛选。需要翻查历史时，使用 `sort=id` 和 `after`。

```sh
curl -H "Authorization: Bearer $BOT_TOKEN" 'http://127.0.0.1:8788/api/bot/items?sort=score&limit=10'
```

### 收录与来源

用户于 2026-11-17 提交旧名 `ZiChuanLan/freebie-radar`。当时复核了[实物福利分类调整](https://github.com/ZiChuanLan/Resource-radar/commit/88ceab7705b20c1f29f5dda980742cbe78bbb2df)。本次按现行标准重新评估，仓库沿用原稳定 ID。

[最近提交](https://github.com/ZiChuanLan/Resource-radar/commit/2dcb8d2671d1ec26512ad44ec49b1727f02e0875)（2026-12-29）记录了仓库更名。更名后，维护者更新了 README 链接和 Docker 发布工作流中的仓库名判断。[GitHub API](https://api.github.com/repos/ZiChuanLan/Resource-radar) 于 2026-12-30 记录了 6,575 星，达到 1,000 星门槛。本次核对了文档和提交，未安装或运行上游项目。

## English

Resource Radar collects RSS feeds, GitHub updates and community posts, then uses rules and optional AI review to deduplicate, classify and score items for bots or Telegram delivery.

### Uses and features

- Track open-source projects, software offers and news. Block unwanted terms before sending selected feeds for model review. The model can distinguish giveaways from discounts and news, label acquisition requirements, score items and merge reports of the same event.
- Route items by keyword, price and category to immediate or batched Telegram messages. A bot can also pull JSON items and report which ones it sent and how readers responded.

### Requirements and limits

Persist the SQLite data under `/data` in Docker. Source builds require Node.js 22.5 or later. Coverage depends on site availability, login requirements and rate limits. Cloud review sends item content and prompts to the provider and may incur charges. Preference learning adds examples from saved and dismissed items to the prompt. Check terms and expiry at the source.

### Getting started

1. Follow the [deployment guide](https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/README.md) to set `ADMIN_TOKEN` and run `zichuanlan/freebie-radar:latest`. Check `http://127.0.0.1:8788/health`, select sources and optionally configure a model, endpoint and key for [AI review](https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/docs/ai.md).
2. Issue a separate token using the [bot guide](https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/docs/bot-integration.md) and set `BOT_TOKEN` before running the request below. Score sorting filters only the top 500 candidates. Use `sort=id` with `after` for older items.

```sh
curl -H "Authorization: Bearer $BOT_TOKEN" 'http://127.0.0.1:8788/api/bot/items?sort=score&limit=10'
```

### Review and provenance

The user submitted `ZiChuanLan/freebie-radar` on 2026-11-17. The original review covered a [classification change for physical giveaways](https://github.com/ZiChuanLan/Resource-radar/commit/88ceab7705b20c1f29f5dda980742cbe78bbb2df). The renamed repository retains its GitHub node ID and was reassessed under the current policy.

[Latest commit](https://github.com/ZiChuanLan/Resource-radar/commit/2dcb8d2671d1ec26512ad44ec49b1727f02e0875) (2026-12-29). The rename updated README links and the repository checks in the Docker publishing workflow. The [GitHub API](https://api.github.com/repos/ZiChuanLan/Resource-radar) reported 6,575 stars on 2026-12-30, meeting the 1,000-star threshold. This review covered documentation and commit changes without installing or running the software.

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
    "id": "freebie-radar",
    "name": "Resource Radar (Freebie Radar)",
    "repository": "ZiChuanLan/Resource-radar",
    "repo_node_id": "R_kgDOVrqNtQ",
    "category": "data",
    "summary": {
      "zh-CN": "资源雷达汇总 RSS、GitHub 和社区帖子，用规则和可选的 AI 审核去重、分类和评分，供机器人拉取或推送到 Telegram。",
      "en": "Resource Radar collects RSS feeds, GitHub updates and community posts, then uses rules and optional AI review to deduplicate, classify and score items for bots or Telegram delivery."
    },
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
      "source_url": "https://github.com/ZiChuanLan/freebie-radar/blob/9de586d4c4461ec9b756baf98036d6e97c84b5d6/LICENSE",
      "license_sha256": "b32f2a249e149a652cf298e65d30e30067ac0c32ff8088b130394878fbcd220f",
      "source_commit": "9de586d4c4461ec9b756baf98036d6e97c84b5d6",
      "reviewed_at": "2026-11-17T06:06:21.876287+00:00",
      "evidence_pinned_at": "2026-11-17T06:06:21.876287+00:00",
      "evidence_status": "hash_matched",
      "scope_note": "MIT covers the repository software under the pinned root LICENSE. Collected posts, images and other source content, third-party dependencies, model services and optional browser/FlareSolverr components retain their own licenses and service terms."
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ZiChuanLan/Resource-radar/commit/2dcb8d2671d1ec26512ad44ec49b1727f02e0875",
        "occurred_at": "2026-12-29T15:44:13Z",
        "reviewed_at": "2026-12-30T02:53:43Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "仓库更名后，维护者更新了 README 链接和 Docker 发布工作流中的仓库名判断。",
          "en": "The rename updated README links and the repository checks in the Docker publishing workflow."
        },
        "reviewed_files": [
          "README.md",
          ".github/workflows/docker.yml"
        ]
      }
    ],
    "sources": [
      {
        "url": "https://api.github.com/repos/ZiChuanLan/Resource-radar",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/ZiChuanLan/Resource-radar/commit/2dcb8d2671d1ec26512ad44ec49b1727f02e0875",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/README.md",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/LICENSE",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/docs/bot-integration.md",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/docs/ai.md",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/docs/cli.md",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/package.json",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/ZiChuanLan/Resource-radar/commit/88ceab7705b20c1f29f5dda980742cbe78bbb2df",
        "accessed_at": "2026-12-30T02:53:43Z"
      },
      {
        "url": "https://github.com/ZiChuanLan/freebie-radar",
        "accessed_at": "2026-11-17T06:06:21.876287+00:00"
      },
      {
        "url": "https://github.com/ZiChuanLan/freebie-radar/blob/9de586d4c4461ec9b756baf98036d6e97c84b5d6/README.md",
        "accessed_at": "2026-11-17T06:06:21.876287+00:00"
      },
      {
        "url": "https://github.com/ZiChuanLan/freebie-radar/blob/9de586d4c4461ec9b756baf98036d6e97c84b5d6/LICENSE",
        "accessed_at": "2026-11-17T06:06:21.876287+00:00"
      },
      {
        "url": "https://github.com/ZiChuanLan/freebie-radar/commit/88ceab7705b20c1f29f5dda980742cbe78bbb2df",
        "accessed_at": "2026-11-17T06:06:21.876287+00:00"
      },
      {
        "url": "https://github.com/ZiChuanLan/freebie-radar/blob/9de586d4c4461ec9b756baf98036d6e97c84b5d6/docs/ai.md",
        "accessed_at": "2026-11-17T06:06:21.876287+00:00"
      },
      {
        "url": "https://github.com/ZiChuanLan/freebie-radar/blob/9de586d4c4461ec9b756baf98036d6e97c84b5d6/package.json",
        "accessed_at": "2026-11-17T06:06:21.876287+00:00"
      },
      {
        "url": "https://github.com/ZiChuanLan/freebie-radar/blob/9de586d4c4461ec9b756baf98036d6e97c84b5d6/src/server/enrich/ai.ts",
        "accessed_at": "2026-11-17T06:06:21.876287+00:00"
      },
      {
        "url": "https://github.com/ZiChuanLan/freebie-radar/blob/9de586d4c4461ec9b756baf98036d6e97c84b5d6/src/server/enrich/ai-settings.ts",
        "accessed_at": "2026-11-17T06:06:21.876287+00:00"
      },
      {
        "url": "https://github.com/ZiChuanLan/freebie-radar/blob/9de586d4c4461ec9b756baf98036d6e97c84b5d6/src/server/config.ts",
        "accessed_at": "2026-11-17T06:06:21.876287+00:00"
      },
      {
        "url": "https://github.com/ZiChuanLan/freebie-radar/blob/9de586d4c4461ec9b756baf98036d6e97c84b5d6/src/server/routes.ts",
        "accessed_at": "2026-11-17T06:06:21.876287+00:00"
      },
      {
        "url": "https://github.com/ZiChuanLan/freebie-radar/blob/9de586d4c4461ec9b756baf98036d6e97c84b5d6/src/server/index.ts",
        "accessed_at": "2026-11-17T06:06:21.876287+00:00"
      }
    ],
    "discovery": {
      "kind": "user_submission",
      "submitted_date": "2026-11-17",
      "source_url": "https://github.com/ZiChuanLan/freebie-radar",
      "repository_url": "https://github.com/ZiChuanLan/freebie-radar"
    },
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "http-api",
        "web-ui",
        "cli",
        "docker-service"
      ],
      "capabilities": [
        "feed-aggregation",
        "semantic-deduplication",
        "item-classification",
        "digest-generation",
        "telegram-notifications"
      ],
      "inputs": [
        "url-webpage",
        "text"
      ],
      "outputs": [
        "json-yaml",
        "text"
      ],
      "platforms": [
        "docker",
        "browser"
      ],
      "constraints": [
        "online-service-dependent"
      ],
      "callable_entrypoint": "GET /api/bot/items?sort=score&limit=10"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "智能体可按评分拉取去重后的条目，用标题和原文链接生成日报，再用 since 参数增量获取新内容。",
        "en": "An agent can fetch deduplicated items by score, turn titles and source links into a digest and use since to retrieve subsequent updates."
      },
      "source_url": "https://github.com/ZiChuanLan/Resource-radar/blob/2dcb8d2671d1ec26512ad44ec49b1727f02e0875/docs/bot-integration.md"
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOVrqNtQ",
    "full_name": "ZiChuanLan/Resource-radar",
    "stargazers_count": 6575,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "MIT",
    "api_license_spdx": "MIT",
    "license_sha256": "b32f2a249e149a652cf298e65d30e30067ac0c32ff8088b130394878fbcd220f",
    "last_success_at": "2026-12-30T02:51:22.398116+00:00",
    "source_url": "https://api.github.com/repos/ZiChuanLan/Resource-radar"
  },
  "previous_review": {
    "evaluated_at": "2026-11-17T06:06:21.876287+00:00",
    "snapshot": {
      "schema_version": 1,
      "repo_node_id": "R_kgDOVrqNtQ",
      "full_name": "ZiChuanLan/freebie-radar",
      "stargazers_count": 1214,
      "archived": false,
      "disabled": false,
      "visibility": "public",
      "license_spdx": "MIT",
      "api_license_spdx": "MIT",
      "license_sha256": "b32f2a249e149a652cf298e65d30e30067ac0c32ff8088b130394878fbcd220f",
      "last_success_at": "2026-11-17T05:36:49.556952+00:00"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-11-16T17:33:32Z",
        "reviewed_at": "2026-11-17T06:06:21.876287+00:00",
        "url": "https://github.com/ZiChuanLan/freebie-radar/commit/88ceab7705b20c1f29f5dda980742cbe78bbb2df",
        "qualifies": true,
        "reason": {
          "zh-CN": "调整实物福利分类：有领取动作且包含实物或生活福利线索的免费条目可进入 offline；测评和选购标题改归 tech，有价或促销条目保留 goods，并同步类别说明",
          "en": "Updates physical-benefit classification: free entries with claim actions and physical or everyday-benefit signals can enter offline; review and buying-guide titles move to tech, priced or promotional entries stay in goods, and category descriptions are updated"
        },
        "reviewed_files": [
          "src/server/enrich/index.ts",
          "src/shared/taxonomy.ts"
        ]
      }
    ],
    "quality_review": {
      "zh-CN": "把采集、规则筛选、模型审核和推送串成可配置流程，适合整理多来源信息流。已核对 AI 请求实现及分类维护补丁；偏好学习是将样本加入提示词，不是训练模型。本次未安装运行，也未验证分类准确率或推送可靠性。",
      "en": "Connects collection, rule filtering, model review and delivery in a configurable workflow for organizing multi-source feeds. AI request construction and a classification maintenance patch were reviewed. Preference learning adds examples to prompts rather than training a model. The software was not installed or run, and classification accuracy and delivery reliability were not measured.",
      "verification_level": "docs"
    }
  }
}
```

</details>
