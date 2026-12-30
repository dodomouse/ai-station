# FreeLLM API

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[tashfeenahmed/freellmapi](https://github.com/tashfeenahmed/freellmapi)

| 项目 / Field | 内容 / Value |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 53227 |
| 许可证 / License | MIT |
| 评估时间 / Evaluated at | 2026-11-16T14:50:50.290410+00:00 |
| 快照时间 / Snapshot fetched at | 2026-11-16T14:19:05.911Z |

## 中文

把用户自己的多个模型提供商账号接到本地网关，提供兼容 OpenAI 的接口、路由、失败切换和额度跟踪。

**环境与限制：** 需要 Node.js 20+ 或 Docker 及各提供商账号；免费额度、地区和使用条款仍由上游决定。主要面向个人原型，不能理解为无限免费或生产服务承诺；付费目录功能单独提供。

**入门：** 从[官方说明](https://raw.githubusercontent.com/tashfeenahmed/freellmapi/main/README.md)确认安装与配置步骤，再查看[发布版本](https://github.com/tashfeenahmed/freellmapi/releases)。本次为文档、许可原文与维护证据审查，未安装运行。

**近期维护：** [v0.16.31 更新并测试媒体与对话适配器。](https://github.com/tashfeenahmed/freellmapi/releases/tag/v0.16.31)（2026-11-16）

## English

Combines the user's own model-provider accounts behind a local gateway with OpenAI-compatible endpoints, routing, failover and quota tracking.

**Requirements and limitations:** Requires Node.js 20+ or Docker and provider accounts. Upstream quotas, regional access and terms still apply. It targets personal prototyping; it is not a promise of unlimited free or production-grade service. Premium catalog features are separate.

**Getting started:** Follow the [official documentation](https://raw.githubusercontent.com/tashfeenahmed/freellmapi/main/README.md) for setup, then check [releases](https://github.com/tashfeenahmed/freellmapi/releases). This review examined documentation, license text and maintenance evidence; the software was not installed or run.

**Recent maintenance:** [v0.16.31 updates tested media and chat adapters.](https://github.com/tashfeenahmed/freellmapi/releases/tag/v0.16.31) (2026-11-16)

## Review evidence

发现线索来自第三方公众号文章索引，原始微信正文未完整读取；用途、环境、许可与维护状态依据仓库当前资料复核。

Discovery uses a third-party WeChat article index; the original article body was not fully read. Current repository sources were reviewed for function, requirements, licensing and maintenance.

- 公众号索引原文 / Indexed WeChat source：[盘点 10 月份 19 个 Star 蹭蹭涨的 GitHub 项目，第一个很有用。](https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247538256&idx=1&sn=3b97e48392e47b295968f5c66a4ce5f0)（2026-11-02）
- 作者署名转载 / Author-attributed repost：[盘点 10 月份 19 个 Star 蹭蹭涨的 GitHub 项目，第一个很有用。](https://www.woshipm.com/ai/6487701.html)（2026-11-02）；仓库链接映射已交叉核对 / repository mapping corroborated.

<details>
<summary>可核验快照 / Verifiable snapshot</summary>

```json
{
  "evaluated_at": "2026-11-16T14:50:50.290410+00:00",
  "eligibility": {
    "status": "eligible",
    "reasons": []
  },
  "metadata": {
    "schema_version": 1,
    "id": "freellmapi",
    "name": "FreeLLM API",
    "repository": "tashfeenahmed/freellmapi",
    "repo_node_id": "R_kgDOSIqPOQ",
    "category": "ai",
    "summary": {
      "zh-CN": "基于 Node.js 与 Docker 的本地大模型网关，聚合个人多平台模型账号并提供 OpenAI 兼容接口、自动路由、故障切换与额度跟踪。",
      "en": "Local Node.js and Docker LLM gateway that pools personal model-provider accounts behind OpenAI-compatible HTTP endpoints with routing, failover, and quota tracking."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-11-16T14:50:50.290410+00:00",
        "en": "2026-11-16T14:50:50.290410+00:00"
      },
      "verification_level": "docs"
    },
    "license_review": {
      "spdx": "MIT",
      "osi_approved": true,
      "license_sha256": "d32d45dfea4847f158db264ae8afb67f1a390e4f28cf18bf088a564f44c7f0b9",
      "source_url": "https://github.com/tashfeenahmed/freellmapi/blob/fd327a57bc4157b22d483007b522c2152c54ae9a/LICENSE",
      "reviewed_at": "2026-11-16T14:50:50.290410+00:00",
      "files": [
        {
          "path": "LICENSE",
          "source_url": "https://github.com/tashfeenahmed/freellmapi/blob/fd327a57bc4157b22d483007b522c2152c54ae9a/LICENSE",
          "fetched_at": "2026-11-16T14:23:16.462Z",
          "sha256": "d32d45dfea4847f158db264ae8afb67f1a390e4f28cf18bf088a564f44c7f0b9",
          "source_commit": "fd327a57bc4157b22d483007b522c2152c54ae9a"
        }
      ],
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "fd327a57bc4157b22d483007b522c2152c54ae9a"
    },
    "activity_evidence": [
      {
        "type": "release",
        "occurred_at": "2026-11-16T10:33:45Z",
        "url": "https://github.com/tashfeenahmed/freellmapi/releases/tag/v0.16.31",
        "tag": "v0.16.31",
        "summary": "v0.16.31",
        "draft": false,
        "prerelease": false,
        "reviewed_at": "2026-11-16T14:50:50.290410+00:00",
        "qualifies": true,
        "reason": {
          "zh-CN": "v0.16.31 更新并测试媒体与对话适配器。",
          "en": "v0.16.31 updates tested media and chat adapters."
        }
      }
    ],
    "sources": [
      {
        "article_id": "2247538256_1",
        "title": "盘点 10 月份 19 个 Star 蹭蹭涨的 GitHub 项目，第一个很有用。",
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247538256&idx=1&sn=3b97e48392e47b295968f5c66a4ce5f0",
        "published_date": "2026-11-02",
        "account": "逛逛GitHub",
        "source_strength": "third_party_index",
        "index_url": "https://www.noking.tech/github-radar/data/library.json",
        "original_article_body_read": false
      },
      {
        "article_id": "2247537550_1",
        "title": "盘点 20 个 9 月份 GitHub 上顶顶顶的开源项目。",
        "url": "https://mp.weixin.qq.com/s?__biz=MzUxNjg4NDEzNA%3D%3D&mid=2247537550&idx=1&sn=29715a80ebde4036ab57651905d6bc3f",
        "published_date": "2026-10-05",
        "account": "逛逛GitHub",
        "source_strength": "third_party_index",
        "index_url": "https://www.noking.tech/github-radar/data/library.json",
        "original_article_body_read": false
      },
      {
        "url": "https://www.woshipm.com/ai/6487701.html",
        "title": "盘点 10 月份 19 个 Star 蹭蹭涨的 GitHub 项目，第一个很有用。",
        "published_date": "2026-11-02",
        "account": "逛逛GitHub",
        "source_strength": "author_attributed_repost_repository_mapping",
        "author_attribution_confirmed": true,
        "body_read_method": "public_html_repository_links_and_attribution_extraction",
        "full_text_archived": false
      },
      {
        "url": "https://www.woshipm.com/share/6473850.html",
        "title": "盘点 20 个 9 月份 GitHub 上顶顶顶的开源项目。",
        "published_date": "2026-10-06",
        "account": "逛逛GitHub",
        "source_strength": "author_attributed_repost_repository_mapping",
        "author_attribution_confirmed": true,
        "body_read_method": "public_html_repository_links_and_attribution_extraction",
        "full_text_archived": false
      }
    ],
    "discovery": {
      "account": "逛逛GitHub",
      "window_start": "2026-08-16",
      "window_end": "2026-11-16",
      "original_article_body_read": false,
      "repository_review_sources": [
        "https://api.github.com/repos/tashfeenahmed/freellmapi",
        "https://raw.githubusercontent.com/tashfeenahmed/freellmapi/main/README.md",
        "https://github.com/tashfeenahmed/freellmapi/releases/tag/v0.16.31",
        "https://github.com/tashfeenahmed/freellmapi/blob/fd327a57bc4157b22d483007b522c2152c54ae9a/LICENSE"
      ]
    },
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "http-api",
        "docker-service",
        "cli"
      ],
      "capabilities": [
        "openai-compatible-api-gateway",
        "multi-account-model-routing",
        "automatic-provider-failover",
        "quota-usage-tracking"
      ],
      "inputs": [
        "text",
        "json-yaml",
        "image"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "docker"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-api-key",
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDOSIqPOQ",
    "full_name": "tashfeenahmed/freellmapi",
    "stargazers_count": 53227,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "MIT",
    "license_sha256": "d32d45dfea4847f158db264ae8afb67f1a390e4f28cf18bf088a564f44c7f0b9",
    "last_success_at": "2026-11-16T14:19:05.911Z"
  }
}
```

</details>
