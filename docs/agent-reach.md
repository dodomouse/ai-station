# Agent Reach

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)

| 项目 / Field | 内容 / Value |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 112225 |
| 许可证 / License | MIT |
| 评估时间 / Evaluated at | 2026-11-16T14:50:50.290410+00:00 |
| 快照时间 / Snapshot fetched at | 2026-11-16T14:19:05.977Z |

## 中文

为 Agent 提供网页与社交平台的搜索、阅读和内容获取能力，整合视频、论坛及多个中文平台渠道。

**环境与限制：** 需要 uv、命令行 Agent；部分渠道需要 Chromium、用户登录或可用代理。应使用官方安装说明，PyPI 同名包不是本项目。会话导入涉及本机浏览器登录数据，应只接入自己的授权账号；模型服务另配。

**入门：** 从[官方说明](https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/README.md)确认安装与配置步骤，再查看[发布版本](https://github.com/Panniantong/Agent-Reach/releases)。本次为文档、许可原文与维护证据审查，未安装运行。

**近期维护：** [v1.6.1 修复渠道空结果、端口与会话复制状态反馈。](https://github.com/Panniantong/Agent-Reach/releases/tag/v1.6.1)（2026-11-01）

## English

Gives agents search and reading tools across websites, video platforms, forums and several Chinese services.

**Requirements and limitations:** Requires uv and a command-line agent; some channels need Chromium, authentication or network access. Follow the repository's installer because the identically named PyPI package is unrelated. Browser-session import uses local login data and should be limited to authorized accounts; configure models separately.

**Getting started:** Follow the [official documentation](https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/README.md) for setup, then check [releases](https://github.com/Panniantong/Agent-Reach/releases). This review examined documentation, license text and maintenance evidence; the software was not installed or run.

**Recent maintenance:** [v1.6.1 fixes empty channel results, port handling and session-copy status reporting.](https://github.com/Panniantong/Agent-Reach/releases/tag/v1.6.1) (2026-11-01)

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
    "id": "agent-reach",
    "name": "Agent Reach",
    "repository": "Panniantong/Agent-Reach",
    "repo_node_id": "R_kgDORXS4VA",
    "category": "ai",
    "summary": {
      "zh-CN": "通过 uv 安装的命令行搜索与阅读工具集，支持导入本地浏览器会话，为命令行 Agent 提供网页、视频、论坛及多个中文平台的内容获取能力。",
      "en": "CLI search and content-extraction toolset installed via uv that equips command-line agents to read webpages, video platforms, forums, and Chinese social media."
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
      "license_sha256": "e94c131ac1c2f78cfd8f7e69da354c0ff58e4e54071697703d56856c036de402",
      "source_url": "https://github.com/Panniantong/Agent-Reach/blob/c70ae6da5d39bc90e09ad2ae0575ccc89f31e284/LICENSE",
      "reviewed_at": "2026-11-16T14:50:50.290410+00:00",
      "files": [
        {
          "path": "LICENSE",
          "source_url": "https://github.com/Panniantong/Agent-Reach/blob/c70ae6da5d39bc90e09ad2ae0575ccc89f31e284/LICENSE",
          "fetched_at": "2026-11-16T14:23:16.457Z",
          "sha256": "e94c131ac1c2f78cfd8f7e69da354c0ff58e4e54071697703d56856c036de402",
          "source_commit": "c70ae6da5d39bc90e09ad2ae0575ccc89f31e284"
        }
      ],
      "evidence_pinned_at": "2026-11-17T03:18:39.545644+00:00",
      "evidence_status": "hash_matched",
      "source_commit": "c70ae6da5d39bc90e09ad2ae0575ccc89f31e284"
    },
    "activity_evidence": [
      {
        "type": "release",
        "occurred_at": "2026-11-01T07:24:15Z",
        "url": "https://github.com/Panniantong/Agent-Reach/releases/tag/v1.6.1",
        "tag": "v1.6.1",
        "summary": "v1.6.1",
        "draft": false,
        "prerelease": false,
        "reviewed_at": "2026-11-16T14:50:50.290410+00:00",
        "qualifies": true,
        "reason": {
          "zh-CN": "v1.6.1 修复渠道空结果、端口与会话复制状态反馈。",
          "en": "v1.6.1 fixes empty channel results, port handling and session-copy status reporting."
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
        "url": "https://www.woshipm.com/ai/6487701.html",
        "title": "盘点 10 月份 19 个 Star 蹭蹭涨的 GitHub 项目，第一个很有用。",
        "published_date": "2026-11-02",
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
        "https://api.github.com/repos/panniantong/agent-reach",
        "https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/README.md",
        "https://github.com/Panniantong/Agent-Reach/releases/tag/v1.6.1",
        "https://github.com/Panniantong/Agent-Reach/blob/c70ae6da5d39bc90e09ad2ae0575ccc89f31e284/LICENSE"
      ]
    },
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "cli",
        "agent-skill"
      ],
      "capabilities": [
        "multi-platform-web-search",
        "social-and-forum-content-extraction",
        "browser-session-cookie-import",
        "video-platform-metadata-reading"
      ],
      "inputs": [
        "url-webpage",
        "text"
      ],
      "outputs": [
        "markdown",
        "text",
        "json-yaml"
      ],
      "platforms": [
        "macos",
        "linux",
        "windows"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "schema_version": 1,
    "repo_node_id": "R_kgDORXS4VA",
    "full_name": "Panniantong/Agent-Reach",
    "stargazers_count": 112225,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "license_spdx": "MIT",
    "license_sha256": "e94c131ac1c2f78cfd8f7e69da354c0ff58e4e54071697703d56856c036de402",
    "last_success_at": "2026-11-16T14:19:05.977Z"
  }
}
```

</details>
